#!/usr/bin/env python3
"""Strict validator for evidence-labelled PS4 model/firmware records."""
import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "data/firmware/catalogue.json"
MODELS = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
EVIDENCE = {"unknown", "researching", "community-reported", "independently-tested", "reproduced"}
VERSION = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")
MODEL_CODE = re.compile(r"^CUH-([0-9]{4})[A-Z]?$")
REQUIRED = {"model", "firmware", "evidence", "source_url", "verified_on"}
OPTIONAL = {"test_id", "console_model_code", "test_method", "result_summary", "reviewer"}
FIELDS = REQUIRED | OPTIONAL


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def https_url(value):
    if not isinstance(value, str) or not value:
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme == "https" and bool(parsed.netloc) and not any(c.isspace() for c in value)
    except ValueError:
        return False


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def valid_date(value):
    if not isinstance(value, str):
        return False
    try:
        dt.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def model_family(model_code):
    match = MODEL_CODE.fullmatch(model_code) if isinstance(model_code, str) else None
    if not match:
        return None
    prefix = int(match.group(1)[:2])
    if 10 <= prefix <= 12:
        return "PS4 Fat"
    if 20 <= prefix <= 22:
        return "PS4 Slim"
    if 70 <= prefix <= 72:
        return "PS4 Pro"
    return None


def main():
    try:
        data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return fail(f"cannot read valid JSON: {exc}")

    if not isinstance(data, dict) or set(data) != {"schema_version", "records"}:
        return fail("root must contain only schema_version and records")
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        return fail("schema_version must be integer 1")
    if not isinstance(data["records"], list):
        return fail("records must be an array")

    seen = set()
    for index, record in enumerate(data["records"]):
        where = f"records[{index}]"
        if not isinstance(record, dict) or not REQUIRED.issubset(record) or set(record) - FIELDS:
            return fail(f"{where} has missing or unknown fields")
        if not isinstance(record["model"], str) or record["model"] not in MODELS:
            return fail(f"{where}.model is unsupported")
        firmware = record["firmware"]
        if not isinstance(firmware, str) or len(firmware) > 32 or not VERSION.fullmatch(firmware):
            return fail(f"{where}.firmware must be dotted numeric notation")
        if not isinstance(record["evidence"], str) or record["evidence"] not in EVIDENCE:
            return fail(f"{where}.evidence is unsupported")

        pair = (record["model"], firmware)
        if pair in seen:
            return fail(f"duplicate model/firmware pair: {pair[0]} {pair[1]}")
        seen.add(pair)

        source = record["source_url"]
        verified = record["verified_on"]
        if record["evidence"] in {"community-reported", "independently-tested", "reproduced"}:
            if not https_url(source):
                return fail(f"{where}: evidence requires an HTTPS source_url")
        elif source != "" and not https_url(source):
            return fail(f"{where}.source_url must be empty or HTTPS")

        if record["evidence"] in {"independently-tested", "reproduced"}:
            for field in ("test_id", "console_model_code", "test_method", "result_summary", "reviewer"):
                if not nonempty(record.get(field)):
                    return fail(f"{where}: {record['evidence']} requires {field}")
            if model_family(record["console_model_code"]) != record["model"]:
                return fail(f"{where}.console_model_code does not match model family")
            if not valid_date(verified):
                return fail(f"{where}: {record['evidence']} requires verified_on YYYY-MM-DD")
        elif verified != "" and not valid_date(verified):
            return fail(f"{where}.verified_on must be empty or YYYY-MM-DD")

    print(f"Firmware catalogue valid: {len(data['records'])} record(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
