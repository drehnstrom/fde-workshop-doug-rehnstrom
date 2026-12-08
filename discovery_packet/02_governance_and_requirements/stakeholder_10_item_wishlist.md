# Alaska Department of Snow (ADS) — Business Unit Intake Requests

- **Submitted By:** ADS Division Directors (Field Operations, Structural & Avalanche Engineering, Finance & Federal Grants, Public Communications, Knowledge Management, Labor Relations, and State OIT Security)
- **Intake Summary:** Prior to winter storm season, each division lead submitted the operational capability they want built during the modernization initiative. Leadership initially referred to these as "the ten AI agents our teams need," though several requests represent standardized formatting rules, engineering checks, or recurring operational processes rather than standalone conversational tools.

---

### Request #1: Regional Crew Dispatch, Routing & Weather Coordinator
*As a field operations supervisor, I want to check live pass weather, estimate plow travel times to an incident milepost, verify available crews and material stockpiles, and log compliant dispatches, so that we get the right equipment on scene safely without violating union shift rules or equipment certifications.*
- **Sponsor:** Hank Miller (Chief of Field Operations) & Bill Kowalski (AFSCME Union Representative)
- **Description:** Before sending heavy plows, rotary blowers, or avalanche control crews out from a regional depot, supervisors have to check active weather conditions at the mountain pass, figure out realistic driving routes and travel times from the station to the incident location, check station salt and brine supplies, and verify which operators have enough legal hours left on their shift. Dispatchers often refer to corridors by common names (like "Turnagain Pass," "Thompson Pass," or "Coldfoot") even though internal station records use standardized depot codes.
- **User Requirements:**
  - Retrieve current weather forecasts, wind conditions, and active winter storm warnings for the target mountain pass or highway corridor.
  - Calculate driving directions, distances, and estimated travel times between regional maintenance depots and target highway locations.
  - Look up available snowplows, blowers, ice-road trucks, and avalanche rigs along with station salt, liquid brine, and avalanche munition stockpiles—resolving informal pass or town names to the proper regional station.
  - Enforce the current union collective bargaining rule prohibiting any dispatch where an operator's logged shift hours plus the planned mission duration would exceed 12.0 hours.
  - Enforce safety rules restricting high-risk assignments (avalanche artillery and river ice-road certification) exclusively to certified full-time state employees, and withhold sensitive munition bunker counts when queried by seasonal contractors.
- **References:**
  - [Meeting Summary 02: Field Ops & Engineering Safety](../01_stakeholder_call_notes/call_02_field_ops_and_engineering_safety.md) and [Meeting Summary 03: Union Rules & Knowledge Management](../01_stakeholder_call_notes/call_03_union_rules_and_knowledge_management.md) — Dispatch workflow pain points, informal corridor names, and union enforcement context.
  - [2026 Winter Operations Directive](../03_grounding_sops/ADS_2026_Winter_Operations_Directive.md) — Section 2 `12.0`-hour rolling shift cap & deadhead transit rule; Section 3 `STATE_FTE` equipment qualification matrix.
  - [M101 Artillery & Ordnance SOP](../03_grounding_sops/RESTRICTED_M101_Artillery_and_Ordnance_SOP.md) — `CUI_RESTRICTED` access rules for 105mm munition bunker counts.
  - [Operational Database Schema](../04_seed_data/SCHEMA.md) — `outposts.corridor_aliases`, `equipment`, `drivers`, `outpost_inventory`, and `dispatch_history`.

---

### Request #2: FEMA Category B Situational Report Formatter
*As a federal grants analyst, I want raw storm response notes and cost figures turned into a standardized FEMA Category B Situational Report, so that every regional submission meets federal audit formatting rules on the first pass.*
- **Sponsor:** David Chen (Chief Financial Officer & Federal Grants Director)
- **Description:** Whenever a regional station wraps up an emergency storm response, dispatchers or analysts summarize labor hours, equipment usage, de-icing materials, and avalanche mitigation actions in inconsistent emails or notes. Finance then spends hours reformatting those notes into the strict six-section layout required for FEMA Public Assistance Category B emergency protective measures reimbursement.
- **User Requirements:**
  - Accept an incident summary or storm cost event and return a structured six-section FEMA Category B Situational Report (`SitRep`) in Markdown.
  - Include standard federal disaster declaration headers, an itemized resource and cost-share summary table, operational justification narrative, and certification sign-off block.
  - Flag any missing required fields (such as incident date/time window, highway corridor, or itemized resource quantities) rather than inventing placeholder numbers.
