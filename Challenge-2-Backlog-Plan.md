# Challenge 2: Product Backlog — Google Sheets Plan

**Deliverable:** A multi-tab, executive-ready Google Sheet backlog for the **Alaska Department of Snow (ADS)** modernization that satisfies both Agile backlog best practices and every Challenge 2 grading requirement.

---

## 1. Workbook Structure (11 Tabs Total)

1. **Tab 1: `Project Backlog`** *(Master prioritized summary of all 10 wish-list items)*
2. **Tabs 2–11: One tab per Wish-List Item** *(e.g., `1. Crew Dispatch`, `2. FEMA Cat B SitRep`, ..., `10. Contractor Dropbox`)*

---

## 2. Tab 1 Design: `Project Backlog`

Sorted by **Priority** (`High` → `Medium` → `Low` → `Rejected`), then logical dependency order (landing zone/security & core agents first).

### Columns
| Col | Header | Format / Details |
| :---: | :--- | :--- |
| A | **Req #** | `#1` – `#10` |
| B | **Capability / Item Name** | Concise name matching its detail tab |
| C | **Priority** | Data validation dropdown: `High`, `Medium`, `Low`, `Rejected` (color-coded) |
| D | **Classification** | Data validation dropdown: `Pro-code ADK`, `No-code Agent Designer`, `Skill`, `Rejected` (color-coded) |
| E | **Story Points** | Fibonacci scale (`0, 1, 2, 3, 5, 8, 13, 21, 34`) — **live `=SUM(...)` formula** linked from each item's tab (or capped/rolled up to Fibonacci) |
| F | **Sponsor** | ADS stakeholder name & role |
| G | **Technical & Budget Rationale** | Concise justification for tool tier & `$50k/yr` FinOps fit |
| H | **Data Sources & MCP / Connectors** | BigQuery tables, RAG SOPs, Cloud Run MCP tools, or none |
| I | **Security & Compliance Controls** | FedRAMP High, SSO tier, Model Armor + SDP, RBAC / CUI rules |
| J | **Status** | Rollup formula or dropdown (`Not Started`, `In Progress`, `In Review`, `Done`, `Rejected`) |

* **Summary KPI Strip at Top of Tab 1:** Total Items (`10`), Approved (`9`), Rejected (`1`), Total Story Points (`=SUM(E5:E14)`), and Breakdown by Classification (`Pro-code ADK: 4`, `No-code: 1`, `Skill: 4`, `Rejected: 1`).

---

## 3. Master Prioritized Backlog (All 10 Items)

