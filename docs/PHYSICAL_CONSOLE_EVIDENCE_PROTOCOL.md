# Physical console evidence protocol

## Purpose

This protocol defines how HAIDER records a real PS4 observation without claiming that a jailbreak works. It is an evidence-quality and stability workflow, not an exploit, payload, kernel-access, or activation guide.

## Required identity fields

Every submitted record must identify:
- Exact console family: PS4 Fat, PS4 Slim, or PS4 Pro.
- Exact model code as printed on the console label (for example, the CUH family code).
- Firmware version as displayed by the console's system information screen.
- Test date in UTC and a unique test identifier.
- Reviewer identity or accountable project handle.

Do not publish serial numbers, account identifiers, IP addresses, Wi-Fi names, or other personal/device secrets. Redact them from screenshots and logs.

## Observation classes

Use only observations that can be documented without attempting kernel exploitation:
- `system-information`: model family, model code, and firmware as displayed by the console.
- `web-runtime`: whether the console browser can load a specified ordinary HTTPS page.
- `restart-stability`: whether the console returns to its normal system state after an ordinary restart.
- `network-baseline`: whether normal network connectivity is available.
- `crash-observation`: a user-observed crash, with time and non-sensitive description.

These observations do not establish exploit compatibility, kernel privileges, payload execution, or jailbreak activation.

## Evidence quality

A record may be marked independently-tested only when:
1. The original observation is attributable to an exact console model code and firmware.
2. The test method and expected result are documented.
3. The result includes a dated evidence artifact with sensitive data redacted.
4. The reviewer is identified and is not merely repeating the same upstream claim.
5. The evidence link is stable and uses HTTPS.

A second run on the same console is a repeat observation, not independent reproduction. Shared screenshots, copied logs, and mirrors of the same upstream report are one evidence lineage, not independent corroboration.

## Stability reporting

Record baseline state before and after ordinary, non-invasive checks. Report failures as observations, not as proof of a vulnerability. Never label a console stable after jailbreak activation unless such activation was actually performed and independently documented by an authorized test team.

## Acceptance and rejection

Reject records with missing model code, firmware, date, reviewer, unverifiable source, contradictory metadata, or exposed personal secrets. Keep rejected submissions out of the compatibility catalogue.

## Current project status

HAIDER has no verified physical-console test record, no independently confirmed firmware pair, and no validated kernel-privilege evidence. CI tests validate the repository's host-side code only.
