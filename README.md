# Real-Time Environmental API Telemetry Fetcher

A zero-dependency Python client that connects to a REST API, parses JSON payloads, and handles network/timeout exceptions gracefully.

## Engineering Highlights
- **Zero External Dependencies:** Built exclusively with Python's standard `urllib` and `json` modules for maximum portability across embedded Linux and cloud environments.
- **Robust Error Handling:** Implements `try-except` blocks to catch HTTP errors, network timeouts, and malformed JSON responses.
- **Clean Data Extraction:** Safely parses nested dictionary keys using `.get()` to prevent `KeyError` crashes.

## How to Run
```bash
python fetch_weather.py
