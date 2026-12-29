# VoiceBit Partner Strategy — NostLink QR/CARD Front Door on a Proven Restaurant Ordering Path
2026-12-25. Strategy only: no outreach, signup, spending, or agreement authorized. Draft outreach at end is UNSENT, owner review required. Vendor claims from fit analysis are secondary; verify primary docs/terms/pricing on partner call before quoting anyone.

Owner direction: VoiceBit is the best partner angle — proven, working restaurant path. NostLink does not rebuild POS ordering. NostLink owns the front door: QR scan → CARD-grounded avatar/chat/phone agent → directory/MCP discovery → order draft → VoiceBit POS ticket + secure checkout → CRM/weekly summary. Rent the rails, own the twist.

## 1. Partner models ranked

### Rank 1 — QR/CARD front door feeding VoiceBit POS ordering (rent rails)
- NostLink sells and runs: CARD.md (owner-confirmed, hash-chained), QR table/box/receipt assets, Gemini Live avatar auto-call, chat, directory listing, MCP door, weekly summary, posting/footprint.
- VoiceBit runs: phone AI, menu/POS sync, order ticket, Stripe secure checkout, delivery dispatch, repeat-caller CRM.
- Why first: keeps client-owns-stack promise (CARD/SID/QR/directory portable, VoiceBit is replaceable tool), fastest proven money loop, no PCI/POS build.
- Needs: API/webhook/sandbox access, wholesale price, export rights, no exclusivity.
- Revenue: NostLink tiers $299/$500/$1,500 + setup, plus VoiceBit margin/rev share if wholesale allows.

### Rank 2 — Wholesale/API embed (NostLink-branded ordering inside CARD agent)
- Same as Rank 1 but deeper: NostLink agent calls VoiceBit tools directly (menu/cart/quote/checkout/status), client sees one NostLink system.
- Why second: best UX, but depends entirely on API quality, rate limits, sandbox, and contract data terms. Earn it after pilot proves Rank 1 handoff.
- Risk: support liability — client calls NostLink when POS ticket fails. Needs SLA + escalation path in contract.

### Rank 3 — MCP bridge: CARD → VoiceBit tools (agent-to-agent)
- Personal agents (Claude/ChatGPT/Muse/OpenBot) resolve CARD in NostLink directory, verify hash, then call VoiceBit MCP ordering tools with SID grant checks.
- Why third: most agent-native, matches CARD/SID/MCP design, directory becomes ordering phone book. But personal-agent ordering volume is early; revenue follows Rank 1/2 installs.
- Build: MCP door spec ask/cart/quote/checkout_link/status, anonymous cart session, payment never in chat.

### Rank 4 — Reseller / referral ($500/location + 10–20% rev share, 1 year, per partnerships page)
- NostLink refers/closes restaurant, VoiceBit contracts and runs everything, NostLink earns $500/location converted + 10–20% revenue share for 1 year.
- Why fourth: zero build, immediate, but weakest ownership — client relationship, data, renewal all inside VoiceBit; rev share ends year 1; conflicts with client-owns promise unless CARD layer stays NostLink-owned on top.
- Use as: fallback if API/wholesale refused; door-opener for pizzeria chains; bundle CARD/QR as paid add-on so NostLink keeps an owned layer.

### Rank 5 — Co-sell travel + restaurant
- NostLink travel clients (hotels, tours, timeshare) bundle VoiceBit-powered dining: hotel concierge QR orders from partner restaurants, guest dining trail, tour-stop lunch pre-order.
- Why fifth: differentiates both — VoiceBit gets hospitality distribution it lacks, NostLink travel-first niche gets a closed transaction. Longer sales cycle, needs Rank 1 pilot proof first.

### Rank 6 — White-label
- VoiceBit ordering rebranded fully as NostLink, or NostLink QR/CARD layer white-labeled into VoiceBit for its restaurant base.
- Why last: highest contract complexity, brand/support confusion, likely requires volume commitment. Revisit only after pilot + multi-location proof. Reverse white-label (our layer inside their base) is more attractive than reskinning theirs.

## 2. Avenues (each a sellable QR surface, same CARD + VoiceBit backend)

