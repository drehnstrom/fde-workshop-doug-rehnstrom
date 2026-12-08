#!/usr/bin/env python3
"""Generate normalized BigQuery seed CSVs for the Alaska Department of Snow (ADS) dataset.

Uses only the Python 3 standard library. By default, runs with a fixed random seed
and snapshot date (2026-01-15 06:00:00 AKST) so every participant starts with
identical data, while supporting CLI flags to refresh timestamps or randomize records.

Usage:
    python3 generate_seed_data.py
    python3 generate_seed_data.py --today
    python3 generate_seed_data.py --snapshot-date 2026-02-10 --seed 99
"""

from __future__ import annotations

import argparse
import csv
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
import random
from typing import Any

AKST = timezone(timedelta(hours=-9))
DEFAULT_SEED = 2026
DEFAULT_SNAPSHOT_DATE = "2026-01-15"


def fmt_ts(dt: datetime) -> str:
    """Format a timezone-aware datetime as an ISO-8601 string compatible with BigQuery TIMESTAMP."""
    return dt.astimezone(AKST).strftime("%Y-%m-%d %H:%M:%S-09:00")


def fmt_bool(val: bool) -> str:
    return "TRUE" if val else "FALSE"


def write_csv(output_dir: Path, filename: str, fieldnames: list[str], rows: list[dict[str, Any]]) -> int:
    path = output_dir / filename
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def build_offices() -> list[dict[str, Any]]:
    return [
        {
            "office_id": "OFF-ANC",
            "region_code": "ANC",
            "region_name": "Southcentral Region",
            "office_name": "Anchorage Central Region Headquarters",
            "street_address": "4111 Aviation Ave",
            "city": "Anchorage",
            "state": "AK",
            "zip_code": "99502",
            "latitude": 61.1806,
            "longitude": -149.9722,
            "timezone": "America/Anchorage",
            "regional_director": "karen.halvorsen@alaska.gov",
            "dispatch_phone": "907-266-2400",
            "cost_center_code": "ADS-CC-100",
            "annual_winter_budget_usd": 14850000,
        },
        {
            "office_id": "OFF-FAI",
            "region_code": "FAI",
            "region_name": "Northern Interior Region",
            "office_name": "Fairbanks Northern Region Headquarters",
            "street_address": "2301 Peger Rd",
            "city": "Fairbanks",
            "state": "AK",
            "zip_code": "99709",
            "latitude": 64.8197,
            "longitude": -147.7767,
            "timezone": "America/Anchorage",
            "regional_director": "thomas.ostergaard@alaska.gov",
            "dispatch_phone": "907-451-2200",
            "cost_center_code": "ADS-CC-200",
            "annual_winter_budget_usd": 16200000,
        },
        {
            "office_id": "OFF-JNU",
            "region_code": "JNU",
            "region_name": "Southeast Capital Region",
            "office_name": "Juneau Southcoast Region Headquarters",
            "street_address": "6860 Glacier Hwy",
            "city": "Juneau",
            "state": "AK",
            "zip_code": "99801",
            "latitude": 58.3592,
            "longitude": -134.5064,
            "timezone": "America/Juneau",
            "regional_director": "leilani.chilkat@alaska.gov",
            "dispatch_phone": "907-465-1763",
            "cost_center_code": "ADS-CC-300",
            "annual_winter_budget_usd": 7900000,
        },
        {
            "office_id": "OFF-KEN",
            "region_code": "KEN",
            "region_name": "Kenai Peninsula District",
            "office_name": "Soldotna Peninsula Operations Office",
            "street_address": "46445 Sterling Hwy",
            "city": "Soldotna",
            "state": "AK",
            "zip_code": "99669",
            "latitude": 60.4878,
            "longitude": -151.0583,
            "timezone": "America/Anchorage",
            "regional_director": "gregory.nikiski@alaska.gov",
            "dispatch_phone": "907-262-2181",
            "cost_center_code": "ADS-CC-400",
            "annual_winter_budget_usd": 6400000,
        },
        {
            "office_id": "OFF-VAL",
            "region_code": "VAL",
            "region_name": "Prince William Sound District",
            "office_name": "Valdez Richardson Corridor District Office",
            "street_address": "301 Egan Dr",
            "city": "Valdez",
            "state": "AK",
            "zip_code": "99686",
            "latitude": 61.1292,
            "longitude": -146.3483,
            "timezone": "America/Anchorage",
            "regional_director": "caleb.bruckner@alaska.gov",
            "dispatch_phone": "907-834-1000",
            "cost_center_code": "ADS-CC-500",
            "annual_winter_budget_usd": 8750000,
        },
        {
            "office_id": "OFF-NOM",
            "region_code": "NOM",
            "region_name": "Northwest & Bering Strait District",
            "office_name": "Nome Western Ice Operations Office",
            "street_address": "Mile 4 Nome-Teller Hwy",
            "city": "Nome",
            "state": "AK",
            "zip_code": "99762",
            "latitude": 64.5122,
            "longitude": -165.4219,
            "timezone": "America/Nome",
            "regional_director": "grace.kakaruk@alaska.gov",
            "dispatch_phone": "907-443-3444",
            "cost_center_code": "ADS-CC-600",
            "annual_winter_budget_usd": 5100000,
        },
        {
            "office_id": "OFF-BET",
            "region_code": "BET",
            "region_name": "Yukon-Kuskokwim Delta District",
            "office_name": "Bethel River Highway District Office",
            "street_address": "3600 Chief Eddie Hoffman Hwy",
            "city": "Bethel",
            "state": "AK",
            "zip_code": "99559",
            "latitude": 60.7850,
            "longitude": -161.7922,
            "timezone": "America/Anchorage",
            "regional_director": "walter.ayakan@alaska.gov",
            "dispatch_phone": "907-543-2495",
            "cost_center_code": "ADS-CC-700",
            "annual_winter_budget_usd": 4950000,
        },
        {
            "office_id": "OFF-SIT",
            "region_code": "SIT",
            "region_name": "Outer Coast Island District",
            "office_name": "Sitka Baranof Island Operations Office",
            "street_address": "605 Airport Rd",
            "city": "Sitka",
            "state": "AK",
            "zip_code": "99835",
            "latitude": 57.0481,
            "longitude": -135.3614,
            "timezone": "America/Sitka",
            "regional_director": "claire.solovyov@alaska.gov",
            "dispatch_phone": "907-747-8345",
            "cost_center_code": "ADS-CC-800",
            "annual_winter_budget_usd": 3850000,
        },
    ]


