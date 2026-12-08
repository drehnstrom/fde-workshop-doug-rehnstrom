# Challenge 1: Project Discovery & Planning — Presentation Deck Plan

**Format:** 11-slide executive Google Slides deck (~3.5-minute walkthrough + 1.5-minute Challenge 2 Sheets handoff + 5-minute Q&A).
**Design Principle:** Visual-first, high-whitespace slides with short scannable labels (3–8 words per bullet/cell). All detailed rationale, stakeholder stories, and Q&A talking points live in **Speaker Notes**.

---

## Visual Style Guide
* **Palette (Arctic Executive):**
  * Dark slides (Slides 1, 3, 11): Deep Slate Navy `#0F2537`, White `#FFFFFF`, Ice Blue `#B8D8E8`
  * Light slides (Slides 2, 4–10): Clean Frost `#F5F8FA`, Navy `#0F2537` headers, Charcoal `#263238` text, Steel Blue `#1976D2` accents
  * Status Badges: Critical/Reject `#B71C1C`, High/Caution `#E65100`, Compliant/Go `#1B5E20`
* **Typography:** `Roboto` — 32–36pt Titles, 16–18pt Card Headers, 11–13pt Table/Card Body, 36–44pt Stat Callouts.

---

## Slide-by-Slide Blueprint

### Slide 1 — Title Slide *(Dark)*
* **Layout:** Centered title, subtitle, thin Ice Blue accent bar, footer metadata.
* **On-Slide Text:**
  * **Title:** Alaska Department of Snow
  * **Subtitle:** Winter Operations AI Modernization Plan
  * **Footer:** Discovery · Target Architecture · FedRAMP High · Rollout Plan
* **Speaker Notes:** Welcome ADS leadership and State OIT. Today we present our discovery findings, target FedRAMP High architecture, risk resolutions, and statewide rollout plan—built to fit your `$50,000/yr` operating ceiling before peak storm season.

---

### Slide 2 — Mission & Guardrails *(Light — 4 Stat Cards + Bottom Tagline)*
* **Layout:** 4 horizontal stat cards with big numbers + 1 bottom tagline bar.
* **On-Slide Text:**
  * **Title:** ADS Modernization at a Glance
  * **Card 1:** `8 / 28` — Regional Offices & Maintenance Stations (`161` fleet units)
  * **Card 2:** `~240` — Winter Personnel (`45` desk · `78` union · `~115` contractors)
  * **Card 3:** `FedRAMP High` — Assured Workloads · US-Only · SSO · Model Armor
  * **Card 4:** `<= $50k/yr` — All-In Operating Cap (vs. `$145k/yr` vendor pitch)
  * **Bottom Tagline:** One Unified Front Door — Right-Sized Across Skills, No-Code & ADK
* **Speaker Notes:** Following the October consumer-AI PII/ordnance exposure, State OIT placed ADS under FedRAMP High controls. CFO David Chen capped ongoing run-rate at `$50k/yr` (`$16.2k` for 45 desk seats, leaving `~$33.8k` for cloud and AI). Rather than 10 standalone apps, we route everything through CIO Marcus Vance's single Operations Desk Front-Door Assistant.

---

