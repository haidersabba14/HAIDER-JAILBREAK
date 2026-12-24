# Kernel and activation evidence gates

## Current status

HAIDER JAILBREAK does not currently implement an original exploit, kernel privilege transition, payload runner, or independent activation chain. No successful physical-console activation has been verified.

This document defines the evidence required before the project can make those claims. It does not provide exploit code, payloads, offsets, or instructions for obtaining kernel access.

## Gate A: public vulnerability research

Required before a research claim is considered:
- Primary upstream source and immutable revision reference.
- Affected platform and exact firmware scope stated by the source.
- Clear distinction between a vulnerability report, a proof of concept, and a working console implementation.
- Source lineage review to identify forks, mirrors, shared contributors, and copied claims.
- License and redistribution review for any referenced project or artifact.

Passing this gate means only that a public research claim is documented.

## Gate B: independent compatibility evidence

Required before listing an exact model/firmware pair as independently tested:
- Exact console model code and firmware captured from system information.
- Attributable test identifier, date, method, result, reviewer, and HTTPS evidence.
- Evidence that the observation was made on physical hardware.
- Independent review that is not simply repeating the source maintainer's statement.

Passing this gate does not prove kernel privileges or jailbreak activation.

## Gate C: kernel-privilege claim

A kernel-privilege claim must not be inferred from a browser page, a successful HTTP request, a UI animation, a process exit code, or CI success. It requires independently reviewed, platform-appropriate evidence from an authorized test environment. HAIDER currently has no such evidence and makes no kernel-access claim.

## Gate D: activation and stability claim

A working activation claim requires an independently reproducible end-to-end result on the exact supported hardware and firmware, with a documented success criterion and a stability record. A launcher page or third-party host is not an HAIDER implementation.

## Release rule

Until all applicable gates are met, the public status must remain research/prototype/unverified. Do not change any status to confirmed or working based on community claims alone.
