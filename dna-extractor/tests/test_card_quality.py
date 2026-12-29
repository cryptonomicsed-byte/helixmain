import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import dna_extractor as dx
import semantic as sem
import quality


def claim(field, value, url="https://example.com/"):
    return {"field": field, "value": value, "source_url": url,
            "fetched_at": dx.now(), "extractor": "t", "extractor_version": "0",
            "evidence": "e", "confidence": 0.8, "status": "draft",
            "source_kind": "meta", "source_rank": 20, "sources": [url]}


class TestTaxonomyWeighted(unittest.TestCase):
    def test_body_dining_cannot_beat_tour_title(self):
        cs = [claim("identity.title", "Small Group Tours | Collette"),
              claim("identity.description", "Guided tours and destinations"),
              claim("brand.text_sample", "What type of dining can I expect? menu dining")]
        v, span, url, conf = sem.classify_taxonomy(cs)
        self.assertEqual(v["category"], "travel/tours")
        self.assertGreater(v["margin"], 0.5)

    def test_schema_barber_beats_rooms_body(self):
        cs = [claim("identity.schema_type", "HairSalon"),
              claim("identity.title", "Premium Barbershop in Kissimmee"),
              claim("brand.text_sample", "rooms suites lodging hotel")]
        v, *_ = sem.classify_taxonomy(cs)
        self.assertEqual(v["category"], "beauty/barber")

    def test_schema_museum_beats_tours_body(self):
        cs = [claim("identity.schema_type", "Museum"),
              claim("brand.text_sample", "Stroller Tours every week")]
        v, *_ = sem.classify_taxonomy(cs)
        self.assertEqual(v["category"], "culture/museum")
        self.assertEqual(v["basis"], "schema")

    def test_pizza_child_beats_restaurant_parent(self):
        cs = [claim("identity.schema_type", "Restaurant"),
              claim("identity.title", "Mario's Pizza & Subs"),
              claim("identity.description", "New York-style pizza since 1989")]
        v, *_ = sem.classify_taxonomy(cs)
        self.assertEqual(v["category"], "food/restaurant/pizza")

    def test_realty_from_descriptions(self):
        cs = [claim("identity.description",
                    "3-bedroom home listed for sale by KN Premier Realty")]
        v, *_ = sem.classify_taxonomy(cs)
        self.assertEqual(v["category"], "real-estate/brokerage")

    def test_tech_serves_travel(self):
        cs = [claim("identity.title", "NostLink — AI integration for travel businesses")]
        v, *_ = sem.classify_taxonomy(cs)
        self.assertEqual(v["category"], "technology/ai-integration")
        self.assertEqual(v.get("serves"), ["travel"])

    def test_weak_body_only_is_null(self):
        cs = [claim("brand.text_sample", "menu dining rooms tours shop")]
        self.assertIsNone(sem.classify_taxonomy(cs))

    def test_close_call_needs_owner_confirm(self):
        cs = [claim("identity.title", "Hotel and Restaurant"),
              claim("identity.description", "A hotel restaurant")]
        v, span, url, conf = sem.classify_taxonomy(cs)
        if v and v["margin"] < 0.15:
            self.assertTrue(v["needs_owner_confirm"])
            self.assertLessEqual(conf, 0.65)


HTML = """<html lang="en"><head><title>Test Pizza</title>
<meta property="og:title" content="Test Pizza OG">
<meta property="og:description" content="Pizza restaurant">
<meta property="og:type" content="restaurant">
<meta name="viewport" content="width=device-width">
<meta name="twitter:site" content="@testpizza">
<link rel="manifest" href="/manifest.json">
<link rel="icon" sizes="32x32" type="image/png" href="/favicon.png">
<link rel="alternate" hreflang="es" href="/es/">
<script type="application/ld+json">{"@type":"Restaurant","name":"Test Pizza",
"slogan":"Hot and fast","foundingDate":"1990","award":"Best Slice 2024",
"aggregateRating":{"ratingValue":4.8,"reviewCount":120},
"review":{"@type":"Review","reviewRating":{"ratingValue":5},"datePublished":"2026-01-01"}}
</script></head><body><main>
<img src="/a.jpg" alt="Pepperoni pizza on a table"><img src="/b.jpg">
<a href="https://instagram.com/testpizza">Instagram</a>
<a href="/menu.pdf">Our Menu</a>
<a href="https://other.example/x.pdf">External PDF</a>
</main></body></html>"""


