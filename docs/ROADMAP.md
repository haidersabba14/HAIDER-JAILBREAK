# Roadmap

## Project identity
HAIDER JAILBREAK is an independent PS4 project built from zero. It is not a GoldHEN fork, derivative, manager, or activation frontend. GoldHEN is outside this project's scope.

## Phase 1 — Foundation
- [x] Define project identity, mission, scope, and safety boundaries.
- [x] Establish architecture, source layout, and development rules.
- [x] Define module interfaces and data contracts.
- [x] Select C++17 for portable core validation; HTML/CSS for the browser dashboard.
- [x] Add CMake build and GitHub Actions CI.
- [x] Create the first non-invasive core library and unit tests.

## Phase 2 — Firmware catalogue and evidence
- [x] Define JSON Schema and validation contract.
- [x] Add an intentionally empty catalogue; no unsupported compatibility claims.
- [x] Add a read-only exact model/firmware lookup engine and synthetic unit tests.
- [x] Replace vague compatibility labels with explicit unknown, researching, community-reported, independently-tested, and reproduced evidence states.
- [x] Require attributable test metadata before an independent test record can enter the firmware catalogue.
- [x] Expand firmware policy tests for missing reviewers, malformed models, duplicate records, and legacy confirmation labels.
- [x] Define passive DeviceInfo data contract and unknown-state behavior.
- [x] Add a strict parser for documented, user-supplied diagnostic text and synthetic fixtures.
- [x] Collect and document public community references for the reported PS4 13.02–13.52 Slopkit/Relapse research.
- [x] Add a primary raw13g maintainer-status reference while keeping its self-reported hardware claim at low confidence pending independent artifacts.
- [x] Distinguish third-party research claims from HAIDER implementation and hardware validation.
- [x] Review public repository metadata, license presence, release provenance, and Git object pins. No reuse authorized; binary-byte SHA-256 remains unverified.
- [ ] Resolve contradictory public test-status statements using attributable primary evidence.
- [ ] Record exact console model and firmware test evidence; do not mark catalogue entries confirmed without reproducible evidence.
- [ ] Complete static source and license review before considering any third-party reference or reuse.
- [x] Add strict evidence-register validation for URLs, dates, confidence, lineage, and HAIDER validation flags.
- [x] Add negative tests for malformed evidence records and invalid lineage labels.

## Phase 3 — Independent HAIDER components
- [x] Build the non-invasive C++17 core and host-side validation tests.
- [x] Remove the legacy C++ `Confirmed` state; align core compatibility results with evidence-aware community, independent-test, and reproduced states.
- [x] Remove the legacy HEN registry, manager, validator, and related tests from the independent HAIDER project.
- [x] Build the evidence-aware firmware compatibility resolver.
- [x] Make the runtime resolver fail closed on rejected/malformed research claims and incomplete independent-test records.
- [ ] Specify original HAIDER module boundaries and interfaces in detail.
- [x] Add provenance-aware research records with explicit confidence and source-lineage labels (unresolved relationships remain marked unknown).
- [x] Add reproducible test-report ingestion and validation for passive stability records.
- [ ] Develop original components only where technically justified and supported by reproducible evidence.

## Phase 4 — Diagnostics and device validation
- [x] Build the local diagnostic viewer and strict report parser.
- [x] Validate optional CUH model codes against PS4 Fat/Slim/Pro families and reject mismatches.
- [x] Add explicit firmware-source metadata (system-settings or user-entered) to diagnostic reports.
- [x] Include model code and firmware-source metadata in structured Engine v0.5.0 assessment exports.
- [x] Add HAIDER Engine v0.5.0 offline evidence-assessment CLI.
- [x] Integrate the shared engine into Desktop Edition and add JSON assessment export.
- [x] Build the read-only localhost Bridge scaffold.
- [x] Add validated stability-record format and host-side completeness checks.
- [x] Harden stability evidence validation against malformed fields, non-HTTPS links, duplicate IDs, and unsupported active-test labels.
- [x] Require exact console model code, test method, observation, reviewer, and HTTPS evidence for every executed stability record.
- [x] Document a physical-console evidence protocol for passive observations and redaction of sensitive data.
- [x] Document explicit evidence gates for public exploit research, independent compatibility, kernel-privilege claims, and activation/stability claims.
- [ ] Design and independently review authenticated LAN pairing before enabling Wi-Fi connectivity.
- [ ] Implement an authorized, read-only PS4-side status integration.
- [ ] Perform physical-device validation and independent review before any jailbreak release claim.
- [ ] Verify companion app builds and signed release artifacts.
- [x] Add SHA-256 sidecars to Desktop and unsigned iPhone CI artifacts.
- [x] Validate unsigned iPhone IPA ZIP integrity and app-bundle Info.plist during CI.
- [ ] Complete current multi-platform Desktop build and inspect packaged artifacts.
- [x] Refresh iPhone and PS4 web dashboards to remove stale HEN features and show current Bridge limitations.

## Release gates
- [ ] No compatibility claim without source-backed evidence.
- [ ] No "working jailbreak" claim without repeatable physical-device test evidence.
- [ ] No third-party code or binary reuse without provenance and license review.
- [x] Generate SHA-256 sidecar checksums for Desktop and unsigned iPhone CI artifacts.
- [ ] Publish reproducible build instructions and verify downloaded artifact checksums.
- [ ] Complete independent security review before release.

## Current status
Research and diagnostics prototype only; HAIDER Engine v0.5.0 provides offline evidence assessment and the desktop app can export JSON reports. The physical-console evidence protocol and kernel/activation evidence gates are documented, but there are still no attributable physical-console test records, no original exploit chain, no verified jailbreak implementation, no payload execution component, no real-console Bridge connection, and no successful physical-device test.
