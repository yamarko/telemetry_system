import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="Sensor Node")
    parser.add_argument("--rate", type=int, default=1, help="Messages per second")
    parser.add_argument("--name", type=str, default="sensor1", help="Sensor name")
    parser.add_argument(
        "--sink-url",
        type=str,
        default="http://localhost:8080/telemetry",
        help="Telemetry sink URL",
    )
    return parser.parse_args()
