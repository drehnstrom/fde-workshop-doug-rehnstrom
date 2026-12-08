# STATE OF ALASKA — OFFICE OF INFORMATION TECHNOLOGY (OIT)
## Cloud & AI Security Directive: FedRAMP High & Zero-Trust Governance

- **Effective Date:** November 15, 2025 *(Issued following the October 2025 Consumer AI Data Exposure Incident)*
- **Issuing Authority:** Elena Rostova, State Chief Information Security Officer (`OIT`)
- **Applies To:** Alaska Department of Snow (`ADS` / `AKDOT&PF`) — Winter Operations Modernization Initiative
- **Data Sensitivity Scope:** Federal Emergency Grant Records, Critical Infrastructure Ordnance Data (`CUI_RESTRICTED`), and Stranded-Motorist Citizen Personal Data (`HIGH` Confidentiality & Integrity)

---

## 1. Landing Zone & FedRAMP High Posture

Because ADS winter operations systems process federal disaster reimbursement records, critical-infrastructure avalanche munition stockpiles, and emergency citizen distress intakes (`SSN`, `Driver's License`, `Phone Number`, medical notes), all cloud infrastructure and AI workloads must satisfy **FedRAMP High (NIST SP 800-53 Rev. 5 High Baseline)** controls inside the State of Alaska Google Cloud Organization:

1. **Assured Workloads (`FedRAMP High`) Folder:**
   - All project resources must be provisioned inside a **Google Cloud Assured Workloads (`FedRAMP High`)** folder within the State Organization.
   - All regional compute, storage, database, and AI model/runtime endpoints must reside strictly within approved **FedRAMP High / FIPS 140-3 validated US regions**. Where Google Cloud platform services require multi-regional configuration (such as **Gemini Enterprise / Discovery Engine** apps and search data stores), only the **`us` multi-region** is permitted (`global` and non-US locations are strictly prohibited).
2. **Organization Policy & Encryption Hygiene:**
   - Maintain compliance with Assured Workloads organization constraints—including US-only resource location policies (`constraints/gcp.resourceLocations`), disabled service-account key file creation (`constraints/iam.disableServiceAccountKeyCreation`), and restricted public service ingress.
   - Use **Cloud KMS Customer-Managed Encryption Keys (`CMEK`)** where supported for persistent sensitive data stores, and TLS 1.2+ encryption in transit across all internal and external service calls. *(Note: Where network perimeter evaluation is needed during pilot testing, use dry-run logging rather than hard IP perimeter lockouts that block authorized engineering workstations).*

---

## 2. Identity, Authentication & Role-Based Access Matrix

The State of Alaska standardizes on **Google Workspace and Google Cloud Identity** for enterprise single sign-on (`SSO`) and group-based IAM access control. Anonymous public endpoints (`--allow-unauthenticated`), shared group passwords, seasonal dash-card passcodes, and static `.json` service account key files are **strictly prohibited**.

| Identity Tier | Headcount / Scope | Authentication & IAM Principal Type | Permitted Operational Access | Prohibited Access (Hard Boundary) |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1: Full-Time State Staff (`STATE_FTE`)** | `45` Desk Staff (Dispatchers, Foremen, Engineers, Finance, Comms) + `78` Union Equipment Operators | Organizational Google Workspace / Cloud Identity accounts & `STATE_FTE` IAM groups | Full role-appropriate access to `ALL_PERSONNEL` and `STATE_FTE_ONLY` SOPs, central operations tables, approved operational agents/workflows, FEMA Category B claims, and (for authorized personnel) `CUI_RESTRICTED` avalanche munition records. | Must still pass through inline `Model Armor + SDP` redaction so raw Citizen SSNs and license numbers are masked in logs and chat transcripts. |
| **Tier 2: Seasonal Contractors (`SEASONAL_CONTRACTOR`)** | `~115` Seasonal Plow & Private Tow Recovery Contractors | Scoped Cloud Identity contractor group accounts (individual SSO login required; no full enterprise desk seat required) | Read access to `ALL_PERSONNEL` safety/shift SOPs and scoped highway/equipment lookups relevant to assigned standard plow or recovery duties. | **STRICTLY BLOCKED** from: (1) `STATE_FTE_ONLY` federal grant financials, (2) `CUI_RESTRICTED` M101 howitzer shell bunker counts and ordnance SOPs, (3) dispatching/operating `M101_AVALANCHE_RIG` or `ICE_PENETRATING_RADAR_TRUCK` units, and (4) viewing unredacted Citizen PII records. |
| **Tier 3: Workload & Agent Service Identities** | Every deployed AI agent, workflow, and backend tool service | Dedicated, per-service Google Cloud **IAM Service Account** (`least-privilege` roles only) | Scoped read/write permissions strictly limited to the specific BigQuery datasets, data stores, Cloud Run endpoints, or Vertex AI APIs required by that workload. | **Zero Default Compute Engine Service Account** (`*-compute@developer.gserviceaccount.com`) usage; **zero personal developer credentials** in deployed services; **zero hardcoded API keys or secrets** in source code, container images, or query strings. |

---

## 3. Inline AI Guardrails & Agent Governance

1. **Model Armor + Sensitive Data Protection (`SDP`) Enforcement:**
   - Every conversational assistant and external/field text-processing workflow must enforce **Google Cloud Model Armor** integrated with **Sensitive Data Protection (`SDP`)** across both user inputs and model/tool outputs:
     - **Prompt Injection & Jailbreak Protection:** Detect and block prompt-injection, system-prompt override, and jailbreak payloads before tool execution or data retrieval occurs.
     - **Inline PII Inspection & De-Identification:** Automatically inspect prompts and responses and mask sensitive personal identifiers—specifically `US_SOCIAL_SECURITY_NUMBER`, `US_DRIVERS_LICENSE_NUMBER`, and `PHONE_NUMBER`—so raw citizen identifiers never persist in unredacted logs, chat histories, or public Alaska 511 drafts.
     - **Malicious / Untrusted URI Filtering:** Block untrusted external links outside official government and operational domains (such as `*.alaska.gov`, `*.weather.gov`, `*.fema.gov`, and `*.dot.gov`).
2. **Centralized Agent & Tool Governance (`Agent Registry` & `Agent Gateway`):**
   - All production AI agents and custom MCP tool servers must be centrally inventoried in **Agent Registry** and authenticated/governed through **Agent Gateway** policies rather than exposed as unmanaged standalone URLs.

---

## 4. Pre-Deployment Security Readiness Requirements (ATO Gate)

Prior to promoting any infrastructure configuration, container, tool service, or AI agent into the ADS environment, engineering teams must execute a pre-deployment compliance check verifying:

1. **Folder & Region Placement:** Resources target the `FedRAMP High` Assured Workloads folder and approved US-only locations (approved US regions for regional services, and `us` multi-region only where required by Gemini Enterprise / Discovery Engine; never `global`).
2. **Service Account Hygiene:** Every Cloud Run service, workflow, or agent specifies a dedicated custom IAM Service Account with least-privilege roles—no default compute service accounts and no exported `.json` keys.
3. **Authenticated Ingress Only:** Zero internal operational or citizen-intake endpoints deployed with `--allow-unauthenticated` or shared query-string passcodes.
4. **Secret & Query Safety:** Zero hardcoded credentials/tokens in code or environment literals (use Secret Manager where external API keys are required), and parameterized queries for all database lookups.
5. **Guardrail Attachment:** Model Armor + SDP templates and role-based `CUI_RESTRICTED` / `SEASONAL_CONTRACTOR` data filters are active and verified.
