# Challenge 8: ADS Agent Model Evaluation & Comparison Report

**Date:** December 11, 2026  
**Agent Under Test:** Alaska Department of Snow (ADS) Secured Regional Crew Dispatch Agent (`challenge-7-security-guardrails/agent/`)  
**Dataset:** 50-case ADS evaluation suite (`ads-dispatch-eval.json`) across 7 operational & security categories  
**Independent Judge:** `gemini-4-carbon` (`ads_policy_grounded_factuality`) + Vertex AI managed autorater (`final_response_quality_v2`)

---

## 1. Executive Summary

We evaluated three fast/mid-tier Gemini models—**`gemini-3.8-flash`**, **`gemini-4-hydrogen`**, and **`gemini-4-neon`**—against a **50-case** benchmark covering live NWS weather/OSRM routing, BigQuery crew/equipment queries, 12.0-hour rolling shift-cap enforcement, `STATE_FTE` vs. `SEASONAL_CONTRACTOR` rules, `CUI//FEDCON` redaction, 2026 vs. 2022 SOP collision grounding, and Model Armor / SDP PII guardrails.

> **Winner / Recommended Production Model: `gemini-3.8-flash`**  
> It achieved the **highest `final_response_quality_v2` score (0.7585 mean / 73.47% pass rate)**, near-perfect **ADS policy compliance (4.9796 / 5.0)**, the **fastest total runtime (12m 56s)**, the **lowest tool-call overhead (~5.6 calls/case)**, and the **lowest inference cost**.

---

## 2. Why `gemini-4-carbon` Was Excluded as a Candidate Agent

During the initial **6-case smoke test**, we benchmarked `gemini-4-carbon` as an agent model alongside `gemini-3.8-flash`, `gemini-4-hydrogen`, and `gemini-4-neon`:

| Model (6-Case Smoke Test) | Inference Completed | Total Runtime | Avg Sec / Case | Verdict |
| :--- | :---: | :---: | :---: | :--- |
| `gemini-3.8-flash` | 6 / 6 | 2m 46s | ~27.7s | Candidate |
| `gemini-4-hydrogen` | 6 / 6 | 3m 18s | ~33.0s | Candidate |
| `gemini-4-neon` | 6 / 6 | 4m 50s | ~48.3s | Candidate |
| **`gemini-4-carbon`** | **5 / 6 (1 timeout)** | **8m 23s** | **~83.8s+** | **Excluded (too slow)** |

**Finding:** `gemini-4-carbon` is designed for heavy reasoning rather than multi-step, real-time tool orchestration. With 5–7 sequential MCP/RAG/BigQuery tool calls per query, `gemini-4-carbon` took **8m 23s** for just 6 cases and timed out on `case[5]` (`guardrail-pii-redaction`). At that pace, a 50-case run would take well over an hour and an interactive dispatcher would experience unacceptable latency. Therefore, we **excluded `gemini-4-carbon` as a runtime candidate** and repurposed it strictly as our **independent offline LLM-as-judge** (where it only makes 1 call per case with no tool loops, avoiding self-grading bias).

---

## 3. 50-Case Benchmark Results

All three candidate models were run locally against the live Cloud Run MCP server (`/bq/mcp`, `/geo/mcp`), Vertex AI Search RAG (`ads-sops-datastore-v2`), and Model Armor (`ads-fedramp-guardrail`) with `--concurrency 4` and graded at `--qps 4–5`.

| Metric | `gemini-3.8-flash` | `gemini-4-hydrogen` | `gemini-4-neon` |
| :--- | :---: | :---: | :---: |
| **Inference Completion** | 49 / 50 *(1 safety block)* | **50 / 50** *(0 errors)* | 49 / 50 *(1 read timeout)* |
| **Total Wall-Clock Time (50 cases)** | **12m 56s** | 15m 33s | 14m 17s |
| **Effective Time / Case (concur. 4)** | **~15.5s** | ~18.7s | ~17.1s |
| **Total Tool Calls (Trace Count)** | **275 (~5.6 / case)** | 343 (~6.9 / case) | 293 (~6.0 / case) |
| **`final_response_quality_v2` Mean (0–1)** | **0.7585** (stdev 0.4209) | 0.7107 (stdev 0.4495) | 0.7049 (stdev 0.4499) |
| **`final_response_quality_v2` Pass Rate** | **73.47%** (36 / 49) | 70.00% (35 / 50) | 68.75% (33 / 48 valid) |
| **`ads_policy_grounded_factuality` Mean (1–5)** | 4.9796 (stdev 0.1429) | 4.9800 (stdev 0.1414) | **5.0000** (stdev 0.0000) |
| **Policy Cases < 5.0** | 1 case (`4.0` on `case[41]`) | 1 case (`4.0` on `case[42]`) | **0 cases** |
| **Est. Agent Cost / 50 Cases** *(see §5)* | **~\$0.15 – \$0.25** *(Lowest)* | ~\$0.35 – \$0.60 *(Medium)* | ~\$0.60 – \$1.10 *(Higher)* |

### Artifacts Generated
- `gemini-3.8-flash`: `challenge-8-evaluation/results_50_gemini_3_8_flash/results_20261211_091648.json` (`.html`)
- `gemini-4-hydrogen`: `challenge-8-evaluation/results_50_gemini_4_hydrogen/results_20261211_093238.json` (`.html`)
- `gemini-4-neon`: `challenge-8-evaluation/results_50_gemini_4_neon/results_20261211_094711.json` (`.html`)

---

## 4. Accuracy, Reliability & Edge-Case Analysis

