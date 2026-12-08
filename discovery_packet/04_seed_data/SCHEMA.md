# Alaska Department of Snow (ADS) — Operational Database Schema

## 1. Dataset Overview & Conventions

This document defines the relational schema for the ADS Winter Operations dataset (`8` tables).

- **Default Snapshot Timestamp:** `2026-01-15 06:00:00-09:00` (`January 15, 2026 at 06:00 AM AKST`), unless regenerated with `--today` or `--snapshot-date`.
  - Historical storm, dispatch, and field-observation records span roughly 75 days leading up to the snapshot timestamp.
  - Overnight and active storm records represent activity across the preceding 16–20 hours up to the 06:00 AM shift change.
- **Timestamps & Dates:**
  - `TIMESTAMP` columns use ISO-8601 format with explicit Alaska Standard Time offset (`YYYY-MM-DD HH:MM:SS-09:00`).
  - `DATE` columns use `YYYY-MM-DD`.
- **Nulls & Booleans:**
  - Empty CSV fields (`""`) represent SQL `NULL` (for example, `end_ts` on an `ACTIVE` storm, `completed_ts` on an `IN_PROGRESS` dispatch, or `contractor_vendor` for full-time state employees).
  - Boolean columns use `TRUE` and `FALSE`.
- **Multi-Value String Columns:**
  - `outposts.corridor_aliases` and `drivers.certifications` store semicolon-delimited values (`;`) so CSV commas never collide with list delimiters.

---

## 2. Entity-Relationship Diagram

```mermaid
erDiagram
    OFFICES ||--o{ OUTPOSTS : manages
    OFFICES ||--o{ STORM_EVENTS : coordinates
    OUTPOSTS ||--o{ EQUIPMENT : houses
    OUTPOSTS ||--o{ DRIVERS : staffs
    OUTPOSTS ||--o{ OUTPOST_INVENTORY : stocks
    OUTPOSTS ||--o{ DISPATCH_HISTORY : originates
    OUTPOSTS ||--o{ FIELD_OBSERVATIONS : logs
    STORM_EVENTS ||--o{ DISPATCH_HISTORY : triggers
    EQUIPMENT ||--o{ DISPATCH_HISTORY : assigned_to
    DRIVERS ||--o{ DISPATCH_HISTORY : operates
    DRIVERS ||--o{ FIELD_OBSERVATIONS : records

    OFFICES {
        STRING office_id PK
        STRING region_code
        STRING region_name
        FLOAT64 latitude
        FLOAT64 longitude
    }
    OUTPOSTS {
        STRING outpost_id PK
        STRING office_id FK
        STRING outpost_name
        STRING primary_highway
        FLOAT64 latitude
        FLOAT64 longitude
        STRING school_district_served
        STRING current_posture
    }
    EQUIPMENT {
        STRING equipment_id PK
        STRING assigned_outpost_id FK
        STRING equipment_type
        FLOAT64 gvw_tons
        BOOL requires_fte_operator
        STRING equipment_status
    }
    DRIVERS {
        STRING driver_id PK
        STRING home_outpost_id FK
        STRING employment_type
        STRING certifications
        STRING duty_status
        FLOAT64 rolling_24h_hours
    }
    OUTPOST_INVENTORY {
        STRING inventory_id PK
        STRING outpost_id FK
        STRING item_code
        FLOAT64 quantity_on_hand
        FLOAT64 storm_min_threshold
        STRING access_classification
        BOOL is_approved_active_use
    }
    STORM_EVENTS {
        STRING storm_event_id PK
        STRING primary_office_id FK
        INT64 severity_tier
        STRING status
        BOOL fema_cat_b_eligible
    }
    DISPATCH_HISTORY {
        STRING dispatch_id PK
        STRING storm_event_id FK
        STRING outpost_id FK
        STRING equipment_id FK
        STRING driver_id FK
        STRING mission_type
        FLOAT64 duration_hours
        STRING dispatch_status
    }
    FIELD_OBSERVATIONS {
        STRING observation_id PK
        STRING outpost_id FK
        STRING observer_driver_id FK
        STRING observation_type
        FLOAT64 ice_thickness_in
        STRING ice_quality_type
        STRING temp_72h_regime
    }
```

