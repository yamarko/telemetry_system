import asyncio
import logging
from cli import parse_args
from sensor import sensor_loop

logging.basicConfig(level=logging.DEBUG)
logging.getLogger("asyncio").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


def main():
    args = parse_args()
    logging.info(
        f"Starting sensor '{args.name}' sending data at {args.rate} msg/s to {args.sink_url}"
    )
    try:
        asyncio.run(sensor_loop(args.rate, args.name, args.sink_url))
    except KeyboardInterrupt:
        logging.info("Sensor stopped")


if __name__ == "__main__":
    main()
