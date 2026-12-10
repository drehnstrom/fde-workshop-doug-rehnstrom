# Challenge 5: Authenticated Cloud Run MCP Server (2 Endpoints, 1 Service)

Deploys two logically separated **FastMCP (`streamable-http`)** servers mounted on a single **Starlette** ASGI app in one scale-to-zero **Cloud Run** service (`ads-mcp-server`, `us-central1`):

1. **`/bq/mcp` (`ADS-BigQuery-Ops`)** — Parameterized BigQuery SQL tools (`resolve_corridor_alias`, `get_station_fleet`, `get_available_drivers`, `get_station_inventory` excluding quarantined `LEGACY_CACL2_35PCT` and blocking `CUI_RESTRICTED` for contractors, `get_active_storms_and_dispatches`, `get_field_observations`).
2. **`/geo/mcp` (`ADS-Weather-Routing`)** — Keyless NWS (`api.weather.gov`) pass forecasts & active alerts + OSRM (`router.project-osrm.org`) highway driving directions & travel times (with Haversine fallback).

## FedRAMP High Controls
* Dedicated least-privilege Service Account: `ads-mcp-server-sa@fde-solution-project-dar-5287.iam.gserviceaccount.com` (`bigquery.dataViewer` on `ads_operations`, `bigquery.jobUser`, `logging.logWriter`, `cloudtrace.agent`).
* Authenticated ingress only (zero `--allow-unauthenticated` / zero `allUsers`).
* Zero hardcoded API keys; non-root container user; scale-to-zero (`min_instance_count = 0`).

## Build, Deploy & Test

```bash
# 1. Build & push container image using dedicated Cloud Build SA (zero default Compute SA)
cd challenge-5-mcp-server
gcloud builds submit --project=fde-solution-project-dar-5287 --region=us-central1 \
  --config=cloudbuild.yaml \
  --gcs-source-staging-dir=gs://fde-solution-project-dar-5287-rag-sops/cloudbuild-source .

# 2. Deploy Service Account, IAM bindings, and Cloud Run service via Terraform
cd terraform
terraform init
terraform apply

# 3. Verify both authenticated MCP endpoints live
cd ..
uv venv && source .venv/bin/activate
uv pip install mcp google-auth requests
python test_mcp_live.py --url $(terraform -chdir=terraform output -raw mcp_service_url)
```