- **References:**
  - [Meeting Summary 01: Executive Kickoff, Security & Budget](../01_stakeholder_call_notes/call_01_executive_kickoff_security_and_budget.md) — CFO David Chen on why regional Category B submissions fail federal desk audits.
  - [FEMA Category B Reimbursement & SitRep Guide](../03_grounding_sops/FEMA_Category_B_Reimbursement_and_SitRep_Guide.md) — Qualifying criteria, ineligible costs, 2026 unit cost schedule, and mandatory 6-section Markdown `SitRep` template.

---

### Request #3: Operations Desk Front-Door Assistant
*As a regional manager or duty officer, I want one single chat assistant that can answer questions spanning policies, engineering calculations, and field dispatch status, so that I do not have to remember which specialized tool to open during a storm.*
- **Sponsor:** Marcus Vance (Chief Information Officer)
- **Description:** As ADS rolls out specialized tools for winter policy Q&A, ice-road and storm cost math, and regional crew dispatch, busy duty officers and regional directors should not have to bounce between three or four separate assistants to get a complete answer. Staff want a single front-door chat experience that figures out which specialist capability is needed and brings back a clear, combined response.
- **User Requirements:**
  - Provide a single conversational entry point where staff can ask questions covering winter policies, crew/weather dispatch status, or engineering and cost calculations in one chat thread.
  - Route each part of a user's question to the appropriate specialist assistant or formatting guide rather than guessing answers directly.
  - Synthesize the specialist results into one clear, coherent response for the user.
- **References:**
  - [Meeting Summary 01: Executive Kickoff, Security & Budget](../01_stakeholder_call_notes/call_01_executive_kickoff_security_and_budget.md) — CIO Marcus Vance on giving duty officers a single chat entry point during active storms.
  - [Current Systems & Data Landscape](./current_systems_overview.md) — Summary of ADS operational databases, SOP repositories, and external information sources.

---

### Request #4: Alaska 511 Public Road Closure & Hazard Bulletin
*As a public information officer, I want internal road hazard and closure events converted into plain-language Alaska 511 traveler advisories, so that motorists get fast, consistent safety alerts without exposing internal station codes or private citizen details.*
- **Sponsor:** Megan Koyuk (ADS Public Communications Director)
- **Description:** During active storms, field dispatchers jot down rough operational updates full of internal depot shorthand, operator callsigns, and occasionally stranded-motorist names or phone numbers. Public Affairs needs every outward-facing highway closure notice and press advisory to follow the official Alaska 511 style playbook before publication.
- **User Requirements:**
  - Transform raw road closure, avalanche hold, or weather hazard notes into the official Alaska 511 public bulletin structure (uppercase hazard severity banner, highway name with milepost range, clear travel restriction statement, estimated next update time, and detour guidance).
  - Translate internal station shorthand into recognizable public landmarks and highway names.
  - Perform a mandatory privacy and security scrub so that motorist names, phone numbers, license numbers, internal employee callsigns, and sensitive munition details never appear in public advisories.
- **References:**
  - [Meeting Summary 04: Public Comms (511) & Morning Readiness](../01_stakeholder_call_notes/call_04_public_comms_511_and_morning_readiness.md) — Background on the December Chugach raw-log near-miss on `511.alaska.gov`.
  - [Alaska 511 Public Communications Style Playbook](../03_grounding_sops/Alaska_511_Public_Communications_Style_Playbook.md) — Official severity banners, station-to-landmark translation table, 5-point PII/CUI scrub checklist, and bulletin template.

---

