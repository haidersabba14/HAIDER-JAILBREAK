# HAIDER PS4 Bridge — implementation v0.1.0

## Implemented

A Python standard-library HTTP service is available at `bridge/haider_bridge.py`.

- Binds to `127.0.0.1:8787` by default.
- `GET /health` reports whether the local service is alive.
- `GET /api/v1/status` returns a structured, read-only status document.
- Unknown paths return 404.
- POST, PUT, and DELETE return 405.
- No device discovery, port scanning, console probing, exploit execution, or system modification occurs.

## Run

```sh
python3 bridge/haider_bridge.py
```

Then open:

- `http://127.0.0.1:8787/health`
- `http://127.0.0.1:8787/api/v1/status`

The service defaults to localhost. Do not expose it to a LAN or the public internet without adding authentication, authorization, and transport protections first.

## Current limitations

The API reports `connection_state: not_connected` and `device: null` intentionally. A PS4 does not automatically provide this custom Bridge API. A separately implemented and authorized console-side endpoint or supported integration is required before real device status or file transfer can work.

File transfer, tool management, and exploit execution are explicitly disabled. This implementation is a local API foundation, not a jailbreak and not proof of console connectivity.

## Tests

```sh
python3 -m unittest discover -s tests -p 'bridge_test.py' -v
```
