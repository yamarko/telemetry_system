import logging
from aiohttp import web
from app import init_app
from cli import parse_args

logging.basicConfig(level=logging.INFO)
logging.getLogger("aiohttp.access").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    args = parse_args()

    config = {
        "log_file": args.log_file,
        "buffer_max_bytes": args.buffer_size,
        "flush_interval": args.flush_interval,
        "rate_limit": args.rate_limit,
    }

    app = init_app(config)
    web.run_app(app, host=args.host, port=args.port)
