# Initial Architecture

```text
HAIDER JAILBREAK
├── apps/
│   ├── ps4-web/          # Research dashboard; no exploit launcher
│   ├── iphone/           # Companion dashboard prototype
│   └── desktop/          # Developer and diagnostics UI
├── core/
│   ├── compatibility/    # Evidence-aware firmware/model lookup
│   └── device-info/      # Read-only environment data abstractions
├── bridge/               # Localhost-only read-only API scaffold
├── research/              # Source lineage, claims, and test evidence
├── data/
│   ├── firmware/         # Validated compatibility catalogue
│   └── stability/        # Passive observation records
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
- Do not convert community claims into device-test results.
- GoldHEN and third-party HEN integration or activation are outside project scope.

## Firmware evidence states
- unknown
- researching
- community-reported
- independently-tested
- reproduced

There is no generic confirmed state. Independent states require attributable
test metadata and still do not establish jailbreak functionality.
