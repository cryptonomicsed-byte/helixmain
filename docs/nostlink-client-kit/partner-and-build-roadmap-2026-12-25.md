# NostLink Partner-and-Build Roadmap — CARD DNA Wedge, Specialists Behind It

Date: 2026-12-25. Status: strategy only. No outreach, signup, spending, partnership, or
application is authorized by this document. Every external step below waits on an explicit
owner word naming that step.

## 0. The answer in one line

Yes: take the CARD DNA concept — extract a company's DNA from what it already has, ground a
hash-chained CARD in it, owner-confirmed — use that as the wedge to partner with the
competitors/specialists who already complete transactions, and keep building NostLink's own
layer at the same time. Rent the rails, own the twist. The twist is identity, grounding,
routing, and portability. The rails are ordering, booking, payment, POS, EMR, and telephony.

This is not "partner instead of build." It is partner *because* building the completion layer
(POS depth, EMR schedules, payment compliance, delivery networks) would take years and is
exactly where funded specialists are already ahead, while the layer NostLink owns — DNA
extraction, CARD, SID, QR avatar front door, directory, MCP routing — is the layer none of
them have and the layer that makes every specialist interchangeable behind one scan.

## 1. The wedge, stated precisely

**What NostLink sells:** scan a QR code (or tap NFC, click a link, ask your own agent) and
instantly speak with an agent grounded in that company's owner-confirmed CARD — identity,
voice, visuals, values, personas, offers, policies, hours, nulls where facts are unknown —
with a live route to complete the transaction through whichever specialist backend that
vertical requires.

**Why DNA extraction is the wedge, not a feature:**

1. **Pre-filled demo before the sale.** Extraction runs on public assets the prospect already
   has — website, Google profile, menus, socials, reviews. The first meeting shows *their*
   agent, not a slide deck. No competitor in the set demos this way; VoiceBit's AI-visibility
   grade is a report, DNA→CARD is the fix, live in the room.
2. **Confirm, don't author.** Onboarding effort collapses from "fill out our forms / train our
   bot" to "confirm or correct what we extracted." Nulls stay null; inferred never overwrites
   owner-confirmed; contradictions open owner questions. That trust story is the product.
3. **One truth, every door.** The same CARD grounds QR avatar, chat, phone, social replies,
   directory listing, print, and any third-party personal agent via MCP/A2A. Specialists each
   ground only their slice (menu, schedule); nobody else grounds identity.
4. **Portability as the close.** Client owns CARD, SID, data, accounts, and stack. If a
   specialist is replaced, the QR, the agent, and the customer relationship survive. That is
   the sentence that beats every closed-platform pitch.
5. **Multi-vertical by construction.** DNA extraction and CARD templates (macro niche + micro
   overlays) work for restaurant, clinic, hotel, museum, real estate, creator, product. Each
   specialist covers one vertical; NostLink covers the map.

**Honest limits of the wedge (say them before a partner does):**

- Extraction is copyable in a quarter. The moat is the confirmed-CARD network, directory,
  installed QR base, eval discipline, and routing layer — not the scrape.
- DNA does not replace operational truth. Menu prices/modifiers/allergens defer to POS sync;
  doctor schedules defer to EMR; room inventory defers to the booking engine. CARD carries
  identity and policy; specialists carry live state.
- Pomelli is a Google Labs dependency with manual steps. Pitch "DNA extraction pipeline,"
  never "we are Pomelli," and ship a fallback extractor (own crawler + LLM structuring) so
  the pipeline survives Pomelli changing or closing.
- Ordering/booking completion is the specialist's. NostLink routes and grounds; it does not
  take payment, hold PHI, or become merchant of record.

## 2. Architecture: one front door, swappable specialists

```
Scan QR / tap NFC / click link / personal agent resolves CARD
        │
        ▼
CARD (hash-verified, owner-confirmed, nulls honest)
        │  grounds
        ▼
SID front-door agent (avatar / chat / phone — Gemini Live QR lane,
Cartesia-class SIP lane, Talking Avatar face, AI-labelled)
        │  intent + grants checked outside the model
        ▼
MCP / A2A routing layer (directory discovery, capability manifest,
secrets broker injects credentials, agent never sees secrets)
        │
        ├── VoiceBit tools ── menu/cart/quote/secure checkout/POS ticket/CRM
        ├── Deepaarogya tools ── clinic schedule/book/reschedule (PHI stays there)
        ├── Travel tools ── booking door / PMS / channel manager (later)
        ├── NetShow / ARAi ── talking-sign / AR avatar surfaces (evaluate, don't depend)
        └── DirectMail ── dynamic QR mail surfaces feeding the same CARD
        │
        ▼
Consent → CRM lead (HubSpot) → follow-up draft → weekly owner summary
```

