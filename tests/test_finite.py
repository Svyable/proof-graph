import collections
import unittest
from proofgraph.finite import corpus,generate,relation

class FiniteTests(unittest.TestCase):
    def test_categories(self):
        rows=corpus()
        self.assertEqual(collections.Counter(r["relation"] for r in rows),dict.fromkeys(("equivalent","implies","reverse_implies","refutes","unresolved"),20))
        self.assertEqual(generate(rows).count("theorem certificate_"),80)
    def test_direction(self):
        self.assertEqual(relation(1,3),"implies")
        self.assertEqual(relation(3,1),"reverse_implies")
        self.assertEqual(relation(1,2),"refutes")
        self.assertEqual(relation(3,5),"unresolved")
    def test_reject_wrong_label(self):
        with self.assertRaises(ValueError):
            generate([{"a":1,"b":3,"relation":"equivalent"}])
