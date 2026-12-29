# NostLink telephony comparison — Signal House vs Rosie vs Cartesia (2026-12-23)

Scope: public pricing/terms only. No signup, spending, calls, publishing, outreach, or credential use.
Inputs read: `signalhouse-eval-2026-12-22.md`, `cartesia-bundles-2026-12-22.md`.
Evidence labels: **Official-live** = vendor page fetched 2026-12-23 ~15:39 UTC. **Secondary** = third-party summary. **Unverified** = not established from public official material.

## Verdict

1. **Cartesia stays the voice-agent brain/voice layer.** At $0.03/min + $0.014/min on a Cartesia US number + LLM, it is roughly one-third the per-minute cost of Signal House AI agents ($0.145/min inbound before number/taxes) and far below Rosie plan math at NostLink caps. It also fits client-owned accounts, CARD-grounded prompts/tools, voice cloning/SID voice, and SIP/Twilio bring-your-own-number for international reach.
2. **Signal House is the leading SMS/number/SIP carrier candidate, not the AI brain.** Official-live pricing confirms cheap US SMS/numbers, SIP trunking, approval-gated SMS MCP, 10DLC handling, and agency rebilling in the GoHighLevel lane. Best NostLink use: client SMS, missed-call text-back, reminders, review requests, and possibly a US number/SIP trunk feeding Cartesia — after a trial proves voice-number pricing, SIP-to-Cartesia routing, sub-account isolation, and resale/rebilling outside GoHighLevel.
3. **Rosie is a competitor benchmark, not stack.** It is a done-for-you AI receptionist at $49/$149/$299 for 250/1,000/2,000 minutes, US/Canada only, auto-upgrading past allowance. Useful to price against and to copy feature expectations (booking, warm transfer, in-call texting), but adopting it would replace NostLink's own CARD/SID agent with a black box and broad data-license terms.

## Cost at NostLink voice caps (100 / 300 / 1,000 minutes)

Before LLM unless noted; taxes/surcharges excluded where vendor excludes them.

| Option | 100 min | 300 min | 1,000 min | Notes |
|---|---:|---:|---:|---|
| Cartesia Managed Agent, Cartesia US number | $4.40 usage + LLM; Pro plan cash about $6.40 | $13.20 + LLM on Pro with overages on | $44.00 + LLM on Pro; $63.00 + LLM on Startup bundle | $0.03 agent + $0.014 telephony. Pro $5 includes $5 prepaid agent dollars (~167 min); overages off by default and must be enabled. Startup $49 includes ~1,633 agent min, 5 numbers, pro clone. |
| Cartesia agent via Signal House SIP/number | about $3.50 + LLM + Signal number/fees | about $10.50 + LLM + fees | about $35.00 + LLM + fees | Arithmetic only: Signal inbound $0.005 + Cartesia $0.03. Not proven live; voice-enabled Signal number price is “contact sales,” taxes/surcharges extra. |
| Signal House AI Voice Agent | $14.50 + number/fees | $43.50 + number/fees | $145.00 + number/fees | $0.14 agent + $0.005 inbound. Inbound only; transfer US/Canada only. |
| Rosie | $49 | $149 | $149 | Professional 250 min; Scale 1,000 min. Minutes round up per call; exceeding allowance auto-upgrades and stays upgraded unless changed. Annual = 2 months free ($490/$1,490/$2,990 by arithmetic). |

Tier fit remains: demo/client-zero Cartesia Free only for non-commercial testing; Lean/Assistant client-funded Cartesia Pro $5; Full/Elite Cartesia Startup $49 for headroom/numbers/pro clone; Scale $299 never per client. Signal House, if adopted, is an add-on carrier/SMS layer client-funded or rebilled only where terms clearly allow.

## Signal House — official-live evidence

Sources: https://signalhouse.io/llms.txt ; https://signalhouse.io/pricing.md ; https://signalhouse.io/products/voice ; https://signalhouse.io/products/ai-voice-agents ; https://signalhouse.io/integrations/cursor-grok-build

