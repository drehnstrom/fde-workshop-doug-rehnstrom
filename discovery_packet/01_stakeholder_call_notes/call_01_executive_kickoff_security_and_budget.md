# Meeting Summary 01: Executive Kickoff, Security Governance & Annual Budget

- **Date:** Tuesday, January 6, 2026 (09:00–09:50 AKST)
- **Format:** Google Meet Video Call (Auto-Generated Summary & Selected Transcript Clips)
- **Attendees:**
  - **Marcus Vance** — Chief Information Officer (CIO), Alaska Department of Snow (`ADS` / `AKDOT&PF`)
  - **Elena Rostova** — State Chief Information Security Officer (CISO), Alaska Office of Information Technology (`OIT`)
  - **David Chen** — Chief Financial Officer (CFO) & Federal Grants Director, `ADS`
  - **Discovery Lead** — Consulting Engineering Team

> *Note: Summary bullets and action items below were automatically generated from recorded meeting audio.*

---

## Auto-Generated Meeting Summary

- **Operational Context & Unified Front Door:** ADS oversees winter highway maintenance, mountain-pass avalanche mitigation, and seasonal river/sea ice roads across **8 regional offices** and **28 maintenance stations** (`161` fleet units and `134` depot equipment operators). Rather than forcing regional managers and duty officers to bounce between separate tools for policy rules, engineering math, and crew dispatch, CIO Marcus Vance wants a single front-door assistant that routes questions to the right specialist capability.
- **Shadow AI Incident & FedRAMP High Mandate:** Following an October incident where a regional staffer pasted unredacted stranded-motorist rescue notes (including Social Security Numbers collected for emergency shelter vouchers) and mountain-pass ordnance details into a consumer chatbot, State OIT placed all new AI deployments under **FedRAMP High** security controls.
- **Identity Tiers & Pre-Deployment Security Gate:** All users must sign in through State Google Workspace / Cloud Identity single sign-on (`SSO`)—no shared passwords, no anonymous public forms, and no default cloud service accounts. CISO Elena Rostova also requested a repeatable **pre-deployment security review** for engineering teams after turning back two recent cloud prototypes for missing encryption and access controls.
- **Annual Operating Budget (`$50,000 / year`) & FEMA Reporting Pain:** While federal grant funds cover initial build hours, CFO David Chen set a strict **`$50,000 / year` (`~$4,200 / month`)** ceiling for ongoing licensing and cloud run-rate across ADS's `~240` total personnel (`45` desk staff, `78` full-time state operators, and `~115` seasonal plow and tow contractors). Separately, David highlighted Finance's urgent need to standardize post-storm **FEMA Category B Situational Reports (`SitReps`)** so regional submissions stop failing federal desk audits.

### Action Items Captured
- [ ] Consolidate division intake requests and separate true multi-step applications from lightweight report formatters and checklists.
- [ ] Ensure architecture enforces separate access levels between full-time state employees and seasonal contractors.
- [ ] Establish a repeatable pre-ATO security compliance check for all cloud and application configurations prior to deployment.

---

## Selected Verbatim Transcript Excerpts

**[00:02:18] Marcus Vance (CIO, ADS):**
"Appreciate everyone making time before the mid-January storm cycle hits. Let me frame what our people actually deal with. Across Alaska we've got 8 regional offices and 28 maintenance stations—from Turnagain Pass and Thompson Pass down on the coast up to Coldfoot, Atigun Pass, Nome, and Bethel. We only have 45 full-time desk staff—regional dispatchers, station foremen, engineers, grants analysts, and public info folks—coordinating 134 heavy-equipment operators on our station rosters plus local tow contractors.

When a severe blizzard hits Thompson Pass or the Seward Highway at 2:00 AM, our duty officers and regional managers are dealing with policy questions, crew and weather checks, and engineering math all at once. As you build out specialized tools for our teams, don't make people hunt through five different apps to figure out where to ask a question. That's why I put an Operations Desk Front-Door Assistant at #3 on our intake list—give my staff one front-door chat window that routes their question to the right specialist tool and brings back one clean answer."

