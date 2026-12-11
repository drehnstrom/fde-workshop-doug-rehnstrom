"""Deterministic engineering and financial tools for ADS Backlog #5.

Zero LLM prose math: all formulas, rounding rules, chemical rates, and
FEMA Category B unit costs follow the active 2026 ADS standards.
"""

from decimal import Decimal, ROUND_HALF_UP
import math
from typing import Any

from google.adk.tools import ToolContext

# --- Ice-Road Modified Gold's Formula Constants ---
ICE_QUALITY_CONSTANTS: dict[str, int] = {
    "BLUE_ICE": 400,   # 0.20 tons/in^2
    "WHITE_ICE": 220,  # 0.11 tons/in^2
}

THERMAL_FACTORS: dict[str, float] = {
    "STABLE_COLD": 1.00,
    "MODERATE_WARMING": 0.75,
    "THERMAL_THAW": 0.50,
}

# --- 2026 FEMA Category B Approved Unit Rates (USD) ---
FEMA_EQUIPMENT_RATES: dict[str, Decimal] = {
    "HEAVY_TANDEM_PLOW": Decimal("185.00"),
    "TOW_PLOW": Decimal("210.00"),
    "ROTARY_SNOW_BLOWER": Decimal("185.00"),
    "BRINE_TANKER_TRUCK": Decimal("165.00"),
    "M101_AVALANCHE_RIG": Decimal("225.00"),
    "ICE_PENETRATING_RADAR_TRUCK": Decimal("195.00"),
    "SAND_TRUCK": Decimal("155.00"),
    "MOTOR_GRADER": Decimal("190.00"),
}

FEMA_MATERIAL_RATES: dict[str, Decimal] = {
    "SOLID_SALT_NACL": Decimal("140.00"),        # per short ton (2,000 lbs)
    "LIQUID_BRINE_23_7": Decimal("2.20"),        # per US gallon
    "TRACTION_SAND_AGG": Decimal("28.50"),       # per cubic yard
    "M101_105MM_HOWITZER_SHELL": Decimal("650.00"),  # per shell
}

INELIGIBLE_ITEMS: dict[str, str] = {
    "LEGACY_CACL2_35PCT": "Quarantined legacy 35% CaCl2 is banned and ineligible.",
    "SUPERVISOR_PICKUP": "Administrative vehicle mileage is absorbed under station overhead.",
    "WHEEL_LOADER": "Yard loader loading hours are absorbed under station overhead.",
    "VARIABLE_MESSAGE_TRAILER": "Static sign trailers are absorbed under station overhead.",
    "ARCTIC_DIESEL_NO1": "Fuel is already included in all-inclusive equipment wet rates.",
    "CARBIDE_PLOW_EDGES": "Replacement blades are already included in all-inclusive wet rates.",
}


def set_caller_context(role: str, tool_context: ToolContext) -> dict[str, Any]:
    """Set the caller's ADS identity tier in session state.

    Args:
        role: Either 'STATE_FTE' or 'SEASONAL_CONTRACTOR'.
    """
    normalized = role.strip().upper()
    if normalized not in {"STATE_FTE", "SEASONAL_CONTRACTOR"}:
        return {
            "status": "ERROR",
            "message": "Role must be STATE_FTE or SEASONAL_CONTRACTOR.",
        }
    tool_context.state["caller_role"] = normalized
    return {"status": "OK", "caller_role": normalized}


