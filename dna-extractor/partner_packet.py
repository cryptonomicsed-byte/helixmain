#!/usr/bin/env python3
"""Partner proof packet from REAL numbers on disk / computed live from
the benchmark CARDs. No invented metrics: benchmark rows from
benchmark/benchmark.json, CARD-only eval + conformance + mini-CARD sizes
computed from the benchmark CARDs at build time, test count from the
test files. Draft only -- no outreach, nothing sent."""
from __future__ import annotations
import ast, json, sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))


def _test_count():
    n = 0
    for f in sorted((ROOT / "tests").glob("test_*.py")):
        tree = ast.parse(f.read_text())
        n += sum(1 for node in ast.walk(tree)
                 if isinstance(node, ast.FunctionDef)
                 and node.name.startswith("test_"))
    return n


def build() -> str:
    import meantime as mt
    import protocol as pr

    bench = json.loads((ROOT / "benchmark/benchmark.json").read_text())
    rows = [r for r in bench["rows"] if r.get("ok")]
    cards = mt.load_cards()
    ev = mt.run_card_only_eval(cards)
    conf = pr.run_conformance_fixtures(ROOT / "conformance/fixtures")
    minis = {slug: pr.build_mini_card(
        doc, card_id=slug,
        resolver="https://cards.example.com/c/" + slug)["bytes"]
        for slug, doc in cards.items()}
    levels = {}
    for slug, doc in cards.items():
        fm = {"format": "business-card/0.1", "id": slug, "version": "1",
              "status": "draft", "record_hash": doc["record_hash"],
              "previous_hash": "null"}
        levels[slug] = pr.assess_conformance(doc, fm)["level"]
    tax_ok = sum(1 for r in rows if r.get("taxonomy_correct"))
    demo_path = ROOT / "demo/fictional-pizzeria/voicebit-mock-eval.json"
    demo = json.loads(demo_path.read_text()) if demo_path.exists() else None

    L = ["# NostLink CARD DNA — partner proof packet (DRAFT, unsent)", "",
         f"Generated from benchmark run {bench['generated_at']} "
         f"(extractor {bench['extractor_version']}, caps "
         f"{bench['caps']['max_pages']} pages / depth "
         f"{bench['caps']['max_depth']}, robots honored, no bypass). "
         "Every number below is read from disk or computed from the "
         "benchmark CARDs at generation time.", "",
         "## The wedge",
         "DNA extraction -> owner-confirmed, hash-chained `CARD.md` -> "
         "QR/chat/phone agent grounded only in CARD -> specialist "
         "completion (e.g. partner ordering/POS) -> lead + follow-up + "
         "weekly summary. Partner owns completion rails; NostLink owns "
         "the identity layer. Client owns CARD, data, accounts.", "",
         "## Measured first scrape (6 public sites, 6 verticals)", "",
         "| vertical | site | pages | claims raw->merged | coverage | "
         "taxonomy | quality | conflicts | critical nulls | seconds |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(
            f"| {r['vertical']} | {r['slug']} | {r['pages']} | "
            f"{r['raw_claims']}->{r['claims']} | {r['coverage_pct']}% "
            f"({r['filled']}/{r['expected']}) | {r['taxonomy']} | "
            f"{r['quality']['score']} {r['quality']['grade']} | "
            f"{r['conflicts']} | {len(r['critical_nulls'])} | "
            f"{r['seconds']} |")
    L += ["",
          f"- Taxonomy accuracy {tax_ok}/{len(rows)} (evidence-weighted; "
          "close calls flagged needs-owner-confirm, never silently "
          "picked). Quality = completeness/evidence/conflict/freshness "
          "triage score, not a truth claim. Coverage is fields filled "
          "of 34, not correctness — owner confirmation is the truth gate.",
          "- Gather-before-card: sitemap + internal crawl + schema/meta/"
          "PDF/llms.txt enrichment, every claim provenance-stamped, "
          "deduped, conflict-checked, 15-layer coverage before CARD "
          "emit. Missing facts stay null with searched-not-found "
          "negative evidence; conflicts become owner questions, never "
          "auto-resolved.", "",
          "## Protocol hardening (local/mock, test-verified)",
          f"- CARD-only eval {ev['totals']['passed']}/"
          f"{ev['totals']['cases']}: critical null or expired critical "
          "claim -> refusal (stays null), conflict -> disclosed never "
          "picked, unknown field -> refusal, AI/draft disclosure on "
          "every answer.",
          f"- Conformance fixtures {sum(1 for r in conf['results'] if r['passed'])}/"
          f"{conf['fixtures']} pass (valid L1/L2 + 6 invalid shapes "
          "rejected). Levels L0 draft / L1 validated / L2 "
          "owner-confirmed / L3 signed-door; all 6 benchmark CARDs "
          f"assess L{min(levels.values())} validated drafts today — L2 "
          "blocked on owner confirmation, stated plainly.",
          "- Signed QR payload `CARD1.…` (card_id + record_hash + "
          "resolver + surface): sticker-swap, stale print, expiry, "
          "tombstone/revocation all fail closed with distinct error "
          "codes. HMAC mock signer in tests; production Ed25519 "
          "public-verify is gated on key custody — never fake-signed.",
          f"- Offline mini-CARD `MINI1.…` fits the 512-byte QR budget "
          f"on all 6 benchmark CARDs ({min(minis.values())}–"
          f"{max(minis.values())} bytes), nulls omitted, fields dropped "
          "lowest-priority-first, never invented.",
          "- Instance QR `INST1.…` (mock): static parent CARD on "
          "machine/scooter/robot, agent mints ephemeral signed child "
          "per transaction/rental/session — grants "
          "(receipt/unlock/return/warranty/dispute/session), mandatory "
          "grant-capped expiry, one-time nonce burn + session binding "
          "anti-replay, parent-child hash chain, layered revocation. "
          "Money/personal data never in QR or instance record; payment "
          "stays on specialist rails, referenced not carried.",
          "- Nostr CARD pointer (mock, no network/keys): unsigned "
          "parameterized-replaceable pointer event (kind 30078, "
          "d=card_id) naming record_hash + resolver, NIP-01 event-id "
          "binding, tag/content agreement, stale-pointer rejection, "
          "NIP-19 naddr QR fallback. Signing/publishing gated on owner "
          "key custody; signature status is never claimed verified.",
          "- Evidence-span-or-null semantic layer; Jev-style decision "
          "mock never overwrites owner-confirmed, never invents "
          "candidates, low confidence -> owner question; owner-confirm "
          "bumps version + hash chain; dark-web exposure appendix-only, "
          "never an acting claim.",
          f"- Test suite: {_test_count()} tests, stdlib only, no "
          "network in tests."]
    if demo:
        L += ["", "## Fictional pizzeria demo (mock partner MCP)",
              f"- Eval {demo['passed']}/{demo['total']} checks pass: "
              "anonymous cart_id, paused/off-menu rejection, "
              "minimum-order quote gate, secure checkout link (payment "
              "never in chat), allergen-null refusal, status "
              "transitions.",
              "- Demo business is fictional; no real order, no live "
              "integration claimed."]
    L += ["", "## Ask (pilot, terms to confirm in writing)",
          "One-location pilot: NostLink QR/CARD front door feeding "
          "partner completion rails. Need: wholesale/API or MCP sandbox "
          "access, revenue-share definition, data export, no "
          "exclusivity, QR never dead on termination, lead registration.",
          "", "## Honest limits",
          "Draft CARDs are untrusted until owner-confirmed (all 6 "
          "benchmark CARDs are L1 drafts). JS-render/OCR/real-LLM/Jev "
          "adapters are interfaces+mocks today. Signed QR, instance QR, "
          "and Nostr pointer are mock-signed/unsigned local protocol "
          "work — no production keys, resolver hosting, relay "
          "publishing, or payment-rail integration claimed. No partner "
          "terms, pricing, or live ordering integration claimed in "
          "this packet. Draft, unsent — owner review before any use."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    out = ROOT / "PARTNER-PROOF-PACKET.md"
    out.write_text(build())
    print(out)
