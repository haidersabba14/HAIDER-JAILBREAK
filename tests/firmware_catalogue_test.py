import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/validate_firmware_catalogue.py"
spec = importlib.util.spec_from_file_location("catalogue_validator", SCRIPT)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class FirmwareCatalogueTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.catalogue = Path(self.temp.name) / "catalogue.json"
        self.original = validator.CATALOGUE
        validator.CATALOGUE = self.catalogue

    def tearDown(self):
        validator.CATALOGUE = self.original
        self.temp.cleanup()

    def write(self, records):
        self.catalogue.write_text(
            json.dumps({"schema_version": 1, "records": records}),
            encoding="utf-8",
        )

    def test_empty_catalogue_is_valid(self):
        self.write([])
        self.assertEqual(validator.main(), 0)

    def test_community_report_with_source_is_valid(self):
        self.write([{
            "model": "PS4 Fat",
            "firmware": "13.52",
            "evidence": "community-reported",
            "source_url": "https://example.org/evidence",
            "verified_on": "",
        }])
        self.assertEqual(validator.main(), 0)

    def test_independent_test_requires_attributable_record(self):
        self.write([{
            "model": "PS4 Fat", "firmware": "13.52",
            "evidence": "independently-tested",
            "source_url": "https://example.org/test",
            "verified_on": "2026-12-23",
            "test_id": "test-1352", "console_model_code": "CUH-1216A",
            "test_method": "documented passive observation",
            "result_summary": "Observed status recorded",
            "reviewer": "Independent reviewer",
        }])
        self.assertEqual(validator.main(), 0)

    def test_independent_test_rejects_model_code_family_mismatch(self):
        self.write([{
            "model": "PS4 Pro", "firmware": "13.52",
            "evidence": "independently-tested",
            "source_url": "https://example.org/test",
            "verified_on": "2026-12-23",
            "test_id": "test-1352", "console_model_code": "CUH-1216A",
            "test_method": "documented passive observation",
            "result_summary": "Observed status recorded",
            "reviewer": "Independent reviewer",
        }])
        self.assertEqual(validator.main(), 1)

    def test_independent_test_missing_reviewer_is_rejected(self):
        self.write([{
            "model": "PS4 Fat", "firmware": "13.52",
            "evidence": "independently-tested",
            "source_url": "https://example.org/test",
            "verified_on": "2026-12-23",
            "test_id": "test-1352", "console_model_code": "CUH-1216A",
            "test_method": "documented passive observation",
            "result_summary": "Observed status recorded",
            "reviewer": "",
        }])
        self.assertEqual(validator.main(), 1)

    def test_unknown_evidence_rejects_non_string_model(self):
        self.write([{
            "model": [], "firmware": "13.52", "evidence": "unknown",
            "source_url": "", "verified_on": "",
        }])
        self.assertEqual(validator.main(), 1)

    def test_removed_confirmed_label_is_rejected(self):
        self.write([{
            "model": "PS4 Fat", "firmware": "11.00",
            "evidence": "confirmed", "source_url": "https://example.org",
            "verified_on": "2026-12-23",
        }])
        self.assertEqual(validator.main(), 1)

    def test_duplicate_pair_is_rejected(self):
        item = {
            "model": "PS4 Fat", "firmware": "11.00",
            "evidence": "researching", "source_url": "", "verified_on": "",
        }
        self.write([item, item])
        self.assertEqual(validator.main(), 1)

    def test_confirmed_without_https_source_is_rejected(self):
        self.write([{
            "model": "PS4 Pro", "firmware": "10.50",
            "evidence": "confirmed", "source_url": "http://example.org",
            "verified_on": "2026-12-23",
        }])
        self.assertEqual(validator.main(), 1)

    def test_invalid_firmware_is_rejected(self):
        self.write([{
            "model": "PS4 Slim", "firmware": "v11.00",
            "evidence": "unknown", "source_url": "", "verified_on": "",
        }])
        self.assertEqual(validator.main(), 1)


if __name__ == "__main__":
    unittest.main()
