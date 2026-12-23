#!/usr/bin/env python3
"""Dependency-free structural and policy validator for the firmware catalogue."""

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "data/firmware/catalogue.json"
MODELS = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
EVIDENCE = {"unknown", "researching", "tested", "confirmed"}
VERSION = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")
HTTPS = re.compile(r"^https://[^\s]+$")


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def main():
    try:
        data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return fail(f"cannot read valid JSON: {exc}")

    if not isinstance(data, dict) or set(data) != {"schema_version", "records"}:
        return fail("root must contain only schema_version and records")
    if data["schema_version"] != 1:
        return fail("schema_version must be 1")
    if not isinstance(data["records"], list):
        return fail("records must be an array")

    seen = set()
    for index, record in enumerate(data["records"]):
        where = f"records[{index}]"
        required = {"model", "firmware", "evidence", "source_url", "verified_on"}
        if not isinstance(record, dict) or set(record) != required:
            return fail(f"{where} must contain exactly {sorted(required)}")
        if record["model"] not in MODELS:
            return fail(f"{where}.model is unsupported")
        firmware = record["firmware"]
        if not isinstance(firmware, str) or len(firmware) > 32 or not VERSION.fullmatch(firmware):
            return fail(f"{where}.firmware must be dotted numeric notation")
        if record["evidence"] not in EVIDENCE:
            return fail(f"{where}.evidence is unsupported")

        pair = (record["model"], firmware)
        if pair in seen:
            return fail(f"duplicate model/firmware pair: {pair[0]} {pair[1]}")
        seen.add(pair)

        source = record["source_url"]
        verified = record["verified_on"]
        if not isinstance(source, str) or not isinstance(verified, str):
            return fail(f"{where} source_url and verified_on must be strings")
        if record["evidence"] == "confirmed":
            if not HTTPS.fullmatch(source):
                return fail(f"{where}: confirmed records require an HTTPS source_url")
            try:
                dt.date.fromisoformat(verified)
            except ValueError:
                return fail(f"{where}: confirmed records require verified_on in YYYY-MM-DD format")
        elif source and not HTTPS.fullmatch(source):
            return fail(f"{where}.source_url must be empty or HTTPS")

    print(f"Firmware catalogue valid: {len(data['records'])} record(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
