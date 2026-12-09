output "rag_bucket_name" {
  value = google_storage_bucket.rag_sops.name
}

output "rag_bucket_url" {
  value = google_storage_bucket.rag_sops.url
}

output "bq_dataset_id" {
  value = google_bigquery_dataset.ads_operations.dataset_id
}

output "rag_data_store_id" {
  value = google_discovery_engine_data_store.ads_sops.data_store_id
}

output "rag_data_store_name" {
  value = google_discovery_engine_data_store.ads_sops.name
}

output "rag_search_engine_id" {
  value = google_discovery_engine_search_engine.ads_search.engine_id
}
