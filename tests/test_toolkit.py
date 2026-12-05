import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from proofgraph.discovery import build,search,fingerprint
from proofgraph.sandbox import plan
from proofgraph.evidence import envelope,intact
from proofgraph.intelligence import rank_gaps
from proofgraph.contribution import prepare
from proofgraph.benchmark import run
from proofgraph.api import rpc

class Toolkit(unittest.TestCase):
    def setUp(self):
        self.registry=json.loads(Path("records/registry.json").read_text())
        self.catalogue=json.loads(Path("records/catalogue.json").read_text())
    def test_alias(self):
        with sqlite3.connect(":memory:") as db:
            build(db,self.registry,self.catalogue)
            result=search(db,"JSP-000412")
            self.assertEqual(result[0]["id"],"jsp:000412:i")
            self.assertEqual(result[0]["classification"],"candidate_only")
    def test_quantifier_fingerprint(self):
        self.assertNotEqual(fingerprint("∀ x ∃ y P x y"),fingerprint("∃ y ∀ x P x y"))
    def test_sandbox(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"Test.lean").touch()
            args=plan("verifier@sha256:"+"a"*64,d,"Test.lean")
            self.assertIn("--network=none",args)
            self.assertIn("--read-only",args)
            with self.assertRaises(ValueError):
                plan("verifier:latest",d,"Test.lean")
            with self.assertRaises(ValueError):
                plan("verifier@sha256:"+"a"*64,d,"../Test.lean")
    def test_evidence(self):
        record=envelope({"registry":"records/registry.json"},{"status":"pending_replay"})
        self.assertTrue(intact(record))
        record["payload"]["metadata"]["status"]="verified"
        self.assertFalse(intact(record))
        with self.assertRaises(ValueError):
            envelope({},{"status":"verified"})
    def test_gaps(self):
        rows=rank_gaps(self.registry,json.loads(Path("records/dependencies.json").read_text()))
        self.assertEqual(len(rows),3)
        self.assertTrue(all(r["status"]=="hypothesis_only" for r in rows))
    def test_contribution(self):
        text=prepare(self.registry,json.loads(Path("records/snapshots/erdos-0514.json").read_text()),"erdos:514")
        self.assertIn("HongJin He",text)
        self.assertIn("migration_required",text)
        self.assertIn("no certified composition",text)
    def test_benchmark(self):
        result=run()
        self.assertEqual(result["top1_hits"],100)
        self.assertEqual(result["certified_proofs"],0)
    def test_rpc(self):
        result=rpc({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_claims","arguments":{"query":"JSP-000412"}}})
        self.assertIn("jsp:000412:i",result["result"]["content"][0]["text"])
