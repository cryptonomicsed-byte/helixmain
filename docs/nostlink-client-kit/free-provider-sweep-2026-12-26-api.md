# Free API / Trial Provider Sweep — 2026-12-26

Primary-source sweep of free API lanes and trial credits, ranked for NostLink
OpenBot seats. No signup, spending, or credential entry was performed for this
sweep. Figures are as published on the cited official pages on 2026-12-26;
free allowances move often, so re-verify at connect time.

## The seat constraint that decides everything

A NostLink seat prompt is roughly **55k tokens** before the model writes a
word (measured 2026-12-25: an AI Horde probe failed because the agent system
prompt was ~55k tokens against a 12,288-token limit). Three separate limits
must all clear that bar:

1. **Context window** ≥ ~64k, or the prompt does not fit at all.
2. **Tokens-per-minute (TPM)** ≥ ~55k, or a single seat call is rejected /
   throttled even on a huge-context model. This is the silent killer: several
   "free" lanes advertise 128k–1M context with 8k–40k TPM.
3. **Daily/monthly allowance** large enough to matter: 1M tokens ≈ 18 full
   seat prompts before output; 200k tokens/day ≈ 3 seat calls/day.

Rules applied throughout: one account per provider, no multi-account quota
evasion (banned at OpenRouter and Google, terms risk everywhere else);
round-robin is across providers/models, not across duplicate accounts.
Multiple keys on one account do not multiply quota at major providers —
limits count per account / organization / project.

## Verdict — ranked for NostLink seats

### Already wired in NostLink HQ (keep, harden)

| Rank | Lane | Why it works / catch |
|---|---|---|
| 1 | **Gemini (AI Studio slots)** | Free tier, OpenAI-compatible, large context; exact RPM/TPM/RPD are per-project in AI Studio, not published. Catch: free-tier content may be used to improve Google products and human-reviewed outside EEA/UK/CH. |
| 2 | **Kilo Auto Free** | No credits required, rotates free models, already READY in HQ. Catch: allowance unpublished, upstream providers may log prompts/outputs — no personal/confidential data. |
| 3 | **OpenRouter `:free`** | 20 RPM, 50 RPD (1,000 RPD after $10 lifetime purchase), contexts up to 1M on some free models. Catch: request cap, failed attempts count, resets UTC midnight. |
| 4 | **Z.ai GLM-4.7-Flash** | Listed Free on official pricing; key accepted in HQ. Catch: rate limits not public; HQ probe was rate-limited 2026-12-25. |
| 5 | **OpenCode free models** | Real free inference, but only inside OpenCode; external calls return HTTP 403. In-client seat lane, not a general API. |

### Best missing adds (connect queue order)

| Rank | Lane | Allowance | Gate |
|---|---|---|---|
| 6 | **Cohere trial key** | 1,000 Chat calls/month, 20 req/min/model, 128k–256k context | Signup; trial = experimentation, production key is a separate process. Verify tool-calling / OpenAI shape in OpenBot or wrap. |
| 7 | **Alibaba Cloud Model Studio (Singapore)** | 1M free tokens **per listed model** (qwen4-max, qwen3.8-max, flash/plus models…), 90 days, 1M context, OpenAI-compatible | Alibaba Cloud signup + account information completion; Singapore region only; enable "Free Quota Only" so it cannot flip to pay-as-you-go. |
| 8 | **BytePlus ModelArk** | 500k free tokens per eligible language model (secondary-reported; verify on official page at signup), Free Tokens Only mode | Account registration + enterprise information submission per reported terms. |
| 9 | **OVHcloud AI Endpoints (anonymous)** | 2 req/min/IP/model, no signup at all | None for anonymous; authenticated keys need a Public Cloud project with payment method. Immediate overflow lane. |
| 10 | **Scaleway Generative APIs** | 1,000,000 free tokens for new customers | Signup; rate-limit tiers require credit card + KYC. EU/Paris hosting, GDPR posture. |
| 11 | **NVIDIA NIM** | Free hosted endpoints for Developer Program members; exact credit/rate unpublished | Developer Program signup; prototyping/research/dev/test only — production needs NVIDIA AI Enterprise license; do not submit personal/confidential data. |
| 12 | **Cloudflare Workers AI** | 10,000 Neurons/day free, resets 00:00 UTC | Cloudflare account; some models require Workers Paid/prepaid. Free-model Neuron burn for a 55k prompt is unmeasured — test before assigning a seat. |

