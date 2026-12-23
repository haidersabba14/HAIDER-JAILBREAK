# HAIDER JAILBREAK

Independent PS4 security-research and homebrew tooling project, built from zero.

> **Current status: Foundation v0.3.0 + Desktop prototype + Bridge scaffold + research evidence validator.** This repository does not contain an original jailbreak, exploit, kernel payload, or physically verified firmware compatibility.

## What exists now
- Portable C++17 core library for strict dotted-version input validation.
- CMake build and unit tests.
- GitHub Actions CI workflow.
- Firmware research JSON Schema and an intentionally empty catalogue.
- Static Arabic RTL browser dashboard in `apps/ps4-web/`.
- Passive device-information data contract.
- Strict parser for the documented user-supplied diagnostic text format, with negative and positive tests. No automatic console probing.
- Read-only Firmware Engine for exact model/firmware catalogue lookups, with explicit unverified/not-listed states and unit tests.
- Firmware catalogue JSON structure/policy validator and automated CI tests.
- Research evidence register in `research/evidence.json`, with a validator and automated tests to keep community claims separate from HAIDER-confirmed results.
- Third-party provenance/license audit and Git object pins for the public PS4 AIO host and GoldHEN repositories in `research/THIRD_PARTY_AUDIT_2026-12-23.md` and `research/artifact-pins.json`. No third-party binaries are imported or executed.
- Initial cross-platform Desktop Edition prototype in `apps/desktop/`, with local diagnostic-file loading and parser tests.
- Local read-only PS4 Bridge API scaffold in `bridge/`, with health/status endpoints and automated HTTP tests; it does not connect to a real console yet.
- Public PS4 13.52 exploit-scene research notes in `research/EXPLOIT_RESEARCH_13_52.md`. These notes document third-party claims and do not represent a HAIDER exploit implementation or hardware test.\n- Passive GoldHEN provenance registry in `data/goldhen/registry.json`, with policy validation and tests; it does not load or activate GoldHEN.\n- Non-destructive stability-test record template and validator in `data/stability/` and `scripts/validate_stability_records.py`; no physical console stability test is claimed.\n- Capability matrix and non-destructive validation gates in `docs/CAPABILITY_MATRIX_AND_VALIDATION.md`; exploit execution, kernel payload loading, and GoldHEN activation remain unimplemented.

## Build and test
```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
python3 -m unittest discover -s tests -p 'desktop_test.py' -v
python3 -m unittest discover -s tests -p 'bridge_test.py' -v
python3 -m unittest discover -s tests -p 'research_evidence_test.py' -v
python3 scripts/validate_research_evidence.py\npython3 -m unittest discover -s tests -p 'goldhen_registry_test.py' -v\npython3 scripts/validate_goldhen_registry.py\npython3 -m unittest discover -s tests -p 'stability_records_test.py' -v\npython3 scripts/validate_stability_records.py
```

## Run local PS4 Bridge
Python 3.10+:
```sh
python3 bridge/haider_bridge.py
```
Open `http://127.0.0.1:8787/health` or `http://127.0.0.1:8787/api/v1/status`. This is a localhost-only, read-only scaffold and does not connect to a PS4. See [Bridge implementation](docs/PS4_BRIDGE_IMPLEMENTATION.md).

## Run Desktop Edition
Python 3.10+ with Tkinter:
```sh
python apps/desktop/haider_desktop.py
```

## Project principles
- Build original components and review licenses before using third-party code.
- Test only on devices and software you are authorized to research.
- Never infer exploitability from a firmware number.
- Mark unknown information as unknown.
- Require source provenance and reproducible evidence before confirming compatibility.
- Keep diagnostics read-only by default; do not collect secrets or personal data.

## Project surfaces
1. **PS4 browser dashboard:** status and documentation only.
2. **Desktop Edition:** local diagnostic viewer prototype; no console connection or exploit execution.
3. **iPhone Edition:** SwiftUI dashboard prototype and unsigned IPA build workflow; console Bridge is not implemented. See [iPhone Edition](apps/iphone/README.md) and [Bridge API Contract](docs/PS4_BRIDGE_API.md).
4. **Shared core and research data:** initial implementation is in place.

The dashboard is not a jailbreak launcher. This repository currently has no exploit implementation. See [13.52 Exploit Research](research/EXPLOIT_RESEARCH_13_52.md), [Third-Party Audit](research/THIRD_PARTY_AUDIT_2026-12-23.md), [Artifact Pins](research/artifact-pins.json), [Evidence Register](research/evidence.json), [Firmware Engine](docs/FIRMWARE_ENGINE.md), [Diagnostic Export Format](docs/DIAGNOSTIC_EXPORT_FORMAT.md), [Architecture](docs/ARCHITECTURE.md), [Core Contracts](docs/CORE_CONTRACTS.md), [Testing](docs/TESTING.md), and [Roadmap](docs/ROADMAP.md), and [Capability Matrix / Validation Plan](docs/CAPABILITY_MATRIX_AND_VALIDATION.md), [GoldHEN Registry](data/goldhen/registry.json), and [Stability Test Records](data/stability/README.md).
