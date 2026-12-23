#!/usr/bin/env python3
"""Read-only GoldHEN metadata manager and local SHA-256 verifier; never executes binaries."""
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REGISTRY=ROOT/"data/goldhen/registry.json"
def load_registry(): return json.loads(REGISTRY.read_text(encoding="utf-8")).get("records",[])
def verify_local_artifact(record_id,artifact):
    records=[r for r in load_registry() if r.get("id")==record_id]
    if not records: return False,"Unknown registry record."
    expected=records[0].get("artifact_sha256")
    if not expected: return False,"No trusted SHA-256 is recorded; artifact cannot be verified."
    digest=hashlib.sha256(Path(artifact).read_bytes()).hexdigest()
    return digest.lower()==expected.lower(),digest
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--list",action="store_true")
    p.add_argument("--verify",nargs=2,metavar=("RECORD_ID","FILE"))
    a=p.parse_args()
    if a.verify:
        ok,detail=verify_local_artifact(a.verify[0],Path(a.verify[1]))
        print(("VERIFIED: " if ok else "NOT VERIFIED: ")+detail); return 0 if ok else 2
    for r in load_registry():
        print(f'{r.get("id")} | {r.get("version")} | {r.get("status")} | firmware={",".join(r.get("firmware",[]))}')
        print(f'  source: {r.get("source_url")}'); print(f'  SHA-256: {r.get("artifact_sha256") or "not supplied"}')
    return 0
if __name__=="__main__": raise SystemExit(main())
