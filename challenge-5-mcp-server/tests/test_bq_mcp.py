"""Unit tests for bq_mcp parameterized BigQuery tools and RBAC/quarantine filters."""

from unittest.mock import MagicMock
import bq_mcp


def _mock_bq(monkeypatch, return_rows=None):
    captured = {}

    class FakeClient:
        def query(self, sql, job_config=None):
            captured["sql"] = sql
            captured["params"] = {p.name: (p.type_, p.value) for p in job_config.query_parameters}
            result_mock = MagicMock()
            result_mock.result.return_value = return_rows or []
            return result_mock

    monkeypatch.setattr(bq_mcp, "_bq_client", FakeClient())
    return captured


def test_resolve_corridor_alias_is_parameterized(monkeypatch):
    captured = _mock_bq(monkeypatch, [{"outpost_id": "ANC-02", "outpost_name": "Girdwood Turnagain Pass Station"}])
    res = bq_mcp.resolve_corridor_alias("Turnagain Pass'; DROP TABLE outposts;--")

    assert len(res) == 1
    assert res[0]["outpost_id"] == "ANC-02"
    # Raw user input must never be interpolated into SQL
    assert "DROP TABLE" not in captured["sql"]
    assert captured["params"]["exact_q"] == ("STRING", "Turnagain Pass'; DROP TABLE outposts;--")
    assert captured["params"]["like_q"] == ("STRING", "%Turnagain Pass'; DROP TABLE outposts;--%")


def test_get_station_inventory_excludes_quarantined_and_blocks_contractor_cui(monkeypatch):
    captured = _mock_bq(monkeypatch, [{"item_code": "SOLID_SALT_NACL"}])
    bq_mcp.get_station_inventory("anc-02", caller_role="SEASONAL_CONTRACTOR")

    assert "is_approved_active_use = TRUE" in captured["sql"]
    assert "access_classification != 'CUI_RESTRICTED'" in captured["sql"]
    assert captured["params"]["outpost_id"] == ("STRING", "ANC-02")
    assert captured["params"]["is_fte"] == ("BOOL", False)


def test_get_station_inventory_allows_fte_cui(monkeypatch):
    captured = _mock_bq(monkeypatch, [{"item_code": "M101_105MM_HOWITZER_SHELL"}])
    bq_mcp.get_station_inventory("ANC-02", caller_role="STATE_FTE")

    assert captured["params"]["is_fte"] == ("BOOL", True)


def test_get_station_fleet_and_drivers(monkeypatch):
    captured = _mock_bq(monkeypatch, [])
    bq_mcp.get_station_fleet("val-01", "available")
    assert captured["params"]["outpost_id"] == ("STRING", "VAL-01")
    assert captured["params"]["status"] == ("STRING", "AVAILABLE")

    bq_mcp.get_available_drivers("fai-02", "state_fte")
    assert captured["params"]["outpost_id"] == ("STRING", "FAI-02")
    assert captured["params"]["emp_type"] == ("STRING", "STATE_FTE")
    assert "ORDER BY rolling_24h_hours ASC" in captured["sql"]


def test_get_active_storms_and_field_observations(monkeypatch):
    captured = _mock_bq(monkeypatch, [])
    res = bq_mcp.get_active_storms_and_dispatches("ANC-02")
    assert "active_storms" in res and "recent_dispatches" in res
    assert captured["params"]["outpost_id"] == ("STRING", "ANC-02")

    bq_mcp.get_field_observations("fai-02", "ice_road_core_drill")
    assert captured["params"]["outpost_id"] == ("STRING", "FAI-02")
    assert captured["params"]["obs_type"] == ("STRING", "ICE_ROAD_CORE_DRILL")
