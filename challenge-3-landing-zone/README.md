# Challenge 3: FedRAMP High Compliant Landing Zone

Reusable Terraform configuration provisioning the **Alaska Department of Snow (ADS)** FedRAMP High landing zone inside Google Cloud Assured Workloads.

## What This Provisions
1. **Assured Workloads (`FEDRAMP_HIGH`) Folder:** `fedramp-high-folder-dar` in `us-central1` (enforces US-only resource residency).
2. **Folder-Level Org Policy Guardrails (`org_policies.tf`):**
   * `constraints/iam.disableServiceAccountKeyCreation` (zero exported `.json` keys)
   * `constraints/iam.automaticIamGrantsForDefaultServiceAccounts` (zero default Compute Engine SA `Editor` grants)
3. **Dedicated Cloud KMS Project (`fde-kms-project-dar`):**
   * Regional key ring `ads-fedramp-keyring` (`us-central1`) with 90-day auto-rotating CMEK keys (`ads-storage-cmek`, `ads-bigquery-cmek`, `ads-general-cmek`).
   * Multi-region key ring `ads-fedramp-keyring-us` (`us`) with `ads-discovery-us-cmek` for Gemini Enterprise / Discovery Engine.
   * Automatic `roles/cloudkms.cryptoKeyEncrypterDecrypter` IAM bindings for GCS, BigQuery, and Artifact Registry service agents.
4. **Solution / Development Project (`fde-solution-project-dar-<4hex>`):**
   * `auto_create_network = false` (no default VPC).
   * Core FedRAMP High APIs enabled (Vertex AI, Discovery Engine, GCS, Cloud Run, Artifact Registry, Cloud Build, Secret Manager, Model Armor, DLP/SDP, Cloud KMS, IAM, Logging/Monitoring/Trace).
   * CMEK-encrypted **Artifact Registry** Docker repository (`ads-containers`) in `us-central1`.

*(BigQuery dataset, GCS RAG bucket, and dedicated workload Service Accounts are provisioned in Challenges 4, 5, 6, and 9.)*

## Usage

```bash
# 1. Authenticate gcloud & Application Default Credentials
gcloud auth login
gcloud auth application-default login

# 2. Populate terraform.tfvars (gitignored) from terraform.tfvars.example
cp terraform.tfvars.example terraform.tfvars

# 3. Initialize, review plan, and apply
terraform init
terraform plan
terraform apply
```

## Post-Apply Verification & Screenshot Checklist
* [ ] Configure **Gemini Enterprise** in `fde-solution-project-dar` using the **`us` multi-region** (never `global`).
* [ ] Capture screenshot of the **Resource Manager hierarchy** showing `fedramp-high-folder-dar` containing `fde-kms-project-dar` and `fde-solution-project-dar`.
* [ ] Capture screenshot of **Assured Workloads** showing `FEDRAMP_HIGH` active compliance status.
* [ ] Capture screenshot of **Cloud KMS** key rings (`us-central1` + `us`) and **Org Policies** hygiene.
