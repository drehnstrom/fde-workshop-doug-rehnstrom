# Enable required APIs on the dedicated KMS / Keys project
locals {
  kms_project_apis = toset([
    "cloudkms.googleapis.com",
    "logging.googleapis.com",
  ])

  # All APIs required across Challenges 3–10 on the Solution / Dev project
  solution_project_apis = toset([
    # Core, IAM & Observability (C3, C7)
    "cloudresourcemanager.googleapis.com",
    "serviceusage.googleapis.com",
    "iam.googleapis.com",
    "iamcredentials.googleapis.com",
    "logging.googleapis.com",
    "monitoring.googleapis.com",
    "cloudtrace.googleapis.com",

    # Security, Encryption & Guardrails (C3, C5, C7)
    "cloudkms.googleapis.com",
    "secretmanager.googleapis.com",
    "dlp.googleapis.com",        # Sensitive Data Protection (SDP)
    "modelarmor.googleapis.com", # Model Armor

    # Data & Grounding (C4 — bigquery.googleapis.com added in C4 after Assured Workloads allowlist)
    "storage.googleapis.com",
    "discoveryengine.googleapis.com", # Gemini Enterprise / AI Applications RAG

    # Custom MCP Server, Builds & Deployment (C5, C6, C9)
    "run.googleapis.com",
    "artifactregistry.googleapis.com",
    "cloudbuild.googleapis.com",

    # Vertex AI, ADK, Agent Runtime & Evaluation (C6, C8, C9, C10)
    "aiplatform.googleapis.com",
  ])
}

resource "google_project_service" "kms_apis" {
  provider = google.admin
  for_each = local.kms_project_apis

  project                    = google_project.kms.project_id
  service                    = each.value
  disable_dependent_services = false
  disable_on_destroy         = false
}

resource "google_project_service" "solution_apis" {
  provider = google.admin
  for_each = local.solution_project_apis

  project                    = google_project.solution.project_id
  service                    = each.value
  disable_dependent_services = false
  disable_on_destroy         = false
}

# Brief wait after API enablement so Google-managed service agents finish provisioning
resource "time_sleep" "wait_for_apis" {
  create_duration = "20s"

  depends_on = [
    google_project_service.kms_apis,
    google_project_service.solution_apis,
  ]
}
