terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source                = "hashicorp/google"
      version               = ">= 7.20"
      configuration_aliases = [google.admin]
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
