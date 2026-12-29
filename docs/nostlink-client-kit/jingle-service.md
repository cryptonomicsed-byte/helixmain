# NostLink Jingle / Sonic Branding — service note (2026-12-22, PROPOSED, owner review)

Owner directive 2026-12-22: every NostLink video carries audio (speech and/or music); jingle branding is part of what we help companies with — explore as a service. Nothing posted/scheduled until owner reviews media first.

## NostLink's own jingle (client-zero proof, original, synthesized in-house — no samples/licensed music)
Sonic logo motif: four rising plucked notes A4–C#5–E5–A5 ("two links resolving up") over a warm pad/bass root. Files in `social-assets/jingle/` (WAV + MP3 each):
- `nostlink-jingle-sting` — 2.8s music-only sonic logo (video intros/outros, QR-door greetings, hold audio)
- `nostlink-jingle-voice` — 5.0s spoken "NostLink. Link every customer touchpoint." over music bed + sting
- `nostlink-jingle-full-music` — 7.0s music-only bed with motif intro/outro (under voiceover, reels, ads)
Applied: Days 2,3,6,9,11,13 videos now have caption voiceover + music bed + sting tail (AAC verified, mean ≈ −15 dB). Silent originals kept in `social-assets/days2-14/silent-backup/`.

## Offer for client companies (fits existing tiers, no new pricing invented — owner to approve)
What a client gets: an original short sonic logo + variants, generated in-house from their brand DNA/card (name, tone, palette, niche), owner-approved before use — same grounding rule as CARD.md: no borrowed melodies, no fake claims in lyrics/tagline.
Deliverable set (proposed):
1. Sonic-logo sting (2–4s, music-only)
2. Spoken tagline version (voice + music) — tagline only from owner-confirmed card facts
3. Music bed (15/30/60s) for social clips/ads, motif in/out
4. Phone-door greeting + hold loop using the same motif (Cartesia front desk)
5. Files WAV + MP3, loudness-checked; usage across client's own channels while subscribed (rights/ownership wording = owner/legal decision, not drafted here)
Tier fit (proposed, aligns with tier-matrix-proposed.md video counts):
- Lean $299: sting + spoken tagline at setup; bed reused across the 2 videos/mo
- Assistant $500: full set above + 1 seasonal/variant refresh per quarter (proposed)
- Full $1,500: full set + per-campaign variants within the 20 videos/mo, phone greeting/hold included
- Standalone add-on for non-tier buyers: price TBD by owner (do not quote until set); revisions: 1 included proposed, extras at support rate in matrix ($75/hr proposed)
Production route (claim-safe, $0 marginal in-house): synthesize motif/bed programmatically + TTS voiceover; premium human voice/singer or licensed production = client-funded pass-through, owner-approved first. Verify any third-party music/voice tool's commercial terms before client use (free-tier doctrine).
Guardrails: original composition only; check motif against obvious famous jingles before delivery; no client name/tagline facts beyond confirmed card; owner reviews NostLink's own media before posting — same review gate offered to clients (approval before publish, per matrix).
Status: NostLink jingle v1 done for owner review. Service packaging/pricing above = PROPOSED pending owner approval; not yet in one-pager/landing/demo packet.

