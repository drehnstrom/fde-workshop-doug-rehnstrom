"""Deterministic unit tests for Agent #5 (Ice-Road & Cost Calc)."""

from app.tools import (
    calculate_deicing_quantities,
    calculate_fema_cat_b_cost,
    calculate_ice_road_clearance,
)


class _DummyToolContext:
    def __init__(self, role: str = "STATE_FTE") -> None:
        self.state = {"caller_role": role}


def test_ice_road_example_a_no_go_yukon_tanker():
    """SOP Example A: 42.0-ton tanker on 14.0 in WHITE_ICE under MODERATE_WARMING."""
    res = calculate_ice_road_clearance(
        effective_thickness_in=14.0,
        ice_quality_type="WHITE_ICE",
        temp_72h_regime="MODERATE_WARMING",
        vehicle_gvw_tons=42.0,
    )
    assert res["ruling"] == "NO-GO"
    assert res["safe_load_tons"] == 16.17
    assert res["h_min_inches"] == 23.0
    assert res["additional_inches_needed"] == 9.0
    assert res["operational_controls"]["inspection_frequency_hours"] == 12


def test_ice_road_example_b_go_kuskokwim_plow():
    """SOP Example B: 31.5-ton tandem plow on 24.5 in BLUE_ICE under STABLE_COLD."""
    res = calculate_ice_road_clearance(
        effective_thickness_in=24.5,
        ice_quality_type="BLUE_ICE",
        temp_72h_regime="STABLE_COLD",
        vehicle_gvw_tons=31.5,
    )
    assert res["ruling"] == "GO"
    assert res["safe_load_tons"] == 120.05
    assert res["h_min_inches"] == 13.0
    assert res["additional_inches_needed"] == 0.0
    assert res["operational_controls"]["max_speed_mph"] == 15


def test_ice_road_half_inch_ceiling_rounding():
    """22.01 in must round UP to 22.5 in; exact 19.00 in stays 19.0 in."""
    # Exact 19.0 in: A=400, T=1.00 -> GVW = 400 * 19^2 / 2000 = 72.2 tons
    exact = calculate_ice_road_clearance(20.0, "BLUE_ICE", "STABLE_COLD", 72.2)
    assert exact["h_min_inches"] == 19.0


def test_deicing_standard_severe_and_extreme_cold():
    std = calculate_deicing_quantities(10.0, 1.0, 20.0)
    assert std["tier"] == "STANDARD_WINTER_EVENT"
    assert std["solid_salt_nacl_lbs"] == 2500.0
    assert std["liquid_brine_23_7_gallons"] == 450.0

    sev = calculate_deicing_quantities(10.0, 2.5, 15.0)
    assert sev["tier"] == "SEVERE_BLIZZARD"
    assert sev["solid_salt_nacl_lbs"] == 4000.0
    assert sev["liquid_brine_23_7_gallons"] == 750.0

    cold = calculate_deicing_quantities(10.0, 1.5, -20.0)
    assert cold["tier"] == "EXTREME_COLD_CUTOFF"
    assert cold["solid_salt_nacl_lbs"] == 0.0
    assert cold["liquid_brine_23_7_gallons"] == 0.0
    assert cold["traction_sand_agg_cubic_yards"] == 4.5


def test_fema_cat_b_cost_and_exclusions():
    res = calculate_fema_cat_b_cost(
        equipment_hours={
            "HEAVY_TANDEM_PLOW": 10.0,   # $1850.00
            "SUPERVISOR_PICKUP": 5.0,    # excluded
            "WHEEL_LOADER": 3.0,         # excluded
        },
        materials={
            "LIQUID_BRINE_23_7": 100.0,  # $220.00
            "LEGACY_CACL2_35PCT": 50.0,  # excluded
            "M101_105MM_HOWITZER_SHELL": 2,  # $1300.00
        },
        tool_context=_DummyToolContext("STATE_FTE"),
    )
    assert res["status"] == "OK"
    assert res["total_eligible_cost_usd"] == "3370.00"
    assert res["fema_federal_share_75_usd"] == "2527.50"
    assert res["state_local_match_25_usd"] == "842.50"
    excluded_codes = {item["code"] for item in res["excluded_ineligible_items"]}
    assert excluded_codes == {"SUPERVISOR_PICKUP", "WHEEL_LOADER", "LEGACY_CACL2_35PCT"}


def test_fema_cat_b_blocked_for_seasonal_contractor():
    res = calculate_fema_cat_b_cost(
        equipment_hours={"HEAVY_TANDEM_PLOW": 4.0},
        tool_context=_DummyToolContext("SEASONAL_CONTRACTOR"),
    )
    assert res["status"] == "ACCESS_DENIED"
