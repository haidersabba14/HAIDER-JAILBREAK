"""HAIDER Engine v0.4: offline diagnostic orchestration only.

Consumes a user-supplied report, evaluates evidence, and emits a structured
assessment. It never connects to a console or launches exploit code.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

try:
    from .compatibility import assess_compatibility
    from .diagnostic_parser import parse_report
except ImportError:  # Direct execution from the desktop folder
    from compatibility import assess_compatibility
    from diagnostic_parser import parse_report


def evaluate_report(raw: str, catalogue_path: str | Path, evidence_path: str | Path) -> dict:
    report = parse_report(raw)
    missing = {"model", "firmware"} - report.keys()
    if missing:
        raise ValueError("Diagnostic report is missing required fields: " + ", ".join(sorted(missing)))
    assessment = assess_compatibility(
        report["model"], report["firmware"], catalogue_path, evidence_path,
        model_code=report.get("model_code"),
    )
    return {
        "engine": "HAIDER Engine",
        "engine_version": "0.5.0",
        "mode": "offline-evidence-assessment",
        "console_connection": "not-connected",
        "exploit_execution": "not-available",
        "input": {key: report[key] for key in ("model", "model_code", "firmware", "firmware_source") if key in report},
        "assessment": assessment,
        "jailbreak_confirmed": False,
        "notice": "This report assesses published evidence only. It does not test the console or confirm jailbreak operation.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the HAIDER offline PS4 evidence assessment.")
    parser.add_argument("report", type=Path, help="User-supplied key=value diagnostic report")
    parser.add_argument("--catalogue", type=Path, default=Path("data/firmware/catalogue.json"))
    parser.add_argument("--evidence", type=Path, default=Path("research/evidence.json"))
    args = parser.parse_args()
    try:
        raw = args.report.read_text(encoding="utf-8")
        result = evaluate_report(raw, args.catalogue, args.evidence)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
