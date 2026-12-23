import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("goldhen_validator", ROOT / "scripts/validate_goldhen_registry.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class GoldHENRegistryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "registry.json"
        self.original = validator.REGISTRY
        validator.REGISTRY = self.path

    def tearDown(self):
        validator.REGISTRY = self.original
        self.temp.cleanup()

    def record(self):
        return {
            "id": "goldhen-test", "version": "2.4b18.11", "firmware": ["13.52"],
            "status": "community-reported", "source_url": "https://example.org/source",
            "upstream_url": "https://example.org/upstream", "artifact_sha256": None,
            "haider_verified": False, "notes": "Community claim only."
        }

    def run_records(self, records):
        self.path.write_text(json.dumps({"schema_version": 1, "records": records}), encoding="utf-8")
        return validator.main()

    def test_community_record_is_valid(self):
        self.assertEqual(self.run_records([self.record()]), 0)

    def test_duplicate_id_rejected(self):
        item = self.record()
        self.assertEqual(self.run_records([item, dict(item)]), 1)

    def test_verified_without_upstream_hash_rejected(self):
        item = self.record()
        item["haider_verified"] = True
        self.assertEqual(self.run_records([item]), 1)

    def test_non_https_source_rejected(self):
        item = self.record()
        item["source_url"] = "http://example.org"
        self.assertEqual(self.run_records([item]), 1)


if __name__ == "__main__":
    unittest.main()