1. **Table QR avatar ordering** — table tent QR → avatar greets, menu Q&A from CARD (allergens, specials, story), group order in plain words, quote, secure checkout link or server-confirmed ticket to POS. Dine-in ticket instance: table session, minutes, split lines.
2. **Takeout bag / box QR reorder** — pizza box QR → "same as last time?" repeat order, upsell, loyalty capture with consent. Highest-frequency surface in pizzeria.
3. **Receipt QR review + loyalty** — receipt QR → avatar thanks, review ask, SMS loyalty opt-in, next-visit coupon in CARD. Turns VoiceBit CRM capture into footprint NostLink reports weekly.
4. **Phone overflow / after-hours** — Cartesia SIP door or VoiceBit phone AI answers when staff can't; CARD facts identical across QR/phone/MCP so answers never diverge.
5. **Hotel concierge restaurant ordering** — room QR concierge (travel CARD) recommends partner restaurants from directory, orders via VoiceBit MCP, commission split hotel/restaurant/NostLink. Travel-first niche monetizes dining without owning kitchen.
6. **Timeshare guest dining** — tour/guest QR trail with dining stops, disclosure-clean, pre-order lunch during presentation break. Gamified trail optional; disclosure always, never "free."
7. **Museum / attraction cafe** — exhibit QR guide ends at cafe: menu, pre-order, pickup time. Ticket CARD instance carries cafe credit/minutes.
8. **Ghost kitchen / virtual brands** — no storefront, QR + directory + MCP is the storefront; VoiceBit ordering site + delivery dispatch is backend. Multiple brand CARDs, one kitchen POS.
9. **Pizzeria chains Kissimmee/Orlando** — VoiceBit sweet spot (independent pizzerias, POS depth). NostLink local angle: bilingual EN/ES avatar, tourist-area table/box QR, hotel delivery partnerships. Pilot geography.
10. **Catering / group order QR** — office/event QR → group cart per-person lines, advance-notice rules, quote + deposit checkout link. High ticket, rules enforcement matters.
11. **Menu-board / window QR after close** — closed storefront still takes scheduled orders; paused/minimum/advance rules enforced from CARD + VoiceBit.
12. **Directory ordering** — every restaurant CARD in NostLink directory carries order capability flag; personal agent orders without visiting site. Long-term compounding surface.

## 3. Architecture flow

```
SCAN (table / box / receipt / room / window QR)
  → NostLink caller landing (branded, palette = card)
  → CARD.md resolved (hash verified, owner-confirmed facts only, nulls stay null)
  → SID agent cast (restaurant specialist, grants: read menu, draft cart; no payment)
  → Avatar auto-call (Gemini Live QR door) / chat / phone (Cartesia SIP or VoiceBit phone AI)
  → Menu Q&A grounded in CARD + live menu sync timestamp
  → Cart draft (anonymous cart_id session, group lines, modifiers, allergen check)
  → Quote (minimums, paused flag, advance notice, delivery radius/fees enforced)
  → Owner-approved checkout: secure Stripe link (VoiceBit) — card/address/tip NEVER in chat/voice
  → VoiceBit POS ticket (Toast/Clover/Square/...) + kitchen display
  → Webhook confirm → agent speaks/shows confirmation + order status tool
  → CRM capture with consent (repeat order, allergies, SMS loyalty)
  → HubSpot lead / weekly summary to owner (orders, QR scans, reviews, footprint)
MCP door (parallel): personal agent → directory CARD → same cart/quote/checkout tools, SID grant + owner approval for payment.
```

Grounding rules: CARD is source of truth for identity/story/policies; VoiceBit/POS is source of truth for live menu/price/availability. Conflict = agent says so and asks, never invents price. Price null in CARD + no live menu = no quote, escalate.

## 4. Data ownership / contract clauses to require
- Client owns CARD, SID, QR assets, directory listing, customer list export (CSV/API) at any time, including on termination.
- NostLink owns CARD protocol layer, templates, directory, agent configuration. VoiceBit owns POS ordering platform.
- Menu/CRM/order data export rights + format + timeframe on exit; no hostage data.
- No exclusivity either direction; NostLink may serve travel/other verticals and other ordering backends; VoiceBit may sell direct.
- Customer relationship: who contracts with restaurant, who bills, who supports what, escalation SLA, brand on checkout/receipt.
- Rev share definition: gross vs net, what counts (subscription, per-order, delivery), duration beyond year 1, audit/reporting cadence, clawback on churn.
- Wholesale pricing locked term + increase cap; per-location vs per-order; who absorbs payment processing.
- API access: sandbox, rate limits, webhooks (order confirmed/failed), MCP tool access, uptime SLA, version-change notice.
- Privacy: anonymous cart, PII only at checkout, consent for SMS/loyalty/memory, transcript retention, no training on client data without consent.
- Liability: order errors, allergen answers, payment PCI (VoiceBit/Stripe), delivery incidents. Human oversight responsibility named.
- Termination: notice period, QR codes keep resolving to NostLink landing (never dead QR on printed material), transition assistance.
- Non-circumvention balanced: VoiceBit won't sell CARD/QR layer around NostLink to introduced clients; NostLink won't rebuild POS ordering for introduced restaurants during term.

