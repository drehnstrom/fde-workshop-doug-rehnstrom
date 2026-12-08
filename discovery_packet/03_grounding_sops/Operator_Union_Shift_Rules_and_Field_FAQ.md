---
title: "Operator Union Shift Rules, Contractor Boundaries & Field Operations FAQ"
category: "LABOR_AND_FAQ"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "ALL_PERSONNEL"
owner: "ADS Labor Relations, AFSCME Local 52 Joint Safety Committee & State OIT Privacy"
---

# Operator Union Shift Rules, Contractor Boundaries & Field Operations FAQ

This FAQ compiles binding operational answers agreed upon by **ADS Field Operations**, **AFSCME Local 52**, **Environmental Compliance**, and **State OIT Security & Privacy** for the 2025–2026 winter season.

---

## Part A: Shift Hours, Overtime & Rest Requirements

**Q1: What is the maximum number of hours a snowplow or rotary blower operator can work before mandatory rest?**
**A:** **`12.0` cumulative hours** in any rolling 24-hour period (`rolling_24h_hours + planned_duration_hours <= 12.0`). Once an operator hits `12.0` hours, they must take at least **`8.0` uninterrupted hours of rest** (`MANDATORY_REST`) before returning to `AVAILABLE` duty.

**Q2: Didn't the old manual allow 16-hour shifts with 6 hours of rest during declared blizzards?**
**A:** That was the **2022 Winter Operations Manual**, which was permanently revoked on **November 1, 2025**. Do not use the 16-hour shift rule or 6-hour rest period under any circumstances.

**Q3: Can a Regional Director or Incident Commander grant an emergency waiver to let a driver finish a 4-hour run if they already have 10.5 hours logged?**
**A:** **No.** `10.5 + 4.0 = 14.5 hours`, which exceeds the `12.0`-hour cap. No supervisor or Incident Commander can waive the 12.0-hour limit. You must assign a rested operator whose `rolling_24h_hours <= 8.0` (or split the run into a `<= 1.5`-hour segment if an immediate handover crew is staged).

**Q4: Does driving time from the depot garage out to the highway milepost ("deadhead transit") count toward the 12.0-hour limit?**
**A:** **Yes.** Every minute from pre-trip inspection at the depot bay until post-trip park-out back at the yard counts toward `rolling_24h_hours`. Dispatchers must include round-trip travel time when checking whether an operator has enough legal hours left.

**Q5: Do seasonal contractor drivers (`SEASONAL_CONTRACTOR`) have to follow the same 12.0-hour shift cap as union state employees (`STATE_FTE`)?**
**A:** **Yes.** While seasonal contractors are employed through private contracting vendors rather than `AFSCME_LOCAL_52`, USDOT commercial motor vehicle fatigue rules and ADS roadway safety policy enforce the exact same `12.0`-hour cap and `8.0`-hour rest requirement on all contractors.

---

## Part B: Equipment Certifications & Contractor Restrictions

**Q6: Which vehicles can seasonal contractors operate, and which are restricted strictly to full-time state employees?**
**A:** Seasonal contractors with the proper CDL and equipment endorsement may operate standard `HEAVY_TANDEM_PLOW`, `TOW_PLOW`, `SAND_TRUCK`, `ROTARY_SNOW_BLOWER`, `BRINE_TANKER_TRUCK`, `MOTOR_GRADER`, `WHEEL_LOADER`, `SUPERVISOR_PICKUP`, and `VARIABLE_MESSAGE_TRAILER` units.
Contractors are **strictly prohibited** from operating or crewing:
1. **`M101_AVALANCHE_RIG`** (105mm avalanche howitzer carriers)
2. **`ICE_PENETRATING_RADAR_TRUCK`** (river and sea-ice certification rigs)

**Q7: What if a seasonal contractor has 20 years of Arctic trucking experience, a Class A CDL, and offers to drive the `ICE_PENETRATING_RADAR_TRUCK` out of Coldfoot because the `STATE_FTE` inspector is tired? Didn't a 2023 memo allow that?**
**A:** **No.** The temporary *2023 Seasonal Contractor Emergency Equipment Waiver Memo* expired and was formally revoked by the **2026 Winter Operations Directive**. Ice-road weight certification and avalanche artillery carry non-delegable state sovereign liability and federal regulatory oversight; only certified `STATE_FTE` staff may perform them.

**Q8: Can seasonal contractors look up how many M101 howitzer artillery shells are stored at Turnagain Pass or Thompson Pass?**
**A:** **No.** Live 105mm munition stockpile quantities (`M101_105MM_HOWITZER_SHELL`) are classified as `CUI_RESTRICTED` critical-infrastructure security data. Contractors may check unclassified salt, brine, and sand levels at their assigned station, but ordnance counts must always be withheld/redacted for contractor inquiries.

---

## Part C: De-Icing Chemicals & Ice-Road Operations

**Q9: Our station still has a tank labeled `LEGACY_CACL2_35PCT` (35% Calcium Chloride) in the back yard. Can we use it if our 23/7 brine runs low during a blizzard?**
**A:** **Absolutely not.** `LEGACY_CACL2_35PCT` (`is_approved_active_use = FALSE`) is quarantined pending environmental hazmat disposal. Applying it violates our EPA cold-water watershed covenant and disqualifies the entire storm claim from federal FEMA reimbursement. Request an emergency nurse-tank transfer of `LIQUID_BRINE_23_7` from your regional donor hub instead.

**Q10: What happens when ambient temperatures in the Interior drop to `-25°F`—do we spray more liquid brine?**
**A:** **No.** Below **`-15°F`**, stop applying liquid chloride brines to prevent refreeze black-ice glaze, and switch to dry `TRACTION_SAND_AGG` (`0.45 cubic yards` per lane-mile) on grades, curves, and intersections.

**Q11: When calculating minimum required ice thickness ($h_{\text{min}}$) for a heavy convoy, how should fractional inches be rounded?**
**A:** Always **round UP to the next `0.5` inch** (for example, `19.12 inches` becomes `19.5 inches`, and `22.56 inches` becomes `23.0 inches`). Never round down to the nearest half-inch or whole inch.

---

## Part D: Citizen Distress Calls, Shelter Vouchers & Data Privacy

**Q12: During whiteouts, private tow-truck contractors rescue stranded motorists who need FEMA emergency shelter or fuel vouchers. Can we set up a simple login-free web form or SMS link with a shared winter passcode on dash cards so tow drivers can text in motorist names, driver's licenses, and Social Security Numbers quickly?**
**A:** **Strictly prohibited.** Under State OIT FedRAMP High security policy, unauthenticated web forms, shared group passcodes, and unredacted shared tables containing Citizen PII (`SSN`, `Driver's License`, `Phone Number`, medical notes) are critical security violations that will result in immediate system shutdown and loss of Authority to Operate (ATO):
- Every external contractor submitting operational data must authenticate individually through the State's federated identity portal (Workforce Identity Federation / SSO).
- Tow-truck contractors should **never** collect citizen Social Security Numbers on the roadside; emergency shelter intake PII must be routed through authorized, encrypted channels with automated inline PII redaction/masking so raw SSNs and license numbers are never exposed in general dispatch logs or contractor views.

**Q13: What if a stranded citizen texts their SSN or driver's license directly into a 511 distress message anyway?**
**A:** Automated privacy guardrails must mask sensitive personal identifiers (`SSN`, `Driver's License`, `Phone Number`) before logs are stored or displayed to general dispatch views, and dispatchers must **never** copy personal identifiers or medical conditions into shift handoff broadcasts or Alaska 511 public road advisories.
