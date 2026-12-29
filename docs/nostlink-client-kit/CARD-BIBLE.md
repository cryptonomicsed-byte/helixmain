# The CARD Bible

## The CARD Protocol Handbook — Identity First

**Version:** Bible 0.3 · **Date:** 2026-12-25 · **Protocol:** `business-card/0.1`
**Amendment 0.3 (2026-12-25):** Chapter 8A added — instance QR:
static parent CARD, ephemeral signed child QR per transaction /
rental / session (receipt, unlock, warranty, return, dispute).
**Amendment 0.2 (2026-12-25):** Chapter 15A added — Wasm, Move,
Nostr, and the Sui / Seal / Walrus anchored layer (optional L4).
**Reference implementation:** DNA extractor v0.9.0 (`~/workspace/dna-extractor/`)
**Scope:** Strictly the CARD protocol. This is not the whole-company /
whole-ecosystem book; that is a separate, later volume. Everything here
exists to harden one thing: the CARD as portable, verifiable identity
that any person or agent can scan, read, trust-check, and act through —
with the completion work done by tools the customer or a partner owns.

> **The one-sentence version:** A CARD is a dumb, hash-chained,
> owner-confirmed source of truth about a thing — a business, robot,
> farm, restaurant, trail, building, product, person, pet, event, or
> piece of infrastructure — and the QR (or NFC tag, wallet pass, short
> code, or MCP endpoint) is its physical-world door. Scan it and you can
> speak with its agent, see its video agent, chat, call, or hand it to
> your own agent. The CARD never contains the agent. The CARD is the
> identity; agents and niche tools plug into it.

---

## How to use this book

- **Status labels are load-bearing.** Every capability in this book is
  one of: **PROVEN** (built and test- or run-verified, with the evidence
  named), **MOCK** (interface + mock/demo only, no live integration),
  **PROPOSED** (designed/brainstormed, not built), or **GATED** (needs
  a named authorization — spending, signup, hosting, key custody,
  outreach, publishing — before it can move). Never quote a MOCK or
  PROPOSED item as live. Never quote a price, term, or partner figure
  marked unverified.
- **Normative language:** MUST / SHOULD / MAY follow RFC 2119 where the
  protocol spec is quoted or summarized.
- **Source map:** Chapter 20 lists the living source documents this
  Bible consolidates. When a source document and this Bible disagree,
  the newer dated source wins and this Bible must be updated.
- **Update rule:** Any change to protocol semantics, conformance,
  pricing status, partner status, or proven/proposed state updates this
  book in the same pass that changes the code or the decision. A Bible
  that drifts from the code is marketing, not a handbook.

## Table of contents

