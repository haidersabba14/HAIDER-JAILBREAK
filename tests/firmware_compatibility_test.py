import json
import tempfile
import unittest
from pathlib import Path

from apps.desktop.compatibility import assess_compatibility, choose_research_route


class FirmwareCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.cat = self.root / "catalogue.json"
        self.ev = self.root / "evidence.json"
        self.cat.write_text(json.dumps({"schema_version": 1, "records": []}))
        self.ev.write_text(json.dumps({"claims": [{
            "id": "scene",
            "status": "community-reported",
            "claim": "Community documents 13.02 through 13.52",
            "source_url": "https://example.org/research"
        }]}))

    def tearDown(self):
        self.tmp.cleanup()

    def test_community_claim_is_not_compatibility(self):
        result = assess_compatibility("PS4 Fat", "13.52", self.cat, self.ev)
        self.assertEqual(result["status"], "community-research-only")
        self.assertEqual(choose_research_route(result), "manual-source-review")

    def test_range_match_is_research_only(self):
        result = assess_compatibility("PS4 Slim", "13.50", self.cat, self.ev)
        self.assertEqual(result["status"], "community-research-only")

    def test_unicode_en_dash_range_is_recognized(self):
        self.ev.write_text(json.dumps({"claims": [{
            "id": "en-dash", "status": "community-reported", "claim": "Research covers firmware 13.02–13.52",
            "source_url": "https://example.org/research"
        }]}))
        result = assess_compatibility("PS4 Pro", "13.50", self.cat, self.ev)
        self.assertEqual(result["status"], "community-research-only")


    def test_exact_version_does_not_match_numeric_substring(self):
        self.ev.write_text(json.dumps({"claims": [{
            "id": "substring", "claim": "Research reports firmware 13.52",
            "source_url": "https://example.org/research"
        }]}))
        result = assess_compatibility("PS4 Pro", "3.52", self.cat, self.ev)
        self.assertEqual(result["status"], "no-record")

    def test_version_ranges_compare_numeric_components(self):
        self.ev.write_text(json.dumps({"claims": [{
            "id": "range", "status": "community-reported", "claim": "Research covers 13.2 through 13.10",
            "source_url": "https://example.org/research"
        }]}))
        inside = assess_compatibility("PS4 Pro", "13.9", self.cat, self.ev)
        outside = assess_compatibility("PS4 Pro", "13.11", self.cat, self.ev)
        self.assertEqual(inside["status"], "community-research-only")
        self.assertEqual(outside["status"], "no-record")


    def test_rejected_claim_is_ignored(self):
        self.ev.write_text(json.dumps({"claims": [{
            "id": "rejected", "status": "rejected",
            "claim": "Research reports firmware 13.52",
            "source_url": "https://example.org/research"
        }]}))
        result = assess_compatibility("PS4 Pro", "13.52", self.cat, self.ev)
        self.assertEqual(result["status"], "no-record")

    def test_malformed_claim_source_is_ignored(self):
        self.ev.write_text(json.dumps({"claims": [{
            "id": "bad-source", "status": "community-reported",
            "claim": "Research reports firmware 13.52",
            "source_url": "javascript:alert(1)"
        }]}))
        result = assess_compatibility("PS4 Pro", "13.52", self.cat, self.ev)
        self.assertEqual(result["status"], "no-record")

    def test_unknown_claim_status_is_ignored(self):
        self.ev.write_text(json.dumps({"claims": [{
            "id": "unknown-status", "status": "independently-verified-ish",
            "claim": "Research reports firmware 13.52",
            "source_url": "https://example.org/research"
        }]}))
        result = assess_compatibility("PS4 Pro", "13.52", self.cat, self.ev)
        self.assertEqual(result["status"], "no-record")

    def test_independent_record_requires_attributable_metadata(self):
        record = {
            "model": "PS4 Pro", "firmware": "13.52",
            "evidence": "independently-tested", "source_url": "https://example.org/test",
            "verified_on": "2026-12-23"
        }
        self.cat.write_text(json.dumps({"schema_version": 1, "records": [record]}))
        with self.assertRaises(ValueError):
            assess_compatibility("PS4 Pro", "13.52", self.cat, self.ev)

    def test_bad_exact_record_source_rejected(self):
        record = {
            "model": "PS4 Pro", "firmware": "13.52",
            "evidence": "community-reported", "source_url": "file:///tmp/test",
            "verified_on": ""
        }
        self.cat.write_text(json.dumps({"schema_version": 1, "records": [record]}))
        with self.assertRaises(ValueError):
            assess_compatibility("PS4 Pro", "13.52", self.cat, self.ev)


    def test_malformed_claim_status_does_not_crash(self):
        self.ev.write_text(json.dumps({"claims": [{
            "id": "bad-status", "status": [],
            "claim": "Research reports firmware 13.52",
            "source_url": "https://example.org/research"
        }]}))
        result = assess_compatibility("PS4 Pro", "13.52", self.cat, self.ev)
        self.assertEqual(result["status"], "no-record")

    def test_malformed_catalogue_evidence_state_is_rejected(self):
        record = {
            "model": "PS4 Pro", "firmware": "13.52",
            "evidence": [], "source_url": "", "verified_on": ""
        }
        self.cat.write_text(json.dumps({"schema_version": 1, "records": [record]}))
        with self.assertRaises(ValueError):
            assess_compatibility("PS4 Pro", "13.52", self.cat, self.ev)

    def test_repository_evidence_keeps_1352_as_community_research_only(self):
        root = Path(__file__).resolve().parents[1]
        catalogue = root / "data/firmware/catalogue.json"
        evidence = root / "research/evidence.json"
        for model in ("PS4 Fat", "PS4 Slim", "PS4 Pro"):
            with self.subTest(model=model):
                result = assess_compatibility(model, "13.52", catalogue, evidence)
                self.assertEqual(result["status"], "community-research-only")
                self.assertEqual(result["next_step"], "manual-source-review")
                self.assertTrue(result["sources"])
                self.assertEqual(result["test_id"], "")

    def test_unknown_firmware(self):
        self.assertEqual(
            assess_compatibility("PS4 Pro", "99.99", self.cat, self.ev)["status"],
            "no-record",
        )

    def test_bad_model(self):
        with self.assertRaises(ValueError):
            assess_compatibility("PS5", "13.52", self.cat, self.ev)

    def test_non_string_model(self):
        with self.assertRaises(ValueError):
            assess_compatibility([], "13.52", self.cat, self.ev)

    def test_bad_firmware(self):
        with self.assertRaises(ValueError):
            assess_compatibility("PS4 Fat", "13.x", self.cat, self.ev)

    def test_exact_record_precedence(self):
        record = {
            "model": "PS4 Fat", "firmware": "13.52",
            "evidence": "researching", "source_url": "", "verified_on": "",
        }
        self.cat.write_text(json.dumps({"schema_version": 1, "records": [record]}))
        self.assertEqual(
            assess_compatibility("PS4 Fat", "13.52", self.cat, self.ev)["status"],
            "research-in-progress",
        )

    def test_duplicate_records_are_rejected(self):
        record = {
            "model": "PS4 Fat", "firmware": "13.52",
            "evidence": "researching", "source_url": "", "verified_on": "",
        }
        self.cat.write_text(json.dumps({"schema_version": 1, "records": [record, record]}))
        with self.assertRaises(ValueError):
            assess_compatibility("PS4 Fat", "13.52", self.cat, self.ev)

    def test_independent_evidence_requires_exact_model_code(self):
        record = {
            "model": "PS4 Fat", "firmware": "13.52",
            "evidence": "independently-tested", "source_url": "https://example.org/test",
            "verified_on": "2026-12-23", "test_id": "exact-001",
            "console_model_code": "CUH-1216A", "test_method": "documented observation",
            "result_summary": "Observed result", "reviewer": "Independent reviewer",
        }
        self.cat.write_text(json.dumps({"schema_version": 1, "records": [record]}))
        missing = assess_compatibility("PS4 Fat", "13.52", self.cat, self.ev)
        mismatch = assess_compatibility("PS4 Fat", "13.52", self.cat, self.ev, "CUH-1116A")
        exact = assess_compatibility("PS4 Fat", "13.52", self.cat, self.ev, "CUH-1216A")
        self.assertEqual(missing["status"], "model-code-required")
        self.assertEqual(mismatch["status"], "model-code-mismatch")
        self.assertEqual(exact["status"], "independently-tested")

    def test_independently_tested_requires_complete_record(self):
        record = {
            "model": "PS4 Fat", "firmware": "13.52",
            "evidence": "independently-tested", "source_url": "https://example.org/test",
            "verified_on": "2026-12-23", "test_id": "test-001",
            "console_model_code": "CUH-1216A", "test_method": "documented observation",
            "result_summary": "Observed result", "reviewer": "Independent reviewer",
        }
        self.cat.write_text(json.dumps({"schema_version": 1, "records": [record]}))
        result = assess_compatibility("PS4 Fat", "13.52", self.cat, self.ev, "CUH-1216A")
        self.assertEqual(result["status"], "independently-tested")
        self.assertEqual(result["test_id"], "test-001")


if __name__ == "__main__":
    unittest.main()
