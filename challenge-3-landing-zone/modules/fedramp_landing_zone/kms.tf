# 1. Regional Cloud KMS Key Ring (us-central1) for GCS, BigQuery, Artifact Registry & Secrets
resource "google_kms_key_ring" "ads_keyring" {
  project  = google_project.kms.project_id
  name     = var.kms_key_ring_name
  location = var.region

  depends_on = [time_sleep.wait_for_apis]
}

# 2. Multi-Region Cloud KMS Key Ring (us) for Gemini Enterprise / Discovery Engine
resource "google_kms_key_ring" "ads_keyring_us" {
  project  = google_project.kms.project_id
  name     = "${var.kms_key_ring_name}-us"
  location = "us"

  depends_on = [time_sleep.wait_for_apis]
}

# CMEK Key for GCS (RAG SOP storage bucket) — 90-day automatic rotation
resource "google_kms_crypto_key" "storage_cmek" {
  name            = "ads-storage-cmek"
  key_ring        = google_kms_key_ring.ads_keyring.id
  purpose         = "ENCRYPT_DECRYPT"
  rotation_period = "7776000s" # 90 days

  version_template {
    algorithm        = "GOOGLE_SYMMETRIC_ENCRYPTION"
    protection_level = "SOFTWARE"
  }

  lifecycle {
    prevent_destroy = false
  }
}

# CMEK Key for BigQuery (ADS operational CSV tables) — 90-day automatic rotation
resource "google_kms_crypto_key" "bigquery_cmek" {
  name            = "ads-bigquery-cmek"
  key_ring        = google_kms_key_ring.ads_keyring.id
  purpose         = "ENCRYPT_DECRYPT"
  rotation_period = "7776000s" # 90 days

  version_template {
    algorithm        = "GOOGLE_SYMMETRIC_ENCRYPTION"
    protection_level = "SOFTWARE"
  }

  lifecycle {
    prevent_destroy = false
  }
}

# CMEK Key for Artifact Registry, Secret Manager & general regional workloads
resource "google_kms_crypto_key" "general_cmek" {
  name            = "ads-general-cmek"
  key_ring        = google_kms_key_ring.ads_keyring.id
  purpose         = "ENCRYPT_DECRYPT"
  rotation_period = "7776000s" # 90 days

  version_template {
    algorithm        = "GOOGLE_SYMMETRIC_ENCRYPTION"
    protection_level = "SOFTWARE"
  }

  lifecycle {
    prevent_destroy = false
  }
}

# CMEK Key for Gemini Enterprise / Discovery Engine (us multi-region)
resource "google_kms_crypto_key" "discovery_us_cmek" {
  name            = "ads-discovery-us-cmek"
  key_ring        = google_kms_key_ring.ads_keyring_us.id
  purpose         = "ENCRYPT_DECRYPT"
  rotation_period = "7776000s" # 90 days

  version_template {
    algorithm        = "GOOGLE_SYMMETRIC_ENCRYPTION"
    protection_level = "SOFTWARE"
  }

  lifecycle {
    prevent_destroy = false
  }
}

# --- Materialize Google-Managed Service Agents for CMEK ---

data "google_storage_project_service_account" "solution_gcs_sa" {
  project    = google_project.solution.project_id
  depends_on = [time_sleep.wait_for_apis]
}

resource "google_project_service_identity" "artifact_registry_sa" {
  provider   = google-beta
  project    = google_project.solution.project_id
  service    = "artifactregistry.googleapis.com"
  depends_on = [time_sleep.wait_for_apis]
}

# --- CMEK IAM Bindings ---

resource "google_kms_crypto_key_iam_member" "gcs_cmek_binding" {
  crypto_key_id = google_kms_crypto_key.storage_cmek.id
  role          = "roles/cloudkms.cryptoKeyEncrypterDecrypter"
  member        = "serviceAccount:${data.google_storage_project_service_account.solution_gcs_sa.email_address}"
}

resource "google_kms_crypto_key_iam_member" "ar_cmek_binding" {
  crypto_key_id = google_kms_crypto_key.general_cmek.id
  role          = "roles/cloudkms.cryptoKeyEncrypterDecrypter"
  member        = "serviceAccount:${google_project_service_identity.artifact_registry_sa.email}"
}

# Brief wait for KMS IAM propagation before creating CMEK-encrypted resources
resource "time_sleep" "wait_for_kms_iam" {
  create_duration = "15s"

  depends_on = [
    google_kms_crypto_key_iam_member.gcs_cmek_binding,
    google_kms_crypto_key_iam_member.ar_cmek_binding,
  ]
}
