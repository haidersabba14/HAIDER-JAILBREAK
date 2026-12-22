# Initial Architecture

```text
HAIDER JAILBREAK
├── apps/
│   ├── ps4-web/          # Browser dashboard; no exploit implementation in v0
│   └── desktop/          # Developer and diagnostics UI
├── core/
│   ├── compatibility/    # Firmware/model capability records
│   ├── device-info/      # Read-only environment data abstractions
│   └── update/           # Verified update metadata design
├── research/
│   ├── notes/            # Research logs and references
│   └── test-cases/       # Authorized, reproducible test plans
├── data/
│   └── firmware/         # Versioned compatibility catalogue
├── docs/
└── tests/
```

## Design rules
- Keep UI separate from core logic.
- Keep compatibility data declarative and version-controlled.
- Make device detection read-only by default.
- Treat external files and payloads as untrusted until verified.
- Record provenance, version, hash, license, and test evidence for dependencies.
- Do not infer exploitability from a firmware number alone.

## Initial firmware record model
- `version`
- `console_models`
- `published_date` (if verified)
- `known_status` (`unknown`, `researched`, `tested`, `confirmed`)
- `evidence[]`
- `last_verified`
- `notes`

No firmware compatibility entries are asserted in this initial scaffold.
