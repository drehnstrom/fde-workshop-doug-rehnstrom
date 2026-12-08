output "assured_workload_id" {
  description = "Assured Workloads resource ID."
  value       = google_assured_workloads_workload.ads_fedramp_high.id
}

output "assured_workload_folder_id" {
  description = "Numeric GCP folder ID created by Assured Workloads."
  value       = local.consumer_folder_id
}

output "kms_project_id" {
  description = "Dedicated KMS project ID."
  value       = google_project.kms.project_id
}

output "kms_project_number" {
  description = "Dedicated KMS project number."
  value       = google_project.kms.number
}

output "solution_project_id" {
  description = "ADS FDE solution project ID."
  value       = google_project.solution.project_id
}

output "solution_project_number" {
  description = "ADS FDE solution project number."
  value       = google_project.solution.number
}

output "kms_key_ring_id" {
  description = "Cloud KMS Key Ring ID."
  value       = google_kms_key_ring.ads_keyring.id
}

output "storage_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for GCS RAG bucket CMEK."
  value       = google_kms_crypto_key.storage_cmek.id
}

output "bigquery_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for BigQuery dataset CMEK."
  value       = google_kms_crypto_key.bigquery_cmek.id
}

output "general_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for general workloads / Secret Manager CMEK."
  value       = google_kms_crypto_key.general_cmek.id
}

output "kms_key_ring_us_id" {
  description = "Multi-region (us) Cloud KMS Key Ring ID for Gemini Enterprise / Discovery Engine."
  value       = google_kms_key_ring.ads_keyring_us.id
}

output "discovery_us_cmek_key_id" {
  description = "Multi-region (us) Cloud KMS CryptoKey ID for Gemini Enterprise / Discovery Engine."
  value       = google_kms_crypto_key.discovery_us_cmek.id
}

output "artifact_registry_repo" {
  description = "Full Artifact Registry Docker repository path."
  value       = "${var.region}-docker.pkg.dev/${google_project.solution.project_id}/${google_artifact_registry_repository.containers.repository_id}"
}