### Overflow only (real, but too small / gated for seats)

- **SambaNova free tier** — 20 req/day/model, ~200k tokens/day ≈ 3 seat
  calls/day/model. Preview/evaluation, not production.
- **SiliconFlow** — $1 starting credit advertised (one Dec 2026 account
  showed $0.00 yet free models answered); new-account tier L0 is 40k TPM,
  **below one 55k seat prompt**. Free-model fixed limits unpublished.
- **Cerebras trial** — $5 credit, 30-day expiry, verified payment method
  required. Free context 64k–65k barely fits; 30k uncached TPM blocks a 55k
  prompt unless prompt caching absorbs most of it.
- **ModelScope** — headline quotas conflict across sources (2,000 calls/day
  vs Magicube metering); Alibaba account binding + real-name verification
  reported. Weak for immediate use.
- **LLM7** — stale/conflicting: older 100k tokens/day free token vs a
  Dec 2026 check finding no published free plan. Even at face value,
  <2 seat prompts/day.
- **Novita** — $100 promotional credit is for Agent Sandbox compute, not
  model APIs; model API voucher is ~$1 after adding a card. Sandbox credit
  is interesting for agent sandboxes, not seats.
- **AI Horde** — 12,288-token context ceiling; seat prompt cannot fit.

### Not free API seats (do not budget)

- **Groq free** — 8K TPM on free/base models; a 55k seat prompt is
  impossible regardless of context. Developer tier needs a payment method.
- **Mistral Free mode** — monthly Vibe/Studio allowance, **no API usage**;
  chat completions return HTTP 402 until prepaid credits or a paid plan.
- **Hugging Face Inference Providers** — official pricing: Free Users get
  **no** monthly credits.
- **xAI API** — no current published free credit; the $25/month beta and
  $150/month data-sharing figures are not in current docs. Grok
  subscription/CLI lane in HQ is separate from xAI API credits.
- **Together** — Limited tier until first credit purchase ≥ $15; free/
  promotional credits do not lift it; API key creation itself is gated.
- **Fireworks** — paid serverless pricing; "free" is Serverless Training
  for two models, not inference. A "$1 starter credit" FAQ is referenced
  in their docs index but was not verified in this sweep.
- **Nebius** — no official free-credit/trial terms found. Unverified.
- **DeepSeek API** — no free tier; prepaid per-token (cheap, and cache-hit
  input is very cheap, but not free).
- **Ollama Cloud** — cloud models require a paid plan or purchased credits
  per current docs. Local Ollama remains free but the HQ VPS cannot serve
  seat-class models.
- **GitHub Models** — free experimentation surface historically; current
  status not confirmed from official docs in this sweep — verify before
  planning on it.

---

## Provider detail — standing free lanes

### Gemini (Google AI Studio)

- **Allowance/reset:** Free tier on selected Flash / Flash-Lite-class
  models. Exact free RPM/TPM/RPD are not published in docs; they are shown
  per project in AI Studio. Limits are per project, not per key. Daily
  quotas reset at midnight Pacific per summaries of the official docs.
- **Card/phone/signup:** No card for a free key; Google account.
- **OpenAI compatibility:** Yes — OpenAI-compatible endpoint, already the
  NostLink slot pattern (`generativelanguage.googleapis.com/v1beta/openai`).
- **Context/rate:** Large context; seat fit depends on the project's TPM.
- **Data terms:** Free/unpaid-tier content is used to improve Google
  products and may be human-reviewed outside EEA/UK/CH; paid tier is not.
  Keep client/personal data off free slots.
- **Seat verdict:** Primary lane. One seat per project/account, Medium
  effort, trimmed tools.
- Sources: https://ai.google.dev/gemini-api/docs/pricing and the rate-limits
  / terms pages linked from it.

### Kilo (Kilo Code gateway)

- **Allowance/reset:** `kilo-auto/free` requires no credits and rotates
  free models. Free models share an allowance per signed-in account (per IP
  when anonymous); exact allowance unpublished; upstream rate limits apply.
- **Card/phone/signup:** Kilo account; no card for free models.
- **OpenAI compatibility:** Yes, gateway endpoint. Already READY in HQ
  2026-12-25.