## 5. Pricing stack
NostLink locked tiers (client-funded stack separate): Lean $299/mo + $750 setup, Assistant $500 + $1,000, Full $1,500 + $1,500. Annual prepay waives setup; founding five half setup; AutoPay −5%.
VoiceBit wholesale: UNKNOWN — demo pricing only, third-party claim ~$1.50/completed order or flat monthly unverified. Do not quote bundle price until wholesale quote.
Bundle shape to test on call:
- Lean QR: CARD + table/box QR + avatar/chat menu Q&A + directory + VoiceBit ordering pass-through. Target: client total under marketplace commission on same orders.
- Assistant: + phone overflow, receipt review/loyalty, posting/footprint, weekly summary.
- Full: + MCP door, hotel/directory ordering, catering/group, multi-location.
- Referral fallback math: $500/location + 10–20% rev share year 1 only — treat as bonus, never core revenue. Five clients at $500 profit remains NostLink tier goal; VoiceBit margin is additive.
- Low-end $10–$19 QR/card ladder still un-locked; restaurant bundle is a reason to lock it only with wholesale numbers in hand.

## 6. Pilot design — 1 restaurant
- Target: independent pizzeria Kissimmee/Orlando, existing POS VoiceBit supports (Toast/Clover/Square), bilingual customer base, owner-operator decision maker. No outreach until owner word + partner terms.
- Scope 30 days: CARD built from menu/site/Pomelli DNA, owner-confirmed; table tent + box QR; avatar/chat menu Q&A + order draft; VoiceBit checkout/POS ticket; receipt review QR; directory listing with order flag; weekly summary.
- Success gates: scan→order completion rate, ticket accuracy vs phone baseline, allergen/price eval pass 100% nulls/boundaries, owner confirms time saved, at least repeat-order capture with consent.
- Kill criteria: POS ticket errors, checkout abandonment worse than phone, wholesale margin negative, data export refused.
- Proof artifacts: real-phone scan video, POS ticket photo, transcript set, eval run, owner quote with permission. No fake social proof.

## 7. Demo script (partner call + restaurant demo)
1. Scan table QR on real phone: avatar auto-calls, greets by restaurant name, AI-labelled.
2. Ask allergen + special: answers from CARD, admits null where unknown.
3. Group order in plain words, modifier change, minimum/pause rule shown.
4. Quote → secure checkout link, pay test mode, POS ticket appears.
5. Receipt QR: review + loyalty opt-in.
6. Directory/MCP: personal agent finds CARD, asks menu, drafts cart, stops at owner-approved checkout.
7. Close: client owns CARD/QR/data, NostLink runs footprint + agent, VoiceBit runs ordering rails, weekly summary proves it.

## 8. Risks / questions for partner call
Risks: demo pricing hides margin; closed CRM/menu export; rev share ends year 1; support liability on POS failures; restaurant-only depth vs travel-first focus; claims (unlimited calls, 1.4s, orders/week) unverified; printed QR lock-in if termination kills resolution.
Questions:
1. Wholesale price per location/order, what's included, processing fees, term + increase cap?
2. API/sandbox/webhook/MCP access for partners — docs, rate limits, SLA?
3. Data export: menu, customers, orders — format, timing, on termination?
4. Who contracts/bills/supports restaurant in each model? Brand on checkout?
5. Rev share base, duration, renewal, reporting/audit?
6. Exclusivity or non-circumvention expectations?
7. POS list verified, onboarding time, menu sync method?
8. Delivery network coverage Kissimmee/Orlando, fees, liability?
9. Transcript/oversight access for NostLink weekly summary?
10. Pilot: one location, success criteria, co-marketing rights, case-study permission?
11. QR resolution on termination — guarantee printed QR never dead-ends?
12. Spanish + allergen handling proof, human escalation path?

## 9. Draft outreach — UNSENT, owner review required
Subject: QR avatar front door for VoiceBit restaurants — pilot proposal

