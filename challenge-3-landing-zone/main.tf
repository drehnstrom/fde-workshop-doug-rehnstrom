module "fedramp_landing_zone" {
  source = "./modules/fedramp_landing_zone"

  providers = {
    google       = google
    google.admin = google.admin
    google-beta  = google-beta
  }

  org_id                       = var.org_id
  billing_account_id           = var.billing_account_id
  parent_folder_id             = var.parent_folder_id
  region                       = var.region
  assured_workload_folder_name = var.assured_workload_folder_name
  kms_project_id               = var.kms_project_id
  kms_project_name             = var.kms_project_name
  solution_project_id          = var.solution_project_id
  solution_project_name        = var.solution_project_name
  kms_key_ring_name            = var.kms_key_ring_name
  artifact_repo_id             = var.artifact_repo_id
  enforce_folder_org_policies  = var.enforce_folder_org_policies
  labels                       = var.labels
}
