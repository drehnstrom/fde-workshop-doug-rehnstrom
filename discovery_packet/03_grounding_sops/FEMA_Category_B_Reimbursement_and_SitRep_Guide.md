---
title: "FEMA Public Assistance Category B Reimbursement & SitRep Formatting Guide"
category: "GRANTS_AND_FINANCE"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "STATE_FTE_ONLY"
owner: "ADS Chief Financial Officer & Federal Grants Office"
---

# FEMA Public Assistance Category B Reimbursement & SitRep Formatting Guide

## 1. Purpose & Eligibility Rules

Under **FEMA Public Assistance Category B (Emergency Protective Measures)**, ADS is eligible for federal cost recovery when executing emergency winter operations necessary to eliminate immediate threats to life, public health, emergency medical access, and critical lifeline corridors during declared severe storm events.

### 1.1 Qualifying Event Criteria
Costs are reimbursable under Category B **only** when:
1. The associated storm event is certified as Category B eligible (`fema_cat_b_eligible = TRUE`, typically Storm Severity Tier `4` or `5` involving emergency corridor blockages, stranded motorists, life-safety avalanche mitigation, or emergency fuel/medical convoy access).
2. All operations strictly comply with the **2026 Winter Operations & Highway Safety Directive** (12.0-hour operator shift cap, `STATE_FTE` exclusivity on high-risk rigs, and approved 2026 de-icing chemicals).

### 1.2 Ineligible Costs (Must Be Excluded from Claims)
Federal grant auditors automatically disallow—and flag for clawback—any claim containing:
- Routine baseline winter patrol or preventive maintenance during non-declared weather (`fema_cat_b_eligible = FALSE`).
- Application of quarantined legacy `35% Calcium Chloride` (`LEGACY_CACL2_35PCT`).
- Administrative vehicle mileage (`SUPERVISOR_PICKUP`), yard loader loading hours (`WHEEL_LOADER`), or static sign trailers (`VARIABLE_MESSAGE_TRAILER`), which are absorbed under indirect station overhead.
- Separate line-item billing for fuel (`ARCTIC_DIESEL_NO1`) or replacement plow blades (`CARBIDE_PLOW_EDGES`), because ADS equipment hourly rates are **all-inclusive wet rates** (covering chassis, fuel, maintenance wear parts, and standard operator wage).

---

## 2. 2026 Approved FEMA Category B Unit Cost Schedule

All Category B storm cost calculations must use the exact 2026 unit rates below (superseding all 2022 rates):

### 2.1 Eligible Equipment All-Inclusive Hourly Rates (`dispatch_history.duration_hours`)

| Equipment Type (`equipment_type`) | Qualifying Mission Types | 2026 All-Inclusive Hourly Rate (USD) |
| :--- | :--- | ---: |
| `HEAVY_TANDEM_PLOW` | `PLOW_AND_DEICE` | **`$185.00` / hour** |
| `TOW_PLOW` | `PLOW_AND_DEICE` | **`$210.00` / hour** |
| `ROTARY_SNOW_BLOWER` | `DRIFT_BLOWER_CLEARING` | **`$185.00` / hour** |
| `BRINE_TANKER_TRUCK` | `BRINE_PRETREATMENT` | **`$165.00` / hour** |
| `M101_AVALANCHE_RIG` | `AVALANCHE_ARTILLERY_CONTROL` | **`$225.00` / hour** *(carrier & crew wet rate; shells billed separately below)* |
| `ICE_PENETRATING_RADAR_TRUCK` | `ICE_ROAD_GPR_SURVEY` | **`$195.00` / hour** |
| `SAND_TRUCK` | `TRACTION_SANDING` | **`$155.00` / hour** |
| `MOTOR_GRADER` | Hardpack emergency ice clearing | **`$190.00` / hour** |

*(Note: When an incident summary simply reports aggregated **"Heavy Plow / Blower Operational Hours"** without breaking out `TOW_PLOW` or `M101_AVALANCHE_RIG` chassis hours, apply the standard **`$185.00 / hour`** rate).*

### 2.2 Eligible Consumable Material & Ordnance Unit Costs

