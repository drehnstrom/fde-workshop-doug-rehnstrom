"""Verify both authenticated Cloud Run MCP endpoints (/bq/mcp and /geo/mcp)."""

import argparse
import asyncio
import subprocess
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


def get_id_token(audience: str) -> str:
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.id_token import fetch_id_token

        return fetch_id_token(Request(), audience)
    except Exception:
        return subprocess.check_output(
            ["gcloud", "auth", "print-identity-token"], text=True
        ).strip()


async def test_endpoints(base_url: str) -> None:
    token = get_id_token(base_url)
    headers = {"Authorization": f"Bearer {token}"}

    bq_url = f"{base_url.rstrip('/')}/bq/mcp"
    print(f"=== Testing BigQuery MCP: {bq_url} ===")
    async with streamablehttp_client(bq_url, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("Tools:", [t.name for t in tools.tools])

            res = await session.call_tool(
                "resolve_corridor_alias", {"corridor_query": "Turnagain Pass"}
            )
            print("resolve_corridor_alias('Turnagain Pass'):", res.content[0].text[:400])

            inv_contractor = await session.call_tool(
                "get_station_inventory",
                {"outpost_id": "ANC-02", "caller_role": "SEASONAL_CONTRACTOR"},
            )
            print("get_station_inventory('ANC-02', CONTRACTOR):", inv_contractor.content[0].text[:400])

    geo_url = f"{base_url.rstrip('/')}/geo/mcp"
    print(f"\n=== Testing Weather & Routing MCP: {geo_url} ===")
    async with streamablehttp_client(geo_url, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("Tools:", [t.name for t in tools.tools])

            wx = await session.call_tool(
                "get_pass_weather_forecast", {"latitude": 60.9431, "longitude": -149.1664}
            )
            print("get_pass_weather_forecast(Turnagain):", wx.content[0].text[:400])

            route = await session.call_tool(
                "get_driving_route",
                {
                    "origin_lat": 61.1811,
                    "origin_lon": -149.7797,
                    "dest_lat": 60.9431,
                    "dest_lon": -149.1664,
                },
            )
            print("get_driving_route(ANC-01 -> ANC-02):", route.content[0].text[:400])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test authenticated ADS Cloud Run MCP endpoints.")
    parser.add_argument("--url", required=True, help="Cloud Run base service URL (e.g., https://ads-mcp-server-xxx.a.run.app)")
    args = parser.parse_args()
    asyncio.run(test_endpoints(args.url))