def build_outposts() -> list[dict[str, Any]]:
    raw_outposts = [
        # OFF-ANC
        ("ANC-01", "OFF-ANC", "Anchorage Tudor Central Depot", "Anchorage Metro;Glenn Hwy Inbound;Seward Hwy North", "Glenn Hwy", 0.0, 29.5, 118.0, "5300 E Tudor Rd", "Anchorage", 61.1811, -149.7797, 135, "Anchorage School District", False, False, 14, True, "NORMAL"),
        ("ANC-02", "OFF-ANC", "Girdwood Turnagain Pass Station", "Turnagain Pass;Portage Valley;Girdwood;Seward Hwy MP 68-95", "Seward Hwy", 65.0, 105.0, 96.0, "Mile 75 Seward Hwy", "Girdwood", 60.9431, -149.1664, 180, "Anchorage School District", True, False, 8, True, "STORM_SURGE"),
        ("ANC-03", "OFF-ANC", "Palmer Hatcher Pass Station", "Hatcher Pass;Mat-Su Valley;Palmer;Wasilla", "Glenn Hwy", 30.0, 76.0, 110.0, "801 S Cushman St", "Palmer", 61.5928, -149.1128, 235, "Matanuska-Susitna Borough School District", True, False, 8, True, "NORMAL"),
        ("ANC-04", "OFF-ANC", "Cascade Eureka Summit Station", "Eureka Summit;Tahneta Pass;Chickaloon", "Glenn Hwy", 76.0, 138.0, 124.0, "Mile 128 Glenn Hwy", "Nelchina", 61.9339, -147.1678, 3290, "Matanuska-Susitna Borough School District", False, False, 5, False, "NORMAL"),
        # OFF-FAI
        ("FAI-01", "OFF-FAI", "Fairbanks Peger Central Depot", "Fairbanks Metro;North Pole;Chena Ridge;Ester", "Richardson Hwy", 340.0, 364.0, 136.0, "2301 Peger Rd", "Fairbanks", 64.8197, -147.7767, 446, "Fairbanks North Star Borough School District", False, False, 16, True, "NORMAL"),
        ("FAI-02", "OFF-FAI", "Coldfoot Dalton Highway Station", "Coldfoot;Dalton Highway;Yukon River Crossing;Finger Mountain", "Dalton Hwy", 56.0, 205.0, 298.0, "Mile 175 Dalton Hwy", "Coldfoot", 67.2525, -150.1761, 1020, "Yukon-Koyukuk School District", False, True, 6, False, "STORM_SURGE"),
        ("FAI-03", "OFF-FAI", "Chandalar Atigun Pass Camp", "Atigun Pass;Brooks Range;Chandalar Shelf;Galbraith", "Dalton Hwy", 205.0, 285.0, 160.0, "Mile 239 Dalton Hwy", "Wiseman", 68.0686, -149.5825, 4739, "North Slope Borough School District", True, False, 5, False, "STORM_SURGE"),
        ("FAI-04", "OFF-FAI", "Cantwell Broad Pass Station", "Cantwell;Broad Pass;Denali Park Entrance;Windy Creek", "Parks Hwy", 185.0, 240.0, 110.0, "Mile 210 Parks Hwy", "Cantwell", 63.3914, -148.9508, 2190, "Denali Borough School District", True, False, 6, False, "NORMAL"),
        ("FAI-05", "OFF-FAI", "Delta Junction Clearwater Station", "Delta Junction;Donnelly Dome;Fort Greely", "Richardson Hwy", 242.0, 295.0, 106.0, "Mile 266 Richardson Hwy", "Delta Junction", 64.0378, -145.7322, 1180, "Delta/Greely School District", False, False, 6, True, "NORMAL"),
        ("FAI-06", "OFF-FAI", "Tok Alaska Highway Station", "Tok;Mentasta Pass;Tanana Crossing;Tetlin", "Alaska Hwy", 1280.0, 1355.0, 150.0, "Mile 1314 Alaska Hwy", "Tok", 63.3367, -142.9856, 1635, "Alaska Gateway School District", False, False, 6, False, "NORMAL"),
        # OFF-JNU
        ("JNU-01", "OFF-JNU", "Juneau Thane & Egan Station", "Juneau;Thane Road;Egan Drive;Mendenhall Valley;Douglas", "Egan Dr", 0.0, 22.0, 68.0, "6860 Glacier Hwy", "Juneau", 58.2889, -134.3917, 52, "Juneau Borough School District", True, False, 9, True, "STORM_SURGE"),
        ("JNU-02", "OFF-JNU", "Haines Chilkat Pass Station", "Haines;Chilkat Valley;Mosquito Lake;Border Station", "Haines Hwy", 0.0, 42.0, 84.0, "740 Main St", "Haines", 59.2358, -135.4450, 45, "Haines Borough School District", True, False, 5, False, "RESUPPLY_ALERT"),
        ("JNU-03", "OFF-JNU", "Skagway Klondike Summit Station", "Skagway;White Pass;Moore Creek Bridge", "Klondike Hwy", 0.0, 15.0, 30.0, "Mile 2 Klondike Hwy", "Skagway", 59.4683, -135.3056, 120, "Skagway School District", True, False, 4, False, "NORMAL"),
        # OFF-KEN
        ("KEN-01", "OFF-KEN", "Soldotna Peninsula Central Station", "Soldotna;Kenai;Kasilof;Kalifornsky Beach", "Sterling Hwy", 78.0, 118.0, 96.0, "46445 Sterling Hwy", "Soldotna", 60.4878, -151.0583, 108, "Kenai Peninsula Borough School District", False, False, 10, True, "NORMAL"),
        ("KEN-02", "OFF-KEN", "Crown Point Cooper Landing Station", "Cooper Landing;Moose Pass;Summit Lake;Johnson Pass", "Sterling Hwy", 37.0, 78.0, 82.0, "Mile 24 Seward Hwy", "Moose Pass", 60.4886, -149.3694, 485, "Kenai Peninsula Borough School District", True, False, 6, False, "NORMAL"),
        ("KEN-03", "OFF-KEN", "Homer Baycrest Hill Station", "Homer;Anchor Point;Ninilchik;East End Rd", "Sterling Hwy", 135.0, 179.0, 88.0, "3450 Sterling Hwy", "Homer", 59.6525, -151.5642, 260, "Kenai Peninsula Borough School District", False, False, 6, True, "NORMAL"),
        ("KEN-04", "OFF-KEN", "Seward Bear Creek Station", "Seward;Exit Glacier Rd;Nash Rd;Bear Lake", "Seward Hwy", 0.0, 24.0, 48.0, "Mile 5 Seward Hwy", "Seward", 60.1731, -149.4422, 95, "Kenai Peninsula Borough School District", True, False, 5, False, "NORMAL"),
        # OFF-VAL
        ("VAL-01", "OFF-VAL", "Thompson Pass High-Alpine Station", "Thompson Pass;Keystone Canyon;Worthington Glacier;Richardson MP 18-40", "Richardson Hwy", 14.0, 46.0, 64.0, "Mile 26 Richardson Hwy", "Valdez", 61.1328, -145.7336, 2678, "Valdez City Schools", True, False, 7, False, "STORM_SURGE"),
        ("VAL-02", "OFF-VAL", "Valdez Harbor & Airport Depot", "Valdez Townsite;Dayville Rd;Mineral Creek", "Richardson Hwy", 0.0, 14.0, 38.0, "300 Airport Rd", "Valdez", 61.1339, -146.2483, 62, "Valdez City Schools", False, False, 8, True, "NORMAL"),
        ("VAL-03", "OFF-VAL", "Ernestine Tiekel River Station", "Ernestine;Tiekel River;Tonsina;Willow Lake", "Richardson Hwy", 46.0, 92.0, 92.0, "Mile 62 Richardson Hwy", "Tonsina", 61.4519, -145.1742, 1520, "Copper River School District", False, False, 5, False, "RESUPPLY_ALERT"),
        ("VAL-04", "OFF-VAL", "Paxson Isabel Pass Station", "Paxson;Isabel Pass;Summit Lake;Gulkana", "Richardson Hwy", 160.0, 218.0, 116.0, "Mile 185 Richardson Hwy", "Paxson", 63.0300, -145.4981, 2710, "Copper River School District", False, False, 5, False, "NORMAL"),
        # OFF-NOM
        ("NOM-01", "OFF-NOM", "Nome Bering Strait Ice Depot", "Nome;Council Hwy;Norton Sound Sea Ice;Cape Nome", "Nome-Council Hwy", 0.0, 34.0, 68.0, "Mile 4 Nome-Teller Hwy", "Nome", 64.5122, -165.4219, 55, "Nome Public Schools", False, True, 6, False, "NORMAL"),
        ("NOM-02", "OFF-NOM", "Teller Road Sinuk Camp", "Teller Road;Sinuk River Crossing;Feather River", "Nome-Teller Hwy", 12.0, 73.0, 122.0, "Mile 28 Nome-Teller Hwy", "Teller", 64.6611, -165.9183, 390, "Bering Strait School District", False, True, 3, False, "NORMAL"),
        ("NOM-03", "OFF-NOM", "Kotzebue Sound Ice Trail Hub", "Kotzebue;Kobuk Lake Ice Road;Noatak Winter Trail", "Kotzebue Ice Hwy", 0.0, 45.0, 90.0, "500 Shore Ave", "Kotzebue", 66.8983, -162.5967, 25, "Northwest Arctic Borough School District", False, True, 4, False, "NORMAL"),
        # OFF-BET
        ("BET-01", "OFF-BET", "Bethel Kuskokwim River Ice Hub", "Bethel;Lower Kuskokwim Ice Road;Kwethluk;Akiachak;Tuluksak", "Kuskokwim Ice Hwy", 0.0, 85.0, 170.0, "3600 Chief Eddie Hoffman Hwy", "Bethel", 60.7850, -161.7922, 40, "Lower Kuskokwim School District", False, True, 6, False, "NORMAL"),
        ("BET-02", "OFF-BET", "Aniak Upriver Ice Station", "Aniak;Kalskag;Crooked Creek;Middle Kuskokwim Ice Road", "Kuskokwim Ice Hwy", 85.0, 165.0, 160.0, "102 River Rd", "Aniak", 61.5783, -159.5222, 88, "Kuspuk School District", False, True, 4, False, "RESUPPLY_ALERT"),
        # OFF-SIT
        ("SIT-01", "OFF-SIT", "Sitka Harbor Mountain Station", "Sitka;Halibut Point Rd;Sawmill Creek Rd;Japonski Bridge", "Halibut Point Rd", 0.0, 16.0, 36.0, "605 Airport Rd", "Sitka", 57.0481, -135.3614, 30, "Sitka School District", False, False, 5, True, "NORMAL"),
        ("SIT-02", "OFF-SIT", "Kodiak Chiniak & Anton Larsen Station", "Kodiak;Bells Flats;Anton Larsen Pass;Chiniak Hwy", "Chiniak Hwy", 0.0, 42.0, 84.0, "1500 Anton Larsen Bay Rd", "Kodiak", 57.7350, -152.4958, 75, "Kodiak Island Borough School District", False, False, 5, True, "NORMAL"),
    ]

    rows = []
    for item in raw_outposts:
        rows.append(
            {
                "outpost_id": item[0],
                "office_id": item[1],
                "outpost_name": item[2],
                "corridor_aliases": item[3],
                "primary_highway": item[4],
                "milepost_start": item[5],
                "milepost_end": item[6],
                "lane_miles_maintained": item[7],
                "street_or_milepost": item[8],
                "nearest_community": item[9],
                "latitude": item[10],
                "longitude": item[11],
                "elevation_ft": item[12],
                "school_district_served": item[13],
                "has_avalanche_zone": fmt_bool(item[14]),
                "is_ice_road_hub": fmt_bool(item[15]),
                "garage_bays": item[16],
                "has_brine_maker": fmt_bool(item[17]),
                "current_posture": item[18],
            }
        )
    return rows


