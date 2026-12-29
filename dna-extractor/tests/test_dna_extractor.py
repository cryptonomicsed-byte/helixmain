import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import dna_extractor as dx

HTML = """<html lang="en"><head><title>Joe's Pizza | Best Slice</title>
<meta name="description" content="Family pizza since 1990">
<meta property="og:site_name" content="Joe's Pizza">
<meta name="theme-color" content="#c0392b">
<link rel="canonical" href="https://example.com/">
<link rel="icon" href="/favicon.ico">
<script type="application/ld+json">{"@type":"Restaurant","name":"Joes Pizza LLC",
"telephone":"555-123-4567","openingHours":"Mo-Fr 11:00-22:00","priceRange":"$$",
"address":{"streetAddress":"1 Main St","addressLocality":"Orlando","addressRegion":"FL"},
"sameAs":["https://instagram.com/joespizza"]}</script>
<style>:root{--brand:#c0392b} h1{color:#222222}</style></head>
<body><h1>Joe's Pizza</h1><h2>Order online</h2>
<a href="/order">Order</a><a href="https://facebook.com/joespizza">FB</a>
<img src="/logo.png" alt="Joe's logo">
<p>Call (555) 999-0000 or email hello@example.com</p></body></html>"""

class TestExtract(unittest.TestCase):
    def setUp(self):
        self.claims = dx.extract("https://example.com/", HTML, "2026-12-25T00:00:00Z")
        self.fields = {}
        for c in self.claims: self.fields.setdefault(c.field, []).append(c.value)
    def test_schema_claims(self):
        self.assertIn("Restaurant", self.fields["identity.schema_type"])
        self.assertIn("555-123-4567", self.fields["identity.phone"])
        self.assertEqual(self.fields["identity.address"][0]["addressLocality"], "Orlando")
    def test_meta_and_visual(self):
        self.assertIn("#c0392b", self.fields["visual.theme_color"])
        self.assertTrue(any("logo" in str(v) for v in self.fields.get("visual.logo_candidate", [])))
        self.assertTrue(self.fields.get("visual.palette_candidate"))
    def test_doors(self):
        self.assertTrue(any("instagram" in str(v) for v in self.fields["doors.social"]))
        self.assertTrue(any("facebook" in str(v) for v in self.fields["doors.social"]))
        self.assertIn("https://example.com/order", self.fields["doors.ordering"])
    def test_provenance_on_every_claim(self):
        for c in self.claims:
            self.assertTrue(c.source_url and c.evidence and 0 < c.confidence <= 1)
    def test_conflicts_and_nulls(self):
        conflicts, nulls, questions = dx.fuse(self.claims)
        # name conflict surfaces; two phones = primary-pick, not conflict
        self.assertFalse(any(c["field"] == "identity.phone" for c in conflicts))
        picks = dx.primary_picks(self.claims)
        self.assertGreaterEqual(len(picks["identity.phone"]["candidates"]), 2)
        self.assertTrue(any("confirm primary" in q for q in questions))
        self.assertIn("policies.allergen", nulls)  # absent stays null
        self.assertTrue(questions)
    def test_card_hash_deterministic(self):
        clock = {"stages": {}, "total_seconds": 0.1}
        md1, h1 = dx.card_md("https://example.com/", self.claims, [], [], [], clock)
        md2, h2 = dx.card_md("https://example.com/", self.claims, [], [], [], clock)
        self.assertEqual(h1, h2)
        self.assertIn("status: draft", md1)
        self.assertIn(f"record_hash: sha256:{h1}", md1)

class FakeRobots:
    def allows(self, url): return True
    def delay(self): return 0
    def sitemaps(self): return []

