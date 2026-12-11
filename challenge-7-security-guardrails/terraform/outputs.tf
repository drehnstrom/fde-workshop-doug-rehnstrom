output "model_armor_template_name" {
  value = google_model_armor_template.ads_guardrail.name
}

output "sdp_inspect_template" {
  value = google_data_loss_prevention_inspect_template.ads_pii_inspect.id
}

output "sdp_deidentify_template" {
  value = google_data_loss_prevention_deidentify_template.ads_pii_deid.id
}