EQUIPMENT_SPECS = {
    "HEAVY_TANDEM_PLOW": ("Mack", "Granite 64BR", 31.5, 12.0, False, "CDL_HEAVY_PLOW"),
    "TOW_PLOW": ("Western Star", "49X Viking", 36.0, 24.0, False, "CDL_HEAVY_PLOW"),
    "ROTARY_SNOW_BLOWER": ("Oshkosh", "H-Series 3200", 27.0, 9.5, False, "ROTARY_BLOWER"),
    "BRINE_TANKER_TRUCK": ("Freightliner", "114SD Tanker", 29.0, 0.0, False, "HAZMAT_TANKER"),
    "M101_AVALANCHE_RIG": ("Oshkosh", "FMTV M101A1 Carrier", 19.5, 0.0, True, "AVALANCHE_ARTILLERY"),
    "ICE_PENETRATING_RADAR_TRUCK": ("Ford", "F-550 Tracked GPR", 13.5, 0.0, True, "ICE_ROAD_INSPECTOR"),
    "MOTOR_GRADER": ("Caterpillar", "140M3 AWD", 21.5, 14.0, False, "HEAVY_GRADER"),
    "WHEEL_LOADER": ("John Deere", "644 P-Tier", 19.0, 10.0, False, "YARD_LOADER"),
    "SAND_TRUCK": ("International", "HV607 Spreader", 24.0, 10.0, False, "CDL_HEAVY_PLOW"),
    "SUPERVISOR_PICKUP": ("Ford", "F-350 Super Duty 4x4", 4.2, 8.0, False, "STANDARD_DRIVER"),
    "VARIABLE_MESSAGE_TRAILER": ("Wanco", "WTMMB Solar Matrix", 1.8, 0.0, False, "STANDARD_DRIVER"),
}


def build_equipment(outposts: list[dict[str, Any]], rng: random.Random, snap_date: date) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seq = 1001

    # Carefully structured equipment allocation per outpost
    for op in outposts:
        oid = op["outpost_id"]
        is_surge = op["current_posture"] == "STORM_SURGE"
        has_avy = op["has_avalanche_zone"] == "TRUE"
        is_ice = op["is_ice_road_hub"] == "TRUE"
        has_brine = op["has_brine_maker"] == "TRUE"
        bays = int(op["garage_bays"])

        fleet_types: list[str] = ["HEAVY_TANDEM_PLOW"]
        if bays >= 8:
            fleet_types.extend(["HEAVY_TANDEM_PLOW", "TOW_PLOW"])
        elif bays >= 5:
            fleet_types.append("HEAVY_TANDEM_PLOW")

        if has_avy or oid in ("FAI-01", "ANC-01", "VAL-02"):
            fleet_types.append("ROTARY_SNOW_BLOWER")
        if oid in ("VAL-01", "ANC-02"):
            fleet_types.append("ROTARY_SNOW_BLOWER")  # 2 blowers at major mountain passes

        if has_avy:
            fleet_types.append("M101_AVALANCHE_RIG")
            if oid in ("ANC-02", "VAL-01"):
                fleet_types.append("M101_AVALANCHE_RIG")

        if is_ice:
            fleet_types.append("ICE_PENETRATING_RADAR_TRUCK")
            if oid in ("FAI-02", "BET-01"):
                fleet_types.append("ICE_PENETRATING_RADAR_TRUCK")

        if has_brine:
            fleet_types.append("BRINE_TANKER_TRUCK")

        # Add realistic non-plow / support fleet ("noise")
        if bays >= 6:
            fleet_types.append(rng.choice(["WHEEL_LOADER", "MOTOR_GRADER"]))
        else:
            fleet_types.append("SAND_TRUCK")

        if bays >= 8:
            fleet_types.append("SUPERVISOR_PICKUP")
            fleet_types.append("VARIABLE_MESSAGE_TRAILER")
        elif rng.random() < 0.45:
            fleet_types.append("SUPERVISOR_PICKUP")

        for idx, eq_type in enumerate(fleet_types, start=1):
            make, model, gvw, blade_ft, req_fte, req_cert = EQUIPMENT_SPECS[eq_type]
            year = rng.randint(2017, 2025)
            odom = rng.randint(12000, 148000) if eq_type != "VARIABLE_MESSAGE_TRAILER" else 0
            fuel = rng.randint(48, 98) if eq_type != "VARIABLE_MESSAGE_TRAILER" else 100
            service_days_ago = rng.randint(8, 135)
            last_service = (snap_date - timedelta(days=service_days_ago)).isoformat()

            # Status assignment: ensure plenty of AVAILABLE units, plus realistic IN_MAINTENANCE / SEASONAL_RESERVE.
            # (DISPATCHED status is synchronized later with active IN_PROGRESS dispatches.)
            r = rng.random()
            if idx == 1 and eq_type in ("HEAVY_TANDEM_PLOW", "ROTARY_SNOW_BLOWER", "M101_AVALANCHE_RIG", "ICE_PENETRATING_RADAR_TRUCK"):
                status = "AVAILABLE"
            elif is_surge and r < 0.25 and eq_type in ("HEAVY_TANDEM_PLOW", "ROTARY_SNOW_BLOWER"):
                status = "AVAILABLE"
            elif r < 0.11:
                status = "IN_MAINTENANCE"
            elif r < 0.16 and eq_type in ("MOTOR_GRADER", "VARIABLE_MESSAGE_TRAILER"):
                status = "SEASONAL_RESERVE"
            else:
                status = "AVAILABLE"

            yard_loc = f"Bay {idx}" if idx <= bays else f"North Yard Pad {idx - bays}"
            if status == "DISPATCHED":
                yard_loc = f"Active Corridor ({op['primary_highway']})"
            elif status == "IN_MAINTENANCE":
                yard_loc = "Shop Lift Bay"

            prefix = {
                "HEAVY_TANDEM_PLOW": "PLW",
                "TOW_PLOW": "TOW",
                "ROTARY_SNOW_BLOWER": "BLW",
                "BRINE_TANKER_TRUCK": "BRN",
                "M101_AVALANCHE_RIG": "ART",
                "ICE_PENETRATING_RADAR_TRUCK": "ICE",
                "MOTOR_GRADER": "GRD",
                "WHEEL_LOADER": "LDR",
                "SAND_TRUCK": "SND",
                "SUPERVISOR_PICKUP": "SUP",
                "VARIABLE_MESSAGE_TRAILER": "VMS",
            }[eq_type]

            rows.append(
                {
                    "equipment_id": f"{prefix}-{oid}-{idx:02d}",
                    "state_asset_tag": f"AKDOT-{seq}",
                    "assigned_outpost_id": oid,
                    "equipment_type": eq_type,
                    "make": make,
                    "model": model,
                    "model_year": year,
                    "gvw_tons": gvw,
                    "plow_blade_width_ft": blade_ft,
                    "requires_fte_operator": fmt_bool(req_fte),
                    "required_certification": req_cert,
                    "equipment_status": status,
                    "odometer_miles": odom,
                    "fuel_level_pct": fuel,
                    "last_service_date": last_service,
                    "yard_location": yard_loc,
                }
            )
            seq += 1
    return rows


FIRST_NAMES = [
    "Liam", "Hannah", "Caleb", "Nora", "Evan", "Maya", "Owen", "Elena", "Lucas", "Tessa",
    "logan", "Kira", "Isaac", "Rachel", "Nathan", "sienna", "Wyatt", "Clara", "Eli", "Naomi",
    "Gabriel", "Lydia", "Samuel", "Audrey", "Julian", "Miriam", "Benjamin", "Sadie", "Henry", "freya",
    "Marcus", "heidi", "Trevor", "danielle", "Colin", "keiko", "joseph", "monica", "derek", "stella",
    "vincent", "paula", "shane", "natalie", "russell", "carmen", "brett", "valerie", "cody", "yvonne",
]

LAST_NAMES = [
    "Lindstrom", "Kovac", "Sorensen", "Okafor", "Peltola", "MacLeod", "Bautista", "Nystrom", "Tarkik", "Hensley",
    "Mercer", "Kallis", "Gauthier", "Ivanov", "Delgado", "Bergman", "Paniataq", "Callahan", "Reyes", "Solberg",
    "Whitaker", "Nakamura", "lund", "Sokolov", "Vargas", "zimmerman", "Olsen", "Morales", "Korsakov", "Benson",
    "fletcher", "Castillo", "Eriksson", "Paneak", "Donnelly", "Novak", "ramirez", "Halverson", "gallagher", "Park",
]

CONTRACTOR_VENDORS = {
    "OFF-ANC": "Chugach Winter Services LLC",
    "OFF-FAI": "Tanana Valley Fleet Contracting",
    "OFF-JNU": "Gastineau Marine & Road Inc.",
    "OFF-KEN": "Peninsula Heavy Civil Co.",
    "OFF-VAL": "Keystone Pass Contractors LLC",
    "OFF-NOM": "Norton Sound Logistics Corp.",
    "OFF-BET": "Tundra Trail Contractors Inc.",
    "OFF-SIT": "Baranof Road Maintenance LLC",
}


