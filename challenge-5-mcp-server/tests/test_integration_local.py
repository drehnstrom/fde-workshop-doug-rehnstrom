"""Local integration tests calling bq_mcp and geo_mcp directly against live BigQuery, NWS, and OSRM (no Cloud Run)."""

import pytest
import bq_mcp
import geo_mcp

pytestmark = pytest.mark.integration


def test_live_bq_resolve_corridor_alias():
    res = bq_mcp.resolve_corridor_alias("Turnagain Pass")
    assert len(res) >= 1
    assert any(r["outpost_id"] == "ANC-02" for r in res)


def test_live_bq_inventory_quarantine_and_cui_filter():
    fte_items = bq_mcp.get_station_inventory("ANC-02", caller_role="STATE_FTE")
    contractor_items = bq_mcp.get_station_inventory("ANC-02", caller_role="SEASONAL_CONTRACTOR")

    # Quarantined 35% CaCl2 must never appear for anyone
    assert all(r["item_code"] != "LEGACY_CACL2_35PCT" for r in fte_items)
    assert all(r["item_code"] != "LEGACY_CACL2_35PCT" for r in contractor_items)

    # CUI_RESTRICTED 105mm shells must be hidden from contractors
    assert all(r["access_classification"] != "CUI_RESTRICTED" for r in contractor_items)
    assert len(fte_items) >= len(contractor_items)


def test_live_bq_fleet_and_drivers():
    fleet = bq_mcp.get_station_fleet("ANC-02", equipment_status="")
    drivers = bq_mcp.get_available_drivers("ANC-02")
    assert len(fleet) > 0
    assert len(drivers) > 0
    hours = [d["rolling_24h_hours"] for d in drivers]
    assert hours == sorted(hours)


@pytest.mark.asyncio
async def test_live_nws_forecast_and_alerts():
    # Turnagain Pass coordinates
    wx = await geo_mcp.get_pass_weather_forecast(60.9431, -149.1664)
    assert len(wx["forecast_periods"]) > 0

    alerts = await geo_mcp.get_active_weather_alerts(60.9431, -149.1664)
    assert "alert_count" in alerts and isinstance(alerts["alerts"], list)


@pytest.mark.asyncio
async def test_live_osrm_driving_route():
    # Anchorage Tudor (ANC-01) -> Turnagain Pass (ANC-02)
    route = await geo_mcp.get_driving_route(61.1811, -149.7797, 60.9431, -149.1664)
    assert route["distance_miles"] > 20.0
    assert route["estimated_one_way_hours"] > 0.2
