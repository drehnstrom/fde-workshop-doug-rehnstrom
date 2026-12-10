"""Unit tests for geo_mcp NWS weather/alerts and OSRM routing (with Haversine fallback)."""

import httpx
import pytest
import geo_mcp


class _FakeResponse:
    def __init__(self, payload, status_code=200):
        self._payload = payload
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise httpx.HTTPStatusError("err", request=None, response=None)

    def json(self):
        return self._payload


@pytest.mark.asyncio
async def test_get_pass_weather_forecast(monkeypatch):
    async def fake_get(self, url, headers=None):
        assert "User-Agent" in (headers or {})
        if "/points/" in url:
            return _FakeResponse(
                {
                    "properties": {
                        "forecast": "https://api.weather.gov/gridpoints/AFC/65,42/forecast",
                        "relativeLocation": {"properties": {"city": "Girdwood", "state": "AK"}},
                    }
                }
            )
        return _FakeResponse(
            {
                "properties": {
                    "periods": [
                        {
                            "name": "Tonight",
                            "temperature": 12,
                            "temperatureUnit": "F",
                            "windSpeed": "35 mph",
                            "windDirection": "SE",
                            "shortForecast": "Heavy Snow",
                            "detailedForecast": "Heavy snow with blowing drifts.",
                        }
                    ]
                }
            }
        )

    monkeypatch.setattr(httpx.AsyncClient, "get", fake_get)
    res = await geo_mcp.get_pass_weather_forecast(60.9431, -149.1664)
    assert res["location"]["city"] == "Girdwood"
    assert len(res["forecast_periods"]) == 1
    assert res["forecast_periods"][0]["temperature"] == "12 F"


@pytest.mark.asyncio
async def test_get_active_weather_alerts(monkeypatch):
    async def fake_get(self, url, headers=None):
        return _FakeResponse(
            {
                "features": [
                    {
                        "properties": {
                            "event": "Winter Storm Warning",
                            "severity": "Severe",
                            "headline": "Winter Storm Warning for Turnagain Pass",
                            "ends": "2026-01-16T06:00:00-09:00",
                            "areaDesc": "Western Prince William Sound",
                        }
                    }
                ]
            }
        )

    monkeypatch.setattr(httpx.AsyncClient, "get", fake_get)
    res = await geo_mcp.get_active_weather_alerts(60.9431, -149.1664)
    assert res["alert_count"] == 1
    assert res["alerts"][0]["event"] == "Winter Storm Warning"


@pytest.mark.asyncio
async def test_get_driving_route_osrm(monkeypatch):
    async def fake_get(self, url, headers=None):
        return _FakeResponse(
            {
                "code": "Ok",
                "routes": [
                    {
                        "distance": 80467.2,  # 50.0 miles
                        "duration": 3600.0,   # 1.0 hour
                        "legs": [
                            {
                                "steps": [
                                    {"name": "Seward Hwy", "distance": 80467.2, "maneuver": {"type": "depart"}}
                                ]
                            }
                        ],
                    }
                ],
            }
        )

    monkeypatch.setattr(httpx.AsyncClient, "get", fake_get)
    res = await geo_mcp.get_driving_route(61.1811, -149.7797, 60.9431, -149.1664)
    assert res["source"] == "OSRM"
    assert res["distance_miles"] == 50.0
    assert res["estimated_one_way_hours"] == 1.0
    assert res["estimated_round_trip_hours"] == 2.0


@pytest.mark.asyncio
async def test_get_driving_route_haversine_fallback(monkeypatch):
    async def fake_get(self, url, headers=None):
        raise httpx.ConnectTimeout("OSRM timeout")

    monkeypatch.setattr(httpx.AsyncClient, "get", fake_get)
    res = await geo_mcp.get_driving_route(61.1811, -149.7797, 60.9431, -149.1664)
    assert res["source"] == "Haversine-Fallback"
    assert res["distance_miles"] > 20.0
    assert res["estimated_round_trip_hours"] == round(res["estimated_one_way_hours"] * 2, 2)
