output "assured_workload_id" {
  description = "Resource ID of the FedRAMP High Assured Workloads workload."
  value       = module.fedramp_landing_zone.assured_workload_id
}

output "assured_workload_folder_id" {
  description = "Numeric GCP Folder ID created by Assured Workloads."
  value       = module.fedramp_landing_zone.assured_workload_folder_id
}

output "kms_project_id" {
  description = "Project ID of the dedicated Cloud KMS / CMEK project."
  value       = module.fedramp_landing_zone.kms_project_id
}

output "kms_project_number" {
  description = "Numeric Project Number of the dedicated Cloud KMS project."
  value       = module.fedramp_landing_zone.kms_project_number
}

output "solution_project_id" {
  description = "Project ID of the ADS FDE solution/development project."
  value       = module.fedramp_landing_zone.solution_project_id
}

output "solution_project_number" {
  description = "Numeric Project Number of the ADS FDE solution/development project."
  value       = module.fedramp_landing_zone.solution_project_number
}

output "kms_key_ring_id" {
  description = "Cloud KMS Key Ring ID."
  value       = module.fedramp_landing_zone.kms_key_ring_id
}

output "storage_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for GCS RAG bucket CMEK."
  value       = module.fedramp_landing_zone.storage_cmek_key_id
}

output "bigquery_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for BigQuery dataset CMEK."
  value       = module.fedramp_landing_zone.bigquery_cmek_key_id
}

output "general_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for general workloads / Secret Manager CMEK."
  value       = module.fedramp_landing_zone.general_cmek_key_id
}

output "kms_key_ring_us_id" {
  description = "Multi-region (us) Cloud KMS Key Ring ID."
  value       = module.fedramp_landing_zone.kms_key_ring_us_id
}

output "discovery_us_cmek_key_id" {
  description = "Multi-region (us) Cloud KMS CryptoKey ID for Gemini Enterprise / Discovery Engine."
  value       = module.fedramp_landing_zone.discovery_us_cmek_key_id
}

output "artifact_registry_repo" {
  description = "Full Artifact Registry Docker repository URL."
  value       = module.fedramp_landing_zone.artifact_registry_repo
}
