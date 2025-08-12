import json
from aiohttp import web
import logging

logger = logging.getLogger(__name__)


async def telemetry_handler(request):
    config = request.app["config"]
    log_file = config["log_file"]
    max_buffer = config["buffer_max_bytes"]
    RATE_LIMIT = config["rate_limit"]

    try:
        data = await request.json()
    except json.JSONDecodeError:
        return web.Response(text="Invalid JSON", status=400)

    item_str = json.dumps(data)
    item_bytes = len(item_str.encode("utf-8"))

    state = request.app["state"]

    if state.received_bytes + item_bytes > RATE_LIMIT:
        return web.Response(text="Rate limit exceeded", status=429)

    state.received_bytes += item_bytes
    state.buffer.append(data)
    state.buffer_size_bytes += item_bytes

    if state.buffer_size_bytes >= max_buffer:
        with open(log_file, "a") as f:
            for item in state.buffer:
                f.write(json.dumps(item) + "\n")
        state.buffer.clear()
        state.buffer_size_bytes = 0
        logger.info("Buffer limit reached, flushed immediately")

    return web.Response(text="OK")
