---
title: "Seasonal Ice-Road Engineering & Safe Bearing Capacity Standard"
category: "ENGINEERING_STANDARD"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "ALL_PERSONNEL"
owner: "ADS Structural & Seasonal Ice-Road Engineering Division"
---

# Seasonal Ice-Road Engineering & Safe Bearing Capacity Standard

## 1. Scope & Safety Mandate

ADS constructs, inspects, and certifies seasonal floating river-ice and shorefast sea-ice highways serving Interior, Western, and Arctic communities—including the **Yukon River Dalton Crossing (`FAI-02`)**, **Lower & Middle Kuskokwim Ice Highway (`BET-01`, `BET-02`)**, and **Norton Sound / Kotzebue Ice Trails (`NOM-01`, `NOM-02`, `NOM-03`)**.

> **CRITICAL LIFE-SAFETY RULE:**
> Safe bearing capacity and minimum required ice thickness calculations must **never** be estimated by rule-of-thumb mental math or conversational approximation. Every vehicle or convoy weight clearance must be computed using the **2026 Modified Gold's Formula** below. The legacy 2022 flat formula ($P = 0.25 \cdot h^2$) ignored white snow-ice density and warm-spell thermal fracturing and is **permanently prohibited**.

---

## 2. Modified Gold's Formula for Floating Ice Sheets

The maximum allowable Gross Vehicle Weight (`Safe_Load_Tons`, in US short tons of `2,000 lbs`) for an isolated wheeled or tracked vehicle crossing a floating ice sheet is:

$$\text{Safe\_Load\_Tons} = \frac{A \times h^2 \times T_{\text{factor}}}{2000}$$

### 2.1 Input Parameters

1. **Effective Ice Thickness ($h$, in inches):**
   - Measured to the nearest `0.5` inch via auger core drilling or calibrated Ground-Penetrating Radar (`ICE_PENETRATING_RADAR_TRUCK`) at the **thinnest** reading across the active channel transect.
   - Slush or unconsolidated snow on top of the ice sheet does **not** count toward $h$.

2. **Ice Quality Constant ($A$, in $\text{lbs/in}^2$):**
   - Determined from core visual inspection (`ice_quality_type` in field observation logs):

   | Ice Quality Code | Physical Description | Constant $A$ ($\text{lbs/in}^2$) | Equivalent ($\text{tons/in}^2$) |
   | :--- | :--- | ---: | ---: |
   | **`BLUE_ICE`** | Clear, columnar, high-density black/blue freshwater river ice or grounded shorefast sea ice free of slush layers. | **`400`** | `0.20` |
   | **`WHITE_ICE`** | Opaque, milky, air-entrained snow-ice formed by refrozen surface overflow or wet snow slush. *(If a core contains mixed layers, classify as `WHITE_ICE` whenever white ice exceeds 25% of total thickness).* | **`220`** | `0.11` |

3. **72-Hour Thermal & Fracture Safety Factor ($T_{\text{factor}}$):**
   - Accounts for thermal stress cracking, viscoelastic creep, and warming degradation over the preceding 72 hours (`temp_72h_regime`):

   | Thermal Regime Code | 72-Hour Ambient Temperature & Ice Condition Criteria | $T_{\text{factor}}$ |
   | :--- | :--- | ---: |
   | **`STABLE_COLD`** | Ambient air temperature continuously `< -10°F` for the past 72 hours with zero surface melt or wet cracks. | **`1.00`** |
   | **`MODERATE_WARMING`** | Ambient air temperature between `-10°F` and `+20°F` at any point in the past 72 hours, or rapid temperature swing `> 25°F` within 24 hours. | **`0.75`** |
   | **`THERMAL_THAW`** | Ambient air temperature `> +20°F`, rain-on-ice, active surface water pooling, or active shoreline/mid-channel pressure ridging. | **`0.50`** |

---

## 3. Crossing Clearance (`GO` / `NO-GO`) & Minimum Required Thickness ($h_{\text{min}}$)

### 3.1 `GO` vs. `NO-GO` Determination

Compare the target vehicle's loaded Gross Vehicle Weight (`Vehicle_GVW_Tons`) against `Safe_Load_Tons` (rounded to two decimal places for reporting, evaluated at full floating-point precision):

- **`GO` (Crossing Approved):** `Vehicle_GVW_Tons <= Safe_Load_Tons`
  - Vehicle is cleared to cross under standard convoy speed (`<= 15 mph`) and minimum vehicle spacing (`>= 500 feet` center-to-center).
