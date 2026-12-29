# Dark-Web Exposure Adapter — Policy (design/mock only)

Status: **interface + mock only. No Tor access, no scraping, no install,
no network.** `darkweb_exposure.py`, tests `tests/test_darkweb_exposure.py`.

## What Oniux is / is not

Oniux is a Rust tool that routes an application's traffic through Tor
network namespaces (isolation/transport). It is **not a scraper and not
a data source**, and it is not a dependency here. Routing traffic over
Tor would not make dark-web scraping safe, legal, or useful for CARD
facts, so this design contains no Tor/Oniux path at all.

## Purpose — the only permitted use

Owner-authorized **exposure alerts about the owner's own assets**:
brand, domain, business email — breach mentions, credential-leak
mentions (counts only), impersonation, lookalike domains, phishing-kit
mentions. Defensive only: rotate credentials, enforce MFA, takedown via
platform/registrar channels, warn customers on owned channels.

Explicitly not a purpose: enriching CARD facts, competitor intelligence,
lead generation, finding "any other information that will help," buying
or downloading leaked data, contacting sellers/forums, or monitoring
third parties (competitors, customers, employees, individuals).

## Authorization gate

- Written owner authorization naming each asset (brand/domain/business
  email), purpose fixed to breach/impersonation alerts, with an expiry.
- No authorization / out-of-scope asset / expired / wrong purpose ->
  query refused in code (`ExposureAuthorization.validate`), mock included.
- A future live provider requires separate explicit authorization,
  spending approval, and terms review. It would be a **licensed clearnet
  threat-intelligence API**, never agent browsing of onion services.

## Appendix-only rule

- Findings live under `appendix.darkweb_exposure` with
  `acting: false, quotable: false`, source rank **1 (lowest)** — below
  inferred (5), social (10), meta (20), visible (30), schema (40).
- Never merged into claims; attaching the appendix does not change
  claims, `record_hash`, or `content_hash`.
- The CARD validator rejects any `darkweb_exposure` claim in the acting
  layer. Alerts never resolve a null, settle a conflict, fill coverage,
  or get quoted to customers. Each alert becomes an **owner question**
  with a defensive recommended action.

## Data minimization / safety gates

- **No leaked credential values, ever.** Records carrying password /
  credential / secret / token / key fields are dropped whole, values
  unread. Only category, severity, dates, and count hints survive.
- **No personal data.** Third-party emails/phones are redacted from
  summaries; SSN-like or `.onion` content drops the whole finding.
  The queried business email is stored as hash + domain only.
- **Prohibited content drops unexamined** by category label: CSAM,
  weapons, drugs, stolen-data sales, personal-data dumps, malware /
  exploit sales, violence, trafficking, counterfeit documents. We do
  not fetch, store, summarize, or link such content. No `.onion` URLs
  are stored. Unknown categories drop too (allowlist, not denylist).
- Only allowlisted provider fields are read; raw content/dumps/records
  fields cause a drop. Dropped items are logged as reason + count only,
  never content.
- Recommended actions are defensive and off-dark-web. Never instruct
  anyone to access, buy from, or contact a dark-web source.

## Agent-native shape

The adapter is one sandboxed MCP-style tool among the extractor tools
(Python orchestration; a future Rust sidecar could own the sanitization
gate, Elixir the alert swarm, TypeScript the owner-review surface).
Machine contract first: authorization object in, appendix alerts +
owner questions out, hard refusals as errors — an agent cannot talk
its way past the gates because they are deterministic code, and a
decision model (Jev-style) may only prioritize owner questions, never
admit a finding.

## Open decisions before any live version

1. Provider choice + terms (data provenance, retention, resale limits).
2. Retention period for appendix alerts and who can view them.
3. Alert delivery channel and severity threshold for owner interruption.
4. Legal review for the jurisdictions clients operate in.

## LifeLock-style exposure provider plan (no signup/spending/key)

Yes — the legitimate version of "dark web monitoring" is exactly what
LifeLock-style services sell: a licensed provider maintains breach /
leak corpora and alerts subscribers when their identifiers appear.
NostLink rents that rail; it never scrapes onion services itself.

### Provider: Have I Been Pwned (HIBP)

- **Core** — monitor your **own domain** (breaches affecting addresses
  at that domain, domain-search API): **from $4.39/mo billed annually**
  (task-supplied figure, 2026-12-25; verify current pricing/terms on
  HIBP before quoting or signup).
- **Pro** — monitor **customer/third-party domains** (the tier required
  to watch domains you do not own/control): **$379/mo** (same verify
  caveat). NostLink does not buy Pro to monitor clients centrally.
- **Client-funds-own-Core model** (matches client-owns-stack rule):
  each client holds their own HIBP Core subscription + API key in their
  own instance/Vault; NostLink wires the alert workflow and charges
  setup + monthly management. No shared key, no NostLink-held client
  breach data, client keeps monitoring if they leave. NostLink's own
  domain gets its own Core when owner approves the spend.
- Domain ownership verification (DNS TXT / file / meta) is the consent
  proof — aligns with the authorization gate above; no verification,
  no monitoring.

### NostLink alert workflow

1. Provider alert (new breach for domain / new paste mention) ->
   sanitization gates in `darkweb_exposure.py` (counts/categories/dates
   only; credential values and personal data dropped unread).
2. Appendix alert (`acting/quotable: false`, rank 1) + owner question,
   severity-ordered; Jev-style decision may prioritize, never admit.
3. Defensive playbook handed to owner: **rotate** affected passwords,
   **enforce MFA** (passkeys preferred), check **DMARC/SPF/DKIM** and
   lookalike-domain phishing risk, warn staff/customers on owned
   channels, registrar/platform takedown for impersonation.
4. Resolution logged (rotated date, MFA on) in appendix; CARD acting
   layer untouched. Weekly summary line: exposure alerts open/closed.

### Pwned Passwords k-anonymity check (free, design only)

- HIBP Pwned Passwords range API: client hashes password with SHA-1
  locally, sends only the **first 5 hex chars** of the hash, receives
  all suffixes in that bucket, compares locally. Password and full
  hash never leave the client; provider cannot tell which password
  was checked (k-anonymity). Free, no key for the range endpoint.
- NostLink use: owner/staff password hygiene check at onboarding and
  after any alert — "this password appears N times in known breaches,
  change it" — run client-side/in client instance, result count only
  recorded, password never logged/stored/transmitted.
- Not implemented yet; design only, no network calls in this repo.

### Status

Plan only. No HIBP signup, spending, key, or network call has been
made. Live wiring needs owner word + client Core subscription +
terms review, per authorization gate above.
