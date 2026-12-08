# Folder-level Org Policy guardrails reinforcing State OIT FedRAMP High IAM hygiene
# Note: Assured Workloads (FEDRAMP_HIGH) automatically enforces US-only resource locations.
# Set enforce_folder_org_policies = false if these constraints are already enforced at the Org root
# or if the deployer identity does not hold roles/orgpolicy.policyAdmin.

resource "google_org_policy_policy" "disable_sa_key_creation" {
  provider = google.admin
  count    = var.enforce_folder_org_policies ? 1 : 0

  name   = "folders/${local.consumer_folder_id}/policies/iam.disableServiceAccountKeyCreation"
  parent = "folders/${local.consumer_folder_id}"

  spec {
    rules {
      enforce = "TRUE"
    }
  }
}

resource "google_org_policy_policy" "disable_default_sa_grants" {
  provider = google.admin
  count    = var.enforce_folder_org_policies ? 1 : 0

  name   = "folders/${local.consumer_folder_id}/policies/iam.automaticIamGrantsForDefaultServiceAccounts"
  parent = "folders/${local.consumer_folder_id}"

  spec {
    rules {
      enforce = "TRUE"
    }
  }
}
