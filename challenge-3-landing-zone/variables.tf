variable "admin_project_id" {
  description = "Bootstrap/admin GCP project used for Terraform API quota and billing override."
  type        = string
  default     = "admin-project-517012"
}

variable "org_id" {
  description = "Numeric Google Cloud Organization ID (e.g., 123456789012)."
  type        = string
}

variable "billing_account_id" {
  description = "Google Cloud Billing Account ID (e.g., 012345-6789AB-CDEF01)."
  type        = string
}

variable "parent_folder_id" {
  description = "Optional parent GCP folder ID under which the Assured Workloads folder is created. Leave empty to create directly under the Organization."
  type        = string
  default     = ""
}

variable "region" {
  description = "Approved FedRAMP High US region for the Assured Workloads folder and regional resources."
  type        = string
  default     = "us-central1"

  validation {
    condition     = can(regex("^us-[a-z]+[0-9]$", var.region))
    error_message = "Region must be an approved US region (e.g., us-central1, us-east4, us-west1). Global and non-US locations are prohibited under State OIT FedRAMP High policy."
  }
}

variable "assured_workload_folder_name" {
  description = "Display name of the FedRAMP High Assured Workloads folder."
  type        = string
  default     = "fedramp-high-folder-dar"
}

variable "kms_project_id" {
  description = "Base GCP Project ID (6-25 chars; a 4-char random hex suffix is appended) for dedicated Cloud KMS / CMEK."
  type        = string
  default     = "fde-kms-project-dar"

  validation {
    condition     = length(var.kms_project_id) >= 6 && length(var.kms_project_id) <= 25 && can(regex("^[a-z][a-z0-9-]*[a-z0-9]$", var.kms_project_id))
    error_message = "kms_project_id prefix must be 6-25 characters (leaving room for the -xxxx random suffix within GCP's 30-char limit)."
  }
}

variable "kms_project_name" {
  description = "Display name of the dedicated Cloud KMS project."
  type        = string
  default     = "FDE KMS Project DAR"
}

variable "solution_project_id" {
  description = "Base GCP Project ID (6-25 chars; a 4-char random hex suffix is appended) for the ADS FDE solution/development project."
  type        = string
  default     = "fde-solution-project-dar"

  validation {
    condition     = length(var.solution_project_id) >= 6 && length(var.solution_project_id) <= 25 && can(regex("^[a-z][a-z0-9-]*[a-z0-9]$", var.solution_project_id))
    error_message = "solution_project_id prefix must be 6-25 characters (leaving room for the -xxxx random suffix within GCP's 30-char limit)."
  }
}

variable "solution_project_name" {
  description = "Display name of the ADS FDE solution/development project."
  type        = string
  default     = "FDE Solution Project DAR"
}

variable "kms_key_ring_name" {
  description = "Name of the Cloud KMS Key Ring in the KMS project."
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

variable "labels" {
  description = "Common labels applied to provisioned GCP projects."
  type        = map(string)
  default = {
    agency      = "ads"
    compliance  = "fedramp-high"
    managed_by  = "terraform"
    workshop    = "fde-academy"
  }
}
