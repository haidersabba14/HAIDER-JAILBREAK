"""Dependency-free parser for user-supplied HAIDER diagnostic reports."""
from __future__ import annotations

import re

MAX_REPORT_BYTES = 4096
ALLOWED_MODELS = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")
MODEL_CODE_RE = re.compile(r"^CUH-([0-9]{4})[A-Z]?$")
ALLOWED_FIELDS = {"model", "firmware", "model_code", "firmware_source"}
FIRMWARE_SOURCES = {"system-settings", "user-entered"}


def _family_from_model_code(value: str) -> str | None:
    match = MODEL_CODE_RE.fullmatch(value)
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


def parse_report(raw: str) -> dict[str, str]:
    """Parse user-supplied key=value diagnostics; never probes a console."""
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Report is empty.")
    if len(raw.encode("utf-8")) > MAX_REPORT_BYTES:
        raise ValueError(f"Report exceeds {MAX_REPORT_BYTES} bytes.")

    result: dict[str, str] = {}
    for line_number, original in enumerate(raw.splitlines(), start=1):
        line = original.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"Line {line_number}: expected key=value.")
        key, value = (part.strip() for part in line.split("=", 1))
        if key not in ALLOWED_FIELDS:
            raise ValueError(f"Line {line_number}: unknown field '{key}'.")
        if key in result:
            raise ValueError(f"Line {line_number}: duplicate field '{key}'.")
        if not value:
            raise ValueError(f"Line {line_number}: empty value for '{key}'.")
        if key == "model" and value not in ALLOWED_MODELS:
            raise ValueError(f"Line {line_number}: unsupported model.")
        if key == "firmware" and (len(value) > 32 or not VERSION_RE.fullmatch(value)):
            raise ValueError(f"Line {line_number}: invalid firmware version.")
        if key == "model_code" and _family_from_model_code(value) is None:
            raise ValueError(f"Line {line_number}: invalid or unsupported PS4 model code.")
        if key == "firmware_source" and value not in FIRMWARE_SOURCES:
            raise ValueError(f"Line {line_number}: firmware_source must be system-settings or user-entered.")
        result[key] = value

    if not result:
        raise ValueError("No diagnostic fields found.")
    if "model_code" in result and "model" in result:
        if _family_from_model_code(result["model_code"]) != result["model"]:
            raise ValueError("Model family does not match the supplied PS4 model code.")
    return result
