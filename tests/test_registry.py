import copy
import json
import unittest
from pathlib import Path
from proofgraph.__main__ import validate

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("records/registry.json").read_text())

    def test_fixture(self):
        self.assertEqual(validate(self.data), self.data)

    def test_reject_false_certification(self):
        for collection in ("claims", "relations"):
            data = copy.deepcopy(self.data)
            data[collection][0]["status"] = "verified"
            with self.assertRaises(ValueError):
                validate(data)

    def test_missing_endpoint(self):
        self.data["relations"][0]["target"] = "unknown"
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_duplicate_claim(self):
        self.data["claims"].append(self.data["claims"][0])
        with self.assertRaises(ValueError):
            validate(self.data)
