# Artifact Registry Docker repository for Cloud Run MCP server & ADK agent containers (CMEK-encrypted)
# Note: GCS RAG bucket and BigQuery dataset are provisioned in Challenge 4 (Enterprise Data & Grounding).
resource "google_artifact_registry_repository" "containers" {
  project       = google_project.solution.project_id
  location      = var.region
  repository_id = var.artifact_repo_id
  description   = "CMEK-encrypted Docker repository for ADS Cloud Run MCP server and ADK agents."
  format        = "DOCKER"
  kms_key_name  = google_kms_crypto_key.general_cmek.id

  labels = merge(var.labels, { purpose = "workload-containers" })

  depends_on = [time_sleep.wait_for_kms_iam]
}
