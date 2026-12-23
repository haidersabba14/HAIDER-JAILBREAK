# HAIDER JAILBREAK

Independent PS4 security-research and homebrew tooling project, built from zero.

> **Current status: Foundation v0.3.0.** This repository does not contain a jailbreak, exploit, kernel payload, or confirmed firmware compatibility.

## What exists now
- Portable C++17 core library for strict dotted-version input validation.
- CMake build and unit tests.
- GitHub Actions CI workflow.
- Firmware research JSON Schema and an empty catalogue.
- Static Arabic RTL browser dashboard in `apps/ps4-web/`.
- Passive device-information data contract.
- Strict parser for the documented user-supplied diagnostic text format, with negative and positive tests. No automatic console probing.\n- Read-only Firmware Engine for exact model/firmware catalogue lookups, with explicit unverified/not-listed states and unit tests.\n- Firmware catalogue JSON structure/policy validator and automated CI tests.

## Build and test
```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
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
2. **Desktop tooling:** planned, not implemented.
3. **iPhone Edition:** SwiftUI dashboard prototype and unsigned IPA build workflow; console Bridge is not implemented. See [iPhone Edition](apps/iphone/README.md) and [Bridge API Contract](docs/PS4_BRIDGE_API.md).\n4. **Shared core and research data:** initial implementation is in place.

The dashboard is not a jailbreak launcher. This repository currently has no exploit implementation. See [Firmware Engine](docs/FIRMWARE_ENGINE.md), [Diagnostic Export Format](docs/DIAGNOSTIC_EXPORT_FORMAT.md), [Architecture](docs/ARCHITECTURE.md), [Core Contracts](docs/CORE_CONTRACTS.md), [Testing](docs/TESTING.md), and [Roadmap](docs/ROADMAP.md).
