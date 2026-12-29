import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import jev_decision as jd

CLAIMS = [
    {"field": "identity.name", "value": "Joe's Pizza", "confidence": 0.8,
     "evidence": "meta og:site_name", "status": "draft"},
    {"field": "identity.name", "value": "Joes Pizza LLC", "confidence": 0.92,
     "evidence": "JSON-LD name", "status": "draft"},
]

class TestJev(unittest.TestCase):
    def setUp(self): self.mock = jd.MockJevAdapter()
    def test_conflict_suggestion_is_candidate(self):
        r = jd.adjudicate_conflict(self.mock, "identity.name", CLAIMS)
        self.assertIn(r.value, [c["value"] for c in CLAIMS])
        self.assertIn(r.action, ("suggest", "owner_question"))
    def test_never_overwrites_owner_confirmed(self):
        claims = [dict(CLAIMS[0], status="owner-confirmed"), CLAIMS[1]]
        r = jd.adjudicate_conflict(self.mock, "identity.name", claims)
        self.assertEqual(r.action, "blocked")
    def test_exact_field_goes_to_owner(self):
        claims = [dict(c, field="identity.phone") for c in CLAIMS]
        r = jd.adjudicate_conflict(self.mock, "identity.phone", claims)
        self.assertEqual(r.action, "owner_question")
    def test_invented_choice_blocked(self):
        r = jd.DecisionResult("vertical_taxonomy", "choice", "spaceship", 0.99)
        self.assertEqual(jd.guard(r, candidates=jd.VERTICALS).action, "blocked")
    def test_low_confidence_owner_question(self):
        r = jd.DecisionResult("claim_trust", "score", 0.5, 0.4)
        self.assertEqual(jd.guard(r).action, "owner_question")
    def test_trust_and_readiness_scores_bounded(self):
        self.assertTrue(0 <= jd.claim_trust(self.mock, CLAIMS[1], 2).value <= 1)
        self.assertTrue(0 <= jd.card_readiness(
            self.mock, {"filled": 10, "nulls": 2, "conflicts": 1}).value <= 1)
    def test_null_gate_absent_stays_null(self):
        self.assertFalse(jd.null_gate(self.mock, "brand.voice", None).value)
    def test_vertical_and_routing_from_options(self):
        self.assertIn(jd.choose_vertical(self.mock, {"schema_types": ["Restaurant"]}).value,
                      jd.VERTICALS)
        self.assertIn(jd.route_specialist(self.mock, "order pizza").value, jd.SPECIALISTS)
    def test_question_priority_critical_first(self):
        ranked = jd.prioritize_questions(self.mock,
            ["brand.voice tone?", "identity.phone not found"])
        self.assertIn("phone", ranked[0][0])
    def test_http_stub_no_network(self):
        payload = jd.HttpJevAdapter().payload(
            jd.DecisionRequest("claim_trust", "score", {"confidence": 0.5}))
        self.assertEqual(payload["model"], "typesafe/jev-1.16")
        with self.assertRaises(NotImplementedError):
            jd.HttpJevAdapter().decide(
                jd.DecisionRequest("claim_trust", "score", {}))
    def test_bundle_does_not_mutate_claims(self):
        import copy; before = copy.deepcopy(CLAIMS)
        out = jd.decisions_for(CLAIMS, [{"field": "identity.name"}], ["x"], ["identity.phone?"])
        self.assertEqual(CLAIMS, before)
        self.assertTrue(out["suggestions_only"] and out["conflicts"])

if __name__ == "__main__":
    unittest.main()