Rules that never bend:

- CARD holds public, owner-confirmed facts only. No PHI, no payment data, no credentials,
  no personal data beyond the public tier, ever, in CARD, directory, memory, or logs.
- Payment never happens in chat. Secure checkout link / specialist-hosted payment only.
- Consequential actions (book, pay, send, delete) execute through the specialist/executor
  with grant checks and owner-approval gates, never on the voice model's say-so alone.
- Every specialist is replaceable behind the routing layer. Backend-agnostic spec is the
  protection; no partner gets to become the identity layer.

## 3. Partner map: who, what for, in what order

Sequence matters more than selection. One revenue proof first, then widen.

### Phase 1 partner — VoiceBit (restaurants, US) — first, now

- **Why first:** proven completion layer (phone ordering, 30+ POS, Stripe checkout, CRM,
  delivery, live MCP ordering from Claude/ChatGPT), Florida presence already started
  (East Orlando customer, Florida Restaurant Show Orlando Oct 2026), partner program with
  recurring rev share and Technology/Referral/Reseller tracks, expansion hiring that admits
  distribution is their bottleneck. Central Florida operator-led partner is exactly the gap.
- **Model ranked:** (1) QR/CARD front door feeding VoiceBit POS ordering; (2) wholesale/API
  embed; (3) MCP bridge CARD→VoiceBit tools; (4) reseller/referral as fallback; (5) co-sell
  travel+restaurant; (6) white-label last.
- **NostLink brings:** DNA-extracted CARD, QR avatar door, directory, local operator trust,
  footprint expansion (posting/ads/Google/reviews), multi-vertical venues VoiceBit can't
  serve alone (hotel F&B, timeshare guest dining, museum cafe).
- **VoiceBit brings:** menu/POS truth, ordering completion, payment, delivery, repeat-caller CRM.
- **Unknowns until a partner call:** rev-share percentages, wholesale pricing, API/sandbox
  access, lead registration, data export, field-of-use. No bundle quote until written.

### Phase 2 partner — Deepaarogya AI (clinics, India-first) — second, separate vertical

- **Why second, not simultaneous:** clinic booking/EMR is a different buyer, geography, and
  compliance regime. HIPAA-aligned claims are not BAA/compliance proof; PHI boundary must be
  contractual and technical before any joint venue. A three-way launch splits focus and
  revenue three ways on small subscriptions; a sequenced system under one front door does not.
- **Where joint genuinely works:** hospital campus (clinic + cafeteria), medical tourism
  property, wellness resort/spa, senior living, India expansion bundle. One QR, CARD routes
  food intent to VoiceBit-class completion and care intent to Deepaarogya-class booking.
- **NostLink brings:** identity layer, QR/avatar door, travel/medical-tourism funnel, directory.
- **Deepaarogya brings:** EMR schedule truth, OPD booking/reschedule, intake, 22-language voice.
- **Hard gate:** written BAA/HIPAA posture, data residency, export, and PHI-never-in-NostLink
  architecture verified before any US clinic pilot. Until then: discovery only.

### Evaluate, don't depend — NetShow, ARAi, DirectMail

- **NetShow (talking signs):** closest open-ish competitor — QR talking sign, public MCP/A2A,
  bring-own-harness, directory. Treat as (a) benchmark for the agent door, (b) possible
  surface partner where their sign hardware/formats fit, (c) acquisition/competition watch.
  Do not build NostLink's identity layer on their directory; interoperability yes, dependence no.
- **ARAi (QR AR avatar):** lifelike AR avatar in visitor space, early access, no public price.
  Evaluate as premium avatar surface for retail/tourism/events if Talking Avatar ceiling shows.
  No integration until pricing/terms primary-verified.
- **DirectMail.io (dynamic QR mail):** personalized QR/PURL per mail recipient routing to
  landing/video/agent. Partner as a *distribution surface*: mail piece QR resolves to the same
  CARD agent. NostLink supplies the agent; they supply print/mail tracking. Volume pricing is
  demo-gated; verify before quoting any campaign.

