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
| Compatibility Evaluator | Classify evidence without converting community claims into confirmed support | Python and C++ resolvers use evidence-gated states |
| HAIDER Core | Own project data contracts and independent host-side components | Initial C++17 foundation exists |
| Diagnostics | Parse user-supplied reports and state unknown values safely | Prototype exists |
| Test Evidence | Validate attributable test reports and reproducibility fields | Record template exists |
| Device Bridge | Future authenticated, read-only status transport | Localhost scaffold only |

## Evidence levels
The research ledger uses explicit confidence and lineage labels:
- `low`: a public claim exists, but primary test artifacts or independent reproduction are absent.
- `medium`: source details are reviewed and independently attributable, but physical-device validation is incomplete.
- `high`: primary, attributable evidence has been independently reviewed and reproduced within a clearly stated hardware/firmware scope.

Lineage is recorded separately:
- `same-source-reference`: two claims are listed on the same underlying reference.
- `not-established`: shared upstream lineage has not been ruled out.
- `independent`: independent provenance has been demonstrated.

A source count alone does not raise confidence when several pages repeat the same upstream claim. The firmware catalogue's `independently-tested` and `reproduced` states additionally require complete attributable test metadata.

## Current PS4 13.52 assessment
Public sources associate PS4 13.02–13.52 with Slopkit and Relapse research. The reviewed public material does not yet provide a complete independent, attributable test record for each console model. HAIDER therefore records this as community-reported research, not verified HAIDER compatibility.

## Explicit exclusions
- No GoldHEN integration, management, activation, or distribution.
- No imported third-party exploit binaries.
- No claim that a research note or successful CI build means a console jailbreak works.
- No automatic device probing until a documented, authenticated, read-only interface is independently reviewed.

## Release criteria
A release claim requires source lineage review, license review, reproducible host tests, exact hardware/firmware evidence, and independent review. Until those gates are met, the project remains a research and diagnostics prototype.
