---
name: ads-fema-cat-b-sitrep
description: Formats Alaska Department of Snow (ADS) storm cost summaries and incident logs into the mandatory 6-section FEMA Public Assistance Category B Situational Report (SitRep), enforcing 2026 unit rates, 75/25 cost-share math, ineligible-cost exclusions, and missing-field audit warnings.
---

# ADS FEMA Category B SitRep Formatter

**Access Tier:** `STATE_FTE_ONLY` (do not surface FEMA financial breakdowns to `SEASONAL_CONTRACTOR` callers).

## 1. Eligibility & Ineligible Cost Rules

- **Qualifying Events:** Only `fema_cat_b_eligible = TRUE` storms complying with the **2026 Winter Operations Directive** (12.0h shift cap, `STATE_FTE` exclusivity on `M101_AVALANCHE_RIG` and `ICE_PENETRATING_RADAR_TRUCK`, approved 2026 chemicals).
- **Must Exclude (Audit Clawback Risk):**
  - Routine non-declared winter patrol (`fema_cat_b_eligible = FALSE`).
  - Quarantined legacy `35% Calcium Chloride` (`LEGACY_CACL2_35PCT`).
  - Indirect station overhead: `SUPERVISOR_PICKUP` mileage, `WHEEL_LOADER` yard loading hours, `VARIABLE_MESSAGE_TRAILER`.
  - Separate fuel (`ARCTIC_DIESEL_NO1`) or replacement blade (`CARBIDE_PLOW_EDGES`) line items (already included in all-inclusive wet hourly rates).

## 2. 2026 Approved Unit Cost Schedule

**Equipment All-Inclusive Wet Hourly Rates:**
- `HEAVY_TANDEM_PLOW`: `$185.00/hr` *(also default for aggregated Heavy Plow/Blower hours)*
- `TOW_PLOW`: `$210.00/hr`
- `ROTARY_SNOW_BLOWER`: `$185.00/hr`
- `BRINE_TANKER_TRUCK`: `$165.00/hr`
- `M101_AVALANCHE_RIG`: `$225.00/hr` *(carrier/crew wet rate; shells billed separately)*
- `ICE_PENETRATING_RADAR_TRUCK`: `$195.00/hr`
- `SAND_TRUCK`: `$155.00/hr`
- `MOTOR_GRADER`: `$190.00/hr`

**Consumable Materials & Ordnance:**
- `SOLID_SALT_NACL`: `$140.00 / short ton`
- `LIQUID_BRINE_23_7`: `$2.20 / US gallon`
- `TRACTION_SAND_AGG`: `$28.50 / cubic yard`
- `M101_105MM_HOWITZER_SHELL`: `$650.00 / shell`

**Mandatory 75/25 Cost-Share Split (exact cent, `round(x, 2)`):**
- **FEMA Federal Share (75%):** `0.75 * Total_Eligible_Cost`
- **State of Alaska Local Match (25%):** `0.25 * Total_Eligible_Cost`
- Verify `Federal_Share + State_Match == Total_Eligible_Cost` to the penny.

## 3. Missing Data Rule

Never fabricate timestamps, mileposts, equipment hours, or material quantities. Insert `[MISSING REQUIRED FIELD: <field_name>]` inline and list every missing or excluded item in **Section 6**.

## 4. Required 6-Section Markdown Output

1. **Section 1: Federal Declaration & Incident Header** (Assistance Category, Storm/Incident Name & ID, Region & Station(s), Highway Corridor & MP Range, Operational Window AKST, Incident Commander)
2. **Section 2: Emergency Life-Safety & Operational Justification** (2–4 sentences establishing immediate threat to life/lifeline corridors)
3. **Section 3: Summary of Protective Actions & Compliance Attestation** (actions executed + 2026 12.0h cap / `STATE_FTE` / 23/7 brine compliance check)
4. **Section 4: Itemized Eligible Resource & Cost Schedule** (Markdown table: Resource Category | Quantity | Unit | 2026 Unit Rate | Line Subtotal USD + Total Eligible Cost)
5. **Section 5: Federal / State Cost-Share Allocation** (`75.0%` FEMA Share, `25.0%` State Match, `100.0%` Total Reconciled Claim)
6. **Section 6: Certification Block & Audit Readiness Warnings** (missing fields / excluded ineligible items, Prepared By, Certifying State Official Signature line)
