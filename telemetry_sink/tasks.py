import asyncio
import json
import logging

logger = logging.getLogger(__name__)


async def flush_buffer(app):
    while True:
        config = app["config"]
        LOG_FILE = config["log_file"]
        FLUSH_INTERVAL = config["flush_interval"]

        await asyncio.sleep(FLUSH_INTERVAL)

        state = app["state"]
        if state.buffer:
            with open(LOG_FILE, "a") as f:
                for item in state.buffer:
                    f.write(json.dumps(item) + "\n")
            state.buffer.clear()
            state.buffer_size_bytes = 0
            logger.info("Flushed buffer to log file")


async def reset_rate_limit(app):
    while True:
        await asyncio.sleep(1)
        app["state"].received_bytes = 0
        logger.debug("Reset rate limit counter")