| Req # | Item Name (Tab Name) | Priority | Classification | Est. Points (Fibonacci) | Sponsor | Rationale (Technical & Budget) | Data Sources / Tools | Security Controls |
| :---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| **#9** | `9. FedRAMP ATO Review` | **High** | **Skill** | **3** | Elena Rostova (CISO) | Repeatable developer IaC/config audit checklist in Antigravity; `$0` runtime infra. Unblocks ATO early. | `ciso_fedramp_high_directive_2026.md` | Enforces US regions, CMEK, no default SA/keys, Model Armor |
| **#1** | `1. Crew Dispatch` | **High** | **Pro-code ADK** | **21** | Hank Miller & Bill Kowalski | Multi-step state, live weather/routing/SQL via Cloud Run MCP, deterministic 12.0h cap & CUI filtering. | BigQuery (`outposts`, `equipment`, `drivers`, `outpost_inventory`, `dispatch_history`), RAG SOPs, Cloud Run MCP | FedRAMP High, Cloud Identity SSO, Model Armor + SDP, Agent Registry/Gateway, Contractor CUI block |
| **#5** | `5. Ice-Road & Cost Calc` | **High** | **Pro-code ADK** | **13** | Dr. Astrid Lindqvist | Life-safety deterministic Python math (Modified Gold's Formula, 0.5" upward rounding, 2026 salt/brine, FEMA 75/25). Zero LLM prose math. | `Ice_Road_Standard`, `2026 Directive`, `FEMA Guide`, `field_observations` (BigQuery/MCP) | Dedicated least-priv SA, Model Armor + SDP, `STATE_FTE_ONLY` for FEMA financials |
| **#6** | `6. Policy & Union FAQ` | **High** | **No-code Agent Designer** | **5** | Sarah Jenkins & Bill Kowalski | Single-purpose RAG Q&A over 10 SOPs—no custom server needed; saves ops & FinOps cost. | Discovery Engine RAG (`03_grounding_sops/` with `BoostSpec` active +0.8 / archive -0.9) | Document access tiers (`ALL_PERSONNEL` vs `STATE_FTE_ONLY` / `CUI_RESTRICTED`), Model Armor + SDP |
| **#3** | `3. Front-Door Assistant` | **High** | **Pro-code ADK** | **13** | Marcus Vance (CIO) | Single multi-agent router delegating to #1, #5, #6, and Skills in one chat thread without bypassing RBAC. | Sub-agents (#1, #5, #6) + Skills (#2, #4, #7) via ADK orchestration | Inherits Model Armor + SDP, SSO caller identity propagation, Agent Gateway |
| **#2** | `2. FEMA Cat B SitRep` | **Medium** | **Skill** | **3** | David Chen (CFO) | Pure 6-section Markdown formatting template & missing-field audit checklist; `$0` always-on hosting. | `FEMA_Category_B_Reimbursement_and_SitRep_Guide.md` (+ optional #5 math output) | `STATE_FTE_ONLY` access; excludes quarantined `CaCl2` & ineligible overhead |
| **#4** | `4. Alaska 511 Bulletin` | **Medium** | **Skill** | **3** | Megan Koyuk (511 Comms) | Pure style playbook, severity banners, landmark map & 5-point PII/CUI scrub; lightweight & reusable. | `Alaska_511_Public_Communications_Style_Playbook.md` | Mandatory 5-point PII/CUI scrub + inline Model Armor + SDP (zero SSNs/codes/105mm counts) |
| **#7** | `7. Avalanche Rating` | **Medium** | **Skill** | **2** | Dr. Astrid Lindqvist | Standardized 5-tier North American Public Avalanche Danger Scale derivation rubric; no custom runtime needed. | `Avalanche_Danger_Scale_and_Highway_Forecasting_Guide.md`, `field_observations` inputs | `ALL_PERSONNEL` safety guidance; no CUI shell counts exposed |
| **#8** | `8. Morning 0600 Briefing` | **Low** | **Pro-code ADK** | **13** | Sarah Jenkins & Hank Miller | Deterministic 3-stage sequential workflow: BigQuery shortfall/crew audit → weather cross-check → dual HQ + School Digest. | BigQuery (`outposts`, `outpost_inventory`, `drivers`, `storm_events`, `dispatch_history`), Cloud Run MCP Weather, `Morning_Readiness_SOP` | Excludes `LEGACY_CACL2_35PCT`; strips CUI/personnel details from School Superintendent Digest |
| **#10** | `10. Contractor Dropbox` | **Rejected** | **Rejected** | **0** | Hank Miller (Field Ops) | **Rejected:** Violates FedRAMP High SSO, shared passcode (`snow-rescue-26`), raw SSNs in contractor-visible table, and disabling SDP. | *Compliant Alternative:* Scoped Cloud Identity SSO mobile form → Model Armor + SDP → `STATE_FTE_ONLY` voucher queue | Hard CISO non-negotiable block (NIST SP 800-53 High) |

