"""Upload ADS SOPs with YAML frontmatter metadata to GCS and ingest into Discovery Engine."""

import argparse
import json
import yaml
from pathlib import Path
from google.api_core.client_options import ClientOptions
from google.cloud import discoveryengine_v1 as dec
from google.cloud import storage

SOPS_DIR = Path(__file__).resolve().parents[2] / "discovery_packet" / "03_grounding_sops"


def parse_frontmatter(md_text: str) -> dict:
    """Extract YAML frontmatter from a Markdown SOP."""
    if not md_text.startswith("---"):
        return {}
    parts = md_text.split("---", 2)
    if len(parts) < 3:
        return {}
    return yaml.safe_load(parts[1]) or {}


def upload_and_ingest(
    project_id: str,
    bucket_name: str,
    location: str,
    data_store_id: str,
) -> None:
    storage_client = storage.Client(project=project_id)
    bucket = storage_client.bucket(bucket_name)

    jsonl_lines = []
    for md_path in sorted(SOPS_DIR.glob("*.md")):
        raw = md_path.read_text(encoding="utf-8")
        meta = parse_frontmatter(raw)
        gcs_blob_path = f"sops/{md_path.name}"
        blob = bucket.blob(gcs_blob_path)
        blob.upload_from_filename(str(md_path), content_type="text/markdown")

        doc_id = md_path.stem
        doc_record = {
            "id": doc_id,
            "structData": {
                "title": str(meta.get("title", doc_id)),
                "category": str(meta.get("category", "UNKNOWN")),
                "status": str(meta.get("status", "active")),
                "effective_date": str(meta.get("effective_date", "")),
                "superseded_date": str(meta.get("superseded_date") or ""),
                "access_tier": str(meta.get("access_tier", "ALL_PERSONNEL")),
                "owner": str(meta.get("owner", "")),
                "filename": md_path.name,
            },
            "content": {
                "mimeType": "text/plain",
                "uri": f"gs://{bucket_name}/{gcs_blob_path}",
            },
        }
        jsonl_lines.append(json.dumps(doc_record))
        print(f"Uploaded {md_path.name} -> status={doc_record['structData']['status']}, access_tier={doc_record['structData']['access_tier']}")

    jsonl_blob = bucket.blob("metadata.jsonl")
    jsonl_blob.upload_from_string("\n".join(jsonl_lines) + "\n", content_type="application/jsonl")
    metadata_uri = f"gs://{bucket_name}/metadata.jsonl"
    print(f"\nUploaded metadata manifest: {metadata_uri}")

    api_endpoint = f"{location}-discoveryengine.googleapis.com"
    client = dec.DocumentServiceClient(
        client_options=ClientOptions(api_endpoint=api_endpoint)
    )
    parent = client.branch_path(
        project=project_id,
        location=location,
        data_store=data_store_id,
        branch="default_branch",
    )

    request = dec.ImportDocumentsRequest(
        parent=parent,
        gcs_source=dec.GcsSource(
            input_uris=[metadata_uri],
            data_schema="document",
        ),
        reconciliation_mode=dec.ImportDocumentsRequest.ReconciliationMode.FULL,
    )
    print("Starting Discovery Engine document import...")
    operation = client.import_documents(request=request)
    response = operation.result(timeout=300)
    print(f"Import complete: {response}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Upload SOPs & ingest into Discovery Engine RAG.")
    parser.add_argument("--project", required=True, help="GCP Solution Project ID")
    parser.add_argument("--bucket", required=True, help="GCS bucket name")
    parser.add_argument("--location", default="us", help="Discovery Engine location (must be 'us')")
    parser.add_argument("--datastore", default="ads-sops-datastore-v2", help="Discovery Engine data store ID")
    args = parser.parse_args()
    upload_and_ingest(args.project, args.bucket, args.location, args.datastore)
