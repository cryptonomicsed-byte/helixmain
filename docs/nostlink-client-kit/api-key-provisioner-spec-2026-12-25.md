# NostLink API-Key Provisioner — Implementation Spec

Date: 2026-12-25. Status: design only. No signups, spending, credential entry, or key creation authorized by this document. Each provider run needs its own owner go-ahead naming the provider.

## 1. What this is

A provisioner agent that uses its own computer/browser, signed in as the company, to:

1. Open a free-tier provider's signup/console.
2. Register with the company Gmail (`techgnosis.swibe@gmail.com`) where terms allow.
3. Create a scoped API key.
4. Store the key directly into the Vault — the value never passes through chat, logs, screenshots, memory, or another agent's context.
5. Run a harmless test probe (one tiny completion / models list).
6. Update the provider table with name, scope, limits, reset window, terms notes, and probe result — never the value.

This is the setup discussed 2026-12-24/25: API-first, MCP/browser fallback, secrets broker, human only for identity/payment/KYC/2SV/CAPTCHA/phone.

## 2. Current state (verified, names/scopes only)

- NostLink OpenBot Vault entries verified 2026-12-24, all All-agents scope: `CARTESIA`, `GEMINI_AI_STUDIO`, `GEMINI_AI_STUDIO2`, `ELEVEN_LABS`. No `GEMINI_API_KEY` entry.
- NostLink Providers: Gemini connected with 5 accounts. Cartesia is Vault-only, not an LLM provider lane.
- Provider keys can only be added under the **NostLink** instance, not Helixmain. Helixmain Bino is coding/executor/coordinator; do not duplicate keys there.
- Company Google login is in OpenBot Vault (Logins). Pomelli precedent 2026-12-20: agent signed in itself from Vault, Google accepted password, stopped at 2-Step Verification, owner approval completed it. That is the model for every stop point below.
- Existing free lanes in use: Groq, Gemini/AI Studio, OpenRouter `:free`, Cloudflare Workers AI, OpenCode (six accounts, opencode2–7 on Helixmain), Z.ai, Ollama (cloud subscription-gated, local not installed/viable on Contabo), Kilo Auto Free (lane existed Dec 21), Mistral (Vibe allowance out, reset ~2027-01-09), Cline free, Antigravity, Kiro.
- Blank slots known: `openrouter2`, `nvidia-nim`. `operator-keys.json` absent.
- Muse SSH to Contabo verified 2026-12-25 as `muse@vmi3841448`, writable agent-voice + caller-site only. Muse cannot read Vault values and must not try.
- Standing limits: no paid multi-account/key farming/IP rotation beyond existing authorized accounts; one account per provider per company identity unless provider terms explicitly allow more; no bypassing CAPTCHA/2SV/KYC/terms.

## 3. Architecture

### 3.1 Roles

| Role | Who | Job |
|---|---|---|
| Provisioner agent | Dedicated NostLink HQ seat (new SID, one job) | Browser signup, key creation, Vault write, probe, table update |
| Browser profile | OpenBot shared profile signed in as company Gmail, or Muse browser when owner directs | Persistent trusted session; profile is company identity, not personal |
| Vault | NostLink OpenBot Vault | System of record for key values; scoped entries |
| Secrets broker | Small service/tool in front of Vault | Agent presents SID + grant; broker checks scope, injects credential into MCP/API/browser call, returns result only |
| Provider router | Existing OpenBot provider config | Consumes broker-injected keys; sticky high-TPM lane, no auto-chain override |
| Audit log | Append-only file/table | Every provision/probe/rotation/revocation event, no values |
| Owner | Human | 2SV/phone tap, CAPTCHA, KYC, payment, legal consent, blank-slot paste when agent route impossible |

### 3.2 SID grants for the provisioner

- Identity: `provisioner` SID, single specialty, no personality swapping.
- Grants: browser (company profile), Vault **write-new + read-metadata** only, provider-table write, probe execution.
- Explicitly denied: Vault read-value for existing keys, spending, payment-method entry, outreach, publishing, deletion of existing keys/accounts, client-instance access.
- Every run is scoped to one named provider + one named key purpose. A run grant expires at run end.

### 3.3 Secrets broker contract

```
request:  { sid, provider, key_name, purpose, target_tool }
checks:   SID grant valid · key scope includes requesting seat · purpose allowed · rate cap
inject:   broker sets Authorization header / env for the single call
return:   tool result only; credential never in agent context, logs, or errors
audit:    timestamp, sid, provider, key_name, purpose, result_status (no value, no prefix beyond last-4 fingerprint if provider shows one)
```

Until the broker exists, interim rule: keys live in Vault with the narrowest scope OpenBot allows, seats reference keys by name, and no seat ever prints, echoes, or screenshots a value. Current All-agents scope on the four verified entries is wider than target; tightening is a Bino/Vault task, owner-approved.

### 3.4 Key naming and scoping

Pattern: `PROVIDER_PURPOSE_ENV` — e.g. `NVIDIA_NIM_HQ_FREE`, `SAMBANOVA_HQ_FREE`, `NOUS_PORTAL_HQ_FREE`, `HF_ROUTER_HQ_FREE`.

