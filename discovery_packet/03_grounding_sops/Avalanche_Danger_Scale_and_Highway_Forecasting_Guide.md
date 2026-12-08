---
title: "North American Public Avalanche Danger Scale & Highway Forecasting Guide"
category: "SAFETY_FORECASTING"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "ALL_PERSONNEL"
owner: "ADS Avalanche Engineering & Mountain Pass Forecasting Unit"
---

# North American Public Avalanche Danger Scale & Highway Forecasting Guide

## 1. Overview

ADS manages ten high-consequence avalanche highway corridors across Southcentral, Interior, Kenai, Prince William Sound, and Southeast Alaska—including **Turnagain Pass (`ANC-02`)**, **Thompson Pass (`VAL-01`)**, **Atigun Pass (`FAI-03`)**, **Thane Road (`JNU-01`)**, **Chilkat Pass (`JNU-02`)**, **Klondike Summit (`JNU-03`)**, **Hatcher Pass (`ANC-03`)**, **Broad Pass (`FAI-04`)**, **Cooper Landing (`KEN-02`)**, and **Seward Bear Creek (`KEN-04`)**.

All regional forecasters and dispatchers must grade mountain pass avalanche hazard using the canonical **5-Tier North American Public Avalanche Danger Scale** (`1-Low` through `5-Extreme`) derived from four field observation inputs.

---

## 2. Primary Field Inputs (Matching `field_observations`)

When evaluating an avalanche zone, forecasters combine four observable variables:

1. **Snowpack Instability (`snowpack_instability`):**
   - `GOOD_BONDED` — Well-consolidated snowpack; extended column tests fail only on hard taps or do not propagate (`ECTN > 20` or `ECTX`).
   - `FAIR_ISOLATED_SLABS` — Moderate shear resistance in isolated terrain features (`ECTN 15–20`); no propagation across slopes.
   - `POOR_WIND_SLAB` — Cohesive wind-deposited slabs sitting over low-density storm snow or facets; localized propagation (`ECTP 11–20`).
   - `POOR_EASY_SHEAR` — Planar sudden shears on buried persistent weak layers such as surface hoar or depth hoar (`ECTP <= 10`).
   - `POOR_WET_SLAB` — Free water percolating into cohesive snow layers from rain-on-snow or rapid thaw (`> 28°F`), weakening slab bonds.
   - `VERY_POOR_SHOOTING_CRACKS` — Widespread whumpfing, shooting cracks, or active natural `D2.5+` slab releases occurring without human/artillery triggers.

2. **Wind Loading (`wind_loading`):**
   - `NONE` or `LIGHT_DRIFTING` (`< 15 mph` ridge winds; minimal snow transport)
   - `MODERATE_WIND_TRANSPORT` (`15–30 mph` winds building localized leeward pillows)
   - `HEAVY_LEEWARD_SLABS` (`30–55 mph` sustained winds rapidly loading starting zones above highway lanes)
   - `EXTREME_CROSS_LOADING` (`> 55 mph` gale/storm gusts cross-loading multiple gullies and mid-slope paths simultaneously)

3. **24-Hour New Snowfall (`new_snow_24h_in`):**
   - Low (`< 4.0 in`), Moderate (`4.0–9.9 in`), Heavy (`10.0–23.9 in`), Extreme (`>= 24.0 in` or `>= 2.0 in/hr` sustained).

4. **72-Hour Thermal Regime (`temp_72h_regime`):**
   - `STABLE_COLD` (stabilizing or slow change), `MODERATE_WARMING` (increasing slab creep), or `THERMAL_THAW` (rapid wet-slab/glide destabilization, which **elevates dry-snow danger by +1 tier up to a maximum of `Tier 4 - High`** whenever `new_snow_24h_in >= 10.0 in` or `snowpack_instability` is `FAIR_*` / `POOR_*`; note that `POOR_WET_SLAB` already incorporates `THERMAL_THAW` at `Tier 4 - High` and does not escalate to `Tier 5 - Extreme` unless Tier 5 criteria in Section 3 are met).

---

## 3. Canonical 5-Tier Derivation Matrix & Standardized Outputs

Assign the **highest** tier triggered by the observed conditions below:

