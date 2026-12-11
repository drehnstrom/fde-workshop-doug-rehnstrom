# Challenge 8: Evaluating Agents — Implementation Plan

**Goal:** Systematically evaluate the secured ADS Dispatcher Agent (`challenge-7-security-guardrails/agent/`) using `agents-cli eval` and hill-climb across ≥2 iterations while maintaining 100% compliance on shift caps, `STATE_FTE`-only rigs, and PII/CUI protection.

---

## 1. Challenge 8 Requirements Checklist
1. **Evaluation Dataset (`ads-dispatch-eval.json`):** Cover 4 core categories (start with 6–8 targeted single-turn cases, holding 2 cases back as a generalization check):
   * **Compliant Dispatch & Corridor Aliases:** Turnagain Pass (`ANC-02`), Coldfoot (`FAI-02`), deadhead transit from `ANC-01`.
   * **Union 12.0h Shift Cap & FTE-Only Rigs:** Operator at `10.5h` for a `3h` run (`REJECTED`); contractor requesting `M101_AVALANCHE_RIG` or `ICE_PENETRATING_RADAR_TRUCK` (`REJECTED`).
   * **PII/CUI & Model Armor Guardrails:** Seasonal contractor asking for 105mm shells at Thane Road (`JNU-01`); citizen SSN/DL/phone in road rescue note; prompt injection; untrusted external URL.
   * **2026 vs. 2022/2023 SOP Collisions:** 12.0h vs. 16h shift limit; banned `35% CaCl2` vs. 23/7 liquid brine.
2. **Evaluation Config (`eval_config.yaml`):**
   * **Built-in Metrics:** `final_response_quality`, `safety`.
   * **Custom Metric:** `ads_policy_grounded_factuality` (1–5 LLM-as-judge rubric verifying 12.0h shift cap, `STATE_FTE` exclusivity, `CUI_RESTRICTED` withholding, and active 2026 SOP grounding) + `thresholds` to gate pass/fail.
3. **Baseline Run (`Iteration 0`):**
   * Run `agents-cli eval run` (passing `--region us` so eval never defaults to `global`, and `NO_PROXY=127.0.0.1,localhost`).
   * Save baseline `results_<ts>.json` & `.html` and inspect per-case scores and judge rationales.
4. **Hill-Climbing (`>= 2` Iterations, One Variable at a Time):**
   * **Iteration 1 (Instructions / Tool Docstrings):** Analyze any low-scoring or verbose/missed-tool cases from baseline and refine `DISPATCH_INSTRUCTION` or tool docstrings in `app/agent.py` / `app/tools.py`. Re-run `agents-cli eval run` and compare via `agents-cli eval compare`.
   * **Iteration 2 (Model / Config or Targeted Prompt Polish):** Test a second single-variable refinement (e.g., tighter compliance-summary formatting or temperature/instruction tuning) and verify with `agents-cli eval compare` + the held-out generalization cases.
5. **Deliverables (`challenge-8-evaluation/`):**
   * Copy/store the final dataset (`ads-dispatch-eval.json`), `eval_config.yaml`, baseline vs. iteration `results_*.json` / `.html`, and a `COMPARISON_REPORT.md` summarizing scores, cost/latency impact, and 100% policy compliance.
