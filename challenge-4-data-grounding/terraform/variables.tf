variable "admin_project_id" {
  description = "Admin project used for Service Usage API quota when enabling APIs."
  type        = string
  default     = "admin-project-517012"
}

variable "solution_project_id" {
  description = "ADS FDE Solution Project ID from Challenge 3."
  type        = string
}

variable "region" {
  description = "Approved FedRAMP High US region for BigQuery and GCS."
  type        = string
  default     = "us-central1"
}

variable "discovery_location" {
  description = "Multi-region for Gemini Enterprise / Discovery Engine (must be 'us', never 'global')."
  type        = string
  default     = "us"
}

variable "storage_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for GCS bucket CMEK."
  type        = string
}

variable "bigquery_cmek_key_id" {
  description = "Cloud KMS CryptoKey ID for BigQuery dataset CMEK."
  type        = string
}

variable "bq_dataset_id" {
  description = "BigQuery dataset ID for ADS operational tables."
  type        = string
  default     = "ads_operations"
}

variable "rag_data_store_id" {
  description = "Discovery Engine RAG data store ID for ADS SOPs."
  type        = string
  default     = "ads-sops-datastore-v2"
}

variable "rag_search_engine_id" {
  description = "Discovery Engine Search Engine ID for Gemini Enterprise."
  type        = string
  default     = "ads-sops-search-v2"
}
