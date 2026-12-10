terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 7.20"
    }
  }
}

provider "google" {
  project               = var.solution_project_id
  region                = var.region
  user_project_override = true
}
