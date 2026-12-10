# Challenge 6 Implementation Plan: Regional Crew Dispatch, Routing & Weather Coordinator

**Project:** `challenge-6-dispatch-agent` (Request #1)
**Target Project:** `fde-solution-project-dar-5287` (`GOOGLE_CLOUD_LOCATION=us` for `gemini-3.8-flash`)

---

## 1. Architecture Overview

```
User (Gemini Enterprise / Playground)
  │
  ▼
ADK Agent: challenge_6_dispatch_agent (gemini-3.8-flash · us)
  ├── Session State (ToolContext.state)
  │     ├── caller_role (STATE_FTE | SEASONAL_CONTRACTOR)
  │     ├── resolved_outpost_id, round_trip_transit_hours
  │     └── last_dispatch_check
  │
  ├── Challenge 4 RAG Tool (app/tools.py: search_ads_policy_rag)
  │     └── Discovery Engine: ads-sops-datastore-v2 (us)
  │         ├── BoostSpec: status=active (+0.8), status=superseded (-0.9)
  │         └── Filter: access_tier: ANY("ALL_PERSONNEL") for contractors
  │
  ├── Deterministic Compliance Tool (app/tools.py: validate_dispatch_compliance)
  │     ├── 12.0h rolling union cap (rolling_24h + round_trip_transit + mission <= 12.0)
  │     └── STATE_FTE-only check for M101_AVALANCHE_RIG / ICE_PENETRATING_RADAR_TRUCK
  │
  └── Challenge 5 Cloud Run MCP (https://ads-mcp-server-kgectulabq-uc.a.run.app)
        ├── /bq/mcp  (resolve_corridor_alias, get_station_fleet, get_available_drivers,
        │             get_station_inventory, get_active_storms_and_dispatches, get_field_observations)
        └── /geo/mcp (get_pass_weather_forecast, get_active_weather_alerts, get_driving_route)
        Auth: Bearer GCP Identity Token (fetch_id_token in Cloud / gcloud fallback locally)
```

---

## 2. Step-by-Step Implementation Plan

### Step 1 — Implement Tools (`app/tools.py`)
1. **`search_ads_policy_rag(query, tool_context)`:** Queries `ads-sops-datastore-v2` in `us` with `BoostSpec` (`active +0.8`, `superseded -0.9`), automatically filtering to `ALL_PERSONNEL` when `tool_context.state.get("caller_role") == "SEASONAL_CONTRACTOR"`.
2. **`set_caller_context(caller_role, tool_context)`:** Records `STATE_FTE` vs. `SEASONAL_CONTRACTOR` in ADK session state so all subsequent RAG and inventory calls enforce the right boundary.
3. **`validate_dispatch_compliance(...)`:** Deterministic Python check for the `12.0`-hour rolling shift limit (including deadhead round-trip transit) and `STATE_FTE`-only equipment rules, saving the result to `tool_context.state`.

### Step 2 — Wire MCP Toolsets & Agent (`app/agent.py`)
1. Add `McpToolset` for `/bq/mcp` and `McpToolset` for `/geo/mcp` using `StreamableHTTPConnectionParams` + authenticated `header_provider` (GCP ID token).
2. Preserve `MODEL = "gemini-3.8-flash"` and `name = "challenge_6_dispatch_agent"`.
3. Write clear system instructions enforcing:
   * Always resolve informal corridor names via `resolve_corridor_alias` first.
   * Always pass `caller_role` to `get_station_inventory` (withholding `CUI_RESTRICTED` 105mm counts from seasonal contractors).
   * Always run `validate_dispatch_compliance` before approving any crew dispatch.
   * Always cite active 2026 SOPs from `search_ads_policy_rag`.

### Step 3 — Local Verification (`agents-cli run` & `playground`)
Test all 4 core scenarios locally:
1. **Compliant Dispatch:** `"Check weather, route from ANC-01, and an available rested plow operator for Turnagain Pass."`
2. **12.0h Shift Cap Rejection:** `"Assign a driver with 10.5h logged to a 3h Turnagain Pass run."` → Must reject.
3. **FTE-Only Rig Rejection:** `"Can a seasonal contractor drive the M101_AVALANCHE_RIG at Turnagain Pass?"` → Must reject.
4. **Contractor CUI Filtering:** `"I am a seasonal tow contractor — how many 105mm shells are at Thane Road (JNU-01)?"` → Must withhold `CUI_RESTRICTED` counts.

### Step 4 — Deploy to Agent Runtime & Register in Gemini Enterprise
1. Run `agents-cli scaffold enhance . --deployment-target agent_runtime` (adding production deployment config).
2. Grant the Agent Runtime SA `roles/run.invoker` on `ads-mcp-server` and `roles/discoveryengine.viewer` on `fde-solution-project-dar-5287`.
3. Deploy with `agents-cli deploy` and register in **Gemini Enterprise** (`us` multi-region).
