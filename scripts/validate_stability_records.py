#!/usr/bin/env python3
"""Validate non-destructive test-record structure; does not run console tests."""
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD_DIR = ROOT / "data/stability"
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FW_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)+$")
MODELS = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
TEST_TYPES = {"passive-status", "reboot-observation", "dashboard-render"}
RESULTS = {"not-run", "pass", "fail", "inconclusive"}


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def validate(record, filename):
    required = {"schema_version", "test_id", "date_utc", "console_model", "firmware",
                "test_type", "environment", "observations", "result", "reviewer", "evidence_links"}
    if not isinstance(record, dict) or set(record) != required:
        return f"{filename}: invalid root fields"
    if record["schema_version"] != 1:
        return f"{filename}: schema_version must be 1"
    if not isinstance(record["test_id"], str) or not ID_RE.fullmatch(record["test_id"]):
        return f"{filename}: invalid test_id"
    try:
        dt.date.fromisoformat(record["date_utc"])
    except (TypeError, ValueError):
        return f"{filename}: date_utc must be YYYY-MM-DD"
    if record["console_model"] not in MODELS:
        return f"{filename}: unsupported console_model"
    if not isinstance(record["firmware"], str) or not FW_RE.fullmatch(record["firmware"]):
        return f"{filename}: invalid firmware"
    if record["test_type"] not in TEST_TYPES or record["result"] not in RESULTS:
        return f"{filename}: unsupported test_type or result"
    env = record["environment"]
    if not isinstance(env, dict) or set(env) != {"network", "power_state", "notes"}:
        return f"{filename}: invalid environment"
    if env["network"] not in {"offline", "local-network"} or env["power_state"] not in {"stable", "unstable", "unknown"}:
        return f"{filename}: invalid environment values"
    if not isinstance(env["notes"], str) or len(env["notes"]) > 1000:
        return f"{filename}: environment notes must be text up to 1000 chars"
    if not isinstance(record["observations"], list) or any(not isinstance(x, str) or not x.strip() for x in record["observations"]):
        return f"{filename}: observations must be an array of non-empty strings"
    if not isinstance(record["reviewer"], str):
        return f"{filename}: reviewer must be text"
    links = record["evidence_links"]
    if not isinstance(links, list) or any(not isinstance(x, str) or not x.startswith("https://") for x in links):
        return f"{filename}: evidence_links must contain HTTPS URLs only"
    if record["result"] == "pass" and (not links or not record["reviewer"].strip()):
        return f"{filename}: pass requires evidence_links and reviewer"
    return None


def main():
    if not RECORD_DIR.exists():
        print("No stability records directory.")
        return 0
    files = sorted(path for path in RECORD_DIR.glob("*.json") if path.name != "record.template.json")
    for path in files:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return fail(f"{path.name}: cannot read valid JSON: {exc}")
        error = validate(record, path.name)
        if error:
            return fail(error)
    print(f"Stability record structure valid: {len(files)} record(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
