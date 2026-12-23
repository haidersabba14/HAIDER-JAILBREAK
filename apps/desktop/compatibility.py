"""Evidence-aware firmware assessment. Never selects or launches exploits."""
import json
import re
from pathlib import Path

MODEL_SET = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")


def assess_compatibility(model, firmware, catalogue_path, evidence_path):
    if not isinstance(model, str) or model not in MODEL_SET:
        raise ValueError("Unsupported PS4 model.")
    if not isinstance(firmware, str) or not VERSION_RE.fullmatch(firmware):
        raise ValueError("Firmware must use dotted numeric notation.")

    catalogue = json.loads(Path(catalogue_path).read_text(encoding="utf-8"))
    evidence = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    if not isinstance(catalogue, dict) or not isinstance(catalogue.get("records"), list):
        raise ValueError("Invalid firmware catalogue.")
    if not isinstance(evidence, dict) or not isinstance(evidence.get("claims"), list):
        raise ValueError("Invalid research evidence register.")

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

    def claim_covers(claim, requested):
        ranges = re.findall(
            r"([0-9]+(?:\.[0-9]+)*)\s*(?:through|to|-|–|—)\s*([0-9]+(?:\.[0-9]+)*)",
            claim, flags=re.IGNORECASE,
        )
        if requested in claim:
            return True
        target = version_tuple(requested)
        return any(version_tuple(low) <= target <= version_tuple(high) for low, high in ranges)

    community = [
        claim for claim in evidence["claims"]
        if isinstance(claim, dict) and isinstance(claim.get("claim"), str)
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
