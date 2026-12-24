# HAIDER JAILBREAK Capability Matrix

Reviewed: 2026-12-24

HAIDER JAILBREAK is an independent PS4 research and diagnostics project. GoldHEN and third-party HEN management or activation are outside the project's scope. This matrix separates implemented software from work that remains unverified.

## Capability matrix

| Component | Current state | What exists | Remaining proof |
|---|---|---|---|
| Firmware research | Partial | Public-source register for reported PS4 13.02–13.52 Slopkit/Relapse research, including confidence and lineage | Resolve contradictory source statements and obtain attributable independent test records |
| Firmware catalogue | Implemented as an empty, validated schema | Exact model/firmware records and strict metadata requirements | Populate only from reviewed, reproducible evidence |
| Python compatibility resolver | Implemented | Exact lookup, version-range parsing for community research, fail-closed status/source checks | Cross-check all result classes against the canonical evidence policy |
| C++ compatibility core | Implemented | Exact model/firmware lookup; distinct community, independently-tested, and reproduced states | Add schema parity tests and fuzz malformed input |
| Diagnostic parser | Implemented | User-supplied plain-text report parser with strict fields, CUH model-code family validation, and firmware-source metadata | Additional fuzz and encoding tests; physical model discovery remains manual |
| Desktop Edition | Integrated prototype | Read-only viewer using HAIDER Engine v0.5.0; exports structured JSON assessment reports | Inspect current Windows/macOS/Linux packages and their SHA-256 sidecars |
| iPhone Edition | Prototype | SwiftUI dashboard UI and documented Bridge limitation | Signed build; current CI artifact is unsigned and accompanied by a checksum. Secure LAN pairing only after independent review |
| PS4 Web Edition | Research dashboard | Static status and documentation page | Keep all displayed capability states synchronized with repository facts |
| Device Bridge | Localhost-only scaffold | Read-only health/status endpoints, loopback-only bind, restrictive response headers | Authenticated pairing, threat model, and authorized read-only PS4 integration |
| Stability evidence | Validator and report generator | Passive-only record format with exact model code, method, observations, reviewer, and HTTPS evidence; physical-console evidence protocol documented | Real authorized observations and independent review |
| Kernel and activation evidence | Not implemented / no proof | Explicit release gates document what evidence would be required | No kernel-privilege, payload activation, or end-to-end success claim can be made without independently reviewed hardware evidence |
| Original jailbreak implementation | Not implemented | No original exploit chain or payload execution code | This project does not claim a working jailbreak; no kernel exploit or payload activation chain is supplied here |

## Verified implementation facts

- The firmware catalogue is intentionally empty; no exact PS4 model/firmware pair is HAIDER-confirmed.
- Community research claims are not converted into hardware test results.
- The Python and C++ evaluators do not contain a generic confirmation state.
- The Bridge binds to loopback only and reports not_connected; it does not communicate with a PS4.
- HAIDER Engine v0.5.0 is an offline assessment tool; it does not probe a console or execute exploits.
- The iPhone app is a prototype; an unsigned archive is not an installable IPA.
- CI success verifies host-side builds and tests only. It does not verify jailbreak functionality or physical-device stability.
- No original HAIDER exploit chain, payload loader, activation sequence, or successful physical-console test is present.
- The physical-console evidence protocol and kernel/activation evidence gates are documented in `docs/PHYSICAL_CONSOLE_EVIDENCE_PROTOCOL.md` and `docs/KERNEL_AND_ACTIVATION_EVIDENCE_GATES.md`. Desktop diagnostics now accept optional CUH model codes and firmware-source labels, and reject family mismatches.

## Release gates

1. Keep firmware claims tied to exact source records and confidence levels.
2. Require complete, attributable metadata before accepting independent test records.
3. Keep LAN pairing disabled until authentication, authorization, replay protection, and a security review are complete.
4. Require repeatable passive observations and independent review before publishing stability claims.
5. Do not infer kernel privileges or activation from UI, browser, CI, or community claims.
6. Clearly label prototypes and unavailable functions. Never represent a UI state or CI result as a working jailbreak.