- **Context/rate:** Model-dependent rotation; large-context models appear.
- **Data terms:** Auto Free may route to providers that log prompts/outputs
  and use them to improve services, including NVIDIA free endpoints. Do not
  submit personal/confidential data.
- **Seat verdict:** Strong practical lane; weak confidentiality. Internal
  HQ work only.
- Sources: https://kilo.ai/docs/getting-started/using-kilo-for-free ,
  https://kilo.ai/docs/gateway/models-and-providers ,
  https://kilo.ai/docs/gateway/usage-and-billing

### OpenRouter `:free` models

- **Allowance/reset:** 20 RPM and 50 RPD on `:free` variants; rises to
  1,000 RPD once the account has bought $10 of credits (cap starts at $9
  to absorb fees). Failed attempts count. Counter resets UTC midnight.
- **Card/phone/signup:** Account; no card for the 50 RPD tier. The $10
  purchase to unlock 1,000 RPD is a spending decision, not done.
- **OpenAI compatibility:** Yes.
- **Context/rate:** Free router context is model-dependent, up to ~200k on
  the router page; individual free models up to 1M context.
- **Data terms:** Depends on upstream provider and the account's free-model
  training/data settings — check per model.
- **Seat verdict:** Good context fit; request cap is the constraint. Best
  as a burst/overflow seat lane.
- Sources: https://openrouter.ai/collections/free-models ,
  https://openrouter.ai/openrouter/free:free

### Z.ai (GLM Flash)

- **Allowance/reset:** GLM-4.7-Flash listed Free (input/cached/output) on
  the official pricing page updated 2026-12-02; GLM-4.5-Flash and
  GLM-4.6V-Flash also reported free in price summaries.
- **Card/phone/signup:** Account; HQ key already exists and was accepted.
- **OpenAI compatibility:** Yes, base reported
  `https://api.z.ai/api/paas/v4`.
- **Context/rate:** Context reported 200k for GLM-4.7-Flash (secondary —
  verify on the official model page). Rate limits are not public;
  console-gated. HQ probe 2026-12-25: key accepted, rate-limited.
- **Data terms:** Not verified in this sweep — treat as loggable until the
  official terms are read.
- **Seat verdict:** Potentially strong if the unpublished rate limit
  tolerates 55k prompts; measure with one seat before relying.
- Source: https://docs.z.ai/guides/overview/pricing

### OpenCode

- **Allowance/reset:** Free-tier chat models inside OpenCode, rotating,
  allowance unpublished. Console/Zen is pay-as-you-go; Go is a subscription.
- **Card/phone/signup:** OpenCode account; free models need no card.
- **OpenAI compatibility:** Zen/Go gateways are OpenAI-compatible; the
  **free** models are not — they return HTTP 403 outside OpenCode.
- **Seat verdict:** In-client seat lane only; already connected in HQ.
- Sources: https://opencode.ai/docs/console/harnesses/hermes ,
  https://opencode.ai/docs/console/gateways ,
  https://opencode.ai/docs/providers

### Cohere (trial key) — best missing add

- **Allowance/reset:** Trial keys are free; Chat limited to 20 req/min per
  model and **1,000 API calls/month** on trial keys (docs updated
  2026-12-07). Embed 2,000 inputs/min, Rerank 10/min.
- **Card/phone/signup:** Cohere account signup; no card found for trial.
  Trial is for experimentation/proof-of-concept; production keys are a
  separate process.
- **OpenAI compatibility:** Native Chat V2 API; OpenAI-shape compatibility
  must be verified — may need a thin wrapper in OpenBot.
- **Context/rate:** Command A+ 128k, North Mini Code 256k, Command A
  Reasoning 256k — all clear 55k. 1,000 calls/month ≈ 33 seat calls/day.
- **Data terms:** Trial terms not fully read in this sweep; verify before
  sending anything sensitive.
- **Seat verdict:** Largest missing allowance that fits the seat prompt.
  First connect candidate; prove tool-calling shape with one seat.
- Sources: https://docs.cohere.com/docs/rate-limits ,
  https://docs.cohere.com/docs/north-mini-code-1.0 ,
  https://docs.cohere.com/docs/command-a-plus

### OVHcloud AI Endpoints

- **Allowance/reset:** Anonymous access: 2 requests/minute per IP per
  model, no account. Authenticated API keys: 400 RPM per PCI project/model.
- **Card/phone/signup:** Anonymous needs nothing. Authenticated keys
  require a Public Cloud project with a payment method; Discovery-mode
  projects cannot use the service.