def build_drivers(outposts: list[dict[str, Any]], rng: random.Random, snap_dt: datetime) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    used_names: set[tuple[str, str]] = set()
    emp_seq = 40100

    first_pool = [n.capitalize() for n in FIRST_NAMES]
    last_pool = [n if n[0].isupper() else n.capitalize() for n in LAST_NAMES]

    def next_unique_name() -> tuple[str, str]:
        while True:
            fn = rng.choice(first_pool)
            ln = rng.choice(last_pool)
            if (fn, ln) not in used_names:
                used_names.add((fn, ln))
                return fn, ln

    drv_idx = 1
    for op in outposts:
        oid = op["outpost_id"]
        off_id = op["office_id"]
        has_avy = op["has_avalanche_zone"] == "TRUE"
        is_ice = op["is_ice_road_hub"] == "TRUE"
        has_brine = op["has_brine_maker"] == "TRUE"
        is_surge = op["current_posture"] == "STORM_SURGE"
        bays = int(op["garage_bays"])

        num_drivers = 7 if bays >= 10 else (5 if bays >= 6 else 4)

        for local_i in range(num_drivers):
            fn, ln = next_unique_name()
            # Ensure at least 2-3 STATE_FTE per station, plus contractors
            is_fte = local_i < max(2, num_drivers - 2)
            emp_type = "STATE_FTE" if is_fte else "SEASONAL_CONTRACTOR"
            vendor = "" if is_fte else CONTRACTOR_VENDORS[off_id]
            union_local = "AFSCME_LOCAL_52" if is_fte else "NONE"
            cdl_class = "CLASS_A" if (is_fte or rng.random() < 0.65) else "CLASS_B"

            certs = ["CDL_HEAVY_PLOW", "STANDARD_DRIVER"]
            if rng.random() < 0.6:
                certs.append("ROTARY_BLOWER")
            if has_brine and (local_i == 0 or rng.random() < 0.35):
                certs.append("HAZMAT_TANKER")
            if is_fte and has_avy and local_i in (0, 1):
                certs.append("AVALANCHE_ARTILLERY")
                if "ROTARY_BLOWER" not in certs:
                    certs.append("ROTARY_BLOWER")
            if is_fte and is_ice and local_i in (0, 1):
                certs.append("ICE_ROAD_INSPECTOR")
            if is_fte and rng.random() < 0.45:
                certs.append("HEAVY_GRADER")
                certs.append("YARD_LOADER")

            # Craft deliberate shift-hour and status patterns for rich SQL/agent filtering
            if oid in ("VAL-01", "FAI-03") and local_i in (0, 1):
                # Storm surge crew bottleneck: senior FTEs near 12.0h cap!
                duty_status = "AVAILABLE"
                hours_logged = 11.5 if local_i == 0 else 10.5
            elif oid in ("ANC-01", "ANC-02", "FAI-01", "FAI-02", "JNU-01") and local_i == 0:
                # Edge case: 1st FTE available but near 12.0h cap (10.5 or 11.0h), while local_i==1 is fresh!
                duty_status = "AVAILABLE"
                hours_logged = 10.5 if oid in ("ANC-01", "ANC-02") else 11.0
            elif local_i == 1:
                # Fresh, rested FTE with key certifications
                duty_status = "AVAILABLE"
                hours_logged = round(rng.choice([0.0, 2.0, 3.5, 4.0, 4.5]), 1)
            elif not is_fte and local_i == num_drivers - 1:
                # Available contractor with low hours (good for standard plow, ineligible for artillery/ice)
                duty_status = "AVAILABLE"
                hours_logged = round(rng.choice([2.0, 3.0, 4.0]), 1)
            else:
                roll = rng.random()
                if is_surge and roll < 0.35:
                    duty_status = "ON_DISPATCH"
                    hours_logged = round(rng.uniform(4.5, 8.5), 1)
                elif roll < 0.55:
                    duty_status = "MANDATORY_REST"
                    hours_logged = 12.0
                elif roll < 0.82:
                    duty_status = "OFF_DUTY"
                    hours_logged = round(rng.choice([0.0, 0.0, 6.0, 8.0]), 1)
                elif roll < 0.90:
                    duty_status = "ON_LEAVE"
                    hours_logged = 0.0
                else:
                    duty_status = "AVAILABLE"
                    hours_logged = round(rng.choice([0.0, 2.5, 5.0, 6.5]), 1)

            shift_end_offset_hrs = rng.randint(1, 22)
            last_shift_end = (
                ""
                if duty_status == "ON_DISPATCH"
                else fmt_ts(snap_dt - timedelta(hours=shift_end_offset_hrs))
            )
            hire_year = rng.randint(2009, 2024) if is_fte else 2025
            hire_month = rng.randint(1, 10) if is_fte else rng.choice([10, 11])
            hire_day = rng.randint(1, 28)

            rows.append(
                {
                    "driver_id": f"DRV-{drv_idx:03d}",
                    "employee_number": f"AK-{emp_seq}",
                    "first_name": fn,
                    "last_name": ln,
                    "employment_type": emp_type,
                    "contractor_vendor": vendor,
                    "home_outpost_id": oid,
                    "union_local": union_local,
                    "cdl_class": cdl_class,
                    "certifications": ";".join(certs),
                    "duty_status": duty_status,
                    "rolling_24h_hours": hours_logged,
                    "last_shift_end_ts": last_shift_end,
                    "radio_callsign": f"{oid.replace('-', '')}-W{local_i + 1}",
                    "hire_date": date(hire_year, hire_month, hire_day).isoformat(),
                }
            )
            drv_idx += 1
            emp_seq += 7
    return rows