PAGES = {
    "https://example.com/": HTML,
    "https://example.com/menu": """<html><head><title>Menu</title>
<script type="application/ld+json">{"@type":"Restaurant","name":"Joe's Pizza",
"telephone":"(555) 123-4567","hasMenuItem":{"@type":"MenuItem","name":"Slice",
"offers":{"price":"4.50"}}}</script></head>
<body><h1>Menu</h1><a href="/about">About</a><a href="/menu">Menu</a></body></html>""",
    "https://example.com/about": """<html><head><title>About</title></head>
<body><h1>About us</h1><p>Family owned. Call 555-123-4567</p>
<a href="https://other.example/x">external</a><a href="/login">login</a></body></html>""",
    "https://example.com/sitemap.xml":
        '<?xml version="1.0"?><urlset><url><loc>https://example.com/menu</loc></url>'
        '<url><loc>https://example.com/about</loc></url></urlset>',
    "https://example.com/sitemap_index.xml": "not a sitemap",
}

def fake_fetch(url, timeout=15):
    if url not in PAGES:
        raise OSError("404")
    ctype = "application/xml" if url.endswith(".xml") else "text/html"
    return url, ctype, PAGES[url].encode()

class TestMultiSource(unittest.TestCase):
    def test_parse_sitemap_and_index(self):
        pages, nested = dx.parse_sitemap(PAGES["https://example.com/sitemap.xml"])
        self.assertEqual(len(pages), 2); self.assertEqual(nested, [])
        pages, nested = dx.parse_sitemap(
            "<sitemapindex><sitemap><loc>https://example.com/s1.xml</loc></sitemap></sitemapindex>")
        self.assertEqual(pages, []); self.assertEqual(len(nested), 1)

    def test_merge_dedupes_and_keeps_highest_rank(self):
        raw = []
        for u in ("https://example.com/", "https://example.com/menu",
                  "https://example.com/about"):
            raw += dx.extract(u, PAGES[u], "2026-12-25T00:00:00Z")
        merged, deduped = dx.merge_claims(raw)
        self.assertGreater(deduped, 0)
        phones = [c for c in merged if c.field == "identity.phone"]
        # 555-123-4567 in three formats = one claim, schema-ranked, 3 sources
        main = [c for c in phones if dx.normalize_value("identity.phone", c.value) == "5551234567"]
        self.assertEqual(len(main), 1)
        self.assertEqual(main[0].source_kind, "schema")
        self.assertEqual(main[0].source_rank, dx.RANK["schema"])
        self.assertGreaterEqual(len(main[0].sources), 2)

    def test_primary_pick_schema_over_visible(self):
        raw = dx.extract("https://example.com/", HTML, "2026-12-25T00:00:00Z")
        merged, _ = dx.merge_claims(raw)
        pick = dx.primary_picks(merged)["identity.phone"]
        self.assertEqual(pick["primary_suggested"], "555-123-4567")
        self.assertEqual(pick["candidates"][0]["source_kind"], "schema")
        self.assertEqual(pick["status"], "suggested-owner-confirms")

    def test_coverage_layers(self):
        raw = dx.extract("https://example.com/", HTML, "2026-12-25T00:00:00Z")
        merged, _ = dx.merge_claims(raw)
        conflicts, _, _ = dx.fuse(merged)
        cov = dx.coverage_report(merged, conflicts)
        self.assertEqual(cov["layers"]["identity"]["fields"]["identity.phone"]["status"],
                         "filled")  # multi-value: primary-pick, not conflict
        self.assertEqual(cov["layers"]["policies"]["null"], 1)
        t = cov["totals"]
        self.assertEqual(t["filled"] + t["null"], t["expected"])
        self.assertGreater(t["coverage_pct"], 0)

    def test_gather_crawls_sitemap_and_links_capped(self):
        claims, report = dx.gather("https://example.com/", max_pages=10,
                                   delay=0, fetcher=fake_fetch, robots=FakeRobots())
        self.assertEqual(report["sitemap_urls_found"], 2)
        self.assertEqual(report["pages_crawled"], 3)  # seed + menu + about
        self.assertTrue(all("other.example" not in p["url"] for p in report["pages"]))
        self.assertTrue(all("/login" not in p["url"] for p in report["pages"]))
        self.assertGreater(report["raw_claims"], 0)
        claims2, report2 = dx.gather("https://example.com/", max_pages=1,
                                     delay=0, fetcher=fake_fetch, robots=FakeRobots())
        self.assertEqual(report2["pages_crawled"], 1)
        self.assertTrue(report2["cap_reached"])

if __name__ == "__main__":
    unittest.main()