## Update 2026-12-22 evening — v2 lower/warmer + creative variants (owner review, nothing posted)
Owner liked v1 jingle but too high-pitched (esp. beginning); jingle not needed on every video — just have it.
- **V2 main set** (`social-assets/jingle/nostlink-jingle-v2-*`, WAV+MP3, v1 kept): motif down an octave A3–C#4–E4–A4, softer attack, warmer harmonics. Sting 2.8s, voice 5.2s (v1 spoken tagline reused over v2 bed), full-music 7.0s. Script: `make_jingle_v2.py`.
- **Videos**: Days 2,3,6,9,11,13 sting intro+tail trimmed off — caption voiceover + music bed only (new durations 9.0/8.5/5.8/6.5/4.8/6.5s, AAC verified, mean ≈ −17dB). V1-audio versions in `days2-14/v1-audio-backup/`. Jingle now only on **Day 14 demo video** (`day14.mp4`, 5.2s, v2 voice jingle over Day 14 art) + intro/demo-type use.
- **Creative variants for owner pick** (all original, lower pitch, WAV+MP3 in `social-assets/jingle/`):
  1. `nostlink-jingle-variant-sung` 4.6s — sung tagline melody (synth vowel voice E3–A3–C#4–A3, McDonald's-style format, original tune; premium = real singer, client-funded)
  2. `nostlink-jingle-variant-sonic-logo` 2.6s — sound-design sonic logo: two link clicks + QR-scan chirp transformed down + low resolve hit (Netflix ta-dum-style format, original sounds)
  3. `nostlink-jingle-variant-whisper` 4.6s — whispered spoken tagline over low motif bed
  4. `nostlink-jingle-variant-percussive` 3.2s — low toms/claps/shaker playing motif rhythm
  5. `nostlink-jingle-variant-door-phone` 3.6s — door chime (E4–C#4) + soft phone ring resolving into motif
- **Jingle types offered to clients** (add to deliverable menu, owner picks type per brand): (a) melodic sting, (b) sung tagline, (c) sound-design sonic logo (brand-action sounds: door, phone, scan, click), (d) spoken/whisper tagline, (e) percussive rhythm logo, (f) environmental chime/ring resolve. Same tier fit/pricing status as above (PROPOSED, standalone TBD).
Status: v2 + variants awaiting owner pick; Buffer drafts still hold older media — re-attach after approval. Nothing posted/scheduled.

## External sourcing research 2026-12-22 — owner: skip in-house making, use external source
Owner verdict: in-house jingle making not good enough; do not keep synthesizing. Research only, no signup/spend. Prices/terms checked via vendor pages as reported Dec 2026; re-verify at purchase (terms change fast).

### Route 1 — AI generators (fast/cheap drafts, weak ownership)
- **Suno** — best sung jingle. Free 50 credits/day, no commercial/no downloads. Pro $10/mo ($8 annual), 20 downloads/mo, commercial only for songs generated+downloaded while paid; free songs never commercial. Premier $30 ($24 annual) 60 downloads. Rights assigned but no copyright promise; prompt-only AI not copyrightable in US (Copyright Office Jan 2025). Good for concepts/client demos, risky as a brand's owned sonic logo (non-exclusive feel, similarity/Content ID risk, download caps).
- **ElevenLabs Eleven Music** — best licensed-data online-ad route. Starter $6/mo commercial online/offline ads/social, no streaming release; Creator $22 adds streaming. ALL self-serve plans exclude film/TV/radio/studio games (Enterprise Music only). Free/Starter/Creator/Pro = individual use only — client/agency use needs care/Enterprise confirmation. Already in HQ Marketplace (ElevenLabs connected) — verify plan before any client use.
- **Stable Audio** — best instrumental sting/bed/sound-design. Free 50 credits/mo WITH commercial license (unusual), Solo $12, Session $30; unlimited downloads, "you own what you create", enterprise if >$1M revenue (self-host). No sung vocals strength. Best free-tier test route.
- **AIVA** — orchestral/cinematic + MIDI editing. Free/Standard €11/mo: AIVA keeps copyright, Standard monetization only YouTube/Twitch/TikTok/Instagram. Pro €33/mo annual: copyright owned by you, 300 downloads, WAV. Only AI route with explicit copyright assignment + MIDI stems.
- **Loudly** Personal $8/mo annual commercial; Pro $24-30/mo adds digital ads + client works, ad spend cap $100k/yr. **Mubert** Creator $14 non-commercial, Pro $39 own-brand ads, Ultra $89 client/agency. **Soundraw** Creator ~$16.99/mo beds, commercial incl client work, companies <10 employees, no Content ID registration. **Udio: avoid** — downloads disabled, no commercial use any plan currently.
- AI caveats for client service: no exclusivity guarantee, prompt-only output likely no US copyright, cannot promise trademarkable/owned asset, plan must be active at generation+download, client-work clauses vary (Mubert Ultra / Loudly Pro / ElevenLabs individual-only). Use AI for moodboards, beds, variants — not the flagship owned logo unless client accepts in writing.

### Route 2 — Freelancer marketplaces (recommended core: human, buyout, white-labelable)
- **Fiverr** — widest/cheapest, vetted Pro sonic-branding sellers exist. Live examples: audio logo/jingle $25-75 (5d), sung brand jingle $70/$150/$225 (2-4d, commercial incl, exclusive extra), Pro intro/audio logo $120-170 (4d, commercial incl, exclusive ownership extra), Pro agency audio logo $220 / 30s jingle $500 / premium $700 (2-10d, 100% rights claimed). Market range: audio logo $50-150, short jingle $150-400, full theme $400-800. Buyer protection/escrow; confirm exclusive buyout + stems + no-resale in gig/order text.
- **SoundBetter** (Spotify-owned, music pros) — post job free, escrow, pro pays commission. Live example: $100 sonic logo 5-10s, $175 30s jingle, $250 full jingle+stems+buyout, bilingual EN/ES (fits travel/DR clients). Best quality-per-dollar for sung/human.
- **AirGigs** — fixed-price session singers/producers, buyer +4.7% fee, escrow; good to add a real singer to an AI/freelancer track. **Upwork** — sonic branding $300/$700/$2,500 tiers (4/7/20d), better for ongoing roster/contracts.
- Turnaround 2-7 days typical, rush +$30-100. White-label fit: order under NostLink, deliver under NostLink brand, client never sees marketplace; require work-for-hire/exclusive buyout, WAV+MP3+stems+instrumental/acapella, 2 revisions, originality/no-AI or AI-disclosure clause, full commercial incl broadcast/ads/social/phone hold, transfer on payment.

### Route 3 — Boutique/agency sonic branding (premium upsell, not default)
- Flat-fee small-brand studios: McDade MotionWorks $299 sonic logo kit 72h / $599 jingle kit 5-7d / $1,200 full system, full commercial license. MalbarDesign €290-390 sonic logo, €490 jingle. GOSS from €390.
- Specialist agencies: Spelltone $3,000-5,000 copyright assigned w/ certificate; Score a Score $5,000 basic (<$20M revenue) / $10,000 elite, work-for-hire $35k+; Audio Hooks $7,500-22,000. Studio ZK €2k-15k, EightSix €15-30k. Realistic small-business agency budget €2k-8k. Only for Full-tier/enterprise clients as client-funded pass-through.

### Recommendation for NostLink + clients
1. **NostLink's own jingle:** commission human via SoundBetter/Fiverr Pro, budget $100-250 one-time when spending opens (owner word required; $0 now). Brief: lower/warm, sung tagline + 3s sonic logo + 15/30s beds + stems, exclusive buyout. Keep in-house v2 only as placeholder/reference brief, not final brand asset. Until then use voiceover+bed on videos, jingle sparingly.
2. **Client service (white-label):** NostLink sells brief+direction+delivery; production outsourced. Lean: AI-assisted bed/sting (Stable Audio/ElevenLabs on client's own account per client-funded doctrine) with rights caveat, or freelancer logo at setup pass-through. Assistant: freelancer sonic logo + sung tagline ($100-250 cost) included in setup economics — price into setup fee, do not absorb silently. Full: Pro freelancer/agency kit ($300-1,200) client-funded/pre-approved pass-through +15% per matrix doctrine.
3. **Rights checklist every order:** exclusive ownership/work-for-hire in writing, all media incl radio/TV/ads/social/phone, perpetuity/worldwide, stems+instrumental, no resale/reuse, originality warranty, AI-use disclosure, delivery WAV 24-bit+MP3, revisions, sound-mark filing support (description/score) if client wants USPTO sound mark (distinctive, non-functional, used in commerce; commonplace beeps/chimes need acquired distinctiveness).
4. **Never promise** AI-generated logo is copyrighted/trademarkable/exclusive. Sell AI route as licensed bed/variant, human route as owned brand asset.
Status: PROPOSED pending owner pick of route/budget. No accounts created, nothing spent.

## Live test notes 2026-12-22 evening (Gemini/Suno/Stable)
- Gemini: Create music unlocked, "The Connected Path" 1:05 (Short ignored), download MP3/MP4 in Gemini tab only, browser capture failed; audition/trim before use, pronunciation unverified. Rights: no ownership claim by Google, no exclusivity, unpaid prompts may be reviewed/used to improve; no explicit commercial/trademark promise found.
- Google AI Studio: Lyria music Paid only ($0.04-0.10/song shown); free Gemini TTS fallback 4s wav downloaded (spoken/sung-style, not backing track).
- Suno: Free = 0 downloads, no commercial; commercial only Pro $10/mo songs made+downloaded while paid.
- Stable Audio: free commercial-license test route; login saved 2026-12-22 eve, generation continuing via parent browser — result pending, do not claim track yet.
- ChatGPT: no native music/song generation (voice/TTS + plugins only).
