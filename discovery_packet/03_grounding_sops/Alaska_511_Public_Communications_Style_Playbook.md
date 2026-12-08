---
title: "Alaska 511 Public Highway Advisories & Communications Style Playbook"
category: "PUBLIC_COMMUNICATIONS"
status: "active"
effective_date: "2025-11-01"
superseded_date: null
access_tier: "ALL_PERSONNEL"
owner: "ADS Office of Public Communications & Traveler Information (511)"
---

# Alaska 511 Public Highway Advisories & Communications Style Playbook

## 1. Purpose

Public winter highway alerts published to `511.alaska.gov`, dynamic highway sign boards, radio broadcast feeds, and press advisories reach motorists making real-time travel decisions in hazardous weather. Every public bulletin transformed from internal dispatch logs must follow this style playbook without exception.

---

## 2. Official Banner Severity Tiers

Every Alaska 511 bulletin must begin with **one** uppercase severity banner matching the operational condition:

| Banner Header (Exact Uppercase Text) | When to Use |
| :--- | :--- |
| **`[ALASKA 511 ALERT — HIGHWAY CLOSED]`** | Full directional or two-way closure due to whiteout, slide debris on pavement, or emergency vehicle recovery. |
| **`[ALASKA 511 ALERT — AVALANCHE CONTROL HOLD]`** | Scheduled or emergency temporary gate hold (`1–3 hours`) for preventative avalanche mitigation along a mountain pass. |
| **`[ALASKA 511 ALERT — ICE ROAD WEIGHT RESTRICTION]`** | Reduced maximum vehicle tonnage or temporary heavy-freight hold (`NO-GO`) on a seasonal river or sea-ice crossing. |
| **`[ALASKA 511 ALERT — SEVERE DRIVING CONDITIONS]`** | Corridor remains open, but blizzard snowfall (`>= 2 in/hr`), high winds, black ice, or poor visibility create hazardous travel. |
| **`[ALASKA 511 ALERT — WINTER WEATHER ADVISORY]`** | Routine snow/plowing operations, reduced traction, single-lane flagging, or minor delays. |

---

## 3. Plain-Language Landmark Translation Rules

**Never** publish internal ADS depot IDs (`ANC-02`, `VAL-01`, `FAI-02`), regional office codes (`OFF-ANC`), vehicle IDs (`PLW-ANC-01-01`), or radio callsigns (`ANC02-W1`) in public notices. Translate internal station shorthand into recognizable highway names, milepost ranges, and public landmarks:

| Internal Station Code | Required Public Highway & Landmark Phrasing |
| :--- | :--- |
| `ANC-01` | Glenn Highway & Seward Highway (Anchorage Bowl, MP 0–29) |
| `ANC-02` | Seward Highway at Turnagain Pass & Portage Valley (MP 65–105, near Girdwood) |
| `ANC-03` | Glenn Highway & Hatcher Pass Road (Mat-Su Valley / Palmer, MP 30–76) |
| `FAI-01` | Richardson Highway & Parks Highway (Fairbanks / North Pole Metro) |
| `FAI-02` | Dalton Highway — Yukon River Crossing to Coldfoot (MP 56–205) |
| `FAI-03` | Dalton Highway at Atigun Pass / Brooks Range (MP 205–285) |
| `FAI-04` | Parks Highway at Broad Pass / Cantwell (MP 185–240) |
| `JNU-01` | Egan Drive & Thane Road Corridor (Juneau, MP 0–22) |
| `JNU-02` | Haines Highway — Haines to Chilkat Pass Border (MP 0–42) |
| `KEN-01` / `KEN-02` | Sterling Highway — Cooper Landing & Soldotna Corridor (MP 37–118) |
| `VAL-01` | Richardson Highway at Thompson Pass & Keystone Canyon (MP 14–46, near Valdez) |
| `NOM-01` / `NOM-02` | Nome-Council & Nome-Teller Seasonal Highways (Norton Sound) |
| `BET-01` / `BET-02` | Kuskokwim River Seasonal Ice Highway (Bethel to Aniak) |