class TestEnrichment(unittest.TestCase):
    def setUp(self):
        claims, _ = dx.extract_page("https://example.com/", HTML, dx.now())
        self.by = {}
        for c in claims:
            self.by.setdefault(c.field, []).append(c.value)

    def test_og_and_locale_fields(self):
        self.assertEqual(self.by["identity.og_title"], ["Test Pizza OG"])
        self.assertEqual(self.by["identity.og_type"], ["restaurant"])
        self.assertEqual(self.by["identity.slogan"], ["Hot and fast"])
        self.assertEqual(self.by["identity.founded"], ["1990"])

    def test_favicon_manifest_alternates(self):
        self.assertEqual(self.by["visual.favicon"][0]["sizes"], "32x32")
        self.assertEqual(self.by["visual.manifest"],
                         ["https://example.com/manifest.json"])
        self.assertEqual(self.by["identity.language_alternates"][0]["hreflang"], "es")

    def test_alt_accessibility_social_pdf(self):
        self.assertEqual(self.by["visual.image_alt"][0]["alt"],
                         "Pepperoni pizza on a table")
        acc = self.by["accessibility.signals"][0]
        self.assertEqual(acc["alt_coverage_pct"], 50.0)
        self.assertTrue(acc["viewport"])
        handles = {(p["platform"], p["handle"])
                   for p in self.by["doors.social_profile"]}
        self.assertIn(("instagram", "testpizza"), handles)
        self.assertIn(("x", "testpizza"), handles)
        docs = [d["url"] for d in self.by["documents.items"]]
        self.assertEqual(docs, ["https://example.com/menu.pdf"])  # same-site only

    def test_review_and_award_schema(self):
        self.assertEqual(self.by["proof.aggregate_rating"][0]["ratingValue"], 4.8)
        self.assertEqual(self.by["proof.review"][0]["ratingValue"], 5)
        self.assertEqual(self.by["proof.award"], ["Best Slice 2024"])

    def test_enrich_first_scrape_fake_fetcher(self):
        pdf = (b"%PDF-1.4\n1 0 obj<</Length 60>>stream\n"
               b"BT (Pepperoni Pizza .... $12.99) Tj ET\nendstream\nendobj\n%%EOF")
        pages = {
            "https://example.com/llms.txt": ("text/plain",
                b"# Test Pizza\n> Pizza restaurant\n- [Menu](https://example.com/menu)\n"),
            "https://example.com/manifest.json": ("application/json",
                b'{"name":"Test Pizza","short_name":"Pizza","theme_color":"#c00",'
                b'"display":"standalone","icons":[{"src":"/i.png"}]}'),
            "https://example.com/menu.pdf": ("application/pdf", pdf),
        }

        def fetcher(url):
            ctype, body = pages[url]
            return url, ctype, body

        class Robots:
            summary = {"loaded": True, "sitemaps_declared": 1,
                       "disallow_rules": 2, "allow_rules": 0, "crawl_delay": None}
            def allows(self, url):
                return True

        seed_claims = [dx.Claim("visual.manifest",
                                "https://example.com/manifest.json",
                                "https://example.com/", dx.now(), "t", "0",
                                "link", .85, "draft", "meta", 20,
                                ["https://example.com/"]),
                       dx.Claim("documents.items",
                                {"url": "https://example.com/menu.pdf",
                                 "title": "Menu", "kind": "pdf"},
                                "https://example.com/", dx.now(), "t", "0",
                                "link", .75, "draft", "visible", 30,
                                ["https://example.com/"])]
        out, report = dx.enrich_first_scrape(
            "https://example.com/", seed_claims, Robots(), fetcher, delay=0,
            sitemap_meta={"docs": ["https://example.com/sitemap.xml"],
                          "urls_found": 9,
                          "lastmods": ["2026-01-01", "2026-12-01"]})
        fields = {c.field for c in out}
        self.assertTrue({"site.robots", "site.sitemap", "brand.llms_txt",
                         "visual.manifest_app", "site.manifest_theme",
                         "documents.text_sample", "offers.items"} <= fields)
        self.assertEqual(report["enrichment_errors"], [])


class TestQuality(unittest.TestCase):
    def test_breakdown_and_conflict_penalty(self):
        cs = [claim("identity.name", "Test"), claim("identity.phone", "555"),
              claim("taxonomy.category",
                    {"category": "food/restaurant/pizza", "margin": 0.9})]
        cov = {"totals": {"coverage_pct": 50.0},
               "enrichment": {"present": 3, "tracked": 24}}
        clean = quality.quality_score(cs, [], cov, [])
        dirty = quality.quality_score(
            cs, [{"field": "identity.name"}, {"field": "visual.logo"}], cov, [])
        self.assertGreater(clean["score"], dirty["score"])
        self.assertEqual(clean["detail"]["critical_filled"], "2/9")
        self.assertIn(clean["grade"], "ABCDF")
        self.assertEqual(clean["detail"]["taxonomy_margin"], 0.9)

    def test_empty_card_scores_low_not_crash(self):
        q = quality.quality_score([], [], {"totals": {"coverage_pct": 0}}, [])
        self.assertLess(q["score"], 40)


if __name__ == "__main__":
    unittest.main()
