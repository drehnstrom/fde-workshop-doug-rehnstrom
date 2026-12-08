# Alaska Department of Snow — Participant Brief
## Google Public Sector FDE Academy: Skills Validation Workshop

Welcome to the workshop. Over the next three days, you will operate as a Forward Deployed Engineer (FDE) embedded with the **Alaska Department of Snow (ADS)**, a winter operations division of the Alaska Department of Transportation and Public Facilities.

ADS manages highway snow removal, mountain-pass avalanche control, and seasonal river and sea-ice roads across **8 regional offices**, **28 maintenance stations**, **161 fleet vehicles**, and roughly **240 winter personnel** (45 full-time desk staff, 78 union equipment operators, and about 115 seasonal plow and tow contractors). They have received federal emergency relief grant funding to modernize their winter operations using Google Cloud and Gemini Enterprise.

Like real customer engagements, the materials in this packet are not a clean specification. Stakeholders have competing priorities, archived documents sit alongside active policies, and the solution must satisfy **State OIT FedRAMP High** security rules while staying within an ongoing operating budget of **$50,000/year**. Your job is to make sense of the problem, push back where needed, and take a working, compliant solution to production.

---

## What Is in This Discovery Packet

* **`01_stakeholder_call_notes/`** — Auto-generated summaries and transcript excerpts from four discovery calls with ADS leadership, State OIT Security, Finance, Field Operations, Engineering, Labor Relations, Knowledge Management, and Public Communications.
* **`02_governance_and_requirements/`** — Three key intake documents:
  * `ciso_fedramp_high_directive_2026.md` — State OIT cloud, identity, and AI security rules.
  * `current_systems_overview.md` — Summary of existing ADS databases, manual workflows, and systems.
  * `stakeholder_10_item_wishlist.md` — Ten capability requests submitted by ADS division leads.
* **`03_grounding_sops/`** — Ten Markdown policy directives, engineering and math standards, formatting playbooks, FAQs, and archived manuals used both as reference specifications and as unstructured data for RAG grounding.
* **`04_seed_data/`** — Eight CSV database extracts (`offices`, `outposts`, `equipment`, `drivers`, `outpost_inventory`, `storm_events`, `dispatch_history`, and `field_observations`), `SCHEMA.md` documenting the relational schema, and `generate_seed_data.py` (see `04_seed_data/README.md` if you need to reset or refresh the CSVs).

---

## What You Will Do

The workshop is organized into **10 Challenges** across three days (**140 points total; 100 points required to pass**):

### Day 1: Discovery, Architecture and Data Foundation
1. **Challenge 1: Project Discovery and Planning (10 pts)** — Review this discovery packet in Antigravity, identify risks and stakeholder conflicts, design your architecture and rollout plan, and present your proposal in Google Slides.
2. **Challenge 2: Building a Project Backlog (10 pts)** — Evaluate all 10 stakeholder requests, classify each as `Skill`, `No-code Agent Designer`, `Pro-code ADK`, or `Rejected`, and build your prioritized engineering backlog in Google Sheets.
3. **Challenge 3: Creating a Compliant Landing Zone (10 pts)** — Provision a FedRAMP High Assured Workloads folder, key management and development projects, and Gemini Enterprise using reusable Terraform.
4. **Challenge 4: Enterprise Data and Grounding (10 pts)** — Load the structured CSV extracts into BigQuery, ingest the unstructured SOP library into a RAG data store, and configure search relevance so active policies outrank archived manuals.

### Day 2: End-to-End Agent Engineering, Security and Evaluation
5. **Challenge 5: Programming a Custom MCP Server (10 pts)** — Build and deploy a Cloud Run MCP server providing shared tools for weather forecasts, driving directions and routing, and BigQuery operational queries.
6. **Challenge 6: Building an ADK Agent (10 pts)** — Program the Regional Crew Dispatch, Routing and Weather Coordinator (Request #1) using Google ADK, deploy it to Agent Runtime, and make it available in Gemini Enterprise.
7. **Challenge 7: Security and Guardrails (10 pts)** — Harden your agent and MCP server with ADK logging callbacks, Agent Registry, Agent Gateway policies, and Model Armor with Sensitive Data Protection.
8. **Challenge 8: Evaluating Agents (10 pts)** — Build an evaluation dataset, run `adk eval`, and hill-climb prompts and model choices to meet accuracy targets.

### Day 3: Full Backlog Sprint and Budget Defense
9. **Challenge 9: Full Backlog Implementation (50 pts)** — Implement the remaining approved items from your Challenge 2 backlog across Skills, Gemini Enterprise Agent Designer, and Google ADK.
10. **Challenge 10: Tokenomics and Budget Estimation (10 pts)** — Model ongoing licensing, infrastructure, and token costs across your full solution to show how it operates within the $50,000/year budget.
