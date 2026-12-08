variable "org_id" {
  description = "Numeric Google Cloud Organization ID."
  type        = string
}

variable "billing_account_id" {
  description = "Google Cloud Billing Account ID."
  type        = string
}

variable "parent_folder_id" {
  description = "Optional parent GCP folder ID. Leave empty to place under the Organization root."
  type        = string
  default     = ""
}

variable "region" {
  description = "Approved US region for Assured Workloads."
  type        = string
}

variable "assured_workload_folder_name" {
  description = "Display name of the FedRAMP High Assured Workloads folder."
  type        = string
}

variable "kms_project_id" {
  description = "Project ID for the dedicated Cloud KMS project."
  type        = string
}

variable "kms_project_name" {
  description = "Display name for the dedicated Cloud KMS project."
  type        = string
}

variable "solution_project_id" {
  description = "Project ID for the ADS FDE solution/development project."
  type        = string
}

variable "solution_project_name" {
  description = "Display name for the ADS FDE solution/development project."
  type        = string
}

variable "labels" {
  description = "Labels applied to provisioned projects."
  type        = map(string)
  default     = {}
}

variable "kms_key_ring_name" {
  description = "Name of the Cloud KMS Key Ring created in the KMS project."
  type        = string
  default     = "ads-fedramp-keyring"
}

variable "artifact_repo_id" {
  description = "Artifact Registry Docker repository ID for Cloud Run MCP and ADK container images."
  type        = string
  default     = "ads-containers"
}

variable "enforce_folder_org_policies" {
  description = "Whether to enforce folder-level Org Policies blocking static SA keys and default SA grants."
  type        = bool
  default     = true
}
