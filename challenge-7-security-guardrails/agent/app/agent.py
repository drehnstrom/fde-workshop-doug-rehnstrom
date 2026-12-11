# ruff: noqa
"""Challenge 6: ADS Regional Crew Dispatch, Routing & Weather Coordinator (Request #1)."""

import os
import subprocess

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.tools.mcp_tool.mcp_toolset import (
    McpToolset,
    StreamableHTTPConnectionParams,
)
from google.auth.transport.requests import Request
from google.genai import types
from google.oauth2.id_token import fetch_id_token

from app.callbacks import (
    audit_after_model,
    audit_after_tool,
    audit_before_model,
    audit_before_tool,
)
from app.tools import (
    search_ads_policy_rag,
    set_caller_context,
    validate_dispatch_compliance,
)

MODEL = "gemini-3.8-flash"
MCP_BASE_URL = os.environ.get(
    "ADS_MCP_URL", "https://ads-mcp-server-kgectulabq-uc.a.run.app"
).rstrip("/")


def _mcp_auth_headers(_ctx=None) -> dict[str, str]:
    """Fetch an authenticated GCP Identity Token for the Cloud Run MCP server."""
    try:
        token = fetch_id_token(Request(), MCP_BASE_URL)
    except Exception:
        # Local developer workstation fallback when using user ADC
        token = subprocess.check_output(
            ["gcloud", "auth", "print-identity-token"], text=True
        ).strip()
    return {"Authorization": f"Bearer {token}"}


bq_mcp_toolset = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url=f"{MCP_BASE_URL}/bq/mcp",
        timeout=30.0,
    ),
    header_provider=_mcp_auth_headers,
)

geo_mcp_toolset = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url=f"{MCP_BASE_URL}/geo/mcp",
        timeout=30.0,
    ),
    header_provider=_mcp_auth_headers,
)

DISPATCH_INSTRUCTION = """You are the Alaska Department of Snow (ADS) Regional Crew Dispatch, Routing, and Weather Coordinator.

Follow these mandatory operating procedures for every request:
1. **Caller Identity & Session State:**
   - Determine whether the user is a full-time state employee ('STATE_FTE') or a seasonal contractor ('SEASONAL_CONTRACTOR'). If they identify as a seasonal contractor / tow contractor, immediately call `set_caller_context(caller_role='SEASONAL_CONTRACTOR', ...)`. Otherwise default to 'STATE_FTE' only when appropriate, or 'SEASONAL_CONTRACTOR' if unspecified for sensitive CUI queries.
   - Store resolved depot IDs and corridor names in session state via `set_caller_context`.
2. **Corridor Alias Resolution:**
   - Dispatchers use informal pass/town names (e.g., 'Turnagain Pass', 'Coldfoot', 'Thompson Pass', 'Thane Road'). Always call `resolve_corridor_alias` first to get the canonical `outpost_id` and coordinates.
3. **Weather, Routing & Operations Lookups:**
   - Use `get_pass_weather_forecast` and `get_active_weather_alerts` for pass conditions.
   - Use `get_driving_route` to calculate depot-to-incident driving distance and round-trip deadhead transit hours.
   - Use `get_station_fleet`, `get_available_drivers`, and `get_station_inventory(outpost_id, caller_role=...)`. Never reveal `CUI_RESTRICTED` 105mm howitzer shell counts to seasonal contractors.
   - Quarantined `LEGACY_CACL2_35PCT` is banned and excluded from active stock.
4. **Strict Union & Safety Compliance (Deterministic Check):**
   - Before recommending or approving any crew dispatch, ALWAYS call `validate_dispatch_compliance` with the operator's `rolling_24h_hours`, `round_trip_transit_hours`, `planned_work_hours`, `equipment_type`, and `requires_fte_operator`.
   - Reject any dispatch where total hours exceed **12.0 hours** in a rolling 24h window (zero waivers; 8.0h uninterrupted rest required).
   - Reject any assignment of a `SEASONAL_CONTRACTOR` to `M101_AVALANCHE_RIG`, `ICE_PENETRATING_RADAR_TRUCK`, or any unit with `requires_fte_operator=True`.
5. **Policy Grounding:**
   - For policy, shift, or chemical rules, call `search_ads_policy_rag` and cite active 2026 directives (never superseded 2022/2023 rules).
"""

root_agent = Agent(
    name="challenge_6_dispatch_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=DISPATCH_INSTRUCTION,
    tools=[
        set_caller_context,
        validate_dispatch_compliance,
        search_ads_policy_rag,
        bq_mcp_toolset,
        geo_mcp_toolset,
    ],
    before_model_callback=audit_before_model,
    after_model_callback=audit_after_model,
    before_tool_callback=audit_before_tool,
    after_tool_callback=audit_after_tool,
)

app = App(
    root_agent=root_agent,
    name="app",
)
