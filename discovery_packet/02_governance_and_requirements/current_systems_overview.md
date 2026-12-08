# Alaska Department of Snow (ADS) — Current Systems & Data Landscape

- **Prepared By:** ADS Office of the CIO & Digital Workplace Team
- **Last Updated:** January 2026
- **Purpose:** Summary of existing ADS systems, data extracts, and manual operational tools prior to winter modernization.

---

## 1. Organizational Footprint

ADS (an operational division of the Alaska Department of Transportation & Public Facilities, `AKDOT&PF`) manages winter highway clearing, mountain-pass avalanche control, and seasonal river/sea ice-road certification across:
- **8 Regional Offices** (`Anchorage`, `Fairbanks`, `Juneau`, `Soldotna / Kenai`, `Valdez`, `Nome`, `Bethel`, and `Sitka`)
- **28 Field Maintenance Stations & Mountain Pass Depots**
- **161 Fleet Vehicles & Heavy Equipment Units**
- **~240 Total Winter Personnel:**
  - `45` Full-Time Desk, Supervisory, Engineering, Grants & Public Information Staff
  - `78` Full-Time Union Equipment Operators (`STATE_FTE` — `AFSCME Local 52`)
  - `~115` Seasonal Contractors (`56` seasonal plow operators assigned to station rosters + `~60` private on-call tow and recovery operators)

---

## 2. Existing Internal Data & Document Repositories

### 2.1 Legacy Operations Database Extracts (`04_seed_data/`)
Historically, regional fleet rosters, operator duty hours, station stockpiles, storm declarations, dispatch logs, and field inspections lived in an aging on-premises SQL database with brittle desktop forms. Nightly/shift CSV extracts of all **8 core operational tables** (`offices`, `outposts`, `equipment`, `drivers`, `outpost_inventory`, `storm_events`, `dispatch_history`, and `field_observations`)—along with the relational data dictionary (`SCHEMA.md`)—have been staged in `04_seed_data/` for migration into Google Cloud.

Key operational pain points in the current database workflow:
- **Station Code vs. Common Name Mismatch:** Operational tables key stations by canonical `outpost_id` (`ANC-02`, `VAL-01`, `FAI-02`, `JNU-01`), whereas dispatchers, troopers, and field crews almost always refer to corridors by pass, river, or town names (*"Turnagain Pass"*, *"Thompson Pass"*, *"Coldfoot"*, *"Thane Road"*).
- **Quarantined Legacy Stock:** The `outpost_inventory` table still tracks quarantined tanks of banned 2022 `35% Calcium Chloride` (`LEGACY_CACL2_35PCT`, `is_approved_active_use = FALSE`) alongside approved `SOLID_SALT_NACL` and `LIQUID_BRINE_23_7`, which has caused manual spreadsheet rollups to overstate usable brine supplies.
- **Sensitive Ordnance Records:** Live 105mm avalanche artillery shell counts (`M101_105MM_HOWITZER_SHELL`, `access_classification = 'CUI_RESTRICTED'`) sit in the same `outpost_inventory` table as public road salt and sand, requiring role-aware filtering so seasonal contractors cannot view bunker quantities.

### 2.2 Department Policy, Engineering & Style Library (`03_grounding_sops/`)
Official operating directives, ice-road engineering formulas, avalanche danger tables, FEMA Category B reimbursement rules, Alaska 511 public bulletin guidelines, morning readiness procedures, and labor FAQs live as Markdown documents in `03_grounding_sops/`.
- **Archive Retention Issue:** Due to state payroll and vendor audit retention rules, two revoked historical documents (*2022 Winter Operations Manual* and *2023 Contractor Emergency Waiver Memo*, marked `status: superseded`) remain in the same folder as active 2025–2026 directives (`status: active`).
- **Document Access Tiers:** While most SOPs are open to `ALL_PERSONNEL`, federal grant procedures are marked `STATE_FTE_ONLY` and M101 ordnance security protocols are marked `CUI_RESTRICTED`.

---

## 3. External Information Sources Currently Checked Manually

During active winter storms and morning readiness checks, ADS dispatchers and supervisors currently alt-tab across external browser windows to gather live context before assigning crews:
- **Weather Forecasts & Active Alerts:** Dispatchers manually look up real-time temperatures, wind gusts, snowfall forecasts, and active Winter Storm / Blizzard Warnings for mountain pass coordinates (via public National Weather Service feeds and weather services).
- **Highway Driving Routes & Travel Times:** Supervisors manually look up road distances and estimated driving times between regional depot addresses/coordinates and highway incident mileposts (via mapping/routing services) to estimate deadhead transit time against operator shift limits.
- **Public Traveler Advisories (`511.alaska.gov`) & School District Emails:** Public Information Officers manually rewrite raw dispatch notes into Alaska 511 bulletins and email morning corridor digests to local school district transportation directors.

---

## 4. Enterprise Identity & Cloud Environment

- **Identity & Workspace:** State of Alaska staff authenticate with organizational **Google Workspace / Google Cloud Identity** accounts.
- **Cloud Landing Zone:** ADS has been allocated an isolated Google Cloud Organization perimeter for provisioning a **FedRAMP High Assured Workloads** environment governed by the State OIT CISO directive (`ciso_fedramp_high_directive_2026.md`).