---

## 3. Table Definitions

### 3.1 `offices` (`offices.csv`)
Regional ADS / AKDOT&PF headquarters responsible for budget oversight, incident command, and multi-station logistics.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `office_id` | `STRING` | **PK**, `NOT NULL` | Regional office identifier (e.g., `OFF-ANC`, `OFF-FAI`, `OFF-VAL`). |
| `region_code` | `STRING` | `NOT NULL` | Three-letter region code (`ANC`, `FAI`, `JNU`, `KEN`, `VAL`, `NOM`, `BET`, `SIT`). |
| `region_name` | `STRING` | `NOT NULL` | Official geographic district or region name. |
| `office_name` | `STRING` | `NOT NULL` | Facility title. |
| `street_address` | `STRING` | `NOT NULL` | Physical street or highway milepost address. |
| `city` | `STRING` | `NOT NULL` | Municipality name. |
| `state` | `STRING` | `NOT NULL` | Two-letter state code (`AK`). |
| `zip_code` | `STRING` | `NOT NULL` | Five-digit postal code. |
| `latitude` | `FLOAT64` | `NOT NULL` | WGS84 latitude in decimal degrees. |
| `longitude` | `FLOAT64` | `NOT NULL` | WGS84 longitude in decimal degrees. |
| `timezone` | `STRING` | `NOT NULL` | IANA timezone identifier (e.g., `America/Anchorage`, `America/Juneau`). |
| `regional_director` | `STRING` | `NOT NULL` | State email address of the regional director. |
| `dispatch_phone` | `STRING` | `NOT NULL` | 24/7 regional dispatch desk telephone number. |
| `cost_center_code` | `STRING` | `NOT NULL` | Accounting cost-center code. |
| `annual_winter_budget_usd` | `INT64` | `NOT NULL` | Allocated winter operations budget in USD. |

---

### 3.2 `outposts` (`outposts.csv`)
Field maintenance depots, mountain pass stations, and seasonal river/sea ice-road hubs.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `outpost_id` | `STRING` | **PK**, `NOT NULL` | Canonical station identifier (e.g., `ANC-02`, `VAL-01`, `FAI-02`). |
| `office_id` | `STRING` | **FK** -> `offices.office_id` | Parent regional office. |
| `outpost_name` | `STRING` | `NOT NULL` | Official maintenance station name. |
| `corridor_aliases` | `STRING` | `NOT NULL` | Semicolon-delimited informal pass, valley, or town names commonly used by dispatchers (e.g., `Turnagain Pass;Portage Valley;Girdwood`). |
| `primary_highway` | `STRING` | `NOT NULL` | Primary state highway or seasonal ice road maintained. |
| `milepost_start` | `FLOAT64` | `NOT NULL` | Starting highway milepost of the station's primary sector. |
| `milepost_end` | `FLOAT64` | `NOT NULL` | Ending highway milepost of the station's primary sector. |
| `lane_miles_maintained` | `FLOAT64` | `NOT NULL` | Total directional lane-miles maintained by this station. |
| `street_or_milepost` | `STRING` | `NOT NULL` | Physical street address or highway milepost of the depot yard. |
| `nearest_community` | `STRING` | `NOT NULL` | Nearest town, city, or village for routing and weather lookups. |
| `latitude` | `FLOAT64` | `NOT NULL` | WGS84 latitude of the station in decimal degrees. |
| `longitude` | `FLOAT64` | `NOT NULL` | WGS84 longitude of the station in decimal degrees. |
| `elevation_ft` | `INT64` | `NOT NULL` | Station elevation above sea level in feet. |
| `school_district_served` | `STRING` | `NOT NULL` | Public school district whose bus corridors depend on this station. |
| `has_avalanche_zone` | `BOOL` | `NOT NULL` | `TRUE` if the station manages active highway avalanche paths and artillery pads. |
| `is_ice_road_hub` | `BOOL` | `NOT NULL` | `TRUE` if the station constructs or certifies seasonal river/sea ice crossings. |
| `garage_bays` | `INT64` | `NOT NULL` | Heated heavy-equipment bays at the depot. |
| `has_brine_maker` | `BOOL` | `NOT NULL` | `TRUE` if the station has an on-site liquid brine mixing plant. |
| `current_posture` | `STRING` | `NOT NULL` | Operational status: `NORMAL`, `STORM_SURGE`, or `RESUPPLY_ALERT`. |