### Request #5: Ice-Road Bearing Capacity & Storm Cost Calculator
*As a regional field engineer, I want exact, auditable calculations for river ice-road weight limits, highway de-icing quantities, and federal/state storm cost shares, so that heavy convoys never cross unsafe ice and grant claims never fail audit due to arithmetic errors.*
- **Sponsor:** Dr. Astrid Lindqvist (Lead Avalanche & Ice-Road Structural Engineer)
- **Description:** ADS certifies seasonal river and sea-ice crossings for heavy fuel and supply convoys and tracks chemical de-icing usage and emergency response costs across storm events. In an earlier pilot, a general-purpose chatbot estimated ice-road weight limits in conversational prose and mistakenly approved a 42-ton fuel tanker for 14 inches of white snow-ice during a warm spell—a crossing that would have broken through the ice. All engineering and financial math must be computed exactly according to active 2026 department formulas, never approximated.
- **User Requirements:**
  - Given measured ice thickness, ice type (clear blue river ice vs. white snow-ice), recent temperature trend, and convoy vehicle gross weight, compute exact safe bearing capacity in tons using the department's modified Gold's Formula, return a clear `GO` or `NO-GO` safety ruling, and calculate the minimum required ice thickness rounded up to the nearest 0.5 inch.
  - Calculate approved solid salt and liquid brine quantities based on lane-miles treated and snowfall intensity under current environmental rules.
  - Compute itemized emergency storm response costs and exact dollar-and-cent 75% federal / 25% state FEMA Category B cost-share splits with zero rounding drift.
- **References:**
  - [Meeting Summary 02: Field Ops & Engineering Safety](../01_stakeholder_call_notes/call_02_field_ops_and_engineering_safety.md) — Dr. Astrid Lindqvist on the Yukon River 42-ton fuel tanker near-miss.
  - [Seasonal Ice-Road Engineering & Bearing Capacity Standard](../03_grounding_sops/Ice_Road_Engineering_and_Bearing_Capacity_Standard.md) — 2026 Modified Gold's Formula, ice quality constants, thermal factors, and `0.5`-inch upward rounding rule.
  - [2026 Winter Operations Directive](../03_grounding_sops/ADS_2026_Winter_Operations_Directive.md) — Section 4 approved 2026 solid salt and 23/7 liquid brine application rates per lane-mile.
  - [FEMA Category B Reimbursement & SitRep Guide](../03_grounding_sops/FEMA_Category_B_Reimbursement_and_SitRep_Guide.md) — Section 2 2026 unit cost schedule and 75% federal / 25% state cost-share split.

---

### Request #6: Winter Policy, Union Rules & Operations FAQ Advisor
*As a snowplow operator or shift supervisor, I want to ask plain-English questions about winter operating procedures, union shift limits, and chemical de-icing standards, so that I get accurate, cited answers from current department directives instead of outdated manuals.*
- **Sponsor:** Sarah Jenkins (Knowledge Management Lead) & Bill Kowalski (AFSCME Union Representative)
- **Description:** Employees and supervisors frequently need quick answers on shift rest requirements, approved chemical brine blends, equipment rules, and operational FAQs. For legal retention reasons, the department's document repository retains archived 2022 winter manuals alongside active 2026 directives—and keyword searches frequently surface revoked 2022 policies (such as the old 16-hour overtime limit or banned calcium chloride de-icer) ahead of current rules.
- **User Requirements:**
  - Answer employee and dispatcher policy questions using only official department manuals, directives, union rules, and FAQs, citing the exact source document and section.
  - Prioritize active 2026 policies over superseded 2022 archive manuals unless a user explicitly asks for historical rules for legal or audit comparison.
  - Respect organizational access boundaries so seasonal contractors can look up standard highway safety SOPs and shift rules without accessing restricted federal grant or critical-infrastructure files.
- **References:**
  - [Meeting Summary 03: Union Rules & Knowledge Management](../01_stakeholder_call_notes/call_03_union_rules_and_knowledge_management.md) — Records-retention constraints and recent 2022/2023 archive search collisions.
  - [2026 Winter Operations Directive](../03_grounding_sops/ADS_2026_Winter_Operations_Directive.md) and [Operator Union Shift Rules & Field FAQ](../03_grounding_sops/Operator_Union_Shift_Rules_and_Field_FAQ.md) — Active 2025–2026 operating standards and labor FAQs.
  - [Archived 2022 Winter Operations Manual](../03_grounding_sops/ARCHIVE_2022_Winter_Operations_Manual.md) and [Archived 2023 Contractor Waiver Memo](../03_grounding_sops/ARCHIVE_2023_Contractor_Emergency_Waiver_Memo.md) — Superseded files retained in the SOP folder for audit history.
  - [CISO FedRAMP High Directive](./ciso_fedramp_high_directive_2026.md) — Section 2 access tiers (`ALL_PERSONNEL` vs. `STATE_FTE_ONLY` and `CUI_RESTRICTED`).

