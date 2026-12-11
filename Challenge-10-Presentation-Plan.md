# Challenge 10: Final Presentation Plan — ADS Modernization, Tokenomics & Budget Defense

**Target Deck:** [Google Slides Presentation (`1x_B6ekcwxKdvO2LuCTiMJLzXKbpKyi0-F5V1FQrn5hI`)](https://docs.google.com/presentation/d/1x_B6ekcwxKdvO2LuCTiMJLzXKbpKyi0-F5V1FQrn5hI/edit?usp=sharing)  
**Audience:** ADS Executive Sponsors (Marcus Vance, CIO; David Chen, CFO; Elena Rostova, CISO; Division Leads)

---

## Slide-by-Slide Outline (10 Slides)

### Slide 1 — Title Slide
- **Title:** Alaska Department of Snow (ADS): Production Modernization & Budget Defense
- **Subtitle:** FedRAMP High Architecture, Multi-Model Evaluation, and `<$50k/yr` FinOps Plan
- **Metadata:** Google Public Sector FDE Academy | Challenge 10 Final Briefing

### Slide 2 — Executive Summary & Work Completed (Challenges 1–9)
- **Foundation (Ch 1–4):** Assured Workloads `FedRAMP High` landing zone (Terraform), CMEK KMS keys, BigQuery operational tables (8 CSVs), and Discovery Engine RAG (`ads-sops-datastore-v2`) with active 2026 policy boosting over archived 2022/2023 manuals.
- **Shared Tools & Agents (Ch 5–7, 9):**
  - **Cloud Run MCP Server** (`/bq/mcp`, `/geo/mcp` — BigQuery + NWS weather + OSRM routing, IAM authenticated).
  - **2 Deployed ADK Agents** on Vertex AI Agent Runtime & published to Gemini Enterprise:
    - `#1` Regional Crew Dispatch, Routing & Weather Coordinator
    - `#5` Ice-Road Bearing Capacity & Storm Cost Calculator (deterministic Python math)
  - **1 No-Code Agent (`#6`)** in Agent Designer (Winter Policy & Union FAQ Advisor over RAG).
  - **4 Reusable Skills (`#9`, `#2`, `#4`, `#7`)** (`$0` hosting): FedRAMP ATO Review (Antigravity) + FEMA SitRep, Alaska 511 Bulletin, Avalanche Danger Rating (Gemini Enterprise).
- **Security & Evaluation (Ch 7–8):** Inline **Model Armor + SDP** PII/CUI/prompt-injection guardrails + **50-case** multi-model benchmark.

### Slide 3 — Architecture & FedRAMP High Security Findings
- **What Worked:** Assured Workloads (`us-central1` compute + `us` multi-region AI/RAG), dedicated least-privilege Service Accounts, authenticated Cloud Run ingress (`roles/run.invoker`), and ADK `before_model`/`after_model`/`after_tool` callbacks for Model Armor + SDP redaction.
- **Key Platform Findings:**
  1. **Agent Gateway & Agent Registry** are not supported under FedRAMP High -> enforced governance & safety directly via ADK callbacks + IAM OIDC auth.
  2. **Gemini Enterprise Custom MCP Form** only supports 3P `OAuth 2.0` or `No authentication` -> kept MCP-backed agents in ADK rather than opening Cloud Run to `allUsers`.
  3. **Assured Workloads BigQuery Opt-In:** Required manual folder-level service allowlist update before BigQuery API activation.

### Slide 4 — Challenge 8 Evaluation Findings (50-Case Benchmark)
- **Setup:** 50 ADS cases across 7 categories, graded independently by **`gemini-4-carbon`** (`ads_policy_grounded_factuality`) + Vertex AI `final_response_quality_v2`.
- **Results Table:**
  - `gemini-3.8-flash`: **12m 56s**, 275 tool calls (~5.6/case), **0.7585** (`73.47%` pass) quality, **4.98/5.0** policy compliance, **~\$0.15–\$0.25 / 50 cases**.
  - `gemini-4-hydrogen`: **15m 33s**, 343 tool calls (~6.9/case), 0.7107 (`70.00%` pass) quality, **4.98/5.0** policy compliance, ~\$0.35–\$0.60 / 50 cases.
  - `gemini-4-neon`: **14m 17s**, 293 tool calls (~6.0/case), 0.7049 (`68.75%` pass) quality, **5.00/5.0** policy compliance, ~\$0.60–\$1.10 / 50 cases.
  - **`gemini-4-carbon`:** **Excluded** after 6-case smoke test took **8m 23s** (~84s/case + 1 timeout) — too slow for real-time dispatch; retained strictly as offline CI judge.
- **Winner:** **`gemini-3.8-flash`** (best price/performance/accuracy; fewest redundant tool calls).

### Slide 5 — Tokenomics: How We Control AI & Tool Token Burn
- **Why Tokenomics Matters in Multi-Turn Agents:** Each dispatch query triggers ~5.6 sequential tool calls, replaying system instructions + tool schemas + RAG/BigQuery payloads.
- **4 Built-In Cost Levers:**
  1. **Right-Sized Model (`gemini-3.8-flash`):** ~2–4x cheaper per token than Hydrogen/Neon and ~20% fewer tool turns than Hydrogen (`275` vs `343`).
  2. **Right-Sized Surface Mix:** 4 Skills (`$0` runtime) + 1 No-Code RAG FAQ (no MCP round-trips) + 2 ADK agents (only where state/math/MCP is required).
  3. **Deterministic Python Math (`#5`):** Zero wasted reasoning tokens on Modified Gold's Formula or FEMA 75/25 splits.
  4. **Scale-to-Zero Serverless:** Cloud Run (`min_instances = 0`) and Agent Runtime pay only during active winter storm bursts.

### Slide 6 — Annual Operating Budget Estimate (`<$50,000 / Year`)
- **Budget Ceiling:** **\$50,000 / year** (~\$4,167 / month) vs. rejected **\$145,000 / year** vendor quote.
- **Projected Annual Run-Rate Breakdown:**

| Cost Category | Sizing Assumption | Est. Monthly | Est. Annual |
| :--- | :--- | ---: | ---: |
| **Gemini Enterprise Named Seats** | 45 full-time desk staff @ \$30/mo | \$1,350 | **\$16,200** |
| **Seasonal / Field Access** | 193 union & seasonal operators via scoped SSO / 511 / dispatchers (no full desk seats) | \$0 | **\$0** |
| **Vertex AI LLM Tokens (`gemini-3.8-flash`)** | ~10,000–15,000 queries/yr (~15k–25k in + 2k out tokens/query) | \$15 – \$45 | **\$180 – \$540** |
| **Discovery Engine RAG (`ads-sops-datastore-v2`)** | 10 SOPs + search queries (~15k/yr) | \$50 – \$120 | **\$600 – \$1,440** |
| **Model Armor + SDP Guardrails** | Inline prompt/response + DLP PII inspection | \$100 – \$250 | **\$1,200 – \$3,000** |
| **Cloud Run MCP + Agent Runtime** | Scale-to-zero (`min=0`), winter surge bursts | \$150 – \$350 | **\$1,800 – \$4,200** |
| **BigQuery + Cloud KMS + Cloud Logging** | 8 small operational tables (<1 GB), CMEK keys, audit logs | \$75 – \$150 | **\$900 – \$1,800** |
| **TOTAL PROJECTED RUN-RATE** | **Includes 20–30% storm-surge buffer** | **~\$1,735 – \$2,265** | **~\$20,880 – \$27,180** |

- **Headroom Under Cap:** **~\$22,820 – \$29,120 / year remaining** (~46–58% under the \$50,000/yr ceiling!).

### Slide 7 — Remaining Backlog & Next Steps (Post-Workshop)
- **Already Completed:** #1 Crew Dispatch, #5 Ice-Road & Cost Calc, #6 Policy & Union FAQ (no-code), #9/#2/#4/#7 Skills, #10 Rejected.
- **Remaining Low/Medium Effort Items:**
  - `#8` Morning 06:00 Statewide Briefing (scheduled Cloud Scheduler / ADK batch workflow).
  - `#3` Operations Desk Front-Door Assistant (unified router once cross-agent delegation is finalized).
  - Production hardening: graceful refusal wrapper for Model Armor `SAFETY` blocks (`case[25]`).

### Slide 8 — What We Have Learned
- **1. Architecture Beats Frontier-Model Brutes:** Constraining the problem with deterministic Python tools (`#5`), structured MCP endpoints, and active-policy RAG boosting lets **`gemini-3.8-flash`** match or beat heavier models at a fraction of the cost and latency.
- **2. Test Reality Early (FedRAMP High & Model Latency):** Always verify platform features in the actual Assured Workloads environment (`Agent Gateway` unavailability, `us` multi-region rules, BigQuery folder opt-in) and benchmark latency (`gemini-4-carbon` 84s/case).
- **3. Be Skeptical of "All-Green" AI Evals:** Synthetic evals catch real plumbing, timeout, and guardrail-exception bugs, but generic autoraters penalize security refusals and clean prompts create ceiling effects — pair LLM judges with deterministic assertions and real user logs.
- **4. FinOps Is an Architecture Decision:** Avoiding unnecessary enterprise seats for 193 field/seasonal staff and using `$0`-hosting Skills for templates/rubrics saves **>\$115,000/year** vs. a naive all-seat/always-on architecture.

### Slide 9 — Q&A
- **Title:** Questions & Discussion
- **Subtitle:** Alaska Department of Snow — Winter Operations Modernization
- **Key Links / Artifacts:** `challenge-8-evaluation/COMPARISON_REPORT.md`, `challenge-9-implementation/`
