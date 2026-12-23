# Stability Test Records

Store one JSON file per authorized, non-destructive observation in this directory.
Use `record.template.json` as the shape reference. Do not include account tokens,
serial numbers, console IDs, network credentials, or other secrets.

Allowed test types are passive observations only: `passive-status`,
`reboot-observation`, and `dashboard-render`. This record format does not
test or prove jailbreak, kernel exploit, payload, or GoldHEN activation.

Any executed result (`pass`, `fail`, or `inconclusive`) requires the exact
console model code, a documented test method, at least one observation, an HTTPS
evidence link, and a reviewer name. A `not-run` template may leave those fields
empty. The validator checks record completeness and consistency, not the truth
of the observation. Physical stability testing has not been performed by HAIDER.

## Importing a record

Use the importer to add a user-supplied JSON report after validation:

```sh
python3 scripts/ingest_stability_record.py path/to/passive-record.json
```

The importer checks the same schema as CI, rejects duplicate IDs and invalid existing records, and writes only into this directory. It never connects to a console.