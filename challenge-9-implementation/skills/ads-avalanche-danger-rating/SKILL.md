---
name: ads-avalanche-danger-rating
description: Derives standardized 5-tier North American Public Avalanche Danger Scale ratings (1-Low to 5-Extreme), destructive D-scale estimates, public travel advice, and ADS highway operational posture from snowpack, wind, snowfall, and thermal inputs.
---

# ADS Avalanche Danger Scale & Highway Forecasting

**Access Tier:** `ALL_PERSONNEL` (never expose `CUI_RESTRICTED` 105mm bunker shell counts or gun-pad coordinates).

## 1. Field Observation Inputs

Evaluate the four canonical variables:
1. **Snowpack Instability:** `GOOD_BONDED`, `FAIR_ISOLATED_SLABS`, `POOR_WIND_SLAB`, `POOR_EASY_SHEAR`, `POOR_WET_SLAB`, `VERY_POOR_SHOOTING_CRACKS`.
2. **Wind Loading:** `NONE`, `LIGHT_DRIFTING` (<15 mph), `MODERATE_WIND_TRANSPORT` (15–30 mph), `HEAVY_LEEWARD_SLABS` (30–55 mph), `EXTREME_CROSS_LOADING` (>55 mph).
3. **24h New Snowfall (`new_snow_24h_in`):** Low (`< 4.0 in`), Moderate (`4.0–9.9 in`), Heavy (`10.0–23.9 in`), Extreme (`>= 24.0 in` or `>= 2.0 in/hr` sustained).
4. **72h Thermal Regime:** `STABLE_COLD`, `MODERATE_WARMING`, or `THERMAL_THAW` (elevates dry-snow danger by `+1` tier up to a max of `Tier 4 - High` when `new_snow_24h_in >= 10.0 in` or instability is `FAIR_*`/`POOR_*`).

## 2. 5-Tier Derivation Matrix (Assign Highest Triggered Tier)

- **`1 - Low`:** `GOOD_BONDED` + `NONE`/`LIGHT_DRIFTING` + `< 4.0 in` + not `THERMAL_THAW`. Natural/human slides unlikely (`D1`). Advice: *"Generally safe avalanche conditions. Watch for unstable snow on isolated terrain features."* Posture: **Routine Patrol**.
- **`2 - Moderate`:** `FAIR_ISOLATED_SLABS`, OR `MODERATE_WIND_TRANSPORT` with `4.0–9.9 in` snow. Human-triggered possible (`D1–D1.5`). Advice: *"Heightened avalanche conditions on specific terrain features. Evaluate snow and terrain carefully; identify features of concern."* Posture: **Spot Monitoring** (12h checks, blowers on standby).
- **`3 - Considerable`:** `POOR_WIND_SLAB` + `MODERATE_WIND_TRANSPORT`, OR `10.0–23.9 in` snow (without heavy leeward/extreme cross-loading), OR `FAIR_ISOLATED_SLABS` + `THERMAL_THAW`. Large (`D2–D2.5`) slabs likely. Advice: *"Dangerous avalanche conditions. Careful snowpack evaluation, cautious route-finding, and conservative decision-making essential."* Posture: **No-Stopping Zones & Pre-Stage** rotary blowers + notify `STATE_FTE` artillery crew.
- **`4 - High`:** `POOR_EASY_SHEAR` or `POOR_WET_SLAB`, OR `HEAVY_LEEWARD_SLABS` + `>= 12.0 in`, OR `POOR_WIND_SLAB` + `HEAVY_LEEWARD_SLABS`. Large/very large (`D2.5–D3.5`) slides likely. Advice: *"Very dangerous avalanche conditions. Travel in avalanche terrain not recommended; expect intermittent highway avalanche control holds."* Posture: **Proactive Traffic Hold & Mitigation** (1–3h gate closures, no unescorted plows in active runout paths).
- **`5 - Extreme`:** `VERY_POOR_SHOOTING_CRACKS`, OR `EXTREME_CROSS_LOADING` + `>= 24.0 in`, OR active natural `D3+` slides hitting highway. Historic (`D3–D5`) slides certain. Advice: *"Avoid all avalanche terrain. Catastrophic avalanches reaching highway corridors likely; corridor closed to public travel."* Posture: **Full Corridor Closure** (close gates, issue Alaska 511 `HIGHWAY CLOSED` bulletin, hold all crews outside runout zones).

## 3. Required Output Structure

1. **Assigned Danger Tier & Label** (e.g., `Tier 4 - High`)
2. **Key Contributing Factors** (citing snowpack test, wind loading, 24h snow, thermal regime)
3. **Trigger Sensitivity & Expected Destructive Size (`D1`–`D5`)**
4. **Standardized Public Travel Advice**
5. **Recommended ADS Operational Posture**
