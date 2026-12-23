# PS4JB Third-Party Source Review

Reviewed: 2026-12-23

## Candidate source

- Repository: https://github.com/X-F1REBALL-X/ps4jb
- Hosted page: https://x-f1reball-x.github.io/ps4jb/
- License: AGPL-3.0 (repository includes a LICENSE file).
- Attribution: repository NOTICE describes third-party exploit assets and credits upstream projects/authors. Preserve the full NOTICE and all upstream license texts if any permitted reuse is ever considered.
- Related upstream project: https://github.com/ArabPixel/WebKitty

## What the project claims

Its README describes a browser-hosted PS4 jailbreak project and lists firmware coverage that includes 13.52, with a Slopkit/Relapse path. These are statements made by that project, not independent HAIDER test results. The existence of a hosted page or a binary file does not establish safety, authenticity, or compatibility with a particular console.

## Review decision

This repository is a research reference only. No files or binaries have been copied into HAIDER, executed, or integrated. This note does not provide operational exploit or payload instructions.

Before any future reuse, a reviewer must:
1. Review the exact commit and all applicable AGPL-3.0 and upstream license obligations.
2. Preserve LICENSE, NOTICE, copyright headers, and required source-offer/source-publication obligations.
3. Establish byte-level SHA-256 hashes from the exact downloaded artifacts; Git blob object IDs are not substitutes for file SHA-256.
4. Verify artifact provenance against upstream commits/releases and document any unexplained binary.
5. Conduct a static safety review in an isolated research environment; do not run unknown binaries on a daily-use console.
6. Obtain independent review and authorized hardware test evidence before making any compatibility claim.

## HAIDER status

- Source reviewed at repository metadata/README/license/notice level: yes.
- Full static code audit: no.
- Binary execution or hardware test: no.
- Code or binary imported into HAIDER: no.
- HAIDER compatibility confirmed: no.

## Related HAIDER records

- [13.52 exploit research](EXPLOIT_RESEARCH_13_52.md)
- [Third-party audit](THIRD_PARTY_AUDIT_2026-12-23.md)
- [Artifact pins](artifact-pins.json)
- [Capability matrix and validation plan](../docs/CAPABILITY_MATRIX_AND_VALIDATION.md)