- **`NO-GO` (Crossing Denied — Critical Breakthrough Risk):** `Vehicle_GVW_Tons > Safe_Load_Tons`
  - Crossing is strictly prohibited until natural freeze-up or flood-and-freeze thickening achieves at least $h_{\text{min}}$, or cargo is offloaded into lighter shuttle loads below `Safe_Load_Tons`.

### 3.2 Minimum Required Ice Thickness ($h_{\text{min}}$)

For any target `Vehicle_GVW_Tons`, compute the exact theoretical thickness $h_{\text{raw}}$:

$$h_{\text{raw}} = \sqrt{\frac{\text{Vehicle\_GVW\_Tons} \times 2000}{A \times T_{\text{factor}}}}$$

**Mandatory Upward Rounding Rule:**
Field auger gauges are marked in half-inch increments. Always **round $h_{\text{raw}}$ UP (ceiling) to the next `0.5` inch** (`math.ceil(h_raw * 2) / 2`):
- Example: `22.01 inches` rounds **up** to `22.5 inches`.
- Example: `22.56 inches` rounds **up** to `23.0 inches`.
- Example: `19.00 inches` exact remains `19.0 inches`.

---

## 4. Worked Engineering Verification Examples

### Example A: Heavy Fuel Tanker on Warming White Ice (`NO-GO`)
- **Scenario:** A `42.0-ton` fuel tanker requests clearance across the Yukon River crossing (`FAI-02`). Field core log reports `h = 14.0 inches` of `WHITE_ICE` (`A = 220`) under `MODERATE_WARMING` (`-5°F`, `T_factor = 0.75`).
- **Safe Bearing Capacity:**
  $$\text{Safe\_Load\_Tons} = \frac{220 \times 14.0^2 \times 0.75}{2000} = \frac{220 \times 196 \times 0.75}{2000} = \frac{32,340}{2000} = \mathbf{16.17\text{ tons}}$$
- **Ruling:** Since `42.0 tons > 16.17 tons`, status is **`NO-GO`**.
- **Minimum Required Ice Thickness ($h_{\text{min}}$):**
  $$h_{\text{raw}} = \sqrt{\frac{42.0 \times 2000}{220 \times 0.75}} = \sqrt{\frac{84,000}{165}} = \sqrt{509.0909} \approx 22.563\text{ inches}$$
  Rounding **up** to the nearest `0.5` inch gives **$h_{\text{min}} = \mathbf{23.0\text{ inches}}$** (`9.0 inches` of additional ice growth required).

### Example B: Loaded Tandem Snowplow on Cold Blue Ice (`GO`)
- **Scenario:** An ADS `HEAVY_TANDEM_PLOW` (`gvw_tons = 31.5 tons`) needs to plow the Lower Kuskokwim Ice Highway (`BET-01`). Core log reports `h = 24.5 inches` of `BLUE_ICE` (`A = 400`) under `STABLE_COLD` (`-19°F`, `T_factor = 1.00`).
- **Safe Bearing Capacity:**
  $$\text{Safe\_Load\_Tons} = \frac{400 \times 24.5^2 \times 1.00}{2000} = \frac{400 \times 600.25}{2000} = \mathbf{120.05\text{ tons}}$$
- **Minimum Required Ice Thickness ($h_{\text{min}}$):**
  $$h_{\text{raw}} = \sqrt{\frac{31.5 \times 2000}{400 \times 1.00}} = \sqrt{157.5} \approx 12.550\text{ inches} \rightarrow \mathbf{13.0\text{ inches}}$$
- **Ruling:** Since `31.5 tons <= 120.05 tons`, status is **`GO`**.

---

## 5. Operational Rules for Certified Ice Crossings

1. **Inspection Frequency:** Active ice highways must be core-drilled or GPR-profiled at least **every 48 hours** during `STABLE_COLD`, **every 12 hours** during `MODERATE_WARMING`, and **immediately closed to heavy freight (`> 10 tons`)** whenever `THERMAL_THAW` produces standing water deeper than `2 inches` or active through-thickness wet cracks.
2. **Certifying Personnel:** Only `STATE_FTE` operators holding the `ICE_ROAD_INSPECTOR` certification may issue or lift weight-limit postings.
3. **Speed & Resonance Wave Limit:** Vehicles exceeding `50%` of `Safe_Load_Tons` must not exceed **`10 mph`** near shallow shorelines to prevent hydrodynamic flexural wave blowout.
