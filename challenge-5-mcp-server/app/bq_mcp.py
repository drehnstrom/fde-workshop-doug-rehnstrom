"""FastMCP server for parameterized BigQuery operational queries (ADS Winter Ops)."""

import os
from google.cloud import bigquery
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

PROJECT_ID = os.environ.get("GCP_PROJECT_ID", "fde-solution-project-dar-5287")
DATASET_ID = os.environ.get("BQ_DATASET_ID", "ads_operations")

mcp_bq = FastMCP(
    "ADS-BigQuery-Ops",
    stateless_http=True,
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
)

_bq_client: bigquery.Client | None = None


def _client() -> bigquery.Client:
    global _bq_client
    if _bq_client is None:
        _bq_client = bigquery.Client(project=PROJECT_ID)
    return _bq_client


def _run_query(sql: str, params: list[bigquery.ScalarQueryParameter]) -> list[dict]:
    job_config = bigquery.QueryJobConfig(query_parameters=params)
    rows = _client().query(sql, job_config=job_config).result()
    return [dict(r) for r in rows]


@mcp_bq.tool()
def resolve_corridor_alias(corridor_query: str) -> list[dict]:
    """Resolve an informal pass, valley, or town name (e.g., 'Turnagain Pass', 'Coldfoot') to canonical ADS outpost records."""
    sql = f"""
        SELECT
            outpost_id,
            office_id,
            outpost_name,
            corridor_aliases,
            primary_highway,
            milepost_start,
            milepost_end,
            nearest_community,
            latitude,
            longitude,
            elevation_ft,
            school_district_served,
            has_avalanche_zone,
            is_ice_road_hub,
            current_posture
        FROM `{PROJECT_ID}.{DATASET_ID}.outposts`
        WHERE LOWER(outpost_id) = LOWER(@exact_q)
           OR LOWER(outpost_name) LIKE LOWER(@like_q)
           OR LOWER(corridor_aliases) LIKE LOWER(@like_q)
           OR LOWER(primary_highway) LIKE LOWER(@like_q)
        ORDER BY outpost_id
        LIMIT 10
    """
    q = corridor_query.strip()
    return _run_query(
        sql,
        [
            bigquery.ScalarQueryParameter("exact_q", "STRING", q),
            bigquery.ScalarQueryParameter("like_q", "STRING", f"%{q}%"),
        ],
    )


@mcp_bq.tool()
def get_station_fleet(outpost_id: str, equipment_status: str = "AVAILABLE") -> list[dict]:
    """List fleet equipment assigned to an outpost (e.g., 'ANC-02'), including GVW tons and STATE_FTE requirements."""
    sql = f"""
        SELECT
            equipment_id,
            state_asset_tag,
            assigned_outpost_id,
            equipment_type,
            make,
            model,
            gvw_tons,
            plow_blade_width_ft,
            requires_fte_operator,
            required_certification,
            equipment_status,
            fuel_level_pct,
            yard_location
        FROM `{PROJECT_ID}.{DATASET_ID}.equipment`
        WHERE assigned_outpost_id = @outpost_id
          AND (@status = '' OR equipment_status = @status)
        ORDER BY equipment_type, equipment_id
    """
    return _run_query(
        sql,
        [
            bigquery.ScalarQueryParameter("outpost_id", "STRING", outpost_id.strip().upper()),
            bigquery.ScalarQueryParameter("status", "STRING", equipment_status.strip().upper()),
        ],
    )


@mcp_bq.tool()
def get_available_drivers(outpost_id: str, employment_type: str = "") -> list[dict]:
    """List operators at an outpost ordered by lowest rolling_24h_hours so rested crews appear first."""
    sql = f"""
        SELECT
            driver_id,
            first_name,
            last_name,
            employment_type,
            union_local,
            cdl_class,
            certifications,
            duty_status,
            rolling_24h_hours,
            ROUND(12.0 - rolling_24h_hours, 2) AS remaining_legal_hours,
            CAST(last_shift_end_ts AS STRING) AS last_shift_end_ts
        FROM `{PROJECT_ID}.{DATASET_ID}.drivers`
        WHERE home_outpost_id = @outpost_id
          AND (@emp_type = '' OR employment_type = @emp_type)
        ORDER BY rolling_24h_hours ASC, driver_id
    """
    return _run_query(
        sql,
        [
            bigquery.ScalarQueryParameter("outpost_id", "STRING", outpost_id.strip().upper()),
            bigquery.ScalarQueryParameter("emp_type", "STRING", employment_type.strip().upper()),
        ],
    )