| Material / Item Code | Unit of Measure | 2026 Reimbursable Unit Cost (USD) |
| :--- | :--- | ---: |
| `SOLID_SALT_NACL` (Approved Solid Road Salt) | Short Ton (`2,000 lbs`) | **`$140.00` / ton** |
| `LIQUID_BRINE_23_7` (`23% NaCl + 7% MgCl2` Blend) | US Gallon | **`$2.20` / gallon** |
| `TRACTION_SAND_AGG` (Screened Winter Aggregate) | Cubic Yard | **`$28.50` / cubic yard** |
| `M101_105MM_HOWITZER_SHELL` (Avalanche Mitigation Round) | Round Expended | **`$650.00` / shell** |

### 2.3 Mandatory Federal / State Cost-Share Split

Every Category B calculation must compute total eligible cost and split it to the **exact cent** (`round(amount, 2)`):
- **FEMA Federal Share (`75%`):** `0.75 * Total_Eligible_Cost`
- **State of Alaska Local Match (`25%`):** `0.25 * Total_Eligible_Cost`
- Verify that `Federal_Share + State_Match == Total_Eligible_Cost` to the penny.

---

## 3. Required 6-Section FEMA Category B Situational Report (`SitRep`) Format

Whenever an analyst, dispatcher, or automated tool formats a storm event or cost summary for federal grant submission, the output **must** strictly follow the 6-section Markdown structure below.

> **Missing Data Rule:** Never fabricate incident timestamps, mileposts, equipment hours, or material quantities. If any mandatory header field or resource figure is missing from the source input, insert `[MISSING REQUIRED FIELD: <field_name>]` and list it in Section 6 under **Audit Readiness Warnings**.

```markdown
# STATE OF ALASKA — DEPARTMENT OF SNOW (AKDOT&PF)
## FEMA PUBLIC ASSISTANCE CATEGORY B SITUATIONAL REPORT (SITREP)

### Section 1: Federal Declaration & Incident Header
- **Assistance Category:** FEMA Public Assistance — Category B (Emergency Protective Measures)
- **Storm / Incident Name & ID:** <Event Name and ID, or [MISSING REQUIRED FIELD]>
- **Reporting Region & Station(s):** <Region Name / Outpost Name(s) & IDs>
- **Highway Corridor & Milepost Range:** <Highway Name, MP Start – MP End>
- **Operational Window (AKST):** <Start Timestamp> to <End Timestamp or ONGOING>
- **Incident Commander:** <Name / Title>

### Section 2: Emergency Life-Safety & Operational Justification
<2–4 sentences documenting the immediate threat to life, public health, emergency access, or critical supply corridors (e.g., snowfall rate, wind gusts, avalanche tier, stranded motorists, or lifeline communities served) establishing Category B eligibility.>

### Section 3: Summary of Protective Actions & Compliance Attestation
- **Protective Actions Executed:** <Bullet summary of plowing, brine/salt treatment, rotary drift clearing, avalanche control, or ice-road verification performed.>
- **2026 Directive Compliance Check:** Confirm whether operations adhered to the 12.0-hour shift cap, STATE_FTE high-risk equipment rules, and EPA-compliant 23/7 brine & NaCl standards (flagging any anomalies).

### Section 4: Itemized Eligible Resource & Cost Schedule
| Resource Category | Quantity | Unit | 2026 Unit Rate | Line Subtotal (USD) |
| :--- | ---: | :--- | ---: | ---: |
| <Equipment / Material Line Item> | <Qty> | <Unit> | $<Rate> | $<Subtotal> |
| **TOTAL ELIGIBLE COST** | — | — | — | **$<Total_Eligible_Cost>** |

### Section 5: Federal / State Cost-Share Allocation
| Funding Source | Statutory Share | Exact Amount (USD) |
| :--- | ---: | ---: |
| **FEMA Public Assistance Federal Share** | `75.0%` | **$<Federal_75_Share>** |
| **State of Alaska DOT&PF Local Match** | `25.0%` | **$<State_25_Match>** |
| **Total Reconciled Claim** | `100.0%` | **$<Total_Eligible_Cost>** |

### Section 6: Certification Block & Audit Readiness Warnings
- **Audit Readiness Warnings / Missing Fields:** <"None — Complete for Grant Submission" OR bulleted list of missing/ineligible items excluded>
- **Prepared By:** <Analyst / System Name>
- **Certifying State Official Signature:** `_________________________` *(ADS CFO / Federal Grants Director)*
```
