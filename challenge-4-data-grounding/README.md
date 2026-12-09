# Challenge 4: Enterprise Data and Grounding

Builds the structured (BigQuery) and unstructured (Gemini Enterprise / Discovery Engine RAG) enterprise data foundation for the **Alaska Department of Snow (ADS)** in `fde-solution-project-dar-*`.

## Prerequisites: Allow BigQuery in Assured Workloads

Newly created `FEDRAMP_HIGH` Assured Workloads folders do not include BigQuery APIs in `constraints/gcp.restrictServiceUsage` until you accept the pending service update in the GCP Console:

1. Open **Assured Workloads** → select your `fedramp-high-folder-dar-*` folder.
2. Click **Review available updates**:

   ![Assured Workloads Review Available Updates](./images/assured-workloads-review-updates.png)

3. Open the **Allowed services** tab and click **Allow services** to approve `bigquery.googleapis.com` (along with `bigqueryconnection`, `bigquerydatapolicy`, `bigquerydatatransfer`, `bigquerymigration`, `bigqueryreservation`, and `bigquerystorage`):

   ![Assured Workloads Allowed Services](./images/assured-workloads-allowed-services.jpg)

---

## Scope & Deliverables
1. **Structured Data (BigQuery — `us-central1`, CMEK):**
   * Create `ads_operations` dataset using `ads-bigquery-cmek`.
   * Load all 8 CSVs from `../discovery_packet/04_seed_data/` and validate schemas against `SCHEMA.md`.
2. **Unstructured Data (RAG Data Store — `us` multi-region):**
   * Upload the 10 Markdown SOPs from `../discovery_packet/03_grounding_sops/` to a CMEK-encrypted GCS bucket (`ads-storage-cmek`).
   * Extract YAML frontmatter (`status: active` vs. `status: superseded`, `access_tier`) into JSONL metadata.
   * Configure Discovery Engine `BoostSpec` so active 2026 rules outrank superseded 2022/2023 archives, and enforce `ALL_PERSONNEL` / `STATE_FTE_ONLY` / `CUI_RESTRICTED` access boundaries.
3. **Verification:** Test colliding 2022 vs. 2026 queries (e.g., 16h vs. 12.0h shift cap, banned `CaCl2` vs. 23/7 brine) in Gemini Enterprise.

---

## Execution Steps

### 1. Provision BigQuery Dataset, GCS Bucket & Discovery Engine Data Store (`terraform/`)
```bash
cd challenge-4-data-grounding/terraform
terraform init
terraform apply
```

### 2. Load the 8 CSVs into BigQuery & Ingest the 10 SOPs into RAG (`scripts/`)
```bash
cd challenge-4-data-grounding/scripts
uv venv && source .venv/bin/activate
uv pip install -r requirements.txt

python load_bigquery.py --project fde-solution-project-dar-5287
python ingest_rag.py --project fde-solution-project-dar-5287 --bucket fde-solution-project-dar-5287-rag-sops
python verify_rag_boost.py --project fde-solution-project-dar-5287
```