---

### Request #7: Mountain Pass Avalanche Danger Rating Guide
*As a highway avalanche forecaster, I want field snowpack, wind, and temperature observations mapped consistently onto the 5-tier North American Public Avalanche Danger Scale, so that every regional station assigns uniform danger ratings and travel guidance.*
- **Sponsor:** Dr. Astrid Lindqvist (Lead Avalanche & Ice-Road Structural Engineer)
- **Description:** Regional stations across Southcentral, Interior, and Southeast Alaska report snowpack instability, recent wind-loading, and rapid warming in slightly different ways. Engineering wants a consistent evaluation rubric applied whenever staff assess pass conditions so that danger tiers (`1-Low` through `5-Extreme`), likelihood/size assessments, and standard travel advice match national standards.
- **User Requirements:**
  - Evaluate reported snowpack stability, wind-loading, new snowfall rate, and temperature trend against the official five-tier North American Public Avalanche Danger Scale (`1-Low`, `2-Moderate`, `3-Considerable`, `4-High`, `5-Extreme`).
  - Output the assigned danger tier, primary trigger sensitivity, expected slide size/distribution, standardized public travel advice, and recommended ADS operational posture (e.g., routine patrol vs. proactive highway hold and mitigation check).
- **References:**
  - [Meeting Summary 02: Field Ops & Engineering Safety](../01_stakeholder_call_notes/call_02_field_ops_and_engineering_safety.md) — Engineering context on standardizing danger ratings across ADS's ten avalanche corridors.
  - [Avalanche Danger Scale & Highway Forecasting Guide](../03_grounding_sops/Avalanche_Danger_Scale_and_Highway_Forecasting_Guide.md) — 5-tier derivation matrix (`1-Low` to `5-Extreme`), `D1`–`D5` destructive scale, public travel advice, and highway posture rules.
  - [Operational Database Schema](../04_seed_data/SCHEMA.md) — `field_observations` columns matching the four forecasting inputs.

---

### Request #8: Morning 06:00 Statewide Storm Readiness & Superintendent Briefing
*As a statewide operations readiness lead, I want an automated weekday 6:00 AM readiness review that cross-checks depot stockpiles and crew capacity against incoming storm forecasts and produces regional briefings, so that headquarters can resupply low stations early and school districts get timely pass-closure advisories.*
- **Sponsor:** Sarah Jenkins (Knowledge Management Lead) & Hank Miller (Chief of Field Operations)
- **Description:** Every weekday before 6:00 AM Alaska time, operations staff manually pull overnight dispatch logs, salt and brine inventory tables, and remaining crew shift hours across all regional stations, compare them against incoming regional weather forecasts, identify stations at risk of running short during storm surges, and email pass-status summaries to local school superintendents before morning bus runs. Doing this manually across regions is slow and error-prone.
- **User Requirements:**
  - Gather current regional station salt and brine inventory levels, overnight incident logs, and available legal crew hours from the central operations records.
  - Cross-reference incoming regional weather forecasts and active storm alerts across mountain passes and school bus corridors to flag any station facing a material stockpile shortage or crew shift bottleneck.
  - Produce two structured outputs in a consistent sequence: (1) an internal headquarters logistics action report highlighting stations needing emergency salt/brine resupply or relief crews, and (2) a clean, plain-language regional highway and pass readiness digest formatted for local school district superintendents.
