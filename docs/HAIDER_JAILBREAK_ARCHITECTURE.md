# HAIDER JAILBREAK — Independent Architecture

## Identity
HAIDER JAILBREAK is an independent PS4 research and development project built from zero. It is not a fork, derivative, manager, or activation frontend for another jailbreak project. GoldHEN is explicitly outside the project's scope.

## Design principles
1. Evidence before compatibility claims.
2. Original implementation, not copied binaries or opaque bundles.
3. Firmware and hardware model are separate compatibility dimensions.
4. Unknown is a valid state; missing evidence must never be presented as success.
5. Every test record must be attributable, reproducible, and clearly scoped.
6. Diagnostics must be non-destructive by default.

## Proposed modules
| Module | Responsibility | Current state |
|---|---|---|
| Research Ledger | Track public claims, primary sources, lineage, dates, and confidence | Partial |
| Firmware Catalogue | Store model/firmware records with evidence references | Schema and validator exist; verified records pending |
| Compatibility Evaluator | Classify evidence without converting community claims into confirmed support | Host-side resolver exists |
| HAIDER Core | Own project data contracts and independent host-side components | Initial C++17 foundation exists |
| Diagnostics | Parse user-supplied reports and state unknown values safely | Prototype exists |
| Test Evidence | Validate attributable test reports and reproducibility fields | Record template exists |
| Device Bridge | Future authenticated, read-only status transport | Localhost scaffold only |

## Evidence levels
- unreviewed: source captured but not assessed.
- community_claim: maintainer or community compatibility claim.
- source_correlated: multiple references agree, but may share upstream lineage.
- independently_tested: attributable test record with exact hardware and firmware.
- reproduced: independent repeat test confirms the reported result.

A source count alone does not raise confidence when several pages repeat the same upstream claim.

## Current PS4 13.52 assessment
Public sources associate PS4 13.02–13.52 with Slopkit and Relapse research. The reviewed public material does not yet provide a complete independent, attributable test record for each console model. HAIDER therefore records this as community-reported research, not verified HAIDER compatibility.

## Explicit exclusions
- No GoldHEN integration, management, activation, or distribution.
- No imported third-party exploit binaries.
- No claim that a research note or successful CI build means a console jailbreak works.
- No automatic device probing until a documented, authenticated, read-only interface is independently reviewed.

## Release criteria
A release claim requires source lineage review, license review, reproducible host tests, exact hardware/firmware evidence, and independent review. Until those gates are met, the project remains a research and diagnostics prototype.