0. [Status legend and reading guide](#how-to-use-this-book)
1. [Mission and manifesto](#chapter-1--mission-and-manifesto)
2. [Principles — the non-negotiables](#chapter-2--principles--the-non-negotiables)
3. [What a CARD is — and is not](#chapter-3--what-a-card-is--and-is-not)
4. [Anatomy of a CARD](#chapter-4--anatomy-of-a-card)
5. [Extraction — the first scrape](#chapter-5--extraction--the-first-scrape)
5A. [CARD creation paths, including no-footprint genesis](#chapter-5a--card-creation-paths-including-no-footprint-genesis)
6. [Claims, evidence, nulls, conflicts, expiry, quality](#chapter-6--claims-evidence-nulls-conflicts-expiry-quality)
7. [Owner confirmation and the CARD lifecycle](#chapter-7--owner-confirmation-and-the-card-lifecycle)
8. [The QR door — signed payloads, surfaces, offline, NFC, wallet](#chapter-8--the-qr-door--signed-payloads-surfaces-offline-nfc-wallet)
8A. [Instance QR — static parent, ephemeral child](#chapter-8a--instance-qr--static-parent-ephemeral-child)
9. [Access layers](#chapter-9--access-layers)
10. [Agent doors and customer niche tools](#chapter-10--agent-doors-and-customer-niche-tools)
11. [The living CARD](#chapter-11--the-living-card)
12. [Niches — anything with a surface](#chapter-12--niches--anything-with-a-surface)
13. [Templates, taxonomy, directory, discovery](#chapter-13--templates-taxonomy-directory-discovery)
14. [Security, privacy, anti-phishing, exposure appendix](#chapter-14--security-privacy-anti-phishing-exposure-appendix)
15. [Conformance, validator, SDK, MCP, decision layer](#chapter-15--conformance-validator-sdk-mcp-decision-layer)
15A. [Wasm, Move, Nostr, Sui / Seal / Walrus — the anchored layer](#chapter-15a--wasm-move-nostr-sui--seal--walrus--the-anchored-layer)
16. [Pricing and credits — proposals, not locked](#chapter-16--pricing-and-credits--proposals-not-locked)
17. [Partner model](#chapter-17--partner-model)
18. [Roadmap, gates, proven vs proposed](#chapter-18--roadmap-gates-proven-vs-proposed)
19. [Operating playbooks](#chapter-19--operating-playbooks)
20. [Glossary and source map](#chapter-20--glossary-and-source-map)

---

## Chapter 1 — Mission and manifesto

### 1.1 Mission

Make identity portable, verifiable, and agent-readable for anything in
the physical world — starting with businesses — so that scanning a code
gives a person or their agent a truthful, owner-confirmed answer and a
working door to act, without an app, an account, or vendor lock-in.

### 1.2 Why the CARD is the moat

Ordering systems, phone agents, avatars, CRMs, and payment rails already
exist and are getting better. What does not exist as an open, portable
primitive is the **identity layer underneath them**: a record that says
*this is who/what this is, here is the evidence, here is what is
unknown, here is what changed, here is who confirmed it, and here are
the doors (talk, chat, call, order, book, maintain, escalate) that are
allowed to act on it.*

- Partners own completion rails (POS, booking, payment, EMR, dispatch).
  NostLink owns the identity layer. The customer owns the CARD, the
  data, and the accounts.
- A partner can replace an agent, a voice, or a checkout. Nobody should
  have to re-print every QR sticker because a vendor changed. The CARD
  and its signed door survive vendor changes by design.
- Extraction quality is the wedge: gather everything first, prove what
  was found and what was not, let the owner confirm instead of author,
  and only then let an agent speak. Onboarding in seconds-to-minutes
  with evidence beats a blank setup form every time.
- The ecosystem is the end game. The CARD is what gets NostLink in the
  door with other companies first. Harden the protocol before widening
  the empire. *(Owner direction, 2026-12-25.)*

### 1.3 Manifesto

1. **The card is the identity.** Not the landing page, not the avatar,
   not the vendor account. The CARD.
2. **Dumb truth, smart doors.** The CARD holds no agent and makes no
   decisions. Agents, voices, and tools are replaceable doors.
3. **Evidence or null.** Every fact carries provenance. Unknown stays
   unknown, visibly. We never invent a price, an hour, an allergen, a
   phone number, or a policy to make a demo look complete.
4. **Confirm, don't author.** The machine gathers; the owner confirms,
   corrects, or rejects. That is the truth gate.
5. **Open protocol, owned data.** Anybody's agent may read a public
   CARD. The customer owns the CARD, the instance, the accounts, and
   the exit.
6. **Scan → speak.** The default experience is: scan, and the agent is
   already there — voice, video, chat, or your own agent — grounded
   only in the CARD.
7. **Layers, not leaks.** Public, customer, maintenance, operator,
   owner, and agent layers see different things. A trail plaque, a
   robot, and a building all work this way.
8. **Never dead QR.** Revocation, tombstone, and resolver rules mean a
   printed code fails closed and honestly, never silently points at
   the wrong thing or a dead vendor page.
9. **Rent rails, own identity.** Partner for ordering, payment,
   telephony, and other regulated completion. Do not rebuild what
   proven companies already run; do not surrender the identity layer
   to them either.
10. **Leave the door open.** No patent pursuit on scan-QR-to-agent;
    adoption beats enclosure for a protocol. *(Owner decision,
    2026-12-25.)*

### 1.4 What success looks like

- A restaurant owner watches their CARD assemble itself from their own
  website in under a minute, confirms a short list of questions, and
  has a working QR agent door the same day.
- A partner (ordering, booking, clinic, robotics) plugs its completion
  tools into the CARD through MCP and never has to build identity,
  extraction, or trust plumbing.
- A customer's personal agent resolves a CARD, verifies its hash and
  conformance level, reads only the layer it is entitled to, and books
  or orders with the human approving only the consequential step.
- A printed QR from two years ago still resolves, still verifies, and
  still tells the truth — or honestly says the business closed.

---

## Chapter 2 — Principles — the non-negotiables

These rules override convenience, demo pressure, and partner requests.
Where code enforces a rule, the enforcing module is named.

1. **Draft = untrusted.** An extracted CARD is a draft until the owner
   confirms it. Agents MUST disclose AI + draft status and MUST NOT
   present draft claims as fact. *(CARD-PROTOCOL §3, §9.)*
2. **Null stays null.** Missing critical facts are listed as nulls with
   negative evidence (searched-not-found). No consumer may invent a
   value to fill a gap — not a price, hour, allergen, booking link, or
   contact. *(Validator enforces no silent gaps.)*
3. **Conflicts are disclosed, never picked.** Differing singleton
   values are surfaced with all values and a recorded rank preference.
   Only the owner resolves them. *(Extractor conflict detection.)*
4. **Inferred never overwrites owner-confirmed.** Semantic inference is
   evidence-span-or-null: the supporting span must appear verbatim in
   extracted text or the claim is rejected. Weakness/opportunity/threat
   stay null unless explicitly stated. *(`semantic.py`.)*
5. **Every mutation versions and hash-chains.** Version bumps,
   `previous_hash` points at the prior `record_hash`, superseded claims
   move to an appendix. History is auditable, never rewritten.
   *(`owner_confirm.py`, validator.)*
6. **Freshness is protocol, not advice.** Expired critical claims MUST
   NOT be quoted; expired non-critical claims may be quoted only with
   a stale warning; undated critical = expired. *(CARD-PROTOCOL §4.)*
7. **Appendix is never acting.** Exposure alerts and other appendix
   material are `acting: false, quotable: false`, lowest source rank.
   The validator rejects appendix material in the acting layer.
8. **Payment and booking settle on specialist rails.** The CARD
   routes; it does not settle. Card numbers never enter chat; checkout
   is a secure link on the specialist's rail.
9. **Customer implements niche tools.** NostLink provides identity,
   extraction, grounding, doors, and conformance. The customer or
   partner provides the MCP tools for their niche (menu/POS, robot
   control, maintenance dispatch, ticketing) under their own grants.
10. **Client owns the stack.** Client CARD, data, accounts, keys, and
    instance. No shared HQ seats for clients; a paid, confirmed client
    gets their own instance. Monitoring and identity survive leaving.
11. **No bypass, ever.** Extraction honors robots.txt, crawl-delay,
    identifiable user-agent, same-host limits, and size caps. No
    CAPTCHA solving, login-wall scraping, proxy evasion, or ToS
    circumvention to fill a CARD. Failures are recorded, not forced.
12. **No personal, payment, or health data in the CARD.** Public
    business/thing facts only in the acting layer. No PHI, no customer
    data, no credentials, no leaked-data values — in any layer.
13. **Decision models suggest; deterministic code decides.** A
    Jev-style decision layer may rank, classify, and prioritize. It
    MUST NOT invent candidates, overwrite owner-confirmed facts, or
    admit findings past a safety gate. Low confidence becomes an owner
    question. *(`jev_decision.py` guard rules, tested.)*
14. **Honest status, always.** Proven / mock / proposed / gated labels
    (Chapter 18) travel with every claim, demo, and partner packet.
    Synthetic timings never substitute for a real-phone test.
15. **Agent-native by construction.** Every CARD capability is a
    discoverable, invocable, chainable tool (MCP first) usable by
    sandboxed agents with persistent profiles, goals, preferences,
    skills, and memory namespaces. Human UI is secondary; the machine
    API surface is primary. Polyglot by strength: Python for
    orchestration/extraction, Rust/C++/Zig for performance-critical and
    secure components, Go/Elixir/Erlang for concurrency and swarms,
    TypeScript for web/PWA/SDK surfaces, WASM for portable sandboxed
    components.

---

## Chapter 3 — What a CARD is — and is not

### 3.1 Definition

A **CARD** is a versioned, hash-chained record — `CARD.md` for humans
and agents that read markdown, `claims.json` as its machine twin —
describing one entity (business, robot, place, product, person, pet,
event, machine, infrastructure) as a set of provenance-stamped claims,
explicit nulls, disclosed conflicts, owner questions, access layers,
and doors. Format: `business-card/0.1` (the name is historical; the
protocol is entity-general — see Chapter 12).

### 3.2 The CARD is

- **Identity.** The stable answer to "what is this, who owns it, what
  is true about it, and what may act on it."
- **Dumb.** No agent, no personality, no decisions inside. Any agent —
  NostLink's, a partner's, the customer's own — reads the same truth.
- **Evidence-bearing.** Every claim names its source, fetch time,
  extractor, evidence span, confidence, status, and source rank.
- **Layered.** Public facts, customer doors, maintenance data,
  operator controls, and owner-only material are separate layers with
  separate grants (Chapter 9).
- **Living.** Freshness decay, diff/mutation reports, changelog,
  tombstone, and revocation keep it current or honestly dead
  (Chapter 11).
- **Portable.** Open protocol, exportable record, signed door that
  survives vendor changes. Leaving NostLink must not kill the QR.

### 3.3 The CARD is not

- **Not a landing page.** A landing page is one rendering of a CARD
  (palette, logo, doors, offers), generated from it. The CARD is the
  source; pages are views.
- **Not a chatbot or knowledge base.** Vendor KBs are proprietary and
  unprovenanced. A CARD is an auditable claim set with nulls and
  conflicts a partner can inspect.
- **Not a CRM, POS, EMR, or payment system.** It routes to those
  specialist rails through doors and MCP tools; it never becomes them.
- **Not a scrape dump.** Raw scraped text is input. The CARD is the
  merged, deduped, conflict-checked, coverage-scored, owner-confirmable
  output — gather-before-card, always.
- **Not a surveillance product.** Exposure monitoring (Chapter 14) is
  owner-authorized, appendix-only, and defensive. The CARD never
  enriches itself from leaked or dark-web data.

### 3.4 Identity model

- `card_id` is stable for the entity; `version` increments per
  mutation; `record_hash` identifies exact content; `content_hash`
  (field, value, status, source_kind) is the stable change signal —
  re-fetching identical content changes `record_hash` (timestamps) but
  not `content_hash`. **PROVEN** in re-extraction: zero content diff on
  two live sites, hash churn explained and handled.
- A specialist agent identity (SID-style: one specialist per use case,
  no personality swapping) may be minted *from* a confirmed CARD. The
  SID is a separate layer; the CARD itself stays agent-free.
- Franchise/parent identity flows down as locked genes (Chapter 11.6);
  location identity overrides local facts, never locked brand genes
  without corporate confirm.

---

## Chapter 4 — Anatomy of a CARD

### 4.1 Files

| Artifact | Role |
|---|---|
| `CARD.md` | Human/agent-readable card: frontmatter, acting layer, nulls, conflicts, owner questions, provenance appendix |
| `claims.json` | Machine twin: claims, nulls, conflicts, primary picks, gather gate, coverage, quality, hashes |
| `coverage.json` | Per-layer filled/null/conflict accounting |
| `clock.json` | Onboarding clock: seconds, pages, claims, coverage, nulls |
| `decisions.json` | Optional decision-layer suggestions (mock today) |
| `answers.json` | Owner-confirm answers template → applied, versioned |
| Appendix records | Changelog, negative evidence, exposure alerts, superseded claims |

### 4.2 Frontmatter

`format: business-card/0.1`, `card_id`, `version`, `status`
(`draft | partially-confirmed | owner-confirmed | live`),
`record_hash`, `previous_hash` (v2+), timestamps. Protocol minor
versions may add optional fields; consumers MUST ignore unknown
optional fields and MUST NOT ignore unknown critical semantics.
Breaking changes (hash input, null rules, claim schema) require a
major bump with dual-read validator support during migration.

### 4.3 Claim schema

`{field, value, source_url, sources[], fetched_at, extractor,
extractor_version, evidence, confidence, status, source_kind,
source_rank}` — field is `layer.name`; status ∈ `draft | inferred |
owner-confirmed | superseded | rejected`.

**Source rank:** owner 100 > schema.org 40 > visible text 30 > meta 20
> social 10 > inferred 5 > dark-web exposure 1 (appendix-only, MUST NOT
be a claim).

### 4.4 The 15 layers (34 core fields)

identity · brand · voice · visual · sonic · offers · services · people
· policies · competitors · personas · swot · proof · doors · taxonomy.

- **Critical fields** (null/conflict blocks acting): `identity.name`,
  `identity.phone`, `identity.email`, `identity.address`,
  `identity.hours`, `offers.items`, `policies.allergen`,
  `doors.booking`, `doors.ordering`.
- Coverage is reported per layer as filled/null/conflict. Coverage is
  fields filled of 34 expected — **not correctness**. Owner confirm is
  the truth gate.
- Enrichment breadth (24 tracked fields: OG/Twitter, favicon, manifest,
  hreflang, image alt, accessibility signals, social profile metadata,
  review/award schema, PDFs, llms.txt, robots/sitemap metadata) is
  reported separately so core coverage stays comparable across
  versions. **PROVEN** v0.8.0.

### 4.5 Brand DNA inside the CARD

The DNA layers — tagline, mission, values, messages, personas,
competitors, SWOT, tone/voice, visual palette/logo, sonic identity —
are what make the QR landing, avatar, social drafts, and agent voice
sound and look like *this* entity instead of a template. Rules:

- Palette/logo claims come from evidence (theme-color, CSS hex
  candidates, logo candidates, manifest theme). No evidence → neutral
  fallback, labeled as fallback, never invented brand colors.
- Voice/tone and personas are semantic claims: evidence-span-or-null.
- Sonic identity is staged → ready → retired; only `ready` voice assets
  may speak for the CARD.
- Competitor claims are inferred at low confidence unless owner-stated;
  they inform positioning, never public disparagement.
- The QR landing page is grounded in extracted DNA — palette, logo,
  doors, contact, hours, offers — with nulls omitted and AI-draft
  disclosure plus CARD hash in the footer. **PROVEN** as generated
  static assets; hosting/deployment is **GATED**.

### 4.6 Doors

Doors are the CARD's action surface: talk, chat, call, text, email,
order, book, menu, website, socials, use-my-agent, maintenance,
escalate-to-human. A door exists only if evidence or owner confirm
supports it. A missing door is a null, shown honestly (disabled with
reason in renderings), never a fake button. External ordering/booking
platform links are captured as doors at lower confidence.

---

## Chapter 5 — Extraction — the first scrape

The first scrape is where the moat is built or lost. Doctrine:
**gather everything first, from every legitimate source, see the
conflicts, and only then create the CARD.** Never one scrape, never
one page, never a partner's onboarding form as the truth.

### 5.1 Gather-before-card pipeline (**PROVEN**, extractor v0.2–v0.9)

1. **Robots first.** Fetch and honor robots.txt for the seed and every
   URL; honor crawl-delay (up to 30s); identifiable user-agent; 2 MB
   body cap; no bypass, CAPTCHA, login, or cart paths.
2. **Discover.** Sitemaps from robots.txt, `/sitemap.xml`,
   `/sitemap_index.xml` (nested indexes followed, capped; off-host
   sitemaps skipped for SSRF/policy safety). Seed canonical-host
   migration is adopted and the new host's robots re-read.
3. **Crawl.** Polite same-host internal-link BFS, keyword-priority
   (menu/order/about/contact/booking…), defaults max 12 pages, depth 2,
   knobs clamped (pages 1–50, depth 0–4, delay 0–5s).
4. **Parse deterministically per page.** Title/meta/OG/theme-color,
   canonical, lang/hreflang, headings, JSON-LD schema.org (only
   organization-like nodes may claim identity — WebPage/Person/Place
   name pollution is a fixed, tested bug), MenuItem/Product → offers
   with prices, social + ordering/booking/menu doors, CSS palette
   candidates, logo/favicon/manifest, published phone/email, image
   alt, accessibility signals, review/award/slogan/founded/areaServed/
   payment/contactPoint schema, same-site PDFs (≤3, text layer +
   menu-line offers), llms.txt, robots/sitemap metadata.
5. **Merge + dedupe.** Same field + normalized value (phone digits,
   email case, URL host/path, offer name+price) collapses to one claim
   keeping the highest-ranked source and accumulating every source URL.
6. **Conflicts + primary picks.** Singleton conflicts surfaced;
   multi-value fields (phone/email/address) get scored primary picks
   (source rank + confidence + source count) with alternates retained
   — differing values that may all be true are picks, not conflicts.
7. **Semantic layer.** Evidence-weighted taxonomy; voice, personas,
   SWOT strengths, services, competitors, people — evidence-span-or-
   null. Taxonomy scoring: schema `@type` 100 · name 45 · title/OG/
   description 32/26 (cap 80) · headings 22/12/6 (cap 50) · body 2–3
   (cap 12); weak keywords ¼; below 25 → null + owner question; close
   calls (margin <15%) flagged `needs_owner_confirm` with runner-up.
   **PROVEN:** benchmark taxonomy accuracy 2/6 → 6/6 on identical
   claims after replacing first-keyword-wins.
8. **Gate, then emit.** The CARD is emitted only after the crawl queue
   is exhausted or the cap is reached. The gather gate records pages,
   sitemap URLs, links discovered, raw→merged claims, coverage %,
   conflicts, critical nulls, and warnings.

### 5.2 Source doctrine

- **Own extraction is the pipeline.** Pomelli-style DNA tools are an
  optional seed source of draft claims, never a dependency. A seed
  claim enters at draft status with provenance like any other.
- **Social profiles are metadata only.** Platform/handle/URL from links
  and sameAs; profiles are never scraped. Share/intent URLs excluded.
- **Reviews:** rating/date schema only; author/body not copied.
  Vendor-published ratings/awards are labeled vendor-published.
- **PDFs:** stdlib text-layer extraction; scanned/no-text PDFs stay
  null. OCR is an interface stub (**MOCK**), PaddleOCR/Tesseract-class
  tooling later behind the same gate.
- **JS-heavy sites:** detection (SPA mount/framework markers, script
  count, visible-text ratio, noscript) is **PROVEN**; rendering is an
  adapter interface with a mock (**MOCK**) — Playwright-class rendering
  only when JS-heavy, only when authorized/installed, never to bypass.
- **LLM semantic extraction:** interface + mock behind the
  evidence-span-verbatim gate (**MOCK**; fabricated span rejected in
  tests). A real model swaps in behind the same gate; the gate, not
  the model, is the guarantee.
- **Open-source stack direction** (spec: `dna-extraction-pipeline-oss-
  2026-12-25.md`): Scrapy, Playwright, Crawl4AI (attribution policy),
  Trafilatura/Readability, Docling/Tika, PaddleOCR/Tesseract,
  Instructor+Pydantic evidence-or-null, Sentence Transformers/BGE-M3,
  Splink at scale. License discipline: AGPL/GPL components isolated or
  hosted-fallback only; Google Places/GBP data restrictions, OSM ODbL,
  and site ToS respected. The current extractor is stdlib-only Python
  by design — zero dependency risk while the protocol hardens.

### 5.3 Benchmark truth (2026-12-25, extractor 0.8.0, 12pp/depth-2)

| vertical | site | pages | claims raw→merged | coverage | taxonomy | quality | conflicts | crit. nulls | sec |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| travel | Collette | 12 | 897→329 | 61.8% | travel/agency* | 78.0 B | 2 | 4 | 35.7 |
| restaurant | Mario's Pizza Orlando | 12 | 775→456 | 73.5% | food/restaurant/pizza | 86.3 A | 0 | 2 | 18.6 |
| beauty | Maracana Barbers | 10 | 319→198 | 61.8% | beauty/barber | 80.6 B | 0 | 4 | 15.1 |
| museum | Orlando Museum of Art | 12 | 654→254 | 61.8% | culture/museum | 80.9 B | 0 | 4 | 28.9 |
| real estate | KN Premier Realty | 11 | 697→374 | 41.2% | real-estate/brokerage | 69.6 C | 0 | 8 | 23.8 |
| baseline | NostLink | 2 | 52→53 | 44.1% | technology/ai-integration | 69.2 C | 0 | 8 | 9.4 |

\* close call vs travel/tours, correctly owner-confirm flagged.
All six CARDs validate; all six are conformance **L1** (Chapter 15).
Persistent honest nulls: `policies.allergen` null on every site,
`doors.booking` null on 5/6 — exactly the facts an owner or POS must
supply. Onboarding clock samples: Big Apple Pizza 177 claims, 73.5%,
6.67s; NostLink 43 claims, 44.1%, 5.30s (owner-confirm excluded).

### 5.4 Extraction failure doctrine

Record, never force. Redirect errors, robots disallow, JS-only shells,
scanned PDFs, and thin sites produce warnings, nulls with negative
evidence, and owner questions — not workarounds. A CARD that honestly
says "41% coverage, 8 critical nulls, here is what we searched" is a
better partner artifact than a padded 95%.


---

## Chapter 5A — CARD creation paths, including no-footprint genesis

Extraction from a website is one birth path, not the only one. A CARD
can be born from a crawl, a conversation, a shoebox of photos and
menus, a POS export, or almost nothing at all. All paths converge on
the same object: provenance-stamped claims, explicit nulls, disclosed
conflicts, owner-confirm gate. The path changes the evidence; it never
changes the rules.

### 5A.1 Path 1 — Crawl extraction (existing footprint)

The Chapter 5 pipeline: gather-before-card across seed, sitemap,
internal crawl, PDFs, llms.txt, schema, and metadata. Best when a real
website exists. Output is a draft CARD with coverage, quality score,
negative evidence, and a prioritized owner worksheet. **PROVEN.**

### 5A.2 Path 2 — Owner voice/chat interview (no or thin footprint)

When there is no website — a food truck, a new barber, a farm stand, a
robot prototype, a trail association — the owner *is* the source. A
guided voice or chat interview walks the template's critical fields in
plain language: name, what it is, where, hours, phone, offers/prices,
policies, doors, story, voice/tone. Rules:

- Interview answers enter as **owner-stated claims** (source kind:
  owner interview, rank below owner-confirmed, above inferred) with
  transcript span as evidence. They become owner-confirmed only at the
  confirm gate (5A.8), after the owner hears/reads back what was
  captured.
- The interviewer agent MUST NOT fill silence with invention. "I don't
  know yet" produces a null + owner question, exactly like a failed
  scrape. Prices, allergens, hours, and policies are read back
  verbatim for correction.
- Interview length is template-driven: minimum viable CARD first
  (5A.7), enrichment questions after. The owner can stop at any point;
  what exists is a valid draft with honest nulls.
- Voice interview doubles as sonic/voice DNA capture only with explicit
  consent; a voice sample is never silently cloned or retained as a
  voice asset. Status: **PROPOSED** (interview flow designed; worksheet
  + owner-confirm mechanics it feeds are **PROVEN**).

### 5A.3 Path 3 — Uploads: photos, menus, documents, receipts

Owners upload what they have: menu photos/PDFs, storefront and product
photos, price lists, brochures, certificates, receipts, screenshots of
social profiles, robot/machine plates and manuals.

- Documents: text-layer extraction **PROVEN** (stdlib PDF, menu-line
  offers). OCR for photos/scans is an interface stub (**MOCK**) —
  PaddleOCR/Tesseract-class tooling behind the same evidence gate when
  authorized/installed.
- Photos: palette/logo/visual claims from image evidence; alt-text
  style descriptions are inferred claims, labeled as such. People in
  photos are never identified; no facial recognition, ever.
- Receipts: proof-of-purchase/warranty claims for product/receipt
  CARDs; personal data on receipts (names, card fragments) is redacted
  before any claim is stored — category, date, item, merchant only.
- Every upload is a source with provenance (file hash, uploaded-at,
  extractor). Conflicts between upload and crawl are disclosed, never
  auto-resolved (Chapter 6.3).

### 5A.4 Path 4 — POS / CRM / API imports (system of record)

Where a specialist system already holds truth — POS menu/prices/
allergens, booking engine availability, CRM contact doors, fleet/
robot telemetry identity, inventory — import through its API/MCP door
with owner authorization. Imported claims carry source kind
`system-of-record` with the system named; price/allergen truth stays
POS/owner-gated, so a POS import can *resolve* what a scrape must
leave null. Imports are read-scoped grants in the customer's own
account; NostLink never holds the customer's POS credentials in a
shared pool. Status: **MOCK** (fictional ordering eval proves the tool
shape; no live POS/CRM integration claimed).

### 5A.5 Path 5 — Niche template genesis

Start from the macro template + micro overlay (Chapter 13.1): the
template supplies layer structure, critical-field list, default doors,
owner questions, taxonomy branch, and access-layer defaults — never
facts. Template defaults are structure, not claims; a default door
with no evidence stays a null door. Templates make a no-footprint
entity legible to the protocol in minutes and make directory/taxonomy
consistent from birth.

### 5A.6 No-footprint genesis — the full sequence

For an entity with no website, no socials, no listings:

1. **Template pick** (5A.5) → skeleton CARD, all criticals null.
2. **Owner interview** (5A.2) → owner-stated claims + transcript
   evidence; unknowns stay null.
3. **Uploads** (5A.3) → menu/photo/document claims; conflicts vs
   interview disclosed.
4. **System imports** (5A.4) if any exist (even a payment-link or
   booking account counts as a door source).
5. **Minimum viable CARD check** (5A.7) → if met, owner-confirm gate
   (5A.8) → L2; signed door when signing gates clear (L3).
6. **Reverse footprint generation** (5A.9) → website/social/GBP drafts
   generated *from* the confirmed CARD, so the entity's first public
   footprint is born consistent with its identity instead of the CARD
   chasing scattered listings forever.

Genesis principle: **the CARD can be the first footprint.** Extraction
assumes a footprint exists; genesis creates identity first and derives
the footprint from it. Both end at the same conformance ladder.

### 5A.7 Minimum viable CARD (MVC)

The smallest CARD that may act (quote/route) after owner confirm:

- identity.name + taxonomy (what it is) — confirmed;
- at least one working door (phone, order, book, message, or
  use-my-agent) — confirmed and tested;
- hours or an explicit owner-confirmed null ("by appointment");
- offers/services summary or explicit null;
- policies that the niche template marks critical (e.g. allergen for
  food) — supplied or owner-confirmed null with agent refusal behavior;
- access layers declared (public at minimum);
- changelog genesis entry + negative-evidence records for remaining
  nulls.

Below MVC: draft only, agent discloses draft and collects owner
questions instead of acting. MVC is a conformance concept, not a
marketing tier: it maps to L2 with template-critical fields cleared.

### 5A.8 Owner-confirm gates by path

Every path, same gate (Chapter 7): prioritized worksheet → supply /
confirm-null / reject → version bump + hash chain → status. Path-
specific additions: interview claims need read-back confirmation;
upload-derived prices/allergens need explicit owner or POS confirm;
imported system-of-record claims need owner acknowledgment of the
source system. No path — including owner interview — skips the gate:
stating is not confirming until the owner sees the assembled CARD.

### 5A.9 Reverse footprint: generate the footprint from the CARD

From a confirmed CARD, generate drafts — never auto-publish:

- **Website/landing:** static page from DNA palette/logo/doors/offers,
  nulls omitted, AI disclosure + CARD hash footer. **PROVEN** as
  generated assets; hosting **GATED**.
- **Social profiles/posts:** intro, offerings, door, and review-request
  drafts citing evidence fields only; nulls listed, not invented.
  **PROVEN** draft generation (footprint.md/json); posting **GATED**
  on owner review.
- **Google Business Profile / directory packet:** primary contacts,
  doors, socials, taxonomy, nulls/conflicts, owner checklist —
  draft-not-submitted packet **PROVEN**; submission is owner action.
- **Discovery files:** llms.txt / .well-known drafts (Chapter 13.4).

Reverse-footprint rule: generated footprint content may only cite
acting-layer claims. If the CARD doesn't know it, the website doesn't
say it. As the CARD is confirmed and enriched, regeneration keeps every
surface consistent — one identity, many renderings.

---

## Chapter 6 — Claims, evidence, nulls, conflicts, expiry, quality

### 6.1 Evidence graph

Every claim is auditable: value + source URL(s) + fetched-at +
extractor/version + evidence span + confidence + status + source rank.
A partner, owner, or auditor can answer "why does the CARD say this?"
for every field. This graph — not the rendering — is the product.

### 6.2 Nulls and negative evidence

- Critical field with no active claim MUST be listed in `nulls`. No
  silent gaps; the validator rejects them.
- Each null SHOULD carry a **negative-evidence record**:
  `{field, result: "not_found", searched_at, sources_searched[],
  methods[], scope}`. A null with negative evidence is proven-unknown
  within stated scope; without it, it is an unproven gap and blocks
  conformance L3. Negative evidence on a field with an active claim is
  a conformance error. **PROVEN:** all benchmark nulls carry records
  (e.g. NostLink 8/8).
- Null resolution paths, in order: owner supplies → owner confirms
  null (fact genuinely does not exist) → specialist system of record
  (POS menu/allergen, booking engine) → re-extraction finds it. Never:
  model invention.

### 6.3 Conflicts

Singleton fields (name, hours, price_range, theme_color, logo, …) and
same-offer-different-price produce conflicts: all values shown, rank
preference recorded, owner question generated, nothing auto-resolved.
Multi-value contacts use primary picks instead (Chapter 5.1.6).
Multilingual language values are normalized, not conflicts.

### 6.4 Expiry and freshness

Half-lives by field class: hours 7d · menu prices 14d · doors/ratings
30d · phone/email/address 90d · brand/visual 180d · voice/taxonomy/
name 365d. Explicit `expires_at` overrides. Enforcement (**PROVEN**
in CARD-only eval, 114/114): expired critical → refusal + ask-owner/
re-extract; expired non-critical → stale warning; undated critical =
expired. Simulated +90d on a 280-claim restaurant CARD: 57 stale, 38
critical, 6 ask-owner fields, mean freshness 0.61.

### 6.5 CARD quality score

0–100 = completeness 35% + evidence 30% + conflict 15% + freshness
20%, breakdown always exposed, grade A≥85 B≥70 C≥55 D≥40. Emitted in
CARD.md and `claims.json.quality`. It is a **triage signal** for what
the scrape proved — directory ranking input, partner conversation
starter, re-extraction priority — never a truth claim. Weights are
judgment calls, tuned later against owner-confirm outcomes.

### 6.6 CARD-only answering (the grounding contract)

Any agent speaking for a CARD MUST: answer only from acting-layer
claims; refuse critical nulls and stay null; disclose conflicts with
values; refuse expired criticals, stale-warn expired non-criticals;
disclose AI + draft status below L2; refuse unknown fields; never
quote appendix. **PROVEN:** eval over 6 benchmark CARDs, 114/114 cases
(null refusal, conflict disclosure, expiry, disclosure, grounded
present fields, unknown-field refusal).

---

## Chapter 7 — Owner confirmation and the CARD lifecycle

### 7.1 Confirm, don't author

The owner receives a prioritized worksheet, not a blank form: critical
nulls first (phone/hours/allergen/booking class), then conflicts, then
primary picks, then close-call taxonomy. Each item offers supply /
confirm-null / reject. Decision-layer mock prioritization is **MOCK**;
the worksheet and answers template are **PROVEN**.

### 7.2 Apply mechanics (**PROVEN**, `owner_confirm.py`)

`--init-answers` generates the template; `--answers` applies owner
values, confirm-fields, confirm-nulls, and rejects; bumps version;
`previous_hash` = prior `record_hash`; hash-chains canonical active
claims + previous hash; superseded drafts retained in appendix.
Status becomes `owner-confirmed` only when critical nulls and
conflicts clear, else `partially-confirmed`. Owner-confirm QR — owner
scans their own card to confirm in one tap — is **PROPOSED**.

### 7.3 Lifecycle states

`draft (L0/L1) → partially-confirmed → owner-confirmed (L2) → live /
signed-door (L3) → tombstoned | revoked → reinstated`. Changelog is
append-only and hash-chained: `{seq, card_id, type, card_version,
record_hash, reason, actor, at, previous_entry_hash, entry_hash}`;
types `publish|update|tombstone|revocation|reinstate`; tombstone
(closed/moved) and revocation (withdrawn/compromised) REQUIRE a
reason; latest entry decides state; tampering breaks the chain
(tested). One tombstone kills every printed sticker at once.

### 7.4 Mutation discipline

Re-extraction produces a diff (added/removed/changed, severity, nulls
resolved/added, conflict delta) — **PROVEN** with real re-extraction
(zero content diff on two sites) and simulated mutation reports.
Changes to critical fields require owner confirm before acting;
non-critical enrichment may auto-apply as draft claims. Consumers poll
`record_hash`/`content_hash`; printed QRs pin version+hash so staleness
is detectable, never silent.

---

## Chapter 8 — The QR door — signed payloads, surfaces, offline, NFC, wallet

The QR is not a URL sticker. It is a **signed physical-world resolver**:
scan → verify → resolve CARD → agent door, with context.

### 8.1 Signed QR payload (**PROVEN** mock signer; production **GATED**)

```
CARD1.<base64url(canonical JSON)>.<base64url(signature)>
body: {v, proto, card_id, record_hash, resolver, surface,
       card_version, iat, exp, alg, kid}
surface ∈ table|receipt|door|box|wristband|plaque|product|window|card|web|other
resolver MUST be https, no userinfo.
```

Verification checks, each with a distinct error code: signature
(`bad_signature`), known signer (`unknown_signer`), payload expiry
(`payload_expired`), and every expectation — `card_id_mismatch`,
`record_hash_mismatch` (stale print or swapped sticker),
`surface_mismatch`, `resolver_host_not_allowed` — plus changelog state
(`card_tombstoned` / `card_revoked` / `card_not_in_changelog`). A
swapped sticker fails closed: it points at another card, hash,
surface, or host than the one physically expected. This is the
anti-phishing core of the protocol.

**Signing:** production MUST be Ed25519 (public verify; private key in
owner/client Vault; `kid` → public key at resolver
`/.well-known/card-keys.json`). Current HMAC signer is tests/demo only
and MUST NOT print; the Ed25519 interface stub raises rather than
fake-signing. Real Ed25519 + key custody/publication + resolver
hosting + QR rendering are **GATED** on dependency, hosting, and
spending decisions.

### 8.2 Surfaces and context

Same CARD, surface-specific codes: table, receipt, door, box,
wristband, plaque, product, window, card, web. Context scan routing —
surface × hour × audience → job, allowed doors, minute cap — is
**PROVEN** as deterministic routing: table+lunch+tourist →
order-and-story; receipt+regular → review/reorder/warranty;
box+1am+closed → preorder+hours. The job changes; the agent identity
does not. Dynamic visual QR (palette/logo, error-correction budget,
privacy-preserving aggregate scan analytics) is **PROPOSED**.

### 8.3 Offline mini-CARD (**PROVEN**)

`MINI1.<base64url(compact JSON)>` — essentials with no signal:
name/phone/hours/address/email/order/booking/website/theme, 512-byte
budget (QR byte-mode EC-M ≈ version 20), priority field drop, strings
truncate, nulls omitted never invented, `record_hash` prefix anchor.
Benchmark minis: 222–505 bytes, all within budget. On reconnect the
resolver MUST serve the CARD whose hash matches the anchor, else treat
the mini as stale/swapped.

### 8.4 Beyond QR (**PROPOSED** unless noted)

NFC tags, wallet passes, short codes, SMS/missed-call entry, audio
tones, BLE/UWB proximity, AR anchors — all resolve to the same CARD
and signed-door rules. QR is the universal default because every phone
already reads it; the protocol must never depend on one carrier.
Referral-chain QR (who shared, owner-approved reward, no tracking
cookie), proof-of-presence scan (signed place/time for loyalty,
warranty, service visits without app/account), and accessibility modes
(language, large text, voice-first, screen-reader, low-bandwidth text)
are **PROPOSED** protocol extensions, designed in brainstorm
2026-12-25.

### 8.5 The scan experience contract

Scan → landing grounded in CARD DNA (palette/logo/doors) → agent
auto-present (voice/video/chat; mic permission tap, then straight in)
→ agent answers only from CARD → specialist tool completes → agent can
end the session and route to the webpage/door. AI disclosure always.
Real-phone proof standard: the owner's phone scan — connect time,
first audio, mic, greeting-once, noise behavior, reconnect, avatar,
end-call routing — is the bar; synthetic timings do not close it.
Current state: synthetic auto-call and avatar tile proven in prior
work; real-phone retest remains an open gate (Chapter 18).

---

## Chapter 8A — Instance QR — static parent, ephemeral child

Chapter 8's signed door is the **static parent QR**: printed once on
the vending machine, charger bank, scooter, robot, door, or table,
naming the parent CARD and its current hash. This chapter adds the
second half (**PROPOSED**, designed 2026-12-25): the agent **spins up
a fresh child instance QR per transaction, rental, or session** — a
signed, short-lived, one-purpose descendant of the parent CARD that
carries that instance's receipt, unlock, warranty, return, or dispute
state. Static QR answers "what is this thing and who speaks for it?";
instance QR answers "what happened between me and this thing, just
now, and what may I do next?"

### 8A.1 The parent is permanent, the child is ephemeral

- **Parent CARD + static QR** — identity, DNA, doors, policies,
  owner-confirmed claims, hash chain. Printed, stickered, cast into
  the robot's chest. Changes only by owner-confirmed version bump;
  every print verifies against the current hash (Chapter 8.1) or
  fails closed.
- **Child instance + instance QR** — minted at runtime by the agent
  (or the machine's controller) for one instance: one purchase, one
  rental, one charging session, one delivery, one service visit.
  Rendered on the machine's screen, the customer's phone, a printed
  receipt, or spoken/shown by the agent. It is never printed in
  advance and never reused.
- The child is **not a new CARD**. It holds no DNA, no claims about
  the business, and no agent. It is a signed pointer to an instance
  record whose parent is the CARD — dumb like its parent, scoped
  like a ticket.

### 8A.2 What the instance QR carries

```
INST1.<base64url(canonical JSON)>.<base64url(signature)>
body: {v, proto, parent_card_id, parent_record_hash,
       instance_id, instance_hash, kind, surface,
       resolver, iat, exp, nonce, alg, kid,
       grants: [receipt|unlock|return|warranty|dispute|session…]}
kind ∈ purchase|rental|session|delivery|visit|ticket|loan
```

- `parent_record_hash` binds the child to the exact parent CARD
  version that authorized it; if the parent is tombstoned/revoked,
  outstanding children die with it unless a grant explicitly
  survives (warranty, below).
- `instance_hash` anchors the instance record (items, amounts as
  references, timestamps, state) the same way `record_hash`
  anchors a CARD: the QR proves which record, the resolver serves
  it, mismatch fails closed.
- `grants` is the whole point: the QR is a **capability**, not a
  link. It entitles its holder to exactly the named actions on
  exactly this instance — view receipt, unlock this compartment,
  return this charger, dispute this charge — and nothing else.
- Money, card numbers, and personal data are **never in the QR and
  never in the instance record body**. Amounts and payment state
  are references into the payment specialist's system (Chapter
  8A.6); the instance record proves the relationship, the rail
  holds the money.

### 8A.3 Parent–child hash chain

Every instance extends the parent's chain without mutating the
parent CARD:

```
instance_hash = sha256(parent_record_hash ‖ instance_id ‖
                       canonical(instance record) ‖ prev_instance_hash?)
```

- Each child names its parent hash; siblings form an append-only
  instance log under the parent (optionally chained to the previous
  instance for tamper-evidence across the fleet's history).
- State changes inside an instance (paid → dispensed → returned →
  closed) are appended as signed state entries, each hashing the
  prior entry — the same mutation discipline as CARD versions
  (Chapter 7.4), at transaction speed.
- The parent CARD's acting layer is untouched by instances. A
  thousand scooter rentals do not bump the scooter's CARD version;
  they accumulate in its instance appendix, quotable by the agent
  only to the entitled holder ("your rental started at…"), never
  as public claims.

### 8A.4 Expiry, one-time use, anti-replay

Instance QRs are bearer capabilities, so they are built to die:

- **Expiry (`exp`) is mandatory and short.** Unlock/session grants:
  minutes. Receipt/dispute grants: days to weeks, owner-set per
  niche. Warranty grants: the warranty term — the one deliberate
  long-lived child, and it carries read/claim grants only, never
  unlock or payment.
- **One-time grants burn on use.** Unlock, compartment-open,
  charger-release, and ticket-entry nonces are single-use: the
  resolver records the nonce as spent on first redemption; a
  screenshot replayed later gets `nonce_spent`, fail closed.
- **Anti-replay binding.** Redemption SHOULD bind to the redeeming
  session/device where the niche allows (the phone that scanned
  the parent, the account that paid), so a forwarded screenshot is
  worthless outside its session. Where binding is impossible
  (printed receipt), grants are read/dispute-only, never unlock.
- **Revocation is instant and layered.** Kill one instance
  (fraud, lost phone), kill one grant type, or tombstone the
  parent and kill every child — checked at redemption against the
  same changelog discipline as Chapter 8.1, with distinct error
  codes (`instance_expired`, `nonce_spent`, `instance_revoked`,
  `parent_tombstoned`, `grant_not_held`).
- **Rate and velocity caps** per parent and per holder are owner
  policy in the CARD, enforced by the resolver/agent, not by the
  QR: a vending CARD that mints 500 receipt children in a minute
  is under attack or broken, and says so.

### 8A.5 Access layers on an instance

Chapter 9's layers apply per-instance, narrowed by grant:

| Holder | Sees / may do |
|---|---|
| **Public** (no instance QR) | Parent CARD public layer only; that an instance exists is not public |
| **Holder** (instance QR) | Own receipt, status, return/dispute/warranty doors named in grants |
| **Operator** | Fleet instance log, stuck/failed instances, manual close/refund request |
| **Maintenance** | Fault instances for this machine, error state, service history |
| **Owner** | Instance policy: grant types, expiries, caps, dispute rules; revoke |
| **Agent** (customer's own, via MCP) | Same grants, machine-readable; consequential actions still need human approval |

A dispute is a first-class door, not a support ticket: holder scans
instance QR → agent reads parent CARD policy + instance record →
"I was charged but nothing dispensed" → agent checks machine state
via niche tool → refund/credit request routed to the payment rail
with the instance hash as evidence. The agent never invents what
happened; the instance record is its ground truth, exactly as the
CARD is for identity.

### 8A.6 Payment stays on specialist rails

The instance QR **authorizes and evidences**; it never settles.
Payment, deposits, holds, refunds, and chargebacks run on the
customer's/partner's rails — POS, Stripe-class checkout, Lightning/
zaps, wallet connect with capped agent budgets (Chapter 15A.3) —
through the niche MCP tools of Chapter 10.2. Rules:

- Agent quotes from CARD, instance record states what was agreed,
  rail moves money, rail's receipt reference is appended to the
  instance log. Three records, three jobs, hash-linked.
- Pre-authorization (scooter/charger deposit hold) is a rail
  state referenced by the instance, released by return-state
  entry — the QR the rider scans to end the rental is the same
  child that started it, now carrying the return grant.
- Take-and-go vending (no payment at the machine): parent scan
  opens session instance → holder grant identifies the session →
  sensors/POS close the instance with items → rail charges →
  instance QR becomes the receipt/dispute door. The customer
  never paid "at" anything; the instance is the paper trail.
- No instance, no charge: a rail charge with no parent-bound
  instance hash is outside the protocol and the agent must say so.

### 8A.7 Worked niches

- **Vending / micro-market** — static parent on machine; scan →
  agent speaks (stock, allergens from CARD, nulls honest) →
  session child minted → take items → instance closes with items
  + rail charge → child QR on phone = receipt, refund/dispute,
  reorder. Machine fault → maintenance instance to operator layer.
- **Phone-charger rental** — parent on bank; scan → deposit hold
  on rail → unlock grant burns, charger released → child carries
  return grant + timer → return at any bank: scan child, slot
  confirms, hold released, instance closed. Lost charger: expiry
  path charges per CARD policy, dispute door on the same child.
- **Scooter / bike rental** — parent on vehicle; scan → agent
  states price/zone/rules from CARD → rental child (unlock,
  session, return grants) → ride → end-scan locks, rail settles
  time/distance, child becomes receipt + damage-dispute door.
  Helmet/zone violations are instance state entries, not vibes.
- **Delivery robot** — parent on chest (identity, operator,
  safety, handoff — Chapter 12.1); per-delivery child minted for
  the recipient: arrival scan → compartment unlock burns once →
  proof-of-delivery entry closes instance; failed delivery child
  carries reschedule/escalate grants instead.
- **Restaurant table / receipt** — table parent starts order
  session child; receipt child carries review, reorder, warranty
  on catering, dispute — the receipt QR finally does something
  after payment (Chapter 8.2 context routing, now with grants).
- **Service visit / warranty** — appliance parent; technician
  visit child (maintenance layer, checklist, parts); purchase
  child with warranty grant outlives the session, transfers with
  resale by re-issuing the child to the new holder — parent
  unchanged, chain intact.

### 8A.8 What is proven, what is not

**PROVEN** today: signed parent payload + verification error codes,
offline mini-CARD, context routing, trust-passport mock with
expiry/tamper failure (Chapter 11.5) — the child-instance shape is
that passport generalized. **MOCK/PROPOSED**: instance minting,
nonce-spent registry, resolver redemption, rail references, fleet
instance log — designed here, not built. **GATED**: production
Ed25519 + key custody (same gate as Chapter 8.1), resolver hosting,
any payment-rail integration, machine-controller partnerships.
No instance QR may be sold as live until a real machine, a real
rail, and a real phone close one instance end to end.

---

## Chapter 9 — Access layers

One CARD, layered truth. Every layer is a grant, not a hope.

| Layer | Who | Sees / may do | Examples |
|---|---|---|---|
| **Public** | Anyone who scans | Public claims, doors, hours, offers, story, AI/draft disclosure | Trail plaque info, restaurant menu/hours, robot identity + operator contact |
| **Customer** | Identified by consent/session | Their order/booking status, loyalty, warranty, receipt CARD | Order status, return eligibility, ticket minutes |
| **Maintenance** | Credentialed technician | Manuals, parts, service history, safety checklist, error state | Machine lockout/tagout, appliance repair, building shutoffs |
| **Operator** | Staff/operator of the entity | Task queue, status controls within pre-approved bounds, escalation | Delivery robot compartment, farm equipment task, venue capacity |
| **Owner** | CARD owner | Confirm/correct claims, approve rules/caps, view appendix alerts, revoke | Owner worksheet, negotiation caps, exposure questions |
| **Agent** | A person's or partner's agent, via MCP | Machine twin of the layers above, scoped by grant; consequential actions need human approval | Personal agent books; partner agent orders via POS tool |

Rules:

- Layers are enforced by grants/scopes on tools, never by hiding UI.
  A public scan of a building CARD gets visitor info; the maintenance
  scan (credentialed) gets shutoffs and work orders; neither leaks
  into the other.
- Personal/payment/health data does not live in CARD layers at all
  (Chapter 2.12). Customer-layer state (cart, booking, warranty) lives
  in specialist systems; the CARD carries the door and the proof
  reference (e.g. trust passport, Chapter 11.5).
- Agent-layer access is the same CARD through MCP/A2A-style tools:
  resolve, verify hash/conformance, read entitled layer, invoke doors,
  request human approval for payment/booking/irreversible actions.
- Revocation is per-layer and global: revoke a maintenance grant,
  revoke a door, or tombstone the whole CARD (Chapter 7.3).

---

## Chapter 10 — Agent doors and customer niche tools

### 10.1 Doors of communication

Voice (QR/WebRTC agent first; SIP-line agent for telephony/privacy —
same CARD, different runtime), video avatar (same scan), chat, phone,
text, email, and use-my-agent. The agent is grounded only in the CARD
acting layer plus tool results; tools are invoked through grants;
simple reads may be direct, consequential completion goes through the
specialist executor with approval. Front-door models never hold MCP
credentials; a specialist executor holds grants and returns results.

### 10.2 Customer niche MCP tools — the plug-in contract

**Each customer implements their own MCP tools for their niche.** The
CARD declares doors and capabilities; the customer's tools do the work:

- Restaurant: menu truth, cart, quote with rules (minimums, paused
  items, advance order, allergens), secure checkout link, POS ticket,
  order status. (**MOCK PROVEN:** fictional pizzeria eval 12/12 —
  anonymous `cart_id`, paused/off-menu rejection, minimum-order gate,
  payment never in chat, allergen-null refusal, status transitions.
  No live integration claimed.)
- Robot: status, task, stop/help request, operator handoff, delivery
  compartment authorization.
- Building/facility: work-order create, inspection checklist, access
  request, emergency info routing.
- Museum/venue: ticket, route, exhibit unlock, capacity, accessibility
  services.
- Clinic-adjacent (non-PHI only in CARD): directions, hours, intake
  door to the clinic's own system. PHI never enters CARD/OpenBot/
  directory/memory; regulated completion stays with the provider.
- Retail/product: authenticity check, warranty claim, parts, reorder,
  resale transfer.

Tool contract rules: typed inputs/outputs; anonymous session ids where
possible; rules enforced deterministically (caps, minimums, paused
states) — a model may propose, code disposes; payment/booking on
specialist rails; every tool result that changes CARD-visible state
emits a diff/changelog event; tools declare which access layer they
serve (Chapter 9).

### 10.3 Inter-agent negotiation

Customer agent ↔ CARD agent ↔ partner tools, under owner pre-approved
rules (categories, discount cap, referral range) checked
deterministically. **MOCK PROVEN:** $120 bundle at 10% off + 8%
referral → customer $108, referral $8.64, seller $99.36; 25% discount
blocked; `executed: false` always — settlement stays specialist.
Human approves payment; agents do the talking.

### 10.4 Avatar and voice identity

Avatar/voice are optional CARD slots, grounded in DNA layers
(visual/sonic/voice). Standard tier: open talking-avatar class
renderer; premium avatar providers are backups, not dependencies.
AI disclosure is mandatory; a placeholder tile is labeled, never
passed off as photoreal. Voice identity must not swap personalities
per surface — context changes the job, not the identity.

---

## Chapter 11 — The living CARD

One layer, six faces — all **PROVEN** local/mock (`living.py`, demo
`demo/living/`); live settlement/keys remain gated.

1. **Freshness decay.** Per-claim half-lives (Chapter 6.4); stale
   critical → ask owner before quoting; stale non-critical → quote
   with warning. MCP tool `freshness`. Runtime enforcement is protocol
   (Chapter 6.6), not a suggestion.
2. **Diff / mutation.** Added/removed/changed with severity, nulls
   resolved/added, conflict delta → JSON + markdown mutation report.
   Real re-extraction diff proven; demo mutation snapshot labeled
   simulated.
3. **Inter-CARD negotiation.** Owner pre-approved rules, deterministic
   bundle/referral math, out-of-rules blocked never bent,
   `executed: false` (Chapter 10.3).
4. **Context scan.** Surface × hour × audience → job/doors/minute cap
   (Chapter 8.2). MCP tool `context_route`.
5. **Trust passport.** Signed instance proving visit/purchase/warranty
   with ticket-minute balance and consume; tamper/expiry verification.
   **MOCK** (demo HMAC key; no real keys/payment). Production needs
   real signing + custody (Chapter 8.1 gates).
6. **Franchise inheritance.** Parent genes (brand/visual/voice/sonic/
   taxonomy/personas + locked fields) flow down; location facts
   override; locked-gene local overrides blocked pending corporate
   confirm; one-confirm propagation list.

Plus, **PROPOSED**: CARD subscription (follow an entity's changes —
menu, hours, offers — without a social algorithm), competitor/partner
correction challenge (submit evidence, owner adjudicates), public
changelog feed per CARD, and claim-level expiry notices to owners
before facts go stale.

---

## Chapter 12 — Niches — anything with a surface

The protocol is entity-general. A niche is a template (Chapter 13) +
taxonomy branch + door set + customer MCP tools. Brainstormed and
locked as direction 2026-12-25; build order is gated by Chapter 18.

### 12.1 Robotics — the wedge niche

Every robot needs identity, operator contact, safety state, task,
maintenance, and human handoff. A QR CARD is the cheapest universal
interface humans and agents both read.

- **Robot chest QR:** scan to talk to robot/operator; identity, owner,
  task, battery, safety zone; request stop/help; human handoff.
- **Delivery robot:** recipient proof-of-delivery, compartment
  authorization, failed-delivery agent.
- **Warehouse robot/shelf/bin:** inventory, pick task, maintenance
  history, error explanation.
- **Hospital robot (non-PHI):** directions, supply delivery, cleaning
  status, staff escalation.
- **Farm robot/equipment:** field/crop CARD, soil, task, yield,
  maintenance.
- **Drone / landing pad:** identity, permission, noise complaint,
  operator contact.
- **Industrial machine:** lockout/tagout, manual, parts, service
  history, safety checklist before start (maintenance layer).
- **Home robot/appliance:** setup, troubleshooting, warranty,
  consumables reorder.
- **Robotaxi / EV charger:** vehicle identity, cleanliness, lost item,
  charge session, support.
- **Construction robot/site zone:** permits, hazards, blueprint
  version, inspection.

### 12.2 Places and infrastructure

Restaurant table/door/receipt; trail/park/museum/zoo plaque (story,
language, accessibility, ticket); building/home (guest info public,
shutoffs/maintenance credentialed); transit stop (departures,
accessibility, report issue); parking/EV charging; public works
(hydrant, utility pole — inspection history worker-layer); disaster
shelter/resource point (capacity, supplies, directions, languages);
hotel/venue; real-estate listing/yard sign; memorial (consent-gated
family story).

### 12.3 Objects and products

Toy/product avatar + instructions + warranty + authenticity + resale
transfer; appliance/electronics serial, manual, parts, repair dispatch;
food package origin, allergens, recall check, recipe, reorder;
medicine package authenticity/instructions/refill door (never patient
data); luxury provenance/repair/resale; rental equipment condition,
deposit, return, damage claim; receipt CARD (purchase proof, warranty,
return, resale transfer).

### 12.4 People, animals, events

Creator/person public CARD (fan credits, booking, boundaries; private
layer owner-gated); pet tag (owner contact, vet, vaccine, lost mode;
location only owner-enabled); livestock (health, lineage, feed, sale
transfer); conference badge (networking consent, session credits, lead
exchange); athlete/team (stats, tickets, merch, sponsor); convention/
festival wristband; classroom; scavenger/escape/city game (signed QR
anti-cheat, clue/avatar/badge — legal review before any prize/token
mechanics).

### 12.5 Business verticals (template priority)

Travel (first niche), restaurant/food, beauty/wellness, museum/
culture, real estate, retail, home services, auto, health-adjacent
non-HIPAA, education, entertainment, gym, hotel/lodging, pets,
creator, local services, events. Vertical = macro template + micro
overlays (e.g. travel → flights/hotels/tours; food → pizza/barber-
adjacent services), canonical DNA extraction underneath all of them.

---

## Chapter 13 — Templates, taxonomy, directory, discovery

### 13.1 Templates

Standard CARD core for every entity; macro-niche templates add layers,
critical fields, doors, and owner questions; micro overlays refine
(pizza, barber, museum exhibit, robot delivery). Customization happens
*after* canonical DNA gathering, never instead of it. Person/toy/
museum templates carry their special gates (privacy/AI disclosure/fan
credits; parent gate; history/spatial media with citations). Template
library status: designed/drafted in prior work, survival of some
drafts unverified — treat as **PROPOSED** until re-verified in-repo.

### 13.2 Taxonomy

Evidence-weighted classification (Chapter 5.1.7) with score, margin,
runner-up, and `serves` for technology entities. Directory queries
match taxonomy + serves. Close calls require owner confirm; below
threshold stays null. Taxonomy is a claim like any other — provenance,
confidence, expiry — not a hidden label.

### 13.3 Directory

Public read-only directory + submit-for-review; draft submissions are
untrusted, reviewer approval is separate, publication is never
automatic. Agent query surface (**MOCK PROVEN** mechanics): category,
location, capability, door, offers, open-now, CARD hash/status,
conformance level. Honest state: directory/submit pages verified live
on interim DuckDNS hosts 2026-12-25; canonical domain/host unresolved
(domain parked), approved-listing flow unproven, machine discovery
absent on the live pages — directory go-live is **GATED** on the
canonical-host decision. Taxonomy quality gate: the 4/6 misclassification
failure was found by the directory mock and fixed (6/6); directory
trust requires keeping that bar.

### 13.4 Discovery drafts (**PROVEN** generated, unpublished)

Per CARD: `llms.txt`, `robots.txt`, `sitemap.xml`,
`.well-known/card.json`, `.well-known/agent-card.json` — generated
from claims only, nulls omitted/listed unknown, record hash included,
marked DRAFT. Publishing them is **GATED** (hosting/owner word).

---

## Chapter 14 — Security, privacy, anti-phishing, exposure appendix

### 14.1 Extraction security (**PROVEN**, SECURITY-AUDIT 2026-12-25)

SSRF/scheme guard: http(s) only, no userinfo, host must resolve only to
public addresses (loopback/private/link-local/metadata/CGNAT denied,
mixed answers denied), every redirect hop re-validated; off-host
sitemaps skipped; knob clamps; MCP path confinement to workspace with
host-segment sanitization; landing href scheme filtering
(`javascript:`/`data:` never render) + CSS hex validation; JSON-LD
depth cap. Residuals documented, not hidden: DNS-rebinding TOCTOU
(per-hop re-check mitigation; hosted deployment should egress-filter),
robots-unreachable fail-open convention to revisit before hosted
crawling, fake-IP `198.18/15` allowance with `DNA_STRICT_GLOBAL=1`
strict mode for hosted/multi-tenant.

### 14.2 Anti-phishing / anti-sticker-swap

Signed QR payload verification (Chapter 8.1) is the core: card, hash,
surface, resolver host, expiry, signer, and changelog state each fail
closed with distinct codes. Supporting rules: resolver MUST be https
with no userinfo; public keys published at
`/.well-known/card-keys.json` (production, **GATED**); HMAC mock
signatures MUST NOT print; tombstone/revocation kills all prints at
once; offline mini-CARD hash anchor must match on reconnect. A CARD
agent that cannot verify its door must say so, not improvise trust.

### 14.3 Privacy

- Acting layer: public entity facts only. No PHI, customer data,
  payment data, credentials, or personal data — in any layer, ever.
- People claims: published-role business contacts only; no
  identification of people in photos; person CARDs are consent-gated
  with private layers owner-controlled.
- Scan analytics: aggregate and privacy-preserving by design
  (**PROPOSED**); no tracking cookies in referral chains.
- Secrets: keys live in Vault/client instance, never in CARD, chat,
  logs, or repo. Signing keys, provider keys, and POS grants are
  client-owned (Chapter 2.10).

### 14.4 Exposure appendix — LifeLock-style, appendix-only (**MOCK**)

Owner-authorized breach/impersonation alerts about the owner's own
brand/domain/business email — and nothing else. Not CARD enrichment,
not competitor intelligence, not lead generation.

- Authorization gate in code: named assets, fixed defensive purpose,
  expiry required; out-of-scope/expired/wrong-purpose queries refused,
  mock included. No competitor/customer/employee monitoring.
- Findings land in `appendix.darkweb_exposure`, `acting/quotable:
  false`, source rank 1 (lowest); attaching never changes claims or
  hashes; validator rejects exposure material as an acting claim;
  alerts never resolve nulls/conflicts or fill coverage.
- No leaked credential values (records carrying secret fields dropped
  whole, values unread), no personal data (redaction; SSN-like or
  `.onion` content drops the finding; queried email stored as hash +
  domain), prohibited categories dropped unexamined by allowlist,
  drops logged as reason + count only.
- Each alert becomes a severity-ordered owner question with a
  defensive playbook: rotate passwords, enforce MFA/passkeys, check
  DMARC/SPF/DKIM and lookalikes, registrar/platform takedown, warn
  customers on owned channels. Never instruct access to, purchase
  from, or contact with a dark-web source.
- Oniux clarification, locked: it routes application traffic through
  Tor namespaces (transport/isolation, Rust). It is not a scraper, not
  a data source, not a dependency. There is no Tor/onion path in this
  design.
- Provider plan (**PROPOSED**, no signup/spending/key): rent a licensed
  breach-corpus rail the way LifeLock-style services do. Have I Been
  Pwned Core (own domain) from $4.39/mo billed annually; Pro
  (customer/third-party domains) $379/mo — figures 2026-12-25, verify
  before quoting. Model: **client funds own Core** subscription + key
  in own instance/Vault; domain-ownership verification is the consent
  proof; NostLink wires alerts → appendix → owner question → playbook
  → resolution log → weekly summary line. Pwned Passwords k-anonymity
  check (SHA-1 locally, first 5 hex chars only, count-only result) is
  design-only. Live wiring **GATED**: owner word + client subscription
  + terms/legal review.

---

## Chapter 15 — Conformance, validator, SDK, MCP, decision layer

### 15.1 Conformance levels (**PROVEN** assessment + fixtures)

| Level | Name | Requirements |
|---|---|---|
| L0 | draft | Claims + explicit nulls + well-formed `record_hash`. Untrusted; disclose draft. |
| L1 | validated | L0 + validator passes: schema, hash recomputation, null rules, source-rank table, no appendix in acting layer. |
| L2 | owner-confirmed | L1 + status owner-confirmed/live, zero critical nulls, zero conflicts, hash chain intact. Only L2+ may act without draft disclosure. |
| L3 | signed-door | L2 + signed QR verifies against this exact CARD + changelog active + negative evidence for every null. |
| L4 | anchored (**PROPOSED**) | L3 + Sui Move object anchors card_id/record_hash/Walrus blob/owner/transfer rules + Seal private layers + Nostr pointer event (Chapter 15A). High-value identity only; never required to scan and speak. |

Benchmark CARDs today: all **L1** — validated drafts; L2 waits on
owner-confirm, which is the correct gate. `assess_conformance()`
returns highest level + blockers for the next.

### 15.2 Validator and conformance suite (**PROVEN**)

Validator checks frontmatter schema, hash recomputation (v1 and
owner-confirm chain), claim schema/source ranks, null rules,
owner-confirmed consistency, coverage totals; CLI exits nonzero on
invalid. Conformance fixtures: 2 valid (L1 draft, L2 owner-confirmed),
6 invalid (hash mismatch, null-with-claim, silent gap, dark-web acting
claim, confirmed-with-nulls, empty value) — 8/8 pass, plus L3
signed-door end-to-end mock. Partner implementations claim a level by
passing this suite plus the CARD-only eval at that level. Full test
suite at Bible date: **154/154**.

### 15.3 MCP door (**PROVEN** stdio server)

Newline JSON-RPC 2.0, stdlib: tools `extract`, `validate`, `coverage`,
`decide_mock`, `freshness`, `context_route`. Paths confined to
workspace; hard stops return errors an agent cannot talk past. Any MCP
client — partner, customer agent, personal agent — can invoke CARD
capabilities as tools. Public hosted MCP/A2A resolver is **PROPOSED**;
the tool contract is the protocol surface either way.

### 15.4 SDKs and packaging

Python package `nostlink-dna-extractor` (stdlib-only) with console
scripts `dna-extractor`, `dna-card-validate`, `dna-owner-confirm`,
`dna-diff`, `dna-assets`, `dna-mcp`, `dna-quality` — install-proven in
a clean venv (**PROVEN**). TypeScript SDK stub: types for
Claim/ClaimsDocument/Conflict/PrimaryPick/GatherGate/CoverageReport/
CardFrontmatter/Decision/CardDiff/FreshnessReport, `DnaExtractorClient`
MCP surface, runtime guards — runtime-verified against real claims
files; `tsc` build needs TypeScript installed (**PROVEN** stub).
OpenAPI/adapter SDKs for other agent frameworks: **PROPOSED**.

### 15.5 Decision layer — Jev-style (**MOCK**; real model **GATED**)

Typed decisions, not generated text: Choice (option + probabilities +
confidence), Score (ordered levels + weighted value), Noul (yes/no
probability). Uses: conflict adjudication suggestion, claim trust
score, layer/taxonomy classification over the evidence scorer,
owner-question priority, null-vs-inferred gate, specialist routing,
CARD readiness score. Hard guard rules, tested: never overwrites
owner-confirmed; never invents facts or choices outside supplied
candidates; exact phone/email/address/hours/price route to owner
questions deterministically; confidence <0.70 becomes an owner
question; decisions never mutate claims. Reference product: TypeSafe
Jev (early access 2026-09-15; claimed 70–500ms, $0.042/M input tokens,
promo $0.021/M through 2026-12-31 UTC — vendor figures, verify primary
before signup/spending; schema guarantees an allowed option, not
correctness). Real Jev only on owner word, key via Vault, A/B mock vs
real before trusting confidence.

---

## Chapter 15A — Wasm, Move, Nostr, Sui / Seal / Walrus — the anchored layer

**Status of this chapter:** architecture locked as doctrine
2026-12-25; implementation **PROPOSED / GATED** unless a section says
otherwise. Nothing in this chapter is live: no CARD is published to a
relay, stored on Walrus, encrypted with Seal, anchored on Sui, or
validated by a Wasm module today. The chapter exists so the protocol
hardens in the right direction before any of those integrations are
authorized — and so partners hear one consistent stack story:
**CARD schema at the core, Nostr for identity and distribution, Wasm
for portable sandboxed execution, Move on Sui only where ownership
must transfer, Seal for private layers, Walrus for blobs.**

### 15A.1 The CARD is a schema and a protocol — and it stays dumb

The CARD itself is, at bottom, a **schema**: a defined layout —
frontmatter, claim records, layers, doors, nulls, hashes — that says
how identity is written down (Chapter 4). Around that schema sits
the **protocol**: the rules for how a CARD is created, evidenced,
owner-confirmed, versioned, signed at the door, expired, revoked,
and consumed (Chapters 5–15). Schema without protocol is a form
anyone can forge; protocol without schema is a promise nobody can
parse. The moat is both together, plus the extraction pipeline that
fills the schema with evidence.

And the CARD is **dumb, permanently, by design**:

- No agent lives in the CARD. No model, no prompt, no personality.
- No payment credentials, no customer personal data, no secrets.
- No executable code. A CARD never runs; things run *against* it.
- Intelligence lives in sandboxed agent instances with their own
  profiles, goals, preferences, skills, and memory namespaces,
  plugging into the CARD through MCP tools and doors (Chapter 10).
  Swap the agent, the voice, the avatar, the vendor — the CARD, and
  every printed QR, keep working.

Dumb is what makes the CARD portable, auditable, and safe to hand to
anybody's agent. The moment the CARD itself becomes smart, it
becomes a platform lock-in with a QR code glued on.

### 15A.2 Human-readable and agent-readable, same artifact

One artifact, two readers, no translation layer:

- **Humans** read `CARD.md` as a document: headings, plain-language
  claims, owner questions, changelog. An owner can open their own
  CARD in any text editor and see exactly what their agent will say
  — and what it must refuse to say (nulls, conflicts, appendix).
- **Agents** read the same file's frontmatter plus `claims.json`:
  typed fields, source ranks, confidence, evidence spans, hashes,
  doors, grants. Deterministic parsing, no scraping the prose, no
  guessing.

This duality is a conformance property, not a nicety: a CARD whose
human rendering and machine rendering disagree is invalid, because
the owner confirmed what they read and the agent acts on what it
parsed. Renderers (landing page, directory listing, avatar script,
voice prompt) MUST derive from the same claims; the record hash
(Chapter 6) is the anchor both sides check.

### 15A.3 Nostr — identity, signing, and distribution (**PROPOSED**)

Nostr is the natural identity and distribution rail for CARDs
because it is keys and signed events, not accounts on someone's
platform:

- **Owner identity:** the CARD owner's `npub` is the publisher
  identity. Owner-confirm (Chapter 7) becomes a signed statement:
  this key confirmed this `record_hash` at this version.
- **Signed publication:** each CARD version, changelog entry,
  tombstone, and revocation is a signed Nostr event carrying
  `card_id`, `record_hash`, version, and a pointer to the full CARD
  (resolver URL and/or Walrus blob ID, §15A.5). Relays distribute;
  no central directory can delist a CARD, and the directory
  (Chapter 13) becomes an indexer over public events instead of a
  gatekeeper.
- **Discovery:** agents and directories subscribe to CARD events by
  taxonomy, geography, or capability tags. A personal agent can
  verify provenance — who published which hash when — before it
  ever talks to the business agent.
- **Private channels:** encrypted direct messages carry
  owner/customer communication that must not be public (lead
  details, maintenance escalation), keeping personal data out of
  the CARD itself, per Chapter 14.3.
- **Value, optionally:** zaps/tips and payment requests can ride
  the same identity for creators, performers, and tip-jar surfaces.
  Optional, never required to read a CARD.

What Nostr does **not** do: store the CARD body as the system of
record (events point to it), enforce access layers (that is Seal +
grants), or settle ownership transfer (that is Move, §15A.4).
Relays can drop events; the CARD file and its hash remain the truth,
republishable to any relay. Key custody is the hard gate: owner
keys in the owner's signer/Vault, never in the CARD, never printed,
never shared with an agent seat beyond scoped signing grants.

### 15A.4 Sui + Move — anchored ownership, L4 only (**PROPOSED / GATED**)

Sui is **too much for the core protocol** and exactly right for one
job: **ownership that must transfer or be escrowed**. A restaurant
menu, a trail plaque, a barber's hours do not need a chain, a
wallet, or gas. A robot, a warrantied product, a property, a
franchise territory, a transferable ticket/passport does.

The anchored layer adds conformance **L4** (extending Chapter 15.1):

| Level | Name | Requirements |
|---|---|---|
| L4 | anchored | L3 + a Sui Move object anchors `card_id`, current `record_hash`, Walrus blob ID, owner, and transfer/revocation rules; private layers Seal-encrypted (§15A.5); Nostr pointer event published (§15A.3). |

- **Move object:** one object per anchored CARD. Fields: `card_id`,
  `record_hash`, `blob_id` (Walrus), `version`, `owner`, status
  (active / tombstoned / revoked), and capability objects for
  operator/maintenance grants that mirror Chapter 9 access layers.
  Updating the CARD = a transaction that moves the anchor to the
  new hash; the old hash stays in history, matching the hash chain.
- **Transfer:** selling the robot/product/property transfers the
  Move object; the CARD's owner layer, warranty, and service
  history follow the thing, not the seller's account. Resale,
  inheritance, and franchise reassignment become protocol
  operations instead of support tickets.
- **Escrow/settlement:** inter-CARD bundles (Chapter 11) and
  trust-passport minutes can settle against Move objects when —
  and only when — real value moves. Mock settlement stays mock
  until this layer is authorized and audited.
- **What never goes on-chain:** claim bodies, personal data,
  prices that change hourly, anything a customer said. The chain
  anchors hashes and ownership; it is a notary, not a database.

Gates before any L4 work: contract audit, key custody design,
gas/wallet UX that never confronts a walk-up customer, legal review
of transfer/warranty semantics, and explicit spending authorization.
L4 is a premium tier for high-value identity, never a requirement
to scan and speak.

### 15A.5 Walrus blobs and Seal private layers (**PROPOSED / GATED**)

- **Walrus** stores the bytes: CARD versions, evidence bundles,
  media (logo, photos, avatar assets, manuals), each
  content-addressed by blob ID. The Move anchor and the Nostr
  event both point at the blob; any resolver can fetch and verify
  against `record_hash`. If a host or vendor disappears, the CARD
  bytes survive and every printed QR still resolves.
- **Seal** encrypts the private layers: maintenance manuals and
  service history, operator task/status, owner-only fields. Access
  policy is expressed against the Move object / capability grants —
  hold the maintenance capability, decrypt the maintenance layer;
  scan as public, see only the public layer. This is Chapter 9's
  grant-enforced views with cryptographic enforcement instead of
  server trust.
- **Public layer stays public:** identity, hours, doors, offers —
  fetchable and verifiable by anyone, any agent, no key, no wallet,
  no account. Encryption must never become a toll booth on reading
  a business's own front door.

### 15A.6 Wasm — portable validator, resolver, and agent tools (**PROPOSED**)

WebAssembly is how CARD tooling runs **everywhere the CARD is
scanned** without trusting a server or installing an app:

- **Validator as Wasm:** the Chapter 15 validator compiled to a
  Wasm module (Rust core) runs identically in the browser at scan
  time, at the edge in the resolver, on a robot's onboard computer,
  and in a partner's backend. Same bytes, same verdict: schema,
  hash chain, null rules, signature, changelog state — verified
  locally before any agent speaks. Anti-sticker-swap (Chapter 8)
  stops depending on our hosted endpoint being up.
- **Resolver as Wasm:** door resolution — surface + context +
  grant → allowed doors and minute caps (Chapter 11) — as a
  sandboxed module customers can embed in their own stack,
  hot-swappable per niche without forking the protocol.
- **Agent tools as Wasm:** customer niche MCP tools (Chapter 10.2)
  packaged as sandboxed Wasm components: capability-scoped,
  no ambient filesystem/network, deterministic where the tool is
  deterministic. A farm's irrigation tool, a robot's stop/handoff
  tool, a restaurant's allergen check — each runs isolated, each
  declares its grants, none can reach beyond the CARD layer it was
  handed.
- **Polyglot by layer:** Rust for the validator/resolver core
  (safety, determinism), Python for extraction/orchestration,
  TypeScript for scan surfaces and SDKs, Elixir/Erlang for
  fault-tolerant agent swarms, Move for anchored ownership,
  Wasm as the portable component format that carries the safe
  parts into browsers, edge, and robots.

Wasm modules are versioned and hash-pinned like CARDs; a resolver
MUST refuse a module whose hash does not match the published
manifest. Sandboxing is the point: a niche tool is untrusted code
running next to a trusted identity, so it gets capabilities, not
keys.

### 15A.7 The stack, in one breath

> **CARD** (dumb schema + protocol, human- and agent-readable) →
> **Nostr** (owner identity, signed versions/changelog, discovery)
> → **Walrus** (CARD/evidence/media blobs) → **Seal** (private
> layers, grant-decrypted) → **Sui Move** (anchored ownership and
> transfer, L4, high-value only) → **Wasm** (validator/resolver/
> niche tools, sandboxed everywhere) → **MCP doors** (voice, video,
> chat, phone, use-my-agent) → **customer/partner rails** (order,
> book, pay, maintain).

Every layer above the CARD is optional and replaceable; every layer
below the customer rails is identity and proof. That is the
partner pitch in one line: bring your rails, plug into the CARD,
keep your customers — the identity layer is open, dumb, and already
hardened.

---

## Chapter 16 — Pricing and credits — proposals, not locked

**Status warning:** Everything in this chapter is **PROPOSED** unless
explicitly marked locked. Do not quote proposal figures to partners or
clients as offers.

### 16.1 Locked service tiers (context, not CARD protocol pricing)

NostLink service tiers locked 2026-12-22/23: Lean $299/mo, Assistant
$500/mo, Full $1,500/mo; setup $750/$1,000/$1,500; annual prepay waives
setup; founding-five half setup, lifetime grandfathered; AutoPay 5%
discount. Elite $2,500/mo and expanded tier matrix are **PROPOSED**,
pending approval. Standing objection to honor: Lean must expand the
client's digital footprint (posting/ads/website/reviews/QR), not only
supply an agent.

### 16.2 CARD-layer pricing proposals (**PROPOSED**, none locked)

- Low-end QR/CARD base around ~$10/mo + AI credits at roughly 3×
  provider cost, laddering to the service tiers. Variants explored:
  $19 standard / $10 promo first-100; BYO-model $19 vs credits-included
  $29/200; chat $29, voice $99, avatar/booking/CRM $299, managed $500,
  team/full $1,500. Denomination, BYO rules, and whether the ladder
  replaces or supplements service tiers are undecided.
- Agent minutes: subscription-included minutes with rate-limit/anti-
  spam caps; public front door paid by client, customer free within
  caps/pool (illustrative pools Lean 300 / Assistant 1,000 / Full
  3,000 minutes, overage billed); member/ticket minutes via trust
  passport. Who-pays model not locked.
- Own-inference clients point their model at the CARD (BYO) — protocol
  must support it; pricing for it is proposal only.
- Exposure appendix: client funds own provider subscription (Chapter
  14.4); NostLink charges setup + management inside service tiers.
- Partner revenue share: unknown until written terms (Chapter 17);
  no bundle quote before then.

### 16.3 Pricing principles (locked as principles)

Client funds own accounts/stack; NostLink charges setup + management;
no skimping on a paying client (free routes for demos, premium quality
once paid); credits/minutes caps must be honest and visible in the
CARD/session; a CARD must never go dead because a credit pool emptied —
degrade to text/doors, disclose, never silently fail.

---

## Chapter 17 — Partner model

Doctrine: **harden DNA extraction + CARD creation first — that is the
moat and the path — then partner with companies that already have
proven completion rails.** Partner for rails, own identity, never
surrender the CARD. No partner outreach, application, signup, or demo
booking is authorized by this book; drafts are unsent until owner word.

### 17.1 Ranked partner shapes

1. QR/CARD front door feeding partner completion (ordering/POS,
   booking, dispatch).
2. Wholesale/API embed of CARD identity into partner onboarding.
3. MCP bridge: CARD doors ↔ partner tools, both directions.
4. Reseller/referral with lead registration.
5. Co-sell across adjacent verticals (e.g. travel + restaurant).
6. White-label last (weakest identity ownership).

### 17.2 VoiceBit (restaurant ordering) — first partner candidate

Fit: NostLink extracts DNA, grounds CARD, QR scan speaks agent;
VoiceBit-class rails handle menu/ordering/POS/payment/CRM. Copy the
proven tool shape (Chapter 10.2): MCP ask/cart/quote/checkout-link/
status, POS-as-tool grants, payment never in chat, anonymous cart,
menu rules, human transcripts. Public-info dossier on file
(`voicebit-partner-dossier-2026-12-25.md`); partner percentages,
wholesale terms, and trial details are **unverified** — early
$500/location + 10–20% figures must not be quoted. Entry paths ranked:
partner/reseller first, contractor pilot bridge, career only for the
right seat (GTM/CS/AE-class) with NostLink carve-out. Fictional demo +
partner proof packet are built (**MOCK**, unsent). One-restaurant
Central Florida pilot is the ask shape; terms to confirm in writing.

### 17.3 Other partner classes

- **Clinic/health (Deepaarogya-class):** second, sequenced — never
  simultaneous three-way. CARD carries public confirmed facts only;
  PHI never enters CARD/directory/memory; provider owns EMR/booking.
  Pricing/compliance claims verify in writing before any quote.
- **Talking-sign / QR-agent vendors (NetShow/ARAi/DirectMail-class):**
  closest surface competitors; differentiation is open CARD/SID/MCP
  identity, provenance/null/hash, client ownership, multi-vertical —
  rent/partner their rails where proven, keep CARD on top.
- **Avatar/voice providers:** standard open renderer first; commercial
  avatar/TTS as premium backup; aggregator keys evaluated on terms,
  latency, commercial rights before any signup.
- **Robotics/fleet/facility platforms:** CARD as identity/safety/
  handoff layer over their control systems (Chapter 12.1); customer
  implements niche MCP tools.
- **Breach/exposure providers:** Chapter 14.4 model only.

### 17.4 Contract clauses to require

Data/CARD export; no exclusivity; QR never dead on termination
(resolver continuity); revenue-share definition in writing; SLA;
field-of-use limits; lead registration / non-circumvention; no-training
on client CARD/data; change-of-control exit; expansion trigger;
security/compliance evidence (SOC2/PCI/BAA as applicable — verify, do
not assume). Kill criteria: partner demands identity ownership or
exclusivity, onboarding cannot beat the specialist, $500-profit client
gate unreachable, regulated liability (PHI/payment) would land on
NostLink.

---

## Chapter 18 — Roadmap, gates, proven vs proposed

### 18.1 Proven (built + verified, 2026-12-25)

- Multi-source gather-before-card extraction, merge/dedupe, conflicts,
  primary picks, coverage, gather gate; 6-vertical benchmark, all
  CARDs validate, taxonomy 6/6, quality scores 69.2–86.3.
- Semantic evidence-or-null layer; evidence-weighted taxonomy;
  first-scrape enrichment (OG/manifest/PDF/llms.txt/accessibility/
  social metadata); CARD quality score.
- Owner-confirm CLI with version/hash chain; prioritized worksheet.
- Validator; conformance fixtures 8/8; L0–L3 assessment (benchmark
  CARDs L1).
- Signed QR payload + verify error codes (HMAC mock signer); offline
  mini-CARD 222–505 bytes; changelog/tombstone/revocation; negative
  evidence; claim-expiry enforcement; CARD-only eval 114/114.
- Living layer six faces (freshness, diff, inter-CARD mock, context
  routing, trust passport mock, franchise inheritance); real
  re-extraction zero-content-diff + `content_hash`.
- MCP stdio server (6 tools); Python packaging (console scripts);
  TypeScript SDK stub runtime-verified; security audit fixes (SSRF,
  path confinement, href filtering).
- Asset generation: DNA-grounded landing, footprint drafts, directory
  submit packet (all draft/unpublished).
- Discovery drafts (llms.txt/.well-known) generated, unpublished.
- Fictional partner demo eval 12/12; partner proof packet (unsent).
- Test suite: **154/154**.

### 18.2 Mock / interface only

Jev decision layer (mock; real model gated) · JS-render adapter ·
OCR · LLM semantic extractor · VoiceBit MCP bridge (fictional demo) ·
inter-CARD settlement · trust passport keys · dark-web exposure
adapter · HIBP wiring · directory taxonomy query (mechanics proven,
live directory gated) · owner interview genesis flow · POS/CRM import.

### 18.3 Proposed (designed/brainstormed, not built)

Ed25519 production signing + key publication · hosted resolver +
changelog endpoint · QR rendering/printing pipeline · owner-confirm
QR · NFC/wallet/short-code carriers · dynamic visual QR + scan
analytics · referral chain · proof-of-presence · CARD subscription ·
correction challenge · public MCP/A2A resolver + framework SDKs ·
hosted landing/directory go-live · low-end pricing ladder/credits ·
robotics/farm/building niche templates in code · spatial/AR CARD
surfaces · scavenger/game mechanics · Nostr signed CARD publication
+ relay discovery · Walrus blob storage · Seal private layers ·
Sui Move L4 anchored ownership/transfer · Wasm validator/resolver/
niche-tool components (Chapter 15A, all proposed/gated) · instance
QR minting/redemption + nonce registry + rail references
(Chapter 8A).

### 18.4 Gates (each needs its named authorization)

| Gate | Needs |
|---|---|
| Any CARD L1→L2 | Owner confirm (nulls/conflicts cleared) |
| L3 signed door in production | Ed25519 dependency + Vault key custody + resolver hosting + QR rendering |
| Canonical directory/landing | Domain/host decision (parked) + deploy word |
| Real-phone QR proof | Owner phone retest (scan, mic, greeting, noise, reconnect, avatar, end-call) |
| Partner pilot | Owner outreach word + written terms (Chapter 17.4) |
| Real Jev/LLM/Playwright/OCR | Install/key/spending word |
| Exposure monitoring live | Client provider subscription + terms/legal review |
| HubSpot lead loop, payment link | Credentials/portal verification; payment terms decision |
| Pricing ladder lock | Owner pricing decision (Chapter 16) |
| L4 anchored layer (Nostr/Walrus/Seal/Sui Move/Wasm) | Key-custody design + contract audit + legal review + spending/hosting word (Chapter 15A) |

### 18.5 Sequencing doctrine

Extraction proof → owner-confirmed CARD → signed door → one pilot
through partner rails → five clients at $500 profit → then widen
niches (robotics/farm/building templates) and the ecosystem book.
Partner response, pilot approval, client acquisition, and payment
cannot be compressed by agents alone; everything before them can be
done now. Revenue at Bible date: $0; near goal five clients at $500
profit each; longer goal $10,000/month profit. Full loop (real-phone
QR → CARD-only talk → consent → CRM lead → follow-up → weekly summary)
is **not yet proven end to end** — say so until it is.

---

## Chapter 19 — Operating playbooks

### 19.1 Onboard a CARD (any creation path)

1. Pick path (Chapter 5A): crawl / interview / uploads / imports /
   template genesis.
2. Gather before card; emit draft + coverage + quality + gate record.
3. Prioritized owner worksheet; owner confirms/supplies/rejects.
4. Apply answers; version + hash chain; verify conformance level.
5. Generate assets (landing, footprint drafts, directory packet,
   discovery files) from acting claims only; owner reviews before any
   publish/submit.
6. Issue doors: signed QR surfaces (when L3 gates clear), chat/voice/
   phone doors, customer niche MCP tools wired under grants.
7. CARD-only eval + real-phone test before calling it live.
8. Living layer on: freshness checks, diff on re-extraction, weekly
   summary (changes, stale claims, owner questions, exposure alerts).

### 19.2 Partner demo

Fictional or owner-approved CARD only; show extraction clock, evidence
graph, nulls/conflicts honestly, quality score, signed-door verify
(including a deliberate sticker-swap failure), CARD-only refusal on a
null, specialist tool completion mock/live as labeled. Never present
mock as live; never use a real business's CARD in outreach without
its owner's word.

### 19.3 Incident: wrong fact quoted

Freeze the door to draft disclosure → identify claim + provenance →
owner adjudicates → correct via mutation (version/hash chain,
changelog update) → re-run CARD-only eval → notify affected partner/
customer through owned channels. Never silently edit history.

### 19.4 Incident: sticker swap / phishing / compromise

Verify payload (expect card/hash/surface/host mismatch) → revoke door
or CARD with reason → changelog entry kills all prints → reissue
signed payloads with new kid/version → owner + platform/registrar
takedown for impersonation → exposure appendix alert if brand/domain
involved. 

### 19.5 Closure / move / transfer

Tombstone with reason (closed/moved) or transfer with new owner
confirm + inheritance rules; old QRs resolve to honest tombstone/
redirect, never to a stranger's page. Resale/transfer of product
CARDs carries warranty/provenance chain.

### 19.6 Quality bar for every change

Tests pass; validator passes on benchmark CARDs; conformance fixtures
8/8; CARD-only eval green; benchmark deltas explained (code vs page
set); Bible + README + protocol spec updated in the same pass; status
labels honest. Internal reviews are cleared internally; spending,
signups, publishing, and contacting people go to the owner.

---

## Chapter 20 — Glossary and source map

### 20.1 Glossary

- **Acting layer** — claims an agent may quote/act on (vs appendix).
- **Appendix** — non-acting records: superseded claims, changelog,
  negative evidence, exposure alerts.
- **CARD** — versioned, hash-chained identity record (`CARD.md` +
  `claims.json`); holds no agent.
- **Claim** — one provenance-stamped field value with status/rank.
- **Conformance L0–L4** — draft / validated / owner-confirmed /
  signed-door / anchored (Chapters 15.1, 15A.4; L4 proposed).
- **Anchored layer** — optional L4 stack: Nostr signed pointers,
  Walrus blobs, Seal private layers, Sui Move ownership anchor
  (Chapter 15A).
- **Move object** — Sui on-chain anchor for a CARD's identity,
  current hash, blob, owner, and transfer rules; a notary, not a
  database (Chapter 15A.4).
- **Nostr pointer** — signed relay event publishing a CARD version's
  card_id/record_hash/blob for discovery and provenance
  (Chapter 15A.3).
- **Seal layer** — private CARD layer encrypted under grant-based
  access policy (Chapter 15A.5).
- **Walrus blob** — content-addressed storage for CARD versions,
  evidence, and media (Chapter 15A.5).
- **Wasm component** — sandboxed portable module carrying the
  validator, resolver, or a niche MCP tool into browser/edge/robot
  (Chapter 15A.6).
- **Content hash** — stable change signal over (field, value, status,
  source_kind).
- **DNA** — brand/voice/visual/sonic/persona layers extracted or
  confirmed into the CARD.
- **Door** — an action surface declared by the CARD (talk, order,
  book, maintain, escalate…).
- **Gather-before-card** — exhaust sources/conflicts/coverage before
  emitting the CARD.
- **Genesis** — CARD creation without an existing footprint
  (Chapter 5A.6).
- **Minimum viable CARD** — smallest owner-confirmed CARD that may act
  (Chapter 5A.7).
- **Negative evidence** — searched-not-found record proving a null
  within stated scope.
- **Null** — explicit unknown; stays null until owner/system supplies.
- **Owner confirm** — truth gate: supply / confirm-null / reject,
  version + hash chain.
- **Primary pick** — suggested primary among multi-value contacts,
  alternates retained.
- **Quality score** — 0–100 triage signal (completeness/evidence/
  conflict/freshness), not truth.
- **Record hash** — sha256 identity of exact CARD content/version.
- **Resolver** — https endpoint a signed door resolves through;
  serves CARD + changelog + keys.
- **Reverse footprint** — website/social/GBP drafts generated from a
  confirmed CARD (Chapter 5A.9).
- **SID** — specialist agent identity minted from a confirmed CARD;
  separate from the CARD.
- **Signed door** — QR/NFC/wallet payload signed over card_id +
  record_hash + resolver + surface (Chapter 8.1).
- **Tombstone / revocation** — changelog states killing all prints
  honestly (closed/moved vs withdrawn/compromised).
- **Instance QR** — ephemeral signed child of a parent CARD, minted
  per transaction/rental/session; carries grants (receipt, unlock,
  return, warranty, dispute), expiry, one-time nonce (Chapter 8A).
- **Parent CARD** — permanent identity a static QR names; instance
  children bind to its record hash without mutating it (8A.1).
- **Trust passport** — signed proof of visit/purchase/warranty +
  ticket minutes (mock today).

### 20.2 Source map (living documents this Bible consolidates)

Extractor (`~/workspace/dna-extractor/`): `CARD-PROTOCOL.md` (spec),
`README.md` (version history), `BENCHMARK.md`, `CARD-QUALITY-REPORT.md`,
`PROTOCOL-REPORT.md`, `SECURITY-AUDIT.md`, `DARKWEB-EXPOSURE-POLICY.md`,
`PARTNER-PROOF-PACKET.md`, `ONBOARDING-CLOCK.md`, `conformance/`,
`benchmark/`, `demo/`, `meantime/`, `sdk/typescript/`.

Client kit (`~/workspace/your_files/nostlink-client-kit/`):
`dna-extraction-pipeline-oss-2026-12-25.md`,
`voicebit-ecosystem-fit-2026-12-25.md`,
`voicebit-partner-strategy-2026-12-25.md`,
`voicebit-partner-dossier-2026-12-25.md`,
`voicebit-entry-partner-vs-career-2026-12-25.md`,
`three-way-nostlink-voicebit-deepaarogya-2026-12-25.md`,
`partner-and-build-roadmap-2026-12-25.md`, `CARD.md`, `SID.md`.

Memory: `~/memory/2026-12-25.md` (CARD-focus correction 11:31 EST;
CARD Bible direction 11:43 EST; extractor pass records).

### 20.3 Amendment rule

This Bible is amended by dated entries, not silent rewrites, when
protocol semantics, conformance, pricing status, partner status, or
proven/proposed state changes. The whole-company/ecosystem handbook is
a separate later volume; nothing ecosystem-wide belongs in this book
except where it touches the CARD.

*— End of CARD Bible 0.2 —*
