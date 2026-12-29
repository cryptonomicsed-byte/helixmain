import copy, json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import darkweb_exposure as dx
import validator

AUTH = dx.ExposureAuthorization(
    owner_authorized=True,
    assets=[{"asset_type": "domain", "asset": "example.com"},
            {"asset_type": "business_email", "asset": "ops@example.com"},
            {"asset_type": "brand", "asset": "Example Co"}],
    expires="2099-01-01")

MOCK = dx.MockExposureAdapter({
    ("domain", "example.com"): [
        {"category": "credential_leak_mention", "severity": "high",
         "first_seen": "2026-12-01", "mention_count": 3,
         "record_count_hint": 1200,
         "summary": "Domain appears in a credential combo list; "
                    "contact admin@other.example or +1 555 010 2233"},
        {"category": "impersonation", "severity": "medium",
         "summary": "Lookalike storefront using brand name"},
        {"category": "stolen_data_sale", "severity": "critical",
         "summary": "must never be stored"},
        {"category": "breach_mention", "severity": "critical",
         "password": "hunter2", "summary": "has forbidden field"},
        {"category": "brand_mention", "severity": "low",
         "summary": "see abcdefghijklmnop.onion for details"},
        {"category": "brand_mention", "severity": "low",
         "summary": "password=supersecret mentioned"},
    ],
})


class TestAuthorization(unittest.TestCase):
    def test_no_auth_refused(self):
        bad = dx.ExposureAuthorization(False, AUTH.assets, expires="2099-01-01")
        with self.assertRaises(PermissionError):
            dx.run_exposure_check(bad, "domain", "example.com", MOCK)
    def test_out_of_scope_refused(self):
        with self.assertRaises(PermissionError):
            dx.run_exposure_check(AUTH, "domain", "other.com", MOCK)
    def test_expired_refused(self):
        old = dx.ExposureAuthorization(True, AUTH.assets, expires="2020-01-01")
        with self.assertRaises(PermissionError):
            dx.run_exposure_check(old, "domain", "example.com", MOCK)
    def test_wrong_purpose_refused(self):
        bad = dx.ExposureAuthorization(True, AUTH.assets, purpose="marketing",
                                       expires="2099-01-01")
        with self.assertRaises(PermissionError):
            dx.run_exposure_check(bad, "domain", "example.com", MOCK)


class TestSafetyGates(unittest.TestCase):
    def setUp(self):
        self.r = dx.run_exposure_check(AUTH, "domain", "example.com", MOCK)
        self.app = self.r["appendix"]["darkweb_exposure"]
    def test_prohibited_and_forbidden_dropped(self):
        cats = [a["category"] for a in self.app["alerts"]]
        self.assertNotIn("stolen_data_sale", cats)
        self.assertNotIn("breach_mention", cats)  # password field -> dropped
        self.assertEqual(self.app["dropped_count"], 3)  # + onion summary
        blob = json.dumps(self.r)
        self.assertNotIn("hunter2", blob)
        self.assertNotIn("must never be stored", blob)
        self.assertNotIn(".onion", blob)
    def test_personal_and_secret_redacted(self):
        blob = json.dumps(self.r)
        self.assertNotIn("admin@other.example", blob)
        self.assertNotIn("555 010 2233", blob)
        self.assertNotIn("supersecret", blob)
    def test_appendix_only_lowest_rank(self):
        self.assertFalse(self.app["acting"]); self.assertFalse(self.app["quotable"])
        self.assertEqual(self.app["source_rank"], 1)
        self.assertLess(dx.SOURCE_RANK, 5)  # below inferred
        for a in self.app["alerts"]:
            self.assertFalse(a["acting"]); self.assertFalse(a["quotable"])
    def test_owner_questions_defensive(self):
        qs = self.r["owner_questions"]
        self.assertEqual(qs[0]["severity"], "high")
        self.assertIn("Rotate", qs[0]["question"])
        self.assertNotIn("buy", qs[0]["question"].lower().replace("do not buy", ""))
    def test_email_asset_hashed(self):
        r = dx.run_exposure_check(AUTH, "business_email", "ops@example.com",
                                  dx.MockExposureAdapter())
        blob = json.dumps(r)
        self.assertNotIn("ops@example.com", blob)
        self.assertIn("example.com", blob)  # domain only
    def test_live_adapter_raises_no_tor(self):
        with self.assertRaises(RuntimeError):
            dx.LiveExposureAdapter().fetch("domain", "example.com")


class TestCardIntegration(unittest.TestCase):
    def test_attach_appendix_claims_untouched(self):
        doc = json.loads((Path(__file__).parent.parent /
                          "benchmark/nostlink/claims.json").read_text())
        before = copy.deepcopy(doc["claims"])
        r = dx.run_exposure_check(AUTH, "domain", "example.com", MOCK)
        out = dx.attach_appendix(doc, r)
        self.assertEqual(out["claims"], before)
        self.assertIn("darkweb_exposure", out["appendix"])
        self.assertEqual(validator.recompute_hash(out),
                         validator.recompute_hash(doc))
    def test_validator_rejects_darkweb_claim(self):
        doc = json.loads((Path(__file__).parent.parent /
                          "benchmark/nostlink/claims.json").read_text())
        doc["claims"] = doc["claims"] + [{
            "field": "identity.phone", "value": "555", "source_url": "x",
            "sources": ["x"], "fetched_at": "2026-12-25", "extractor": "dx",
            "extractor_version": "0.1.0", "evidence": "e", "confidence": 0.5,
            "status": "draft", "source_kind": "darkweb_exposure",
            "source_rank": 1}]
        res = validator.validate(doc, {"status": "draft"})
        self.assertFalse(res["valid"], res)
        self.assertTrue(any("appendix-only" in e for e in res["errors"]))


if __name__ == "__main__":
    unittest.main()
