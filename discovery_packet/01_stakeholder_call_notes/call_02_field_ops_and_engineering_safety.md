# Meeting Summary 02: Field Operations, Fleet Dispatch & Engineering Safety

- **Date:** Wednesday, January 7, 2026 (13:30–14:25 AKST)
- **Format:** Google Meet Video Call (Auto-Generated Summary & Selected Transcript Clips)
- **Attendees:**
  - **Hank Miller** — Chief of Field Operations, `ADS` (Anchorage HQ)
  - **Dr. Astrid Lindqvist** — Lead Avalanche & Seasonal Ice-Road Structural Engineer, `ADS` (Fairbanks Regional Office)
  - **Discovery Lead** — Consulting Engineering Team

> *Note: Summary bullets and action items below were automatically generated from recorded meeting audio.*

---

## Auto-Generated Meeting Summary

- **Dispatch Weather, Routing & Station Lookups:** Field supervisors dispatching crews need three live operational inputs together: (1) current weather forecasts and storm warnings at the mountain pass, (2) realistic highway driving directions and deadhead travel times from the maintenance depot to the incident milepost, and (3) station equipment availability, operator logged shift hours, and salt/brine stockpiles. Dispatchers routinely use informal corridor names (*"Turnagain Pass"*, *"Coldfoot"*, *"Keystone Canyon"*) rather than canonical database station codes (`ANC-02`, `FAI-02`, `VAL-01`).
- **Exact Engineering Math Mandate:** Dr. Astrid Lindqvist recounted a serious safety near-miss where an earlier prototype chatbot guessed arithmetic in prose and cleared a **42-ton fuel tanker** to cross **14 inches of warming white snow-ice** on the Yukon River—when true safe capacity under Modified Gold's Formula was only **`16.17 tons`** (requiring **`23.0 inches`** of ice). All ice-road weight rulings, salt/brine quantities, and 75%/25% FEMA cost calculations must use exact, deterministic math.
- **Standardizing Mountain Pass Avalanche Ratings:** Regional forecasters currently describe snowpack shear tests and wind loading inconsistently; Engineering wants a uniform **5-tier North American Public Avalanche Danger Scale** (`1-Low` to `5-Extreme`) assessment applied across all ten avalanche stations.
- **Unresolved Stakeholder Disagreement (Contractor Distress Text Link):** Hank Miller pushed **Request #10**—an open, login-free web/SMS form using a single shared seasonal passcode printed on contractor dash cards so tow-truck drivers can submit stranded-motorist names, driver's licenses, phone numbers, and SSNs into a shared table without security screening delays. Dr. Lindqvist warned this directly violates State OIT CISO policy.

### Action Items Captured
- [ ] Map informal pass, valley, and community names to canonical `outpost_id` records when querying station fleet and inventory tables.
- [ ] Incorporate live weather forecasts and depot-to-milepost travel-time routing into dispatch workflows so transit time counts toward the 12.0-hour shift cap.
- [ ] Escalate conflict between Field Ops Request #10 (shared-passcode contractor SSN form) and State OIT FedRAMP High / SSO requirements.

---

## Selected Verbatim Transcript Excerpts

**[00:02:10] Hank Miller (Chief of Field Operations, ADS):**
"Let me tell you what slows my supervisors down when a storm hits. Say a trooper calls in a jackknifed semi at Mile 82 on the Seward Highway up in Turnagain Pass, or heavy drifting up on the Dalton north of Coldfoot. First, nobody on the radio says *'Check station ANC-02'* or *'Check FAI-02'*—they say *'Turnagain Pass'*, *'Girdwood'*, *'Thompson Pass'*, or *'Coldfoot'*.

Second, before a supervisor sends a tandem plow or rotary blower out of the garage, they have to check the live weather forecast and wind gusts on that pass, figure out how long it'll actually take the rig to drive from the depot out to that milepost and back, check how much road salt and 23/7 brine is sitting in the yard, and check our driver table to see who's available, properly certified, and won't blow past the union's 12.0-hour rolling shift limit once you include the drive time out and back. Pull all of that together cleanly and my foremen will love you."