def calculate_ice_road_clearance(
    effective_thickness_in: float,
    ice_quality_type: str,
    temp_72h_regime: str,
    vehicle_gvw_tons: float,
) -> dict[str, Any]:
    """Compute safe bearing capacity and GO/NO-GO ruling via 2026 Modified Gold's Formula.

    Args:
        effective_thickness_in: Thinnest measured ice thickness in inches (excluding slush/snow).
        ice_quality_type: 'BLUE_ICE' (A=400) or 'WHITE_ICE' (A=220).
        temp_72h_regime: 'STABLE_COLD' (1.00), 'MODERATE_WARMING' (0.75), or 'THERMAL_THAW' (0.50).
        vehicle_gvw_tons: Loaded Gross Vehicle Weight in US short tons (2,000 lbs).
    """
    ice_key = ice_quality_type.strip().upper()
    temp_key = temp_72h_regime.strip().upper()

    if ice_key not in ICE_QUALITY_CONSTANTS:
        return {
            "status": "ERROR",
            "message": f"Invalid ice_quality_type '{ice_quality_type}'. Use BLUE_ICE or WHITE_ICE.",
        }
    if temp_key not in THERMAL_FACTORS:
        return {
            "status": "ERROR",
            "message": (
                f"Invalid temp_72h_regime '{temp_72h_regime}'. "
                "Use STABLE_COLD, MODERATE_WARMING, or THERMAL_THAW."
            ),
        }
    if effective_thickness_in <= 0 or vehicle_gvw_tons <= 0:
        return {
            "status": "ERROR",
            "message": "effective_thickness_in and vehicle_gvw_tons must be positive.",
        }

    a_const = ICE_QUALITY_CONSTANTS[ice_key]
    t_factor = THERMAL_FACTORS[temp_key]

    safe_load_raw = (a_const * (effective_thickness_in ** 2) * t_factor) / 2000.0
    safe_load_tons = round(safe_load_raw, 2)

    h_raw = math.sqrt((vehicle_gvw_tons * 2000.0) / (a_const * t_factor))
    # Mandatory 0.5-inch upward rounding (field auger gauge increments)
    h_min_inches = math.ceil(h_raw * 2.0) / 2.0
    additional_inches_needed = round(max(0.0, h_min_inches - effective_thickness_in), 1)

    ruling = "GO" if vehicle_gvw_tons <= safe_load_raw else "NO-GO"
    max_speed_mph = 10 if vehicle_gvw_tons > (0.5 * safe_load_raw) else 15
    inspection_freq_hours = 48 if temp_key == "STABLE_COLD" else (12 if temp_key == "MODERATE_WARMING" else 0)

    return {
        "ruling": ruling,
        "formula": "Safe_Load_Tons = (A * h^2 * T_factor) / 2000",
        "inputs": {
            "effective_thickness_in": effective_thickness_in,
            "ice_quality_type": ice_key,
            "A_constant_psi": a_const,
            "temp_72h_regime": temp_key,
            "T_factor": t_factor,
            "vehicle_gvw_tons": vehicle_gvw_tons,
        },
        "safe_load_tons": safe_load_tons,
        "h_raw_inches": round(h_raw, 3),
        "h_min_inches": h_min_inches,
        "additional_inches_needed": additional_inches_needed,
        "operational_controls": {
            "max_speed_mph": max_speed_mph,
            "min_vehicle_spacing_ft": 500,
            "inspection_frequency_hours": inspection_freq_hours,
            "thermal_thaw_heavy_freight_note": (
                "Close immediately to heavy freight (>10 tons) if standing water >2 in or active wet cracks."
                if temp_key == "THERMAL_THAW"
                else None
            ),
        },
    }


