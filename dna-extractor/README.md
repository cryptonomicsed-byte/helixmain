# DNA Extractor

Stdlib-only Python. **Gather-before-card**: seed page + `sitemap.xml` +
polite internal-link crawl → merge every claim → dedupe → conflicts →
coverage per CARD layer → only then emit draft `CARD.md` + `claims.json`
+ `coverage.json` + `clock.json`.
Pomelli is an optional seed source, never a dependency. Spec:
`~/workspace/your_files/nostlink-client-kit/dna-extraction-pipeline-oss-2026-12-25.md`

## v0.8.0 — CARD first-scrape quality (2026-12-25)

CARD protocol only; see `CARD-QUALITY-REPORT.md` for before/after.

- **Evidence-weighted taxonomy** (`semantic.classify_taxonomy`): schema
  @type >> name/title/OG/description >> headings >> body text, bucket
  caps + diminishing repeats, child inherits parent schema (pizza ←
  Restaurant), score/margin/runner-up in the claim, close calls flagged
  `needs_owner_confirm`, below-threshold stays null. Benchmark taxonomy
  accuracy 2/6 → 6/6 on identical claims; technology winners record
  `serves: [vertical]`.
- **First-scrape enrichment**: OG/Twitter/locale, favicon sizes, linked
  manifest fetched, hreflang alternates, image alt, accessibility
  signals, social profile metadata (never scraped), review/award schema,
  same-site PDFs (≤3, text layer + menu lines), llms.txt, robots/sitemap
  metadata. Breadth reported as `coverage.enrichment` (present/24);
  34-field core coverage denominator unchanged.
- **CARD quality score** (`quality.py`, `dna-quality <dir>`): 0–100 =
  completeness 35% + evidence 30% + conflict 15% + freshness 20%,
  breakdown in CARD.md + claims.json. Triage signal, not truth.

## v0.9.0 — CARD protocol hardening (`protocol.py`, `CARD-PROTOCOL.md`)

CARD as protocol, local/mock only. Formal spec with versioning rules
and conformance levels L0 draft / L1 validated / L2 owner-confirmed /
L3 signed-door (`assess_conformance` + blockers). Signed QR payload
`CARD1.…` (card_id + record_hash + resolver + surface, anti
sticker-swap verify with distinct error codes; HMAC mock signer,
Ed25519 interface stub that raises — production must be Ed25519
public-verify, gated on crypto dep + key custody). Offline mini-CARD
`MINI1.…` within a 512-byte QR budget (benchmark minis 222–505 B).
Claim expiry enforced in the CARD-only eval (expired critical refused,
non-critical stale-warned; eval 114/114). Append-only hash-chained
changelog with tombstone/revocation; negative-evidence
(searched-not-found) record per null. Conformance fixtures
`conformance/fixtures/` 8/8 (2 valid, 6 invalid). Benchmark CARDs all
L1 — L2 waits on owner-confirm. Detail: `PROTOCOL-REPORT.md`.

## Instance QR + Nostr pointer mocks (`instance_qr.py`, `nostr_card.py`)

Local/mock only, no network/keys/publishing. **Instance QR**
`INST1.…`: static parent CARD (vending/charger/scooter/robot), agent
mints ephemeral signed child per transaction/rental/session — grants
receipt/unlock/return/warranty/dispute/session, mandatory grant-capped
expiry, one-time nonce burn + session-binding anti-replay,
parent-child hash chain (`instance_hash` over parent hash + instance
id + canonical record + prev), in-memory registry with hash-chained
state log, layered revocation (instance / parent tombstone; warranty
may survive). Money/personal/secret data rejected from QR and record;
payment stays on specialist rails, referenced not carried. HMAC mock
signer — production Ed25519 + hosted resolver/nonce registry gated.
**Nostr CARD pointer**: unsigned parameterized-replaceable event
template (kind 30078, `d`=card_id) naming record_hash + resolver,
NIP-01 event-id binding, tag/content agreement + stale-pointer
verification, NIP-19 `naddr` encode/decode QR fallback. Holds no keys
(nsec input rejected), signs nothing, talks to no relay; verifier
reports `signature_status` unsigned/not_checked, never verified.
Tests: `tests/test_instance_nostr.py` (17). Partner packet
(`partner_packet.py`) now computes latest benchmark/taxonomy/quality/
eval/conformance/mini/test numbers from disk at generation time.

## Run

```bash
cd ~/workspace/dna-extractor
python3 dna_extractor.py https://helixmain.duckdns.org/ --out samples/helixmain
python3 dna_extractor.py <url> --out out --max-pages 12 --max-depth 2 --delay 0.2
python3 -m unittest discover tests -v
```