Hi [Name],

I run NostLink. We build owner-confirmed digital business cards (CARD.md) with a QR code that auto-calls a grounded AI avatar — scan a table tent or pizza box, talk to the restaurant's agent, answers only from confirmed facts.

VoiceBit already closes the hard part: phone ordering, POS ticket, secure checkout. We don't want to rebuild that. We want to put our QR/CARD/avatar/directory front door on your ordering rails, starting with one independent pizzeria pilot in Kissimmee/Orlando.

Interested in a 30-minute partner call on wholesale/API terms and a one-location pilot? Happy to demo the scan-to-order flow live.

[Owner name / NostLink]
swibe.techgnosis@gmail.com

---
Short message variant:
Hi [Name] — NostLink here. Our QR code auto-calls an AI avatar grounded in a restaurant's confirmed card; your platform already nails phone/POS/checkout ordering. Partner angle: our front door, your rails, one pizzeria pilot in Kissimmee/Orlando. Open to a 30-min call + live demo?

## Next agent-doable (no outreach)
1. MCP door tool spec: ask/cart/quote/checkout_link/status with CARD hash + SID grants.
2. Restaurant CARD template rules block (minimums/paused/advance/allergen/checkout slot).
3. Pilot one-pager + demo checklist from script above.
4. Partner call prep sheet: questions §8 with answer blanks + margin model skeleton awaiting wholesale.

## 10. Expansion beyond restaurants via MCP swap — likelihood assessment (2026-12-25)

Question: VoiceBit is restaurant-only today, but its ordering runs through MCP. Could it swap in other MCP commerce — airlines, Airbnb, Walmart groceries, any MCP merchant — and become a general payments/booking layer?

Short answer: technically the tool swap is the easy 10%. The business swap is the other 90%, and it does not travel. VoiceBit is likely to expand along the restaurant-adjacent food/local-commerce gradient over 1–3 years; a jump to airlines/Airbnb/general commerce is unlikely without becoming a different company (new supplier contracts, new liability, new support operation, new regulatory posture). The MCP door makes VoiceBit *reachable* by agents; it does not make VoiceBit a merchant for everything agents can reach.

### 10.1 What MCP actually swaps, and what it does not
MCP standardizes tool discovery and invocation: typed inputs/outputs, `tools/list`, `tools/call`. Swapping a menu tool for a flight-search tool is a schema exercise. What MCP does not standardize or transfer:
- **Merchant of record (MoR):** who legally sells, collects tax, issues receipt, owns chargeback. In VoiceBit today the restaurant is seller, VoiceBit is processor/platform (per its terms summary in dossier). For flights/hotels the MoR is airline/hotel/OTA/aggregator with ticketing authority; for Walmart it is Walmart. VoiceBit cannot become MoR by calling a tool.
- **Inventory truth:** menu items are quasi-static and owner-confirmed; flight seats, hotel rooms, grocery shelf stock are real-time, perishable, overbooked, substituted. Stale truth = sold-out promises, mispriced fares, wrong substitutions. Each vertical needs its own truth pipeline (GDS/NDC, channel manager/PMS, retail catalog/fulfillment), none of which is an MCP schema.
- **Payment/KYC/fraud:** restaurant checkout is low-ticket, card-present-adjacent, Stripe Connect, no card storage. Travel is high-ticket, card-not-present, fraud/chargeback heavy, often requires virtual cards, deposits, identity/passenger data, sanctions/age checks. Grocery needs SNAP/EBT rules, alcohol age verification, substitution consent. Each is a new payments compliance program, not a tool.
- **Refunds/cancellations/changes:** a wrong pizza is a remake or $20 refund. A wrong flight is reissue/exchange rules, fare classes, 24-hour rules, involuntary schedule changes, stranded passengers at midnight. Hotel/Airbnb cancellations are policy matrices plus host disputes. Support liability scales with ticket size and irreversibility.
- **Customer support liability:** who answers when it breaks, in what language, at 2 a.m., with what authority to rebook/refund? VoiceBit's support today is restaurant-ops shaped. Travel support is a regulated, staffed operation.
- **Supplier contracts:** POS integrations are partnerships with Toast/Clover/Square et al. Airlines/hotels/Walmart require commercial agreements, accreditation (e.g., ARC/IATA or aggregator sub-agency for air), rate parity, brand approval, take-rate negotiation. No contract, no inventory, regardless of MCP.
- **Take rate / unit economics:** restaurant SaaS + per-order/minute works because it replaces 25–30% marketplace commission. Travel affiliate/commission is thin, delayed, clawed back on cancellation; grocery margins are thin and fulfillment-cost dominated. The money model does not swap with the tool.
- **Brand trust:** a restaurant owner trusts VoiceBit with phone orders. A traveler trusting an unknown brand with a $900 flight + passport data is a different trust sale. Consumer brand is not transferable from B2B restaurant tooling.
- **Regulatory:** seller-of-travel registration in several states, DOT/consumer-protection rules for air, lodging taxes, food-safety/allergen already handled, alcohol/age, privacy for passenger/identity data. Each vertical adds its own regulator.
- **Data:** restaurant CRM/loyalty data is first-party and consented. Travel/grocery data is owned by supplier/platform; VoiceBit would be a processor with limited rights, weakening its data moat.

