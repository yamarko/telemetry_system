# Telemetry System

## Components

- **Sensor Node**: Generates telemetry data and sends via HTTP POST.
- **Telemetry Sink**: Receives data, buffers, writes to log, applies rate limit.

## Sensor Node CLI Args

- `--rate`: messages/sec
- `--name`: sensor name
- `--sink-url`: sink URL

## Telemetry Sink CLI Args

- `--host`: bind address
- `--port`: port number
- `--log-file`: output log file
- `--buffer-size`: buffer size in bytes
- `--flush-interval`: flush interval (seconds)
- `--rate-limit`: max bytes/sec input

## Features

- Async I/O with `aiohttp` and `asyncio`
- Buffer flush triggered by size or timer
- Rate limiting with message dropping
- Proper HTTP responses (200, 400, 429)
- Logging using Python `logging` module

## Installation

Install dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

## Usage

Run with defaults, in separate terminals::
```bash
python telemetry_sink/main.py
```
```bash
python sensor_node/main.py
```

Show help:
```bash
python telemetry_sink/main.py --help
```
```bash
python sensor_node/main.py --help
```

