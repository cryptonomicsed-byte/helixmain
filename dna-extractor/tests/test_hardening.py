import json, sys, unittest
from dataclasses import asdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import dna_extractor as dx
import semantic as sem
import owner_confirm as oc
import eval_harness
from test_dna_extractor import HTML

class TestSemantic(unittest.TestCase):
    def setUp(self):
        raw = dx.extract("https://example.com/", HTML, "2026-12-25T00:00:00Z")
        merged, _ = dx.merge_claims(raw)
        self.dicts = [asdict(c) for c in merged]
        self.sem = sem.HeuristicSemanticExtractor().extract(self.dicts)
    def test_taxonomy_and_tone_with_evidence(self):
        fields = {c.field for c in self.sem}
        self.assertIn("taxonomy.category", fields)
        for c in self.sem:
            self.assertTrue(c.evidence_span)
    def test_evidence_gate_rejects_invented_span(self):
        fake = sem.SemanticClaim("voice.tone", {"tones": ["x"]},
                                 "this span was never on the page",
                                 "https://example.com/", 0.9)
        valid, rejected = sem.validate_semantic_claims([fake], self.dicts)
        self.assertEqual(valid, []); self.assertEqual(len(rejected), 1)
    def test_no_text_no_semantic_claims(self):
        self.assertEqual(sem.HeuristicSemanticExtractor().extract([]), [])

class TestOwnerConfirm(unittest.TestCase):
    def doc(self):
        return {"url": "https://example.com/", "claims": [
            {"field": "identity.phone", "value": "555-111-1111",
             "source_url": "https://example.com/", "fetched_at": "t",
             "extractor": "x", "extractor_version": "1", "evidence": "text",
             "confidence": 0.7, "status": "draft", "source_kind": "visible",
             "source_rank": 30, "sources": ["https://example.com/"]},
            {"field": "identity.name", "value": "Joe's",
             "source_url": "https://example.com/", "fetched_at": "t",
             "extractor": "x", "extractor_version": "1", "evidence": "title",
             "confidence": 0.8, "status": "draft", "source_kind": "meta",
             "source_rank": 20, "sources": ["https://example.com/"]}]}
    def test_apply_bumps_version_and_hash_chain(self):
        doc, md = oc.apply_answers(
            self.doc(), {"identity.phone": "555-222-3333",
                         "_confirm_fields": ["identity.name"],
                         "_confirm_null": ["doors.booking"]},
            previous_version=1, previous_hash="sha256:abc",
            card_id="dna-example", source_url="https://example.com/")
        self.assertEqual(doc["version"], 2)
        self.assertEqual(doc["previous_version"], 1)
        self.assertEqual(doc["previous_hash"], "sha256:abc")
        self.assertTrue(doc["record_hash"].startswith("sha256:"))
        self.assertIn("previous_hash: sha256:abc", md)
        self.assertIn("version: 2", md)
        active = {c["field"]: c for c in doc["claims"]
                  if c["status"] == "owner-confirmed"}
        self.assertEqual(active["identity.phone"]["value"], "555-222-3333")
        self.assertEqual(active["identity.name"]["confidence"], 1.0)
        superseded = [c for c in doc["claims"] if c["status"] == "superseded"]
        self.assertEqual(len(superseded), 1)  # old phone kept in history
        self.assertNotIn("doors.booking", doc["nulls"])  # confirmed null
        self.assertEqual(doc["status"], "partially-confirmed")
    def test_hash_changes_with_answers(self):
        d1, _ = oc.apply_answers(self.doc(), {"identity.phone": "555-222-3333"},
                                 1, "sha256:abc")
        d2, _ = oc.apply_answers(self.doc(), {"identity.phone": "555-444-5555"},
                                 1, "sha256:abc")
        self.assertNotEqual(d1["record_hash"], d2["record_hash"])
    def test_no_answers_invents_nothing(self):
        doc, _ = oc.apply_answers(self.doc(), {}, 1, "sha256:abc")
        self.assertEqual(doc["applied"], [])
        self.assertIn("identity.email", doc["nulls"])

class TestEvalFixtures(unittest.TestCase):
    def test_all_fixtures_pass(self):
        expected = json.loads((eval_harness.FIX / "expected.json").read_text())
        for name, exp in expected.items():
            r = eval_harness.run_fixture(name, exp)
            self.assertTrue(r["passed"], f"{name}: {r['checks']}")

if __name__ == "__main__":
    unittest.main()
