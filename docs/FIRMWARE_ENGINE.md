# Firmware Engine

## Purpose
The Firmware Engine performs a deterministic, read-only lookup for an exact
PS4 model and dotted-numeric firmware pair. It does not detect a console
automatically, contact a PS4, run an exploit, load a payload, or modify a
system.

## Decisions
- `InvalidInput`: malformed firmware input.
- `NotListed`: no exact model/firmware pair exists in the supplied catalogue.
- `Unverified`: an entry exists but its evidence state/provenance is incomplete,
  or duplicate entries make the catalogue ambiguous.
- `Confirmed`: the catalogue maintainer marked the exact pair Confirmed and
  supplied a source URL and verification date.

A Confirmed result is a catalogue assertion, not a guarantee that a jailbreak
works on a particular console. Review the cited primary evidence and test
conditions independently. Never infer compatibility from a version number.

## Data model
Each record contains a console model (Fat/Slim/Pro), exact firmware string,
evidence state, source URL, and verification date. The initial catalogue
intentionally contains no confirmed records. Synthetic test records are used
only to exercise the lookup logic and are not real compatibility claims.

## Current limitation
The engine receives model and firmware as inputs. Automatic device detection
is not implemented. The iPhone/PS4 Bridge is not implemented.
