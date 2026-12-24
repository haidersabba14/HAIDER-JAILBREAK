# HAIDER JAILBREAK

Independent PS4 jailbreak research and diagnostics project, built from zero.

> Current status: research and diagnostics prototype. This repository does not currently contain an original, verified jailbreak or claim successful operation on physical hardware.

## Project direction
HAIDER JAILBREAK is an independent project. It is not a GoldHEN fork, derivative, manager, or activation frontend. GoldHEN is outside the project's scope.

## Implemented foundations
- Portable C++17 core, CMake build, and unit tests.
- Firmware catalogue with strict evidence levels, exact model/firmware lookup, and required provenance for independent test records. Both Python and C++ evaluators withhold generic confirmation and require complete metadata for independent-test states.
- Evidence-aware compatibility resolver. Community claims are never treated as device tests; the catalogue intentionally has no generic confirmed state.
- Research evidence register and public PS4 13.52 source review.
- Third-party provenance and license audit. No third-party exploit binaries are imported or executed.
- Desktop diagnostic viewer plus HAIDER Engine v0.5.0: an offline orchestration CLI that parses a user-supplied model/firmware report with optional CUH model code and firmware-source metadata, evaluates the evidence catalogue, and emits structured JSON. It never probes the console or executes exploits.
- Read-only localhost Bridge API scaffold (v0.1.2) with IPv4/IPv6 loopback binding, explicit disconnected state, and restrictive response headers. It does not connect to a real PS4.
- iPhone SwiftUI dashboard prototype and unsigned IPA workflow.
- Non-destructive stability record template, strict validator, and Markdown report generator. Executed records require exact console model code, method, observations, reviewer, and HTTPS evidence. Duplicate IDs and unsupported test types are rejected. No physical PS4 stability test is claimed.

## Build and test
~~~sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
python3 -m unittest discover -s tests -v
python3 scripts/validate_firmware_catalogue.py
python3 scripts/validate_research_evidence.py
python3 scripts/validate_stability_records.py
python3 -m unittest discover -s tests -p 'stability_ingest_test.py' -v
python3 scripts/ingest_stability_record.py path/to/passive-record.json
python3 scripts/stability_report.py --output stability-report.md
~~~

## PS4 Web launcher

The single-button web launcher is in `apps/ps4-web/`. It redirects PS4 browser users to the third-party `X-F1REBALL-X/ps4jb` host, whose README claims support through 13.52. This is an external project, not a HAIDER exploit implementation or independent validation. Its repository states that it ships `hen.bin`, `goldhen.bin`, and `ps4debug.bin`; review its AGPL-3.0 license and NOTICE before use. HAIDER does not bundle, audit, or control those payloads. The launcher does not establish that a particular console is compatible or that a jailbreak succeeded.

A GitHub Pages deployment workflow is defined in `.github/workflows/pages.yml`. Deployment still depends on GitHub Pages being enabled for this repository and the Actions run completing successfully.

## Desktop Edition
Python 3.10+ with Tkinter:
~~~sh
python apps/desktop/haider_desktop.py
~~~
The desktop app reads only a local diagnostic file selected by the user. Model, CUH model code, and firmware are user-supplied; the app validates their format and family consistency but does not automatically detect them from the console.

## PS4 Bridge
Python 3.10+:
~~~sh
python3 bridge/haider_bridge.py
~~~
The service binds to localhost only. GET /health and GET /api/v1/status are read-only. LAN pairing is not enabled until TLS, token handling, revocation, and security tests are implemented.

## Current limitations
- Firmware compatibility is evidence-driven; an OS version alone does not prove exploitability.
- The compatibility resolver routes to research review only. It does not select or launch exploits.
- No original exploit chain or verified jailbreak implementation is currently included.
- No payload execution or kernel modification component is currently included.
- Bridge does not communicate with a real console yet.
- The iPhone app is a prototype. An unsigned IPA is not directly installable.
- Stability records are templates until real, authorized observations are supplied.

## Project documents
- [Firmware compatibility routing](docs/FIRMWARE_COMPATIBILITY_ROUTING.md)
- [13.52 exploit research](research/PS4_13_52_EXPLOIT_EVIDENCE.md)
- [Third-party audit](research/THIRD_PARTY_AUDIT_2026-12-23.md)
- [HAIDER independent architecture](docs/HAIDER_JAILBREAK_ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