## What it does now (v0.2.0)

- **Gather every source first**: robots.txt fetched once, checked for every
  URL, crawl-delay honored, identifiable UA, 2 MB cap, no bypass/CAPTCHA/login.
  Sitemaps from robots.txt + `/sitemap.xml` + `/sitemap_index.xml`
  (nested indexes followed, capped). Internal links crawled BFS by
  keyword priority (menu/order/about/contact/…), same-host only,
  asset/login/cart paths skipped, `--max-pages` (default 12) and
  `--max-depth` (default 2) caps, polite delay between fetches.
- **Merge + dedupe**: claims from all pages merged; same field+normalized
  value (phone digits, email case, URL host/path, offer name+price…)
  collapses to one claim keeping the highest-ranked source and
  accumulating every source URL.
- **Source ranking**: schema (40) > visible (30) > meta (20) > social (10)
  > inferred (5), on every claim as `source_kind`/`source_rank`.
- **Conflicts**: singleton fields (name/phone/email/address/hours/
  price_range/theme_color/logo/language) with differing normalized values,
  plus same offer item at differing prices. Rank preference is recorded
  but never auto-resolved — owner questions are generated.
- **Coverage report**: per CARD layer (identity, brand, voice, visual,
  sonic, offers, services, people, policies, competitors, personas, swot,
  proof, doors, taxonomy) filled/null/conflict counts + field detail in
  `coverage.json` and in CARD.md.
- **Gather-before-card gate**: CARD is emitted only after the crawl queue
  is exhausted or the page cap is reached; gate block records pages,
  sitemap URLs, links discovered, raw→merged claims, coverage %,
  conflicts, critical nulls, and warnings (cap reached, nulls, conflicts).
- Deterministic parse per page: title/meta/OG/theme-color, canonical, lang,
  headings, JSON-LD schema.org (name/phone/email/hours/address/logo/
  sameAs/priceRange/menu/rating, MenuItem/Product → offers), social +
  ordering/booking/menu doors, CSS palette candidates, logo candidates,
  published phone/email in visible text.
- Every field is a claim: value, source_url, sources[], fetched_at,
  extractor+version, evidence, confidence, status draft|inferred,
  source_kind/rank. Missing critical fields stay null.
- CARD.md emit: frontmatter `business-card/0.1`, version 1, status draft,
  `record_hash` sha256 over canonical merged claims, gate + coverage +
  acting layer + nulls + conflicts + owner questions + provenance +
  crawl sources + onboarding clock.

## Limits (next layers, per spec)

No JS rendering, no OCR/PDF/menu-document parsing, no LLM semantic layer
(voice/personas/SWOT/competitors/taxonomy layers report null until then),
no owner-confirm UI, no GBP/social APIs, palette is CSS-hex candidates
not image clustering. Price/allergen truth stays POS/owner-gated.
Draft = untrusted; only owner-confirmed fields act.

## v0.3.0 hardening

- **Semantic layer** (`semantic.py`): interface + deterministic heuristics
  for voice tone, personas, SWOT strengths, taxonomy, services,
  competitors, people. Evidence-span-or-null gate: span must appear
  verbatim in extracted text or claim is rejected. Weakness/opportunity/
  threat stay null unless explicitly stated. Future LLM extractor swaps
  behind same interface + gate.
- **Owner-confirm CLI** (`owner_confirm.py`):
  `python3 owner_confirm.py --dir samples/helixmain --init-answers`
  then `--answers answers.json` applies owner values / confirm fields /
  confirm nulls / rejects, bumps version, sets `previous_hash` to prior
  `record_hash`, hash-chains canonical active claims + previous hash.
  Superseded drafts kept in appendix. Status owner-confirmed only when
  critical nulls + conflicts clear, else partially-confirmed.
- **Eval fixtures** (`eval_harness.py`, `evals/fixtures/`): conflict,
  nulls, precision fixtures. Gates: conflicts surfaced, nulls honest,
  critical precision-or-null, semantic evidence verbatim.
- **Onboarding clock report** (`clock_report.py` -> `ONBOARDING-CLOCK.md`):
  seconds, pages, claims/s, coverage, critical nulls per sample.

## v0.4.0 adapters + demo + partner packet

- **JS-render adapter** (`adapters.py`): `assess_js()` scores SPA/framework/
  empty-mount/noscript signals; `MockRenderAdapter` canned pages;
  `PlaywrightRenderAdapter` stub raises until installed/authorized.
  Render only when JS-heavy, never bypass.
