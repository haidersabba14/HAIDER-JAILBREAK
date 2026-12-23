#!/usr/bin/env python3
"""Validate passive, non-destructive device observation records only."""
import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
RECORD_DIR = ROOT / "data/stability"
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FW_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)+$")
MODELS = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
TEST_TYPES = {"passive-status", "reboot-observation", "dashboard-render"}
RESULTS = {"not-run", "pass", "fail", "inconclusive"}
FIELDS = {
    "schema_version", "test_id", "date_utc", "console_model", "console_model_code",
    "firmware", "test_type", "test_method", "environment", "observations",
    "result", "reviewer", "evidence_links",
}


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def valid_https_url(value):
    if not isinstance(value, str) or not value:
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme == "https" and bool(parsed.netloc) and not any(c.isspace() for c in value)
    except ValueError:
        return False


def validate(record, filename):
    if not isinstance(record, dict) or set(record) != FIELDS:
        return f"{filename}: invalid root fields"
    if type(record["schema_version"]) is not int or record["schema_version"] != 1:
        return f"{filename}: schema_version must be integer 1"
    if not isinstance(record["test_id"], str) or not ID_RE.fullmatch(record["test_id"]):
        return f"{filename}: invalid test_id"
    if not isinstance(record["date_utc"], str):
        return f"{filename}: date_utc must be YYYY-MM-DD"
    try:
        dt.date.fromisoformat(record["date_utc"])
    except ValueError:
        return f"{filename}: date_utc must be YYYY-MM-DD"
    if not isinstance(record["console_model"], str) or record["console_model"] not in MODELS:
        return f"{filename}: unsupported console_model"
    if not isinstance(record["firmware"], str) or not FW_RE.fullmatch(record["firmware"]):
        return f"{filename}: invalid firmware"
    if not isinstance(record["test_type"], str) or record["test_type"] not in TEST_TYPES:
        return f"{filename}: unsupported test_type"
    if not isinstance(record["result"], str) or record["result"] not in RESULTS:
        return f"{filename}: unsupported result"
    model_code = record["console_model_code"]
    method = record["test_method"]
    if not isinstance(model_code, str) or len(model_code) > 64:
        return f"{filename}: console_model_code must be text up to 64 chars"
    if not isinstance(method, str) or len(method) > 500:
        return f"{filename}: test_method must be text up to 500 chars"
    if record["result"] != "not-run":
        if not model_code.strip():
            return f"{filename}: executed tests require console_model_code"
        if not method.strip():
            return f"{filename}: executed tests require test_method"

    env = record["environment"]
    if not isinstance(env, dict) or set(env) != {"network", "power_state", "notes"}:
        return f"{filename}: invalid environment"
    if not isinstance(env["network"], str) or env["network"] not in {"offline", "local-network"}:
        return f"{filename}: invalid network value"
    if not isinstance(env["power_state"], str) or env["power_state"] not in {"stable", "unstable", "unknown"}:
        return f"{filename}: invalid power_state value"
    if not isinstance(env["notes"], str) or len(env["notes"]) > 1000:
        return f"{filename}: environment notes must be text up to 1000 chars"
    observations = record["observations"]
    if not isinstance(observations, list) or any(not isinstance(x, str) or not x.strip() or len(x) > 2000 for x in observations):
        return f"{filename}: observations must be non-empty strings up to 2000 chars"
    if not isinstance(record["reviewer"], str) or len(record["reviewer"]) > 200:
        return f"{filename}: reviewer must be text up to 200 chars"
    links = record["evidence_links"]
    if not isinstance(links, list) or any(not valid_https_url(link) for link in links):
        return f"{filename}: evidence_links must contain absolute HTTPS URLs only"
    if len(set(links)) != len(links):
        return f"{filename}: duplicate evidence links"
    if record["result"] != "not-run":
        if not observations:
            return f"{filename}: executed tests require at least one observation"
        if not links or not record["reviewer"].strip():
            return f"{filename}: executed tests require evidence_links and reviewer"
    return None


def main():
    if not RECORD_DIR.exists():
        print("No stability records directory.")
        return 0
    files = sorted(path for path in RECORD_DIR.glob("*.json") if path.name != "record.template.json")
    seen_ids = set()
    for path in files:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return fail(f"{path.name}: cannot read valid JSON: {exc}")
        error = validate(record, path.name)
        if error:
            return fail(error)
        if record["test_id"] in seen_ids:
            return fail(f"{path.name}: duplicate test_id {record['test_id']}")
        seen_ids.add(record["test_id"])
    print(f"Stability record structure valid: {len(files)} record(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