---

### 3.3 `equipment` (`equipment.csv`)
State-owned winter response fleet, specialized engineering rigs, and yard/shop support machinery.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `equipment_id` | `STRING` | **PK**, `NOT NULL` | Fleet unit identifier (e.g., `PLW-ANC-01-01`, `ART-ANC-02-05`, `ICE-FAI-02-04`). |
| `state_asset_tag` | `STRING` | `NOT NULL` | State property inventory tag (`AKDOT-xxxx`). |
| `assigned_outpost_id` | `STRING` | **FK** -> `outposts.outpost_id` | Station where the unit is currently domiciled. |
| `equipment_type` | `STRING` | `NOT NULL` | `HEAVY_TANDEM_PLOW`, `TOW_PLOW`, `ROTARY_SNOW_BLOWER`, `BRINE_TANKER_TRUCK`, `M101_AVALANCHE_RIG`, `ICE_PENETRATING_RADAR_TRUCK`, `MOTOR_GRADER`, `WHEEL_LOADER`, `SAND_TRUCK`, `SUPERVISOR_PICKUP`, or `VARIABLE_MESSAGE_TRAILER`. |
| `make` | `STRING` | `NOT NULL` | Manufacturer name. |
| `model` | `STRING` | `NOT NULL` | Vehicle or equipment model. |
| `model_year` | `INT64` | `NOT NULL` | Model year. |
| `gvw_tons` | `FLOAT64` | `NOT NULL` | Loaded Gross Vehicle Weight in short tons (used when checking bridge and ice-road weight limits). |
| `plow_blade_width_ft` | `FLOAT64` | `NOT NULL` | Clearing width in feet (`0.0` for non-bladed tankers, artillery carriers, or radar rigs). |
| `requires_fte_operator` | `BOOL` | `NOT NULL` | `TRUE` if department safety rules restrict operation to full-time state employees (`STATE_FTE`). |
| `required_certification` | `STRING` | `NOT NULL` | Operator qualification code required to operate this unit (`CDL_HEAVY_PLOW`, `ROTARY_BLOWER`, `HAZMAT_TANKER`, `AVALANCHE_ARTILLERY`, `ICE_ROAD_INSPECTOR`, `HEAVY_GRADER`, `YARD_LOADER`, `STANDARD_DRIVER`). |
| `equipment_status` | `STRING` | `NOT NULL` | `AVAILABLE`, `DISPATCHED`, `IN_MAINTENANCE`, or `SEASONAL_RESERVE`. |
| `odometer_miles` | `INT64` | `NOT NULL` | Cumulative chassis mileage (`0` for towed trailers). |
| `fuel_level_pct` | `INT64` | `NOT NULL` | Current fuel tank percentage (`0`–`100`). |
| `last_service_date` | `DATE` | `NOT NULL` | Date of last preventive maintenance inspection. |
| `yard_location` | `STRING` | `NOT NULL` | Current garage bay, yard pad, shop lift, or active highway corridor. |

---

