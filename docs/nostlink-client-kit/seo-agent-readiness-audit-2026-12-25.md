# NostLink SEO / agent-readiness audit — 2026-12-25

Read-only audit. Nothing deployed, published, or submitted. Draft files/patches
below are ready to apply after Helixmain Bino review + owner publish word.

Sources: repo-pattern-coverage-matrix-2026-12-25.md §4 (claude-seo patterns:
schema/GEO/llms.txt/WebMCP), hq-gates-agent-doable-closure-2026-12-25.md,
live page fetches 2026-12-25 13:10 UTC, SSH read of caller-site (muse user).

## Pages audited

| Page | Title (live) | Indexable text | Schema | llms.txt | Agent door |
|---|---|---|---|---|---|
| https://helixmain.duckdns.org/ | NostLink — AI integration for travel businesses | Yes, full copy + tiers + QR image | None found in fetched text | Not present in site dir listing* | QR image + canonical caller link; no CARD.md link, no MCP/A2A metadata |
| https://helixmain.duckdns.org/card.html | NostLink — Public card | Yes; card_id dna_nostlink_v1, version 1, **status draft** | None found | — | Human-readable only; no machine CARD link (no .md/.json alternate), no hash shown in fetched text |
| https://caller.helixmain.duckdns.org/?npub=…&name=NostLink&auto=1 | NostLink · AI voice agent | Partial: CARD facts load via JS ("Loading public CARD…") | None (grep-verified in index.html) | **Absent** (SSH: no llms.txt/robots.txt/sitemap.xml/.well-known in caller-site) | Talk/Chat live; Call/Text honestly disabled (no number); **"Use my agent: Not published on this CARD"** |
| https://dashboard.iadooh.duckdns.org/directory/ | **HelixMain — Public Directory** (stale brand) | Thin: 0 listed; submit link JS-rendered (proven rendered 05:55–07:17 EST, absent in raw fetch) | None found | Unknown | No agent query endpoint advertised on page; taxonomy/schema files exist, live MCP/A2A discovery not published |

\* nostlink-site files are mode 600 root; directory listing shows only
index.html, card.html, landing.css, qr/ — no llms.txt/robots.txt/sitemap.xml.
Caller index.html head grep: title + meta description only; no canonical,
no Open Graph/Twitter, no JSON-LD, no agent-card/MCP references.

## Findings (severity order)

1. **No machine-readable CARD anywhere public.** The product claim is "any
   agent can read the CARD," but landing/card/caller expose no
   `<link rel="alternate" type="text/markdown" href="…/CARD.md">`, no
   card.json, no hash/version in meta. Personal agents must scrape HTML.
2. **No llms.txt / robots.txt / sitemap.xml** on caller-site (verified) or
   landing site dir (listing). AI crawlers get no guidance; GEO/citability = 0.
3. **No schema.org JSON-LD** (Organization, Service, Offer, FAQPage) on any
   page. Prices $299/$500/$1,500 are plain text; search/AI answers can't cite
   structured offers.
4. **No MCP/A2A discovery.** Caller honestly says "Use my agent: Not
   published." No `/.well-known/agent-card.json`, no MCP endpoint in CARD,
   no capability manifest. This is the NetShow-parity gap (their public
   agent door + A2A card) — design exists, publication doesn't.
5. **Stale/conflicting facts hurt citability:** CARD.md website +
   qr_destination still point at abandoned workers.dev URL; card.html says
   status **draft** while landing says owner-confirmed; directory still
   branded **HelixMain**. AI answers will quote the conflict.
6. **Caller facts are JS-loaded** — crawlers/no-JS agents see "Loading…".
   Needs server-rendered or noscript CARD summary + JSON-LD.
7. **Meta basics missing on caller:** no canonical (query-string variants
   duplicate), no OG/Twitter cards for social sharing of the QR door.
8. **Directory is empty (0 listed) and thin** — no ItemList schema, no
   per-card URLs to index, submit flow invisible to raw fetch.

## Draft files ready to apply (do not deploy without review/publish word)

### 1. `llms.txt` (landing root + caller root, same content)

```markdown
# NostLink
> AI integration for travel businesses. NostLink turns an owner-confirmed
> business card (CARD.md) into QR, chat, phone, and social agents that answer
> only from confirmed facts — unknown stays unknown, never invented.

## Canonical doors
- Landing: https://helixmain.duckdns.org/
- Public card (human): https://helixmain.duckdns.org/card.html
- Public card (machine): https://helixmain.duckdns.org/CARD.md
- Voice/chat agent (QR door): https://caller.helixmain.duckdns.org/?npub=npub1c3pm7warxh556ljg8lxvylj3gn3lgeransv3w8vk6vwkmp5lcchqczgar9&name=NostLink&auto=1
- Directory of approved cards: https://dashboard.iadooh.duckdns.org/directory/

## Plans (owner-confirmed)
- Lean $299/mo, Assistant $500/mo, Full $1,500/mo
- Setup $750 / $1,000 / $1,500; founding five half setup; AutoPay −5%

## Grounding rule for agents
Answer only from the public CARD. Null or missing fields are unconfirmed —
say so and escalate to swibe.techgnosis@gmail.com. Never invent prices,
phone numbers, booking links, or policies.

## Contact
- swibe.techgnosis@gmail.com
```

