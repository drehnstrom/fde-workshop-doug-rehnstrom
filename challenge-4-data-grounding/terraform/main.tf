# 1. Enable BigQuery APIs on the Solution project (requires Assured Workloads 'Allow services' first)
locals {
  bq_apis = toset([
    "bigquery.googleapis.com",
    "bigquerystorage.googleapis.com",
  ])
}

resource "google_project_service" "bq_apis" {
  provider = google.admin
  for_each = local.bq_apis

  project                    = var.solution_project_id
  service                    = each.value
  disable_dependent_services = false
  disable_on_destroy         = false
}

resource "time_sleep" "wait_for_bq_api" {
  create_duration = "20s"
  depends_on      = [google_project_service.bq_apis]
}

# 2. Materialize BigQuery encryption service agent and grant CMEK permission
data "google_bigquery_default_service_account" "bq_sa" {
  project    = var.solution_project_id
  depends_on = [time_sleep.wait_for_bq_api]
}

resource "google_kms_crypto_key_iam_member" "bq_cmek_binding" {
  crypto_key_id = var.bigquery_cmek_key_id
  role          = "roles/cloudkms.cryptoKeyEncrypterDecrypter"
  member        = "serviceAccount:${data.google_bigquery_default_service_account.bq_sa.email}"
}

resource "time_sleep" "wait_for_bq_cmek" {
  create_duration = "15s"
  depends_on      = [google_kms_crypto_key_iam_member.bq_cmek_binding]
}

# 3. CMEK-encrypted GCS Bucket for SOPs & JSONL metadata
resource "google_storage_bucket" "rag_sops" {
  project                     = var.solution_project_id
  name                        = "${var.solution_project_id}-rag-sops"
  location                    = var.region
  storage_class               = "STANDARD"
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = false

  versioning {
    enabled = true
  }

  encryption {
    default_kms_key_name = var.storage_cmek_key_id
  }

  labels = {
    agency     = "ads"
    compliance = "fedramp-high"
    purpose    = "rag-grounding-sops"
  }
}

# 4. CMEK-encrypted BigQuery Dataset for 8 ADS operational CSV tables
resource "google_bigquery_dataset" "ads_operations" {
  project                    = var.solution_project_id
  dataset_id                 = var.bq_dataset_id
  friendly_name              = "ADS Winter Operations"
  description                = "Structured operational tables for Alaska Department of Snow (04_seed_data/)."
  location                   = var.region
  delete_contents_on_destroy = false

  default_encryption_configuration {
    kms_key_name = var.bigquery_cmek_key_id
  }

  labels = {
    agency     = "ads"
    compliance = "fedramp-high"
    purpose    = "operational-data"
  }

  depends_on = [time_sleep.wait_for_bq_cmek]
}

# 5. Discovery Engine RAG Data Store (us multi-region)
resource "google_discovery_engine_data_store" "ads_sops" {
  project                     = var.solution_project_id
  location                    = var.discovery_location
  data_store_id               = var.rag_data_store_id
  display_name                = "ADS Winter Operations SOPs (2026)"
  industry_vertical           = "GENERIC"
  content_config              = "CONTENT_REQUIRED"
  solution_types              = ["SOLUTION_TYPE_SEARCH"]
  create_advanced_site_search = false
}

# 6. Discovery Engine Search App linked to the RAG Data Store (us multi-region)
resource "google_discovery_engine_search_engine" "ads_search" {
  project        = var.solution_project_id
  engine_id      = var.rag_search_engine_id
  collection_id  = "default_collection"
  location       = var.discovery_location
  display_name      = "ADS SOP Search Engine"
  data_store_ids    = [google_discovery_engine_data_store.ads_sops.data_store_id]
  disable_analytics = true

  search_engine_config {
    search_tier = "SEARCH_TIER_ENTERPRISE"
  }
}
