# HAIDER Jailbreak Capability Matrix and Safe Validation Plan

Reviewed: 2026-12-23

This document maps the requested capabilities to the current repository state. It deliberately separates passive diagnostics and evidence management from exploit execution. No exploit chain, kernel payload, or payload runner is implemented here.

## Capability matrix

| Requested capability | Current state | Safe engineering scope | Acceptance evidence |
|---|---|---|---|
| Compatible vulnerability discovery | Public community research exists for Slopkit/Relapse on 13.02–13.52; not HAIDER-validated | Maintain sourced evidence records, provenance, license review, and exact firmware/model notes | Source URL, review date, commit/artifact identity, independent reviewer; community claims remain unconfirmed |
| Kernel exploit | Not implemented | Document threat model and record externally published research at a high level; no exploit chain or kernel compromise implementation | No HAIDER kernel-access claim without a separately authorized, independently reviewed hardware assessment |
| Payload loader | Not implemented | Build a passive artifact inventory/metadata viewer only; never execute downloaded binaries | File identity, origin, license, byte-level SHA-256, signature/provenance result, and explicit non-execution label |
| GoldHEN integration | Not implemented | Provide a compatibility/provenance registry and a manager UI that reports source/version/status; do not inject, load, or activate HEN | Exact upstream release/commit provenance, license review, firmware evidence, and physical test report |
| Firmware detection | Partial: strict user-supplied diagnostic parser and exact read-only catalogue lookup exist | Keep manual import as the current input source; automatic console probing is not implemented | Valid/invalid parser tests, exact model+firmware lookup tests, unknown state on missing evidence |
| Stability tests | No physical-console stability test exists | Add repeatable, non-destructive test-record format and host-side validation for completeness/consistency | Dated device/model/firmware record, test conditions, reboot/retest outcomes, logs with secrets removed, independent review |

## Current implementation facts

- The Firmware Engine is a read-only lookup. It does not detect a console or contact a PS4.
- Device information currently comes from a user-provided diagnostic text file; no automatic probing is enabled.
- The firmware catalogue is intentionally empty. No firmware pair is HAIDER-confirmed.
- The PS4 Bridge is localhost-only and reports `not_connected`; it is not a console-side service.
- The Web Edition is a research dashboard, not a jailbreak launcher.
- The iPhone Edition is a dashboard prototype; its unsigned IPA is not directly installable without signing.
- No original HAIDER exploit, kernel payload, activation chain, GoldHEN loader, or physical console validation exists.

## Stability test record template

Use this only for authorized, non-destructive observations. Do not include account tokens, console identifiers that are not needed, or other secrets.

```json
{
  "schema_version": 1,
  "test_id": "replace-with-unique-id",
  "date_utc": "YYYY-MM-DD",
  "console_model": "PS4 Fat | PS4 Slim | PS4 Pro",
  "firmware": "x.y.z",
  "test_type": "passive-status | reboot-observation | dashboard-render",
  "environment": {
    "network": "offline | local-network",
    "power_state": "stable",
    "notes": ""
  },
  "observations": [],
  "result": "not-run | pass | fail | inconclusive",
  "reviewer": "",
  "evidence_links": []
}
```

A record is not proof of jailbreak compatibility. Repeated successful passive checks do not prove kernel exploit reliability.

## Release gates

1. Do not turn community-reported compatibility into a confirmed catalogue record.
2. Do not import third-party binaries until byte-level hashes, provenance, license obligations, and notices are verified.
3. Keep the current Bridge loopback-only until authenticated pairing and a threat-model review are complete.
4. Require repeatable, non-destructive evidence and independent review before publishing stability claims.
5. Label every unavailable capability as unavailable; never use UI labels that imply a jailbreak is active when it is not.
