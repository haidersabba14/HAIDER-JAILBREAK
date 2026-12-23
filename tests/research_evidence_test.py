import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/validate_research_evidence.py"
spec = importlib.util.spec_from_file_location("research_validator", SCRIPT)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ResearchEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.register = Path(self.temp.name) / "evidence.json"
        self.original = validator.REGISTER
        validator.REGISTER = self.register

    def tearDown(self):
        validator.REGISTER = self.original
        self.temp.cleanup()

    def valid_data(self):
        return {
            "schema_version": 1,
            "reviewed_on": "2026-12-23",
            "scope": "research only",
            "claims": [{
                "id": "ps4-1352-test",
                "claim": "A community source documents a research claim.",
                "status": "community-documented",
                "source_url": "https://example.org/source",
                "source_type": "community-reference",
                "review_note": "Not independently validated.",
                "confidence": "low",
                "lineage_status": "not-established"
            }],
            "haider_validation": {
                "original_exploit_implemented": False,
                "payload_implemented": False,
                "activation_chain_implemented": False,
                "physical_console_tested": False,
                "firmware_catalogue_confirmed": False
            }
        }

    def run_data(self, data):
        self.register.write_text(json.dumps(data), encoding="utf-8")
        return validator.main()

    def test_valid_register(self):
        self.assertEqual(self.run_data(self.valid_data()), 0)

    def test_duplicate_claim_id_rejected(self):
        data = self.valid_data()
        data["claims"].append(dict(data["claims"][0]))
        self.assertEqual(self.run_data(data), 1)

    def test_non_https_source_rejected(self):
        data = self.valid_data()
        data["claims"][0]["source_url"] = "http://example.org"
        self.assertEqual(self.run_data(data), 1)

    def test_relative_url_rejected(self):
        data = self.valid_data()
        data["claims"][0]["source_url"] = "https:/missing-host"
        self.assertEqual(self.run_data(data), 1)

    def test_malformed_status_type_rejected_without_crashing(self):
        data = self.valid_data()
        data["claims"][0]["status"] = []
        self.assertEqual(self.run_data(data), 1)

    def test_unknown_lineage_status_rejected(self):
        data = self.valid_data()
        data["claims"][0]["lineage_status"] = "probably-independent"
        self.assertEqual(self.run_data(data), 1)

    def test_invalid_review_date_rejected(self):
        data = self.valid_data()
        data["reviewed_on"] = "not-a-date"
        self.assertEqual(self.run_data(data), 1)

    def test_missing_validation_flag_rejected(self):
        data = self.valid_data()
        del data["haider_validation"]["physical_console_tested"]
        self.assertEqual(self.run_data(data), 1)

    def test_string_validation_flag_rejected(self):
        data = self.valid_data()
        data["haider_validation"]["physical_console_tested"] = "false"
        self.assertEqual(self.run_data(data), 1)


if __name__ == "__main__":
    unittest.main()
