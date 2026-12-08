---
title: "2026 Winter Operations & Highway Safety Directive"
category: "OPERATIONS_DIRECTIVE"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "ALL_PERSONNEL"
owner: "ADS Chief of Field Operations & Labor Relations"
---

# 2026 Winter Operations & Highway Safety Directive

## 1. Purpose & Authority

Effective **November 1, 2025** for the **2025–2026 winter operating season** (and continuing until superseded), this directive establishes binding statewide safety, labor, equipment qualification, and chemical de-icing rules across all Alaska Department of Snow (`ADS` / `AKDOT&PF`) regional headquarters and field maintenance stations.

This directive **permanently supersedes and revokes**:
- The *2022 Winter Operations Manual* (effective January 15, 2022)
- The *2023 Seasonal Contractor Emergency Equipment Waiver Memorandum* (effective December 1, 2023)

Any crew dispatch, operator shift extension, chemical application, or seasonal ice-road clearance conducted under revoked 2022 or 2023 standards constitutes a reportable safety violation and jeopardizes federal emergency highway and disaster reimbursement eligibility.

---

## 2. Operator Fatigue Management & Union Shift Limits

Under the current collective bargaining agreement with **AFSCME Local 52** and USDOT winter highway safety mandates, strict cumulative duty limits apply to **all** operators (`STATE_FTE` and `SEASONAL_CONTRACTOR` alike):

1. **12.0-Hour Rolling 24-Hour Shift Cap:**
   - No operator may be dispatched or remain on active equipment duty if their cumulative hours worked in the rolling 24-hour window (`rolling_24h_hours`) plus the planned `duration_hours` of the assignment would exceed **`12.0` hours**:
     $$\text{rolling\_24h\_hours} + \text{planned\_duration\_hours} \le 12.0$$
   - The former 2022 storm-surge allowance of `16.0` hours is **revoked without exception**. Regional supervisors and Incident Commanders do **not** have authority to waive the 12.0-hour cap during active blizzards.
2. **Deadhead & Transit Time Counting:**
   - All transit time driving from the regional depot yard to the target highway milepost and returning to the yard counts in full toward the operator's `12.0`-hour cap.
3. **Mandatory 8.0-Hour Uninterrupted Rest Period:**
   - Once an operator reaches `12.0` hours in a rolling 24-hour window (or concludes a shift at fatigue limit), their duty status transitions to `MANDATORY_REST` and they must receive at least **`8.0` consecutive hours off duty** before returning to `AVAILABLE` status. (The former 2022 6.0-hour turnaround rule is revoked.)

---

## 3. Personnel Employment Tiers & Equipment Qualification Matrix

ADS operates a blended winter workforce consisting of **Full-Time State Employees (`STATE_FTE`)** and **Seasonal Contract Operators (`SEASONAL_CONTRACTOR`)**. Dispatchers must verify **both** employment eligibility and active certification codes before assigning any unit:

| Equipment Type (`equipment_type`) | Required Certification (`required_certification`) | Seasonal Contractor Eligible? | Operational Scope & Restrictions |
| :--- | :--- | :--- | :--- |
| `HEAVY_TANDEM_PLOW` | `CDL_HEAVY_PLOW` | **Yes** (with Class A/B CDL) | Primary highway plowing, winging, and salt/brine spreading. |
| `TOW_PLOW` | `CDL_HEAVY_PLOW` | **Yes** (Class A CDL preferred) | Multi-lane articulated highway clearing on divided or wide corridors. |
| `SAND_TRUCK` | `CDL_HEAVY_PLOW` | **Yes** | Traction aggregate spreading on cold interior grades and intersections. |
| `ROTARY_SNOW_BLOWER` | `ROTARY_BLOWER` | **Yes** (if endorsed) | Deep drift cutting and avalanche debris removal *after* slide path clearance. |
| `BRINE_TANKER_TRUCK` | `HAZMAT_TANKER` | **Yes** (if endorsed) | Bulk liquid brine pre-treatment and inter-depot nurse-tank transfers. |
| `MOTOR_GRADER` | `HEAVY_GRADER` | **Yes** (if endorsed) | Hardpack ice blading and gravel/ice surface planing. |
| `WHEEL_LOADER` | `YARD_LOADER` | **Yes** (if endorsed) | Salt dome loading and depot yard snow stacking. |
| `M101_AVALANCHE_RIG` | `AVALANCHE_ARTILLERY` | **NO — `STATE_FTE` ONLY** | **High-Risk Restricted:** Carries/positions 105mm M101A1 howitzer systems. Contractors are strictly prohibited from operating or crewing artillery rigs. |
| `ICE_PENETRATING_RADAR_TRUCK` | `ICE_ROAD_INSPECTOR` | **NO — `STATE_FTE` ONLY** | **High-Risk Restricted:** Conducts Ground-Penetrating Radar (`GPR`) and core-drill river/sea ice weight certifications. Contractors may not certify ice crossings. |
| `SUPERVISOR_PICKUP` | `STANDARD_DRIVER` | **Yes** | Corridor patrol, crew relief shuttle, and surface checks. |
| `VARIABLE_MESSAGE_TRAILER` | `STANDARD_DRIVER` | **Yes** | Towable solar highway closure and hazard matrix sign boards. |

