# Third-Party Source and Artifact Audit — 2026-12-23

## Scope and method

This is a repository-metadata and provenance audit of:
- `eddieygaming/ps4aio`, branch `main`, commit `caf8efbeb078a54dbe1c93b48bccf93569ef9a09`.
- `GoldHEN/GoldHEN`, branch `master`, and its published releases.

The review checked GitHub repository metadata, recursive file trees, commit metadata, README claims, release notes, presence of license files, file sizes, and Git object IDs. It did **not** execute code, download or inspect binary payload contents, perform a static security review of exploit code, or test a console.

## Findings

### 1. eddieygaming/ps4aio

- Public repository: https://github.com/eddieygaming/ps4aio
- Default branch: `main`.
- Repository created: 2026-09-28.
- Latest commit returned by the API at review time: `caf8efbeb078a54dbe1c93b48bccf93569ef9a09`, dated 2026-09-28; commit message: `Add files via upload`.
- The repository API reports no declared license. The complete recursive tree contains no LICENSE, COPYING, or NOTICE file.
- The README describes the project as an offline PS4 host collection and claims a Slopkit Relapse flow for 13.02–13.52, with a 13.52 GoldHEN v2.4b18.11 option.
- The README has a safety section warning that bundled payloads should not be assumed harmless and that results can vary by console/browser/cache. Its contents table mentions credits/attribution, but no corresponding credits section was found in the README inspected.
- The tree contains JavaScript exploit/chain files, firmware patch blobs, and binary payload/HEN assets. Their presence and filenames are not proof of authenticity, safety, authorship, or successful operation.

**License decision:** no license is published in the repository metadata or tree. Treat reuse, modification, redistribution, and bundling as **not authorized unless the relevant copyright holders provide explicit permission or a valid license is added**. A public GitHub repository is not automatically open source.

### 2. GoldHEN/GoldHEN

- Public repository: https://github.com/GoldHEN/GoldHEN
- Repository metadata reports no declared license and the inspected tree contains no LICENSE/COPYING/NOTICE file.
- Its README explicitly says the project source code is currently private.
- The official v2.4b18 release is dated 2024-10-28 and lists supported firmware through 11.00; it does not list 13.52.
- Therefore, a 13.52-specific GoldHEN binary referenced by a third-party host must not be labelled an official upstream v2.4b18 release without independently matching its provenance to an upstream release or commit.

**License/provenance decision:** source-level audit is not possible from the public repository because the source is private. No permission to redistribute or bundle the upstream binary should be inferred from the repository's public visibility.

## Artifact pins from ps4aio

The following are GitHub Git tree blob object IDs and sizes at commit `caf8efbeb078a54dbe1c93b48bccf93569ef9a09`:

| Path | Size (bytes) | Git blob object ID (SHA-1) |
|---|---:|---|
| `relapse/HEN/jb.js` | 100827 | `f2b501d8eca17fdba15f8205d2e257b969778df7` |
| `relapse/HEN/core.js` | 40946 | `e606e5462e2d64cca48dbbc68b1055c18429c339` |
| `relapse/HEN/patches/1352.bin` | 632 | `cb07a2b2340e054f1b823245ccf74cfe47d36839` |
| `relapse/HEN/payload2.bin` | 311744 | `48eb1305151a9a40fe1a9182a1e71eeb52791e79` |
| `relapse/goldhen/goldhen.bin` | 293120 | `b9c254cb5171f82d8824794c184b968e5c604b24` |
| `relapse/goldhen/ps4_offsets.js` | 17022 | `f6f1edea8e2c39e557bb79932c54b143e8b12d0e` |
| `relapse/version-selector.html` | 21653 | `24130b098c8a102197edd08f400da1bf8f420145` |

**Hash limitation:** these are Git blob SHA-1 object IDs, not SHA-256 checksums of downloaded files. They pin the Git objects at the reviewed commit but are not a substitute for independently calculating SHA-256 over the exact downloaded bytes. The GitHub connector used for this audit did not provide binary downloads, so no SHA-256 values are claimed.

## Decision for HAIDER JAILBREAK

1. Do not copy, vendor, mirror, modify, or redistribute ps4aio or GoldHEN code/binaries based only on public availability.
2. Do not execute the third-party host or payloads as part of HAIDER CI or development.
3. Keep the research links, repository commit, file sizes, and Git blob IDs as provenance references only.
4. If reuse is ever considered, first obtain explicit licensing/permission, independently verify upstream attribution, download artifacts through a trusted channel, calculate SHA-256 locally, and conduct a separate security review.
5. Keep HAIDER's firmware catalogue unconfirmed until a lawful, reproducible, independently reviewed validation record exists.

## Conclusion

The public material is useful as a research lead, but its licensing and artifact provenance are insufficient for safe integration into HAIDER. The appropriate outcome is **document and pin; do not import or execute**.