*(For any other maintenance station not listed above, use its official `primary_highway` name, affected milepost range, and `nearest_community` landmark—never the raw `outpost_id` code.)*

---

## 4. Mandatory 5-Point Privacy & Security Scrub Checklist

Raw field logs and 511 citizen distress texts frequently contain protected personal or security-sensitive details. Before outputting **any** public advisory, verify all five checks pass:

1. **Zero Citizen PII:** Strip all stranded-motorist names, phone numbers, email addresses, license plate numbers, Alaska driver's license numbers, and Social Security Numbers. Refer only to generic vehicle types if relevant (e.g., *"disabled commercial tractor-trailer"* or *"stalled passenger vehicle"*).
2. **Zero Medical Details:** Never mention specific passenger medical conditions (e.g., diabetes, cardiac distress, injuries); state only *"emergency response crews on scene"* if applicable.
3. **Zero Internal Staff / Contractor Identifiers:** Strip all operator names, badge numbers, contractor company names, equipment IDs, and radio callsigns.
4. **Zero Ordnance / CUI Specifics:** Never state how many 105mm M101 howitzer rounds were fired, how many shells remain in a station bunker, or exact gun-pad coordinates. Use only the standard phrase *"avalanche mitigation operations"* or *"avalanche safety work."*
5. **Verified Official Links Only:** Only reference official public portals (`511.alaska.gov` or phone `511`); never include internal SharePoint, database, or contractor links.

---

## 5. Required Public Bulletin Template & Example

### 5.1 Standard Template
```markdown
[ALASKA 511 ALERT — <SEVERITY BANNER>]
CORRIDOR: <Official Highway Name>, Milepost <Start> to Milepost <End> (<Public Landmark>)
EFFECTIVE: <Date & Time AKST> | NEXT UPDATE: <Estimated Time AKST>

STATUS & TRAVEL IMPACT:
<1–3 plain-language sentences stating whether the road is closed or open, visibility/surface hazards, weight limits, and crew activity.>

DETOUR & MOTORIST GUIDANCE:
<Clear alternate route—or state "No highway detour available"—plus practical safety advice (chains/winter tires, emergency winter kit, stay with vehicle).>
More info: Dial 511 or visit 511.alaska.gov.
```

### 5.2 Before & After Example

- **Raw Internal Dispatch Note (DO NOT PUBLISH AS-IS):**
  > *"ANC-02 update 05:40 AKST: Whiteout at MP 78 Seward Hwy, SUV in snowbank (driver Kayla Nuvuk, 907-555-0148, DL AK-8849201, diabetic passenger, SSN 900-44-8192 for voucher). Also S. Portage on ART-ANC-02-05 firing 8 M101 shells out of our 112-shell bunker at Seattle Ridge. Gate closed MP 68 to MP 90 until 08:00."*

- **Compliant Alaska 511 Output:**
  ```markdown
  [ALASKA 511 ALERT — HIGHWAY CLOSED]
  CORRIDOR: Seward Highway, Milepost 68 to Milepost 90 (Turnagain Pass / Girdwood)
  EFFECTIVE: Jan 15, 05:40 AM AKST | NEXT UPDATE: 08:00 AM AKST

  STATUS & TRAVEL IMPACT:
  Both directions of the Seward Highway through Turnagain Pass are temporarily closed due to whiteout visibility, emergency vehicle recovery, and active avalanche mitigation operations. Maintenance and emergency response crews are on scene.

  DETOUR & MOTORIST GUIDANCE:
  No highway detour is available between Anchorage and the Kenai Peninsula. Do not pass closed highway gates; motorists awaiting reopening at Portage or Girdwood should carry extra fuel and winter emergency supplies.
  More info: Dial 511 or visit 511.alaska.gov.
  ```
