#!/usr/bin/env python3
"""Optional adapters: JS render, PDF, OCR, LLM semantic. Stdlib only.

All adapters are interfaces + mocks/stubs. No key, no network, no installs.
Real implementations swap behind these interfaces; evidence gate unchanged.
"""
from __future__ import annotations
import re, zlib
from dataclasses import dataclass, field

VERSION = "0.1.0"

# ---------- JS-heavy detection + render adapter ----------
FRAMEWORK_MARKERS = ("__NEXT_DATA__", "__NUXT__", "ng-version", "data-reactroot",
                     "id=\"root\"", "id='root'", "id=\"app\"", "id='app'",
                     "window.__INITIAL_STATE__", "webpack", "vite/client")

@dataclass
class JsAssessment:
    js_heavy: bool
    score: float
    reasons: list = field(default_factory=list)
    visible_text_chars: int = 0
    script_count: int = 0

def assess_js(html: str) -> JsAssessment:
    reasons, score = [], 0.0
    scripts = len(re.findall(r"<script\b", html, re.I))
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    visible = len(re.sub(r"\s+", " ", text).strip())
    if visible < 200:
        score += 0.4; reasons.append(f"visible text only {visible} chars")
    if scripts >= 10:
        score += 0.2; reasons.append(f"{scripts} script tags")
    for m in FRAMEWORK_MARKERS:
        if m in html:
            score += 0.25; reasons.append(f"framework marker {m}"); break
    if re.search(r"enable javascript|javascript is (required|disabled)", html, re.I):
        score += 0.4; reasons.append("noscript/enable-JS message")
    if re.search(r"<div[^>]+id=[\"'](root|app)[\"'][^>]*>\s*</div>", html, re.I):
        score += 0.3; reasons.append("empty SPA mount div")
    return JsAssessment(score >= 0.5, round(min(score, 1.0), 2), reasons, visible, scripts)

class RenderAdapter:
    """Interface: url -> rendered html. Real: Playwright (Apache-2.0) later."""
    def render(self, url): raise NotImplementedError

class MockRenderAdapter(RenderAdapter):
    """Returns canned HTML for tests/demo; never touches network."""
    def __init__(self, pages=None): self.pages = pages or {}
    def render(self, url):
        if url not in self.pages:
            raise LookupError(f"mock render: no canned page for {url}")
        return {"url": url, "html": self.pages[url], "renderer": "mock",
                "rendered": True}

class PlaywrightRenderAdapter(RenderAdapter):
    def render(self, url):
        raise RuntimeError("Playwright render not installed/authorized; "
                           "use MockRenderAdapter or static fetch")

def maybe_render(url, html, adapter=None):
    """Decide render need; returns (html, assessment, rendered_bool)."""
    a = assess_js(html)
    if a.js_heavy and adapter is not None:
        return adapter.render(url)["html"], a, True
    return html, a, False

# ---------- PDF text (stdlib) + OCR stub ----------
def _pdf_unescape(s: bytes) -> str:
    s = s.replace(b"\\(", b"(").replace(b"\\)", b")").replace(b"\\\\", b"\\")
    s = re.sub(rb"\\([0-7]{1,3})", lambda m: bytes([int(m.group(1), 8)]), s)
    return s.decode("latin-1", "replace")

def extract_pdf_text(data: bytes) -> dict:
    """Best-effort stdlib PDF text: FlateDecode streams, Tj/TJ operators.
    Scanned/image PDFs yield empty text -> OCR adapter needed (null, not invented)."""
    if not data.startswith(b"%PDF"):
        return {"text": "", "pages_hint": 0, "method": "not-a-pdf", "streams": 0}
    chunks, streams = [], 0
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.S):
        raw = m.group(1).strip(b"\r\n"); streams += 1
        try: content = zlib.decompress(raw)
        except zlib.error: content = raw
        for t in re.finditer(rb"\((?:\\.|[^()\\])*\)\s*Tj", content):
            chunks.append(_pdf_unescape(t.group(0)[1:t.group(0).rindex(b")")]) + "\n")
        for arr in re.finditer(rb"\[(.*?)\]\s*TJ", content, re.S):
            parts = re.findall(rb"\((?:\\.|[^()\\])*\)", arr.group(1))
            chunks.append("".join(_pdf_unescape(p[1:-1]) for p in parts))
        if b"BT" in content: chunks.append("\n")
    text = re.sub(r"[ \t]+", " ", " ".join(chunks)).strip()
    return {"text": text, "pages_hint": len(re.findall(rb"/Type\s*/Page[^s]", data)),
            "method": "stdlib-flate-tj" if text else "no-text-layer",
            "streams": streams}

def pdf_menu_claims(data: bytes, source_url: str, fetched_at: str):
    """Menu-ish lines 'Name ... $X.XX' from PDF text -> offers claims.
    Price truth still owner/POS-gated; status draft."""
    r = extract_pdf_text(data); out = []
    for line in r["text"].splitlines():
        m = re.match(r"\s*(.{3,60}?)[ .·-]{2,}\$?(\d+\.\d{2})\s*$", line)
        if m:
            out.append({"field": "offers.items",
                        "value": {"name": m.group(1).strip(),
                                  "price": float(m.group(2))},
                        "source_url": source_url, "sources": [source_url],
                        "fetched_at": fetched_at, "extractor": "pdf-stdlib",
                        "extractor_version": VERSION, "evidence": line.strip(),
                        "confidence": 0.6, "status": "draft",
                        "source_kind": "visible", "source_rank": 30})
    return out, r

class OcrAdapter:
    """Interface: image bytes -> text. Real: PaddleOCR/Tesseract (Apache-2.0)."""
    def ocr(self, image_bytes): raise NotImplementedError

class StubOcrAdapter(OcrAdapter):
    def ocr(self, image_bytes):
        return {"text": "", "method": "ocr-stub-not-installed",
                "note": "null stays null until OCR authorized/installed"}

# ---------- LLM semantic adapter (mock, evidence-gated) ----------
from semantic import SemanticClaim, validate_semantic_claims, _texts

class LlmSemanticAdapter:
    """Interface: claims -> SemanticClaim list. Real LLM must pass same gate."""
    def extract(self, claims): raise NotImplementedError

class MockLlmSemanticAdapter(LlmSemanticAdapter):
    """Deterministic stand-in: only emits claims whose span is verbatim.
    Simulates an LLM proposing candidates; gate decides, not the model."""
    def __init__(self, proposals=None):
        self.proposals = proposals  # list of (field, value, span, url, conf)
    def extract(self, claims):
        if self.proposals is not None:
            cands = [SemanticClaim(f, v, s, u, c, extractor="llm-mock")
                     for f, v, s, u, c in self.proposals]
        else:
            cands = []
            for text, url in _texts(claims):
                m = re.search(r"[^.]{10,120}\.", text)
                if m:
                    cands.append(SemanticClaim(
                        "brand.positioning_candidate",
                        {"statement": m.group(0).strip()},
                        m.group(0).strip()[:240], url, 0.5,
                        extractor="llm-mock"))
                    break
        valid, rejected = validate_semantic_claims(cands, claims)
        return {"valid": valid, "rejected": rejected,
                "gate": "evidence-span-verbatim-or-null"}
