terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 7.20"
    }
    time = {
      source  = "hashicorp/time"
      version = "~> 0.12"
    }
  }
}

provider "google" {
  region                = var.region
  user_project_override = true
}

provider "google" {
  alias                 = "admin"
  project               = var.admin_project_id
  region                = var.region
  user_project_override = true
  billing_project       = var.admin_project_id
}