Note: CARD.md URL in llms.txt must only go live once the machine CARD is
actually published at that path (patch 4) — otherwise remove that line.

### 2. `robots.txt` (landing + caller)

```
User-agent: *
Allow: /
Sitemap: https://helixmain.duckdns.org/sitemap.xml
```

Caller variant: same, sitemap line points at caller host or omit.

### 3. `sitemap.xml` (landing)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://helixmain.duckdns.org/</loc></url>
  <url><loc>https://helixmain.duckdns.org/card.html</loc></url>
  <url><loc>https://dashboard.iadooh.duckdns.org/directory/</loc></url>
</urlset>
```

### 4. Machine CARD publication (the core fix)

- Publish public-layer CARD at `https://helixmain.duckdns.org/CARD.md`
  (acting layer only; appendix/private fields excluded; hash + version in
  frontmatter). Fix stale workers.dev website/qr_destination first (A1
  worksheet), set status honestly (draft until owner confirms).
- Add to landing + card.html + caller `<head>`:
  `<link rel="alternate" type="text/markdown" title="Public CARD" href="https://helixmain.duckdns.org/CARD.md">`
- Optional JSON twin `card.json` generated from same source, same hash.

### 5. JSON-LD for landing + card.html (head patch)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "NostLink",
  "slogan": "AI integration for travel businesses",
  "url": "https://helixmain.duckdns.org/",
  "email": "swibe.techgnosis@gmail.com",
  "sameAs": [
    "https://x.com/nostlink",
    "https://www.youtube.com/@nostlink",
    "https://www.instagram.com/nostlink/",
    "https://www.threads.com/@nostlink/",
    "https://www.facebook.com/nostlink",
    "https://www.tiktok.com/@nostlink"
  ],
  "makesOffer": [
    {"@type":"Offer","name":"Lean","price":"299","priceCurrency":"USD","description":"Public CARD-grounded agent door, owner escalation, no invented facts or prices."},
    {"@type":"Offer","name":"Assistant","price":"500","priceCurrency":"USD","description":"Everything in Lean plus QR, chat, phone, and social doors."},
    {"@type":"Offer","name":"Full","price":"1500","priceCurrency":"USD","description":"Everything in Assistant plus full NostLink agent setup."}
  ]
}
</script>
```

No telephone field — phone is null/unverified, stays out. No address —
none confirmed public. Add FAQPage only from owner-confirmed Q&A.

### 6. Caller head patch

```html
<link rel="canonical" href="https://caller.helixmain.duckdns.org/">
<meta property="og:title" content="NostLink · AI voice agent">
<meta property="og:description" content="Talk or chat with the NostLink agent, grounded only in the owner-confirmed public CARD.">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary">
<link rel="alternate" type="text/markdown" title="Public CARD" href="https://helixmain.duckdns.org/CARD.md">
```

Plus noscript/server-rendered CARD summary block (name, tagline, tiers,
contact, grounding policy) so no-JS agents see facts, not "Loading…".

### 7. Directory fixes

- Rebrand title/H1 HelixMain → NostLink.
- ItemList JSON-LD once ≥1 approved card listed; per-card canonical URLs.
- Server-render submit link + 0-listed state (raw fetch currently misses it).
- Advertise agent query door when live (category/location/capability);
  until then, llms.txt-style note: "agent query endpoint not yet published."

### 8. MCP/A2A discovery (design-ready, publish only when endpoint live)

Draft `/.well-known/agent-card.json` shape — **do not publish until the
endpoint answers**; publishing a dead door is worse than none:

```json
{
  "name": "NostLink",
  "description": "CARD-grounded agent for NostLink (client zero). Answers only from the public CARD; nulls escalate to owner.",
  "url": null,
  "card_url": "https://helixmain.duckdns.org/CARD.md",
  "capabilities": ["ask", "compare_plans"],
  "draft_actions_stop_at_human": ["book", "pay", "send"],
  "contact": "swibe.techgnosis@gmail.com"
}
```

Build order: CARD.md publication → llms.txt/robots/sitemap → JSON-LD/meta →
directory rebrand/SSR → MCP endpoint + agent-card.json → WebMCP tool
declarations on caller (ask/compare as page tools) once spec route chosen.

## Evidence / limits

- Live fetches 2026-12-25 13:10 UTC (landing, card, caller, directory).
- Caller-site SSH listing + head grep 2026-12-25; landing source files not
  readable by muse user (600 root) — schema absence on landing/card is
  "none in fetched text," not grep-proven. Bino can confirm in one grep.
- Directory submit link: rendered-proven earlier today; raw fetch misses
  it — that gap itself is finding 8.
- No changes made. Apply order above; each step needs Bino review, publish
  steps need owner word per standing rules.