- **PDF stdlib**: FlateDecode stream + Tj/TJ text extraction, menu-line
  claims (`Name .... 14.99`); no-text-layer PDFs return empty (OCR stub
  returns null, PaddleOCR/Tesseract later behind same interface).
- **LLM semantic mock**: proposals pass same evidence-span-verbatim gate;
  fabricated span rejected in tests. Real LLM swaps behind interface.
- **Fictional pizzeria demo** (`demo_voicebit.py` -> `demo/fictional-pizzeria/`):
  labeled fictional CARD + mock VoiceBit MCP ask/cart/quote/checkout_link/
  status eval 12/12 (anonymous cart, paused/off-menu reject, min-order gate,
  secure checkout link/no payment in chat, allergen-null refusal).
- **Partner proof packet** (`partner_packet.py` -> `PARTNER-PROOF-PACKET.md`):
  one-pager generated from real clock/coverage JSON on disk. Draft, unsent.

## v0.5.0 validator + MCP door + benchmark

- **CARD validator** (`validator.py <dir>`): frontmatter schema,
  record_hash recomputation (extractor v1 and owner-confirm hash chain),
  claim schema/source-rank checks, null rules (null listed = no active
  claim; critical absent = must be listed null, no silent gaps),
  owner-confirmed status consistency, coverage totals.
- **MCP stdio server** (`mcp_server.py`): newline JSON-RPC 2.0,
  tools `extract` / `validate` / `coverage` / `decide_mock`
  (Jev mock suggestions only). Paths confined to workspace.
  Any MCP client/agent can now invoke extraction as a tool.
- **Benchmark** (`benchmark.py` -> `BENCHMARK.md`, `benchmark/`):
  6 public sites, travel/restaurant/beauty/museum/real-estate/baseline,
  robots polite, failures recorded not bypassed.
- Fixes from benchmark: only organization-like schema nodes claim
  identity (WebPage/Person/Place name pollution), multilingual is not
  a conflict, seed canonical host migration adopted
  (collette.com -> gocollette.com, new host robots honored),
  external ordering/booking platform links captured as doors.

## v0.6.0 primary-pick + assets

- **Primary-pick model**: phone/email/address are multi-value — differing
  values are no longer conflicts. `primary_picks()` scores candidates
  (source rank + confidence + source count), suggests a primary, owner
  confirms; alternates retained. Stored in `claims.json` + CARD section.
  Collette benchmark: 7 phones / 6 emails / 4 addresses now picks, not conflicts.
- **Asset generator** (`assets.py <card_dir> --out <dir>`): static QR
  landing `landing.html` from CARD palette/logo/doors/contact/offers
  (nulls omitted, AI-draft disclosure, card hash in footer; QR encodes
  hosted landing URL — no fake QR drawn), `footprint.md/json` social/GBP/
  review-request drafts citing evidence fields only, and
  `directory-submit-packet.json` draft (never auto-submits).
