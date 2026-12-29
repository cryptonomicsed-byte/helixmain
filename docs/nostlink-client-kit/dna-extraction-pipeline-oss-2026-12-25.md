# NostLink DNA Extraction Pipeline — Open-Source Spec

**Date:** 2026-12-25 · **Status:** research/spec, nothing installed, no scraping run, no outreach
**Doctrine:** Pomelli is a starting source, never a dependency. Extract everything the company already publishes, layer it into the CARD with provenance + confidence + nulls, owner confirms, hash-chain versions it. Rent no identity layer; own the extraction pipeline.

**License/activity note:** licenses and release dates below were checked against project repos/docs via web search 2026-12-25 (secondary roundups cross-checked against LICENSE files where noted). Re-verify the LICENSE file and model-weight license at install time — code license ≠ weights license, and both change.

---

## 1. Why full extraction is the wedge

Specialists (VoiceBit POS ordering, Deepaarogya EMR booking, NetShow talking signs) onboard one completion layer fast. None extracts the whole company: identity, brand voice, visual/sonic identity, offers, people, policies, proof, competitors, personas. The pipeline turns a prospect's existing footprint into a pre-filled CARD draft **before the first meeting** — demo-first selling, confirm-instead-of-author onboarding, and every door (QR avatar, chat, phone, social, directory, print) grounded in one owner-confirmed source. Extraction itself is copyable in a quarter; the moat is the confirmed-CARD network, directory, QR installed base, and eval record. Build accordingly: pipeline open and backend-agnostic, CARD format open, NostLink owns orchestration, confirmation UX, and trust record.

## 2. Source inventory (what we extract, from where, legally)

