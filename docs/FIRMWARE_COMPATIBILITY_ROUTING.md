# Firmware detection and compatibility routing

## Input contract

The resolver accepts user-provided values only:
- Model: PS4 Fat, PS4 Slim, or PS4 Pro.
- Firmware: dotted numeric notation such as 13.52.
- Optional CUH model code, validated against the selected family (10xx–12xx Fat, 20xx–22xx Slim, 70xx–72xx Pro).
- Optional firmware source label: `system-settings` or `user-entered`.

The parser does not inspect the console. The firmware-source label is an assertion supplied by the user, not an independently authenticated reading.

It does not probe the console, read serial numbers, inspect memory, access the kernel, or infer the firmware from network traffic.

## Evidence states

| State | Meaning |
|---|---|
| unknown | No sufficient source record. |
| researching | A source is being reviewed. |
| community-reported | A community page or project makes a claim. |
| independently-tested | An attributable test record exists with exact console model code, method, result, reviewer, date, and HTTPS evidence. |
| reproduced | A repeat test record exists. Independent review is still required before public support claims. |

There is deliberately no `confirmed` state. A compatibility database cannot prove that a jailbreak is working merely by storing a label.

## Routing

The resolver routes only to documentation actions:
- `manual-source-review`
- `review-evidence`
- `add-reviewed-evidence`
- `no-record`

It never selects an exploit, payload, loader, or activation sequence.

The resolver fails closed:
- only `community-documented` and `community-reported` research claims can appear as community-only evidence;
- rejected, unknown-status, malformed, or non-HTTPS claims are ignored;
- exact catalogue records must use a known evidence state and valid source metadata;
- independent/reproduced records require a valid CUH model code matching the recorded family, and the user's supplied code must match that exact code before the record is applied;
- `independently-tested` and `reproduced` records are rejected unless all required test identifiers, reviewer details, model code, method, result, date, and HTTPS evidence are present.

These runtime checks complement the standalone catalogue and research-register validators; they do not replace human review.

## Catalogue policy

The catalogue remains empty until exact model/firmware evidence is reviewed. Community references are kept in the research ledger and are never converted into model-specific hardware results.

For independently-tested and reproduced records, the validator requires:
- exact PS4 family and firmware;
- console model code;
- test identifier and date;
- documented test method and result summary;
- reviewer attribution;
- HTTPS evidence link.

These requirements describe passive documentation and review. They do not authorize or implement exploit execution.
