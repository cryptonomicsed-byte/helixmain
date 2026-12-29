# Cartesia bundles — official pricing checked 2026-12-22

Source: https://www.cartesia.ai/pricing (crawled 2026-12-23 00:09 UTC) + Cartesia's own
learn pages for number/concurrency tables. No signup, no spend. Verify live before quoting a client.

## The bundle trick (this is the answer to "package deal")

Every plan is **two allowances for one fee**:
1. **Model credits** for Sonic TTS / Ink STT (1 credit/character TTS ≈ 750–800 credits per
   minute of speech; Ink STT 3 credits/second).
2. **Prepaid agent dollars equal to the plan fee** (Free gets $1) for Managed Agents phone calls.

Managed Agents = **$0.03/min** on every plan (voices + transcription included),
**+$0.014/min** if the call uses a Cartesia-provisioned number (number itself free, US only;
own Twilio/SIP = no Cartesia telephony fee, carrier bills you). **LLM billed separately**
at the chosen model's rate — not in any figure below.

| Plan | $/mo | Credits/mo | ≈ TTS min | ≈ STT | Prepaid agent $ | ≈ Agent min @ $0.03 | Numbers | Concurrent calls | Commercial | Extras |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| Free | $0 | 20K | ~27 | ~1h51m | $1 | ~33 | 1 | 8 | **No** | test only |
| Pro | $5 | 100K | ~133 | ~9h16m | $5 | ~167 | 3 | 12 | **Yes** | instant voice cloning |
| Startup | $49 | 1.25M | ~1,667 | ~115h44m | $49 | ~1,633 | 5 | 20 | Yes | pro voice cloning (2 slots), organizations |
| Scale | $299 | 8M | ~10,667 | ~740h44m | $299 | ~9,967 | 10 | 60 | Yes | priority support, 4 pro clone slots |
| Enterprise | custom | custom | — | — | custom | — | custom | custom | Yes | DPA/BAA, SSO, Slack, volume pricing |

Concurrency pools are separate: TTS 2/3/5/15, STT 8/12/20/60, calls 8/12/20/60 (Free→Scale).

## Overage / rollover rules

- **Agent overage:** off by default on paid plans — calls stop at $0 balance. Admin enables
  overages (payment method required); past-balance usage bills at the **same $0.03/min**
  (+$0.014 telephony), charged at renewal. **Free: no overages at all** — hard stop at $1.
- **Credit overage** (opt-in): Pro $65 / Startup $45 / Scale $38 per 1M credits.
  Off = requests blocked at zero.
- **Rollover:** paid credits roll over up to 2× monthly credits; kept through cancel/downgrade
  until used; tier stays until period end.

## What 1,000 minutes actually costs (per month, before LLM)

### 1,000 Managed Agent call minutes ($30 agent + $14 Cartesia-number telephony = $44 usage)

| Plan | Total cash that month | Math |
|---|---:|---|
| Free | **Can't** | $1 prepaid, no overage, non-commercial → stops at ~33 min |
| Pro | **$44** | $5 plan (=$5 prepaid) + $25 agent overage + $14 telephony |
| Startup | **$63** | $49 plan covers the $30 agent inside prepaid ($19 prepaid left) + $14 telephony |
| Scale | **$313** | $299 plan + $14 telephony; ~8,967 agent min of prepaid unused |
| Enterprise | custom | volume quote |

Own Twilio/SIP instead of a Cartesia number: subtract the $14 (carrier's own rates apply).
**LLM is extra on every row** — model-dependent, shown per-model in Cartesia's Playground.

### 1,000 minutes of Sonic TTS speech only (~750K credits, for comparison)

Pro $47.25 ($5 + 650K credit overage @ $65/M) · Startup $49 (inside credits) ·
Scale $299 (inside) · Free can't (~27 min, no overage).

## NostLink tier fit (approved caps: Lean 100 / Assistant 300 / Full 1,000 voice min)

Usage at caps, Cartesia number, before LLM: Lean $4.40 · Assistant $13.20 · Full $44.00.

- **Demo / client zero test:** Free — 33 min, 1 number, non-commercial. Never a paying client's line.
- **Lean $299 (100 min, 1 number):** client-funded **Pro $5**. Prepaid covers ~167 min > cap,
  commercial license included, 3 numbers > tier's 1. Total phone cost ≈ $5/mo if under cap
  (telephony on top: ≤$1.40 at cap).
- **Assistant $500 (300 min, 1 number):** still **Pro $5** + overage on. Cash ≈ $13.20 at cap.
  No reason to buy Startup for minutes alone.
- **Full $1,500 (1,000 min, 3 numbers):** Pro cashes out cheapest ($44), but **Startup $49**
  is the better bundle: 1,633 included agent min (headroom past cap), 5 numbers, pro voice
  clone for the SID voice, organizations. Cash $63 at cap — noise against $1,500.
- **Elite $2,500 (proposed, Nuance avatar + phone):** Startup, same logic.
- **Scale $299: never per client** — it equals the whole Lean price. Only if NostLink ever
  pools many clients on one account, which breaks client-owns-instance doctrine. Skip.
- **Enterprise:** only for a client needing BAA/DPA/SSO (HIPAA lane is parked anyway).

## Caveats

- **$0.03 was $0.06** before ~Oct/Nov 2026. Official page calls $0.03 the "standard" rate;
  one Dec review reported an in-account banner calling it a 50% discount to Dec 31.
  Budget sensitivity: at $0.06, 1,000 min = $60 agent + $14 = $74 before LLM; tier caps
  become Lean $8.80 / Assistant $26.40 / Full $74 — still fits every tier.
- Cartesia numbers are **US numbers calling US destinations only**. International clients
  (travel niche!) need Twilio/SIP trunking for non-US numbers — plan that in setup.
- Enable agent overages + payment method at client setup, or calls hard-stop mid-month.
- Existing NostLink number +1 218-231-0953 status still unverified — do not publish until
  account/plan/number confirmed live.
- Client-funded: each client on their own Cartesia account/plan; NostLink never shares HQ's.
