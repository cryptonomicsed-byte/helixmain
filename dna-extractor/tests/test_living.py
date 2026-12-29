import sys, unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from living import (freshness, freshness_report, card_diff, diff_markdown,
                    propose_bundle, route_context, issue_passport,
                    verify_passport, consume_minutes, inherit, propagation_list)

NOW = datetime(2026, 12, 25, tzinfo=timezone.utc)
def claim(field, days_ago=0, conf=0.9, value="x", status="draft"):
    return {"field": field, "value": value, "confidence": conf, "status": status,
            "fetched_at": (NOW - timedelta(days=days_ago)).isoformat()}

class Freshness(unittest.TestCase):
    def test_hours_decay_fast_brand_slow(self):
        h = freshness(claim("identity.hours", 7), NOW)
        b = freshness(claim("brand.headings", 7), NOW)
        self.assertAlmostEqual(h["freshness_ratio"], 0.5, places=3)
        self.assertGreater(b["freshness_ratio"], 0.95)
    def test_stale_critical_asks_owner(self):
        r = freshness(claim("identity.hours", 30), NOW)
        self.assertTrue(r["stale"]); self.assertEqual(r["quote_gate"], "ask_owner_before_quoting")
    def test_stale_noncritical_warns(self):
        r = freshness(claim("brand.headings", 400), NOW)
        self.assertEqual(r["quote_gate"], "quote_with_stale_warning")
    def test_report(self):
        rep = freshness_report([claim("identity.hours", 30), claim("voice.tone", 1)], NOW)
        self.assertEqual(rep["stale_critical"], 1)
        self.assertIn("identity.hours", rep["ask_owner_fields"])

class Diff(unittest.TestCase):
    def test_changed_added_removed_nulls(self):
        old = {"record_hash": "a", "claims": [claim("identity.hours", value="9-5"),
                                              claim("identity.phone", value="111")],
               "nulls": ["doors.booking"], "conflicts": [1]}
        new = {"record_hash": "b", "claims": [claim("identity.hours", value="9-9"),
                                              claim("doors.booking", value="url")],
               "nulls": [], "conflicts": []}
        d = card_diff(old, new)
        self.assertEqual(d["summary"]["changed"], 1)
        self.assertEqual(d["changed"][0]["severity"], "high")
        self.assertEqual(d["nulls_resolved"], ["doors.booking"])
        self.assertIn("CHANGED", diff_markdown(d))

class Negotiation(unittest.TestCase):
    def setUp(self):
        rules = {"allowed_categories": ["dinner_bundle"], "max_discount_pct": 10,
                 "referral_pct_range": [5, 10], "owner_preapproved": True}
        self.a = {"name": "Hotel", "negotiation_rules": rules}
        self.b = {"name": "Rest", "negotiation_rules": dict(rules)}
    def test_within_rules_split(self):
        r = propose_bundle(self.a, self.b, {"label": "x", "category": "dinner_bundle",
                                            "list_price": 100, "discount_pct": 10,
                                            "referral_pct": 10})
        self.assertEqual(r["status"], "mock_proposed_within_preapproved_rules")
        self.assertEqual(r["customer_price"], 90); self.assertEqual(r["referral_amount"], 9)
        self.assertFalse(r["executed"])
    def test_outside_rules_blocked(self):
        r = propose_bundle(self.a, self.b, {"label": "x", "category": "spa",
                                            "list_price": 100, "discount_pct": 50,
                                            "referral_pct": 1})
        self.assertEqual(r["status"], "blocked_outside_rules"); self.assertTrue(r["reasons"])
    def test_needs_owner_approval(self):
        self.b["negotiation_rules"]["owner_preapproved"] = False
        r = propose_bundle(self.a, self.b, {"label": "x", "category": "dinner_bundle",
                                            "list_price": 100, "discount_pct": 5,
                                            "referral_pct": 5})
        self.assertEqual(r["status"], "mock_proposed_needs_owner_approval")

class Context(unittest.TestCase):
    def test_table_lunch_tourist(self):
        r = route_context("table", 12, "tourist", True)
        self.assertEqual(r["job"], "order_and_story"); self.assertIn("ordering", r["allowed_doors"])
    def test_receipt_regular(self):
        r = route_context("receipt", 20, "regular", True)
        self.assertEqual(r["job"], "review_reorder_warranty"); self.assertEqual(r["minute_cap"], 10)
    def test_closed_box_preorder(self):
        r = route_context("box", 1, "first_time", False)
        self.assertEqual(r["job"], "closed_preorder_and_hours")
    def test_personality_unchanged(self):
        self.assertIn("unchanged", route_context("plaque", 10, "member", True)["personality"])

class Passport(unittest.TestCase):
    def test_issue_verify_proof(self):
        p = issue_passport("sha256:x", "holder1", ["visit", "warranty"], 30, now=NOW)
        self.assertTrue(verify_passport(p, now=NOW, proof="warranty")["valid"])
        self.assertFalse(verify_passport(p, now=NOW, proof="purchase")["valid"])
    def test_tamper_fails(self):
        p = issue_passport("sha256:x", "holder1", ["visit"], 30, now=NOW)
        p["ticket_minutes"] = 9999
        self.assertFalse(verify_passport(p, now=NOW)["valid"])
    def test_expiry_and_consume(self):
        p = issue_passport("sha256:x", "h", ["visit"], 30, days_valid=1, now=NOW)
        self.assertTrue(verify_passport(p, now=NOW + timedelta(days=2))["expired"])
        ok = consume_minutes(p, 10, now=NOW); self.assertTrue(ok["ok"]); self.assertEqual(ok["balance"], 20)
        self.assertFalse(consume_minutes(ok["passport"], 25, now=NOW)["ok"])

class Franchise(unittest.TestCase):
    def test_genes_down_local_overrides_locked_blocked(self):
        parent = [claim("visual.theme_color", value="#111"), claim("voice.tone", value="warm"),
                  claim("identity.phone", value="parent-phone")]
        loc = [claim("identity.hours", value="local"), claim("visual.theme_color", value="#000")]
        r = inherit(parent, loc)
        fields = {c["field"]: c for c in r["claims"]}
        self.assertEqual(fields["visual.theme_color"]["value"], "#111")
        self.assertEqual(fields["identity.hours"]["inherited_from"], "location")
        self.assertNotIn("identity.phone", fields)  # not a gene, not inherited
        self.assertEqual(len(r["blocked_overrides"]), 1)
    def test_corporate_override_and_propagation(self):
        parent = [claim("visual.theme_color", value="#111")]
        loc = [claim("visual.theme_color", value="#000")]
        r = inherit(parent, loc, corporate_override=True)
        self.assertEqual(r["claims"][0]["value"], "#000")
        p = propagation_list("brand.headings",
                             [{"name": "A", "local_overrides": []},
                              {"name": "B", "local_overrides": ["brand.headings"]}])
        self.assertEqual(p["updates"], ["A"]); self.assertEqual(p["skipped_local_override"], ["B"])
        p2 = propagation_list("visual.theme_color",
                              [{"name": "B", "local_overrides": ["visual.theme_color"]}])
        self.assertEqual(p2["updates"], ["B"])  # locked gene propagates anyway

if __name__ == "__main__":
    unittest.main()