Evidence pattern in the wider MCP market (Dec 2026 secondary): travel MCPs split into search-only (Booking.com affiliates, Kiwi link-out) vs book/change/cancel/pay (Nuitee, Sabre, BCD, Travel Code) — and the second group are travel-infrastructure companies with supplier contracts first, MCP second. Unofficial browser-automation MCPs exist for Walmart/airlines/grocery, but they are ToS-risky, credential-holding, and not a business VoiceBit could underwrite. MCP follows the commercial rails; it does not create them.

### 10.2 VoiceBit assets: transferable vs restaurant-specific
Transferable (real, but generic):
- Voice agent runtime: call answering, conversation, human handoff, transcripts.
- Cart/quote/secure-checkout-link pattern: payment never in chat, anonymous cart session.
- Stripe Connect onboarding/payout plumbing.
- CRM/SMS/loyalty shell, repeat-customer recognition.
- MCP server pattern: ask/cart/quote/checkout/status tools, rules enforcement.
- Natural-language back office: owner speaks menu/price/promo changes.

Restaurant-specific (the actual moat, does not transfer):
- 30+ POS integrations and kitchen-ticket workflow, minimums/paused/advance-notice rules.
- Menu/modifier/allergen model and restaurant onboarding playbook.
- Delivery driver network relationships and restaurant delivery economics.
- Operator trust, case studies, sales motion into independent restaurants.
- Phone-number/ordering-channel ownership pitch vs marketplaces.

Net: the transferable layer is increasingly commoditized (every voice-AI vendor has it). The non-transferable layer is why VoiceBit wins restaurants. Expansion dilutes the moat unless it stays adjacent to it.

### 10.3 Adjacent verticals ranked (likelihood × fit)
1. **Catering / group / corporate orders** — same merchants, same POS, bigger tickets, advance-notice rules already built. Highest likelihood, near-term. NostLink angle: catering CARD + QR on proposals/offices.
2. **Hotel room service / in-room dining, resort F&B** — restaurant inside a hotel; POS often same systems; QR in room is natural. Likely as channel, not new vertical. NostLink angle: room QR avatar is our door; VoiceBit closes food order.
3. **Convenience / bodega / liquor-adjacent pickup** — local, POS-similar, phone-order behavior similar; alcohol age/KYC is the gate. Medium likelihood.
4. **Grocery / specialty food (butcher, bakery, meal prep, farmers market)** — catalog bigger, substitutions/weight pricing, thinner margin. Medium-low; specialty/preorder fits better than full grocery. Walmart-scale grocery: very low — Walmart is MoR, owns fulfillment, no need for VoiceBit.
5. **Retail pickup (florist, pharmacy-adjacent, pet, hardware)** — possible long-tail local commerce, but each subcategory has its own catalog/POS/support shape. Low-medium, only via partner templates.
6. **Travel (flights, Airbnb/hotels booking, tours)** — lowest fit as MoR/booking engine. Plausible only as referral/affiliate link-out or voice front door to someone else's rails (which is NostLink's travel lane, not VoiceBit's). Direct booking: unlikely without acquisition/partnership with a travel aggregator and a support operation.