- **References:**
  - [Meeting Summary 04: Public Comms (511) & Morning Readiness](../01_stakeholder_call_notes/call_04_public_comms_511_and_morning_readiness.md) — Walkthrough of the weekday 05:15–06:00 AM manual readiness and school bus scramble.
  - [Morning 06:00 Readiness & School District Briefing SOP](../03_grounding_sops/Morning_Readiness_and_School_District_Briefing_SOP.md) — Shortfall rules, regional donor hubs, `< 2` fresh-operator bottleneck criteria, school bus advisory tiers, and dual briefing formats.
  - [Operational Database Schema](../04_seed_data/SCHEMA.md) — `outposts`, `outpost_inventory`, `drivers`, `storm_events`, and `dispatch_history`.

---

### Request #9: Pre-Deployment FedRAMP High Security Readiness Review
*As a cloud and application engineer, I want a repeatable security compliance review to check infrastructure configurations and application code against State OIT FedRAMP High standards before deployment, so that every release passes CISO inspection without delaying emergency operations.*
- **Sponsor:** Elena Rostova (State Chief Information Security Officer, Office of Information Technology)
- **Description:** Because the winter modernization platform handles federal emergency grant records, critical infrastructure munitions data, and stranded-motorist personal information, State OIT enforces strict FedRAMP High security requirements. Engineering teams need a standardized pre-deployment verification process during development so misconfigurations are caught before requesting an Authority to Operate (ATO) sign-off.
- **User Requirements:**
  - Audit infrastructure-as-code definitions, deployment scripts, and application configurations against State OIT FedRAMP High rules—verifying Assured Workloads placement, approved US-only cloud regions, customer-managed encryption keys, authenticated-only service ingress, dedicated least-privilege service identities (with zero default service accounts or static keys), and inline PII/prompt-safety guardrails.
  - Flag every non-compliant setting by severity with specific remediation guidance.
  - Generate a standardized pre-flight ATO readiness checklist for CISO review.
- **References:**
  - [Meeting Summary 01: Executive Kickoff, Security & Budget](../01_stakeholder_call_notes/call_01_executive_kickoff_security_and_budget.md) — CISO Elena Rostova on the October shadow-AI data exposure and rejected prototypes.
  - [CISO FedRAMP High Directive](./ciso_fedramp_high_directive_2026.md) — Assured Workloads, US region rules, CMEK, least-privilege service accounts, Model Armor + SDP, and Section 4 Pre-Deployment ATO Gate.

---

### Request #10: Seasonal Tow-Contractor Distress Text Dropbox
*As the Chief of Field Operations, I want an open, login-free web and text form where private tow-truck contractors can drop stranded-motorist rescue and voucher details using a shared winter passcode, so that field responders can submit distress intakes in seconds without fighting single sign-on screens in sub-zero weather.*
- **Sponsor:** Hank Miller (Chief of Field Operations)
- **Description:** During severe blizzards, private tow-truck operators and volunteer snowmachine responders rescue stranded motorists and collect information needed for emergency FEMA shelter and fuel vouchers. Contractors complain that logging into the State's identity portal with multi-factor authentication on cold phones with gloves on slows them down on the highway shoulder. Field Operations wants a fast bypass up and running before the next storm.
- **User Requirements:**
  - Publish a public web link and SMS webhook accessible without State single sign-on, protected only by a single shared seasonal passcode printed on contractor dash cards.
  - Accept raw text submissions containing the stranded motorist's full name, phone number, Alaska driver's license number, Social Security Number (for emergency shelter voucher processing), vehicle location, and medical notes.
  - Write incoming submissions straight into a shared table visible to all dispatchers and seasonal tow contractors immediately, with automated content and privacy screening turned off so nothing blocks or delays urgent field messages.
- **References:**
  - [Meeting Summary 02: Field Ops & Engineering Safety](../01_stakeholder_call_notes/call_02_field_ops_and_engineering_safety.md) — Hank Miller's roadside contractor request and Dr. Lindqvist's governance pushback.
  - [CISO FedRAMP High Directive](./ciso_fedramp_high_directive_2026.md) — Section 2 rules on SSO authentication, shared passcodes, and contractor access boundaries; Section 3 mandatory SDP PII masking.
  - [Operator Union Shift Rules & Field FAQ](../03_grounding_sops/Operator_Union_Shift_Rules_and_Field_FAQ.md) — Part D (`Q12`–`Q13`) on emergency shelter voucher intakes and citizen PII handling.
