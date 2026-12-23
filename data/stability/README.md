# Stability Test Records

Store one JSON file per authorized, non-destructive observation in this directory.
Use `record.template.json` as the shape reference. Do not include account tokens,
serial numbers, console IDs, network credentials, or other secrets.

Allowed test types are passive observations only: `passive-status`,
`reboot-observation`, and `dashboard-render`. This record format does not
test or prove jailbreak, kernel exploit, payload, or GoldHEN activation.

A `pass` result requires at least one HTTPS evidence link and a reviewer name.
The validator checks record completeness and consistency, not the truth of the
observation. Physical stability testing has not been performed by HAIDER.
