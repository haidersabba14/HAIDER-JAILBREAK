#!/usr/bin/env python3
"""Validate the research evidence register without executing or downloading artifacts."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "research/evidence.json"
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HTTPS_RE = re.compile(r"^https://[^\\s]+$")
STATUSES = {"community-documented", "community-reported", "independently-verified", "rejected"}
SOURCE_TYPES = {"third-party-project", "secondary-report", "community-reference", "official-upstream"}


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def main():
    try:
        data = json.loads(REGISTER.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return fail(f"cannot read valid evidence JSON: {exc}")
    expected_root = {"schema_version", "reviewed_on", "scope", "claims", "haider_validation"}
    if not isinstance(data, dict) or set(data) != expected_root:
        return fail("invalid evidence register root fields")
    if data["schema_version"] != 1 or not isinstance(data["claims"], list):
        return fail("schema_version must be 1 and claims must be an array")

    seen = set()
    required = {"id", "claim", "status", "source_url", "source_type", "review_note"}
    for i, item in enumerate(data["claims"]):
        if not isinstance(item, dict) or set(item) != required:
            return fail(f"claims[{i}] has invalid fields")
        if not isinstance(item["id"], str) or not ID_RE.fullmatch(item["id"]) or item["id"] in seen:
            return fail(f"claims[{i}] has invalid or duplicate id")
        seen.add(item["id"])
        if item["status"] not in STATUSES or item["source_type"] not in SOURCE_TYPES:
            return fail(f"claims[{i}] has unsupported status or source_type")
        if not isinstance(item["source_url"], str) or not HTTPS_RE.fullmatch(item["source_url"]):
            return fail(f"claims[{i}] requires an HTTPS source_url")
        for field in ("claim", "review_note"):
            if not isinstance(item[field], str) or not item[field].strip():
                return fail(f"claims[{i}].{field} must be non-empty")

    validation = data["haider_validation"]
    flags = {"original_exploit_implemented", "payload_implemented", "activation_chain_implemented", "physical_console_tested", "firmware_catalogue_confirmed"}
    if not isinstance(validation, dict) or set(validation) != flags or any(type(v) is not bool for v in validation.values()):
        return fail("haider_validation must contain five explicit boolean status fields")
    print(f"Research evidence register valid: {len(data['claims'])} claim(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
