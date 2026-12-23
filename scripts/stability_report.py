#!/usr/bin/env python3
"""Create a Markdown summary from reviewed, non-destructive stability records."""
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD_DIR = ROOT / "data/stability"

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
        lines.append(f"### {record['test_id']} · {record['console_model']} · firmware {record['firmware']}")
        lines.append(f"- Date: {record['date_utc']}")
        lines.append(f"- Test: {record['test_type']}")
        lines.append(f"- Result: {record['result']}")
        lines.append(f"- Reviewer: {record['reviewer'] or 'not assigned'}")
        for observation in record["observations"]:
            lines.append(f"- Observation: {observation}")
        if record["result"] == "fail":
            lines.append("- Follow-up: failure requires triage before any release claim.")
        lines.append("")
    lines.extend(["", "This report summarizes submitted records only. It does not run tests on a console or prove jailbreak compatibility.", ""])
    return "\\n".join(lines)

def load_records(directory):
    records = []
    for path in sorted(Path(directory).glob("*.json")):
        if path.name == "record.template.json":
            continue
        records.append(json.loads(path.read_text(encoding="utf-8")))
    return records

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write report to this Markdown path")
    args = parser.parse_args()
    report = build_report(load_records(RECORD_DIR))
    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(report)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
