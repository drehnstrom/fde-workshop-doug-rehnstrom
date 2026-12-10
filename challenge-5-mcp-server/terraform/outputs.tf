output "mcp_service_url" {
  value = google_cloud_run_v2_service.ads_mcp.uri
}

output "mcp_bq_endpoint" {
  value = "${google_cloud_run_v2_service.ads_mcp.uri}/bq/mcp"
}

output "mcp_geo_endpoint" {
  value = "${google_cloud_run_v2_service.ads_mcp.uri}/geo/mcp"
}

output "mcp_service_account" {
  value = google_service_account.mcp_sa.email
}
