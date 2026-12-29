# Nuance Live — official-docs verification (2026-12-22 evening ET / 2026-12-23 01:37 UTC crawl)
No signup, no spend, no keys. Primary source: Nuance docs.
- Overview: https://docs.nuancelabs.ai/
- Limits/credits/capacity: https://docs.nuancelabs.ai/limits
- Personas: https://docs.nuancelabs.ai/configure/personas

## Verified on official docs
- Product: Nuance Live puts a persona (face+voice) on your web page/app; you pick a
  Nuance character, write prompt (name/role/facts), optionally give tools (your code).
  Persona runs on Nuance's LLM; own LLM usable as a tool (latency/naturalness tradeoff).
- Preview: JS SDK, routes, events can change; capacity limited — conversation can be
  turned away at start or end early. Shared capacity, no waiting line: starts in
  seconds or refused (429 capacity_unavailable / 503 busy, retry_after_seconds).
  Preparing can take ~30s. Capacity taken back = ends early (error).
- Price: $0.10/minute ($6/hour), by the second, rounded up, no minimum. Clock starts
  when persona starts; never-started = $0. Credits bought on platform Billing,
  $10–$1,000 at a time (+tax/VAT), auto top-up optional, expire 12 months.
  Balance must cover ≥1 minute after reservations or 429 credits_spent; credits for
  full time limit reserved at start, unused returned.
- Persona: Mira is the one persona available today (default). Sam/Sonia retired,
  refused 400 persona_unavailable. New personas "rolling out in coming weeks."
  Emma/Nora are consumer showcase, NOT API personas. No custom face/voice currently;
  face+voice+movement generated together; photo/video face not offered (impersonation).
- Language: English only (speaks and understands English).
- Time limit: max 60 minutes/conversation (max_session_seconds shorter allowed).
  Session token must start within 60s, one conversation.
- AI label: visible label on video until org spends $250 in rolling 30 days
  (paid or used, whichever more; free credits don't count). Label state fixed per
  conversation incl. recording. Do not chase removal: $250/mo = 2,500 min at $0.10.
- Concurrency rises with 30-day spend: <$10 plan (1), $10+ =4, $250+ =8, $500+ =12.
  Hourly start cap + hourly token cap also apply (read live limits from API usage).
- Tools: up to 16 run of 128 listed; tool-call rounds/time caps apply. Prompt+tools
  combos safety-reviewed first use (daily review limit; held = reviewed within a day).

## Not verified / not on official docs checked
- Custom/enterprise persona price or availability (unpublished; arrangement only per
  third-party guides — do not quote).
- Commercial/resale terms for managed client use, SLA, HIPAA/BAA, data retention —
  check developer agreement/acceptable use at signup before any client promise.
- Signup flow (phone verification, org owner buys credits) per Quickstart snippets;
  not attempted. No account created.

## NostLink implications (Elite proposal unchanged)
- 1,000 Nuance min = $100/mo at official rate — matches stack map. Elite $2,500
  proposal math stands; cap/approval still owner decision.
- Sell only: live stock persona (Mira) briefed as SID from CARD.md, English, AI label
  disclosed, preview capacity caveat, fallback Cartesia voice + HeyGen greeting.
- Never promise Emma, Nora, custom face/voice, other languages, or guaranteed capacity.
- Gate: prove client-zero QR→Mira-from-CARD→CRM lead→summary, owner reviews demo,
  before any prospect sees it. Credits client-funded at signing or owner-approved test.
