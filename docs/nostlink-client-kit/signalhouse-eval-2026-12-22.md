# Signal House evaluation (2026-12-22, official llms.txt)
Source: https://signalhouse.io/llms.txt crawled 2026-12-23 03:59 UTC. No signup/spending.

## What it is
CPaaS, direct carrier connections, A2P 10DLC SMS/MMS, toll-free, short code, RCS beta, Voice, AI voice agents, North America. Twilio alternative claim up to 50% lower, A2P approval 48-72h, up to 99% deliverability claim.

## Pricing official
- SMS 10DLC $0.0065/segment PAYG down to $0.0030 at 10M+/mo; MMS $0.02/segment; local numbers $1/mo down to $0.25 at 1000+
- Carrier fees at cost; 10DLC brand $4.50, campaign $15 one-time, $1.50-$10/mo
- Voice US outbound $0.012/min first 100k, $0.009 100k-1M, $0.007 1M-10M; inbound $0.005/min; answered only, 1-min min round up, taxes/USF/E911 at cost
- AI Voice Agents $0.14/min agent time on top of call rate; inbound, knowledge base, text link, transfer, 26 voices, model choice

## Agent surface
- MCP server https://mcp.signalhouse.io/mcp for Claude/Cursor: delivery/balance/campaign status, register brands/campaigns, buy numbers, send SMS/MMS with approval on writes
- REST API + sandbox, TypeScript SDK, 7-language SDKs, webhooks
- Call Flows visual IVR/routing/voicemail/text/webhook/forward/AI handoff versioned
- Compliance Hub included: spam/opt-out/filtering/flagged monitoring
- HIPAA BAA every plan claim (verify before any health use; NostLink travel-first, Affinity prototype only)
- GoHighLevel/Shopify/Medusa/Make integrations; reseller/CSP TCR options mentioned

## Limits
- North America/US first; WhatsApp, alphanumeric, Apple Business roadmap; RCS beta
- AI agent $0.14/min >> Cartesia managed ~$0.03/min + $0.014 number + LLM (verify current) — Signal House voice brain expensive
- Throughput claim 200k/day, 4500/min 10DLC
- Savings/deliverability/G2 claims vendor-reported, not independently verified

## NostLink fit verdict
Candidate client SMS/number/SIP door: cheap numbers/SMS, 10DLC handled, MCP approval-gated writes fits agent-native + owner gates, rebilling/reseller path to verify.
Keep Cartesia for voice agent minutes; Signal House for SMS, missed-call text-back, reminders, review requests, SIP trunk/forwarding if terms allow.
Before client promise: verify resale/rebilling terms, per-client sub-account isolation, international client eligibility, number porting/BYON, AI agent model/data terms, BAA scope, support SLA, exit/port-out.
No signup until owner word + spending gate.