- One key per purpose (HQ seats, caller fallback, eval harness, client-zero demo). Never share one key across clients; client keys live in the client's own instance/accounts, client-funded.
- Scope: provisioner + router only where possible; All-agents only when OpenBot scoping forces it, recorded as debt.
- Metadata recorded at creation: provider, account email, plan/tier, limits (RPM/TPM/RPD), reset window, context cap, tool-calling support, data-training terms, commercial-use terms, creation date, probe result, rotation due date.
- Rotation: on suspected exposure immediately; otherwise quarterly for free lanes, on provider notice, or when a seat with access is retired. Rotation = create new → probe → swap router → revoke old → audit both events.
- Revocation: provider console first, then Vault delete, then table update. Never delete the only working lane before replacement probes green.

### 3.5 Standard run procedure

1. **Pre-check**: provider not already provisioned (table + Vault metadata); terms allow company/agent signup and intended use; free tier still exists (verify primary docs same day — free lists rotate).
2. **Signup/login**: company Gmail via Vault login or OAuth. Stop points per §5.
3. **Key creation**: narrowest scope the console offers; name per §3.4; set spend cap $0 / alerts where available.
4. **Vault write**: paste value directly from provider console into Vault entry in the same browser session. No clipboard through chat, no screenshot of the value, no intermediate file.
5. **Probe**: models-list or one ≤50-token completion with a fixed prompt; record status, latency, model id, rate-limit headers if shown.
6. **Table update**: provider table row + audit log entry.
7. **Report**: provider, key name, scope, limits, probe result, stop points hit. No value, no partial value.

### 3.6 Failure handling

- **2SV/CAPTCHA/phone/KYC/payment wall**: stop, report exact screen, owner completes that step in takeover, agent resumes after. Never retry-loop a wall.
- **Email verification**: company Gmail inbox is agent-readable via existing routes; verification links are single-use and used in-session only, never pasted to chat.
- **Key shown once and lost** (browser crash before Vault write): revoke in console, create fresh, audit. Never guess/recover from logs.
- **Probe fails**: check scope/model id/limit headers once; if still failing, mark lane `provisioned-unproven`, do not route seats to it, report.
- **Terms prohibit intended use** (e.g. non-commercial trial): provision only for the allowed use, label the lane accordingly, or skip. Label beats violation.
- **Duplicate account risk**: if console says account exists, stop and reconcile — do not create a second identity to get more quota.
- **Provider table conflict**: table is evidence, not truth; re-probe before routing.

## 4. Per-provider playbooks

Limits below are December 2026 secondary-source checks from the 2026-12-25 search; provisioner must re-verify on the provider's primary docs/console at run time and record what the console actually shows.

### 4.1 New lanes to provision

| Provider | Free shape | Signup needs | Stop points | Terms check | Intended NostLink use |
|---|---|---|---|---|---|
| **NVIDIA NIM** (build.nvidia.com) | ~40 RPM open-model catalog | Company email + phone | **Phone verification likely owner tap**; blank `nvidia-nim` slot already exists | Commercial use of NIM endpoints; model licenses vary | High-TPM HQ seat lane; fills existing blank slot |
| **SambaNova** | 20 RPD, 200K TPD/model | Company email | Card upsell for Developer tier — decline | Free tier commercial terms | Fast burst lane, evals |
| **Cohere** | Trial key 1,000 calls/mo | Company email | None expected | **Non-commercial evaluation only** — label lane `eval-only`, never client traffic | Embed/rerank experiments, CARD eval harness |
| **Hugging Face** | Router, credit-metered | Company email | Payment prompt when credits end — decline | Per-model licenses; router provider data terms | Model breadth, embeddings, fallback |
| **OVHcloud AI Endpoints** | ~2 RPM anonymous | None for anonymous; account for key | None | Anonymous endpoint fair use | Last-resort ping lane only; queue risk |
| **ModelScope** | Up to ~2,000 RPD total (directory claim) | Account; possible region/identity checks | Identity/region wall = stop, report | Data residency, model licenses | Bulk cheap inference if terms clean |
| **Kilo** (Kilo Code gateway) | ~200 req/hr (directory claim); Kilo Auto Free lane existed Dec 21 | Existing lane — verify before new signup | Reconcile existing account first | Gateway data terms | Coding seats |
| **Nous Portal** (Hermes) | `:free` models rotate (Solar Mini 4.5 at Dec 24 check); Free plan 50 RPM / 500K TPM per API docs, free allowance unpublished | Company email, no card | None expected | Free-model list rotates; API key bypasses subscription allowance | Aggregator lane beside OpenRouter; Hermes Agent free web search |

### 4.2 Existing lanes — provisioner maintains, does not re-create

