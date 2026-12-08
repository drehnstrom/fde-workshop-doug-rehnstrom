# 4-character lowercase hex suffix (e.g., "a3f9") so folder, project IDs, and GCS bucket are repeatable and globally unique
resource "random_id" "suffix" {
  byte_length = 2
}

# 1. FedRAMP High Assured Workloads Folder
resource "google_assured_workloads_workload" "ads_fedramp_high" {
  provider                     = google.admin
  organization                 = var.org_id
  location                     = var.region
  display_name                 = "${var.assured_workload_folder_name}-${random_id.suffix.hex}"
  compliance_regime            = "FEDRAMP_HIGH"
  billing_account              = "billingAccounts/${var.billing_account_id}"
  provisioned_resources_parent = var.parent_folder_id != "" ? "folders/${var.parent_folder_id}" : null
}

locals {
  # Extract the numeric GCP folder ID provisioned by Assured Workloads
  consumer_folder_id = [
    for r in google_assured_workloads_workload.ads_fedramp_high.resources :
    r.resource_id if r.resource_type == "CONSUMER_FOLDER"
  ][0]
}

# 2. Dedicated Cloud KMS / CMEK Project inside the Assured Workloads Folder
resource "google_project" "kms" {
  provider            = google.admin
  name                = var.kms_project_name
  project_id          = "${var.kms_project_id}-${random_id.suffix.hex}"
  folder_id           = local.consumer_folder_id
  billing_account     = var.billing_account_id
  auto_create_network = false
  deletion_policy     = "DELETE"
  labels              = merge(var.labels, { role = "kms" })
}

# 3. ADS FDE Solution / Development Project inside the Assured Workloads Folder
resource "google_project" "solution" {
  provider            = google.admin
  name                = var.solution_project_name
  project_id          = "${var.solution_project_id}-${random_id.suffix.hex}"
  folder_id           = local.consumer_folder_id
  billing_account     = var.billing_account_id
  auto_create_network = false
  deletion_policy     = "DELETE"
  labels              = merge(var.labels, { role = "solution-dev" })
}