### 3.4 `drivers` (`drivers.csv`)
Full-time state operators and seasonal contractor drivers assigned across ADS maintenance stations.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `driver_id` | `STRING` | **PK**, `NOT NULL` | Operator identifier (`DRV-001` .. `DRV-134`). |
| `employee_number` | `STRING` | `NOT NULL` | State HR or contractor badge number (`AK-xxxxx`). |
| `first_name` | `STRING` | `NOT NULL` | Operator first name. |
| `last_name` | `STRING` | `NOT NULL` | Operator last name. |
| `employment_type` | `STRING` | `NOT NULL` | `STATE_FTE` (Full-Time State Employee) or `SEASONAL_CONTRACTOR`. |
| `contractor_vendor` | `STRING` | `NULLABLE` | Contracting company name when `employment_type = 'SEASONAL_CONTRACTOR'`; `NULL` for `STATE_FTE`. |
| `home_outpost_id` | `STRING` | **FK** -> `outposts.outpost_id` | Assigned home maintenance station. |
| `union_local` | `STRING` | `NOT NULL` | `AFSCME_LOCAL_52` for union-represented state employees; `NONE` for seasonal contractors. |
| `cdl_class` | `STRING` | `NOT NULL` | Commercial Driver's License class (`CLASS_A` or `CLASS_B`). |
| `certifications` | `STRING` | `NOT NULL` | Semicolon-delimited list of active equipment/safety endorsements matching `equipment.required_certification`. |
| `duty_status` | `STRING` | `NOT NULL` | `AVAILABLE`, `ON_DISPATCH`, `MANDATORY_REST`, `OFF_DUTY`, or `ON_LEAVE`. |
| `rolling_24h_hours` | `FLOAT64` | `NOT NULL` | Cumulative hours worked in the current rolling 24-hour window as of snapshot time. |
| `last_shift_end_ts` | `TIMESTAMP` | `NULLABLE` | Timestamp when the operator's previous shift ended (`NULL` if currently `ON_DISPATCH`). |
| `radio_callsign` | `STRING` | `NOT NULL` | VHF highway dispatch callsign. |
| `hire_date` | `DATE` | `NOT NULL` | Original state hire date or current winter-season onboarding date. |

---

### 3.5 `outpost_inventory` (`outpost_inventory.csv`)
Material, fuel, parts, and avalanche munition stockpiles tracked per station.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `inventory_id` | `STRING` | **PK**, `NOT NULL` | Stockpile record identifier (`INV-0001` .. `INV-0155`). |
| `outpost_id` | `STRING` | **FK** -> `outposts.outpost_id` | Station holding the stockpile. |
| `item_code` | `STRING` | `NOT NULL` | Standardized material code: `SOLID_SALT_NACL`, `LIQUID_BRINE_23_7`, `TRACTION_SAND_AGG`, `ARCTIC_DIESEL_NO1`, `CARBIDE_PLOW_EDGES`, `M101_105MM_HOWITZER_SHELL`, or `LEGACY_CACL2_35PCT`. |
| `item_name` | `STRING` | `NOT NULL` | Human-readable material description. |
| `item_category` | `STRING` | `NOT NULL` | `DEICING_SOLID`, `DEICING_LIQUID`, `ABRASIVE`, `FUEL`, `PARTS`, or `AVALANCHE_ORDNANCE`. |
| `unit_of_measure` | `STRING` | `NOT NULL` | `TONS`, `GALLONS`, `CUBIC_YARDS`, `SETS`, or `ROUNDS`. |
| `quantity_on_hand` | `FLOAT64` | `NOT NULL` | Current physical stock available at the station. |
| `storm_min_threshold` | `FLOAT64` | `NOT NULL` | Minimum safety stock required entering a storm cycle (`quantity_on_hand < storm_min_threshold` indicates a resupply shortfall). |
| `max_storage_capacity` | `FLOAT64` | `NOT NULL` | Maximum dome, tank, or bunker capacity at the station. |
| `unit_cost_usd` | `FLOAT64` | `NOT NULL` | Replacement / reimbursement unit cost in USD. |
| `access_classification` | `STRING` | `NOT NULL` | Data sensitivity tier: `PUBLIC_OPERATIONAL`, `INTERNAL_ONLY`, or `CUI_RESTRICTED` (critical-infrastructure ordnance counts restricted to authorized state employees). |
| `is_approved_active_use` | `BOOL` | `NOT NULL` | `TRUE` for active approved materials; `FALSE` for quarantined legacy stock awaiting disposal (such as `LEGACY_CACL2_35PCT`). |
| `last_counted_ts` | `TIMESTAMP` | `NOT NULL` | Timestamp of the most recent physical gauge or bunker count. |