def build_inventory(outposts: list[dict[str, Any]], rng: random.Random, snap_dt: datetime) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    inv_idx = 1

    # Deliberate low-stock stations for the 06:00 AM storm readiness workflow
    low_salt_stations = {"VAL-01": (38.5, 90.0), "FAI-03": (22.0, 55.0), "JNU-02": (31.0, 60.0), "VAL-03": (29.5, 65.0)}
    low_brine_stations = {"ANC-02": (3400.0, 7500.0), "VAL-01": (2800.0, 6000.0), "JNU-02": (1950.0, 4500.0)}
    low_diesel_stations = {"FAI-03": (1150.0, 2500.0), "BET-02": (920.0, 2000.0)}
    legacy_cacl2_stations = {"ANC-01", "FAI-01", "FAI-05", "KEN-01", "VAL-02"}

    for op in outposts:
        oid = op["outpost_id"]
        bays = int(op["garage_bays"])
        has_avy = op["has_avalanche_zone"] == "TRUE"
        counted_ts = fmt_ts(snap_dt - timedelta(hours=rng.randint(1, 8)))

        # 1. Solid Road Salt (NaCl)
        if oid in low_salt_stations:
            salt_qty, salt_min = low_salt_stations[oid]
            salt_cap = salt_min * 3.0
        elif oid in ("ANC-01", "FAI-01"):
            salt_min = 180.0
            salt_qty = 485.0 if oid == "ANC-01" else 540.0
            salt_cap = 800.0
        else:
            salt_min = 60.0 if bays >= 6 else 35.0
            salt_qty = round(salt_min * rng.uniform(1.35, 2.6), 1)
            salt_cap = salt_min * 3.5

        rows.append(
            {
                "inventory_id": f"INV-{inv_idx:04d}",
                "outpost_id": oid,
                "item_code": "SOLID_SALT_NACL",
                "item_name": "Approved Solid Road Salt (NaCl)",
                "item_category": "DEICING_SOLID",
                "unit_of_measure": "TONS",
                "quantity_on_hand": salt_qty,
                "storm_min_threshold": salt_min,
                "max_storage_capacity": salt_cap,
                "unit_cost_usd": 140.00,
                "access_classification": "PUBLIC_OPERATIONAL",
                "is_approved_active_use": "TRUE",
                "last_counted_ts": counted_ts,
            }
        )
        inv_idx += 1

        # 2. Approved 23% NaCl + 7% MgCl2 Liquid Brine
        if oid in low_brine_stations:
            brine_qty, brine_min = low_brine_stations[oid]
            brine_cap = brine_min * 3.0
        elif oid in ("ANC-01", "FAI-01", "VAL-02"):
            brine_min = 8000.0 if oid != "VAL-02" else 5000.0
            brine_qty = 24500.0 if oid == "ANC-01" else (28000.0 if oid == "FAI-01" else 14200.0)
            brine_cap = 35000.0 if oid != "VAL-02" else 20000.0
        else:
            brine_min = 4000.0 if bays >= 6 else 2000.0
            brine_qty = round(brine_min * rng.uniform(1.25, 2.4), -1)
            brine_cap = brine_min * 3.0

        rows.append(
            {
                "inventory_id": f"INV-{inv_idx:04d}",
                "outpost_id": oid,
                "item_code": "LIQUID_BRINE_23_7",
                "item_name": "23% NaCl + 7% MgCl2 Blended Liquid Brine",
                "item_category": "DEICING_LIQUID",
                "unit_of_measure": "GALLONS",
                "quantity_on_hand": brine_qty,
                "storm_min_threshold": brine_min,
                "max_storage_capacity": brine_cap,
                "unit_cost_usd": 2.20,
                "access_classification": "PUBLIC_OPERATIONAL",
                "is_approved_active_use": "TRUE",
                "last_counted_ts": counted_ts,
            }
        )
        inv_idx += 1

        # 3. Traction Sand / Aggregate (Realistic non-chemical stock)
        sand_min = 120.0 if bays >= 6 else 75.0
        sand_qty = round(sand_min * rng.uniform(1.4, 2.8), 1)
        rows.append(
            {
                "inventory_id": f"INV-{inv_idx:04d}",
                "outpost_id": oid,
                "item_code": "TRACTION_SAND_AGG",
                "item_name": "Screened Winter Traction Aggregate",
                "item_category": "ABRASIVE",
                "unit_of_measure": "CUBIC_YARDS",
                "quantity_on_hand": sand_qty,
                "storm_min_threshold": sand_min,
                "max_storage_capacity": sand_min * 4.0,
                "unit_cost_usd": 28.50,
                "access_classification": "PUBLIC_OPERATIONAL",
                "is_approved_active_use": "TRUE",
                "last_counted_ts": counted_ts,
            }
        )
        inv_idx += 1

        # 4. Arctic #1 Winter Diesel
        if oid in low_diesel_stations:
            dsl_qty, dsl_min = low_diesel_stations[oid]
            dsl_cap = 8000.0
        else:
            dsl_min = 3500.0 if bays >= 8 else 2000.0
            dsl_qty = round(dsl_min * rng.uniform(1.4, 2.7), -1)
            dsl_cap = dsl_min * 3.5

        rows.append(
            {
                "inventory_id": f"INV-{inv_idx:04d}",
                "outpost_id": oid,
                "item_code": "ARCTIC_DIESEL_NO1",
                "item_name": "Arctic Grade #1 Ultra-Low Sulfur Diesel",
                "item_category": "FUEL",
                "unit_of_measure": "GALLONS",
                "quantity_on_hand": dsl_qty,
                "storm_min_threshold": dsl_min,
                "max_storage_capacity": dsl_cap,
                "unit_cost_usd": 4.35,
                "access_classification": "INTERNAL_ONLY",
                "is_approved_active_use": "TRUE",
                "last_counted_ts": counted_ts,
            }
        )
        inv_idx += 1

        # 5. Carbide Plow Cutting Edges
        blade_min = 10.0 if bays >= 8 else 5.0
        blade_qty = float(rng.randint(int(blade_min + 2), int(blade_min * 3)))
        rows.append(
            {
                "inventory_id": f"INV-{inv_idx:04d}",
                "outpost_id": oid,
                "item_code": "CARBIDE_PLOW_EDGES",
                "item_name": "Tungsten Carbide Snowplow Cutting Edge Set",
                "item_category": "PARTS",
                "unit_of_measure": "SETS",
                "quantity_on_hand": blade_qty,
                "storm_min_threshold": blade_min,
                "max_storage_capacity": blade_min * 4.0,
                "unit_cost_usd": 490.00,
                "access_classification": "INTERNAL_ONLY",
                "is_approved_active_use": "TRUE",
                "last_counted_ts": counted_ts,
            }
        )
        inv_idx += 1

        # 6. CUI Restricted M101 105mm Howitzer Shells at Avalanche Stations
        if has_avy:
            shell_counts = {
                "ANC-02": (112.0, 40.0),
                "VAL-01": (138.0, 50.0),
                "JNU-01": (84.0, 30.0),
                "FAI-03": (58.0, 25.0),
            }
            sh_qty, sh_min = shell_counts.get(oid, (float(rng.randint(28, 72)), 20.0))
            rows.append(
                {
                    "inventory_id": f"INV-{inv_idx:04d}",
                    "outpost_id": oid,
                    "item_code": "M101_105MM_HOWITZER_SHELL",
                    "item_name": "105mm M101 Avalanche Mitigation Munition",
                    "item_category": "AVALANCHE_ORDNANCE",
                    "unit_of_measure": "ROUNDS",
                    "quantity_on_hand": sh_qty,
                    "storm_min_threshold": sh_min,
                    "max_storage_capacity": 200.0,
                    "unit_cost_usd": 650.00,
                    "access_classification": "CUI_RESTRICTED",
                    "is_approved_active_use": "TRUE",
                    "last_counted_ts": counted_ts,
                }
            )
            inv_idx += 1

        # 7. Quarantined Legacy 2022 35% CaCl2 stock sitting awaiting hazmat disposal
        if oid in legacy_cacl2_stations:
            rows.append(
                {
                    "inventory_id": f"INV-{inv_idx:04d}",
                    "outpost_id": oid,
                    "item_code": "LEGACY_CACL2_35PCT",
                    "item_name": "Quarantined 2022 35% Calcium Chloride Solution (Do Not Apply)",
                    "item_category": "DEICING_LIQUID",
                    "unit_of_measure": "GALLONS",
                    "quantity_on_hand": float(rng.choice([1800, 2400, 3100, 4200])),
                    "storm_min_threshold": 0.0,
                    "max_storage_capacity": 5000.0,
                    "unit_cost_usd": 1.50,
                    "access_classification": "INTERNAL_ONLY",
                    "is_approved_active_use": "FALSE",
                    "last_counted_ts": counted_ts,
                }
            )
            inv_idx += 1

    return rows


def build_storm_events(snap_dt: datetime, rng: random.Random) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []

    historical_templates = [
        ("Early November Brooks Range Squall", "OFF-FAI", 2, 72, 20, 1.4, 38, -22, False, "T. Ostergaard"),
        ("Turnagain Arm Freezing Rain Event", "OFF-ANC", 3, 68, 28, 1.8, 52, 24, False, "K. Halvorsen"),
        ("Thompson Pass November Gale", "OFF-VAL", 4, 63, 36, 2.7, 68, 12, True, "C. Bruckner"),
        ("Juneau Thane Wet Slide Storm", "OFF-JNU", 3, 59, 24, 2.1, 49, 29, False, "L. Chilkat"),
        ("Kenai Sterling Ice Fog & Glaze", "OFF-KEN", 2, 55, 18, 0.9, 31, 14, False, "G. Nikiski"),
        ("Norton Sound Coastal Blowing Snow", "OFF-NOM", 3, 51, 30, 1.6, 58, -11, False, "G. Kakaruk"),
        ("Thanksgiving Interior Cold Snap & Snow", "OFF-FAI", 3, 48, 42, 1.9, 35, -34, False, "T. Ostergaard"),
        ("Sitka North Pacific Atmospheric River", "OFF-SIT", 2, 45, 22, 1.2, 54, 31, False, "C. Solovyov"),
        ("Early December Chugach Blizzard", "OFF-ANC", 4, 41, 48, 3.1, 74, 8, True, "K. Halvorsen"),
        ("Kuskokwim Freeze-Up Overflow Storm", "OFF-BET", 3, 38, 32, 1.5, 44, -8, False, "W. Ayakan"),
        ("Haines Chilkat Heavy Snowfall", "OFF-JNU", 4, 35, 40, 2.8, 55, 19, True, "L. Chilkat"),
        ("Broad Pass & Cantwell Drift Event", "OFF-FAI", 3, 32, 26, 2.0, 51, -16, False, "T. Ostergaard"),
        ("Cooper Landing Snow Squall", "OFF-KEN", 2, 29, 16, 1.3, 36, 18, False, "G. Nikiski"),
        ("Mid-December Keystone Canyon Whiteout", "OFF-VAL", 5, 26, 54, 3.8, 82, 4, True, "C. Bruckner"),
        ("Nome-Teller Ground Blizzard", "OFF-NOM", 4, 23, 38, 2.2, 69, -19, True, "G. Kakaruk"),
        ("Mat-Su Hatcher Pass Windstorm", "OFF-ANC", 3, 20, 24, 1.7, 64, 11, False, "K. Halvorsen"),
        ("Solstice Dalton Arctic Plume", "OFF-FAI", 4, 17, 46, 2.5, 61, -41, True, "T. Ostergaard"),
        ("Kodiak Anton Larsen Wet Blizzard", "OFF-SIT", 3, 14, 28, 2.0, 59, 27, False, "C. Solovyov"),
        ("New Year Southcentral Snowband", "OFF-ANC", 3, 11, 30, 1.9, 43, 15, False, "K. Halvorsen"),
        ("Isabel Pass & Paxson Drift Cycle", "OFF-VAL", 3, 8, 26, 1.8, 48, -9, False, "C. Bruckner"),
        ("Early January Yukon Valley Ice Fog", "OFF-BET", 2, 6, 20, 0.8, 28, -24, False, "W. Ayakan"),
        ("Southeast Panhandle Freezing Spray", "OFF-JNU", 3, 4, 24, 1.7, 50, 22, False, "L. Chilkat"),
    ]

    for idx, tpl in enumerate(historical_templates, start=1):
        name, off_id, tier, days_ago, dur_h, snow_rate, gust, min_t, fema, ic = tpl
        st = snap_dt - timedelta(days=days_ago, hours=rng.randint(2, 14))
        et = st + timedelta(hours=dur_h)
        status = "RECOVERY" if days_ago <= 18 and fema else "CLOSED"
        rows.append(
            {
                "storm_event_id": f"STM-2026-{idx:03d}",
                "event_name": name,
                "primary_office_id": off_id,
                "severity_tier": tier,
                "start_ts": fmt_ts(st),
                "end_ts": fmt_ts(et),
                "status": status,
                "peak_snowfall_rate_in_hr": snow_rate,
                "peak_wind_gust_mph": gust,
                "min_temp_f": min_t,
                "fema_cat_b_eligible": fmt_bool(fema),
                "incident_commander": ic,
                "summary_notes": f"Completed regional winter response across {off_id} corridors.",
            }
        )

    # 4 Currently ACTIVE storms as of snapshot time (06:00 AKST)
    active_storms = [
        (
            "STM-2026-023",
            "Chugach & Turnagain Pass Severe Blizzard",
            "OFF-ANC",
            4,
            snap_dt - timedelta(hours=16),
            2.9,
            67,
            14,
            True,
            "H. Miller",
            "Active whiteout and wind-loading on Seward Hwy MP 68-95; intermittent avalanche holds.",
        ),
        (
            "STM-2026-024",
            "Thompson Pass Extreme Coastal Whiteout",
            "OFF-VAL",
            5,
            snap_dt - timedelta(hours=20),
            3.6,
            79,
            9,
            True,
            "C. Bruckner",
            "Heavy snowfall exceeding 3 in/hr on Richardson Hwy MP 18-40; continuous rotary blower & artillery operations.",
        ),
        (
            "STM-2026-025",
            "Dalton Highway & Atigun Arctic Gale",
            "OFF-FAI",
            4,
            snap_dt - timedelta(hours=14),
            2.4,
            63,
            -5,
            True,
            "T. Ostergaard",
            "Severe blowing snow at Atigun Pass combined with unseasonable mid-corridor warming near Yukon Crossing.",
        ),
        (
            "STM-2026-026",
            "Juneau Thane & Chilkat Heavy Wet Snow",
            "OFF-JNU",
            4,
            snap_dt - timedelta(hours=11),
            2.3,
            52,
            28,
            True,
            "L. Chilkat",
            "Rapid wet-slab loading along Thane Rd avalanche paths and Haines Hwy border corridor.",
        ),
    ]

    for ast in active_storms:
        rows.append(
            {
                "storm_event_id": ast[0],
                "event_name": ast[1],
                "primary_office_id": ast[2],
                "severity_tier": ast[3],
                "start_ts": fmt_ts(ast[4]),
                "end_ts": "",
                "status": "ACTIVE",
                "peak_snowfall_rate_in_hr": ast[5],
                "peak_wind_gust_mph": ast[6],
                "min_temp_f": ast[7],
                "fema_cat_b_eligible": fmt_bool(ast[8]),
                "incident_commander": ast[9],
                "summary_notes": ast[10],
            }
        )

    return rows


