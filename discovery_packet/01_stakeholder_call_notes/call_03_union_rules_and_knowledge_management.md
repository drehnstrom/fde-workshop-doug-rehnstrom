# Meeting Summary 03: Union Labor Rules, Policy Archives & Backlog Reality Check

- **Date:** Thursday, January 8, 2026 (10:00–10:45 AKST)
- **Format:** Google Meet Video Call (Auto-Generated Summary & Selected Transcript Clips)
- **Attendees:**
  - **Sarah Jenkins** — Knowledge Management & Digital Workplace Lead, `ADS`
  - **Bill Kowalski** — Field Equipment Operators Union Representative (`AFSCME Local 52`)
  - **Discovery Lead** — Consulting Engineering Team

> *Note: Summary bullets and action items below were automatically generated from recorded meeting audio.*

---

## Auto-Generated Meeting Summary

- **Archived Policy Collisions in Search (`2022` & `2023` vs. `2026`):** For legal and payroll audit retention, ADS must keep the **archived 2022 Winter Operations Manual** and the **revoked 2023 Contractor Emergency Waiver Memo** in the policy library alongside the **active 2026 directives**. Standard keyword search routinely pulls revoked rules (`16.0-hour` shifts, `35% Calcium Chloride`, and contractor permission to drive ice-radar/artillery support rigs), creating serious compliance hazards (**Request #6**).
- **Non-Negotiable Union Shift & Equipment Rules:** Bill Kowalski (`AFSCME Local 52`) emphasized that the **12.0-hour rolling 24-hour shift cap** (inclusive of yard-to-milepost deadhead travel time) and **8.0-hour uninterrupted rest rule** apply strictly with zero supervisor waivers. In addition, only `STATE_FTE` personnel may operate `M101_AVALANCHE_RIG` or `ICE_PENETRATING_RADAR_TRUCK` units, and seasonal contractors must not view restricted grant or ordnance files.
- **Preventing Application Sprawl Across the 10 Intake Requests:** Sarah Jenkins cautioned that while division directors asked for "ten custom AI agents," the agency's small IT staff and `$50,000 / year` ongoing budget cannot sustain ten standalone services when several requests are actually reusable formatting playbooks, grading rubrics, or developer checklists.

### Action Items Captured
- [ ] Ensure policy Q&A prioritizes active 2025–2026 winter season documents over superseded 2022 and 2023 archives unless a user explicitly asks for historical rules, and cites exact document titles and sections.
- [ ] Enforce document access tiers (`ALL_PERSONNEL` vs. `STATE_FTE_ONLY` and `CUI_RESTRICTED`) so seasonal contractors only retrieve general safety and shift SOPs.
- [ ] Triage the 10-item business intake list into a sensible engineering backlog rather than building ten separate standalone applications.

---

## Selected Verbatim Transcript Excerpts

**[00:01:55] Sarah Jenkins (Knowledge Management Lead, ADS):**
"Thanks for meeting with Bill and me. Let me walk you through **Request #6**—our policy and FAQ headache. Our SOP folder holds ten core documents: active 2026 directives, engineering and avalanche standards, FAQs, federal reimbursement rules, and restricted ordnance procedures.

Here's the catch: State records-retention law prohibits us from deleting our **2022 Winter Operations Manual** or the **2023 Seasonal Contractor Emergency Waiver Memo** because we still have multi-year payroll and vendor audits open from those winters. When a tired night supervisor or seasonal plow driver searches our shared folder today, keyword search constantly surfaces the 2022 manual or that dead 2023 memo right next to active policy! Just last week:
- A foreman in Fairbanks looked up storm overtime and almost kept a driver out for **16 hours** under the 2022 manual instead of the active **12.0-hour limit**.
- A new crew lead in Soldotna saw five quarantined drums of **35% Calcium Chloride** sitting behind the shop, read the 2022 manual saying `35% CaCl2` at 90 gallons per lane-mile was standard, and nearly pumped a banned chemical onto the Sterling Highway near salmon habitat!

Employees and contractors need to ask plain-English policy questions and get cited answers strictly from active 2026 guidance—while respecting access tiers so seasonal contractors don't pull up `STATE_FTE_ONLY` federal grant guides or `CUI_RESTRICTED` M101 artillery bunker procedures."

**[00:09:12] Bill Kowalski (AFSCME Local 52 Union Representative):**
"Let me put an exclamation point on those shift and equipment rules for **Request #1** and **Request #6**, because my 78 full-time state operators bet their lives on them in zero visibility.

First: **`12.0` hours in a rolling 24-hour window means `12.0` hours—period**, followed by **`8.0` straight hours of uninterrupted rest**. And don't let any station foreman tell you deadhead transit from the garage bay out to Milepost 80 doesn't count! Clock starts at pre-trip in the yard and stops at post-trip back in the bay. Look at our driver table right before morning shift change—you'll see veteran drivers at Anchorage Tudor, Turnagain Pass, Fairbanks Peger, and Thompson Pass sitting at `10.5` or `11.5` hours logged while still marked `AVAILABLE`. If a 3-hour or 4-hour clearing run comes in, the dispatch check *must* pass over a driver at `10.5` hours and pick a rested operator with `8.0` hours or less logged.

Second: We work shoulder to shoulder with the 56 seasonal plow contractors on our station rosters—they do great work in tandem plows, tow plows, sand trucks, and blowers. But **only certified full-time State employees (`STATE_FTE`)** can touch an **`M101_AVALANCHE_RIG`** or an **`ICE_PENETRATING_RADAR_TRUCK`**. Some supervisors still wave around that expired 2023 storm waiver memo trying to put a contractor with a Class A CDL in the Coldfoot ice-radar truck when our FTE inspector is asleep. That 2023 waiver is dead and revoked. Never dispatch a contractor on artillery or ice-road certification, and never show live howitzer shell counts to contractor accounts."

**[00:16:30] Sarah Jenkins (Knowledge Management Lead, ADS):**
"One more practical plea from the person who actually has to administer our digital workplace after your team wraps up. Have you read the ten intake requests the division directors sent over? Every single director called their request *'an AI agent'*—*'Build us all ten agents!'*

Please push back on that when you organize the project backlog. I have two part-time analysts helping me, and David Chen only gave us `$50,000 a year` to run everything. If you build ten separate custom services just to format a six-section FEMA table, apply Megan's Alaska 511 style rules, look up Astrid's five-tier avalanche table, or run Elena's pre-deployment developer security check, we'll drown in maintenance overhead and latency. Build custom multi-step workflows or conversational coordinators where the problem genuinely needs database queries, live external weather and routing, or exact engineering code—and keep the pure formatting playbooks and checklists lightweight and reusable."
