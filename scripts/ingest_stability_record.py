#!/usr/bin/env python3
"""Import a validated passive stability record; never contacts or probes a console."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD_DIR = ROOT / "data/stability"
MAX_INPUT_BYTES = 32 * 1024

# Keep the importer and CI validator on the same validation contract.
sys.path.insert(0, str(ROOT / "scripts"))
from validate_stability_records import validate  # noqa: E402


def ingest_record(source_path, destination_dir=RECORD_DIR):
    source = Path(source_path)
    try:
        raw = source.read_bytes()
    except OSError as exc:
        raise ValueError(f"Cannot read source report: {exc}") from exc
    if not raw or len(raw) > MAX_INPUT_BYTES:
        raise ValueError(f"Input must contain between 1 and {MAX_INPUT_BYTES} bytes.")
    try:
        record = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Source must be valid UTF-8 JSON: {exc}") from exc

    error = validate(record, source.name)
    if error:
        raise ValueError(error)

    destination = Path(destination_dir)
    destination.mkdir(parents=True, exist_ok=True)

    for existing_path in sorted(destination.glob("*.json")):
        if existing_path.name == "record.template.json":
            continue
        try:
            existing = json.loads(existing_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"Existing record {existing_path.name} is invalid: {exc}") from exc
        existing_error = validate(existing, existing_path.name)
        if existing_error:
            raise ValueError(existing_error)
        if existing["test_id"] == record["test_id"]:
            raise ValueError(f"Duplicate test_id: {record['test_id']}")

    target = destination / f"{record['test_id']}.json"
    try:
        with target.open("x", encoding="utf-8", newline="\n") as handle:
            json.dump(record, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    except FileExistsError as exc:
        raise ValueError(f"Destination already exists: {target.name}") from exc
    except OSError:
        target.unlink(missing_ok=True)
        raise
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", help="Path to a user-supplied passive stability JSON report")
    args = parser.parse_args()
    try:
        target = ingest_record(args.report)
    except (OSError, ValueError) as exc:
        print(f"NOT IMPORTED: {exc}", file=sys.stderr)
        return 1
    print(f"IMPORTED: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
