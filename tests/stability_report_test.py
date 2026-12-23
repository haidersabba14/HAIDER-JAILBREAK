import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("stability_report", ROOT / "scripts/stability_report.py")
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class StabilityReportTests(unittest.TestCase):
    def record(self, result="fail"):
        return {
            "test_id": "bridge-check",
            "console_model": "PS4 Fat",
            "firmware": "13.52",
            "date_utc": "2026-12-23",
            "test_type": "passive-status",
            "result": result,
            "reviewer": "reviewer",
            "observations": ["Bridge returned not_connected."]
        }

    def test_empty_report_does_not_claim_device_test(self):
        report = module.build_report([])
        self.assertIn("No physical stability result is claimed.", report)
        self.assertIn("\n", report)

    def test_failed_record_is_flagged_for_triage(self):
        report = module.build_report([self.record()])
        self.assertIn("| fail | 1 |", report)
        self.assertIn("failure requires triage", report)
        self.assertIn("PS4 Fat", report)

    def test_pass_count_is_summarized(self):
        report = module.build_report([self.record("pass")])
        self.assertIn("| pass | 1 |", report)

if __name__ == "__main__":
    unittest.main()
