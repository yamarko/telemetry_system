import random
import asyncio
import aiohttp
import logging
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


async def send_sensor_data(session, url, data, max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            async with session.post(url, json=data, timeout=5) as resp:
                if resp.status == 200:
                    return True
                else:
                    text = await resp.text()
                    logger.warning(f"Failed to send ({resp.status}): {text}")
        except Exception as e:
            logger.error(f"Send attempt {attempt} failed: {e}")
        await asyncio.sleep(attempt + 1)

    return False


async def sensor_loop(rate, name, sink_url):
    interval = 1 / rate
    async with aiohttp.ClientSession() as session:
        while True:
            data = {
                "name": name,
                "value": random.randint(0, 100),
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }

            if await send_sensor_data(session, sink_url, data):
                logger.debug(data)

            await asyncio.sleep(interval)
