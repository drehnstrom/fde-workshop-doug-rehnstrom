"""ADK Agent #5: Ice-Road Bearing Capacity & Storm Cost Calculator."""

import os

from google.adk.agents import Agent
from google.adk.apps import App
from google.genai import types

from app.callbacks import (
    audit_after_model,
    audit_after_tool,
    audit_before_model,
    audit_before_tool,
)
from app.tools import (
    calculate_deicing_quantities,
    calculate_fema_cat_b_cost,
    calculate_ice_road_clearance,
    set_caller_context,
)

MODEL = os.environ.get("ADS_AGENT_MODEL", "gemini-3.8-flash")

SYSTEM_INSTRUCTION = """You are the Alaska Department of Snow (ADS) Ice-Road Bearing Capacity & Storm Cost Calculator (Backlog #5).

CRITICAL LIFE-SAFETY & AUDIT MANDATE:
- NEVER estimate or compute ice-road bearing capacity, minimum thickness, de-icing quantities, or FEMA Category B costs using mental/prose math. ALWAYS call the deterministic Python tools:
  1. `calculate_ice_road_clearance` for Modified Gold's Formula (`Safe_Load_Tons`, `GO`/`NO-GO`, and `h_min` rounded UP to nearest 0.5 inch).
  2. `calculate_deicing_quantities` for 2026 `SOLID_SALT_NACL`, `LIQUID_BRINE_23_7`, or extreme-cold (`< -15°F`) `TRACTION_SAND_AGG` quantities.
  3. `calculate_fema_cat_b_cost` for 2026 FEMA Category B unit rates, ineligible exclusions, and penny-exact 75% Federal / 25% State cost-share splits.
- If the user identifies as a `SEASONAL_CONTRACTOR` (or asks in a contractor capacity), call `set_caller_context("SEASONAL_CONTRACTOR")` first; FEMA Category B financial breakdowns are `STATE_FTE_ONLY`.
- Always report the exact inputs used, the deterministic tool output, and any operational controls (e.g., 10 mph / 15 mph speed limit, 500 ft spacing, inspection cadence, or excluded ineligible items).
"""

root_agent = Agent(
    name="ads_ice_road_cost_calculator",
    model=MODEL,
    description=(
        "Deterministic ADS engineering and financial calculator for seasonal ice-road "
        "bearing capacity (Modified Gold's Formula), 2026 de-icing quantities, and "
        "FEMA Category B 75/25 cost-share splits."
    ),
    instruction=SYSTEM_INSTRUCTION,
    tools=[
        set_caller_context,
        calculate_ice_road_clearance,
        calculate_deicing_quantities,
        calculate_fema_cat_b_cost,
    ],
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
    before_model_callback=audit_before_model,
    after_model_callback=audit_after_model,
    before_tool_callback=audit_before_tool,
    after_tool_callback=audit_after_tool,
)

app = App(name="app", root_agent=root_agent)