- **Correction/confirmation:** the Dec 22 local eval pricing is confirmed by official-live pages. Do not use the conflicting $0.0035 SMS / $1.50 number / $0.0100 outbound figures from earlier live-site notes; official pricing.md (last updated 2026-11-17, fetched 2026-12-23) says:
  - 10DLC SMS $0.0065/segment pay-as-you-go to $0.0030 at 10M+/month; toll-free SMS $0.0079 to $0.0050; MMS $0.0200, $0.0170 at 500k+.
  - Local 10DLC number $1.00/month (1–499), $0.50 at 500–999, $0.25 at 1,000+; toll-free number $1.00/month.
  - Carrier pass-through fees at cost on top. 10DLC registration at cost: brand $4.50, campaign $15 one-time, monthly campaign $1.50 low-volume or $10 standard.
  - Voice US outbound $0.012/min first 100k, $0.009 100k–1M, $0.007 1M–10M; inbound $0.005/min all volumes. Answered only, 1-minute minimum then whole-minute round-up; voicemail/answering machine counts answered; taxes/USF/E911 at cost.
  - AI Voice Agents $0.14/min agent time on top of call rate; inbound example total $0.145/min.
  - No monthly minimum/platform fee/contract on pricing.md; new accounts $25 free credit. **Voice-enabled number pricing: contact sales.** Recording/transcription rates: talk to sales. Those two prices are therefore unverified.
- **SIP:** official Voice page says programmable calling over REST, WebRTC softphones, and SIP trunks to PBX; SIP trunks/endpoints over TLS+SRTP, UDP or TCP; Programmable Voice Profiles can forward/ring softphones/deliver to SIP trunk/webhook. Coverage stated as US calling over PSTN, allowed regions account/trunk/profile, E911 can be enabled on SIP trunks. So SIP exists officially; SIP-to-Cartesia interoperability, codec/auth details, concurrent-channel limits, and voice-number price still need trial/sales proof.
- **MCP:** hosted MCP at mcp.signalhouse.io, 26 tools (14 read, 12 write) for messaging, numbers, 10DLC, billing; sign-in approval, asks before every change, approved-campaign-only sending. Official page explicitly: **MCP agent cannot make voice calls yet**; voice is platform/API today. Fit is SMS/number/campaign operations with owner approval gates, not voice-agent control.
- **AI agent limits:** inbound only, no outbound; knowledge base up to 100,000 characters or txt/md/csv/json/yaml uploads; 26 ElevenLabs voices; GPT-4o/GPT-4o mini/Claude Sonnet 4.5; webhook tools/transcripts; texts caller a link; transfers only to US or Canada number. This duplicates Cartesia at higher cost and with less NostLink control.
- **Resale/rebilling:** official GoHighLevel material says agencies can rebill every sub-account with no rebilling fee through their own Stripe, setting margin/custom prices on SMS/MMS, carrier fees, voice minutes, numbers, registration/campaign/vetting. Signal House Acceptable Use Policy (updated 2026-11-03) also contemplates customers reselling services or providing sub-account access, with the customer liable and required to bind downstream users to no-less-protective terms. **Unverified:** general white-label/resale outside GoHighLevel, per-client sub-account isolation/data boundaries, whether NostLink can rebill non-GHL clients on one master account vs each client owning an account, and exit/port-out process. Client-owns doctrine favors client-owned Signal accounts unless written terms prove clean agency isolation.
- **International:** official positioning is North America; voice page says US calling; AI transfer US/Canada; WhatsApp/alphanumeric/Apple Business are roadmap, RCS beta. Search-indexed API docs mention Canada/UK messaging fee rails, but public pricing/eligibility for non-US numbers, international SMS/voice destinations, and non-US client onboarding were not verified from official pricing pages. Treat Signal House as US-first, possibly Canada-adjacent, not an international travel solution yet.
- **Compliance claim:** HIPAA BAA on every plan is vendor-claimed on official pages. NostLink is travel-first and Affinity is prototype-only; do not rely on BAA scope for health use without the actual BAA.

## Rosie — official-live evidence

Sources: https://heyrosie.com/llms.txt ; https://heyrosie.com/legal/terms (last updated 2026-02-05, fetched 2026-12-23)

