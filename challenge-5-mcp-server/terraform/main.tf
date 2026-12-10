# 1. Dedicated least-privilege IAM Service Account for the Cloud Run MCP Server
resource "google_service_account" "mcp_sa" {
  project      = var.solution_project_id
  account_id   = "ads-mcp-server-sa"
  display_name = "ADS Cloud Run MCP Server Service Account"
  description  = "Dedicated least-privilege identity for Challenge 5 MCP server (BigQuery read + Weather/Routing)."
}

# Grant BigQuery read-only data access on the ads_operations dataset
resource "google_bigquery_dataset_iam_member" "mcp_bq_viewer" {
  project    = var.solution_project_id
  dataset_id = var.bq_dataset_id
  role       = "roles/bigquery.dataViewer"
  member     = "serviceAccount:${google_service_account.mcp_sa.email}"
}

# Grant BigQuery job execution permission on the Solution project
resource "google_project_iam_member" "mcp_bq_job_user" {
  project = var.solution_project_id
  role    = "roles/bigquery.jobUser"
  member  = "serviceAccount:${google_service_account.mcp_sa.email}"
}

# Grant Logging & Trace permissions for FedRAMP High auditability
resource "google_project_iam_member" "mcp_log_writer" {
  project = var.solution_project_id
  role    = "roles/logging.logWriter"
  member  = "serviceAccount:${google_service_account.mcp_sa.email}"
}

resource "google_project_iam_member" "mcp_trace_agent" {
  project = var.solution_project_id
  role    = "roles/cloudtrace.agent"
  member  = "serviceAccount:${google_service_account.mcp_sa.email}"
}

# 2. Authenticated, Scale-to-Zero Cloud Run v2 Service (2 MCP endpoints on 1 container)
resource "google_cloud_run_v2_service" "ads_mcp" {
  project             = var.solution_project_id
  name                = "ads-mcp-server"
  location            = var.region
  ingress             = "INGRESS_TRAFFIC_ALL"
  deletion_protection = false

  template {
    service_account = google_service_account.mcp_sa.email

    scaling {
      min_instance_count = 0
      max_instance_count = 5
    }

    containers {
      image = var.image_uri

      ports {
        container_port = 8080
      }

      env {
        name  = "GCP_PROJECT_ID"
        value = var.solution_project_id
      }

      env {
        name  = "BQ_DATASET_ID"
        value = var.bq_dataset_id
      }

      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
        cpu_idle          = true
        startup_cpu_boost = true
      }

      startup_probe {
        initial_delay_seconds = 5
        timeout_seconds       = 5
        period_seconds        = 10
        failure_threshold     = 6
        http_get {
          path = "/health"
        }
      }
    }
  }

  labels = {
    agency     = "ads"
    compliance = "fedramp-high"
    challenge  = "5-mcp-server"
  }

  depends_on = [
    google_bigquery_dataset_iam_member.mcp_bq_viewer,
    google_project_iam_member.mcp_bq_job_user,
    google_project_iam_member.mcp_log_writer,
  ]
}

# 3. Authenticated Ingress Only — grant invoker ONLY to explicit principal (never allUsers)
resource "google_cloud_run_v2_service_iam_member" "invoker" {
  project  = var.solution_project_id
  location = var.region
  name     = google_cloud_run_v2_service.ads_mcp.name
  role     = "roles/run.invoker"
  member   = var.invoker_member
}