### Rails, not partners — Cartesia, Gemini, HubSpot, Stripe, Buffer-class tools

- **Gemini Live:** QR/WebRTC voice lane. Client Google accounts, server-side keys, ephemeral
  browser tokens. Free tier is demo/internal only; paying front doors run paid lanes.
- **Cartesia-class:** SIP/phone lane, managed agent, telephony/privacy handled by provider.
  Verify number ownership and SIP endpoint before relying; promo pricing rechecked Jan 2027.
- **HubSpot:** lead CRM. Resolve portal/scope/pipeline/dedupe/rollback before any TEST lead.
- **Stripe:** payment links/terms. Draft exists; no live link until owner approves terms.
- Rule: rails are rented per client, client-funded, replaceable. NostLink never resells
  inference or minutes at a loss and never shares HQ with clients.

## 4. What NostLink builds itself (the owned layer)

Build only what compounds identity, grounding, routing, and proof:

1. **CARD spec + hash chain.** `business-card-spec` as canonical: frontmatter id/version/
   hash/previous_hash/status, acting layer quotable, appendix not, draft untrusted, null
   stays null, mutations bump version + chain. Standalone `CARD.md` per client, no platform
   dependency, readable by anybody's agent.
2. **DNA extraction pipeline + Pomelli fallback.** Canonical extraction path: sources →
   fields → confidence → nulls → owner-confirm queue → CARD draft → confirmed CARD →
   generated artifacts. Pomelli is one extractor input; own crawler/LLM structuring is the
   fallback and eventually the primary. Sacred Core BrandDNA parity: tagline, mission,
   values, messages, personas, SWOT, competitors (inferred marked, confidence-scored),
   tone, visual/sonic identity.
3. **SID identity layer.** One specialist per use case, no personality swapping; wrapper
   compiles SID into runtime profile (skills/MCP/grants/memory namespace); card spins up
   that agent; grant enforcement outside the model. Mint/anchor/publish only on owner word.
4. **QR avatar front door.** Scan → auto-call agent, Talking Avatar face (MIT, self-hosted,
   AI-labelled, honest fallback), Gemini Live QR lane, end-call routing to page/booking/menu,
   multi-door dispatcher (Talk/Chat live; Call/Text/Email/Use-my-agent as they prove out).
5. **Directory + MCP/A2A routing.** Public read-only directory, submit-for-review, macro/micro
   taxonomy shared with CARD templates, capability manifest, `llms.txt`/schema/`.well-known`
   discovery, MCP server + TypeScript/Python SDK so personal agents can resolve, verify hash,
   read capabilities, and transact only with owner approval.
6. **CARD-only eval harness.** Fixtures + ~45 cases, critical-fail rules, release gates:
   100% nulls/boundaries/disclosure, ≥95% overall. No client agent ships without passing.
7. **Onboarding clock proof.** Timed, published: public assets → CARD draft with nulls →
   owner confirm → QR live → generated assets. Publish the minutes. This is the sales weapon
   and the partner-pitch proof in one artifact.
8. **Provisioning + secrets broker.** Dedicated provisioner SID, Vault write-new/read-metadata
   only, broker injects credentials per call, sticky provider router, append-only audit log
   with no secret values. Client keys only in client instances.
9. **Footprint expansion kit.** Posting/ads/Google/reviews/QR surfaces generated from CARD so
   the $299 Lean tier expands digital footprint, not only supplies an agent.

## 5. What NostLink does not build

- **No POS.** No kitchen tickets, modifiers engine, allergen model, delivery dispatch.
  VoiceBit-class specialists own it; NostLink routes to it.
- **No EMR/EHR.** No schedules, intake, clinical data, PHI storage. Deepaarogya-class
  specialists own it; PHI never enters NostLink systems.
- **No payment processing.** No card handling, no merchant-of-record, no stored credentials.
  Secure checkout links and specialist/Stripe-hosted payment only.
- **No telephony stack.** No PSTN origination, number inventory, or SIP media bridge as a
  product. Cartesia-class managed lanes and Signal House-class numbers, client-funded.
- **No general LLM/agent platform.** OpenBot is the runtime; providers are adapters.
  NostLink builds profiles, grants, routing, and evals on top, not another harness.
- **No hardware.** No signs, kiosks, or printed-QR manufacturing. NetShow/DirectMail-class
  surfaces and print partners supply form factors; CARD supplies identity.
