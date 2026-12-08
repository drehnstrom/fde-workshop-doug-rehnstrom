# ADS Operational Data Warehouse — Seed Dataset

This folder contains the CSV extract files for the **Alaska Department of Snow (ADS)** operational database, along with the data dictionary and a Python utility to reset or refresh the dataset.

## Contents

| File | Rows (Default) | Description |
| :--- | ---: | :--- |
| `SCHEMA.md` | — | Complete relational schema, entity-relationship diagram, column types, and domain values. |
| `offices.csv` | 8 | Regional headquarters offices, addresses, coordinates, and winter budgets. |
| `outposts.csv` | 28 | Field maintenance stations, mountain pass depots, ice-road hubs, coordinates, and school districts served. |
| `equipment.csv` | 161 | Fleet vehicles and machinery (plows, blowers, tankers, avalanche rigs, ice-radar trucks, graders, loaders). |
| `drivers.csv` | 134 | State FTE and seasonal contractor operators, CDL classes, certifications, duty status, and 24h logged hours. |
| `outpost_inventory.csv` | 155 | Depot stockpiles (salt, liquid brine, sand, diesel, blades, quarantined legacy chemicals, and avalanche ordnance). |
| `storm_events.csv` | 26 | Historical and active regional winter storm events. |
| `dispatch_history.csv` | 265 | Completed, overnight, and active crew dispatch runs with hours and material consumption. |
| `field_observations.csv` | 68 | Ice-road core-drilling measurements, mountain pass snowpack stability tests, and highway patrol checks. |
| `generate_seed_data.py` | — | Standard-library Python 3 script that generates all eight CSV files. |

---

## Refreshing or Resetting the CSV Data

`generate_seed_data.py` uses only the Python 3 standard library (no `pip install` required).

### 1. Reset to the Default Reproducible Snapshot (`2026-01-15 06:00 AKST`)
If you modified any CSV locally and want to restore the clean baseline dataset:

```bash
python3 generate_seed_data.py
```

### 2. Shift Timestamps to Today's Date (`06:00 AKST`)
If you want active storms, overnight dispatches, inventory counts, and field observations anchored to today's calendar date (useful when pairing operational queries with live weather forecasts):

```bash
python3 generate_seed_data.py --today
```

### 3. Specify a Custom Date or Random Seed
To anchor the snapshot to a specific `YYYY-MM-DD` date or generate a fresh distribution of historical runs, fuel levels, and routine observations:

```bash
python3 generate_seed_data.py --snapshot-date 2026-02-10 --seed 42
```

See `SCHEMA.md` for table relationships, primary/foreign keys, data types, and column definitions.
