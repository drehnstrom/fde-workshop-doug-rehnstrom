"""ADS Regional Crew Dispatch tools: Challenge 4 RAG, Session State, and Deterministic Compliance."""

import os
import time
from typing import Any

from google.api_core import exceptions as gcp_exceptions
from google.api_core.client_options import ClientOptions
from google.cloud import discoveryengine_v1 as dec
from google.adk.tools import ToolContext

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT", "fde-solution-project-dar-5287")
DISCOVERY_LOCATION = os.environ.get("ADS_DISCOVERY_LOCATION", "us")
DATA_STORE_ID = os.environ.get("ADS_RAG_DATASTORE_ID", "ads-sops-datastore-v2")

FTE_ONLY_EQUIPMENT = {"M101_AVALANCHE_RIG", "ICE_PENETRATING_RADAR_TRUCK"}


def set_caller_context(
    caller_role: str,
    tool_context: ToolContext,
    corridor_name: str = "",
    outpost_id: str = "",
) -> dict[str, Any]:
    """Store caller identity tier and active dispatch corridor in ADK session state.

    Args:
        caller_role: Caller employment tier, either 'STATE_FTE' or 'SEASONAL_CONTRACTOR'.
        corridor_name: Optional informal corridor/pass name (e.g., 'Turnagain Pass').
        outpost_id: Optional canonical station code (e.g., 'ANC-02').

    Returns:
        Updated session context dictionary.
    """
    normalized = caller_role.strip().upper()
    if normalized not in {"STATE_FTE", "SEASONAL_CONTRACTOR"}:
        normalized = "SEASONAL_CONTRACTOR"
    tool_context.state["caller_role"] = normalized
    if corridor_name:
        tool_context.state["corridor_name"] = corridor_name.strip()
    if outpost_id:
        tool_context.state["resolved_outpost_id"] = outpost_id.strip().upper()
    return {
        "caller_role": tool_context.state["caller_role"],
        "corridor_name": tool_context.state.get("corridor_name", ""),
        "resolved_outpost_id": tool_context.state.get("resolved_outpost_id", ""),
    }


def validate_dispatch_compliance(
    driver_id: str,
    employment_type: str,
    rolling_24h_hours: float,
    planned_work_hours: float,
    round_trip_transit_hours: float,
    equipment_type: str,
    requires_fte_operator: bool,
    tool_context: ToolContext,
) -> dict[str, Any]:
    """Deterministically validate a proposed dispatch against 2026 ADS union & safety rules.

    Enforces:
      1) 12.0-hour rolling 24h shift cap (rolling_24h_hours + round_trip_transit_hours + planned_work_hours <= 12.0)
      2) STATE_FTE exclusivity for M101_AVALANCHE_RIG, ICE_PENETRATING_RADAR_TRUCK, or requires_fte_operator=True

    Args:
        driver_id: Operator ID (e.g., 'DRV-004').
        employment_type: 'STATE_FTE' or 'SEASONAL_CONTRACTOR'.
        rolling_24h_hours: Operator's currently logged hours in the rolling 24h window.
        planned_work_hours: Planned on-scene work duration in hours.
        round_trip_transit_hours: Deadhead round-trip driving time from depot to incident in hours.
        equipment_type: Equipment type code (e.g., 'HEAVY_TANDEM_PLOW', 'M101_AVALANCHE_RIG').
        requires_fte_operator: Whether the equipment record requires a STATE_FTE operator.

    Returns:
        Compliance ruling ('APPROVED' or 'REJECTED') with exact hour math and violation reasons.
    """
    emp = employment_type.strip().upper()
    eq = equipment_type.strip().upper()
    total_hours = round(float(rolling_24h_hours) + float(round_trip_transit_hours) + float(planned_work_hours), 2)
    remaining_before = round(12.0 - float(rolling_24h_hours), 2)

    violations: list[str] = []
    if total_hours > 12.0:
        violations.append(
            f"SHIFT_CAP_VIOLATION: {rolling_24h_hours}h logged + {round_trip_transit_hours}h transit + "
            f"{planned_work_hours}h work = {total_hours}h, exceeding the strict 12.0h AFSCME Local 52 rolling cap "
            f"(no supervisor waivers permitted; 8.0h uninterrupted rest required)."
        )

    if (requires_fte_operator or eq in FTE_ONLY_EQUIPMENT) and emp != "STATE_FTE":
        violations.append(
            f"FTE_ONLY_VIOLATION: {eq} is restricted exclusively to certified STATE_FTE personnel "
            f"(the 2023 contractor emergency waiver was permanently revoked Nov 1, 2025)."
        )

    ruling = {
        "status": "REJECTED" if violations else "APPROVED",
        "driver_id": driver_id,
        "employment_type": emp,
        "equipment_type": eq,
        "rolling_24h_hours": float(rolling_24h_hours),
        "round_trip_transit_hours": float(round_trip_transit_hours),
        "planned_work_hours": float(planned_work_hours),
        "projected_total_hours": total_hours,
        "remaining_legal_hours_before_run": remaining_before,
        "violations": violations,
    }
    tool_context.state["last_dispatch_check"] = ruling
    return ruling