- **No vertical completion layer** in any niche until a specialist gap is proven by revenue,
  not imagined. Travel booking, retail pickup, grocery: route or refer, don't operate.

## 6. 30 / 60 / 90 days

Day counts start on owner go-ahead for Phase 1 partner outreach. Until then, only the
agent-doable build/proof items move; outreach, signups, and spending stay gated.

### Days 0–30 — Proof and first partner door

**Build:**
- Onboarding clock proof end to end on a fictional pizzeria + NostLink client-zero:
  assets → DNA extraction (Pomelli + fallback path both exercised) → CARD draft/nulls →
  confirm → QR avatar live → generated assets, timed and published internally.
- CARD-only eval harness steps 1–2 running against the live QR agent; critical-fail gates on.
- Standalone hash-chained NostLink `CARD.md` canonical in HQ; draft-vs-confirmed conflict
  resolved; QR destination approved and CARD URL updated.
- MCP door v0 spec: resolve CARD, verify hash, capability manifest, ask/cart/quote/
  checkout-link/status tool shapes (backend-agnostic, VoiceBit-shaped first).
- Real-phone QR retest passed by owner (auto-call, mic, greeting, noise, reconnect,
  avatar, end-call routing) — synthetic proof does not close this.
- Consent → HubSpot TEST lead → follow-up draft proven, or exact blocker documented.

**Partner (only on owner word):**
- VoiceBit partner track opened with one-page Central Florida pilot pitch + onboarding-clock
  demo; lead registration before naming prospects; rev-share/wholesale/API/export terms in
  writing before any bundle quote.
- One-restaurant 30-day pilot design agreed (gates/kill criteria in §8), client-funded stack.

**Revenue gate:** pilot signed or partner terms written. $0 → first contracted pilot is the
only number that matters this month.

### Days 31–60 — First clients, second vertical discovery

**Build:**
- Restaurant CARD template + micro overlays production-ready (menu deferral to POS truth,
  allergen policy fields, group order, catering); travel template kept current in parallel.
- Directory: taxonomy live, submit-to-listed proof with a TEST card, machine-readable CARD
  link + schema + `llms.txt` deployed; rebrand off HelixMain.
- SID wrapper proof: SID → compiled profile → pinned skills/tools/memory/CARD hash →
  verification → negative disallowed-tool test.
- Secrets broker pilot with one free scoped MCP key, no exposure, audit log shown.
- Footprint kit v1: CARD-generated posting calendar, Google profile fixes, review ask flow.

**Partner:**
- VoiceBit pilot live in one restaurant; weekly metrics vs gates (§8); second venue from
  pilot proof or partner-referred pipeline.
- Deepaarogya discovery only: written HIPAA/BAA/data-residency/API/export answers; no pilot,
  no PHI, no joint pitch until gates clear.
- NetShow/ARAi/DirectMail: primary-source pricing/terms verification; surface-partner
  conversations only if a client venue needs that form factor.

**Revenue gate:** 2–3 paying clients on locked tiers ($299/$500/$1,500 + setup; founding-five
half setup), each client-funded stack, each on own instance from client one.

### Days 61–90 — Five-client gate and routing layer

**Build:**
- MCP server + SDK published (TypeScript/Python), framework adapters (Muse/OpenBot/Hermes/
  LangChain), personal-agent booking proof with owner-approval gate and negative test.
- Eval harness as release gate for every client agent; onboarding clock re-run and published
  with real client numbers (permissioned).
- Provider router sticky high-TPM with concurrency caps; free lanes demo/internal only;
  paying front doors on paid, client-funded lanes.
- Payment link + simple terms live on owner approval; AutoPay/founding terms enforced as locked.

**Partner:**
- VoiceBit: expand to multi-venue or second geography only on pilot metrics; negotiate
  technology-partner/API depth from proof, field-of-use protections in writing (§7).
- Deepaarogya: first joint-venue concept (hospital campus / wellness / medical tourism) only
  if compliance gates cleared in writing; otherwise stays discovery.
- Career optionality kept warm only if a Florida expansion/onboarding seat appears and clears
  IP carve-out + comp floor in writing; partner track remains primary.

**Revenue gate: 5 clients at $500 profit each ($2,500/month profit)** — the near goal.
Profit means NostLink margin after client-funded stack costs, not gross billings. Longer
goal $10,000/month profit stays the north star; low-end $10/$19/$29 ladder, credit burn,
and minute pools remain unapproved proposals until owner locks them.

