# PS4 Bridge API Contract (Draft)

The iPhone app is designed to consume a future authenticated Bridge service. The currently implemented Bridge is a localhost-only scaffold and is not installed on or connected to a PS4.

## Status

- Method: GET
- Path: `/api/v1/status`
- Default port: `8787`
- Response content type: `application/json`

Current response shape:

```json
{
  "bridge": "HAIDER PS4 Bridge",
  "version": "0.1.1",
  "state": "ready",
  "connection_state": "not_connected",
  "device": null,
  "capabilities": {
    "health": true,
    "read_only_status": true,
    "file_transfer": false,
    "tool_management": false,
    "exploit_execution": false
  },
  "notice": "No console endpoint is configured. No device discovery or probing is performed."
}
```

The app must distinguish Bridge reachability from console connectivity. A successful HTTP response does not mean a PS4 is connected.

## Current network boundary

- The current implementation binds only to localhost / loopback.
- An iPhone cannot reach a loopback service running on another device over Wi-Fi.
- LAN binding is intentionally disabled until authentication and authorization are implemented and independently reviewed.
- Do not expose the current unauthenticated service on a LAN or the public internet.

## Requirements before LAN pairing

- Explicit, user-approved pairing with a short-lived one-time code or equivalent secure enrollment.
- Cryptographically random credentials stored securely by the client.
- Per-request authentication and authorization; no shared hard-coded token.
- Replay-resistant request design and rate limiting.
- TLS for non-loopback traffic, with a documented trust model.
- Revocation and reset controls.
- Strict input validation and allowlisted operations.
- Read-only status endpoints by default.
- No GoldHEN-active claim without a documented, reliable verification source.
- No logging of credentials, pairing secrets, or console secrets.

## Planned endpoints (not implemented)

- `GET /api/v1/status`: read-only Bridge and device status.
- `GET /api/v1/tools`: list tools known to the Bridge.
- Authenticated file transfer only after a reviewed allowlist and path-traversal protections.
- Authenticated tool actions only for explicitly registered and allowlisted tools.

File transfer, tool management, and exploit execution are currently disabled. No PS4-side endpoint is implemented.
