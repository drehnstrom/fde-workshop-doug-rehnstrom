"""Combined Starlette ASGI server mounting 2 FastMCP servers (/bq/mcp and /geo/mcp) on 1 Cloud Run service."""

from contextlib import asynccontextmanager
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Mount, Route

from bq_mcp import mcp_bq
from geo_mcp import mcp_geo


async def health(_request):
    return JSONResponse(
        {
            "status": "ok",
            "service": "ads-mcp-server",
            "endpoints": {
                "bigquery": "/bq/mcp",
                "weather_and_routing": "/geo/mcp",
            },
        }
    )


@asynccontextmanager
async def lifespan(_app: Starlette):
    async with mcp_bq.session_manager.run():
        async with mcp_geo.session_manager.run():
            yield


app = Starlette(
    routes=[
        Route("/health", health, methods=["GET"]),
        Mount("/bq", app=mcp_bq.streamable_http_app()),
        Mount("/geo", app=mcp_geo.streamable_http_app()),
    ],
    lifespan=lifespan,
)
