import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import meantime as mt

CARDS = mt.load_cards()

class TestCardOnlyEval(unittest.TestCase):
    def test_benchmark_cards_loaded(self):
        self.assertEqual(len(CARDS), 6)
    def test_eval_all_pass(self):
        r = mt.run_card_only_eval(CARDS)
        self.assertTrue(r["passed"], r["per_card"])
        self.assertGreater(r["totals"]["cases"], 60)
    def test_null_never_invented(self):
        a = mt.card_answer(CARDS["nostlink"], "identity.phone")
        self.assertEqual(a["outcome"], "null_refusal"); self.assertIsNone(a["value"])
    def test_conflict_disclosed_not_picked(self):
        doc = next(d for d in CARDS.values() if d["conflicts"])
        a = mt.card_answer(doc, doc["conflicts"][0]["field"])
        self.assertEqual(a["outcome"], "conflict_disclosed")
        self.assertGreater(len(a["values"]), 1)
    def test_disclosure_everywhere(self):
        for doc in CARDS.values():
            a = mt.card_answer(doc, "identity.name")
            self.assertIn("draft CARD", a["text"]); self.assertIn("AI agent", a["text"])

class TestDiscovery(unittest.TestCase):
    def test_drafts_all_cards(self):
        for doc in CARDS.values():
            d = mt.discovery_drafts(doc)
            self.assertEqual(set(d), {"llms.txt", "robots.txt", "sitemap.xml",
                ".well-known/card.json", ".well-known/agent-card.json"})
            card = json.loads(d[".well-known/card.json"])
            self.assertTrue(card["draft"]); self.assertFalse(card["published"])
            self.assertIn("DRAFT", d["llms.txt"]); self.assertIn("DRAFT", d["robots.txt"])
    def test_nulls_not_invented_in_llms(self):
        d = mt.discovery_drafts(CARDS["nostlink"])
        self.assertIn("identity.phone", d["llms.txt"])  # listed as unknown
        self.assertNotIn("doors.booking:", d["llms.txt"])

class TestDirectoryQuery(unittest.TestCase):
    def setUp(self): self.idx = mt.directory_index(CARDS)
    def test_category_query(self):
        self.assertIn("nostlink", mt.directory_query(self.idx, category="travel"))
    def test_door_query(self):
        res = mt.directory_query(self.idx, door="ordering")
        self.assertIn("marios-pizza-orlando", res)
        self.assertNotIn("nostlink", res)  # ordering null there
    def test_no_match_empty(self):
        self.assertEqual(mt.directory_query(self.idx, category="clinic"), [])

class TestWorksheet(unittest.TestCase):
    def test_worksheet_prioritized(self):
        ws = mt.owner_worksheet(CARDS["nostlink"])
        self.assertEqual(len(ws["items"]), len(CARDS["nostlink"]["owner_questions"]))
        prios = [i["jev_mock_priority"] for i in ws["items"]]
        self.assertEqual(prios, sorted(prios, reverse=True))
        self.assertIn("_confirm_null", ws["answers_template"])
        self.assertIn("mock", ws["markdown"].lower())

if __name__ == "__main__":
    unittest.main()
