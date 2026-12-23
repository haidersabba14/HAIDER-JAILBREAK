# Firmware Engine

## Purpose
The Firmware Engine performs a deterministic, read-only lookup for an exact
PS4 model and dotted-numeric firmware pair. It does not detect a console
automatically, contact a PS4, run an exploit, load a payload, or modify a
system.

## Decisions
- InvalidInput: malformed firmware input.
- NotListed: no exact model/firmware pair exists in the supplied catalogue.
- Unverified: an entry exists but its evidence state/provenance is incomplete,
  or duplicate entries make the catalogue ambiguous.
- CommunityResearchOnly: a community source reports a claim; this is not a
  model-specific test or proof of jailbreak support.
- IndependentlyTested: a complete, attributable test record exists for the
  exact model/firmware pair. This is not proof that a jailbreak works.
- Reproduced: a complete repeat-test record exists. This is not proof that a
  jailbreak works.

There is no generic Confirmed state. A database label cannot establish
jailbreak functionality. Review source lineage, test conditions, and evidence
independently. Never infer compatibility from a version number.

## Data model
Each record contains a console model (Fat/Slim/Pro), exact firmware string,
evidence state, HTTPS source URL, and verification date. Independent-test and
reproduced states also require test ID, console model code, test method,
result summary, and reviewer attribution. The initial catalogue intentionally
contains no device-verified records. Synthetic test records are not real
compatibility claims.

## Current limitation
The engine receives model and firmware as inputs. Automatic device detection
is not implemented. The Bridge is a localhost-only status scaffold and does
not communicate with a PS4.
