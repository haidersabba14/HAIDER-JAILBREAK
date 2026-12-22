# HAIDER Core Contracts

## Scope
The first core release is a portable C++17 library. It performs pure input validation and data handling only. It does not access the console, memory, kernel, browser exploit surfaces, or system services.

## Public API
- `haider::core::is_valid_version(std::string_view)`: validates a dotted numeric version string.
- `haider::core::DeviceInfo`: passive data structure. Unknown fields must remain explicitly unknown.

## Error and trust model
- Parsing functions must reject malformed input rather than guess.
- Firmware records are data, not proof of exploitability.
- Evidence must carry a source URL and verification date.
- No automatic device probing is part of this release.

## Compatibility policy
A record may be marked `confirmed` only when reproducible evidence exists for the exact console model and firmware, with test conditions and source provenance documented. Otherwise use `unknown`, `researched`, or `tested` accurately.
