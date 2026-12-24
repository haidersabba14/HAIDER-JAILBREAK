import json
import tempfile
import unittest
from pathlib import Path

from apps.desktop.haider_engine import evaluate_report


class HaiderEngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.catalogue = root / "catalogue.json"
        self.evidence = root / "evidence.json"
        self.catalogue.write_text(json.dumps({"schema_version": 1, "records": []}), encoding="utf-8")
        self.evidence.write_text(json.dumps({"schema_version": 1, "claims": [
            {"id": "community-1", "status": "community-reported",
             "claim": "Community report mentions firmware 13.52",
             "source_url": "https://example.org/report"}
        ]}), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_engine_returns_structured_research_only_assessment(self):
        result = evaluate_report(
            "model=PS4 Fat\nfirmware=13.52",
            self.catalogue, self.evidence
        )
        self.assertEqual(result["engine_version"], "0.5.0")
        self.assertEqual(result["mode"], "offline-evidence-assessment")
        self.assertEqual(result["console_connection"], "not-connected")
        self.assertEqual(result["assessment"]["status"], "community-research-only")
        self.assertFalse(result["jailbreak_confirmed"])

    def test_engine_preserves_model_code_metadata(self):
        result = evaluate_report(
            "model=PS4 Pro\\nmodel_code=CUH-7216B\\nfirmware=13.52\\nfirmware_source=system-settings",
            self.catalogue, self.evidence
        )
        self.assertEqual(result["input"]["model_code"], "CUH-7216B")
        self.assertEqual(result["input"]["firmware_source"], "system-settings")
        self.assertFalse(result["jailbreak_confirmed"])

    def test_unknown_firmware_is_not_confirmed(self):
        result = evaluate_report(
            "model=PS4 Pro\nfirmware=99.99",
            self.catalogue, self.evidence
        )
        self.assertEqual(result["assessment"]["status"], "no-record")
        self.assertFalse(result["jailbreak_confirmed"])

    def test_missing_model_or_firmware_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_report("firmware=13.52", self.catalogue, self.evidence)

    def test_invalid_report_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_report("model=PS5\nfirmware=13.52", self.catalogue, self.evidence)


if __name__ == "__main__":
    unittest.main()
