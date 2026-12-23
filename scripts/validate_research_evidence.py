#!/usr/bin/env python3
"""Validate the public research evidence register; never executes or downloads artifacts."""
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "research/evidence.json"
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
STATUSES = {"community-documented", "community-reported", "independently-verified", "rejected"}
SOURCE_TYPES = {"third-party-project", "secondary-report", "community-reference", "official-upstream"}
CONFIDENCE_LEVELS = {"low", "moderate", "high"}
LINEAGE_STATUSES = {"not-established", "same-source-reference", "shared-upstream-confirmed", "independent-source-confirmed"}
ROOT_FIELDS = {"schema_version", "reviewed_on", "scope", "claims", "haider_validation"}
CLAIM_FIELDS = {"id", "claim", "status", "source_url", "source_type", "review_note", "confidence", "lineage_status"}
VALIDATION_FLAGS = {
    "original_exploit_implemented", "payload_implemented",
    "activation_chain_implemented", "physical_console_tested",
    "firmware_catalogue_confirmed",
}


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def non_empty_string(value):
    return isinstance(value, str) and bool(value.strip())


def valid_https_url(value):
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme == "https" and bool(parsed.netloc) and not any(c.isspace() for c in value)
    except ValueError:
        return False


def main():
    try:
        data = json.loads(REGISTER.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return fail(f"cannot read valid evidence JSON: {exc}")

    if not isinstance(data, dict) or set(data) != ROOT_FIELDS:
        return fail("invalid evidence register root fields")
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        return fail("schema_version must be integer 1")
    try:
        date.fromisoformat(data["reviewed_on"])
    except (TypeError, ValueError):
        return fail("reviewed_on must be an ISO date (YYYY-MM-DD)")
    if not non_empty_string(data["scope"]):
        return fail("scope must be a non-empty string")
    if not isinstance(data["claims"], list):
        return fail("claims must be an array")

    seen = set()
    for index, item in enumerate(data["claims"]):
        if not isinstance(item, dict) or set(item) != CLAIM_FIELDS:
            return fail(f"claims[{index}] has invalid fields")
        claim_id = item["id"]
        if not isinstance(claim_id, str) or not ID_RE.fullmatch(claim_id) or claim_id in seen:
            return fail(f"claims[{index}] has invalid or duplicate id")
        seen.add(claim_id)
        if not isinstance(item["status"], str) or item["status"] not in STATUSES:
            return fail(f"claims[{index}] has unsupported status")
        if not isinstance(item["source_type"], str) or item["source_type"] not in SOURCE_TYPES:
            return fail(f"claims[{index}] has unsupported source_type")
        if not isinstance(item["confidence"], str) or item["confidence"] not in CONFIDENCE_LEVELS:
            return fail(f"claims[{index}] has unsupported confidence")
        if not isinstance(item["lineage_status"], str) or item["lineage_status"] not in LINEAGE_STATUSES:
            return fail(f"claims[{index}] has unsupported lineage_status")
        if not valid_https_url(item["source_url"]):
            return fail(f"claims[{index}] requires an absolute HTTPS source_url")
        for field in ("claim", "review_note"):
            if not non_empty_string(item[field]):
                return fail(f"claims[{index}].{field} must be non-empty")

    validation = data["haider_validation"]
    if not isinstance(validation, dict) or set(validation) != VALIDATION_FLAGS:
        return fail("haider_validation must contain all five explicit boolean fields")
    if any(type(value) is not bool for value in validation.values()):
        return fail("all haider_validation values must be booleans")

    print(f"Research evidence register valid: {len(data['claims'])} claim(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