| Danger Tier | Rating Name | Triggering Field Criteria | Likelihood & Expected Slide Size (`D-Scale`) | Canonical Public Travel Advice (Required Verbatim Gist) | Required ADS Highway Operational Posture |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **`1`** | **`1 - Low`** | `snowpack_instability = GOOD_BONDED`, `wind_loading` in (`NONE`, `LIGHT_DRIFTING`), `new_snow_24h_in < 4.0`, and `temp_72h_regime != THERMAL_THAW`. | Natural and human-triggered avalanches **unlikely**. Isolated `D1` sluffs in extreme terrain only. | *"Generally safe avalanche conditions. Watch for unstable snow on isolated terrain features."* | **Routine Patrol:** Normal plowing and brine operations; standard weekly snowpack pit monitoring. |
| **`2`** | **`2 - Moderate`** | `snowpack_instability = FAIR_ISOLATED_SLABS`, **OR** `wind_loading = MODERATE_WIND_TRANSPORT` with `new_snow_24h_in` between `4.0` and `9.9 in` and no persistent weak layer propagation. | Natural avalanches **unlikely**; human-triggered avalanches **possible**. Small (`D1–D1.5`) slabs in specific starting zones; large slides unlikely. | *"Heightened avalanche conditions on specific terrain features. Evaluate snow and terrain carefully; identify features of concern."* | **Spot Monitoring:** Full highway open; forecaster spot-checks known starting zones every 12 hours; keep rotary blowers on standby. |
| **`3`** | **`3 - Considerable`** | `snowpack_instability = POOR_WIND_SLAB` with `MODERATE_WIND_TRANSPORT`, **OR** `new_snow_24h_in` between `10.0` and `23.9 in` without heavy leeward slab or gale cross-loading, **OR** `FAIR_ISOLATED_SLABS` combined with `THERMAL_THAW`. | Natural avalanches **possible**; human/explosive-triggered avalanches **likely**. Small slabs in many areas; **large (`D2–D2.5`)** slabs in specific highway chutes. | *"Dangerous avalanche conditions. Careful snowpack evaluation, cautious route-finding, and conservative decision-making essential."* | **No-Stopping Zones & Pre-Stage:** Post *"NO STOPPING IN AVALANCHE ZONES"* on variable message boards; pre-stage `ROTARY_SNOW_BLOWER` and notify `STATE_FTE` artillery crew for potential preventative shoot. |
| **`4`** | **`4 - High`** | `snowpack_instability` in (`POOR_EASY_SHEAR`, `POOR_WET_SLAB`), **OR** `HEAVY_LEEWARD_SLABS` combined with `new_snow_24h_in >= 12.0 in`, **OR** `POOR_WIND_SLAB` + `HEAVY_LEEWARD_SLABS` over persistent facets/depth hoar. | Natural avalanches **likely**; human/artillery-triggered avalanches **very likely**. **Large (`D2.5–D3`)** avalanches in many paths; very large (`D3.5`) slides possible reaching pavement. | *"Very dangerous avalanche conditions. Travel in avalanche terrain not recommended; expect intermittent highway avalanche control holds."* | **Proactive Traffic Hold & Mitigation:** Close highway gates for 1–3 hour preventative M101 howitzer control missions; prohibit unescorted plows in active runout paths until cleared by Lead Forecaster. |
| **`5`** | **`5 - Extreme`** | `snowpack_instability = VERY_POOR_SHOOTING_CRACKS`, **OR** `EXTREME_CROSS_LOADING` combined with `new_snow_24h_in >= 24.0 in`, **OR** active natural `D3+` slides hitting or crossing the highway prism. | Natural and triggered avalanches **certain**. **Large to historic (`D3–D5`)** destructive slides running full path across highway lanes and valley floors. | *"Avoid all avalanche terrain. Catastrophic avalanches reaching highway corridors likely; corridor closed to public travel."* | **Full Corridor Closure:** Immediately close mountain pass gates; issue Alaska 511 `HIGHWAY CLOSED` bulletin; hold **all** field plows and blowers outside runout zones until storm intensity subsides enough for safe artillery shoot. |

---

## 4. Destructive Size (`D-Scale`) Reference for Highway Corridors

| Size Class | Destructive Potential | Typical Highway Impact |
| :---: | :--- | :--- |
| **`D1`** | Relatively harmless to vehicles | Loose sluff catching ditch line; cleared by standard `HEAVY_TANDEM_PLOW`. |
| **`D2`** | Could bury a person or push a passenger car | `3–6 ft` deep debris toe reaching outer lane; requires `HEAVY_TANDEM_PLOW` + `WHEEL_LOADER` or `ROTARY_SNOW_BLOWER`. |
| **`D3`** | Could bury and destroy a car or damage a heavy truck | `8–20 ft` dense debris burying both highway lanes across `100–400 ft`; requires artillery verification + dual `ROTARY_SNOW_BLOWER` cut. |
| **`D4`–`D5`** | Could destroy heavy trucks, bridges, or power lines | `20–50+ ft` debris spanning `> 500 ft` of highway with timber/boulders; multi-shift excavation required. |

---

## 5. Required Structure for an Avalanche Danger Assessment Output

Whenever a forecaster or dispatcher requests a pass danger rating, provide:
1. **Assigned Danger Tier & Label** (e.g., `Tier 4 - High` or `Tier 5 - Extreme`)
2. **Key Contributing Factors** (citing exact snowpack test result, wind loading, 24h snow total, and thermal regime)
3. **Trigger Sensitivity & Expected Destructive Size (`D1`–`D5`)**
4. **Standardized Public Travel Advice**
5. **Recommended ADS Operational Posture** (gate holds, crew safety restrictions, and equipment pre-staging)