- Demo: `demo-assets/marios-pizza-orlando/` (5 drafts, order/menu/website
  doors, 5 clean socials) and `demo-assets/nostlink/` (3 drafts, website
  door, theme color #0B2E35, 8 nulls omitted not invented).

## v0.7.0 living CARD layer (`living.py`, demo `demo/living/`)

One layer, six faces — all local/mock, no key/spending/outreach/push:

- **Freshness decay** per claim type: hours half-life 7d, menu prices 14d,
  doors/ratings 30d, phone/email/address 90d, brand/visual 180d,
  voice/taxonomy 365d. Stale critical claims gate to
  ask-owner-before-quoting; stale non-critical quote with warning.
  Demo (Mario's, simulated +90d): 57/280 stale, 38 critical, 6 fields
  ask-owner. MCP tool `freshness`.
- **CARD diff / mutation report**: added/removed/changed (singleton pairing),
  severity, nulls resolved/added, conflict delta -> JSON + markdown.
  Demo uses a labeled simulated snapshot.
- **Inter-CARD negotiation mock**: owner pre-approved rules (categories,
  discount cap, referral range) checked deterministically; bundle split
  computed; out-of-rules blocked, never bent; `executed: false` always —
  payment/booking stays with specialist rails.
- **Context scan routing**: surface (table/receipt/box/door/wristband/
  plaque/product) x hour x audience -> job, allowed doors, minute cap.
  Closed/midnight -> preorder+hours. Job changes, SID personality does not.
  MCP tool `context_route`.
- **Trust passport mock**: HMAC-signed instance (demo key only) proving
  visit/purchase/warranty, ticket-minute balance + consume, tamper/expiry
  verification. No real keys, no payment.
- **Franchise inheritance**: parent genes (brand/visual/voice/sonic/
  taxonomy/personas + locked fields) flow down, location facts override,
  locked-gene local overrides blocked pending corporate confirm,
  one-confirm propagation list (locked genes propagate past local overrides).

Tests: 75/75 (58 prior + 17 living).

## v0.7.0 pass 2 — re-extraction diff, packaging, TS SDK, security

- **Real re-extraction** (`reextract/2026-12-25/`): NostLink (2 pages,
  43 claims, 44.1%, 6.4s) and Mario's Pizza Orlando (12 pages, 280
  claims, 73.5%, 18.0s) re-gathered and diffed vs prior benchmark
  claims with `diff_report.py` (`dna-diff`): **zero content diff on
  both** — added/removed/changed 0, nulls/conflicts unchanged.
  `record_hash` changed anyway (fetched_at/version inside it), so
  `content_hash` over (field,value,status,source_kind) is now emitted
  in claims.json as the change signal. Both CARDs validate.
- **Packaging** (`pyproject.toml`): `nostlink-dna-extractor` 0.7.0,
  stdlib-only, console scripts `dna-extractor`, `dna-card-validate`,
  `dna-owner-confirm`, `dna-diff`, `dna-assets`, `dna-mcp`.
  Install-proven in a clean venv (`--system-site-packages` +
  `--no-build-isolation`; bare venv here lacks setuptools).
- **TypeScript SDK stub** (`sdk/typescript/`): types for
  CARD/claims/conflicts/picks/coverage/gate/decisions/diff/freshness +
  `DnaExtractorClient` MCP surface + `isClaim`/`isClaimsDocument`/
  `bestClaim` guards, runtime-verified against real claims.json via
  Node type-stripping. `tsc` build needs TypeScript installed.
- **Security/policy audit** (`SECURITY-AUDIT.md`): SSRF/scheme guard
  with per-redirect re-validation, off-host sitemap skip, knob clamps,
  MCP host-segment sanitization + `DNA_WORKSPACE`, landing href scheme
  filtering, JSON-LD depth cap, crawl-delay honored to 30s.
  Residuals documented (DNS-rebinding TOCTOU, robots 5xx, fake-IP
  `198.18/15` allowance with `DNA_STRICT_GLOBAL=1` strict mode).

Tests: 92/92 (75 prior + 17 security/policy).

## Meantime pass (meantime.py -> meantime/)
CARD-only eval over 6 benchmark CARDs (null refusal, conflict disclosure,
AI/draft disclosure, grounded present fields, unknown refusal) 99/99;
discovery drafts per CARD (llms.txt/robots.txt/sitemap.xml/.well-known/
card.json+agent-card.json, DRAFT not published); directory taxonomy query
mock (exposed weak keyword taxonomy: 4/6 misclassified, needs Jev/LLM or
owner confirm); NostLink owner-confirm worksheet prioritized by Jev mock.

## Dark-web exposure adapter (design/mock, `darkweb_exposure.py`)

Owner-authorized brand/domain/business-email breach + impersonation
**alerts only** — appendix-only (`acting/quotable: false`, source rank 1,
lowest), never CARD facts, validator rejects it as a claim. No Tor/Oniux
scraping (Oniux routes app traffic via Tor namespaces; it is transport,
not a scraper/source), no network, no leaked credential values, no
personal data, prohibited categories dropped unexamined, every alert
becomes a defensive owner question. Live provider (licensed clearnet
threat-intel API) needs separate authorization. Policy:
`DARKWEB-EXPOSURE-POLICY.md`.

### LifeLock-style provider plan (plan only, no signup/spending/key)

Rent the rail like LifeLock does: licensed breach-corpus provider,
never agent onion-scraping. **HIBP Core** (own domain) from
**$4.39/mo billed annually**; **HIBP Pro** (customer/third-party
domains) **$379/mo** — figures 2026-12-25, verify before quoting.
Model: **client funds own Core** subscription + key in own
instance/Vault (client-owns-stack; no shared key, no central Pro);
NostLink wires alerts -> appendix (rank 1, never acting) -> owner
question -> defensive playbook **rotate / MFA / DMARC-SPF-DKIM /
takedown**, resolution logged, weekly summary line.
**Pwned Passwords k-anonymity** (free range API, design only):
SHA-1 locally, send first 5 hex chars only, compare suffixes
locally — password/full hash never leave client; count-only result
for onboarding + post-alert hygiene checks. Full plan + gates:
`DARKWEB-EXPOSURE-POLICY.md`.
