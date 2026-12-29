# CARD first-scrape quality — v0.8.0 (2026-12-25)

Scope: CARD protocol only. No ecosystem expansion, key, spending,
outreach, or push. Draft = untrusted, null stays null, owner confirm is
the truth gate.

## 1. Taxonomy: evidence-weighted, not first-keyword-wins

Old bug: rules scanned in order, first body keyword won — "dining" made
Collette a restaurant, "rooms" made a barbershop lodging, "tours" made a
museum a travel agency (wrong on 4/6 benchmark CARDs).

New classifier (`semantic.classify_taxonomy`): every category scored from
weighted evidence — schema `@type` 100 · name 45 · title/OG/description 32/26
(bucket cap 80) · h1/h2/h3 22/12/6 (cap 50) · body/alt/PDF text 2–3
(cap 12). Weak keywords count ¼. Repeat hits diminish, identical spans
count once. Child categories inherit parent schema evidence discounted
(pizza ← Restaurant). Below score 25 → null + owner question. Close calls
(margin <15%) carry `needs_owner_confirm` + runner-up + top-3 scores in
the claim value; confidence capped 0.65. A technology winner records the
vertical it serves (`serves: [travel]`) instead of losing it, and the
directory query matches `serves` too.

### Before → after, same pre-existing benchmark claims (offline, isolated)

| site | before | after | conf | margin |
|---|---|---|---|---|
| collette | food/restaurant ✗ | travel/tours ✓ | 0.855 | 0.90 |
| marios-pizza-orlando | food/restaurant/pizza ✓ | food/restaurant/pizza ✓ | 0.95 | 1.00 |
| maracana-barbers | travel/lodging ✗ | beauty/barber ✓ | 0.891 | 0.57 |
| orlando-museum-of-art | travel/agency ✗ | culture/museum ✓ | 0.95 | 0.98 |
| kn-premier-realty | food/restaurant ✗ | real-estate/brokerage ✓ | 0.848 | 0.60 |
| nostlink | travel/agency ✓ | technology/ai-integration (serves travel) ✓ | 0.828 | 0.76 |

**Taxonomy accuracy 2/6 → 6/6** on identical input claims.

Live re-run note: Collette's old `http://www.Collette.com/Smallgroup`
seed now HTTP-errors on redirect (recorded, not bypassed); benchmark
seed updated to the canonical https URL it used to redirect to. Live
Collette classified `travel/agency` 56.7 vs `travel/tours` 49.9 —
correct family, close call correctly flagged `needs_owner_confirm`.

## 2. First-scrape enrichment sources

New claim sources, all same-site / metadata-only, robots honored:

- **OG/Twitter/locale**: `identity.og_title/og_description/og_type/locale`,
  twitter:site → social profile handle (profile never scraped).
- **Favicon/manifest**: `visual.favicon` (rel/sizes/type), linked
  `visual.manifest` fetched → `visual.manifest_app` + `site.manifest_theme`
  (linked only, no guessed paths).
- **hreflang alternates**: `identity.language_alternates`.
- **Image alt**: `visual.image_alt` (≤40/page) — also weak taxonomy evidence.
- **Accessibility/language signals**: `accessibility.signals` per page
  (html lang, viewport, alt coverage %, aria labels, landmarks).
- **Social profile metadata**: `doors.social_profile` {platform, handle,
  url} from links + sameAs; share/intent URLs excluded; no social scraping.
- **Review/rating schema**: `proof.aggregate_rating` (now from any node,
  incl. best/worst), `proof.review` (rating/date only — author/body not
  copied), `proof.award`, plus slogan/founded/knowsAbout/areaServed/
  paymentAccepted/contactPoint schema fields.
- **Same-site PDFs**: `documents.items` from links; top ≤3 fetched
  (menu/pricing/about priority), stdlib text layer →
  `documents.text_sample` + menu-line `offers.items`. Scanned PDFs stay
  null (no OCR).
- **llms.txt**: fetched at origin; `brand.llms_txt` (headings/links/chars)
  + text sample. Absent/HTML-404 recorded as enrichment error, not a claim.
- **Robots/sitemap metadata**: `site.robots` rule counts (content not
  copied), `site.sitemap` docs/urls/lastmod range.

Enrichment breadth is reported separately (`coverage.enrichment`,
present/24 tracked fields) — the 34-field core coverage denominator is
unchanged so coverage stays comparable across versions.

## 3. CARD quality score (`quality.py`, `dna-quality` CLI)

0–100, breakdown always exposed: completeness 35% (core coverage +
critical-field fill) · evidence 30% (evidence/sources present,
multi-source share, avg source rank, avg confidence, taxonomy
confidence) · conflict 15% (−12 critical / −6 other per conflict) ·
freshness 20% (living-layer decay mean). Grade A≥85 B≥70 C≥55 D≥40.
Emitted in CARD.md, `claims.json.quality`, and run summary. It is a
triage signal for what the scrape proved — never a truth claim.

## 4. Live benchmark before → after (12 pages / depth 2, robots polite)

| site | claims | core coverage | taxonomy | quality | enrichment fields | conflicts | valid |
|---|---|---|---|---|---|---|---|
| collette | 190 → 329 | 64.7% → 61.8% | travel/agency* ✓ | 78.0 B | 11/24 | 4 → 2 | yes |
| marios-pizza-orlando | 280 → 456 | 73.5% → 73.5% | food/restaurant/pizza ✓ | 86.3 A | 13/24 | 0 → 0 | yes |
| maracana-barbers | 170 → 198 | 61.8% → 61.8% | beauty/barber ✓ | 80.6 B | 11/24 | 0 → 0 | yes |
| orlando-museum-of-art | 177 → 254 | 61.8% → 61.8% | culture/museum ✓ | 80.9 B | 12/24 | 2 → 0 | yes |
| kn-premier-realty | 243 → 374 | 41.2% → 41.2% | real-estate/brokerage ✓ | 69.6 C | 6/24 | 1 → 0 | yes |
| nostlink | 43 → 53 | 44.1% → 44.1% | technology/ai-integration ✓ | 69.2 C | 8/24 | 0 → 0 | yes |

\* close call vs travel/tours, owner-confirm flagged. Live taxonomy
6/6. Claim growth is mostly enrichment (alt text, OG variants, social
profiles, accessibility per page). Coverage/conflict deltas also reflect
which pages the crawl reached this run — not code alone; Collette
coverage dipped on a different page set. Mario's publishes a real
llms.txt (captured); museum PDFs (Form 990s) text-extracted; no
benchmark site linked a manifest, so manifest claims are test-proven
only. Detail: `BENCHMARK.md`, `benchmark/benchmark.json`.

## 5. Tests

130/130 pass (115 prior + 15 new in `tests/test_card_quality.py`:
taxonomy weighting/specificity/null/close-call, enrichment parsing,
fake-fetcher llms/manifest/PDF enrichment, quality breakdown/penalty).
One pre-existing meantime directory test now passes via `serves`
matching instead of the old wrong taxonomy.

## Honest limits

- Taxonomy is still deterministic heuristics: new verticals need rules;
  Jev/LLM classification remains the upgrade path for ambiguous sites,
  with this scorer as the evidence layer it decides over.
- Enrichment breadth ≠ correctness; vendor-published ratings/awards are
  labeled as such. PDF text is best-effort stdlib (no OCR, no layout).
- Quality score weights are judgment calls, exposed in the output so
  they can be tuned against owner-confirm outcomes later.
