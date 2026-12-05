import unittest
from proofgraph.sources import github_url,acquire,jsp_entries,palomar_query

class SourceTests(unittest.TestCase):
    def test_pinned(self):
        row=acquire("owner/repo","a"*40,"data/test.txt",reader=lambda u:b"abc")
        self.assertEqual(row["bytes"],3)
        self.assertEqual(row["sha256"],"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        for revision,path in (("main","data/a"),("a"*40,"../a")):
            with self.assertRaises(ValueError):
                github_url("owner/repo",revision,path)
    def test_jsp(self):
        result=jsp_entries("## JSP-000412 · Test problem\n\n| Field | Content |\n| --- | --- |\n| Current status | Open |\n| Lean proof | No |\n")
        self.assertEqual(result[0]["reported_status"],"Open")
        self.assertFalse(result[0]["certified"])
    def test_palomar(self):
        result=palomar_query("JSP-000412",reader=lambda u:b'{"results":[]}')
        self.assertEqual(result["classification"],"external_registry_response_uninterpreted")
