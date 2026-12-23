#!/usr/bin/env python3
"""Validate GoldHEN provenance metadata only; never downloads or executes payloads."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "data/goldhen/registry.json"
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9A-Za-z]+)+$")
FIRMWARE_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)+$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
STATUSES = {"upstream-release", "community-reported", "research-only", "rejected"}


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def main():
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return fail(f"cannot read valid registry JSON: {exc}")
    if not isinstance(data, dict) or set(data) != {"schema_version", "records"}:
        return fail("root must contain only schema_version and records")
    if data["schema_version"] != 1 or not isinstance(data["records"], list):
        return fail("schema_version must be 1 and records must be an array")

    seen = set()
    required = {"id", "version", "firmware", "status", "source_url", "upstream_url",
                "artifact_sha256", "haider_verified", "notes"}
    for i, record in enumerate(data["records"]):
        where = f"records[{i}]"
        if not isinstance(record, dict) or set(record) != required:
            return fail(f"{where} has invalid fields")
        if not isinstance(record["id"], str) or not ID_RE.fullmatch(record["id"]) or record["id"] in seen:
            return fail(f"{where}.id is invalid or duplicated")
        seen.add(record["id"])
        if not isinstance(record["version"], str) or not VERSION_RE.fullmatch(record["version"]):
            return fail(f"{where}.version is invalid")
        if not isinstance(record["firmware"], list) or not record["firmware"]:
            return fail(f"{where}.firmware must be a non-empty array")
        if any(not isinstance(v, str) or not FIRMWARE_RE.fullmatch(v) for v in record["firmware"]):
            return fail(f"{where}.firmware contains an invalid version")
        if record["status"] not in STATUSES:
            return fail(f"{where}.status is unsupported")
        for field in ("source_url", "upstream_url"):
            value = record[field]
            if not isinstance(value, str) or not value.startswith("https://"):
                return fail(f"{where}.{field} must be HTTPS")
        digest = record["artifact_sha256"]
        if digest is not None and (not isinstance(digest, str) or not SHA256_RE.fullmatch(digest)):
            return fail(f"{where}.artifact_sha256 must be null or a lowercase SHA-256")
        if type(record["haider_verified"]) is not bool:
            return fail(f"{where}.haider_verified must be boolean")
        if record["haider_verified"] and (record["status"] != "upstream-release" or digest is None):
            return fail(f"{where}: HAIDER verification requires upstream-release status and SHA-256")
        if not isinstance(record["notes"], str) or not record["notes"].strip():
            return fail(f"{where}.notes must be non-empty")

    print(f"GoldHEN provenance registry valid: {len(data['records'])} record(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
