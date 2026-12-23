#!/usr/bin/env python3
"""Create a Markdown summary from validated, non-destructive stability records."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD_DIR = ROOT / "data/stability"
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))


def _safe_cell(value):
    """Keep untrusted record text inside one Markdown table/list line."""
    return str(value).replace("\\", "\\\\").replace("|", "\\|").replace("`", "\\`").replace("\r", " ").replace("\n", " ").strip()


def build_report(records):
    counts = Counter(record.get("result", "unknown") for record in records)
    lines = [
        "# HAIDER JAILBREAK Stability Report",
        "",
        f"Records reviewed: {len(records)}",
        "",
        "| Result | Count |",
        "|---|---:|",
    ]
    for result in ("pass", "fail", "inconclusive", "not-run"):
        lines.append(f"| {result} | {counts.get(result, 0)} |")
    lines.extend(["", "## Device observations", ""])
    if not records:
        lines.append("No device observations have been submitted. No physical stability result is claimed.")
    for record in records:
        lines.append(f"### {_safe_cell(record['test_id'])} · {_safe_cell(record['console_model'])} · firmware {_safe_cell(record['firmware'])}")
        lines.append(f"- Date: {_safe_cell(record['date_utc'])}")
        lines.append(f"- Test: {_safe_cell(record['test_type'])}")
        lines.append(f"- Result: {_safe_cell(record['result'])}")
        lines.append(f"- Reviewer: {_safe_cell(record['reviewer']) or 'not assigned'}")
        for observation in record["observations"]:
            lines.append(f"- Observation: {_safe_cell(observation)}")
        if record["result"] == "fail":
            lines.append("- Follow-up: failure requires triage before any release claim.")
        lines.append("")
    lines.extend(["", "This report summarizes submitted records only. It does not run tests on a console or prove jailbreak compatibility.", ""])
    return "\n".join(lines)


def load_records(directory):
    # Reuse the canonical validator so malformed or incomplete records cannot
    # silently produce a misleading report.
    from validate_stability_records import validate

    records = []
    for path in sorted(Path(directory).glob("*.json")):
        if path.name == "record.template.json":
            continue
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"{path.name}: cannot read valid JSON: {exc}") from exc
        error = validate(record, path.name)
        if error:
            raise ValueError(error)
        records.append(record)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write report to this Markdown path")
    args = parser.parse_args()
    try:
        report = build_report(load_records(RECORD_DIR))
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