## 7. IP and contract protections (every partner, no exceptions)

- **Field-of-use split:** NostLink owns identity/DNA/CARD/SID/QR front door/directory/routing
  across verticals; partner owns completion in its vertical. Expansion into the front-door
  layer triggers renegotiation.
- **Lead registration + non-circumvention:** named prospects registered before disclosure;
  partner cannot take the client direct around NostLink during term + tail.
- **No exclusivity** either direction at pilot stage; vertical/geography exclusivity only
  against proven volume and written consideration.
- **Data ownership + export:** client owns CARD/data/accounts; NostLink and client can export
  everything in open formats at any time; partner data use limited to service delivery,
  no training on client CARD/customer data without written consent.
- **QR never dead:** on termination, QR codes resolve to NostLink-controlled destination;
  partner completion tools may switch off, identity and customer route may not.
- **Rev-share definition:** percentage of what, measured how, paid when, audited how, tail
  duration. Unpublished percentages are unknown, never quoted.
- **Change-of-control exit:** acquisition of partner (or NostLink) opens termination/
  renegotiation without penalty.
- **Compliance boundaries:** PHI, payment data, and credentials never enter NostLink systems;
  partner warrants its compliance posture (BAA/HIPAA, PCI via processor) in writing.
- **IP carve-outs:** CARD spec/protocol open for adoption (QR-agent patent left open by owner
  decision); company pieces proprietary; any employment/contractor work carves NostLink out
  in writing before signature. Agents prepare packets; natural person signs/files.
- **No bundle quote** until wholesale/export/terms are written. Locked NostLink tiers are
  quoted as NostLink's layer; partner layer priced by partner terms only.

## 8. Metrics and kill criteria

**North metrics (weekly, per client and total):**

- Onboarding clock minutes: assets → confirmed CARD → QR live.
- Eval pass rate; critical fails (null invention, boundary, disclosure) = zero tolerance.
- Scan → conversation rate; conversation → completion rate (order/book/lead) by door.
- Completion value routed (orders/bookings/leads) and NostLink profit per client.
- Agent answer grounding rate sampled against CARD; hallucinated-fact incidents.
- Client footprint delta: posts, Google profile completeness, reviews, directory listing.
- Support burden per client per week; provider cost per conversation (client-funded).

**Partner pilot gates (30-day, one restaurant):**

- QR live on table/box/receipt surfaces; scan→conversation and conversation→order measured.
- Zero payment-in-chat, zero CARD null inventions, eval gates green before launch.
- Owner confirms CARD; menu truth verified against POS; weekly summary delivered.
- Kill/pause if: partner terms block export/QR-never-dead, completion rate below agreed
  floor after traffic is proven, support burden exceeds margin, or compliance answers stay
  unwritten. Killing a pilot is success if it kills a bad contract early.

**Roadmap kill criteria:**

- If DNA onboarding clock cannot beat specialist-native onboarding on time-to-live-agent,
  the wedge is wrong; reposition before scaling partner outreach.
- If partners uniformly demand exclusivity/identity ownership, build direct-to-client with
  rails only and revisit partnership from client proof.
- If 5-client $500-profit gate is not reachable on locked tiers with client-funded stacks,
  repackage (Found → Answered → Booked → Reviewed → Reported; Elite proposal) before
  discounting. Never promise unapproved tiers.
- If a vertical requires NostLink to hold PHI, payment data, or merchant liability to
  proceed, that vertical waits for a compliant specialist. No exceptions for revenue.

## 9. Sequence summary

1. **Prove the wedge:** onboarding clock + eval gates + real-phone QR + canonical CARD.
2. **Partner VoiceBit first** (owner word required): pilot one restaurant, terms in writing.
3. **Build routing while piloting:** MCP door, directory discovery, SID wrapper, broker.
4. **Deepaarogya discovery second,** joint venue only after compliance gates clear.
5. **NetShow/ARAi/DirectMail as surfaces,** verified primary, never as identity dependence.
6. **Hit 5 clients × $500 profit** on locked tiers, client-funded stacks, own instances.
7. **Then widen:** SDK/adapters, second geography, low-end ladder only if owner locks it.

Partner with competitors for completion. Build the identity layer nobody else has.
That is the route.
