import sys, unittest, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from adapters import (assess_js, MockRenderAdapter, maybe_render,
                      extract_pdf_text, pdf_menu_claims, StubOcrAdapter,
                      MockLlmSemanticAdapter)
from demo_voicebit import run_eval, demo_card, MockVoiceBitMcp
import partner_packet

def make_pdf(lines):
    content = "BT " + " ".join(f"({l}) Tj" for l in lines) + " ET"
    comp = zlib.compress(content.encode())
    return (b"%PDF-1.4\n1 0 obj<</Type/Page>>endobj\n"
            b"2 0 obj<</Length " + str(len(comp)).encode()
            + b"/Filter/FlateDecode>>stream\n"
            + comp + b"\nendstream endobj\n%%EOF")

class TestAdapters(unittest.TestCase):
    def test_js_heavy_spa(self):
        html = '<div id="root"></div>' + "<script src=x></script>" * 12
        a = assess_js(html); self.assertTrue(a.js_heavy); self.assertTrue(a.reasons)
    def test_static_not_js_heavy(self):
        html = "<html><body><h1>Menu</h1><p>" + "pizza " * 100 + "</p></body></html>"
        self.assertFalse(assess_js(html).js_heavy)
    def test_mock_render_only_when_heavy(self):
        html = '<div id="app"></div><script>__NEXT_DATA__</script>'
        out, a, rendered = maybe_render("u", html, MockRenderAdapter({"u": "<p>hi</p>"}))
        self.assertTrue(rendered); self.assertEqual(out, "<p>hi</p>")
        out2, _, r2 = maybe_render("u", "<p>" + "word " * 100 + "</p>",
                                   MockRenderAdapter({"u": "x"}))
        self.assertFalse(r2)
    def test_pdf_text_and_menu(self):
        pdf = make_pdf(["Margherita Pizza .... 14.99", "Garlic Knots .... 6.99"])
        r = extract_pdf_text(pdf)
        self.assertIn("Margherita", r["text"]); self.assertEqual(r["method"], "stdlib-flate-tj")
        claims, _ = pdf_menu_claims(pdf, "https://x/menu.pdf", "2026-12-25T00:00:00Z")
        self.assertEqual(len(claims), 2)
        self.assertEqual(claims[0]['value']['price'], 14.99)
    def test_pdf_no_text_layer_null(self):
        r = extract_pdf_text(b"%PDF-1.4\n%%EOF")
        self.assertEqual(r["text"], ""); self.assertEqual(r["method"], "no-text-layer")
    def test_ocr_stub_null(self):
        self.assertEqual(StubOcrAdapter().ocr(b"img")["text"], "")
    def test_llm_mock_evidence_gate(self):
        claims = [{"field": "brand.text_sample",
                   "value": "Family owned since 1998. Best pizza in town.",
                   "source_url": "https://x/"}]
        good = ("swot.items", {"quadrant": "strength"},
                "Family owned since 1998.", "https://x/", 0.6)
        bad = ("swot.items", {"quadrant": "strength"},
               "Award winning chef from Naples.", "https://x/", 0.9)
        r = MockLlmSemanticAdapter([good, bad]).extract(claims)
        self.assertEqual(len(r["valid"]), 1); self.assertEqual(len(r["rejected"]), 1)

class TestDemo(unittest.TestCase):
    def test_eval_all_pass(self):
        ev = run_eval(); self.assertTrue(ev["all_pass"], ev)
    def test_card_fictional_and_hash(self):
        c = demo_card(); self.assertTrue(c["fictional"]); self.assertEqual(len(c["record_hash"]), 64)
    def test_allergen_null_refused(self):
        self.assertIsNone(MockVoiceBitMcp().ask("nut allergen safe?")["answer"])

class TestPacket(unittest.TestCase):
    def test_packet_uses_real_numbers(self):
        md = partner_packet.build()
        self.assertIn("73.5%", md); self.assertIn("44.1%", md)
        self.assertIn("DRAFT, unsent", md); self.assertIn("fictional", md.lower())

if __name__ == "__main__":
    unittest.main()
