import copy, json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import dna_extractor as dx
import validator, mcp_server

HERE = Path(__file__).resolve().parent.parent


def sample_doc():
    return json.loads((HERE / "samples/helixmain/claims.json").read_text())


class TestValidator(unittest.TestCase):
    def test_sample_dirs_valid(self):
        for s in ("helixmain", "big-apple-pizza"):
            r = validator.validate_dir(str(HERE / "samples" / s))
            self.assertTrue(r["valid"], r["errors"])

    def test_tampered_claim_breaks_hash(self):
        doc = sample_doc()
        doc["claims"][0]["value"] = "tampered"
        r = validator.validate(doc)
        self.assertFalse(r["valid"])
        self.assertTrue(any("record_hash mismatch" in e for e in r["errors"]))

    def test_silent_critical_gap_rejected(self):
        doc = sample_doc()
        doc["nulls"] = [n for n in doc["nulls"] if n != "identity.phone"]
        r = validator.validate(doc)
        self.assertTrue(any("silent gap" in e for e in r["errors"]))

    def test_null_with_active_claim_rejected(self):
        doc = sample_doc()
        doc["nulls"] = doc["nulls"] + ["identity.email"]  # email is present
        r = validator.validate(doc)
        self.assertTrue(any("listed null but has an active claim" in e
                            for e in r["errors"]))

    def test_owner_confirmed_with_nulls_rejected(self):
        doc = sample_doc()
        r = validator.validate(doc, {"format": "business-card/0.1", "id": "x",
                                     "version": "2", "status": "owner-confirmed",
                                     "record_hash": doc["record_hash"],
                                     "previous_hash": "sha256:" + "0" * 64})
        self.assertTrue(any("owner-confirmed but" in e for e in r["errors"]))

    def test_bad_rank_and_confidence(self):
        doc = sample_doc()
        doc["claims"][0]["source_rank"] = 99
        doc["claims"][1]["confidence"] = 1.5
        r = validator.validate(doc)
        self.assertTrue(any("source_rank" in e for e in r["errors"]))
        self.assertTrue(any("confidence" in e for e in r["errors"]))


class TestExtractorFixes(unittest.TestCase):
    def test_non_org_schema_name_not_identity(self):
        html = """<html><head>
        <script type="application/ld+json">{"@type":"WebPage","name":"Menu — X"}</script>
        <script type="application/ld+json">{"@type":"Person","name":"Jane Doe"}</script>
        <script type="application/ld+json">{"@type":"Restaurant","name":"Real Name",
        "telephone":"407-555-0100"}</script></head><body>hi</body></html>"""
        claims, _ = dx.extract_page("https://example.com/", html, dx.now())
        names = [c.value for c in claims if c.field == "identity.name"]
        self.assertEqual(names, ["Real Name"])

    def test_multilingual_not_conflict(self):
        mk = lambda v: dx.Claim("identity.language", v, "https://e.com/",
                                dx.now(), "t", "0", "lang", .9, "draft",
                                "meta", 20, ["https://e.com/"])
        conflicts, _, _ = dx.fuse([mk("en"), mk("en-US"), mk("es")])
        self.assertEqual([c for c in conflicts
                          if c["field"] == "identity.language"], [])


    def test_external_ordering_door(self):
        html = ('<html><body><a href="https://pos.example.net/order">Order</a>'
                '<a href="https://facebook.com/book">fb</a></body></html>')
        claims, _ = dx.extract_page("https://shop.example.com/", html, dx.now())
        doors = [c.value for c in claims if c.field == "doors.ordering"]
        self.assertEqual(doors, ["https://pos.example.net/order"])
        self.assertEqual([c for c in claims if c.field == "doors.booking"], [])


class TestMcp(unittest.TestCase):
    def call(self, method, params=None, mid=1):
        return mcp_server.handle({"jsonrpc": "2.0", "id": mid,
                                  "method": method, "params": params or {}})

    def test_initialize_and_tools_list(self):
        r = self.call("initialize", {"protocolVersion": "2024-11-05"})
        self.assertEqual(r["result"]["serverInfo"]["name"],
                         "nostlink-dna-extractor")
        names = [t["name"] for t in self.call("tools/list")["result"]["tools"]]
        self.assertEqual(names, ["extract", "validate", "coverage", "decide_mock", "freshness", "context_route"])

    def test_validate_coverage_decide_tools(self):
        for tool in ("validate", "coverage", "decide_mock"):
            r = self.call("tools/call", {"name": tool, "arguments": {
                "dir": "dna-extractor/samples/helixmain"}})
            self.assertFalse(r["result"]["isError"], r)
            self.assertIn("structuredContent", r["result"])
        v = self.call("tools/call", {"name": "validate", "arguments": {
            "dir": "dna-extractor/samples/helixmain"}})
        self.assertTrue(v["result"]["structuredContent"]["valid"])
        d = self.call("tools/call", {"name": "decide_mock", "arguments": {
            "dir": "dna-extractor/samples/helixmain"}})
        self.assertTrue(d["result"]["structuredContent"]["suggestions_only"])

    def test_path_escape_and_unknown_tool(self):
        r = self.call("tools/call", {"name": "validate",
                                     "arguments": {"dir": "/etc"}})
        self.assertTrue(r["result"]["isError"])
        r = self.call("tools/call", {"name": "nope", "arguments": {}})
        self.assertEqual(r["error"]["code"], -32602)

    def test_notification_no_response(self):
        self.assertIsNone(mcp_server.handle(
            {"jsonrpc": "2.0", "method": "notifications/initialized"}))


if __name__ == "__main__":
    unittest.main()
