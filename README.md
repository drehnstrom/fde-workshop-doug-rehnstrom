# fde-workshop-doug-rehnstrom

Google Public Sector FDE Academy: Skills Validation Workshop — **Alaska Department of Snow (ADS)** Modernization.

## Challenge Deliverables

* **Challenge 1 — Project Discovery & Planning:**
  * [Google Slides Project Plan](https://docs.google.com/presentation/d/1yoRN_uvDkvoYvVT_jGK2rLXEu1cgZYhqsAGKgEfS4ac/edit?usp=sharing)
  * [Challenge-1-Project-Plan.pdf](./Challenge-1-Project-Plan.pdf)
  * [Challenge-1-Presentation-Plan.md](./Challenge-1-Presentation-Plan.md)
* **Challenge 2 — Building a Project Backlog:**
  * [Google Sheets Product Backlog](https://docs.google.com/spreadsheets/d/1HYISxwzZkK8YN9U33zLscfN_DM5PsGHVKW9v8pao7pg/edit?usp=sharing)
  * [Challenge-2-Backlog-Plan.md](./Challenge-2-Backlog-Plan.md)
* **Challenge 3 — Creating a Compliant Landing Zone:**
  * [challenge-3-landing-zone/](./challenge-3-landing-zone/) (Terraform FedRAMP High Assured Workloads folder `fedramp-high-folder-dar-5287`, KMS project `fde-kms-project-dar-5287`, Solution project `fde-solution-project-dar-5287`)
* **Challenge 4 — Enterprise Data and Grounding:**
  * [challenge-4-data-grounding/](./challenge-4-data-grounding/) (BigQuery `ads_operations` + 8 tables, CMEK GCS RAG bucket, Discovery Engine `us` data store with `BoostSpec`)
* **Challenge 5 — Programming a Custom MCP Server:**
  * [challenge-5-mcp-server/](./challenge-5-mcp-server/) (2 FastMCP endpoints `/bq/mcp` & `/geo/mcp` on 1 authenticated, scale-to-zero Cloud Run service)
* **Challenge 6 — Building an ADK Agent:**
  * [challenge-6-dispatch-agent/](./challenge-6-dispatch-agent/) (Regional Crew Dispatch, Routing & Weather Coordinator deployed to Agent Runtime `3308053080611749888` with `ads-dispatch-agent-sa`)
