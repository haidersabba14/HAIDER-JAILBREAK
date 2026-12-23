"""Evidence-aware firmware assessment. Never selects or launches exploits."""
import json, re
from pathlib import Path
MODEL_SET = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")
def assess_compatibility(model, firmware, catalogue_path, evidence_path):
    if model not in MODEL_SET: raise ValueError("Unsupported PS4 model.")
    if not isinstance(firmware, str) or not VERSION_RE.fullmatch(firmware): raise ValueError("Firmware must use dotted numeric notation.")
    catalogue=json.loads(Path(catalogue_path).read_text(encoding="utf-8"))
    evidence=json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    matches=[r for r in catalogue.get("records",[]) if r.get("model")==model and r.get("firmware")==firmware]
    if matches:
        state=matches[0].get("evidence","unknown")
        labels={"confirmed":("catalogue-confirmed","سجل موثق، وليس ضماناً لوجود جيلبريك"),
                "tested":("tested-not-confirmed","اختبار مسجل، يحتاج مراجعة مستقلة"),
                "researching":("research-in-progress","قيد البحث"),
                "unknown":("unknown","لا توجد أدلة كافية")}
        result,message=labels.get(state,("unknown","حالة غير معروفة"))
        source=matches[0].get("source_url","")
        return {"model":model,"firmware":firmware,"status":result,"message":message,
                "sources":[source] if source else [],"next_step":"review-evidence"}
    def version_tuple(value):
        return tuple(int(part) for part in value.split("."))
    def claim_covers(claim, requested):
        # Match an explicitly documented dotted-version range.
        ranges = re.findall(r"([0-9]+(?:\\.[0-9]+)*)\\s+(?:through|to|-)\\s+([0-9]+(?:\\.[0-9]+)*)", claim, flags=re.IGNORECASE)
        if requested in claim:
            return True
        try:
            target = version_tuple(requested)
            return any(version_tuple(low) <= target <= version_tuple(high) for low, high in ranges)
        except ValueError:
            return False
    community=[c for c in evidence.get("claims",[]) if claim_covers(c.get("claim",""), firmware)]
    if community:
        return {"model":model,"firmware":firmware,"status":"community-research-only",
                "message":"توجد إشارات مجتمعية لهذا الإصدار، لكنها لا تثبت توافق هذا الموديل ولا تمثل اختبار HAIDER.",
                "sources":[c["source_url"] for c in community if c.get("source_url")],
                "next_step":"manual-source-review"}
    return {"model":model,"firmware":firmware,"status":"no-record",
            "message":"لا يوجد سجل توافق مطابق. لا تستنتج الدعم من رقم الإصدار.",
            "sources":[],"next_step":"add-reviewed-evidence"}
def choose_research_route(assessment):
    """Documentation/review route only; never an exploit route."""
    return assessment["next_step"]
