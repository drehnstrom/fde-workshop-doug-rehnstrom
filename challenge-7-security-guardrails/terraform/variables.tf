variable "solution_project_id" {
  description = "ADS FDE Solution Project ID."
  type        = string
}

variable "location" {
  description = "Model Armor & SDP location (us multi-region for FedRAMP High)."
  type        = string
  default     = "us"
}

variable "agent_service_account" {
  description = "Dedicated least-privilege Service Account for the ADS ADK agent."
  type        = string
  default     = "ads-dispatch-agent-sa@fde-solution-project-dar-5287.iam.gserviceaccount.com"
}