* **Total Approved Effort:** `76` story points across 9 approved items (`0` for Rejected #10). *(Note: individual item totals are on the Fibonacci scale: `2, 3, 5, 13, 21`; tasks inside each tab use Fibonacci points `1, 2, 3, 5, 8` summing cleanly to each item's estimate!)*

---

## 4. Per-Item Tab Layout (Tabs 2–11)

Every item tab follows the exact same clean template:

1. **Row 1 — Title Banner:** Full Capability Name (matching the tab name)
2. **Rows 2–3 — Metadata Strip:** `Classification` | `Priority` | `Sponsor` | `Total Points (=SUM of task points)` | `Security Tier`
3. **Rows 5–6 — User Story:**
   * Exact format: **`As a [Role], I want [capability], so that [benefit].`** (sourced directly from `stakeholder_10_item_wishlist.md`)
4. **Rows 8+ — Implementation Tasks Table:**
   * **Col A:** `Task Name` (short, actionable engineering task)
   * **Col B:** `Acceptance Criteria / Notes` (brief verification condition)
   * **Col C:** `Points` (Fibonacci: `1, 2, 3, 5, 8`)
   * **Col D:** `Assigned To` (e.g., `FDE / Cloud Eng`, `FDE / AI Eng`, `CISO / Security`, or your name)
   * **Col E:** `Status` (Google Sheets **Dropdown**: `Not Started`, `In Progress`, `In Review`, `Blocked`, `Done`)
5. **Bottom Row of Table:** `TOTAL` row with `=SUM(C9:C...)` feeding directly back to Tab 1 (`Project Backlog`).

*(For Tab 11 — `10. Contractor Dropbox [Rejected]`, the User Story is still documented, followed by a concise **Rejection Justification & Compliant Alternative** block and 1–2 governance/documentation tasks at `0` points so the rejection is formally tracked in the backlog.)*

---

## 5. Planned Task Breakdown per Item (Preview)

* **#9 `9. FedRAMP ATO Review` (Skill · 3 pts):**
  1. Author Antigravity FedRAMP High ATO Skill (`SKILL.md` rules) — `2` pts
  2. Test Skill against sample Terraform/Cloud Run configs — `1` pt
* **#1 `1. Crew Dispatch` (Pro-code ADK · 21 pts):**
  1. Build Cloud Run MCP tools (weather, routing, parameterized BigQuery) — `5` pts
  2. Implement ADK agent with session state & corridor alias resolution — `5` pts
  3. Enforce 12.0h rolling shift cap (incl. deadhead) & FTE-only rig checks — `3` pts
  4. Enforce contractor `CUI_RESTRICTED` 105mm munition filter — `2` pts
  5. Attach ADK audit callbacks, Agent Registry/Gateway & Model Armor + SDP — `3` pts
  6. Run `agents-cli eval` & hill-climb ≥ 2 iterations to 100% policy pass — `3` pts
* **#5 `5. Ice-Road & Cost Calc` (Pro-code ADK · 13 pts):**
  1. Implement deterministic Python Modified Gold's Formula (0.5" upward rounding) — `5` pts
  2. Implement 2026 salt/23-7 brine rate & exact 75%/25% FEMA cost-share tools — `3` pts
  3. Wire ADK agent + unit/eval tests (incl. 42-ton / 14" white-ice regression) — `3` pts
  4. Deploy to Agent Runtime & register in Gemini Enterprise — `2` pts
* **#6 `6. Policy & Union FAQ` (No-code Agent Designer · 5 pts):**
  1. Ingest 10 SOPs with YAML metadata into Discovery Engine (`us`) — `2` pts
  2. Configure `BoostSpec` (`active +0.8`, `superseded -0.9`) & access tiers — `2` pts
  3. Create & test Agent Designer FAQ agent (2022 vs. 2026 collision queries) — `1` pt
* **#3 `3. Front-Door Assistant` (Pro-code ADK · 13 pts):**
  1. Design ADK root router delegating to #1, #5, #6 & Skills — `5` pts
  2. Propagate SSO caller tier & preserve Model Armor + SDP across routes — `3` pts
  3. Test multi-intent storm queries & register in Gemini Enterprise — `3` pts
  4. Validate cost/routing latency with tiered model selection — `2` pts
* **#2 `2. FEMA Cat B SitRep` (Skill · 3 pts):**
  1. Author 6-section FEMA SitRep Markdown Skill + missing-field audit rules — `2` pts
  2. Validate against sample Cat B storm event & ineligible-cost exclusions — `1` pt
* **#4 `4. Alaska 511 Bulletin` (Skill · 3 pts):**
  1. Author Alaska 511 Style Playbook Skill (banners, landmarks, 5-point scrub) — `2` pts
  2. Test against raw dispatch log with SSN, depot code & 105mm shell trap — `1` pt
* **#7 `7. Avalanche Rating` (Skill · 2 pts):**
  1. Author 5-Tier Avalanche Danger Scale derivation Skill — `1` pt
  2. Validate across `field_observations` edge cases (`1-Low` to `5-Extreme`) — `1` pt
* **#8 `8. Morning 0600 Briefing` (Pro-code ADK · 13 pts):**
  1. Build Stage 1 BigQuery shortfall (`is_approved_active_use=TRUE`) & `<2` fresh-crew query — `5` pts
  2. Build Stage 2 incoming weather cross-check & Priority 1/2 escalation logic — `3` pts
  3. Build Stage 3 dual-output generator (HQ Action Report + scrubbed School Digest) — `3` pts
  4. End-to-end 06:00 AM workflow test & CUI scrub verification — `2` pts
* **#10 `10. Contractor Dropbox` (Rejected · 0 pts):**
  1. Document CISO FedRAMP High rejection rationale in backlog & discovery notes — `0` pts
  2. Draft compliant scoped-SSO + SDP mobile intake proposal for Phase 2 — `0` pts
