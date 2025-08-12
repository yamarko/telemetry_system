from aiohttp import web
from middleware import log_middleware
from handlers import telemetry_handler
from tasks import flush_buffer, reset_rate_limit
from state import TelemetryState
import asyncio


async def start_background_tasks(app):
    app["flush_task"] = asyncio.create_task(flush_buffer(app))
    app["rate_reset_task"] = asyncio.create_task(reset_rate_limit(app))


async def cleanup_background_tasks(app):
    app["flush_task"].cancel()
    app["rate_reset_task"].cancel()
    try:
        await app["flush_task"]
    except asyncio.CancelledError:
        pass
    try:
        await app["rate_reset_task"]
    except asyncio.CancelledError:
        pass


async def init_app(config):
    app = web.Application(middlewares=[log_middleware])
    app["config"] = config
    app["state"] = TelemetryState()
    app.router.add_post("/telemetry", telemetry_handler)
    app.on_startup.append(start_background_tasks)
    app.on_cleanup.append(cleanup_background_tasks)
    return app
