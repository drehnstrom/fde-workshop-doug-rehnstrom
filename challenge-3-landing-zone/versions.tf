terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 7.20"
    }
    google-beta = {
      source  = "hashicorp/google-beta"
      version = ">= 7.20"
    }
    time = {
      source  = "hashicorp/time"
      version = "~> 0.12"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
}

# Default provider: bills quota to each resource's own target project (KMS project, Solution project)
provider "google" {
  region                = var.region
  user_project_override = true
}

provider "google-beta" {
  region                = var.region
  user_project_override = true
}

# Admin provider: bills quota to admin-project-517012 for Org/Folder-level resources (Assured Workloads, Org Policies, Project creation)
provider "google" {
  alias                 = "admin"
  project               = var.admin_project_id
  region                = var.region
  user_project_override = true
  billing_project       = var.admin_project_id
}
