variable "solution_project_id" {
  description = "ADS FDE Solution Project ID."
  type        = string
}

variable "region" {
  description = "Approved FedRAMP High US region."
  type        = string
  default     = "us-central1"
}

variable "bq_dataset_id" {
  description = "BigQuery dataset ID from Challenge 4."
  type        = string
  default     = "ads_operations"
}

variable "image_uri" {
  description = "Full Artifact Registry container image URI for ads-mcp-server."
  type        = string
}

variable "invoker_member" {
  description = "IAM principal granted roles/run.invoker for testing (never allUsers)."
  type        = string
  default     = "user:superuser@partner999.deptofsnow.org"
}
