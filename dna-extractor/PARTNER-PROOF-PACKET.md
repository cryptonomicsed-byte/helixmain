# NostLink CARD DNA — partner proof packet (DRAFT, unsent)

Generated from benchmark run 2026-12-25T16:36:31.614849+00:00 (extractor 0.8.0, caps 12 pages / depth 2, robots honored, no bypass). Every number below is read from disk or computed from the benchmark CARDs at generation time.

## The wedge
DNA extraction -> owner-confirmed, hash-chained `CARD.md` -> QR/chat/phone agent grounded only in CARD -> specialist completion (e.g. partner ordering/POS) -> lead + follow-up + weekly summary. Partner owns completion rails; NostLink owns the identity layer. Client owns CARD, data, accounts.

## Measured first scrape (6 public sites, 6 verticals)

| vertical | site | pages | claims raw->merged | coverage | taxonomy | quality | conflicts | critical nulls | seconds |
|---|---|---|---|---|---|---|---|---|---|
| travel | collette | 12 | 897->329 | 61.8% (21/34) | travel/agency | 78.0 B | 2 | 4 | 35.651 |
| restaurant | marios-pizza-orlando | 12 | 775->456 | 73.5% (25/34) | food/restaurant/pizza | 86.3 A | 0 | 2 | 18.638 |
| beauty | maracana-barbers | 10 | 319->198 | 61.8% (21/34) | beauty/barber | 80.6 B | 0 | 4 | 15.067 |
| museum | orlando-museum-of-art | 12 | 654->254 | 61.8% (21/34) | culture/museum | 80.9 B | 0 | 4 | 28.904 |
| real_estate | kn-premier-realty | 11 | 697->374 | 41.2% (14/34) | real-estate/brokerage | 69.6 C | 0 | 8 | 23.809 |
| travel_agency_baseline | nostlink | 2 | 52->53 | 44.1% (15/34) | technology/ai-integration | 69.2 C | 0 | 8 | 9.405 |

- Taxonomy accuracy 6/6 (evidence-weighted; close calls flagged needs-owner-confirm, never silently picked). Quality = completeness/evidence/conflict/freshness triage score, not a truth claim. Coverage is fields filled of 34, not correctness — owner confirmation is the truth gate.
- Gather-before-card: sitemap + internal crawl + schema/meta/PDF/llms.txt enrichment, every claim provenance-stamped, deduped, conflict-checked, 15-layer coverage before CARD emit. Missing facts stay null with searched-not-found negative evidence; conflicts become owner questions, never auto-resolved.

## Protocol hardening (local/mock, test-verified)
- CARD-only eval 114/114: critical null or expired critical claim -> refusal (stays null), conflict -> disclosed never picked, unknown field -> refusal, AI/draft disclosure on every answer.
- Conformance fixtures 8/8 pass (valid L1/L2 + 6 invalid shapes rejected). Levels L0 draft / L1 validated / L2 owner-confirmed / L3 signed-door; all 6 benchmark CARDs assess L1 validated drafts today — L2 blocked on owner confirmation, stated plainly.
- Signed QR payload `CARD1.…` (card_id + record_hash + resolver + surface): sticker-swap, stale print, expiry, tombstone/revocation all fail closed with distinct error codes. HMAC mock signer in tests; production Ed25519 public-verify is gated on key custody — never fake-signed.
- Offline mini-CARD `MINI1.…` fits the 512-byte QR budget on all 6 benchmark CARDs (222–505 bytes), nulls omitted, fields dropped lowest-priority-first, never invented.
- Instance QR `INST1.…` (mock): static parent CARD on machine/scooter/robot, agent mints ephemeral signed child per transaction/rental/session — grants (receipt/unlock/return/warranty/dispute/session), mandatory grant-capped expiry, one-time nonce burn + session binding anti-replay, parent-child hash chain, layered revocation. Money/personal data never in QR or instance record; payment stays on specialist rails, referenced not carried.
- Nostr CARD pointer (mock, no network/keys): unsigned parameterized-replaceable pointer event (kind 30078, d=card_id) naming record_hash + resolver, NIP-01 event-id binding, tag/content agreement, stale-pointer rejection, NIP-19 naddr QR fallback. Signing/publishing gated on owner key custody; signature status is never claimed verified.
- Evidence-span-or-null semantic layer; Jev-style decision mock never overwrites owner-confirmed, never invents candidates, low confidence -> owner question; owner-confirm bumps version + hash chain; dark-web exposure appendix-only, never an acting claim.
- Test suite: 171 tests, stdlib only, no network in tests.

## Fictional pizzeria demo (mock partner MCP)
- Eval 12/12 checks pass: anonymous cart_id, paused/off-menu rejection, minimum-order quote gate, secure checkout link (payment never in chat), allergen-null refusal, status transitions.
- Demo business is fictional; no real order, no live integration claimed.

## Ask (pilot, terms to confirm in writing)
One-location pilot: NostLink QR/CARD front door feeding partner completion rails. Need: wholesale/API or MCP sandbox access, revenue-share definition, data export, no exclusivity, QR never dead on termination, lead registration.

## Honest limits
Draft CARDs are untrusted until owner-confirmed (all 6 benchmark CARDs are L1 drafts). JS-render/OCR/real-LLM/Jev adapters are interfaces+mocks today. Signed QR, instance QR, and Nostr pointer are mock-signed/unsigned local protocol work — no production keys, resolver hosting, relay publishing, or payment-rail integration claimed. No partner terms, pricing, or live ordering integration claimed in this packet. Draft, unsent — owner review before any use.