- **OpenAI compatibility:** Yes; router reported
  `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1`.
- **Context/rate:** Model-dependent; parts of the catalog exceed 55k
  context. Anonymous 2 RPM/model and shared-capacity 429s limit seat use.
- **Data terms:** EU-hosted; secondary summaries say data is not
  stored/shared/trained on — verify on the official data page.
- **Seat verdict:** Immediate no-signup overflow; test one seat call
  anonymously before any account step.
- Source: https://docs.ovhcloud.com/en/guides/public-cloud/ai-machine-learning/ai-endpoints-getting-started

### NVIDIA NIM

- **Allowance/reset:** Developer Program members get free access to hosted
  NIM API endpoints; hosted calls count against trial API credits. Exact
  credit amount and rate limit are not published on the official pages
  read (secondary sources claim ~40 RPM and phone verification — unverified).
- **Card/phone/signup:** Developer Program signup; phone verification
  reported by secondary sources, verify at signup.
- **OpenAI compatibility:** Yes —
  `https://integrate.api.nvidia.com/v1/chat/completions`.
- **Context/rate:** Model-dependent; several catalog models clear 55k.
  HQ note: the saved NVIDIA endpoint's model was switched to
  `nvidia/nemotron-3.5-lightning-30b-a3b` on 2026-12-25; READY re-probe
  still unconfirmed.
- **Data terms:** Free endpoints are for prototyping, research,
  development, and testing; production use requires an NVIDIA AI
  Enterprise license. Do not submit personal/confidential data.
- **Seat verdict:** Usable internal lane if terms/quota check out; never a
  client-facing production lane on free terms.
- Sources: https://docs.api.nvidia.com/nim/docs/faq ,
  https://docs.api.nvidia.com/nim/docs/run-anywhere ,
  https://docs.api.nvidia.com/nim/reference/llm-apis

### Cloudflare Workers AI

- **Allowance/reset:** 10,000 Neurons/day free, resets 00:00 UTC. Beyond
  that requires Workers Paid, then $0.011 per 1,000 Neurons. Some models
  require Workers Paid or prepaid credits outright.
- **Card/phone/signup:** Cloudflare account; free allowance needs no card.
- **OpenAI compatibility:** Yes, OpenAI-compatible routes exist.
- **Context/rate:** Model-dependent; e.g. a 1,048,576-context model exists
  but requires Paid/prepaid. Free-catalog context and Neuron cost per
  55k prompt must be checked model by model.
- **Data terms:** Not verified in this sweep.
- **Seat verdict:** Unknown until one 55k seat prompt is measured against
  the Neuron budget. Cheap to test with the existing account.
- Source: https://developers.cloudflare.com/workers-ai/platform/pricing/

### SambaNova

- **Allowance/reset:** Free tier applies when no payment method is linked;
  20 requests/day per model; token cap reported ~200k tokens/day.
  All SambaCloud models are Preview/evaluation, not production.
- **Card/phone/signup:** Account; CAPTCHA/terms gates stopped the
  2026-12-25 provisioner pilot before signup.
- **OpenAI compatibility:** Yes.
- **Context/rate:** Large-context models, but ~200k tokens/day ≈ 3 full
  seat calls/day/model.
- **Seat verdict:** Overflow only.
- Sources: https://docs.sambanova.ai/docs/en/models/rate-limits ,
  https://docs.sambanova.ai/docs/en/integrations/vapi

---

## Provider detail — trial credits (one-time, expiring)

### Alibaba Cloud Model Studio (Qwen) — strongest trial

- **Allowance/reset:** Free quota of **1 million tokens per listed model**
  in the **Singapore region only**, valid 90 days from Model Studio
  activation, model release, or application approval, whichever is later.
  Listed models include qwen4-max and qwen3.8-max (official pricing page),
  plus plus/flash-class models in the same tables. Quotas are per model
  and cannot be merged — rotating across listed models multiplies the
  total. Real-time inference only; batch/fine-tuning excluded.
- **Card/phone/signup:** Alibaba Cloud signup, then account-information
  completion is required before activation (per the official free-quota
  page). No product purchase required to receive the quota. **Critical:**
  after the quota is exhausted, billing automatically switches to
  pay-as-you-go — enable **Free Quota Only** in advance so the service
  stops instead of charging. Region mismatch also causes charges: the
  API address must be the Singapore endpoint.
