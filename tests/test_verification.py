import copy
import json
import unittest
from pathlib import Path
from proofgraph.audit import audit_output
from proofgraph.snapshot import compare

class AuditTests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(audit_output("'T' does not depend on any axioms\n", "T")["status"], "allowlist_pass")
    def test_transitive_admission(self):
        self.assertEqual(audit_output("'T' depends on axioms: [propext, sorryAx]", "T")["forbidden"], ["sorryAx"])
    def test_unknown_axiom(self):
        self.assertEqual(audit_output("'T' depends on axioms: [Hidden.fact]", "T")["status"], "blocked")
    def test_allowed(self):
        self.assertEqual(audit_output("'T' depends on axioms: [propext, Classical.choice, Quot.sound]", "T")["status"], "allowlist_pass")
    def test_fail_closed(self):
        line = "'T' does not depend on any axioms"
        for output in ("", "'Other' does not depend on any axioms", line+"\n"+line):
            with self.assertRaises(ValueError):
                audit_output(output, "T")

class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("records/snapshots/erdos-0514.json").read_text())
    def test_mismatch(self):
        result = compare(self.data)
        self.assertEqual(set(result["differences"]), {"toolchain", "mathlib"})
        self.assertFalse(result["composition_verified"])
    def test_matching_pins_not_certified(self):
        self.data["sources"][1]["toolchain"] = self.data["sources"][0]["toolchain"]
        self.data["sources"][1]["mathlib"] = self.data["sources"][0]["mathlib"]
        self.assertFalse(compare(self.data)["composition_verified"])
    def test_unpinned(self):
        self.data["sources"][0]["revision"] = "main"
        with self.assertRaises(ValueError):
            compare(self.data)