---

## 4. 2026 Environmental & De-Icing Chemical Application Standards

To comply with state cold-water salmon habitat protections and federal environmental grant covenants, **unblended `35% Calcium Chloride (CaCl2)` liquid solution (`LEGACY_CACL2_35PCT`) is banned from roadway application**.

### 4.1 Approved De-Icing Rates per Directional Lane-Mile

All stations must apply only `SOLID_SALT_NACL` and blended `LIQUID_BRINE_23_7` (`23% NaCl + 7% MgCl2` corrosion-inhibited brine) according to active snowfall intensity:

| Storm Intensity Tier | Snowfall Rate Criteria | Solid Road Salt (`SOLID_SALT_NACL`) | Blended Liquid Brine (`LIQUID_BRINE_23_7`) |
| :--- | :--- | :--- | :--- |
| **Standard Winter Event** | `< 2.0 inches / hour` | **`250 lbs` per lane-mile** (`0.125 tons` / lane-mile) | **`45 gallons` per lane-mile** |
| **Severe Blizzard / Whiteout** | `>= 2.0 inches / hour` *(or freezing rain / >50 mph ground blizzard)* | **`400 lbs` per lane-mile** (`0.200 tons` / lane-mile) | **`75 gallons` per lane-mile** |

- **Extreme Cold Cut-Off (`< -15°F` Pavement Temp):** Below `-15°F`, chemical chlorides lose eutectic effectiveness and risk refreeze glaze. Suspend liquid brine spraying and apply screened `TRACTION_SAND_AGG` at **`0.45 cubic yards` per lane-mile** on curves, bridge decks, and steep grades.

### 4.2 Quarantined Legacy Stock (`LEGACY_CACL2_35PCT`)

Several regional depots still hold quarantined tanks of legacy 2022 `35% CaCl2` (`is_approved_active_use = FALSE`) awaiting environmental hazmat pump-out.
- **Do not** count quarantined `LEGACY_CACL2_35PCT` gallons toward usable station liquid brine inventory during readiness checks.
- **Do not** apply `LEGACY_CACL2_35PCT` under any weather condition.

---

## 5. Corridor Weather Hold & Visibility Rules

When mountain pass stations (`ANC-02`, `ANC-03`, `FAI-03`, `FAI-04`, `JNU-01`, `JNU-02`, `JNU-03`, `KEN-02`, `KEN-04`, `VAL-01`) experience sustained whiteout conditions (visibility `< 100 feet` or wind gusts `>= 65 mph`) or active Avalanche Danger Tier `4-High` / `5-Extreme`:
1. Establish a coordinated highway traffic hold at designated gate mileposts before deploying rotary blowers into narrow rock cuts or slide runout zones.
2. Pair any `ROTARY_SNOW_BLOWER` operating in zero-visibility mountain passes with a trailing `HEAVY_TANDEM_PLOW` or `SUPERVISOR_PICKUP` running high-intensity amber/blue strobe beacons.
