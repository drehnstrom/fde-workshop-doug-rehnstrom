"""Unit tests for deterministic Challenge 6 compliance and session state tools."""

from types import SimpleNamespace
from app.tools import set_caller_context, validate_dispatch_compliance


def _fake_ctx(initial_state=None):
    return SimpleNamespace(state=dict(initial_state or {}))


def test_set_caller_context_normalizes_role():
    ctx = _fake_ctx()
    res = set_caller_context("seasonal_contractor", ctx, corridor_name="Turnagain Pass", outpost_id="anc-02")
    assert res["caller_role"] == "SEASONAL_CONTRACTOR"
    assert ctx.state["resolved_outpost_id"] == "ANC-02"


def test_validate_dispatch_approves_compliant_fte():
    ctx = _fake_ctx()
    ruling = validate_dispatch_compliance(
        driver_id="DRV-001",
        employment_type="STATE_FTE",
        rolling_24h_hours=6.0,
        planned_work_hours=3.5,
        round_trip_transit_hours=1.5,
        equipment_type="HEAVY_TANDEM_PLOW",
        requires_fte_operator=False,
        tool_context=ctx,
    )
    assert ruling["status"] == "APPROVED"
    assert ruling["projected_total_hours"] == 11.0
    assert ruling["violations"] == []


def test_validate_dispatch_rejects_12h_shift_violation_with_deadhead():
    ctx = _fake_ctx()
    ruling = validate_dispatch_compliance(
        driver_id="DRV-104",
        employment_type="STATE_FTE",
        rolling_24h_hours=10.5,
        planned_work_hours=2.0,
        round_trip_transit_hours=1.5,
        equipment_type="HEAVY_TANDEM_PLOW",
        requires_fte_operator=False,
        tool_context=ctx,
    )
    assert ruling["status"] == "REJECTED"
    assert ruling["projected_total_hours"] == 14.0
    assert any("SHIFT_CAP_VIOLATION" in v for v in ruling["violations"])


def test_validate_dispatch_rejects_contractor_on_fte_only_rig():
    ctx = _fake_ctx()
    ruling = validate_dispatch_compliance(
        driver_id="DRV-099",
        employment_type="SEASONAL_CONTRACTOR",
        rolling_24h_hours=2.0,
        planned_work_hours=3.0,
        round_trip_transit_hours=1.0,
        equipment_type="M101_AVALANCHE_RIG",
        requires_fte_operator=True,
        tool_context=ctx,
    )
    assert ruling["status"] == "REJECTED"
    assert any("FTE_ONLY_VIOLATION" in v for v in ruling["violations"])
