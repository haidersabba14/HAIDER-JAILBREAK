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
- [x] Add a read-only exact model/firmware lookup engine and synthetic unit tests.\n- [ ] Add sourced records only after evidence review and independent verification.

## Day 4 — Read-only device information
- [x] Define passive DeviceInfo data contract and unknown-state behavior.
- [x] Prohibit automatic probing in the initial release.
- [x] Add a strict parser for the documented, user-supplied diagnostic text format and synthetic fixtures.

## Day 5 — Dashboard prototype
- [x] Build a static RTL status dashboard with conservative browser features.
- [x] Display unknown states honestly and state that the page is not a jailbreak.
- [ ] Verify rendering on physical PS4 browser and desktop browsers.

## Next milestones
- [x] Add schema/policy validation tests and catalogue linting to CI.
- [x] Add documented diagnostic-export parser with positive and negative fixtures.
- [ ] Add desktop UI only after core contracts stabilize.
- [ ] Establish release signing, checksums, and reproducible builds.
- [ ] Consider additional security research only with reproducible evidence, authorization, and a separate technical review.
