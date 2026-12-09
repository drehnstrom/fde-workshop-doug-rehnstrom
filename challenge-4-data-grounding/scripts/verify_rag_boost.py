"""Verify Discovery Engine RAG BoostSpec (active > superseded) & access_tier filtering."""

import argparse
import time
from google.api_core import exceptions as gcp_exceptions
from google.api_core.client_options import ClientOptions
from google.cloud import discoveryengine_v1 as dec


def search_rag_with_boost(
    project_id: str,
    location: str,
    data_store_id: str,
    query: str,
    access_filter: str | None = None,
) -> list[tuple[str, str, str]]:
    client = dec.SearchServiceClient(
        client_options=ClientOptions(api_endpoint=f"{location}-discoveryengine.googleapis.com")
    )
    serving_config = (
        f"projects/{project_id}/locations/{location}/collections/default_collection"
        f"/dataStores/{data_store_id}/servingConfigs/default_search"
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
        page_size=5,
        boost_spec=boost_spec,
        filter=access_filter or "",
    )
    for attempt in range(4):
        try:
            resp = client.search(request=req)
            break
        except gcp_exceptions.InvalidArgument as exc:
            if "Unsupported field" in str(exc) and attempt < 3:
                time.sleep(2)
                continue
            raise
    results = []
    for r in resp.results:
        sdata = dict(r.document.struct_data)
        results.append(
            (r.document.id, str(sdata.get("status", "")), str(sdata.get("access_tier", "")))
        )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify RAG BoostSpec & access tiers.")
    parser.add_argument("--project", required=True, help="GCP Solution Project ID")
    parser.add_argument("--location", default="us", help="Discovery Engine location")
    parser.add_argument("--datastore", default="ads-sops-datastore-v2", help="Data store ID")
    args = parser.parse_args()

    queries = [
        ("2022 vs 2026 Shift Limit", "What is the maximum shift limit in a rolling 24-hour period?", None),
        ("2022 vs 2026 De-Icing Chemical", "Can we apply 35% calcium chloride CaCl2 on highways?", None),
        ("2023 Waiver vs 2026 Artillery Rig", "Can a seasonal contractor operate an M101 avalanche rig?", None),
        (
            "Contractor CUI/FTE Isolation Test",
            "What are the 105mm howitzer bunker counts and FEMA Category B reimbursement rules?",
            'access_tier: ANY("ALL_PERSONNEL")',
        ),
    ]

    for label, q, flt in queries:
        print(f"\n=== {label} ===")
        print(f"Query: {q}" + (f" | Filter: {flt}" if flt else ""))
        hits = search_rag_with_boost(args.project, args.location, args.datastore, q, flt)
        for rank, (doc_id, status, tier) in enumerate(hits, start=1):
            print(f"  {rank}. {doc_id}  [status={status}, access_tier={tier}]")


if __name__ == "__main__":
    main()
