import json,tempfile,unittest
from pathlib import Path
from apps.desktop.compatibility import assess_compatibility,choose_research_route
class FirmwareCompatibilityTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
  self.cat=self.root/"catalogue.json"; self.ev=self.root/"evidence.json"
  self.cat.write_text(json.dumps({"schema_version":1,"records":[]}))
  self.ev.write_text(json.dumps({"claims":[{"id":"scene","claim":"Community documents 13.02 through 13.52","source_url":"https://example.org/research"}]}))
 def tearDown(self): self.tmp.cleanup()
 def test_community_claim_is_not_compatibility(self):
  r=assess_compatibility("PS4 Fat","13.52",self.cat,self.ev)
  self.assertEqual(r["status"],"community-research-only"); self.assertEqual(choose_research_route(r),"manual-source-review")
 def test_firmware_inside_documented_range_is_research_only(self):
  r=assess_compatibility("PS4 Slim","13.50",self.cat,self.ev)
  self.assertEqual(r["status"],"community-research-only")
 def test_unknown_firmware(self):
  self.assertEqual(assess_compatibility("PS4 Pro","99.99",self.cat,self.ev)["status"],"no-record")
 def test_bad_model(self):
  with self.assertRaises(ValueError): assess_compatibility("PS5","13.52",self.cat,self.ev)
 def test_bad_firmware(self):
  with self.assertRaises(ValueError): assess_compatibility("PS4 Fat","13.x",self.cat,self.ev)
 def test_exact_record_precedence(self):
  self.cat.write_text(json.dumps({"schema_version":1,"records":[{"model":"PS4 Fat","firmware":"13.52","evidence":"researching","source_url":"https://example.org/source","verified_on":""}]}))
  self.assertEqual(assess_compatibility("PS4 Fat","13.52",self.cat,self.ev)["status"],"research-in-progress")
if __name__=="__main__": unittest.main()