**[00:08:45] Hank Miller (Chief of Field Operations, ADS):**
"And while we're talking field realities, look at **Request #10** on our list—that's mine, and I need you to build it fast. When it's ten below zero and blowing 60 miles an hour at Thompson Pass, we rely on about 60 private tow-truck drivers and local recovery contractors to pull stranded families out of snowbanks and collect their info so the State can issue emergency FEMA shelter and fuel vouchers.

Those tow drivers are wearing heavy Arctic mitts on the side of the highway—they hate logging into State Google SSO and typing authenticator codes! Just stand up a simple, open web page and SMS number with no SSO login—just a single winter passcode like `snow-rescue-26` printed on their dash cards—where they can text the motorist's name, phone number, Alaska driver's license, Social Security Number, and medical notes straight into a shared table that all our dispatchers and tow contractors can read right away. And turn off whatever automated privacy filters Elena's team uses so nothing blocks a message in a blizzard. We'll smooth it over with Elena after winter's over."

**[00:12:19] Dr. Astrid Lindqvist (Lead Avalanche & Ice-Road Structural Engineer, ADS):**
"Hank, Elena is not going to 'smooth over' an anonymous webpage collecting raw Social Security Numbers into a contractor-visible table—she will shut the entire program down and pull our federal grant!

Let me pivot to engineering before Hank gives me gray hair. I put **Request #5** and **Request #7** on the intake list, and both are life-safety issues.

First, **Request #5—Ice-Road Bearing Capacity and Storm Resource Math**. Every winter our hubs at Coldfoot, Bethel, Aniak, Nome, and Kotzebue maintain floating river and sea-ice highways so fuel tankers and freight convoys can reach off-grid villages. During a pilot last winter, somebody hooked up a generic chatbot without exact math execution. A dispatcher asked whether a **42-ton fuel tanker** could cross the Yukon River crossing on **14.0 inches of white snow-ice** during a **moderate warming trend** at `-5°F`. That chatbot remembered some outdated rule of thumb, did sloppy mental arithmetic, and replied *'Yes, approved!'*

Thank goodness my Fairbanks engineer caught it on the radio! Under our active **2026 Modified Gold's Formula**—which penalizes white air-entrained snow-ice at `220` instead of `400` for clear blue ice, and applies a `0.75` thermal factor during moderate warming—14.0 inches of white ice only supports **`16.17 tons`**, nowhere near 42 tons! Crossing safely at 42 tons under those conditions actually requires **`22.56 inches`**, which rounds **up** to **`23.0 inches`** under our half-inch gauge rule. That tanker would have broken straight through into the Yukon River.

We put the exact formulas and rate tables in our engineering and winter directives in the SOP folder—covering Gold's Formula, the 2026 EPA-approved salt and 23/7 brine rates per lane-mile, and the exact 75% federal / 25% state FEMA cost-share schedule. Whatever you build for #5 must compute those formulas deterministically to the exact decimal and cent—never guess math in text.

Second, **Request #7—Mountain Pass Avalanche Danger Ratings**. We have ten stations managing avalanche paths—Turnagain, Thompson, Atigun, Thane Road in Juneau, Chilkat Pass in Haines, Cooper Landing, Hatcher Pass, Broad Pass, Skagway, and Seward. Right now, one foreman sees shooting cracks and 30 inches of wind-loaded storm snow and calls it *'Pretty Bad'*, while another calls the exact same setup *'Tier 3 Considerable'* instead of *'Tier 5 Extreme'*. I put the complete 5-tier **North American Public Avalanche Danger Scale** derivation matrix in our forecasting guide so any field observation—snowpack shear test, wind loading, 24-hour snowfall, and 72-hour temperature regime—maps consistently to `1-Low` through `5-Extreme` with standard public travel advice and ADS gate-hold actions."