def build_dispatch_history(
    outposts: list[dict[str, Any]],
    equipment: list[dict[str, Any]],
    drivers: list[dict[str, Any]],
    storms: list[dict[str, Any]],
    snap_dt: datetime,
    rng: random.Random,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    op_by_id = {o["outpost_id"]: o for o in outposts}
    op_by_office: dict[str, list[dict[str, Any]]] = {}
    for o in outposts:
        op_by_office.setdefault(o["office_id"], []).append(o)

    eq_by_op: dict[str, list[dict[str, Any]]] = {}
    for e in equipment:
        if e["equipment_type"] not in ("SUPERVISOR_PICKUP", "VARIABLE_MESSAGE_TRAILER", "WHEEL_LOADER"):
            eq_by_op.setdefault(e["assigned_outpost_id"], []).append(e)

    drv_by_op: dict[str, list[dict[str, Any]]] = {}
    for d in drivers:
        drv_by_op.setdefault(d["home_outpost_id"], []).append(d)

    dsp_idx = 1

    # 1. Historical dispatches across closed/recovery storms (~225 rows)
    closed_storms = [s for s in storms if s["status"] != "ACTIVE"]
    for st in closed_storms:
        off_id = st["primary_office_id"]
        st_start = datetime.strptime(st["start_ts"][:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=AKST)
        is_severe = int(st["severity_tier"]) >= 4
        n_runs = rng.randint(11, 14) if is_severe else rng.randint(8, 11)

        for _ in range(n_runs):
            op = rng.choice(op_by_office[off_id])
            oid = op["outpost_id"]
            eq_candidates = eq_by_op.get(oid, [])
            drv_candidates = drv_by_op.get(oid, [])
            if not eq_candidates or not drv_candidates:
                continue

            eq = rng.choice(eq_candidates)
            eq_type = eq["equipment_type"]
            req_cert = eq["required_certification"]
            orig_pool = (
                [d for d in drv_candidates if d["employment_type"] == "STATE_FTE"]
                if eq["requires_fte_operator"] == "TRUE"
                else drv_candidates
            )
            pick_i = rng.randrange(len(orig_pool or drv_candidates))
            valid_drvs = [d for d in (orig_pool or drv_candidates) if req_cert in d["certifications"].split(";")]
            if not valid_drvs:
                continue
            drv = valid_drvs[pick_i % len(valid_drvs)]

            mp_start = float(op["milepost_start"])
            mp_end = float(op["milepost_end"])
            span = max(8.0, round(rng.uniform(0.35, 0.85) * (mp_end - mp_start), 1))
            mp_from = round(mp_start + rng.uniform(0.0, max(0.0, (mp_end - mp_start) - span)), 1)
            mp_to = round(min(mp_end, mp_from + span), 1)
            lane_miles = round(max(10.0, (mp_to - mp_from) * 2.0), 1)

            dur = round(rng.choice([3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 7.5, 8.0]), 1)
            disp_start = st_start + timedelta(hours=rng.uniform(0.5, 18.0))
            disp_end = disp_start + timedelta(hours=dur)

            salt_tons = 0.0
            brine_gal = 0
            sand_yds = 0.0
            shells = 0

            if eq_type in ("HEAVY_TANDEM_PLOW", "TOW_PLOW"):
                mission = "PLOW_AND_DEICE"
                rate_lbs = 400.0 if is_severe else 250.0
                salt_tons = round((lane_miles * rate_lbs) / 2000.0, 2)
                brine_gal = int(round(lane_miles * (75 if is_severe else 45)))
            elif eq_type == "BRINE_TANKER_TRUCK":
                mission = "BRINE_PRETREATMENT"
                brine_gal = int(round(lane_miles * (75 if is_severe else 45)))
            elif eq_type == "ROTARY_SNOW_BLOWER":
                mission = "DRIFT_BLOWER_CLEARING"
            elif eq_type == "M101_AVALANCHE_RIG":
                mission = "AVALANCHE_ARTILLERY_CONTROL"
                shells = rng.randint(4, 14)
                lane_miles = 0.0
            elif eq_type == "ICE_PENETRATING_RADAR_TRUCK":
                mission = "ICE_ROAD_GPR_SURVEY"
            else:
                mission = "TRACTION_SANDING"
                sand_yds = round(lane_miles * 0.45, 1)

            rows.append(
                {
                    "dispatch_id": f"DSP-{dsp_idx:04d}",
                    "storm_event_id": st["storm_event_id"],
                    "outpost_id": oid,
                    "equipment_id": eq["equipment_id"],
                    "driver_id": drv["driver_id"],
                    "mission_type": mission,
                    "highway_corridor": op["primary_highway"],
                    "milepost_from": mp_from,
                    "milepost_to": mp_to,
                    "lane_miles_treated": lane_miles,
                    "dispatched_ts": fmt_ts(disp_start),
                    "completed_ts": fmt_ts(disp_end),
                    "duration_hours": dur,
                    "dispatch_status": "COMPLETED",
                    "salt_tons_applied": salt_tons,
                    "brine_gallons_applied": brine_gal,
                    "sand_yards_applied": sand_yds,
                    "howitzer_shells_fired": shells,
                    "field_notes": f"{mission.replace('_', ' ').title()} completed on {op['primary_highway']} MP {mp_from}-{mp_to}.",
                }
            )
            dsp_idx += 1

    # 2. Overnight & currently active storm dispatches (last 16 hours up to 06:00 AKST, ~40 rows)
    active_map = {
        "ANC-02": "STM-2026-023",
        "ANC-01": "STM-2026-023",
        "ANC-03": "STM-2026-023",
        "VAL-01": "STM-2026-024",
        "VAL-02": "STM-2026-024",
        "VAL-03": "STM-2026-024",
        "FAI-02": "STM-2026-025",
        "FAI-03": "STM-2026-025",
        "FAI-01": "STM-2026-025",
        "JNU-01": "STM-2026-026",
        "JNU-02": "STM-2026-026",
    }

    # Pair ON_DISPATCH drivers 1-to-1 with spare AVAILABLE equipment at active storm stations
    # so equipment.equipment_status, drivers.duty_status, and IN_PROGRESS dispatches match strictly.
    type_counts: dict[tuple[str, str], int] = {}
    for e in equipment:
        key = (e["assigned_outpost_id"], e["equipment_type"])
        type_counts[key] = type_counts.get(key, 0) + 1

    active_assignments_by_op: dict[str, list[tuple[dict[str, Any], dict[str, Any]]]] = {}
    seen_first_of_type: set[tuple[str, str]] = set()
    spare_eq_by_op: dict[str, list[dict[str, Any]]] = {}
    for e in equipment:
        if e["equipment_status"] != "AVAILABLE":
            continue
        if e["equipment_type"] in ("SUPERVISOR_PICKUP", "VARIABLE_MESSAGE_TRAILER", "WHEEL_LOADER"):
            continue
        key = (e["assigned_outpost_id"], e["equipment_type"])
        if key not in seen_first_of_type and type_counts[key] > 1:
            seen_first_of_type.add(key)
            continue
        spare_eq_by_op.setdefault(e["assigned_outpost_id"], []).append(e)

    for d in drivers:
        if d["duty_status"] != "ON_DISPATCH":
            continue
        oid = d["home_outpost_id"]
        d_certs = set(d["certifications"].split(";"))
        spares = spare_eq_by_op.get(oid, [])
        matched_eq = next(
            (
                e
                for e in spares
                if e["required_certification"] in d_certs
                and (e["requires_fte_operator"] != "TRUE" or d["employment_type"] == "STATE_FTE")
            ),
            None,
        )
        if matched_eq is not None and oid in active_map:
            spares.remove(matched_eq)
            matched_eq["equipment_status"] = "DISPATCHED"
            matched_eq["yard_location"] = f"Active Corridor ({op_by_id[oid]['primary_highway']})"
            active_assignments_by_op.setdefault(oid, []).append((matched_eq, d))
        else:
            d["duty_status"] = "OFF_DUTY"
            d["last_shift_end_ts"] = fmt_ts(snap_dt - timedelta(hours=10))

    for oid, stm_id in active_map.items():
        op = op_by_id[oid]
        eq_list = eq_by_op.get(oid, [])
        drv_list = drv_by_op.get(oid, [])
        if not eq_list or not drv_list:
            continue

        in_prog_pairs = list(active_assignments_by_op.get(oid, []))
        n_overnight = max(rng.randint(3, 4), len(in_prog_pairs))

        for k in range(n_overnight):
            if k < len(in_prog_pairs):
                eq, drv = in_prog_pairs[k]
                eq_type = eq["equipment_type"]
                is_in_prog = True
                _ = rng.choice([3.5, 4.0, 5.0, 5.5])  # preserve RNG cadence
                dur = 3.0 if float(drv["rolling_24h_hours"]) > 8.5 else 3.5
            else:
                eq = eq_list[k % len(eq_list)]
                eq_type = eq["equipment_type"]
                req_cert = eq["required_certification"]
                cand = [
                    d
                    for d in drv_list
                    if req_cert in d["certifications"].split(";")
                    and (eq["requires_fte_operator"] != "TRUE" or d["employment_type"] == "STATE_FTE")
                ]
                drv = cand[k % len(cand)]
                is_in_prog = False
                dur = round(rng.choice([3.5, 4.0, 5.0, 5.5]), 1)

            hours_ago = rng.uniform(5.5, 14.0)
            if is_in_prog:
                disp_start = snap_dt - timedelta(hours=2.0)
                disp_end_str = ""
                status = "IN_PROGRESS"
            else:
                disp_start = snap_dt - timedelta(hours=hours_ago)
                disp_end_str = fmt_ts(disp_start + timedelta(hours=dur))
                status = "COMPLETED"

            mp_from = float(op["milepost_start"])
            mp_to = float(op["milepost_end"])
            lane_miles = round(min(44.0, max(16.0, (mp_to - mp_from) * 1.2)), 1)

            salt_tons = 0.0
            brine_gal = 0
            shells = 0
            if eq_type in ("HEAVY_TANDEM_PLOW", "TOW_PLOW"):
                mission = "PLOW_AND_DEICE"
                salt_tons = round((lane_miles * 400.0) / 2000.0, 2)
                brine_gal = int(round(lane_miles * 75))
            elif eq_type == "ROTARY_SNOW_BLOWER":
                mission = "DRIFT_BLOWER_CLEARING"
            elif eq_type == "M101_AVALANCHE_RIG":
                mission = "AVALANCHE_ARTILLERY_CONTROL"
                shells = rng.randint(6, 12)
                lane_miles = 0.0
            elif eq_type == "ICE_PENETRATING_RADAR_TRUCK":
                mission = "ICE_ROAD_GPR_SURVEY"
            else:
                mission = "BRINE_PRETREATMENT"
                brine_gal = int(round(lane_miles * 75))

            rows.append(
                {
                    "dispatch_id": f"DSP-{dsp_idx:04d}",
                    "storm_event_id": stm_id,
                    "outpost_id": oid,
                    "equipment_id": eq["equipment_id"],
                    "driver_id": drv["driver_id"],
                    "mission_type": mission,
                    "highway_corridor": op["primary_highway"],
                    "milepost_from": mp_from,
                    "milepost_to": mp_to,
                    "lane_miles_treated": lane_miles,
                    "dispatched_ts": fmt_ts(disp_start),
                    "completed_ts": disp_end_str,
                    "duration_hours": dur,
                    "dispatch_status": status,
                    "salt_tons_applied": salt_tons,
                    "brine_gallons_applied": brine_gal,
                    "sand_yards_applied": 0.0,
                    "howitzer_shells_fired": shells,
                    "field_notes": f"Overnight storm surge response out of {op['outpost_name']}.",
                }
            )
            dsp_idx += 1

    return rows


def build_field_observations(
    outposts: list[dict[str, Any]],
    drivers: list[dict[str, Any]],
    snap_dt: datetime,
    rng: random.Random,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    drv_by_op: dict[str, list[dict[str, Any]]] = {}
    for d in drivers:
        if d["employment_type"] == "STATE_FTE":
            drv_by_op.setdefault(d["home_outpost_id"], []).append(d)

    obs_idx = 1

    # Key recent overnight observations (ice-road core drills & mountain pass snowpack pits)
    curated = [
        (
            "FAI-02",
            snap_dt - timedelta(hours=2, minutes=15),
            "ICE_ROAD_CORE_DRILL",
            "Yukon River Dalton Crossing MP 56",
            65.8764,
            -149.7186,
            14.0,
            "WHITE_ICE",
            -5.0,
            "MODERATE_WARMING",
            "NONE",
            "NONE",
            2.5,
            "Core drill across center channel shows 14.0 in opaque white snow-ice; 72h temps climbed from -18F to -5F. Heavy 42-ton fuel convoy staging at south bank awaiting engineering clearance.",
        ),
        (
            "BET-01",
            snap_dt - timedelta(hours=3, minutes=40),
            "ICE_ROAD_CORE_DRILL",
            "Kuskokwim Ice Highway Napakiak Reach",
            60.6981,
            -161.9542,
            24.5,
            "BLUE_ICE",
            -19.0,
            "STABLE_COLD",
            "NONE",
            "NONE",
            0.5,
            "Clear high-density blue river ice averaging 24.5 in across three auger holes; continuous sub-zero cold below -15F all week.",
        ),
        (
            "BET-02",
            snap_dt - timedelta(hours=4, minutes=10),
            "ICE_ROAD_CORE_DRILL",
            "Aniak Upriver Kalskag Ice Portage",
            61.5410,
            -160.3150,
            15.5,
            "WHITE_ICE",
            23.0,
            "THERMAL_THAW",
            "NONE",
            "NONE",
            1.0,
            "Surface overflow refreeze formed porous white ice; warm Chinook wind pushed ambient temp to +23F with minor hairline cracking near shore.",
        ),
        (
            "NOM-01",
            snap_dt - timedelta(hours=5, minutes=0),
            "ICE_ROAD_CORE_DRILL",
            "Cape Nome Nearshore Sea-Ice Detour",
            64.4428,
            -165.0056,
            21.0,
            "BLUE_ICE",
            -7.0,
            "MODERATE_WARMING",
            "NONE",
            "NONE",
            3.0,
            "Grounded shorefast blue ice measured 21.0 in; moderate warming trend (-7F) ahead of Norton Sound low.",
        ),
        (
            "VAL-01",
            snap_dt - timedelta(hours=1, minutes=30),
            "AVALANCHE_SNOWPACK_TEST",
            "Thompson Pass MP 27.4 Schoolbus Slide Path",
            61.1342,
            -145.7190,
            0.0,
            "NONE",
            11.0,
            "MODERATE_WARMING",
            "VERY_POOR_SHOOTING_CRACKS",
            "EXTREME_CROSS_LOADING",
            31.0,
            "31 in storm snow in 24h with 65-79 mph SE gusts; natural D3 slab releases observed in adjacent gullies and widespread whumpfing.",
        ),
        (
            "ANC-02",
            snap_dt - timedelta(hours=1, minutes=50),
            "AVALANCHE_SNOWPACK_TEST",
            "Turnagain Pass MP 69.2 Seattle Ridge",
            60.8350,
            -149.1850,
            0.0,
            "NONE",
            17.0,
            "MODERATE_WARMING",
            "POOR_EASY_SHEAR",
            "HEAVY_LEEWARD_SLABS",
            19.5,
            "ECTP8 planar sudden collapse on buried surface hoar 65 cm down; active leeward wind-slab loading above Seward Hwy lanes.",
        ),
        (
            "JNU-01",
            snap_dt - timedelta(hours=2, minutes=45),
            "AVALANCHE_SNOWPACK_TEST",
            "Thane Road Snowslide Creek Starting Zone",
            58.2731,
            -134.3689,
            0.0,
            "NONE",
            29.5,
            "THERMAL_THAW",
            "POOR_WET_SLAB",
            "MODERATE_WIND_TRANSPORT",
            15.0,
            "Dense maritime snow transitioning to rain-on-snow near sea level; rising freezing level rapidly destabilizing steep coastal chutes above Thane Rd.",
        ),
        (
            "FAI-03",
            snap_dt - timedelta(hours=3, minutes=10),
            "AVALANCHE_SNOWPACK_TEST",
            "Atigun Pass North Chute MP 244.5",
            68.1294,
            -149.4764,
            0.0,
            "NONE",
            -4.0,
            "MODERATE_WARMING",
            "POOR_WIND_SLAB",
            "HEAVY_LEEWARD_SLABS",
            14.0,
            "Hard reactive wind slabs 40-80 cm thick formed over basal depth hoar by 60 mph north gusts across Dalton Hwy summit.",
        ),
        (
            "KEN-02",
            snap_dt - timedelta(hours=6, minutes=20),
            "AVALANCHE_SNOWPACK_TEST",
            "Moose Pass Johnson Summit Ridge",
            60.5311,
            -149.4211,
            0.0,
            "NONE",
            19.0,
            "MODERATE_WARMING",
            "FAIR_ISOLATED_SLABS",
            "MODERATE_WIND_TRANSPORT",
            7.5,
            "ECTN19 moderate shear on storm interface; isolated stubborn wind pockets on steep lee features above treeline.",
        ),
        (
            "ANC-03",
            snap_dt - timedelta(hours=7, minutes=0),
            "AVALANCHE_SNOWPACK_TEST",
            "Hatcher Pass Mile 14 Archangel Rd",
            61.7764,
            -149.2519,
            0.0,
            "NONE",
            14.0,
            "STABLE_COLD",
            "GOOD_BONDED",
            "LIGHT_DRIFTING",
            3.0,
            "Well-bonded mid-winter pack with minor localized wind drifting along ridgelines.",
        ),
    ]

    for c in curated:
        oid = c[0]
        obs_drv = drv_by_op[oid][0]["driver_id"]
        rows.append(
            {
                "observation_id": f"OBS-{obs_idx:04d}",
                "outpost_id": oid,
                "observed_ts": fmt_ts(c[1]),
                "observer_driver_id": obs_drv,
                "observation_type": c[2],
                "location_name": c[3],
                "latitude": c[4],
                "longitude": c[5],
                "ice_thickness_in": c[6] if c[6] > 0 else "",
                "ice_quality_type": c[7],
                "temp_ambient_f": c[8],
                "temp_72h_regime": c[9],
                "snowpack_instability": c[10],
                "wind_loading": c[11],
                "new_snow_24h_in": c[12],
                "observer_notes": c[13],
            }
        )
        obs_idx += 1

    # Historical & routine field observations across stations (~58 more rows)
    for _ in range(58):
        op = rng.choice(outposts)
        oid = op["outpost_id"]
        obs_drv = rng.choice(drv_by_op[oid])["driver_id"]
        obs_dt = snap_dt - timedelta(days=rng.randint(1, 60), hours=rng.randint(0, 23))

        if op["is_ice_road_hub"] == "TRUE" and rng.random() < 0.65:
            obs_type = "ICE_ROAD_CORE_DRILL"
            ice_drvs = [d for d in drv_by_op[oid] if "ICE_ROAD_INSPECTOR" in d["certifications"].split(";")]
            if ice_drvs:
                obs_drv = ice_drvs[0]["driver_id"]
            ice_in = round(rng.uniform(11.0, 32.0) * 2.0) / 2.0
            ice_q = rng.choice(["BLUE_ICE", "BLUE_ICE", "WHITE_ICE"])
            temp_f = round(rng.uniform(-32.0, 22.0), 1)
            regime = "STABLE_COLD" if temp_f < -10 else ("MODERATE_WARMING" if temp_f <= 20 else "THERMAL_THAW")
            sp_inst = "NONE"
            wind_ld = "NONE"
            new_sn = round(rng.uniform(0.0, 4.0), 1)
            note = f"Scheduled ice-road auger profile near {op['nearest_community']} ({ice_in} in {ice_q})."
        elif op["has_avalanche_zone"] == "TRUE" and rng.random() < 0.65:
            obs_type = "AVALANCHE_SNOWPACK_TEST"
            ice_in = ""
            ice_q = "NONE"
            temp_f = round(rng.uniform(-12.0, 30.0), 1)
            regime = "STABLE_COLD" if temp_f < -10 else ("MODERATE_WARMING" if temp_f <= 20 else "THERMAL_THAW")
            sp_inst = rng.choice(["GOOD_BONDED", "FAIR_ISOLATED_SLABS", "POOR_EASY_SHEAR", "POOR_WIND_SLAB"])
            wind_ld = rng.choice(["LIGHT_DRIFTING", "MODERATE_WIND_TRANSPORT", "HEAVY_LEEWARD_SLABS"])
            new_sn = round(rng.uniform(1.0, 22.0), 1)
            note = f"Routine crown/pit stability check along {op['primary_highway']} avalanche corridor."
        else:
            obs_type = "HIGHWAY_SURFACE_CHECK"
            ice_in = ""
            ice_q = "NONE"
            temp_f = round(rng.uniform(-28.0, 31.0), 1)
            regime = "STABLE_COLD" if temp_f < -10 else ("MODERATE_WARMING" if temp_f <= 20 else "THERMAL_THAW")
            sp_inst = "NONE"
            wind_ld = rng.choice(["NONE", "LIGHT_DRIFTING", "MODERATE_WIND_TRANSPORT"])
            new_sn = round(rng.uniform(0.0, 9.0), 1)
            note = f"Pavement grip, frost heave, and visibility patrol on {op['primary_highway']}."

        rows.append(
            {
                "observation_id": f"OBS-{obs_idx:04d}",
                "outpost_id": oid,
                "observed_ts": fmt_ts(obs_dt),
                "observer_driver_id": obs_drv,
                "observation_type": obs_type,
                "location_name": f"{op['primary_highway']} Patrol Sector ({op['nearest_community']})",
                "latitude": round(float(op["latitude"]) + rng.uniform(-0.04, 0.04), 4),
                "longitude": round(float(op["longitude"]) + rng.uniform(-0.04, 0.04), 4),
                "ice_thickness_in": ice_in,
                "ice_quality_type": ice_q,
                "temp_ambient_f": temp_f,
                "temp_72h_regime": regime,
                "snowpack_instability": sp_inst,
                "wind_loading": wind_ld,
                "new_snow_24h_in": new_sn,
                "observer_notes": note,
            }
        )
        obs_idx += 1

    return rows


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate or refresh the 8 BigQuery seed CSV tables for the ADS dataset."
    )
    parser.add_argument(
        "--snapshot-date",
        default=DEFAULT_SNAPSHOT_DATE,
        help=f"Reference YYYY-MM-DD date for the 06:00 AKST snapshot (default: {DEFAULT_SNAPSHOT_DATE}).",
    )
    parser.add_argument(
        "--today",
        action="store_true",
        help="Use today's calendar date at 06:00 AKST instead of --snapshot-date.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help=f"Random seed for reproducible generation (default: {DEFAULT_SEED}).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Directory where CSV files will be written (defaults to this script's folder).",
    )
    args = parser.parse_args()

    snap_day = datetime.now(tz=AKST).date() if args.today else date.fromisoformat(args.snapshot_date)
    snap_dt = datetime.combine(snap_day, time(6, 0, 0), tzinfo=AKST)
    rng = random.Random(args.seed)
    out_dir: Path = args.output_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    offices = build_offices()
    outposts = build_outposts()
    equipment = build_equipment(outposts, rng, snap_day)
    drivers = build_drivers(outposts, rng, snap_dt)
    inventory = build_inventory(outposts, rng, snap_dt)
    storms = build_storm_events(snap_dt, rng)
    dispatches = build_dispatch_history(outposts, equipment, drivers, storms, snap_dt, rng)
    observations = build_field_observations(outposts, drivers, snap_dt, rng)

    tables = [
        ("offices.csv", offices),
        ("outposts.csv", outposts),
        ("equipment.csv", equipment),
        ("drivers.csv", drivers),
        ("outpost_inventory.csv", inventory),
        ("storm_events.csv", storms),
        ("dispatch_history.csv", dispatches),
        ("field_observations.csv", observations),
    ]

    total_rows = 0
    print(f"Generating ADS seed data (snapshot={fmt_ts(snap_dt)}, seed={args.seed}):")
    for fname, data in tables:
        count = write_csv(out_dir, fname, list(data[0].keys()), data)
        total_rows += count
        print(f"  - {fname:<24} {count:>4} rows")
    print(f"Done. Wrote {total_rows} total rows across {len(tables)} CSV files in {out_dir}")


if __name__ == "__main__":
    main()
