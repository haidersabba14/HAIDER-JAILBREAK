import importlib.util,json,tempfile,unittest,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("goldhen_manager",ROOT/"scripts/goldhen_manager.py")
module=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(module)
class GoldHENManagerTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.path=Path(self.tmp.name)/"artifact.bin"; self.path.write_bytes(b"test-artifact")
  self.old=module.REGISTRY; module.REGISTRY=Path(self.tmp.name)/"registry.json"
 def tearDown(self): module.REGISTRY=self.old; self.tmp.cleanup()
 def registry(self,sha):
  module.REGISTRY.write_text(json.dumps({"records":[{"id":"test","version":"test","status":"community-reported","firmware":["13.52"],"source_url":"https://example.org","artifact_sha256":sha}]}))
 def test_missing_hash(self):
  self.registry(None); ok,msg=module.verify_local_artifact("test",self.path); self.assertFalse(ok); self.assertIn("No trusted SHA-256",msg)
 def test_matching_hash(self):
  self.registry(hashlib.sha256(b"test-artifact").hexdigest()); self.assertTrue(module.verify_local_artifact("test",self.path)[0])
 def test_mismatch(self):
  self.registry("0"*64); self.assertFalse(module.verify_local_artifact("test",self.path)[0])
if __name__=="__main__": unittest.main()
