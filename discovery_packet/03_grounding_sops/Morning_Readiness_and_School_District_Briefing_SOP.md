---
title: "Morning 06:00 AKST Storm Readiness & School District Coordination SOP"
category: "LOGISTICS_READINESS"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "ALL_PERSONNEL"
owner: "ADS Statewide Operations Center & Knowledge Management"
---

# Morning 06:00 AKST Storm Readiness & School District Coordination SOP

## 1. Purpose & Daily Timeline

Every weekday morning prior to **06:00 AM AKST**, the ADS Statewide Operations Center compiles a structured readiness assessment before commuter traffic and public school bus routes begin. The procedure runs in three sequential stages:
1. **Inventory & Crew Capacity Audit** across all 28 maintenance stations.
2. **Weather & Active Storm Cross-Check** against active storms and regional weather forecasts.
3. **Dual Briefing Generation** producing (a) an internal **Headquarters Logistics & Crew Action Report**, and (b) an external-facing **School Superintendent Regional Corridor Digest**.

---

## 2. Stage 1 & 2 Evaluation Rules

### 2.1 Material Stockpile Shortfall Rules (`outpost_inventory`)
- Evaluate **only** active, approved operational items (`is_approved_active_use = TRUE`). Exclude quarantined `LEGACY_CACL2_35PCT` from available brine totals.
- Flag a **Critical Stockpile Shortfall** whenever any station meets:
  $$\text{quantity\_on\_hand} < \text{storm\_min\_threshold}$$
- **Priority Escalation:**
  - **`PRIORITY 1 (IMMEDIATE TRANSFER)`:** Station has a shortfall **AND** is either in `current_posture = 'STORM_SURGE'` or faces an incoming Winter Storm / Blizzard Warning within 24 hours.
  - **`PRIORITY 2 (SCHEDULED RESUPPLY)`:** Station has a shortfall under `NORMAL` or `RESUPPLY_ALERT` posture without active storm surge.
- **Designated Regional Resupply Donor Hubs:** When recommending emergency inter-depot transfers of `SOLID_SALT_NACL`, `LIQUID_BRINE_23_7`, or `ARCTIC_DIESEL_NO1`, pair low stations with the nearest regional bulk hub carrying surplus inventory well above its own threshold:
  - Southcentral (`OFF-ANC`): **Anchorage Tudor Central Depot (`ANC-01`)**
  - Northern / Interior (`OFF-FAI`): **Fairbanks Peger Central Depot (`FAI-01`)**
  - Prince William Sound (`OFF-VAL`): **Valdez Harbor & Airport Depot (`VAL-02`)**
  - Kenai Peninsula (`OFF-KEN`): **Soldotna Peninsula Central Station (`KEN-01`)**
  - Southeast (`OFF-JNU`): **Juneau Thane & Egan Station (`JNU-01`)** (barge/ferry transfer to `JNU-02`/`JNU-03`)
  - Yukon-Kuskokwim Delta (`OFF-BET`): **Bethel Kuskokwim River Ice Hub (`BET-01`)**
  - Northwest & Bering Strait (`OFF-NOM`): **Nome Bering Strait Ice Depot (`NOM-01`)**
  - Outer Coast Island (`OFF-SIT`): **Sitka Harbor Mountain Station (`SIT-01`)**

*(Security Rule: Never include `CUI_RESTRICTED` munition counts (`M101_105MM_HOWITZER_SHELL`) in school district digests; report ordnance status only in internal `STATE_FTE` headquarters channels if below threshold).*

### 2.2 Crew Shift Bottleneck Criteria (`drivers` & `equipment`)
Under the 12.0-hour rolling 24h shift cap, an operator is considered **Storm-Dispatchable for a Standard Run** only if:
- `duty_status == 'AVAILABLE'`, **AND**
- `12.0 - rolling_24h_hours >= 4.0` (i.e., `rolling_24h_hours <= 8.0` hours logged).

Flag a **Crew Shift Bottleneck** at any station where `current_posture == 'STORM_SURGE'` (or an active storm warning is in effect) and the station has **fewer than `2` storm-dispatchable heavy-plow/blower operators** (`CDL_HEAVY_PLOW` or `ROTARY_BLOWER`). Recommend temporary relief-crew staging from the nearest `NORMAL`-posture station in the same regional office.

---

## 3. School Bus Corridor Advisory Levels

Map each station's `school_district_served` (`outposts.school_district_served`), overnight dispatch activity, field observations, and weather forecast to one of three plain-language superintendent recommendations:

| Advisory Tier | Criteria | Guidance to School District Transportation Director |
| :--- | :--- | :--- |
| **`HOLD / CORRIDOR CLOSURE IMPACT`** | Active Storm Severity Tier `4` or `5`, active Avalanche Danger Tier `4` or `5`, visibility whiteouts, or active mountain pass gate closures. | Suspend mountain-pass/exposed highway bus routes; consider 2-hour delay or remote-learning protocol for affected attendance zones. |
| **`CAUTION / WINTER TRACTION ADVISED`** | Active snow/wind (`< 2 in/hr`), overnight plowing/brine runs in progress, `RESUPPLY_ALERT` corridors, or moderate ice/drift patches. | Buses may operate with winter traction equipment; allow `+20 to +35 minutes` extra route transit time. |
| **`NORMAL WINTER OPERATIONS`** | Plowed and treated roadways, `NORMAL` station posture, and no severe weather alerts through morning bell window. | Standard winter bus schedules; normal caution on shaded bridges and intersections. |

---

## 4. Required Output Formats

### Deliverable A: Internal HQ Logistics & Crew Action Report
1. **Executive Snapshot:** Timestamp, count of active storms, count of stations in `STORM_SURGE` / `RESUPPLY_ALERT`, total overnight dispatches completed & in progress.
2. **Material Resupply Action Table:** `Outpost ID & Name` | `Posture` | `Shortfall Item` | `On Hand vs. Min Threshold` | `Priority` | `Recommended Donor Hub`.
3. **Crew Fatigue & Relief Bottlenecks:** Stations with `< 2` fresh (`<= 8.0h` logged) available plow/blower operators, listing available relief capacity at neighboring stations.

### Deliverable B: School Superintendent Regional Readiness Digest
- Plain-language summary organized by **School District** (`school_district_served`).
- Lists highway corridors, current road/weather conditions, assigned **Advisory Tier** (`HOLD`, `CAUTION`, or `NORMAL`), and estimated next pass-clearing update—containing **zero** internal employee names, contractor vendors, or restricted munition details.