- **OpenAI compatibility:** Yes — OpenAI Chat Completions and Responses,
  plus Anthropic Messages and DashScope. Singapore base:
  `https://{WorkspaceId}.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1`.
  Tool calls and structured output supported on qwen4-max.
- **Context/rate:** qwen4-max input up to 1M tokens/request; Level 1 rate
  limit table shows 5,000,000 (TPM-class) for qwen4-max — seat prompt
  fits easily.
- **Data terms:** Not read in this sweep; Singapore-region processing.
  Treat as loggable until official terms are reviewed.
- **Seat verdict:** ~18 seat prompts per model quota, several models =
  a real 90-day seat supply. Second connect candidate after Cohere;
  signup/account-info is an owner step.
- Sources: https://www.alibabacloud.com/help/en/model-studio/model-pricing ,
  https://www.alibabacloud.com/help/document_detail/2766612.html (free
  quota for new users),
  https://www.alibabacloud.com/help/en/model-studio/qwen4-max

### BytePlus ModelArk

- **Allowance/reset:** Reported 500,000 free tokens per eligible language
  model (2,000,000 per vision model), one-time on activation, with an
  opt-in **Free Tokens Only** mode that pauses service instead of billing.
  Secondary-reported from the official product/pricing pages in Dec 2026;
  verify on the official page at signup before relying.
- **Card/phone/signup:** BytePlus account registration plus enterprise
  information submission per reported campaign terms.
- **OpenAI compatibility:** Yes; endpoint reported
  `ark.ap-southeast.bytepluses.com/api/v3`.
- **Context/rate:** Seed-class models price prompts up to 128K–256K;
  context clears 55k.
- **Data terms:** Not verified.
- **Seat verdict:** ~9 seat prompts per model quota, multiple models.
  Third connect candidate; enterprise-info gate is an owner step.

### Scaleway Generative APIs

- **Allowance/reset:** Every new customer gets 1,000,000 free tokens
  (official blog). A separate €100 free credit exists for new
  Business/Professional accounts with a valid payment method and
  voucher/KYC conditions — do not conflate the two.
- **Card/phone/signup:** Account signup; official rate-limit tiers require
  credit card + KYC.
- **OpenAI compatibility:** Yes.
- **Context/rate:** Catalog-dependent; check the chosen model's context.
- **Data terms:** EU/Paris hosting, GDPR posture; blog claims no data kept
  by default.
- **Seat verdict:** 1M tokens ≈ 18 seat prompts. Worth it if the card/KYC
  gate is acceptable; otherwise skip.
- Sources: https://www.scaleway.com/en/blog/enterprise-ready-generative-apis/ ,
  https://www.scaleway.com/en/docs/generative-apis/faq/ ,
  https://www.scaleway.com/en/model-as-a-service-signup/

### Cerebras

- **Allowance/reset:** $5 free credits for new accounts **after adding a
  verified payment method**; credits expire in 30 days; no charge until a
  purchase. Skipping the payment method leaves Playground/API inactive.
- **Card/phone/signup:** Card required (verification only).
- **OpenAI compatibility:** Yes.
- **Context/rate:** Free-trial context: Inkling 64K, GPT-OSS 65K, Qwen
  64K — a 55k prompt leaves ~9–10k for output and tool growth. Free Trial
  limits include 30K uncached TPM (GPT-OSS 120B: 5 RPM, 90K total TPM,
  1M TPH/TPD) — the uncached-TPM cap blocks a 55k prompt unless prompt
  caching makes most tokens cached.
- **Seat verdict:** Marginal. Only if seat prompts are cache-stable and
  the card gate is accepted.
- Sources: https://inference-docs.cerebras.ai/support/rate-limits ,
  https://inference-docs.cerebras.ai/models/overview

### SiliconFlow

- **Allowance/reset:** International pricing FAQ advertises "$1 in free
  credits" to start, no minimum commitment; a Dec 2026 hands-on account
  showed $0.00 balance yet several console-marked free models answered.
  Free models have fixed limits the docs do not print.
- **Card/phone/signup:** Google/GitHub sign-in reported; no card.
- **OpenAI compatibility:** Yes — `https://api.siliconflow.com/v1`.
- **Context/rate:** Paid-model rate tiers start at L0: 1,000 RPM /
  **40,000 TPM per account** — below one 55k seat prompt. Free-model
  limits unpublished.
