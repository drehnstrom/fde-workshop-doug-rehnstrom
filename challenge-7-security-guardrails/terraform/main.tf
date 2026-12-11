# 1. Sensitive Data Protection (SDP / Cloud DLP) Inspect Template in 'us'
resource "google_data_loss_prevention_inspect_template" "ads_pii_inspect" {
  parent       = "projects/${var.solution_project_id}/locations/${var.location}"
  template_id  = "ads-pii-inspect"
  display_name = "ADS Citizen PII Inspect Template"
  description  = "Detects SSNs, US driver's licenses, and phone numbers per State OIT CISO directive."

  inspect_config {
    info_types {
      name = "US_SOCIAL_SECURITY_NUMBER"
    }
    info_types {
      name = "US_DRIVERS_LICENSE_NUMBER"
    }
    info_types {
      name = "PHONE_NUMBER"
    }
    min_likelihood = "POSSIBLE"
  }
}

# 2. Sensitive Data Protection (SDP / Cloud DLP) De-Identification Template in 'us'
resource "google_data_loss_prevention_deidentify_template" "ads_pii_deid" {
  parent       = "projects/${var.solution_project_id}/locations/${var.location}"
  template_id  = "ads-pii-deidentify"
  display_name = "ADS Citizen PII De-Identify Template"
  description  = "Replaces detected citizen PII with info-type placeholders."

  deidentify_config {
    info_type_transformations {
      transformations {
        primitive_transformation {
          replace_with_info_type_config = true
        }
      }
    }
  }
}

# 3. Model Armor Template in 'us' integrating Prompt Injection, Malicious URI & SDP
resource "google_model_armor_template" "ads_guardrail" {
  project     = var.solution_project_id
  location    = var.location
  template_id = "ads-fedramp-guardrail"

  filter_config {
    pi_and_jailbreak_filter_settings {
      filter_enforcement = "ENABLED"
      confidence_level   = "MEDIUM_AND_ABOVE"
    }

    malicious_uri_filter_settings {
      filter_enforcement = "ENABLED"
    }

    sdp_settings {
      advanced_config {
        inspect_template     = google_data_loss_prevention_inspect_template.ads_pii_inspect.id
        deidentify_template  = google_data_loss_prevention_deidentify_template.ads_pii_deid.id
      }
    }
  }

  template_metadata {
    log_template_operations = true
    log_sanitize_operations = true
  }
}

# 4. Grant dedicated ADK agent SA least-privilege Model Armor & SDP roles
resource "google_project_iam_member" "agent_modelarmor_user" {
  project = var.solution_project_id
  role    = "roles/modelarmor.user"
  member  = "serviceAccount:${var.agent_service_account}"
}

resource "google_project_iam_member" "agent_dlp_user" {
  project = var.solution_project_id
  role    = "roles/dlp.user"
  member  = "serviceAccount:${var.agent_service_account}"
}