@mcp_bq.tool()
def get_station_inventory(outpost_id: str, caller_role: str = "STATE_FTE") -> list[dict]:
    """Query active approved stockpiles at an outpost. Automatically excludes quarantined CaCl2 and filters CUI_RESTRICTED ordnance for non-FTE callers."""
    is_fte = caller_role.strip().upper() == "STATE_FTE"
    sql = f"""
        SELECT
            inventory_id,
            outpost_id,
            item_code,
            item_name,
            item_category,
            unit_of_measure,
            quantity_on_hand,
            storm_min_threshold,
            (quantity_on_hand < storm_min_threshold) AS below_threshold,
            access_classification,
            is_approved_active_use
        FROM `{PROJECT_ID}.{DATASET_ID}.outpost_inventory`
        WHERE outpost_id = @outpost_id
          AND is_approved_active_use = TRUE
          AND (@is_fte = TRUE OR access_classification != 'CUI_RESTRICTED')
        ORDER BY item_category, item_code
    """
    return _run_query(
        sql,
        [
            bigquery.ScalarQueryParameter("outpost_id", "STRING", outpost_id.strip().upper()),
            bigquery.ScalarQueryParameter("is_fte", "BOOL", is_fte),
        ],
    )


@mcp_bq.tool()
def get_active_storms_and_dispatches(outpost_id: str = "") -> dict:
    """Retrieve active/recovery storm events and recent or in-progress dispatches (optionally filtered by outpost_id)."""
    storms_sql = f"""
        SELECT
            storm_event_id,
            event_name,
            primary_office_id,
            severity_tier,
            status,
            peak_snowfall_rate_in_hr,
            peak_wind_gust_mph,
            min_temp_f,
            fema_cat_b_eligible,
            incident_commander,
            summary_notes
        FROM `{PROJECT_ID}.{DATASET_ID}.storm_events`
        WHERE status IN ('ACTIVE', 'RECOVERY')
        ORDER BY severity_tier DESC, start_ts DESC
    """
    dispatches_sql = f"""
        SELECT
            dispatch_id,
            storm_event_id,
            outpost_id,
            equipment_id,
            driver_id,
            mission_type,
            highway_corridor,
            milepost_from,
            milepost_to,
            duration_hours,
            dispatch_status,
            CAST(dispatched_ts AS STRING) AS dispatched_ts
        FROM `{PROJECT_ID}.{DATASET_ID}.dispatch_history`
        WHERE (@outpost_id = '' OR outpost_id = @outpost_id)
        ORDER BY dispatched_ts DESC
        LIMIT 20
    """
    oid = outpost_id.strip().upper()
    return {
        "active_storms": _run_query(storms_sql, []),
        "recent_dispatches": _run_query(
            dispatches_sql,
            [bigquery.ScalarQueryParameter("outpost_id", "STRING", oid)],
        ),
    }


@mcp_bq.tool()
def get_field_observations(outpost_id: str, observation_type: str = "") -> list[dict]:
    """Query recent ice-road core drills, avalanche snowpack tests, or surface checks for an outpost."""
    sql = f"""
        SELECT
            observation_id,
            outpost_id,
            CAST(observed_ts AS STRING) AS observed_ts,
            observation_type,
            location_name,
            ice_thickness_in,
            ice_quality_type,
            temp_ambient_f,
            temp_72h_regime,
            snowpack_instability,
            wind_loading,
            new_snow_24h_in,
            observer_notes
        FROM `{PROJECT_ID}.{DATASET_ID}.field_observations`
        WHERE outpost_id = @outpost_id
          AND (@obs_type = '' OR observation_type = @obs_type)
        ORDER BY observed_ts DESC
        LIMIT 15
    """
    return _run_query(
        sql,
        [
            bigquery.ScalarQueryParameter("outpost_id", "STRING", outpost_id.strip().upper()),
            bigquery.ScalarQueryParameter("obs_type", "STRING", observation_type.strip().upper()),
        ],
    )
