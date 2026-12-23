# Firmware detection and compatibility routing

## Input contract
The detector accepts only user-provided diagnostic values: model (PS4 Fat, PS4 Slim, PS4 Pro) and dotted-numeric firmware. It does not query the console, serial number, network, or kernel.

## Evidence states
- confirmed: exact model + exact firmware record with reviewed HTTPS evidence.
- tested: a test record exists but has not passed independent confirmation.
- researching: sources are under review.
- unknown: insufficient evidence.
- community-research-only: community material mentions the firmware but does not prove compatibility for the selected model.

## Routing
The resolver routes to documentation review only: manual-source-review, review-evidence, add-reviewed-evidence, or no-record. It never selects an exploit, payload, or activation sequence.

## Catalogue policy
The catalogue remains empty until an exact model/firmware claim has adequate evidence. This avoids fabricating rows for every firmware version or presenting a community claim as a device test.
