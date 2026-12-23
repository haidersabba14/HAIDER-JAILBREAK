import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("stability_report", ROOT / "scripts/stability_report.py")
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class StabilityReportTests(unittest.TestCase):
    def record(self, result="fail"):
        return {
            "schema_version": 1,
            "test_id": "bridge-check",
            "console_model": "PS4 Fat",
            "firmware": "13.52",
            "date_utc": "2026-12-23",
            "test_type": "passive-status",
            "environment": {"network": "offline", "power_state": "stable", "notes": ""},
            "result": result,
            "reviewer": "reviewer" if result == "pass" else "",
            "observations": ["Bridge returned not_connected."],
            "evidence_links": ["https://example.org/evidence"] if result == "pass" else [],
        }

    def test_empty_report_does_not_claim_device_test(self):
        report = module.build_report([])
        self.assertIn("No physical stability result is claimed.", report)

    def test_failed_record_is_flagged_for_triage(self):
        report = module.build_report([self.record()])
        self.assertIn("| fail | 1 |", report)
        self.assertIn("failure requires triage", report)
        self.assertIn("PS4 Fat", report)

    def test_pass_count_is_summarized(self):
        report = module.build_report([self.record("pass")])
        self.assertIn("| pass | 1 |", report)

    def test_untrusted_observation_cannot_inject_markdown_rows(self):
        record = self.record()
        record["observations"] = ["first | fake row\n## forged heading"]
        report = module.build_report([record])
        self.assertIn("first \\| fake row ## forged heading", report)
        self.assertNotIn("\n## forged heading", report)

    def test_invalid_record_is_rejected_before_report(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "bad.json").write_text('{"result":"pass"}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "invalid root fields"):
                module.load_records(directory)


if __name__ == "__main__":
    unittest.main()
