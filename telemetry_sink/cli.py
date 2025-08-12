import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="Telemetry Sink")
    parser.add_argument("--host", type=str, default="localhost", help="Bind address")
    parser.add_argument("--port", type=int, default=8080, help="Port number")
    parser.add_argument(
        "--log-file", type=str, default="telemetry.log", help="Log file path"
    )
    parser.add_argument(
        "--buffer-size", type=int, default=10_000, help="Max buffer size in bytes"
    )
    parser.add_argument(
        "--flush-interval",
        type=float,
        default=3.0,
        help="Buffer flush interval in seconds",
    )
    parser.add_argument(
        "--rate-limit", type=int, default=100_000, help="Rate limit in bytes/sec"
    )
    return parser.parse_args()