**[00:08:05] Elena Rostova (State CISO, OIT):**
"And I'll be direct about what it takes to get my signature on an Authority to Operate. Two months ago, a well-meaning night dispatcher pasted a raw 511 rescue log—complete with a stranded family's names, driver's license numbers, and Social Security Numbers for FEMA emergency shelter vouchers, right alongside Thane Road avalanche artillery notes—into a public consumer AI site. I had to brief the Governor's office the next morning. Never again.

Because this platform touches federal emergency grant files, critical-infrastructure munition stockpiles, and citizen personal data, our State OIT FedRAMP High policy is non-negotiable:
1. **Assured Workloads, Residency & Service Accounts:** Everything runs inside our FedRAMP High Assured Workloads folder in approved US-only regions, encrypted with customer-managed keys where supported, with every deployed service running under its own dedicated, least-privilege IAM service account. If I see a default compute service account or a hardcoded API key, it fails audit on the spot.
2. **Cloud Identity SSO & Contractor Boundaries:** Every human logs in through State Google Workspace / Cloud Identity SSO. Full-time state staff have broader operational access, while seasonal plow and tow contractors must be strictly blocked from viewing federal grant financials, citizen PII, or live 105mm avalanche shell bunker counts.
3. **Inline Privacy & Prompt Screening:** Stranded motorists texting into 511 routinely include their phone number, driver's license, or SSN, and we've already seen pranksters submit prompt-injection text into web road forms. Sensitive personal identifiers must be masked automatically inline, and injection attempts blocked.
4. **Pre-Deployment Engineering Check:** Honestly, my small security team cannot keep hand-holding developers who throw half-baked configs over the wall two days before a storm. One of my requests on the intake list is a standardized pre-deployment FedRAMP High readiness check that your developers run on their own infrastructure configs and code *before* it ever lands on my desk."

**[00:17:42] David Chen (CFO & Federal Grants Director, ADS):**
"Let me jump in on budget, because we are a state transportation division, not a Silicon Valley bank. Our federal emergency relief grant covers initial implementation, so you have room to build this right—but once we go live, my **ongoing operational budget for software seats and cloud run-rate is capped at `$50,000 per year`**, or roughly `$4,200 a month` all-in.

Look at our headcount so you see why architecture choices matter:
- We have **45 full-time desk staff**—dispatchers, foremen, engineers, finance, and comms—who will live in the enterprise workspace every day. Giving those 45 people full named seats at `$30 a month` is **`$16,200 a year`**. That leaves roughly **`$33,800 a year`** for our database queries, document search, hosting, and AI model calls.
- Behind them, we have **78 full-time union plow operators** out in truck cabs and roughly **115 seasonal contractors**—56 seasonal plow drivers on our station rosters plus about 60 private tow-truck operators who only help during bad storms.

Last fall, a vendor pitched us a `$145,000-a-year` recurring quote because they wanted to buy full annual enterprise licenses for all 240 people and run ten separate always-on custom servers firing the most expensive frontier model on every routine lookup. I rejected it in five minutes. Keep seasonal and field access lean, reuse simple templates where you don't need a heavy custom service, and keep us comfortably under `$50,000 a year`.

Oh—and while I have the floor, look at **Request #2** on our intake list. Every time we have a severe storm that qualifies for **FEMA Public Assistance Category B**—where the feds reimburse 75% and the State pays 25%—regional stations email my two grants analysts a wall of messy text. Half the time they forget milepost ranges, mix in routine pickup trucks or quarantined old calcium chloride that FEMA disallows, or round numbers off. My team spends whole weekends retyping those into the mandatory six-section federal Situational Report format. If you give us something that turns storm event summaries into clean, audit-ready six-section FEMA Category B `SitReps` and flags missing fields automatically, you'll save my office hundreds of hours this winter."
