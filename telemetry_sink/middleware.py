import logging
from aiohttp import web

logger = logging.getLogger(__name__)


@web.middleware
async def log_middleware(request, handler):
    response = await handler(request)
    logger.info(
        f"{request.remote} {request.method} {request.path} -> {response.status}"
    )
    return response
