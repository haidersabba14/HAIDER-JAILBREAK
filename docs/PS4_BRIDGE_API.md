# PS4 Bridge API Contract (Draft)

The iPhone app expects an optional local service reachable only on the user's LAN.

## Status
- Method: GET
- Path: `/api/v1/status`
- Default port: `8787`
- Response content type: `application/json`

Example response:
```json
{
  "model": "PS4 Fat",
  "firmware": "11.00"
}
```

## Safety requirements
- Bind to the local network only; never expose the service to the public internet.
- Pair clients explicitly before allowing any write operation.
- Require per-request authorization for file transfer and tool-management actions.
- Keep status endpoints read-only.
- Do not report GoldHEN as active unless the bridge can verify it from a documented, reliable source. Unknown must remain unknown.
- Log transfers and administrative actions without collecting account credentials or console secrets.

## Planned endpoints
- `GET /api/v1/status`: read-only device information.
- `GET /api/v1/tools`: list tools known to the bridge.
- `POST /api/v1/files`: authenticated file transfer, constrained to an explicit allowlisted directory.
- `POST /api/v1/tools/{id}/launch`: authenticated launch of a registered, allowlisted tool.

These planned endpoints are not implemented. The iPhone app currently calls only the status endpoint.
