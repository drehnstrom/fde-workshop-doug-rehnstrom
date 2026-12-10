"""FastMCP server for NWS Weather/Alerts and OSRM Highway Routing (no API keys required)."""

import math
import httpx
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

mcp_geo = FastMCP(
    "ADS-Weather-Routing",
    stateless_http=True,
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
)

NWS_HEADERS = {
    "User-Agent": "ADS-Winter-Operations/1.0 (ads-ops@alaska.gov)",
    "Accept": "application/geo+json",
}


@mcp_geo.tool()
async def get_pass_weather_forecast(latitude: float, longitude: float) -> dict:
    """Fetch the National Weather Service (api.weather.gov) forecast for Alaska pass/depot coordinates."""
    async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
        pt_resp = await client.get(
            f"https://api.weather.gov/points/{latitude:.4f},{longitude:.4f}",
            headers=NWS_HEADERS,
        )
        pt_resp.raise_for_status()
        props = pt_resp.json()["properties"]
        forecast_url = props["forecast"]
        fc_resp = await client.get(forecast_url, headers=NWS_HEADERS)
        fc_resp.raise_for_status()
        periods = fc_resp.json()["properties"]["periods"][:4]
        return {
            "location": props.get("relativeLocation", {}).get("properties", {}),
            "forecast_periods": [
                {
                    "name": p.get("name"),
                    "temperature": f"{p.get('temperature')} {p.get('temperatureUnit')}",
                    "wind": f"{p.get('windSpeed')} {p.get('windDirection')}",
                    "short_forecast": p.get("shortForecast"),
                    "detailed_forecast": p.get("detailedForecast"),
                }
                for p in periods
            ],
        }


@mcp_geo.tool()
async def get_active_weather_alerts(latitude: float, longitude: float) -> dict:
    """Fetch active National Weather Service winter storm/blizzard alerts for Alaska coordinates."""
    async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
        resp = await client.get(
            f"https://api.weather.gov/alerts/active?point={latitude:.4f},{longitude:.4f}",
            headers=NWS_HEADERS,
        )
        resp.raise_for_status()
        features = resp.json().get("features", [])
        return {
            "alert_count": len(features),
            "alerts": [
                {
                    "event": f["properties"].get("event"),
                    "severity": f["properties"].get("severity"),
                    "headline": f["properties"].get("headline"),
                    "ends": f["properties"].get("ends"),
                    "area_desc": f["properties"].get("areaDesc"),
                }
                for f in features[:5]
            ],
        }


def _haversine_miles(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r_miles = 3958.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r_miles * math.asin(math.sqrt(a))


@mcp_geo.tool()
async def get_driving_route(
    origin_lat: float,
    origin_lon: float,
    dest_lat: float,
    dest_lon: float,
) -> dict:
    """Calculate highway driving distance, estimated travel time (ETA), and route steps via OSRM (with Haversine fallback)."""
    url = (
        f"https://router.project-osrm.org/route/v1/driving/"
        f"{origin_lon:.5f},{origin_lat:.5f};{dest_lon:.5f},{dest_lat:.5f}"
        f"?overview=false&steps=true"
    )
    try:
        async with httpx.AsyncClient(timeout=12.0) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            data = resp.json()
        if data.get("code") == "Ok" and data.get("routes"):
            route = data["routes"][0]
            dist_miles = round(route["distance"] / 1609.344, 2)
            dur_hours = round(route["duration"] / 3600.0, 2)
            steps = []
            for leg in route.get("legs", []):
                for st in leg.get("steps", [])[:10]:
                    name = st.get("name") or "unnamed highway"
                    maneuver = st.get("maneuver", {}).get("type", "continue")
                    steps.append(f"{maneuver} onto {name} ({round(st.get('distance', 0)/1609.344, 1)} mi)")
            return {
                "source": "OSRM",
                "distance_miles": dist_miles,
                "estimated_one_way_hours": dur_hours,
                "estimated_round_trip_hours": round(dur_hours * 2, 2),
                "route_steps": steps,
            }
    except Exception as exc:
        fallback_reason = str(exc)
    else:
        fallback_reason = "No OSRM route returned"

    est_miles = round(_haversine_miles(origin_lat, origin_lon, dest_lat, dest_lon) * 1.25, 2)
    est_hours = round(est_miles / 45.0, 2)
    return {
        "source": "Haversine-Fallback",
        "note": f"OSRM unavailable ({fallback_reason}); estimated at 1.25x road factor @ 45 mph",
        "distance_miles": est_miles,
        "estimated_one_way_hours": est_hours,
        "estimated_round_trip_hours": round(est_hours * 2, 2),
        "route_steps": [],
    }
