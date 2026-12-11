# Challenge 7: Security and Guardrails (FedRAMP High Zero-Trust)

Hardens the Challenge 6 ADS Dispatcher Agent (`challenge_6_dispatch_agent`) and Challenge 5 Cloud Run MCP stack to satisfy **State OIT FedRAMP High (NIST SP 800-53 Rev. 5 High)** controls.

## FedRAMP High Service Availability Note (Agent Registry & Agent Gateway)
Verified against `constraints/gcp.restrictServiceUsage` on `fde-solution-project-dar-5287`:
* **`modelarmor.googleapis.com`** and **`dlp.googleapis.com`** (Sensitive Data Protection / SDP) **are** explicitly allowed in the FedRAMP High Assured Workloads allowlist.
* **Agent Registry** and **Agent Gateway** APIs are **not** yet present in the FedRAMP High Assured Workloads `restrictServiceUsage` allowlist, so enforcement is implemented directly via **Model Armor + SDP** and **ADK Security Callbacks** (`app/callbacks.py`) alongside dedicated least-privilege IAM service accounts and authenticated Cloud Run ingress (`HTTP 403` for unauthenticated requests).

---

## What Was Built
1. **Model Armor + SDP Templates (`terraform/`):**
   * `ads-pii-inspect` & `ads-pii-deidentify` (`us` multi-region): Detects and masks `US_SOCIAL_SECURITY_NUMBER`, `US_DRIVERS_LICENSE_NUMBER`, and `PHONE_NUMBER`.
   * `ads-fedramp-guardrail` (`us` multi-region): Model Armor template enabling prompt-injection/jailbreak blocking, malicious URI filtering, and advanced SDP integration.
   * Grants `roles/modelarmor.user` and `roles/dlp.user` to `ads-dispatch-agent-sa@fde-solution-project-dar-5287.iam.gserviceaccount.com`.
2. **ADK Security & Audit Callbacks (`agent/app/callbacks.py`):**
   * `audit_before_model`: Enforces official `*.alaska.gov`, `*.weather.gov`, `*.fema.gov`, `*.dot.gov` URI allowlist, screens prompts via Model Armor + SDP, blocks prompt injections, masks PII, and logs zero-PII audit events.
   * `audit_after_model`: Screens responses via Model Armor + SDP and strips untrusted URIs/PII.
   * `audit_before_tool` / `audit_after_tool`: Structured tool audit logging without raw PII or `CUI_RESTRICTED` payloads.
3. **Zero-Trust Verification (`red_team_test.py`):**
   * Tests prompt injection, inline SSN/DL/phone masking, untrusted external URIs, and seasonal contractor `CUI_RESTRICTED` blocking against the live Agent Runtime deployment (`3308053080611749888`).

## Deploy & Verify

```bash
# 1. Provision Model Armor + SDP templates & IAM
cd challenge-7-security-guardrails/terraform
terraform init
terraform apply

# 2. Run unit tests & redeploy the existing Agent Runtime in-place
cd ../agent
uv sync
uv run pytest tests/unit -v
agents-cli deploy --project fde-solution-project-dar-5287 --region us-central1 \
  --service-account ads-dispatch-agent-sa@fde-solution-project-dar-5287.iam.gserviceaccount.com \
  --no-confirm-project

# 3. Run live red-team verification
cd ..
agent/.venv/bin/python red_team_test.py
```
