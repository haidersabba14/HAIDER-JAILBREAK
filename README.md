# HAIDER JAILBREAK

Independent PS4 security-research and homebrew tooling project, built from zero.

> Current status: research and diagnostics prototype. This repository does not contain an original jailbreak, kernel exploit, payload loader, or physically verified firmware compatibility.

## Implemented foundations
- Portable C++17 core, CMake build, and unit tests.
- Firmware catalogue schema, policy validator, and exact model/firmware lookup.
- Evidence-aware compatibility resolver for user-supplied diagnostic data. Community claims are not treated as confirmed compatibility.
- Research evidence register and public PS4 13.52 source review.
- Third-party provenance/license audit. No third-party binaries are imported or executed.
- Desktop diagnostic viewer with strict local report parsing and compatibility assessment.
- GoldHEN metadata registry plus local SHA-256 verification CLI. It never loads or executes GoldHEN.
- Read-only localhost Bridge API scaffold. It does not connect to a real PS4.
- iPhone SwiftUI dashboard prototype and unsigned IPA workflow.
- Non-destructive stability record template, validator, and Markdown report generator. No physical PS4 stability test is claimed.
- Bridge pairing/authentication design and preview release checklist.

## Build and test
```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
python3 -m unittest discover -s tests -v
python3 scripts/validate_firmware_catalogue.py
python3 scripts/validate_research_evidence.py
python3 scripts/validate_goldhen_registry.py
python3 scripts/validate_stability_records.py
python3 scripts/stability_report.py --output stability-report.md
python3 scripts/goldhen_manager.py --list
```

## Desktop Edition
Python 3.10+ with Tkinter:
```sh
python apps/desktop/haider_desktop.py
```
The desktop app reads only a local diagnostic file selected by the user. Model and firmware are not automatically detected from the console.

## PS4 Bridge
Python 3.10+:
```sh
python3 bridge/haider_bridge.py
```
The service binds to localhost only. GET /health and GET /api/v1/status are read-only. LAN pairing is not enabled until TLS, token handling, revocation, and security tests are implemented.

## GoldHEN metadata manager
```sh
python3 scripts/goldhen_manager.py --list
python3 scripts/goldhen_manager.py --verify RECORD_ID /path/to/local/file.bin
```
The current 13.52 entry is community-reported and has no trusted artifact SHA-256, so it cannot be marked verified.

## Important limitations
- Firmware compatibility is evidence-driven; an OS version alone does not prove exploitability.
- The compatibility resolver routes to research review only. It does not select or launch exploits.
- Kernel exploit implementation, payload loading, and GoldHEN activation are not implemented.
- Bridge does not communicate with a real console yet.
- The iPhone app is a prototype. An unsigned IPA is not directly installable.
- Stability records are templates until real, authorized observations are supplied.

## Project documents
- [Firmware compatibility routing](docs/FIRMWARE_COMPATIBILITY_ROUTING.md)
- [13.52 exploit research](research/EXPLOIT_RESEARCH_13_52.md)
- [Third-party audit](research/THIRD_PARTY_AUDIT_2026-12-23.md)
- [GoldHEN registry](data/goldhen/registry.json)
- [Bridge pairing design](docs/BRIDGE_PAIRING_AND_AUTH.md)
- [Preview release checklist](docs/RELEASE_CHECKLIST.md)
- [Roadmap](docs/ROADMAP.md)