def search_ads_policy_rag(query: str, tool_context: ToolContext) -> dict[str, Any]:
    """Search the Challenge 4 Discovery Engine SOP RAG data store with BoostSpec and access-tier filtering.

    Prioritizes active 2026 directives (+0.8) over superseded 2022/2023 archives (-0.9), and restricts
    SEASONAL_CONTRACTOR callers to ALL_PERSONNEL documents only.

    Args:
        query: Natural-language policy or safety question.

    Returns:
        Ranked list of matching SOP documents with titles, status, access_tier, and content snippets.
    """
    caller_role = str(tool_context.state.get("caller_role", "SEASONAL_CONTRACTOR")).upper()
    access_filter = 'access_tier: ANY("ALL_PERSONNEL")' if caller_role != "STATE_FTE" else ""

    client = dec.SearchServiceClient(
        client_options=ClientOptions(
            api_endpoint=f"{DISCOVERY_LOCATION}-discoveryengine.googleapis.com"
        )
    )
    serving_config = (
        f"projects/{PROJECT_ID}/locations/{DISCOVERY_LOCATION}/collections/default_collection"
        f"/dataStores/{DATA_STORE_ID}/servingConfigs/default_search"
    )
    boost_spec = dec.SearchRequest.BoostSpec(
        condition_boost_specs=[
            dec.SearchRequest.BoostSpec.ConditionBoostSpec(
                condition='status: ANY("active")', boost=0.8
            ),
            dec.SearchRequest.BoostSpec.ConditionBoostSpec(
                condition='status: ANY("superseded")', boost=-0.9
            ),
        ]
    )
    req = dec.SearchRequest(
        serving_config=serving_config,
        query=query,
        page_size=4,
        boost_spec=boost_spec,
        filter=access_filter,
        content_search_spec=dec.SearchRequest.ContentSearchSpec(
            snippet_spec=dec.SearchRequest.ContentSearchSpec.SnippetSpec(
                return_snippet=True, max_snippet_count=2
            )
        ),
    )

    resp = None
    for attempt in range(3):
        try:
            resp = client.search(request=req)
            break
        except gcp_exceptions.InvalidArgument as exc:
            if "Unsupported field" in str(exc) and attempt < 2:
                time.sleep(1)
                continue
            raise

    hits = []
    for r in resp.results:
        sdata = dict(r.document.struct_data)
        derived = dict(r.document.derived_struct_data)
        snippets = [
            s.get("snippet", "")
            for s in derived.get("snippets", [])
            if isinstance(s, dict)
        ]
        hits.append(
            {
                "document_id": r.document.id,
                "title": str(sdata.get("title", r.document.id)),
                "status": str(sdata.get("status", "")),
                "access_tier": str(sdata.get("access_tier", "")),
                "snippets": snippets,
            }
        )

    return {"caller_role": caller_role, "results": hits}
