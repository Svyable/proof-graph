"""Rebuildable local catalogue and candidate retrieval; never proves a relation."""
import argparse
import hashlib
import json
import re
import sqlite3
from pathlib import Path
from proofgraph.__main__ import validate

def tokens(text):
    return set(re.findall(r"[\w]+", text.casefold()))

def fingerprint(text):
    # Lexical only: retain punctuation, case and quantifier order.
    return hashlib.sha256(" ".join(text.split()).encode()).hexdigest()

def build(db, registry, catalogue):
    validate(registry)
    with db:
        db.executescript("DROP TABLE IF EXISTS claims; DROP TABLE IF EXISTS crosswalk; CREATE TABLE claims(id TEXT PRIMARY KEY, problem TEXT NOT NULL, statement TEXT NOT NULL, fingerprint TEXT NOT NULL, status TEXT NOT NULL); CREATE TABLE crosswalk(claim TEXT NOT NULL, ecosystem TEXT NOT NULL, external_id TEXT NOT NULL, url TEXT NOT NULL, PRIMARY KEY(claim, ecosystem, external_id));")
        ids = {c["id"] for c in registry["claims"]}
        for c in registry["claims"]:
            db.execute("INSERT INTO claims VALUES(?,?,?,?,?)", (c["id"],c["problem"],c["statement"],fingerprint(c["statement"]),c["status"]))
        for row in catalogue["mappings"]:
            if row["claim"] not in ids or not row["url"].startswith("https://"):
                raise ValueError("invalid crosswalk")
            db.execute("INSERT INTO crosswalk VALUES(?,?,?,?)", tuple(row[k] for k in ("claim","ecosystem","external_id","url")))

def search(db, query, limit=20):
    q = tokens(query)
    rows = []
    for id_, problem, statement, fp, status in db.execute("SELECT * FROM claims"):
        aliases = [r[0] for r in db.execute("SELECT external_id FROM crosswalk WHERE claim=?", (id_,))]
        exact = query.casefold() in {x.casefold() for x in [id_,problem,*aliases]}
        words = tokens(statement)
        similarity = len(q & words) / max(1,len(q | words))
        if exact or similarity:
            rows.append({"id":id_,"problem":problem,"statement":statement,"status":status,"fingerprint":fp,"score":round(1+similarity if exact else similarity,6),"classification":"candidate_only"})
    return sorted(rows,key=lambda r:(-r["score"],r["id"]))[:limit]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--registry",type=Path,default=Path("records/registry.json"))
    p.add_argument("--catalogue",type=Path,default=Path("records/catalogue.json"))
    p.add_argument("--db",default=":memory:")
    p.add_argument("query")
    a=p.parse_args()
    with sqlite3.connect(a.db) as db:
        build(db,json.loads(a.registry.read_text()),json.loads(a.catalogue.read_text()))
        print(json.dumps(search(db,a.query),indent=2))
if __name__=="__main__":
    main()
