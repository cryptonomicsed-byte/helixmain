import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import assets, dna_extractor as dx


def claim(field, value, kind="visible", conf=0.7, sources=1):
    return dx.Claim(field=field, value=value, source_url="https://x.example/",
                    sources=["https://x.example/"] * sources,
                    fetched_at="2026-12-25T00:00:00Z", extractor="t",
                    extractor_version="0", evidence="ev", confidence=conf,
                    status="draft", source_kind=kind, source_rank=dx.RANK[kind])


class PrimaryPick(unittest.TestCase):
    def test_multi_value_not_conflict(self):
        claims = [claim("identity.phone", "555-111-1111", "visible"),
                  claim("identity.phone", "555-222-2222", "schema", 0.92, 3),
                  claim("identity.email", "a@x.example"),
                  claim("identity.email", "b@x.example", "schema", 0.9),
                  claim("identity.address", "1 Main St"),
                  claim("identity.address", "2 Oak Ave", "schema", 0.9)]
        conflicts, _, questions = dx.fuse(claims)
        self.assertEqual(conflicts, [])
        picks = dx.primary_picks(claims)
        self.assertEqual(picks["identity.phone"]["primary_suggested"], "555-222-2222")
        self.assertEqual(len(picks["identity.email"]["candidates"]), 2)
        self.assertTrue(any("confirm primary" in q for q in questions))

    def test_single_value_status(self):
        picks = dx.primary_picks([claim("identity.phone", "555-111-1111")])
        self.assertEqual(picks["identity.phone"]["status"], "single-value")


class Assets(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name) / "card"; d.mkdir()
        claims = [
            claim("identity.name", "Test Pizza", "meta", 0.8),
            claim("identity.description", "Wood-fired pizza in Orlando.", "meta", 0.75),
            claim("identity.phone", "555-111-1111", "schema", 0.92, 4),
            claim("visual.theme_color", "#123456", "meta", 0.9),
            claim("visual.logo", "https://x.example/logo.png", "schema", 0.9),
            claim("doors.ordering", "https://order.example/test", "visible", 0.45),
            claim("doors.social", "https://instagram.com/testpizza", "social", 0.8),
            claim("doors.social", "https://facebook.com/sharer/sharer.php", "social", 0.8),
            claim("offers.items", {"name": "Margherita", "price": "14.99"}, "schema", 0.9),
            claim("taxonomy.category", {"category": "food/restaurant/pizza"}, "inferred", 0.8),
        ]
        doc = {"url": "https://x.example/", "record_hash": "sha256:abc",
               "claims": [dx.asdict(c) for c in claims], "conflicts": [],
               "nulls": ["policies.allergen", "doors.booking"],
               "primary_picks": dx.primary_picks(claims)}
        (d / "claims.json").write_text(json.dumps(doc, default=str))
        self.out = Path(self.tmp.name) / "out"
        self.result = assets.generate(d, self.out)

    def tearDown(self):
        self.tmp.cleanup()

    def test_landing_palette_logo_doors_no_invention(self):
        html = (self.out / "landing.html").read_text()
        self.assertIn("#123456", html)
        self.assertIn("logo.png", html)
        self.assertIn("https://order.example/test", html)
        self.assertIn("Margherita", html)
        self.assertNotIn("allergen", html.lower().split("offerings")[0])
        self.assertNotIn("sharer", html)
        self.assertIn("owner confirmation required", html)

    def test_footprint_evidence_only(self):
        fp = json.loads((self.out / "footprint.json").read_text())
        self.assertGreaterEqual(len(fp["drafts"]), 3)
        for d in fp["drafts"]:
            self.assertTrue(d["evidence"])
        self.assertIn("policies.allergen", fp["nulls_not_invented"])

    def test_directory_packet_draft(self):
        pkt = json.loads((self.out / "directory-submit-packet.json").read_text())
        self.assertEqual(pkt["status"], "draft-not-submitted-owner-confirm-required")
        self.assertEqual(pkt["phone_primary_suggested"], "555-111-1111")
        self.assertEqual(pkt["social"], ["https://instagram.com/testpizza"])


if __name__ == "__main__":
    unittest.main()
