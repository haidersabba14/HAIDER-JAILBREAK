import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("stability_validator", ROOT / "scripts/validate_stability_records.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class StabilityRecordTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.original = validator.RECORD_DIR
        validator.RECORD_DIR = Path(self.temp.name)

    def tearDown(self):
        validator.RECORD_DIR = self.original
        self.temp.cleanup()

    def record(self):
        return {
            "schema_version": 1, "test_id": "test-one", "date_utc": "2026-12-23",
            "console_model": "PS4 Fat", "console_model_code": "", "firmware": "13.52",
            "test_type": "passive-status", "test_method": "",
            "environment": {"network": "offline", "power_state": "stable", "notes": ""},
            "observations": ["Status endpoint returned not_connected."], "result": "not-run",
            "reviewer": "", "evidence_links": []
        }

    def run_record(self, record):
        (validator.RECORD_DIR / "sample.json").write_text(json.dumps(record), encoding="utf-8")
        return validator.main()

    def test_not_run_record_is_valid(self):
        self.assertEqual(self.run_record(self.record()), 0)

    def test_pass_requires_reviewer_and_evidence(self):
        item = self.record()
        item["result"] = "pass"
        self.assertEqual(self.run_record(item), 1)

    def test_fail_also_requires_reviewer_and_evidence(self):
        item = self.record()
        item["result"] = "fail"
        self.assertEqual(self.run_record(item), 1)


    def test_executed_record_requires_exact_console_model_code(self):
        item = self.record()
        item["result"] = "inconclusive"
        item["observations"] = ["Observed a status response."]
        item["test_method"] = "Read-only status observation"
        item["reviewer"] = "Reviewer"
        item["evidence_links"] = ["https://example.org/test"]
        self.assertEqual(self.run_record(item), 1)

    def test_executed_record_requires_test_method(self):
        item = self.record()
        item["result"] = "pass"
        item["console_model_code"] = "CUH-7216B"
        item["observations"] = ["Status page rendered."]
        item["reviewer"] = "Reviewer"
        item["evidence_links"] = ["https://example.org/test"]
        self.assertEqual(self.run_record(item), 1)

    def test_executed_record_requires_observation(self):
        item = self.record()
        item["result"] = "pass"
        item["console_model_code"] = "CUH-7216B"
        item["test_method"] = "Read-only dashboard render"
        item["observations"] = []
        item["reviewer"] = "Reviewer"
        item["evidence_links"] = ["https://example.org/test"]
        self.assertEqual(self.run_record(item), 1)

    def test_complete_passive_record_is_valid(self):
        item = self.record()
        item["result"] = "pass"
        item["console_model_code"] = "CUH-7216B"
        item["test_method"] = "Read-only dashboard render"
        item["observations"] = ["Dashboard rendered without device connection."]
        item["reviewer"] = "Reviewer"
        item["evidence_links"] = ["https://example.org/test"]
        self.assertEqual(self.run_record(item), 0)

    def test_invalid_firmware_rejected(self):
        item = self.record()
        item["firmware"] = "13.x"
        self.assertEqual(self.run_record(item), 1)

    def test_active_exploit_test_type_not_allowed(self):
        item = self.record()
        item["test_type"] = "kernel-exploit"
        self.assertEqual(self.run_record(item), 1)

    def test_malformed_model_rejected_without_crash(self):
        item = self.record()
        item["console_model"] = []
        self.assertEqual(self.run_record(item), 1)

    def test_malformed_environment_enum_rejected_without_crash(self):
        item = self.record()
        item["environment"]["network"] = []
        self.assertEqual(self.run_record(item), 1)

    def test_non_https_evidence_rejected(self):
        item = self.record()
        item["evidence_links"] = ["http://example.org/report"]
        self.assertEqual(self.run_record(item), 1)

    def test_duplicate_test_ids_rejected_across_files(self):
        item = self.record()
        (validator.RECORD_DIR / "one.json").write_text(json.dumps(item), encoding="utf-8")
        (validator.RECORD_DIR / "two.json").write_text(json.dumps(item), encoding="utf-8")
        self.assertEqual(validator.main(), 1)


if __name__ == "__main__":
    unittest.main()