- **Seat verdict:** Overflow for small-prompt agents only; seat prompt
  likely exceeds TPM. Low priority.

### ModelScope

- **Allowance/reset:** Conflicting reports: 2,000 calls/day total
  (≤200/model) vs Magicube metering (200/day login + 50/day after Alibaba
  Cloud link; calls cost ~0.5/1/2 Magicubes). Official limits page is
  JS-rendered and was not cleanly verified.
- **Card/phone/signup:** Alibaba Cloud account binding and real-name
  verification reported required.
- **OpenAI compatibility:** Reported `https://api-inference.modelscope.cn/v1`.
- **Seat verdict:** Identity gate + unverified quota = weak. Skip unless
  the Alibaba account from Model Studio makes this trivial later.

### LLM7

- **Allowance/reset:** Older official limits (via secondary): free token
  1 req/sec, 60/min, 250/hour, 100,000 tokens/24h. A Dec 2026 check
  claimed the limits page 404s and the site is pay-as-you-go with no
  published free plan.
- **Seat verdict:** Unverified and too small either way (<2 seat
  prompts/day at the old quota). Skip.
- Source to recheck: https://docs.llm7.io/limits

### Novita

- **Allowance/reset:** $100 promotional credit is for **Agent Sandbox**
  compute (CPU/RAM/storage, 90 days, setup survey, no card) — model calls
  inside the sandbox bill separately. Model API new-user voucher ~$1
  after adding a card; manual top-up must exceed $10.
- **Seat verdict:** Not a seat lane. The sandbox credit is separately
  interesting for sandboxed-agent work.

---

## Provider detail — checked and not free for seats

### Groq

- Free/base rate limits (official page, Dec 2026): e.g.
  `openai/gpt-oss-120b` 10 RPM, 100 RPD, **8K TPM**, 200K TPD;
  `qwen/qwen3.8-27b` the same class. Limits are organization-level; exact
  limits live in the account. Developer upgrade requires a payment method.
- OpenAI-compatible, large model contexts — irrelevant: 8K TPM cannot
  carry a 55k seat prompt. Useful only for small-prompt specialist calls.
- Sources: https://console.groq.com/docs/rate-limits ,
  https://console.groq.com/docs/billing-faqs

### Mistral

- Free mode includes a monthly Vibe/Studio allowance but **no API usage**.
  API keys can be created, but chat completions fail with HTTP 402
  (code 2314) until pay-as-you-go prepaid credits or a Pro/Max/Team plan.
  No card for Free mode. Contexts up to 256k do not matter without API
  access. The HQ Mistral Vibe allowance (out since 2026-12-22, reset
  reported 2027-01-09) is a coding-agent lane, not an API lane.
- Sources: https://docs.mistral.ai/admin/billing-usage/usage-limits ,
  https://docs.mistral.ai/resources/glossary ,
  https://docs.mistral.ai/resources/known-limitations

### Hugging Face Inference Providers

- Official pricing: Free Users receive **no** monthly credits; PRO is
  $2/month with $2/seat/month credits. OpenAI-compatible router at
  `https://router.huggingface.co/v1`. Older "$0.10/month free" figures
  are superseded by the current official page.
- Source: https://huggingface.co/docs/inference-providers/en/pricing?python-clients=openai

### xAI

- No current official published free API credit found. The $25/month
  figure was a 2024 public-beta program; a $150/month data-sharing
  program is not in current docs and is account-specific/unconfirmed.
  API access is prepaid. Do not budget free xAI credits unless the
  console Billing page shows them. The Grok subscription/CLI lane in HQ
  is a separate thing from xAI API credits.

### Together

- Every new organization is Limited tier until a first credit purchase of
  at least $15; free/promotional credits do not lift the tier or count as
  a purchase; API key creation itself requires the purchase. A free model
  exists in the catalog but the locked tier blocks use.
- Sources: https://docs.together.ai/docs/administration/billing ,
  https://docs.together.ai/docs/quickstart

### Fireworks

- Paid Nexus plans and per-token serverless pricing. "Free" items are
  Serverless Training for two models — training, not inference. The docs
  index references a "$1 starter credit" FAQ; amount/terms were not
  verified in this sweep and would be tiny regardless.
- Sources: https://docs.fireworks.ai/serverless/pricing ,
  https://docs.fireworks.ai/fine-tuning/training-api/free-training