- Official llms.txt pricing: Professional $49/mo 250 min; Scale $149/mo 1,000 min; Growth $299/mo 2,000 min; Custom $999+/mo; Website Texting add-on $50/mo for 25 conversations then $1 each; annual billing 2 months free; 7-day free trial.
- Official terms: 30-day subscription auto-renews; plan minutes Professional 250 / Scale 1,000 / Growth 2,000; Service Minutes billed in 60-second increments rounded up from AI connect to disconnect; exceeding allowance automatically upgrades to a higher plan and remains there go-forward unless changed; price/plan changes on at least 30 days' notice.
- Official terms geography: services permitted in United States and Canada only; prohibited to make AI Receptionist available to callers in other jurisdictions. That alone disqualifies Rosie as NostLink's international travel stack.
- Official terms data: recordings/transcripts created; Rosie may use them for quality/performance/training; subscriber grants unlimited, nonexclusive, irrevocable, sublicensable rights to business/CRM data and recordings/transcripts for providing services and Rosie's internal business purposes, plus derivative/deidentified data for any lawful purpose. That conflicts with NostLink client-owns/portability positioning if used as white-label core.
- Feature benchmark from official llms.txt: English/Spanish, direct booking Google Calendar/Calendly/Appointlet/Acuity, transfers on trigger scenarios, SMS links during call, Zapier 1,000+ apps, iOS/Android apps. Secondary sources add plan gating: direct booking/warm+live transfer/in-call texting from Scale; waterfall transfer/custom document training/white-glove from Growth. Treat plan-gating details as secondary until read on official pricing page in a browser.
- Verdict: benchmark and possible emergency fallback for a US client who wants done-for-you receptionist only. Not NostLink stack, not white-label core, not international.

## Cartesia — official-live evidence

Source: https://www.cartesia.ai/pricing (fetched 2026-12-23); local bundle file checked 2026-12-22.

- Official pricing confirms Managed Agents $0.03/min voices+transcription included; Cartesia number adds $0.014/min; own Twilio/SIP has no Cartesia telephony fee, carrier bills separately; LLM billed separately by model.
- Plans: Free 20K credits + $1 prepaid agents (~33 min, non-commercial); Pro $5, 100K credits + $5 prepaid (~167 min), commercial license, instant cloning, 3 numbers, 12 concurrent calls; Startup $49, 1.25M credits + $49 prepaid (~1,633 min), pro cloning/organizations, 5 numbers, 20 concurrent; Scale $299, 8M credits + $299 prepaid (~9,967 min), 10 numbers, 60 concurrent; Enterprise custom with DPA/BAA/SSO.
- Overages: paid-plan agent overages off by default; calls stop at $0 unless admin enables overages with payment method; then same rates, billed at renewal. Free has no overages. Setup SOP must enable overages/caps deliberately per client.
- Numbers: Cartesia-provisioned numbers are US only and outbound to US only (official docs/search evidence and local file). International clients need Twilio import or SIP trunk; those numbers do not consume Cartesia slots and carrier rates apply. This is exactly where Signal House SIP could help for US numbers, while a global carrier/Twilio remains needed for non-US.
- Existing NostLink Cartesia number status remains unverified from prior work; do not publish/rely on it until account, plan, assigned number, and demo publishability are confirmed live. This comparison did not use credentials or inspect the account.
- Sensitivity: if $0.03 reverts to $0.06, Cartesia-number usage becomes $0.074/min + LLM; caps become about $7.40/$22.20/$74.00 usage, still below Signal AI and Rosie at NostLink caps. Recheck in January and before client quotes.

## Recommended NostLink telephony shape

- **Voice agent:** Cartesia Managed Agents, client-funded/client-owned account, CARD-grounded prompt/tools, unknown escalation, warm transfer/forwarding, overages enabled with client-approved cap.
- **SMS/number carrier:** Signal House trial for US clients: 10DLC brand/campaign, missed-call text-back, reminders, review requests, MCP approval-gated sends. Test whether a Signal voice number/SIP trunk can route inbound to Cartesia cleanly and what voice-enabled number + recording/transcription actually cost.
- **International:** do not promise Signal House or Rosie internationally. Use Cartesia + Twilio/SIP carrier per country until Signal proves non-US eligibility/pricing in writing.
- **Benchmark:** quote Rosie only as market comparison: a client paying NostLink Lean $299 gets footprint + agent + follow-up, while Rosie Scale alone is $149 for phone answering; NostLink phone COGS on Cartesia is about $4.40–$13.20 at Lean/Assistant caps before LLM/SMS.

## Exact owner decision needed

Approve or decline a **client-zero Signal House trial signup using the $25 free credit** — no paid spend beyond credit, no client outreach, no publishing — solely to verify in-account: (1) voice-enabled number price, (2) SIP trunk routing into Cartesia, (3) sub-account isolation and resale/rebilling outside GoHighLevel, (4) Canada/international eligibility and rates, and (5) recording/transcription prices. 

Until that approval, stack decision stands as: **Cartesia primary voice, Signal House candidate SMS/SIP carrier, Rosie benchmark only.** Separate owner/host item remains verifying the existing Cartesia account/number before any demo number is published.