| Source | Yields | Access route | Constraint |
|---|---|---|---|
| Website crawl | identity, offers, services, policies, people, proof, tone | Scrapy/Crawl4AI + Playwright render | robots.txt obeyed, rate-limited, identifiable UA, ToS read per site |
| Sitemap.xml / robots.txt | URL inventory, crawl policy, lastmod | direct fetch | respect disallow + crawl-delay |
| Schema.org / JSON-LD / microdata / OpenGraph / Twitter cards | name, logo, hours, address, geo, menu, offers, reviews aggregate, sameAs socials | parse from HTML head/body | highest-trust machine layer; still verify, sites lie/stale |
| llms.txt / .well-known / agent-card.json | machine doors, MCP/A2A endpoints | direct fetch | emerging; absence is a sales point |
| Google Business Profile | hours, categories, photos, attributes, Q&A | **owner-authorized** Business Profile API (OAuth, approval-gated) | Places API: max 5 reviews, storage prohibited except place_id (lat/lng 30 days); Maps terms forbid scraping/saving names, addresses, reviews. No Maps scraping, ever |
| OpenStreetMap / Overpass | POI tags, address, hours, cuisine, wheelchair, website | Overpass API / regional extracts | ODbL: attribution + share-alike on derived databases; public instances ~10k req / 1 GB/day guideline — self-host for commercial load |
| Social profiles (public) | voice, visuals, offers cadence, audience, proof | official APIs / owner connect; public-page fetch where ToS allows | Instagram/Facebook/TikTok automated collection restricted; instaloader/gallery-dl are owner-account archival tools, not prospect scrapers (see §4) |
| Reviews (owner's own) | proof themes, complaints, service recovery | owner-authorized APIs (GBP API all reviews 50/page; Yelp/TripAdvisor per their terms) | never scrape competitor review corpora; aggregate themes only with rights |
| Menus / POS public pages | items, prices, modifiers, allergens | public menu pages/PDFs; partner POS sync (VoiceBit) as truth | public menu = draft; POS = truth; price/allergen fields require POS or owner confirm |
| PDFs / docs (brochures, price lists, policies) | offers, policies, proof | Docling/Tika | copyright: extract facts, don't republish creative copy wholesale |
| Images / logo / color | visual identity, palette, typography hints, photo proof | OpenBrand-style heuristics + Sharp/Pillow color clustering | logo is trademark — use for client's own CARD with owner confirm; no impersonation pre-sale beyond private demo |
| Video / audio (YouTube, podcast, reels owner-provided) | voice, sonic identity, offers, people | yt-dlp metadata/captions first; faster-whisper transcription | captions/metadata preferred; download only with rights/owner consent; platform ToS |
| Competitors | positioning, price anchors, gaps | same public pipeline, shallower depth | inferred competitor fields marked inferred, confidence ≤0.4, owner-confirm gate |
| Jobs pages / press | people, growth signals, values, proof | careers page, press releases, news | public only; no personal-data enrichment of employees |
| Domain / DNS / TLS | tech stack hints, email provider, subdomains, age | DNS lookup, certificate transparency (crt.sh), RDAP | passive only; no port scanning of prospects |
| Maps / geo | service area, nearby anchors, competitor density | OSM + owner-confirmed address | no Google Maps content storage |

**Privacy line:** company facts, not people dossiers. Named people only where the company publishes them in a business role (owner, chef, team page). No personal emails/phones, no employee social mining, no PHI ever, no customer data. Pre-sale extraction is a private demo artifact; nothing publishes until owner confirms and signs.

## 3. Pipeline architecture (agent-native)

Every extractor is a sandboxed agent tool exposed over MCP: typed input, typed output, provenance envelope, no ambient credentials. Orchestrator (Python) plans, extractors run isolated (container/WASM where feasible), results land in an evidence store, a fusion layer proposes CARD fields, owner confirms, CARD versions hash-chain.

```
seed (name/domain/place)
  → discover: DNS/RDAP/CT logs, sitemap, robots, sameAs graph, OSM match
  → fetch: Scrapy (static) ∥ Playwright/Crawl4AI (JS render) ∥ document/media fetchers
  → parse: Trafilatura/Readability (text), JSON-LD/OG (structured), Docling/Tika (docs),
           PaddleOCR/Tesseract (image text), faster-whisper (audio), OpenBrand heuristics (visual)
  → extract: Instructor+Pydantic schemas per CARD layer (LLM), deterministic parsers first
  → resolve: entity resolution (Splink rules + embeddings) — same company? same location? same person?
  → fuse: field-level candidates with provenance, confidence, conflicts → owner questions
  → confirm: owner UI diff (accept/edit/null) — inferred never overwrites confirmed
  → emit: CARD.md v(n+1), hash chain, acting_hash; assets bundle; eval run; onboarding clock stops
```

Design rules:
- **Deterministic before LLM.** JSON-LD, sitemap, meta, DNS, color clustering, OCR are code. LLM only fills semantic layers (voice, personas, SWOT, offer normalization) and must cite evidence spans.
- **Every field is a claim:** `{value, source_url, fetched_at, extractor, extractor_version, evidence_span|bbox|timestamp, confidence, status: draft|inferred|owner-confirmed|rejected, previous_hash}`. Null is a first-class value; missing evidence → null, never a guess.
- **Confidence model:** source trust (owner site schema > owner site copy > owner social > OSM > press > aggregator) × extraction method (structured parse > OCR/ASR > LLM inference) × corroboration count × recency. Conflicts don't average — they open owner questions.
- **Sandboxing:** fetchers get network egress allowlist per job, no credentials, CPU/time caps, content-type and size limits; parsers run on untrusted bytes in isolation (Tika/Docling especially); LLM extractors see evidence text only, no tools.
- **Idempotent + resumable:** content-addressed evidence store (hash of bytes), so re-runs diff instead of re-scraping; politeness cache honors robots and ETag/Last-Modified.
- **Polyglot by strength:** Python orchestration/extraction (Scrapy, Crawl4AI, Instructor, Splink, faster-whisper), TypeScript Playwright/OpenBrand-style visual heuristics + CARD SDK, Rust/Go only if crawl throughput ever demands it (not MVP), SQL/DuckDB evidence store, WASM for portable extractor plugins later.

## 4. Tool-by-tool verdicts (license · activity · role)

### Crawl / fetch
- **Scrapy** — BSD-3, Python, v2.19 Sep 2026, ~65k stars, since 2008. **Core static crawler.** Project mode obeys robots.txt by default (single-script mode does not — always project mode), AutoThrottle, pipelines, retry middleware.
- **Playwright** — Apache-2.0, Microsoft, v1.64 Oct 2026. **Core JS renderer** for SPA sites, screenshots for visual evidence, computed-style color sampling.
- **Crawl4AI** — Apache-2.0 **plus attribution requirement** in LICENSE, Python library/Docker, v0.9.5–0.9.6 Oct–Nov 2026, very active. **LLM-ready markdown + extraction strategies; Docker server exposes MCP.** Attribution clause must be honored in product credits. Note: it does not obey robots by default — wrap with our policy layer.
- **Firecrawl** — core **AGPL-3.0** (SDKs MIT), self-host lacks Agent/Browser/actions/anti-bot. **Do not self-host in proprietary SaaS** (network copyleft). Hosted API only as optional paid fallback for hard sites, client-funded, never core dependency.
- **Crawlee** — Apache-2.0, TS/Python, v4 RC Oct 2026. Alternative if TS crawl tier grows; not MVP (avoid two crawl stacks).

### Text / document parse
- **Trafilatura** — Apache-2.0, Python, v2.3.1 Oct 2026. **Core main-text + metadata extraction**, sitemap/feed helpers, respects robots. Drops tables — pair with structured parsers.
- **Mozilla Readability** — Apache-2.0, JS. Article cleanup fallback in browser context.
- **Docling** — MIT code (IBM/LF AI), models Apache-2.0/CDLA-Permissive-2.0, huge activity 2026. **Core PDF/Office/image → structured Markdown/JSON** with layout, tables, reading order, page provenance. Heavy models, CPU-slow — queue it, cache it.
- **Apache Tika** — Apache-2.0, Java, 1,000+ formats, very active (3.3.x, 4.0 in progress). **File-type detection + long-tail format fallback**, isolated service only (untrusted docs).
- **MarkItDown / Unstructured** — MIT / Apache-2.0. Optional converters; Docling-first to limit surface.

### OCR / vision
- **PaddleOCR** — Apache-2.0 code **and** weights, v3.8.0 Dec 2026, 100+ languages, scene text + layout + tables. **Core OCR** for menus, signage, photographed price lists.
- **Tesseract** — Apache-2.0 code + tessdata, 5.5.x Dec 2026, CPU. **Clean-scan fallback**, searchable PDF/hOCR/ALTO output.
- **OpenBrand** (ethanjyx/tight-studio) — MIT, npm library, Cheerio+Sharp, no headless browser. **Logo/color/backdrop heuristics reference implementation** — adopt pattern, extend with Playwright computed styles + logo candidate scoring. Known limit: brand color vs CTA color conflation; owner-confirm resolves.
- **Brandfetch / Logo.dev / logoapi.sh** — hosted APIs, not OSS core. Clearbit Logo API shut down Dec 2025. Optional enrichment only; pipeline must work with zero keys: favicon/manifest/apple-touch-icon/header-logo/inline-SVG extraction first.
- **Color extraction:** Sharp/Pillow + k-means/quantization on logo + hero + computed CSS variables + theme-color/manifest. Output palette candidates with usage context (background/text/CTA), owner picks.

### Audio / video
- **yt-dlp** — Unlicense, 1,700+ sites. **Metadata + captions first**; media download only owner-provided/consented. ffmpeg subprocess (LGPL/GPL build — subprocess use, keep notices).
- **faster-whisper** — MIT (SYSTRAN/CTranslate2), INT8 CPU viable. **Core transcription** with word timestamps → evidence spans. WhisperX (Apache-2.0) if diarization needed.
- **gallery-dl** — **GPL-2.0**, hundreds of sites, cookie auth. Subprocess-only if ever used, owner-account archival only; GPL + ToS risk keeps it out of core.
- **Instaloader** — MIT, Instagram-only. Same boundary: owner-authorized archival of client's own account; anonymous prospect scraping throttles and risks checkpoints/ToS. **Not a prospecting tool.**

### Structured LLM extraction
- **Instructor** — MIT, 567-labs, v1.17–1.18 late 2026, Pydantic v2. **Core:** schema-first extraction, validation, retry-with-feedback, provider-agnostic (Gemini/DeepSeek/OpenRouter/local). One Pydantic model per CARD layer; every field carries evidence + confidence or null.
- **Outlines** — Apache-2.0, dottxt, v1.3.x. Constrained decoding for self-hosted open models later (vLLM/llama.cpp) when inference moves in-house; not needed with hosted structured outputs.
- **BAML / PydanticAI** — Apache-2.0 / MIT. Alternatives; Instructor's extraction-only scope fits. Revisit if agent-runtime unification wins.

### Embeddings / entity resolution
- **Sentence Transformers** — Apache-2.0, v6.3 Nov 2026; **BGE-M3** MIT weights, multilingual, 8k context. **Core embeddings** for dedupe, competitor similarity, review-theme clustering, evidence retrieval. MiniLM (Apache-2.0) for cheap CPU passes.
- **Splink** — MIT, UK Ministry of Justice, v5 Sep 2026, Fellegi–Sunter on DuckDB/Spark, unsupervised. **Entity resolution at directory scale** (same business across site/OSM/social/partner feeds). MVP: deterministic rules (domain, phone, geo+name fuzzy via RapidFuzz) first; Splink when directory volume justifies.
- **dedupe** — MIT but inactive since Aug 2024. Skip.

### Storage / orchestration
- **DuckDB + Parquet** evidence store (MIT), **SQLite/PocketBase** per-client CARD state candidate, **Redis/queue** only when crawl volume demands. MCP server per extractor family; orchestrator in Python; CARD emitter deterministic (no LLM in emit path).

## 5. CARD layers the pipeline must fill

`identity` (legal/display name, tagline, founded, locations, hours, contact doors) · `brand` (mission, values, story, proof points) · `voice` (tone, vocabulary, do/don't phrases, languages) · `visual` (logo variants, palette, typography, photo style, backdrop assets) · `sonic` (jingle/voice assets staged→ready, greeting script) · `offers` (products/services/menu with price-or-null, bundles, promos with expiry) · `services` (booking/ordering/delivery doors, service area) · `people` (published team/roles only) · `policies` (cancellation, allergen, accessibility, payment, privacy — owner-filled, "to be completed with the owner" when empty) · `competitors` (inferred-marked) · `personas` (audience segments from copy/reviews) · `swot` (inferred, confirm-gated) · `proof` (ratings aggregate with source, press, awards, testimonials with rights) · `doors` (QR destination, chat, phone, socials, MCP/A2A endpoints, directory listing) · `taxonomy` (macro niche + micro overlays, same vocabulary as directory).

Acting layer quotable by agents; appendix (raw evidence, rejected candidates, competitor notes) never quoted. Draft = untrusted; only owner-confirmed fields act.

## 6. Eval: the onboarding clock

Publishable proof, run on every pipeline change:
- **Clock:** seed URL → CARD draft with nulls → owner confirm session → QR live → generated assets. Report median minutes per stage on a fixed fixture set (pizzeria, travel agency, salon, clinic-info-only, museum).
- **Field accuracy:** precision/recall per layer vs hand-labeled fixture CARDs; critical fields (price, hours, allergen, phone) require 100% precision-or-null — a wrong price is worse than null.
- **Provenance coverage:** % fields with evidence span; target 100% draft, 100% confirmed.
- **Null honesty:** fields correctly left null / total truly-absent fields.
- **Conflict surfacing:** seeded contradictions (site vs OSM hours, menu PDF vs web price) must open owner questions, never silently resolve.
- **Politeness audit:** robots honored, request rate, UA identification, zero bypass attempts in logs.
- **CARD-only agent eval** downstream: agent answers only from confirmed CARD (existing harness design), 100% null/boundary/disclosure gate.

## 7. Build sequence (ranked MVP)

1. **Policy + evidence core** — robots/ToS gate, rate limiter, content-addressed evidence store, claim schema, provenance envelope. (Everything else plugs into this; skipping it creates legal debt.)
2. **Deterministic web extractor** — Scrapy project + sitemap + JSON-LD/OG/meta + Trafilatura + sameAs graph. Fills identity/doors/hours/socials on most SMB sites with zero LLM cost.
3. **Visual extractor** — logo candidates, favicon/manifest, palette clustering, typography hints, hero/backdrop assets (OpenBrand pattern + Playwright).
4. **LLM semantic layer** — Instructor schemas for voice/offers/services/people/policies/personas/SWOT with evidence-span requirement and null discipline.
5. **Owner confirm UI** — diff view, accept/edit/null, conflict questions, hash-chained CARD emit. This is the product surface; extraction without it is a scraper.
6. **Document/media tier** — Docling menus/PDFs, PaddleOCR image text, yt-dlp captions + faster-whisper. (Menus unlock restaurant vertical; price fields stay confirm/POS-gated.)
7. **Geo/competitor tier** — OSM/Overpass match, competitor shallow extraction, taxonomy tagging for directory.
8. **Owner-authorized connectors** — GBP API, social connect, review APIs, partner POS sync (VoiceBit menu truth). Consent-based depth after signature.
9. **Scale tier** — Splink entity resolution, Crawl4AI render pool, Outlines/local inference, extractor plugin SDK (WASM), directory-wide refresh diffing.

Pomelli's role throughout: optional seed source for brand DNA where a campaign already exists (client-zero pattern), imported as draft claims with Pomelli provenance — marketing phrasing never auto-confirms. Pipeline must produce equal-or-better DNA with Pomelli absent; that test is in the eval fixtures.

## 8. Hard boundaries

- No robots/ToS bypass, no CAPTCHA solving, no login-wall circumvention, no proxy rotation to evade blocks, no fake accounts.
- No Google Maps/Places content storage beyond terms; no review-corpus scraping.
- No personal-data enrichment; published business-role people only.
- No PHI, no customer data, no payment data in extraction or CARD.
- AGPL/GPL components (Firecrawl core, gallery-dl) never embedded in proprietary service; subprocess/hosted-API isolation or exclude.
- Model weights licenses checked separately from code (Docling, PaddleOCR, BGE, Whisper all clear above; re-verify at pin time).
- Pre-sale demos private, watermarked draft, deleted on no-sale request; extracted creative assets used only for that company's own CARD after confirm.

## 9. Open decisions

- Crawl4AI attribution placement (credits page vs CARD appendix) — legal read of its added clause.
- Evidence retention period for non-converting prospects (recommend 30 days, then purge).
- Whether competitor extraction ships in MVP or post-pilot (recommend post-pilot; inferred fields need confirm UX maturity).
- Local inference timing: Instructor+hosted now; Outlines+open model when volume or privacy demands.
