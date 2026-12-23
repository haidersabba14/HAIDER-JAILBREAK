# Bridge pairing and authentication plan

## Current state
Bridge v0.1.1 is loopback-only and read-only. It has no real PS4 endpoint and cannot accept iPhone connections over Wi-Fi. This restriction remains intentional until the network protocol is reviewed.

## Proposed authenticated LAN design
1. User starts pairing from the Bridge host locally.
2. Bridge generates a cryptographically random, single-use pairing code with a short expiry.
3. iPhone submits the code over HTTPS on the same trusted LAN.
4. Bridge exchanges it for a high-entropy bearer token; the code is invalidated immediately.
5. Token is stored in iOS Keychain, can be revoked locally, and is scoped to read-only status endpoints.
6. Requests require TLS, authorization, rate limiting, replay protection, and strict origin handling.
7. Pairing events are logged without storing tokens or diagnostic secrets.

## Release gate
Do not expose Bridge on 0.0.0.0 or enable LAN access until TLS, pairing expiry, token revocation, brute-force throttling, Keychain storage, and automated security tests are implemented and reviewed.

## Current API
- GET /health: local service health.
- GET /api/v1/status: service state; currently connection_state=not_connected.
- All write methods are rejected.
- No discovery, exploit, payload, or system-modification endpoint exists.
