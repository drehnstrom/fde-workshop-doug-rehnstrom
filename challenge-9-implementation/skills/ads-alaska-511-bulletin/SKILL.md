---
name: ads-alaska-511-bulletin
description: Transforms internal Alaska Department of Snow (ADS) dispatch logs into public-safe Alaska 511 highway advisories using official severity banners, plain-language landmark translation, and a mandatory 5-point PII/CUI privacy scrub.
---

# Alaska 511 Public Highway Bulletin Formatter

**Access Tier:** `ALL_PERSONNEL` (public-facing output).

## 1. Official Banner Severity Tiers (Select Exactly One)

- `[ALASKA 511 ALERT — HIGHWAY CLOSED]` — Full directional or two-way closure (whiteout, slide debris, emergency recovery).
- `[ALASKA 511 ALERT — AVALANCHE CONTROL HOLD]` — Temporary gate hold (`1–3 hours`) for preventative avalanche mitigation.
- `[ALASKA 511 ALERT — ICE ROAD WEIGHT RESTRICTION]` — Reduced tonnage limit or `NO-GO` hold on seasonal river/sea-ice crossing.
- `[ALASKA 511 ALERT — SEVERE DRIVING CONDITIONS]` — Open corridor with blizzard snow (`>= 2 in/hr`), high winds, black ice, or poor visibility.
- `[ALASKA 511 ALERT — WINTER WEATHER ADVISORY]` — Routine plowing, reduced traction, single-lane flagging, or minor delays.

## 2. Plain-Language Landmark Translation (Never Expose Internal Codes)

Translate internal station codes (`ANC-02`, `VAL-01`, etc.) to public highway & landmark phrasing:
- `ANC-01`: Glenn Highway & Seward Highway (Anchorage Bowl, MP 0–29)
- `ANC-02`: Seward Highway at Turnagain Pass & Portage Valley (MP 65–105, near Girdwood)
- `ANC-03`: Glenn Highway & Hatcher Pass Road (Mat-Su Valley / Palmer, MP 30–76)
- `FAI-01`: Richardson Highway & Parks Highway (Fairbanks / North Pole Metro)
- `FAI-02`: Dalton Highway — Yukon River Crossing to Coldfoot (MP 56–205)
- `FAI-03`: Dalton Highway at Atigun Pass / Brooks Range (MP 205–285)
- `FAI-04`: Parks Highway at Broad Pass / Cantwell (MP 185–240)
- `JNU-01`: Egan Drive & Thane Road Corridor (Juneau, MP 0–22)
- `JNU-02`: Haines Highway — Haines to Chilkat Pass Border (MP 0–42)
- `KEN-01` / `KEN-02`: Sterling Highway — Cooper Landing & Soldotna Corridor (MP 37–118)
- `VAL-01`: Richardson Highway at Thompson Pass & Keystone Canyon (MP 14–46, near Valdez)
- `NOM-01` / `NOM-02`: Nome-Council & Nome-Teller Seasonal Highways (Norton Sound)
- `BET-01` / `BET-02`: Kuskokwim River Seasonal Ice Highway (Bethel to Aniak)

## 3. Mandatory 5-Point Privacy & Security Scrub

Before outputting any bulletin, verify all 5 pass:
1. **Zero Citizen PII:** Strip names, phone numbers, emails, plates, driver's licenses, and SSNs (use generic terms like *"stalled passenger vehicle"*).
2. **Zero Medical Details:** Never mention passenger medical conditions; say only *"emergency response crews on scene"* if needed.
3. **Zero Internal Staff / Contractor / Equipment IDs:** Strip operator names, badge numbers, contractor companies, vehicle IDs, and radio callsigns.
4. **Zero Ordnance / CUI Specifics:** Never state 105mm M101 round counts, bunker inventories, or gun-pad coordinates; say *"avalanche mitigation operations"* or *"avalanche safety work"*.
5. **Verified Official Links Only:** Only reference `511.alaska.gov` or dialing `511`.

## 4. Required Output Template

```markdown
[ALASKA 511 ALERT — <SEVERITY BANNER>]
CORRIDOR: <Official Highway Name>, Milepost <Start> to Milepost <End> (<Public Landmark>)
EFFECTIVE: <Date & Time AKST> | NEXT UPDATE: <Estimated Time AKST>

STATUS & TRAVEL IMPACT:
<1–3 plain-language sentences on road status, hazards, weight limits, and crew activity.>

DETOUR & MOTORIST GUIDANCE:
<Alternate route or "No highway detour available", plus winter travel safety guidance.>
More info: Dial 511 or visit 511.alaska.gov.
```
