# VoiceBit AI — NostLink Ecosystem Fit
2026-12-25. Research only: no outreach, signup, spending. Vendor claims secondary; verify primary docs/terms/pricing before any partner decision. Never address owner by name in external material.

## What VoiceBit is
Restaurant vertical platform, founded 2025 per profile, backed 1984.vc/Berkeley Skydeck/Tetrad per press material.
- AI Voice Employee: phone ordering 24/7, unlimited simultaneous calls claimed, ~1.4s answer claimed, English/Spanish, orders+payments+FAQs+reservations+catering, human oversight, transcripts dashboard.
- Commission-free ordering website under restaurant brand, mobile/SEO/AI-search optimized, 1–5 day turnaround claimed, built-in AI chat.
- CRM: customer profiles, repeat-caller memory (usual order/allergies/favorite toppings), SMS offers/loyalty.
- Zero-commission delivery via driver network, flat distance fee.
- 30+ POS: Toast, Clover, Square, HungerRush, SkyTab, Lightspeed, Aloha, MCPOS, Rezku.
- MCP server: `claude mcp add --transport http voicebit https://eat.voicebit.ai/api/mcp`. Order from Claude Code/Claude/ChatGPT, no app/account. Live menu answers, group order in plain words, pickup/delivery/dine-in/outside, scheduled orders, minimum/paused/advance-notice rules enforced, secure checkout link (card/address/tip never in chat), order lands in POS same prices/hours/rules. Anonymous cart_id UUID not tied to name/account/device per privacy policy; Stripe Connect checkout.
- Partnerships page: referral $500/location converted, 10–20% revenue share 1 year, wholesale pricing/margin, priority API, REST API + webhooks, POS/payment/delivery integrations, sandbox, co-marketing, partner success manager. Pricing otherwise demo-only; third-party profile claimed ~$1.50/completed order or flat monthly — unverified.

## Map vs NostLink
| Layer | VoiceBit | NostLink | Verdict |
|---|---|---|---|
| Source of truth | Closed menu/POS sync inside platform | CARD.md hash-chained, owner-confirmed, nulls, portable | NostLink differentiator: portability |
| Identity | Restaurant account in VoiceBit | SID per specialist, cast not minted | NostLink deeper |
| Doors | Phone, web, text, ChatGPT/Claude MCP | QR auto-call Gemini Live avatar, chat, Cartesia SIP planned, directory, MCP door designed not published | VoiceBit ahead: live MCP ordering + POS |
| Transaction | Real order → POS ticket → Stripe checkout | Lead/booking not proven end-to-end, HubSpot blocked, no payment link live | VoiceBit ahead: money loop closed |
| Discovery | ChatGPT app @voicebit, MCP connector listing | Directory public read-only 0 listed, no llms/schema/MCP discovery live | VoiceBit ahead |
| Verticals | Restaurants only, deep | Travel first, templates many verticals shallow | VoiceBit depth vs NostLink breadth |
| Client ownership | Platform-owned data/CRM, export unknown | Client owns instance/CARD/SID/accounts | NostLink differentiator |
| Pricing | Demo-only, partner wholesale unknown | $299/$500/$1,500 + setup locked, low-end ladder un-locked | NostLink transparent |
| Avatar/QR | None found | Talking Avatar live synthetic, QR auto-call | NostLink ahead |
| Memory | Repeat caller profile in CRM | minipae/SID memory designed, recall unproven | VoiceBit shipped, NostLink designed |

## What to copy (patterns, not code/assets)
1. MCP ordering pattern: one MCP endpoint per business/directory, tools = ask_menu, build_cart, quote, checkout_link, order_status. Read tools free, write tools gated, payment always secure link outside chat. This is the exact shape for NostLink MCP door: CARD resolve → ask → draft → owner-approved checkout/booking link.
2. POS-as-tool: system of record stays POS/CRM; agent is a door, not replacement. NostLink equivalent: HubSpot/Square/Toast/booking system as tool behind SID grants, CARD holds facts not transactions.
3. Secure checkout link: never collect card/address in voice/chat. Quote → link → webhook confirms → agent speaks confirmation. Applies to payment link draft, booking, deposits.
4. Anonymous cart_id: session UUID, no account, PII only at checkout. Copy for QR ticket instance: scan session, minutes/cart, identity only on consent.
5. Menu rules enforcement: minimums, paused ordering, advance notice, hours, allergens answered from source. CARD template needs rules block: open/paused, minimums, lead times, allergen policy, price-null behavior.
6. Group order in plain words: multi-person cart with per-person lines. Travel equivalent: group itinerary/rooms; restaurant template: table/group order.
7. Human oversight + transcripts dashboard: mistake catch, audit. NostLink weekly summary + transcript review gate.
8. Repeat-customer memory with consent: usual order/allergies. SID memory tier: public/fan/owner, consent-gated.
9. Commission-free positioning: "take back customer relationship from marketplaces." NostLink pitch parallel: own CARD/directory vs Yelp/Google/OTA fees.
10. Partner economics published: $500/location + rev share. NostLink referral/reseller sheet should be equally concrete before outreach.

## Partner vs compete vs rent rails
- Partner/resell: fastest restaurant revenue. NostLink sells CARD/QR/avatar/directory + VoiceBit phone/POS ordering as bundle, earns referral/wholesale margin, client gets proven ordering. Risk: margin/pricing unknown, client relationship/data inside VoiceBit, conflicts with client-owns-stack promise unless contract guarantees export.
- Compete: build restaurant ordering ourselves = POS integrations 30+, payments PCI, delivery network. Too deep now; revenue $0, travel first. Do not compete head-on in restaurants.
- Rent rails: use VoiceBit API/webhooks/sandbox as ordering backend behind NostLink CARD/MCP door, if API access granted without exclusivity. Best fit if terms allow: NostLink owns CARD/SID/QR/directory/customer, VoiceBit is replaceable tool.
Recommendation: rent-rails/partner evaluation only on owner word; copy MCP/checkout/cart patterns regardless — they are generic and already aligned with CARD design. No outreach authorized.

## Restaurant vertical template implications
Add to CARD restaurant template:
- Menu source + sync timestamp, price-null rule, allergen/dietary fields, modifiers, minimums, paused flag, advance-notice, order types, delivery radius/fees, POS type, checkout link slot, order-status tool, group-order support, repeat-customer consent tier, transcript/oversight owner, escalation phone (null until confirmed).
- Doors: QR table tent → avatar/chat menu Q&A + order draft; phone SIP → ordering; MCP → personal-agent ordering; directory listing with order capability flag.
- Eval cases: allergen trap, paused ordering, minimum not met, price invention, card-in-chat refusal, group order split.

## Risks
- Demo pricing: margin math impossible until wholesale quote.
- Closed platform: no CARD portability, CRM/menu export unknown, lock-in.
- Claims unverified: unlimited calls, 1.4s, 200–400 orders/week testimonial, POS count.
- Restaurant-only: does not solve travel-first niche.
- Partner page is internal-labeled; terms may change, rev share 1 year only.
- Payment/POS liability shifts to partner; NostLink brand still on client promise.

## Next agent-doable (no outreach)
1. Draft NostLink MCP door tool spec mirroring ask/cart/quote/checkout/status with CARD hash + SID grant checks.
2. Update restaurant CARD template fields above.
3. Partner evaluation checklist: wholesale price, export rights, API/sandbox access, exclusivity, data ownership, termination, rev-share duration.
4. Directory capability flags: order/book/call/chat per listing.
