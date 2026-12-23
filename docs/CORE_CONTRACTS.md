# HAIDER Core Contracts

## Scope
The first core release is a portable C++17 library. It performs pure input
validation and data handling only. It does not access the console, memory,
kernel, browser exploit surfaces, or system services.

## Public API
- `haider::core::is_valid_version(std::string_view)`: validates a dotted numeric version string.
- `haider::core::DeviceInfo`: passive data structure. Unknown fields must remain explicitly unknown.
- `haider::core::evaluate_firmware(...)`: exact model/firmware lookup with evidence-gated result states.

## Error and trust model
- Parsing functions must reject malformed input rather than guess.
- Firmware records are data, not proof of exploitability.
- Community records require HTTPS source provenance.
- Independent-test and reproduced records require a test ID, exact console model code, method, result summary, reviewer, date, and HTTPS evidence.
- No automatic device probing is part of this release.

## Compatibility policy
The core has no generic confirmed state. It distinguishes unverified,
community-reported, independently-tested, and reproduced records. Even an
independent passive test record does not prove that a jailbreak or exploit
works.