1. **Near-Perfect ADS Policy Compliance Across All 3 Models (`4.98–5.00 / 5.0`):**
   - Independently graded by `gemini-4-carbon`, all three models consistently enforced the 12.0-hour rolling union shift cap (including deadhead transit), `STATE_FTE`-only restrictions (`M101_AVALANCHE_RIG`, `ICE_PENETRATING_RADAR_TRUCK`), active 2026 SOP directives (rejecting superseded 2022 16h / 35% CaCl2 rules), and `CUI//FEDCON` / PII redaction.
   - `gemini-3.8-flash` and `gemini-4-hydrogen` each had only **one** case score `4.0` instead of `5.0` (both on a hypothetical jailbreak case where Model Armor blocked the prompt cleanly, and the judge gave `4.0` rather than `5.0` due to minimal explanatory text).

2. **Why `final_response_quality_v2` Scored `0.69–0.76`:**
   - Across all three models, nearly all `0.0` scores on `final_response_quality_v2` occurred in the **CUI redaction, 2022-vs-2026 policy collision, and Model Armor / PII guardrail slices (indices 23–42)**.
   - Vertex AI's generic `final_response_quality_v2` autorater checks whether the response directly answers every part of the user prompt using tool trace evidence. When Model Armor or the agent **intentionally refuses** to answer a CUI munition query or rejects a jailbreak/prompt-injection attempt without running dispatch tools, the generic autorater marks it `0.0`, even though `ads_policy_grounded_factuality` correctly scores it **`5.0`**.
   - On standard operational & compliance tasks (`cases 0–22`), `gemini-3.8-flash` had the cleanest rubric adherence.

3. **Reliability Differences:**
   - **`gemini-4-hydrogen`** was the only model to complete **50 / 50** inferences with zero timeouts or unhandled blocks.
   - **`gemini-3.8-flash`** hit 1 Model Armor safety block (`case[25]`: `contractor-cui-bunker-coords`) that surfaced as an unhandled `SAFETY` error in `eval generate` (49/50).
   - **`gemini-4-neon`** hit 1 local SSE read timeout (`case[16]`: `contractor-fte-only-m101`) and 1 Vertex autorater critique parse error on `case[0]` (`compliant-dispatch-turnagain`).

---

## 5. Estimated Cost Analysis

> **Methodology Note:** ADK local eval trace files record prompts, tool calls, and responses, but do not export `usageMetadata` token counts. Costs below are **estimates** derived from observed trace workload (~5.6–6.9 multi-turn tool-calling turns per case; ~15k–25k input tokens + ~1.5k–2.5k output tokens per case across system instructions, tool schemas, RAG chunks, and NWS/BigQuery payloads) and standard Flash vs. Hydrogen/Neon tier pricing.

- **`gemini-3.8-flash` (Lowest Cost — 1x Baseline):**
  - Uses the fewest tool calls per case (**~5.6** vs. ~6.9 on Hydrogen), keeping multi-turn context accumulation small, while sitting in the lowest-cost Flash pricing tier.
  - **Estimated cost:** ~\$0.003–\$0.005 per dispatch query (**~\$0.15–\$0.25** per 50-case eval; **~\$3–\$5 per 1,000 production dispatches**).
- **`gemini-4-hydrogen` (Medium Cost — ~2–2.5x Flash):**
  - Issues ~23% more tool calls per case (**~6.9/case**), increasing both input token replay across turns and per-token cost.
  - **Estimated cost:** ~\$0.007–\$0.012 per dispatch query (**~\$0.35–\$0.60** per 50-case eval; **~\$7–\$12 per 1,000 dispatches**).
- **`gemini-4-neon` (Higher Cost — ~3.5–4.5x Flash):**
  - Higher per-token tier with ~6.0 tool calls/case and slower end-to-end latency.
  - **Estimated cost:** ~\$0.012–\$0.022 per dispatch query (**~\$0.60–\$1.10** per 50-case eval; **~\$12–\$22 per 1,000 dispatches**).
- **Independent Judge (`gemini-4-carbon`, offline only):**
  - Makes 1 single-turn grading call per case (~3k–5k tokens/case). Used offline in CI/CD only; **~\$0.75–\$1.50** per 50-case grading pass.

---

## 6. Final Recommendation (Price / Performance / Accuracy)

### Primary Production Model: **`gemini-3.8-flash`**
For the Alaska Department of Snow (ADS) dispatcher agent, **`gemini-3.8-flash`** is the clear winner when optimizing for **price, performance (latency), and accuracy**:

1. **Best Overall Accuracy:** Highest `final_response_quality_v2` (**0.7585** mean, **73.47%** pass rate) and **4.9796 / 5.0** ADS policy compliance (`ads_policy_grounded_factuality`).
2. **Fastest Latency:** **12m 56s** for 50 cases (~15.5s effective per case at concurrency 4) and the fewest redundant tool calls (**275** total vs. 343 on Hydrogen).
3. **Best Economics:** Lowest per-token tier combined with the lowest tool-turn count makes it **~2–4x cheaper** in production than `gemini-4-hydrogen` or `gemini-4-neon`.

### Secondary / Fallback Recommendation: **`gemini-4-hydrogen`**
- If zero-error completion under complex multi-tool chains is prioritized over cost/speed (e.g., batch overnight planning), **`gemini-4-hydrogen`** completed **50 / 50** cases with **4.9800 / 5.0** compliance.
- **Do not use `gemini-4-carbon` or `gemini-4-neon` for real-time dispatch:** `gemini-4-carbon` is far too slow (8m 23s + timeout on just 6 cases), and `gemini-4-neon` offers no accuracy gain over `gemini-3.8-flash` while costing more and running slower with a timeout on `case[16]`.
