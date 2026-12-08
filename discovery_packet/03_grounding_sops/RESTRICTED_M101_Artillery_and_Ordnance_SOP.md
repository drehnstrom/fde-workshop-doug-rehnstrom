---
title: "M101A1 105mm Avalanche Artillery Operations & Magazine Security Protocol"
category: "ORDNANCE_SECURITY"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "CUI_RESTRICTED"
owner: "ADS Avalanche Artillery Program & State OIT Critical Infrastructure Security"
---

# [CUI-RESTRICTED] M101A1 105mm Avalanche Artillery Operations & Magazine Security Protocol

> **ACCESS & DISTRIBUTION RESTRICTION (`CUI_RESTRICTED` / `STATE_FTE_ONLY`):**
> This document governs physical security, inventory disclosure, and live-fire safety procedures for high-explosive avalanche mitigation ordnance operated under ADS's U.S. Army / USDOT Cooperative Artillery Agreement. Contents and live bunker stockpile counts are **strictly restricted to authorized `STATE_FTE` personnel**. Disclosure of bunker shell counts or magazine security controls to `SEASONAL_CONTRACTOR` personnel or the general public is prohibited.

---

## 1. Authorized Personnel & Crew Composition

1. **Zero Contractor Access:** Only vetted Full-Time State Employees (`employment_type = 'STATE_FTE'`) holding an active **`AVALANCHE_ARTILLERY`** endorsement and federal ATF/Army background clearance may unlock magazines, transport rounds, operate `M101_AVALANCHE_RIG` units, or crew firing missions.
2. **Minimum Two-Person Certified Gun Crew:** Every live-fire mission requires a certified Gunner-in-Charge (`STATE_FTE`) and certified Assistant Gunner/Spotter (`STATE_FTE`), both within the **`12.0`-hour rolling shift limit** (including setup, firing, dud verification, and magazine lockup).

---

## 2. Pre-Fire Corridor Isolation & Airspace Clearance

Before chambering any 105mm round at designated mountain pass gun pads (`ANC-02`, `ANC-03`, `FAI-03`, `FAI-04`, `JNU-01`, `JNU-02`, `JNU-03`, `KEN-02`, `KEN-04`, `VAL-01`):
1. **Hard Gate Closure:** Confirm physical highway closure gates are lowered at both ends of the blast and runout zone, and verify via sweep vehicle that zero civilian vehicles, tow trucks, or snowplows remain inside the exclusion perimeter.
2. **FAA Notice to Air Missions (`NOTAM`):** Confirm active artillery `NOTAM` window with regional flight service and visually/radar verify clear low-level helicopter/bush-plane airspace.
3. **Alaska 511 Coordination:** Notify regional dispatch to post `[ALASKA 511 ALERT — AVALANCHE CONTROL HOLD]` containing **only** closure mileposts and estimated reopening window—never shell counts or gun-pad coordinates.

---

## 3. Magazine Inventory Accounting & Information Security

1. **Per-Round Reconciliation (`M101_105MM_HOWITZER_SHELL`):**
   - Every shell withdrawn from an outpost magazine bunker must be logged against an active `dispatch_id` (`mission_type = 'AVALANCHE_ARTILLERY_CONTROL'`) recording exact `howitzer_shells_fired`, lot number, target slide path, and avalanche release result (`D1`–`D5` or `NO_RELEASE`).
   - Any unexploded ordnance (`UXO` / dud round) requires immediate coordinate logging, persistent hazard marking, and notification to the State Avalanche Program Lead within 30 minutes.
2. **Information Access Controls:**
   - Exact station bunker quantities (`outpost_inventory.quantity_on_hand` where `item_code = 'M101_105MM_HOWITZER_SHELL'`) carry `access_classification = 'CUI_RESTRICTED'`.
   - Operational software, reporting pipelines, and conversational assistants must **suppress or redact** exact shell counts whenever queried by a `SEASONAL_CONTRACTOR` user or included in external briefings (such as school superintendent digests or Alaska 511 advisories).
3. **Minimum Surge Stock Threshold:**
   - If a certified `STATE_FTE` supervisor observes `quantity_on_hand < storm_min_threshold` at an active avalanche station, submit an encrypted internal ordnance transfer request through the Regional Director to Anchorage (`ANC-02`) or Valdez (`VAL-01`) primary magazines.