| Provider | State | Provisioner job |
|---|---|---|
| Groq | In use; 1,000 RPD / 200K TPD / 8K TPM per model | Probe + table; TPM is the binding constraint for HQ seats |
| Gemini / AI Studio | Vault `GEMINI_AI_STUDIO(+2)`, 5 provider accounts; API prepayment needed for paid resume, $300 credit excludes Gemini API | Never add billing without owner; free-tier data terms = no sensitive client data |
| OpenRouter | `:free` 50 RPD, 1,000 after one-time $10 credit purchase | $10 top-up is spending — owner decision, not provisioner |
| Cloudflare Workers AI | 10,000 Neurons/day | Probe; frontier models may move to paid |
| OpenCode | Six accounts opencode2–7, Helixmain seats | Existing authorized accounts only; no new farming |
| Z.ai | glm-4.7-flash lane, Flow Keeper churn | Probe; sticky-lane candidate only if TPM fits |
| Ollama | Cloud subscription-gated; local not viable on Contabo 8GB | Skip until GPU/client instance |
| Mistral | Vibe allowance out, reset ~2027-01-09; API free tier reported retired | Re-check at reset; do not provision API key expecting free |
| Cartesia / ElevenLabs | Vault voice keys, not LLM lanes | Out of provisioner scope except metadata/audit |

## 5. Stop points — always owner, never agent

- Google 2-Step Verification / passkey / phone tap.
- Phone-number verification (NVIDIA NIM expected).
- CAPTCHA that the browser cannot legitimately pass as the signed-in company user.
- KYC / identity documents / Signal House-style verification.
- Any payment method, billing enablement, credit purchase (incl. OpenRouter $10, Cerebras card trial, Gemini prepayment).
- Legal consent beyond standard ToS click-through for a free account — and even ToS acceptance is recorded in audit with date + provider.
- Pasting a key the owner generated elsewhere (blank-slot paste stays owner secure-entry).

Agent may do everything up to the wall, then hand over with the exact screen state, like the Pomelli 2026-12-20 precedent.

## 6. Who does what

### Muse browser can do now (owner-directed, per provider)
- Research/verify current free tier + terms on primary docs.
- Drive signup in Muse browser with company Gmail session where already signed in; stop at §5 walls.
- Create key and write it into a Muse-side secure entry **only if** that is the agreed destination; Muse browser cannot write OpenBot Vault directly.

### OpenBot Bino / provisioner seat must do in HQ
- Vault writes (NostLink instance only), scope setting, provider-table updates, router wiring, seat assignment.
- Broker implementation and grant enforcement (native OpenBot SID/grant enforcement is not proven; wrapper must be built).
- Tightening All-agents scope on existing four Vault entries.

### Owner must tap/paste
- 2SV, phone, CAPTCHA, KYC, payment, legal consent.
- Secure paste for any key generated outside the agent browser.
- Per-provider go-ahead; spending decisions (OpenRouter $10, Gemini prepayment, Cerebras).
- Marketplace desktop sign-in (separate blocker, same pattern).

## 7. First pilot — one provider end to end, zero secret exposure

**Pilot provider: Nous Portal** — no card, no phone expected, OpenAI-compatible, aggregator value beside OpenRouter, free list verifiable same day. (NVIDIA NIM is higher value but phone wall makes it pilot #2.)

1. Owner go-ahead naming Nous Portal.
2. Provisioner verifies primary docs: current `:free` list, Free plan limits, commercial terms.
3. Signup with company Gmail in HQ browser profile; stop at any §5 wall.
4. Create key named `NOUS_PORTAL_HQ_FREE`, narrowest scope, $0 spend.
5. Paste directly into NostLink Vault; screenshot only the Vault metadata row (name/scope), never the value.
6. Probe: models list + one tiny completion on the current `:free` model; record latency + limit headers.
7. Update provider table + audit log; assign lane to one non-critical seat (eval harness) first.
8. Report: key name, scope, limits, probe result, terms notes. Success = lane usable by a seat, value seen by no human/agent context, audit complete.

Pilot failure modes rehearsed: free list rotated (record actual), probe 429 (record headers, mark unproven), signup wall (owner tap, resume).

## 8. Build order after pilot

1. Provider table as single evidence-cited board (merge conflicting gate/provider lists).
2. Audit log format + provisioner SID/grants in HQ.
3. Secrets broker wrapper (SID check → inject → result only) with negative test: disallowed seat/purpose must fail.
4. NVIDIA NIM run (owner phone tap), SambaNova, Hugging Face, Kilo reconcile.
5. Cohere eval-only lane; OVH/ModelScope only if terms verify clean.
6. Scope tightening on existing Vault entries; rotation calendar.
7. Client-instance version: same provisioner pattern stamps client-owned keys into client Vault at paid+confirmed, client-funded accounts, HQ never holds client values.

## 9. Hard rules

- No secret value in chat, logs, screenshots, memory, files, or reports — name/scope/limits only.
- One company account per provider; no quota farming, no IP rotation, no identity multiplication.
- Free lanes are for HQ/internal/eval and demo; paying-client front doors run on client-funded paid lanes.
- Terms label travels with the lane (non-commercial, training-on-free-tier, region limits).
- Every run: owner-named provider, audit entry, probe evidence, table update — or it did not happen.