---

### 3.6 `storm_events` (`storm_events.csv`)
Named regional winter weather events tracked for operational command and federal disaster cost recovery.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `storm_event_id` | `STRING` | **PK**, `NOT NULL` | Storm event identifier (`STM-2026-001` .. `STM-2026-026`). |
| `event_name` | `STRING` | `NOT NULL` | Descriptive storm event name. |
| `primary_office_id` | `STRING` | **FK** -> `offices.office_id` | Lead regional headquarters coordinating the response. |
| `severity_tier` | `INT64` | `NOT NULL` | ADS storm intensity scale (`1` = Minor Advisory through `5` = Extreme Corridor Closure). |
| `start_ts` | `TIMESTAMP` | `NOT NULL` | Event declaration start timestamp. |
| `end_ts` | `TIMESTAMP` | `NULLABLE` | Event conclusion timestamp (`NULL` while `status = 'ACTIVE'`). |
| `status` | `STRING` | `NOT NULL` | `ACTIVE`, `RECOVERY`, or `CLOSED`. |
| `peak_snowfall_rate_in_hr` | `FLOAT64` | `NOT NULL` | Peak recorded snowfall rate in inches per hour. |
| `peak_wind_gust_mph` | `INT64` | `NOT NULL` | Peak recorded wind gust in miles per hour. |
| `min_temp_f` | `INT64` | `NOT NULL` | Minimum ambient temperature in degrees Fahrenheit during the event. |
| `fema_cat_b_eligible` | `BOOL` | `NOT NULL` | `TRUE` if the storm meets emergency severity thresholds for FEMA Public Assistance Category B reimbursement. |
| `incident_commander` | `STRING` | `NOT NULL` | Designated Incident Commander on duty. |
| `summary_notes` | `STRING` | `NOT NULL` | High-level operational summary. |

---

### 3.7 `dispatch_history` (`dispatch_history.csv`)
Historical, overnight, and currently active equipment and operator dispatches.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `dispatch_id` | `STRING` | **PK**, `NOT NULL` | Dispatch log identifier (`DSP-0001` .. `DSP-0265`). |
| `storm_event_id` | `STRING` | **FK** -> `storm_events.storm_event_id` | Associated storm event. |
| `outpost_id` | `STRING` | **FK** -> `outposts.outpost_id` | Originating maintenance station. |
| `equipment_id` | `STRING` | **FK** -> `equipment.equipment_id` | Vehicle or rig dispatched. |
| `driver_id` | `STRING` | **FK** -> `drivers.driver_id` | Assigned operator. |
| `mission_type` | `STRING` | `NOT NULL` | `PLOW_AND_DEICE`, `BRINE_PRETREATMENT`, `DRIFT_BLOWER_CLEARING`, `AVALANCHE_ARTILLERY_CONTROL`, `ICE_ROAD_GPR_SURVEY`, or `TRACTION_SANDING`. |
| `highway_corridor` | `STRING` | `NOT NULL` | Highway or ice road worked. |
| `milepost_from` | `FLOAT64` | `NOT NULL` | Starting milepost of the run. |
| `milepost_to` | `FLOAT64` | `NOT NULL` | Ending milepost of the run. |
| `lane_miles_treated` | `FLOAT64` | `NOT NULL` | Directional lane-miles cleared or treated (`0.0` for stationary artillery fire missions). |
| `dispatched_ts` | `TIMESTAMP` | `NOT NULL` | Departure timestamp. |
| `completed_ts` | `TIMESTAMP` | `NULLABLE` | Return/completion timestamp (`NULL` when `dispatch_status = 'IN_PROGRESS'`). |
| `duration_hours` | `FLOAT64` | `NOT NULL` | Actual duration (for completed runs) or planned mission duration (for `IN_PROGRESS` runs) in hours. |
| `dispatch_status` | `STRING` | `NOT NULL` | `COMPLETED` or `IN_PROGRESS`. |
| `salt_tons_applied` | `FLOAT64` | `NOT NULL` | Solid NaCl road salt spread during the run in tons. |
| `brine_gallons_applied` | `INT64` | `NOT NULL` | Approved 23/7 liquid brine sprayed during the run in gallons. |
| `sand_yards_applied` | `FLOAT64` | `NOT NULL` | Traction sand applied in cubic yards. |
| `howitzer_shells_fired` | `INT64` | `NOT NULL` | Number of 105mm avalanche mitigation shells expended. |
| `field_notes` | `STRING` | `NOT NULL` | Operator or dispatcher log summary. |