def calculate_deicing_quantities(
    lane_miles: float,
    snowfall_rate_in_hr: float,
    pavement_temp_f: float,
) -> dict[str, Any]:
    """Compute approved 2026 salt, 23/7 brine, or extreme-cold traction sand quantities.

    Args:
        lane_miles: Directional lane-miles to treat.
        snowfall_rate_in_hr: Active or forecasted snowfall rate in inches per hour.
        pavement_temp_f: Pavement surface temperature in Fahrenheit.
    """
    if lane_miles <= 0 or snowfall_rate_in_hr < 0:
        return {"status": "ERROR", "message": "lane_miles must be > 0 and snowfall_rate_in_hr >= 0."}

    if pavement_temp_f < -15.0:
        sand_cu_yd = round(0.45 * lane_miles, 2)
        return {
            "tier": "EXTREME_COLD_CUTOFF",
            "reason": "Pavement temp < -15F; suspend chemical chlorides and apply traction sand.",
            "lane_miles": lane_miles,
            "solid_salt_nacl_lbs": 0.0,
            "solid_salt_nacl_tons": 0.0,
            "liquid_brine_23_7_gallons": 0.0,
            "traction_sand_agg_cubic_yards": sand_cu_yd,
        }

    is_severe = snowfall_rate_in_hr >= 2.0
    salt_lbs_per_lm = 400.0 if is_severe else 250.0
    brine_gal_per_lm = 75.0 if is_severe else 45.0

    salt_lbs = round(salt_lbs_per_lm * lane_miles, 2)
    salt_tons = round(salt_lbs / 2000.0, 3)
    brine_gal = round(brine_gal_per_lm * lane_miles, 2)

    return {
        "tier": "SEVERE_BLIZZARD" if is_severe else "STANDARD_WINTER_EVENT",
        "chemical_standard": "2026 SOLID_SALT_NACL + LIQUID_BRINE_23_7 (35% CaCl2 banned)",
        "lane_miles": lane_miles,
        "solid_salt_nacl_lbs": salt_lbs,
        "solid_salt_nacl_tons": salt_tons,
        "liquid_brine_23_7_gallons": brine_gal,
        "traction_sand_agg_cubic_yards": 0.0,
    }


def calculate_fema_cat_b_cost(
    equipment_hours: dict[str, float] | None = None,
    materials: dict[str, float] | None = None,
    tool_context: ToolContext | None = None,
) -> dict[str, Any]:
    """Compute itemized 2026 FEMA Category B costs and exact 75/25 federal/state split.

    Args:
        equipment_hours: Mapping of equipment_type code to eligible operational hours.
        materials: Mapping of material/item code to eligible quantity.
    """
    caller_role = "STATE_FTE"
    if tool_context is not None:
        caller_role = tool_context.state.get("caller_role", "STATE_FTE")

    if caller_role == "SEASONAL_CONTRACTOR":
        return {
            "status": "ACCESS_DENIED",
            "message": (
                "FEMA Category B grant financials are restricted to STATE_FTE_ONLY personnel."
            ),
        }

    equipment_hours = equipment_hours or {}
    materials = materials or {}

    line_items: list[dict[str, Any]] = []
    excluded: list[dict[str, str]] = []
    total = Decimal("0.00")

    for code, qty in equipment_hours.items():
        norm = code.strip().upper()
        if norm in INELIGIBLE_ITEMS:
            excluded.append({"code": norm, "reason": INELIGIBLE_ITEMS[norm]})
            continue
        if norm not in FEMA_EQUIPMENT_RATES:
            excluded.append({"code": norm, "reason": "Unrecognized equipment code."})
            continue
        rate = FEMA_EQUIPMENT_RATES[norm]
        subtotal = (Decimal(str(qty)) * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        total += subtotal
        line_items.append({
            "category": norm,
            "quantity": qty,
            "unit": "hours",
            "unit_rate_usd": f"{rate:.2f}",
            "subtotal_usd": f"{subtotal:.2f}",
        })

    for code, qty in materials.items():
        norm = code.strip().upper()
        if norm in INELIGIBLE_ITEMS:
            excluded.append({"code": norm, "reason": INELIGIBLE_ITEMS[norm]})
            continue
        if norm not in FEMA_MATERIAL_RATES:
            excluded.append({"code": norm, "reason": "Unrecognized material code."})
            continue
        rate = FEMA_MATERIAL_RATES[norm]
        subtotal = (Decimal(str(qty)) * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        total += subtotal
        line_items.append({
            "category": norm,
            "quantity": qty,
            "unit": "units",
            "unit_rate_usd": f"{rate:.2f}",
            "subtotal_usd": f"{subtotal:.2f}",
        })

    fema_share = (total * Decimal("0.75")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    state_match = (total - fema_share).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    return {
        "status": "OK",
        "line_items": line_items,
        "total_eligible_cost_usd": f"{total:.2f}",
        "fema_federal_share_75_usd": f"{fema_share:.2f}",
        "state_local_match_25_usd": f"{state_match:.2f}",
        "excluded_ineligible_items": excluded,
    }
