# Diagnostic Export Format v1

The parser accepts only user-supplied UTF-8-compatible plain text, up to 4096 bytes. It does not connect to a console, inspect memory, execute commands, or change settings.

## Supported fields

```ini
# Optional comment
model=PS4 Fat
firmware=11.00
```

- `model`: exactly `PS4 Fat`, `PS4 Slim`, or `PS4 Pro`.
- `firmware`: dotted numeric version, for example `11.00`.
- Either field may be omitted; omitted values remain explicitly unknown.
- Blank lines and lines beginning with `#` are ignored.
- Duplicate keys, unknown keys, malformed lines, empty values, unsupported models, and invalid versions are rejected.

This format is a project-defined input format, not an official Sony export format. Values are user-provided and are not independently authenticated. A parsed report is not proof of firmware compatibility or jailbreak capability.