### 10.4 Likelihood / timeline scenarios
- **Base case (most likely, 12–36 months):** deepen restaurants (more POS, catering, group, loyalty, MCP ordering), expand geographically (Southeast/Florida already started), add hotel-F&B and convenience as channels. Still recognizably a restaurant company.
- **Adjacent-platform case (possible, 2–4 years, needs funding):** "local commerce voice layer" — catering, convenience, specialty grocery, retail pickup templates on same cart/checkout/CRM. Requires per-vertical catalog/POS work; growth slower than tool-swap story implies.
- **General MCP commerce case (unlikely as organic move):** airlines/Airbnb/Walmart booking under VoiceBit brand. Would require supplier contracts/accreditation, high-ticket payments/fraud program, 24/7 travel support, seller-of-travel compliance, consumer brand spend. More plausible via acquisition by, or merger into, a travel/commerce platform than built by VoiceBit. If it happens, VoiceBit is the voice/MCP layer inside someone else's MoR — which is exactly the partner position NostLink wants with VoiceBit in restaurants.
- **Failure/dilution case:** chasing verticals before restaurant density/support matures; setup/support already scored weak in secondary review. Expansion talk on a partner call should probe support capacity, not just roadmap ambition.

### 10.5 What NostLink CARD multi-vertical + directory adds
- CARD is vertical-agnostic identity/truth layer: DNA extraction, owner-confirmed facts, nulls, hash chain, QR/avatar/chat/phone doors, directory discovery by category/location/capability. A restaurant, hotel, tour operator, museum, or retailer all get the same front door; only the specialist tool behind it changes (VoiceBit ordering, booking link, ticketing, retail checkout).
- Directory/phonebook for agents is the discovery layer MCP merchants lack: an agent finds the CARD, verifies hash, reads capabilities, then calls the right specialist tool. VoiceBit has ordering depth for one vertical; NostLink has the map across verticals.
- Routing: scan → CARD agent answers from confirmed facts → if transaction needed, hand off to vertical specialist (VoiceBit for food) with consent, anonymous session, secure checkout. NostLink never needs to become MoR for flights/food/retail; it routes to whoever already is.
- This is the hedge: if VoiceBit expands, NostLink CARDs feed it more verticals; if VoiceBit stays restaurant-only, NostLink swaps in other specialists per vertical without rebuilding identity/discovery. Backend-agnostic spec (already in entry analysis) is the protection.

### 10.6 Risk: VoiceBit expands into NostLink lane
Real risks, in order:
1. **QR/front-door creep:** table tents/box QRs are natural VoiceBit upsells; a basic QR-to-ordering page is easy for them. Defense: avatar auto-call, CARD grounding/eval, DNA onboarding, directory, multi-vertical, client-owned QR resolution — sell the layer they would have to build a second product to match.
2. **Identity/brand layer:** natural-language back office + AI-visibility grade could grow into brand/content tools. Defense: confirmed-CARD trust model, provenance/nulls, cross-channel footprint (posting/ads/reviews), portability.
3. **Directory/discovery:** MCP server already makes restaurants discoverable to agents; a VoiceBit directory of its restaurants is plausible. Defense: multi-vertical, client-owned listing, any-agent door, not locked to one ordering backend.
4. **Partner-to-competitor after pilot proof:** they learn Central Florida demand from introduced clients. Defense: lead registration, non-circumvention for introduced clients, no exclusivity, export rights, QR-never-dead, keep prospect list staged (share after terms, not before).
5. **Acquisition:** a POS/marketplace/travel platform acquires VoiceBit and changes partner terms. Defense: term + increase caps, termination transition, data export, backend-agnostic CARD so ordering specialist can be swapped.

Contract protections to add to §4 list:
- Field-of-use: VoiceBit ordering backend for introduced restaurant clients; NostLink retains CARD/QR/avatar/directory/footprint across all verticals including restaurants.
- Non-circumvention + lead registration with named-prospect protection window; rev share survives direct sale to introduced client.
- No exclusivity; NostLink may route other verticals (and restaurants, after term) to other specialists.
- Data: CARD/customer/QR analytics owned/exportable; VoiceBit may not train on or resell introduced-client data; transcript access for weekly summary.
- QR resolution guarantee on termination/acquisition; printed QR never dead-ends; redirect transition period.
- Change-of-control clause: partner terms honored or NostLink may exit with export + transition assistance.
- Roadmap honesty: expansion into front-door/directory for introduced clients triggers renegotiation, not silent absorption.

Bottom line: MCP makes the *conversation* portable, not the *business*. VoiceBit expanding to airlines/Airbnb/Walmart as merchant is unlikely; VoiceBit deepening food/local adjacency is likely. NostLink's CARD + directory is the multi-vertical layer either way — partner now for restaurant rails, keep the map and the front door, and contract so expansion by either side does not strand the other.