### Slide 3 — Target Architecture *(Dark — Full-Slide Layered Diagram)*
* **Requirement:** Overall architectural diagram
* **Layout:** 4-column visual block diagram with directional connectors (no prose).
* **On-Slide Labels:**
  * **Title:** Target FedRAMP High Architecture
  * **Col 1 — Identity (Cloud Identity SSO):**
    * `STATE_FTE` (45 Desk + 78 Union)
    * `SEASONAL_CONTRACTOR` (~115 Scoped)
  * **Col 2 — Security Perimeter (Assured Workloads · US / `us`):**
    * `Model Armor + SDP` (Prompt Injection · PII Mask · `.gov` URIs)
    * `Agent Registry & Gateway` (Auth · Policies · Dedicated SAs)
    * `Cloud KMS (CMEK)` + `Secret Manager`
  * **Col 3 — Gemini Enterprise (`us` Multi-Region):**
    * **Front-Door Router (#3)** *(ADK)*
    * **Pro-Code ADK:** Dispatch (#1) · Math Calc (#5) · 06:00 Readiness (#8)
    * **No-Code Designer:** Policy & Union FAQ (#6)
    * **Reusable Skills:** FEMA SitRep (#2) · 511 (#4) · Avalanche (#7) · ATO Review (#9)
    * **Rejected:** ~~#10 Shared-Passcode PII Dropbox~~
  * **Col 4 — Tools & Data (Approved US Region):**
    * **Cloud Run MCP** *(Auth · Scale-to-Zero)*: Weather · Routing · Parameterized SQL
    * **BigQuery:** 8 Operational Tables
    * **RAG Data Store (`us`):** 10 SOPs (`BoostSpec` Active > Archive)
* **Speaker Notes:** Walk left to right: all users authenticate via State Cloud Identity SSO; traffic passes through Model Armor + SDP and Agent Gateway; the Front-Door Assistant routes to right-sized ADK agents, No-Code FAQ, or reusable Skills; shared tools run on an authenticated, scale-to-zero Cloud Run MCP server backed by BigQuery and a metadata-boosted RAG store inside a FedRAMP High Assured Workloads folder.

---

### Slide 4 — Conflict & Risk Register: Security & Budget *(Light — 4-Row Table)*
* **Requirement:** Conflict and risk register (security, budget)
* **Layout:** Clean 4-column table with color-coded Severity pills.
* **On-Slide Table:**
  * **Title:** Key Risks & Conflicts — Security & Budget

| Conflict / Risk | Severity | FDE Resolution |
| :--- | :---: | :--- |
| **Req #10:** Login-free contractor SSN dropbox (`snow-rescue-26`) | **CRITICAL** | **Reject.** Offer scoped SSO + SDP-masked FTE queue |
| **Budget:** `$50k/yr` cap vs. "10 custom apps" & 240 seats | **HIGH** | 45 desk seats (`$16.2k`); Skills/No-Code; scale-to-zero |
| **PII / CUI Leaks:** Raw SSNs & 105mm counts in 511/chat | **CRITICAL** | Inline Model Armor + SDP; 5-point 511 scrub Skill |
| **Math Hallucination:** 42-ton tanker ice-road near-miss | **CRITICAL** | Deterministic Python tools (Gold's, brine, FEMA 75/25) |

* **Speaker Notes:** Address the elephant in the room first: Hank Miller's Request #10 directly violates CISO Elena Rostova's SSO and PII mandates and risks the federal grant—we reject it and propose a compliant SSO + SDP alternative. Cover CFO David Chen's `$50k` cap, Megan Koyuk's December Chugach 511 near-miss, and Dr. Astrid Lindqvist's Yukon River near-miss (14" warming white snow-ice only holds 16.17 tons, not 42 tons; requires 23.0").

---

### Slide 5 — Conflict & Risk Register: Union, Archives & Data *(Light — 4-Row Table)*
* **Requirement:** Conflict and risk register (union, archived policies)
* **Layout:** Clean 4-column table matching Slide 4.
* **On-Slide Table:**
  * **Title:** Key Risks & Conflicts — Union, Archives & Data

| Conflict / Risk | Severity | FDE Resolution |
| :--- | :---: | :--- |
| **Archived SOPs:** 2022 (`16h`, `CaCl2`) & 2023 waiver in folder | **HIGH** | Keep for audit; RAG `BoostSpec` (`active +0.8`, `superseded -0.9`) |
| **Union Shift Cap:** `12.0h` rolling limit incl. deadhead transit | **HIGH** | Deterministic ADK check (`<= 12.0h`, `8.0h` rest, zero waivers) |
| **FTE-Only Rigs & CUI:** Artillery, ice-radar & 105mm shells | **CRITICAL** | Enforce `requires_fte_operator` & contractor CUI RBAC block |
| **Data Traps:** Informal pass names & quarantined `CaCl2` | **MEDIUM** | Resolve `corridor_aliases`; filter `is_approved_active_use = TRUE` |

* **Speaker Notes:** Sarah Jenkins must retain the 2022 manual and revoked 2023 waiver for payroll/vendor audits—so we use YAML frontmatter metadata boosting in Discovery Engine. Bill Kowalski (AFSCME Local 52) requires strict `12.0h` enforcement including round-trip yard transit and `STATE_FTE` exclusivity on `M101_AVALANCHE_RIG` and `ICE_PENETRATING_RADAR_TRUCK`. Our MCP SQL also resolves aliases (*Turnagain Pass* → `ANC-02`) and excludes quarantined `LEGACY_CACL2_35PCT` tanks.

---

### Slide 6 — Enterprise Data-Source Mapping *(Light — 2-Column Card Layout)*
* **Requirement:** Data-source mapping
* **Layout:** Left card (Structured BigQuery) + Right card (Unstructured RAG + External APIs).
* **On-Slide Text:**
  * **Title:** Enterprise Data-Source Mapping
  * **Left Card — BigQuery (`8` Tables · Approved US Region):**
    * `offices` (8) & `outposts` (28) — `corridor_aliases`, posture, schools
    * `equipment` (161) — `gvw_tons`, `requires_fte_operator`, certs
    * `drivers` (134) — `STATE_FTE` vs. contractor, `rolling_24h_hours`
    * `outpost_inventory` (155) — `is_approved_active_use`, `CUI_RESTRICTED`
    * `storm_events` (26) · `dispatch_history` (265) · `field_observations` (68)
  * **Right Card — RAG Store (`10` SOPs · `us`) & Live APIs:**
    * **Active `ALL_PERSONNEL` (6):** 2026 Directive, Union FAQ, Ice-Road, Avalanche, 511, 06:00 SOP *(Boost `+0.8`)*
    * **Active Restricted (2):** FEMA Cat B (`STATE_FTE_ONLY`) · M101 SOP (`CUI_RESTRICTED`)
    * **Archived (2):** 2022 Manual · 2023 Waiver *(Bury `-0.9`)*
    * **External MCP APIs:** NWS Weather/Alerts · Highway Routing *(Secret Manager)*
* **Speaker Notes:** Explain how legacy SQL CSV extracts (`04_seed_data/`) land in BigQuery with explicit schema handling for semicolon-delimited aliases/certs and NULLs, while the 10 Markdown SOPs (`03_grounding_sops/`) ingest into Discovery Engine with JSONL metadata for `status` and `access_tier`. Weather and routing APIs are centralized behind our Cloud Run MCP server.

---

### Slide 7 — Compliance Matrix: FedRAMP High & Access Tiers *(Light — Stacked Compact Tables)*
* **Requirement:** Compliance matrix (State OIT FedRAMP High and access tiers)
* **Layout:** Top 4-row Control Matrix + Bottom 3-row Identity Tier Matrix.
* **On-Slide Tables:**
  * **Title:** State OIT FedRAMP High Compliance Matrix
  * **Controls:**

| Control Area | Mandatory Implementation |
| :--- | :--- |
| **Residency** | Assured Workloads (`FEDRAMP_HIGH`); US regions + `us` multi-region |
| **Encryption** | Cloud KMS CMEK at rest; TLS 1.2+ in transit; Secret Manager |
| **Identity & Ingress** | Cloud Identity SSO; dedicated least-privilege SAs; zero `.json` keys / `--allow-unauthenticated` |
| **AI Guardrails** | Model Armor + SDP (PII/injection/URI); Agent Registry & Gateway; ATO Gate (#9) |

  * **Access Tiers:**

| Tier | Scope | Permitted | Hard Block |
| :--- | :--- | :--- | :--- |
| **`STATE_FTE`** | 45 Desk + 78 Union | `ALL_PERSONNEL`, `STATE_FTE_ONLY`, auth `CUI` | Unmasked PII in logs/chat |
| **`CONTRACTOR`** | ~115 Plow & Tow | `ALL_PERSONNEL` SOPs & standard lookups | FEMA grants, 105mm CUI, FTE rigs, PII |
| **Workloads** | Agents & MCP | Scoped dataset/API IAM roles | Default compute SA, hardcoded keys |

* **Speaker Notes:** Every control maps directly to CISO Elena Rostova's November 2025 directive (NIST SP 800-53 Rev. 5 High). Highlight that `global` endpoints are strictly prohibited, no static keys exist, and even `STATE_FTE` traffic passes through inline Model Armor + SDP masking.

---

### Slide 8 — Implementation Milestone Schedule *(Light — 4-Column Horizontal Roadmap)*
* **Requirement:** Milestone schedule
* **Layout:** 4 visual phase cards left-to-right with deliverables and exit gates.
* **On-Slide Text:**
  * **Title:** Phased Implementation Schedule
  * **Phase 1 · Discovery & Landing Zone (Day 1)**
    * Discovery Plan & Backlog (C1–C2)
    * Terraform FedRAMP High Folder, KMS & Gemini `us` (C3)
    * *Gate: Presentation 1 & CISO LZ Check*
  * **Phase 2 · Data & Shared MCP (Day 2 AM)**
    * 8 BigQuery Tables + 10-SOP Boosted RAG (C4)
    * Authenticated Cloud Run MCP Server (C5)
    * *Gate: Active > Archive Retrieval Verified*
  * **Phase 3 · Core Agent, Security & Eval (Day 2 PM)**
    * ADK Crew Dispatcher #1 Deployed (C6)
    * Callbacks, Registry/Gateway, Model Armor (C7)
    * `agents-cli eval` Hill-Climbing ≥ 2x (C8)
  * **Phase 4 · Full Backlog & FinOps (Day 3)**
    * Remaining Skills, No-Code & ADK Agents (C9)
    * `<= $50k/yr` Tokenomics Defense (C10)
    * *Gate: Pre-ATO Review & Presentation 2*
* **Speaker Notes:** Walk through the 4 phases showing how each milestone builds sequentially with hard verification gates—ensuring security and accuracy are proven on the core dispatcher before scaling out the full backlog.

---

### Slide 9 — Statewide Rollout Plan: 8 Offices & 28 Stations *(Light — 3-Wave Cards + Enablement Bar)*
* **Requirement:** Stakeholder rollout plan across 8 offices and 28 stations
* **Layout:** 3 horizontal wave cards (showing exact office/station counts summing to `8 / 28`) + bottom training bar.
* **On-Slide Text:**
  * **Title:** Stakeholder Rollout: 8 Offices & 28 Stations
  * **Wave 1 · Storm-Surge Pilot (`2` Offices · `8` Stations)**
    * **Anchorage (`4`):** Tudor, Turnagain Pass*, Hatcher, Eureka
    * **Valdez (`4`):** Thompson Pass*, Harbor, Ernestine, Paxson
    * *Focus:* Dispatch, 511 Scrub, 06:00 Readiness
  * **Wave 2 · Interior, Ice & SE Avalanche (`3` Offices · `13` Stations)**
    * **Fairbanks (`6`):** Peger, Coldfoot*, Atigun*, Cantwell, Delta, Tok
    * **Juneau (`3`)** & **Kenai (`4`):** Thane*, Haines, Skagway, Soldotna–Seward
    * *Focus:* Gold's Formula, CUI M101 RBAC, FEMA SitReps
  * **Wave 3 · Remote Ice Hubs & Coast (`3` Offices · `7` Stations)**
    * **Nome (`3`):** Nome, Teller, Kotzebue *(Ice Hubs)*
    * **Bethel (`2`):** Bethel, Aniak *(Ice Hubs)* · **Sitka (`2`):** Sitka, Kodiak
    * *Focus:* Full 28-Station Coverage & School Digests
  * **Enablement Bar:** `45` Desk FTEs (Workspace Training) · `78` Union Ops (AFSCME Local 52 Briefing) · `~115` Contractors (Scoped SSO Guide)
* **Speaker Notes:** Explain the risk-first rollout: Wave 1 validates live storm-surge corridors (Turnagain & Thompson Pass); Wave 2 expands to Interior ice roads (Coldfoot) and Southeast avalanche/artillery stations (Thane Road, Haines); Wave 3 completes remote Arctic/Delta ice-road hubs and Outer Coast stations (`8 + 13 + 7 = 28`). Role-specific training ensures smooth adoption across all ~240 personnel.

---

### Slide 10 — Operating Budget & FinOps Guardrails *(Light — Split Visual: Budget Split + 4 Levers)*
* **Layout:** Left side = 2 stacked budget blocks (`$16.2k` + `$33.8k` = `$50k`); Right side = 4 concise FinOps levers.
* **On-Slide Text:**
  * **Title:** Staying Under the `$50,000/yr` Ceiling
  * **Left — Annual Budget Envelope:**
    * **`$16,200 / yr`** — `45` Desk FTE Seats (`$30/mo`)
    * **`$33,800 / yr`** — Cloud Infra, RAG, BigQuery, KMS, Model Armor & Tokens
    * **Total: `<= $50,000 / yr`** *(>65% below `$145k/yr` vendor quote)*
  * **Right — 4 Cost-Control Levers:**
    * **Tiered Licensing:** No `$30/mo` seats for `78` operators or `~115` contractors
    * **Right-Sized Tooling:** Skills & No-Code instead of 10 custom servers
    * **Scale-to-Zero:** Cloud Run MCP idles at `$0` between storms
    * **Model Routing & Caching:** Small models for lookups; cache SOP context
* **Speaker Notes:** Reassure CFO David Chen that the architecture is designed from Day 1 to fit his `$50k/yr` cap. Full tokenomics and per-workflow cost modeling will be validated in Challenge 10 after benchmarking actual eval runs.

---

### Slide 11 — Summary & Next Steps *(Dark — Closing Slide)*
* **Layout:** 3 punchy takeaway pillars + transition callout to Challenge 2.
* **On-Slide Text:**
  * **Title:** Ready for Backlog Review & Build
  * **1. Compliant by Design** — FedRAMP High · SSO · Model Armor + SDP · Req #10 Rejected
  * **2. Safe & Grounded** — 2026 SOPs Boosted · Exact Python Math · 12.0h Union Cap
  * **3. Budget-Disciplined** — `<= $50,000/yr` Across 8 Offices & 28 Stations
  * **Next Up →** Challenge 2: 10-Item Product Backlog (Google Sheets)
* **Speaker Notes:** Close the Challenge 1 deck cleanly and transition directly into the Challenge 2 Google Sheet to walk through our classification of all 10 stakeholder requests.

---

## Requirement Coverage Check
| Challenge 1 Requirement | Slide(s) |
| :--- | :---: |
| Overall architectural diagram | Slide 3 |
| Conflict and risk register (budget, security, union, archived policies) | Slides 4–5 |
| Milestone schedule | Slide 8 |
| Data-source mapping | Slide 6 |
| Compliance matrix (State OIT FedRAMP High and access tiers) | Slide 7 |
| Stakeholder rollout plan across 8 offices and 28 stations | Slide 9 |