### Nebius

- No official free-credit or trial terms found in this sweep. Treat as no
  published free lane until a primary source says otherwise.

### DeepSeek (direct API)

- No free tier; prepaid balance, per-token billing. Cheap — and cache-hit
  input is very cheap, which suits a stable 55k system prompt — but it is
  spending, so it sits outside this sweep. The writer-model key already in
  the Vault (`custom.deepseek`) is the existing paid route.

### Ollama Cloud

- Current docs: cloud models require a paid plan or purchased usage
  credits; zero-data-retention posture and OpenAI/Anthropic-compatible
  endpoints. No free cloud allowance found. Local Ollama is free but the
  HQ VPS (4 cores / 8GB) cannot serve seat-class models.
- Sources: https://docs.ollama.com/cloud/faq ,
  https://docs.ollama.com/cloud/models ,
  https://docs.ollama.com/api/authentication

### AI Horde (already in Vault)

- Free and key exists, but the context ceiling (~12,288 tokens) is below
  the seat prompt. Small-prompt specialist calls only.

---

## Connect queue — execution order and gates

One account per provider. Stop at signup terms, CAPTCHA, phone, KYC,
payment method, and credential entry — those are owner steps; keys go
through secure entry / Vault, never chat. No spending anywhere in this
queue.

1. **Cohere trial** — signup (owner), trial key via secure entry, then
   prove one seat call incl. tool-calling shape; wrap Chat V2 if the
   OpenAI shape does not fit OpenBot's custom provider.
2. **Alibaba Model Studio (Singapore)** — signup + account information
   (owner), activate Singapore region, **enable Free Quota Only before
   first call**, key via secure entry, assign one seat, rotate models as
   quotas drain. Watch the 90-day expiry from activation.
3. **OVHcloud anonymous test** — no signup: one 55k seat-shaped call
   against a >55k-context catalog model at 2 RPM; if it answers, wire as
   overflow. Authenticated tier only if a payment-method project is
   approved later.
4. **BytePlus ModelArk** — verify the 500k/model free tokens on the
   official page first; registration + enterprise information is an owner
   step; enable Free Tokens Only before first call.
5. **Cloudflare Workers AI burn test** — existing account: one 55k prompt
   on a free-catalog model, read the Neuron cost, extrapolate seat
   calls/day from 10,000 Neurons/day.
6. **NVIDIA NIM terms/quota check** — re-probe the existing endpoint after
   the model switch; confirm Developer Program terms and any phone gate
   before assigning a seat. Internal/prototyping use only.
7. **Scaleway 1M tokens** — only if card + KYC gate is accepted (owner
   decision); otherwise skip.
8. **SambaNova** — overflow; signup gates (CAPTCHA/terms) are owner steps.
   Low priority given ~3 seat calls/day/model.

Hardening for lanes already wired (no new signup):

- Gemini Slots 1/11/12/13: test and assign once the provider list
  refreshes; keep one seat per project, Medium effort, trimmed tools.
- OpenRouter: 50 RPD/account is the cap; the $10 purchase for 1,000 RPD
  is a spending decision, not taken here.
- Z.ai: measure the real rate limit with one seat under load before
  trusting it as more than overflow.
- Kilo Auto Free: internal HQ work only — upstream logging terms.
- Every free lane: no client/personal/confidential data until that
  provider's data terms are read and cleared.

## Caveats

- Free allowances, model catalogs, and rate limits change without notice;
  every figure here is "as published 2026-12-26" and must be re-verified
  at connect time.
- Unverified items are labeled as such: BytePlus free-token terms,
  SiliconFlow free-model limits, ModelScope quota, LLM7 status, Fireworks
  starter credit, Nebius, Z.ai rate limits/context, NVIDIA exact
  credit/rate/phone gate, GitHub Models current status.
- Trial credits expire (Alibaba 90 days, Cerebras 30 days); standing free
  tiers reset (OpenRouter/Cloudflare daily UTC, Gemini daily Pacific,
  Cohere monthly). Plan seat assignments so an expiry degrades to
  overflow, not to a dead seat.
- Delegate-agent credits (Manus — connected and tested 2026-12-26 —
  Genspark, Kiro, Copilot, Junie, CodeBuddy, Qoder, Devin/Windsurf,
  Autohand) are a separate bucket from API lanes and are not ranked here.
