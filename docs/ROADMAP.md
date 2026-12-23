# Roadmap

## Day 1 — Foundation
- [x] Define project identity, mission, scope, and safety boundaries.
- [x] Establish architecture, source layout, and development rules.

## Day 2 — HAIDER Core
- [x] Define module interfaces and data contracts.
- [x] Select C++17 for portable core validation; HTML/CSS for the browser dashboard.
- [x] Add CMake build and GitHub Actions CI.
- [x] Create the first non-invasive core library and unit tests.

## Day 3 — Firmware catalogue
- [x] Define JSON Schema and validation contract.
- [x] Add an intentionally empty catalogue; no unsupported compatibility claims.
- [x] Add a read-only exact model/firmware lookup engine and synthetic unit tests.
- [ ] Add sourced records only after evidence review and independent verification.
- [x] Document requested capability boundaries, current implementation state, and non-destructive validation gates.

## Day 4 — Read-only device information
- [x] Define passive DeviceInfo data contract and unknown-state behavior.
- [x] Prohibit automatic probing in the initial release.
- [x] Add a strict parser for the documented, user-supplied diagnostic text format and synthetic fixtures.

## Day 5 — Dashboard prototype
- [x] Build a static RTL status dashboard with conservative browser features.
- [x] Display unknown states honestly and state that the page is not a jailbreak.
- [ ] Verify rendering on physical PS4 browser and desktop browsers.

## Desktop Edition — Prototype
- [x] Add a cross-platform Python/Tkinter desktop diagnostic viewer.
- [x] Add strict local report parsing and negative/positive unit tests.
- [x] Add desktop parser tests to GitHub Actions CI.
- [ ] Package and verify native Windows, macOS, and Linux releases.
- [ ] Add signed release artifacts and checksums.

## Exploit research — PS4 13.52
- [x] Collect and document public community references for the reported Slopkit/Relapse flow and 13.52-specific HEN builds.
- [x] Distinguish third-party research claims from HAIDER implementation and hardware validation.
- [x] Review public repository metadata, license presence, release provenance, and Git object pins. No reuse authorized; SHA-256 of binary bytes remains unverified.
- [x] Record PS4JB candidate repository license/NOTICE and no-import decision; full static audit and byte-level artifact verification remain outstanding.
- [ ] Record exact console model and firmware test evidence; do not mark catalogue entries confirmed without a reproducible test.
- [ ] Define an independently reviewed, non-destructive validation plan for authorized hardware.
- [ ] Develop original components only where technically justified and supported by reproducible evidence.

## Next milestones
- [x] Add schema/policy validation tests and catalogue linting to CI.
- [x] Add documented diagnostic-export parser with positive and negative fixtures.
- [x] Build the read-only Bridge scaffold and isolate its API tests in CI.
- [x] Restrict Bridge binding to loopback and add security-header / bind-policy tests.
- [x] Correct iPhone status parsing so Bridge reachability is not confused with PS4 connectivity.
- [ ] Design and independently review authenticated LAN pairing before enabling Wi-Fi connectivity.
- [ ] Establish release signing, checksums, and reproducible builds.
- [ ] Verify companion app builds and signed release artifacts.
- [ ] Implement a real, authorized PS4-side status integration; current Bridge does not connect to a console.
- [ ] Perform physical-device validation and independent review before any jailbreak release claim.
- [ ] Implement automatic device/firmware detection only after a documented, authenticated, read-only PS4-side status interface exists.
- [ ] Implement a passive GoldHEN provenance/version manager; activation/loading is not implemented.
- [x] Add a validated stability-test record format and host-side completeness checks; no physical stability tests have been performed.
- [x] Generate a sanitized Markdown stability report from submitted records; no physical stability tests have been performed.
