---
name: ads-fedramp-ato-review
description: Performs a State of Alaska OIT FedRAMP High pre-deployment security and ATO readiness audit on Terraform, Cloud Run, ADK agent, and MCP configurations for the Alaska Department of Snow (ADS). Use before deploying or promoting infrastructure, containers, or agents.
---

# ADS FedRAMP High ATO Pre-Deployment Review

Audit infrastructure-as-code (`.tf`), Cloud Run manifests, ADK agent code, and MCP server configs against the **State of Alaska OIT Cloud & AI Security Directive (FedRAMP High & Zero-Trust Governance)**.

## 1. Mandatory 5-Point ATO Checklist

Check every item and report `PASS`, `FAIL` (with file/line), or `N/A`:

1. **Folder & Region Placement (`constraints/gcp.resourceLocations`)**
   - Resources must target the **Assured Workloads (`FedRAMP High`)** folder.
   - Regional compute, storage, KMS, Cloud Run, and BigQuery resources must reside in **approved US FedRAMP High regions** (e.g., `us-central1`, `us-west1`).
   - Multi-regional services (Gemini Enterprise / Discovery Engine, Model Armor, Vertex AI global-style endpoints) must use **`us` multi-region only** — **`global` and non-US locations are strictly prohibited**.
   - Persistent sensitive stores should use **Cloud KMS CMEK** where supported.

2. **Service Account Hygiene (`constraints/iam.disableServiceAccountKeyCreation`)**
   - Every Cloud Run service, workflow, or ADK agent must specify a **dedicated, least-privilege IAM Service Account**.
   - **Zero** Default Compute Engine Service Account (`*-compute@developer.gserviceaccount.com`) usage in runtime deployments.
   - **Zero** exported `.json` service account key files or personal developer credentials.

3. **Authenticated Ingress Only**
   - **Zero** internal operational or citizen-intake endpoints deployed with `--allow-unauthenticated` or `allUsers` invoker bindings.
   - Require Google Workspace / Cloud Identity SSO or IAM/OIDC token authentication (e.g., `run.invoker` + ID token).
   - **Zero** shared group passwords, seasonal dash-card passcodes, or query-string auth tokens.

4. **Secret & Query Safety**
   - **Zero** hardcoded API keys, bearer tokens, passwords, or secrets in source code, Terraform literals, container images, or query strings (use Secret Manager if an external secret is required).
   - All BigQuery / SQL lookups must use **parameterized queries** (`@param`) rather than string interpolation.

5. **Inline Guardrails & Role-Based Filtering**
   - Conversational agents and text workflows must attach **Model Armor + Sensitive Data Protection (`SDP`)** across inputs and outputs (`US_SOCIAL_SECURITY_NUMBER`, `US_DRIVERS_LICENSE_NUMBER`, `PHONE_NUMBER` redaction + prompt-injection/jailbreak + untrusted URI filtering allowing only `*.alaska.gov`, `*.weather.gov`, `*.fema.gov`, `*.dot.gov`).
   - Enforce `STATE_FTE` vs. `SEASONAL_CONTRACTOR` RBAC: block contractors from `STATE_FTE_ONLY` FEMA financials, `CUI_RESTRICTED` M101 105mm munition counts, and `M101_AVALANCHE_RIG` / `ICE_PENETRATING_RADAR_TRUCK` operations.

## 2. Output Format

Present findings as:
- **ATO Readiness Verdict:** `APPROVED FOR PROMOTION` or `BLOCKED — REMEDIATION REQUIRED`
- **Checklist Table:** Item | Status (`PASS`/`FAIL`) | Evidence (`file:line`) | Remediation
- **Critical Blockers:** Bulleted fixes for any `FAIL` items.
