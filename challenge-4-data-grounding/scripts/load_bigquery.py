"""Load all 8 ADS seed CSVs into BigQuery with explicit SCHEMA.md schemas and validate."""

import argparse
from pathlib import Path
from google.cloud import bigquery

SEED_DIR = Path(__file__).resolve().parents[2] / "discovery_packet" / "04_seed_data"

SCHEMAS: dict[str, list[bigquery.SchemaField]] = {
    "offices": [
        bigquery.SchemaField("office_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("region_code", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("region_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("office_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("street_address", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("city", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("state", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("zip_code", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("latitude", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("longitude", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("timezone", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("regional_director", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("dispatch_phone", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("cost_center_code", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("annual_winter_budget_usd", "INT64", mode="REQUIRED"),
    ],
    "outposts": [
        bigquery.SchemaField("outpost_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("office_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("outpost_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("corridor_aliases", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("primary_highway", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("milepost_start", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("milepost_end", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("lane_miles_maintained", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("street_or_milepost", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("nearest_community", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("latitude", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("longitude", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("elevation_ft", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("school_district_served", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("has_avalanche_zone", "BOOL", mode="REQUIRED"),
        bigquery.SchemaField("is_ice_road_hub", "BOOL", mode="REQUIRED"),
        bigquery.SchemaField("garage_bays", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("has_brine_maker", "BOOL", mode="REQUIRED"),
        bigquery.SchemaField("current_posture", "STRING", mode="REQUIRED"),
    ],
    "equipment": [
        bigquery.SchemaField("equipment_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("state_asset_tag", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("assigned_outpost_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("equipment_type", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("make", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("model", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("model_year", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("gvw_tons", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("plow_blade_width_ft", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("requires_fte_operator", "BOOL", mode="REQUIRED"),
        bigquery.SchemaField("required_certification", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("equipment_status", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("odometer_miles", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("fuel_level_pct", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("last_service_date", "DATE", mode="REQUIRED"),
        bigquery.SchemaField("yard_location", "STRING", mode="REQUIRED"),
    ],
    "drivers": [
        bigquery.SchemaField("driver_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("employee_number", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("first_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("last_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("employment_type", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("contractor_vendor", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("home_outpost_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("union_local", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("cdl_class", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("certifications", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("duty_status", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("rolling_24h_hours", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("last_shift_end_ts", "TIMESTAMP", mode="NULLABLE"),
        bigquery.SchemaField("radio_callsign", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("hire_date", "DATE", mode="REQUIRED"),
    ],
    "outpost_inventory": [
        bigquery.SchemaField("inventory_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("outpost_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("item_code", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("item_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("item_category", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("unit_of_measure", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("quantity_on_hand", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("storm_min_threshold", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("max_storage_capacity", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("unit_cost_usd", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("access_classification", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("is_approved_active_use", "BOOL", mode="REQUIRED"),
        bigquery.SchemaField("last_counted_ts", "TIMESTAMP", mode="REQUIRED"),
    ],
    "storm_events": [
        bigquery.SchemaField("storm_event_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("event_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("primary_office_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("severity_tier", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("start_ts", "TIMESTAMP", mode="REQUIRED"),
        bigquery.SchemaField("end_ts", "TIMESTAMP", mode="NULLABLE"),
        bigquery.SchemaField("status", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("peak_snowfall_rate_in_hr", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("peak_wind_gust_mph", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("min_temp_f", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("fema_cat_b_eligible", "BOOL", mode="REQUIRED"),
        bigquery.SchemaField("incident_commander", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("summary_notes", "STRING", mode="REQUIRED"),
    ],
    "dispatch_history": [
        bigquery.SchemaField("dispatch_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("storm_event_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("outpost_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("equipment_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("driver_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("mission_type", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("highway_corridor", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("milepost_from", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("milepost_to", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("lane_miles_treated", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("dispatched_ts", "TIMESTAMP", mode="REQUIRED"),
        bigquery.SchemaField("completed_ts", "TIMESTAMP", mode="NULLABLE"),
        bigquery.SchemaField("duration_hours", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("dispatch_status", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("salt_tons_applied", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("brine_gallons_applied", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("sand_yards_applied", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("howitzer_shells_fired", "INT64", mode="REQUIRED"),
        bigquery.SchemaField("field_notes", "STRING", mode="REQUIRED"),
    ],
    "field_observations": [
        bigquery.SchemaField("observation_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("outpost_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("observed_ts", "TIMESTAMP", mode="REQUIRED"),
        bigquery.SchemaField("observer_driver_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("observation_type", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("location_name", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("latitude", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("longitude", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("ice_thickness_in", "FLOAT64", mode="NULLABLE"),
        bigquery.SchemaField("ice_quality_type", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("temp_ambient_f", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("temp_72h_regime", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("snowpack_instability", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("wind_loading", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("new_snow_24h_in", "FLOAT64", mode="REQUIRED"),
        bigquery.SchemaField("observer_notes", "STRING", mode="REQUIRED"),
    ],
}


def load_tables(project_id: str, dataset_id: str) -> None:
    client = bigquery.Client(project=project_id)
    for table_name, schema in SCHEMAS.items():
        csv_path = SEED_DIR / f"{table_name}.csv"
        table_ref = f"{project_id}.{dataset_id}.{table_name}"
        job_config = bigquery.LoadJobConfig(
            schema=schema,
            source_format=bigquery.SourceFormat.CSV,
            skip_leading_rows=1,
            null_marker="",
            write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
            allow_quoted_newlines=True,
        )
        with csv_path.open("rb") as fh:
            job = client.load_table_from_file(fh, table_ref, job_config=job_config)
        job.result()
        table = client.get_table(table_ref)
        print(f"Loaded {table_ref}: {table.num_rows} rows")

    print("\n--- Schema & Data Validation Checks ---")
    checks = [
        (
            "Quarantined CaCl2 rows",
            f"SELECT COUNT(*) AS cnt FROM `{project_id}.{dataset_id}.outpost_inventory` WHERE is_approved_active_use = FALSE",
        ),
        (
            "CUI_RESTRICTED inventory rows",
            f"SELECT COUNT(*) AS cnt FROM `{project_id}.{dataset_id}.outpost_inventory` WHERE access_classification = 'CUI_RESTRICTED'",
        ),
        (
            "Corridor alias lookup (Turnagain Pass)",
            f"SELECT outpost_id, outpost_name FROM `{project_id}.{dataset_id}.outposts` WHERE LOWER(corridor_aliases) LIKE '%turnagain pass%'",
        ),
    ]
    for label, sql in checks:
        rows = list(client.query(sql).result())
        print(f"  {label}: {[dict(r) for r in rows]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Load ADS seed CSVs into BigQuery.")
    parser.add_argument("--project", required=True, help="GCP Solution Project ID")
    parser.add_argument("--dataset", default="ads_operations", help="BigQuery dataset ID")
    args = parser.parse_args()
    load_tables(args.project, args.dataset)