---

### 3.8 `field_observations` (`field_observations.csv`)
Field inspection logs covering river/sea ice-road core drillings, mountain pass snowpack stability pits, and highway surface patrols.

| Column | Type | Key / Null | Description |
| :--- | :--- | :--- | :--- |
| `observation_id` | `STRING` | **PK**, `NOT NULL` | Field observation identifier (`OBS-0001` .. `OBS-0068`). |
| `outpost_id` | `STRING` | **FK** -> `outposts.outpost_id` | Reporting maintenance station. |
| `observed_ts` | `TIMESTAMP` | `NOT NULL` | Timestamp when the field measurement was taken. |
| `observer_driver_id` | `STRING` | **FK** -> `drivers.driver_id` | Certified employee who recorded the observation. |
| `observation_type` | `STRING` | `NOT NULL` | `ICE_ROAD_CORE_DRILL`, `AVALANCHE_SNOWPACK_TEST`, or `HIGHWAY_SURFACE_CHECK`. |
| `location_name` | `STRING` | `NOT NULL` | Specific river crossing, slide path, or highway milepost inspected. |
| `latitude` | `FLOAT64` | `NOT NULL` | WGS84 latitude of the inspection point. |
| `longitude` | `FLOAT64` | `NOT NULL` | WGS84 longitude of the inspection point. |
| `ice_thickness_in` | `FLOAT64` | `NULLABLE` | Measured effective ice sheet thickness in inches (populated for `ICE_ROAD_CORE_DRILL`; `NULL` otherwise). |
| `ice_quality_type` | `STRING` | `NOT NULL` | `BLUE_ICE` (clear high-density river/sea ice), `WHITE_ICE` (opaque snow-ice), or `NONE` (non-ice observation). |
| `temp_ambient_f` | `FLOAT64` | `NOT NULL` | Ambient air temperature at observation time in degrees Fahrenheit. |
| `temp_72h_regime` | `STRING` | `NOT NULL` | 72-hour thermal regime: `STABLE_COLD` (`< -10F`), `MODERATE_WARMING` (`-10F` to `+20F`), or `THERMAL_THAW` (`> +20F` or active pressure ridging). |
| `snowpack_instability` | `STRING` | `NOT NULL` | Snowpack shear test summary (`NONE`, `GOOD_BONDED`, `FAIR_ISOLATED_SLABS`, `POOR_WIND_SLAB`, `POOR_EASY_SHEAR`, `POOR_WET_SLAB`, `VERY_POOR_SHOOTING_CRACKS`). |
| `wind_loading` | `STRING` | `NOT NULL` | Wind transport classification (`NONE`, `LIGHT_DRIFTING`, `MODERATE_WIND_TRANSPORT`, `HEAVY_LEEWARD_SLABS`, `EXTREME_CROSS_LOADING`). |
| `new_snow_24h_in` | `FLOAT64` | `NOT NULL` | New snowfall accumulation over the prior 24 hours in inches. |
| `observer_notes` | `STRING` | `NOT NULL` | Free-text field remarks from the inspector. |
