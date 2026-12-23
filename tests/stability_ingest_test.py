import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("stability_ingest", ROOT / "scripts/ingest_stability_record.py")
ingest = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ingest)


class StabilityIngestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "incoming.json"
        self.destination = self.root / "records"

    def tearDown(self):
        self.temp.cleanup()

    def record(self, test_id="passive-test"):
        return {
            "schema_version": 1,
            "test_id": test_id,
            "date_utc": "2026-12-23",
            "console_model": "PS4 Fat",
            "console_model_code": "",
            "firmware": "13.52",
            "test_type": "passive-status",
            "test_method": "",
            "environment": {"network": "offline", "power_state": "stable", "notes": ""},
            "observations": [],
            "result": "not-run",
            "reviewer": "",
            "evidence_links": []
        }

    def write_source(self, record):
        self.source.write_text(json.dumps(record), encoding="utf-8")

    def test_imports_valid_not_run_template(self):
        self.write_source(self.record())
        target = ingest.ingest_record(self.source, self.destination)
        self.assertEqual(target.name, "passive-test.json")
        self.assertEqual(json.loads(target.read_text())["test_id"], "passive-test")

    def test_rejects_invalid_source(self):
        self.source.write_text("{broken", encoding="utf-8")
        with self.assertRaises(ValueError):
            ingest.ingest_record(self.source, self.destination)

    def test_rejects_invalid_record(self):
        item = self.record()
        item["test_type"] = "kernel-exploit"
        self.write_source(item)
        with self.assertRaises(ValueError):
            ingest.ingest_record(self.source, self.destination)

    def test_rejects_duplicate_id(self):
        self.destination.mkdir()
        (self.destination / "existing.json").write_text(
            json.dumps(self.record()), encoding="utf-8"
        )
        self.write_source(self.record())
        with self.assertRaises(ValueError):
            ingest.ingest_record(self.source, self.destination)

    def test_fails_closed_on_invalid_existing_record(self):
        self.destination.mkdir()
        (self.destination / "broken.json").write_text("{}", encoding="utf-8")
        self.write_source(self.record("new-record"))
        with self.assertRaises(ValueError):
            ingest.ingest_record(self.source, self.destination)

    def test_rejects_oversized_input(self):
        self.source.write_bytes(b"x" * (ingest.MAX_INPUT_BYTES + 1))
        with self.assertRaises(ValueError):
            ingest.ingest_record(self.source, self.destination)


if __name__ == "__main__":
    unittest.main()
