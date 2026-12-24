"""Evidence-aware firmware assessment. Never selects or launches exploits."""
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

MODEL_SET = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")


def assess_compatibility(model, firmware, catalogue_path, evidence_path, model_code=None):
    if not isinstance(model, str) or model not in MODEL_SET:
        raise ValueError("Unsupported PS4 model.")
    if not isinstance(firmware, str) or not VERSION_RE.fullmatch(firmware):
        raise ValueError("Firmware must use dotted numeric notation.")

    if model_code is not None and model_family_from_code(model_code) != model:
        raise ValueError("PS4 model code is invalid or does not match the selected model family.")

    if model_code is not None and model_family_from_code(model_code) != model:
        raise ValueError("PS4 model code is invalid or does not match the selected model family.")

    catalogue = json.loads(Path(catalogue_path).read_text(encoding="utf-8"))
    evidence = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    if not isinstance(catalogue, dict) or not isinstance(catalogue.get("records"), list):
        raise ValueError("Invalid firmware catalogue.")
    if not isinstance(evidence, dict) or not isinstance(evidence.get("claims"), list):
        raise ValueError("Invalid research evidence register.")

    def valid_https_url(value):
        if not isinstance(value, str) or not value:
            return False
        try:
            parsed = urlsplit(value)
            return parsed.scheme == "https" and bool(parsed.netloc) and not any(c.isspace() for c in value)
        except ValueError:
            return False

    def validate_exact_record(record):
        state = record.get("evidence")
        allowed = {"unknown", "researching", "community-reported", "independently-tested", "reproduced"}
        if not isinstance(state, str) or state not in allowed:
            raise ValueError("Unsupported catalogue evidence state.")
        source = record.get("source_url")
        if state in {"community-reported", "independently-tested", "reproduced"}:
            if not valid_https_url(source):
                raise ValueError("Evidence state requires an absolute HTTPS source_url.")
        elif source != "" and not valid_https_url(source):
            raise ValueError("source_url must be empty or an absolute HTTPS URL.")
        verified = record.get("verified_on")
        if state in {"independently-tested", "reproduced"}:
            required = ("test_id", "console_model_code", "test_method", "result_summary", "reviewer")
            if any(not isinstance(record.get(field), str) or not record[field].strip() for field in required):
                raise ValueError("Independent evidence requires complete attributable test metadata.")
            try:
                date.fromisoformat(verified)
            except (TypeError, ValueError):
                raise ValueError("Independent evidence requires verified_on in YYYY-MM-DD format.")
        elif verified != "":
            try:
                date.fromisoformat(verified)
            except (TypeError, ValueError):
                raise ValueError("verified_on must be empty or a valid YYYY-MM-DD date.")

    matches = [
        record for record in catalogue["records"]
        if isinstance(record, dict)
        and record.get("model") == model
        and record.get("firmware") == firmware
    ]
    if len(matches) > 1:
        raise ValueError("Duplicate model/firmware records must be resolved.")
    if matches:
        record = matches[0]
        validate_exact_record(record)
        if record.get("evidence") in {"independently-tested", "reproduced"}:
            required_code = record.get("console_model_code", "")
            if not model_code:
                return {
                    "model": model, "firmware": firmware, "status": "model-code-required",
                    "message": "هذا الدليل يخص رمز موديل CUH محدداً؛ أدخل رمز جهازك لمطابقة الدليل بدقة.",
                    "sources": [record["source_url"]], "next_step": "provide-model-code",
                    "test_id": record.get("test_id", ""),
                }
            if model_code != required_code:
                return {
                    "model": model, "firmware": firmware, "status": "model-code-mismatch",
                    "message": "رمز موديل جهازك لا يطابق رمز الموديل الموجود في سجل الاختبار.",
                    "sources": [record["source_url"]], "next_step": "review-exact-model-evidence",
                    "test_id": record.get("test_id", ""),
                }
        if record.get("evidence") in {"independently-tested", "reproduced"}:
            required_code = record.get("console_model_code", "")
            if not model_code:
                return {
                    "model": model, "firmware": firmware, "status": "model-code-required",
                    "message": "هذا الدليل يخص رمز موديل CUH محدداً؛ أدخل رمز جهازك لمطابقة الدليل بدقة.",
                    "sources": [record["source_url"]], "next_step": "provide-model-code",
                    "test_id": record.get("test_id", ""),
                }
            if model_code != required_code:
                return {
                    "model": model, "firmware": firmware, "status": "model-code-mismatch",
                    "message": "رمز موديل جهازك لا يطابق رمز الموديل الموجود في سجل الاختبار.",
                    "sources": [record["source_url"]], "next_step": "review-exact-model-evidence",
                    "test_id": record.get("test_id", ""),
                }
        state = record.get("evidence", "unknown")
        labels = {
            "unknown": ("unknown", "لا توجد أدلة كافية."),
            "researching": ("research-in-progress", "الإصدار قيد البحث."),
            "community-reported": ("community-research-only", "ادعاء مجتمعي فقط، وليس إثبات توافق."),
            "independently-tested": ("independently-tested", "يوجد سجل اختبار مستقل، لكنه لا يضمن وجود جيلبريك."),
            "reproduced": ("reproduced", "يوجد سجل إعادة اختبار، ويحتاج مراجعة نطاقه قبل أي ادعاء دعم."),
        }
        result, message = labels.get(state, ("unknown", "حالة غير معروفة؛ لا يمكن استنتاج الدعم."))
        source = record.get("source_url", "")
        return {
            "model": model, "firmware": firmware, "status": result,
            "message": message, "sources": [source] if source else [],
            "next_step": "review-evidence",
            "test_id": record.get("test_id", ""),
        }

    def version_tuple(value):
        return tuple(int(part) for part in value.split("."))

    def compare_versions(left, right):
        a, b = version_tuple(left), version_tuple(right)
        width = max(len(a), len(b))
        a += (0,) * (width - len(a))
        b += (0,) * (width - len(b))
        return (a > b) - (a < b)

    def claim_covers(claim, requested):
        range_pattern = (
            r"(?<![0-9.])([0-9]+(?:\.[0-9]+)*)\s*"
            r"(?:through|to|-|–|—)\s*([0-9]+(?:\.[0-9]+)*)(?![0-9.])"
        )
        ranges = re.findall(range_pattern, claim, flags=re.IGNORECASE)
        exact_pattern = rf"(?<![0-9.]){re.escape(requested)}(?![0-9.])"
        if re.search(exact_pattern, claim):
            return True
        return any(
            compare_versions(low, requested) <= 0
            and compare_versions(requested, high) <= 0
            for low, high in ranges
        )

    # Rejected or malformed records must never influence a compatibility result.
    community = [
        claim for claim in evidence["claims"]
        if isinstance(claim, dict)
        and isinstance(claim.get("status"), str)
        and claim.get("status") in {"community-documented", "community-reported"}
        and isinstance(claim.get("claim"), str)
        and valid_https_url(claim.get("source_url"))
        and claim_covers(claim["claim"], firmware)
    ]
    if community:
        return {
            "model": model, "firmware": firmware, "status": "community-research-only",
            "message": "توجد إشارات مجتمعية لهذا الإصدار، لكنها لا تثبت توافق هذا الموديل ولا تمثل اختبار HAIDER.",
            "sources": [claim["source_url"] for claim in community if isinstance(claim.get("source_url"), str)],
            "next_step": "manual-source-review", "test_id": "",
        }
    return {
        "model": model, "firmware": firmware, "status": "no-record",
        "message": "لا يوجد سجل توافق مطابق. لا تستنتج الدعم من رقم الإصدار.",
        "sources": [], "next_step": "add-reviewed-evidence", "test_id": "",
    }


def choose_research_route(assessment):
    """Documentation/review route only; never an exploit route."""
    return assessment["next_step"]
