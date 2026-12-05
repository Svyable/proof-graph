"""Deterministic synthetic retrieval benchmark; no proof success claims."""
import json
import sqlite3
import time
from proofgraph.discovery import build,search

def run():
    claims=[];mappings=[];cases=[]
    for i in range(100):
        cid=f"synthetic:{i}";pid=f"case:{i}";alias=f"EXT-{i:03}"
        claims.append({"id":cid,"problem":pid,"statement":f"Every object of family {i} satisfies property P before Q.","sources":["https://example.invalid/synthetic"],"status":"candidate"})
        mappings.append({"claim":cid,"ecosystem":"synthetic","external_id":alias,"url":"https://example.invalid/synthetic"})
        cases.append((alias,cid))
    registry={"schema_version":"0.1","claims":claims,"relations":[],"gaps":[]}
    start=time.perf_counter()
    with sqlite3.connect(":memory:") as db:
        build(db,registry,{"mappings":mappings})
        hits=0
        for query,expected in cases:
            rows=search(db,query)
            hits+=bool(rows and rows[0]["id"]==expected)
    return {"dataset":"synthetic_identifier_retrieval_v1","cases":len(cases),"top1_hits":hits,"elapsed_seconds":time.perf_counter()-start,"certified_proofs":0,"limitations":"Identifier retrieval only; not a mathematical equivalence benchmark."}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
