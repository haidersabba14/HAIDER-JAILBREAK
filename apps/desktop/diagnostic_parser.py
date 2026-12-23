"""Dependency-free parser for user-supplied HAIDER diagnostic reports."""
from __future__ import annotations

import re

MAX_REPORT_BYTES = 4096
ALLOWED_MODELS = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
VERSION_RE = re.compile(r"^[0-9]+(?:\\.[0-9]+)*$")


def parse_report(raw: str) -> dict[str, str]:
    """Parse user-supplied key=value diagnostics; never probes a console."""
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Report is empty.")
    if len(raw.encode("utf-8")) > MAX_REPORT_BYTES:
        raise ValueError("Report exceeds 4096 bytes.")

    result: dict[str, str] = {}
    for line_number, original in enumerate(raw.splitlines(), start=1):
        line = original.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"Line {line_number}: expected key=value.")
        key, value = (part.strip() for part in line.split("=", 1))
        if key not in {"model", "firmware"}:
            raise ValueError(f"Line {line_number}: unknown field '{key}'.")
        if key in result:
            raise ValueError(f"Line {line_number}: duplicate field '{key}'.")
        if not value:
            raise ValueError(f"Line {line_number}: empty value for '{key}'.")
        if key == "model" and value not in ALLOWED_MODELS:
            raise ValueError(f"Line {line_number}: unsupported model.")
        if key == "firmware" and not VERSION_RE.fullmatch(value):
            raise ValueError(f"Line {line_number}: invalid firmware version.")
        result[key] = value

    if not result:
        raise ValueError("No diagnostic fields found.")
    return result
