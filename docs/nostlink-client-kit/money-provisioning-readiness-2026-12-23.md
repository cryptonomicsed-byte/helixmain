# NostLink money & provisioning readiness packet — 2026-12-23

Status: **DRAFT / INTERNAL READINESS ONLY.** No account changes, payment links,
products, subscriptions, invoices, spending, publishing, outreach, or credential
use were performed for this packet.

Sources read: master checklist §5–6; approved tier matrix (owner confirmed
2026-12-22 18:02 EST); stack cost map and full-plan scope/tier map
(2026-12-22); one-pager; access map; client-zero readiness. Vendor prices and
processor features/fees must be verified live at setup/checkout before quoting
a client. Elite $2,500 and the footprint repackage remain **proposed**, so they
are excluded from the payment catalog below until approved.

## Locked commercial terms to encode

| Tier | Monthly | Setup | Founding-five setup (50%) | AutoPay monthly (−5%) | Annual prepay (setup waived) |
|---|---:|---:|---:|---:|---:|
| Lean | $299 | $750 | $375 | $284.05 | $3,588/yr |
| Assistant | $500 | $1,000 | $500 | $475.00 | $6,000/yr |
| Full | $1,500 | $1,500 | $750 | $1,425.00 | $18,000/yr |

Approved terms around the prices:

- Founding five: half setup, lifetime grandfathered rate/perks while
  continuously subscribed, testimonial/case-study rights, six-month initial
  term, then month-to-month, 30-day cancel.
- AutoPay: 5% off the monthly tier price. Annual prepay waives setup.
- Client owns card, SID, instance, data, and stack accounts; no lock-in.
  Stack subscriptions are client-funded on client-owned accounts (see §3).
- Pass-throughs: ad spend at cost prepaid; other client-funded items at cost
  +15%, default $250/mo pre-approved cap, pause at cap. Late fee 1.5%/mo.
  Pause allowance 1 month/yr (Full 2).
- Overage rates (approved matrix): phone $0.25/min, SMS $0.05, post $25,
  video $2.50/sec (min $50), review reply $5, translation $0.10/word,
  support $75/hr, extra card $10/mo, QR $10/mo, door $25/mo, CRM seat $25/mo.

### First-invoice arithmetic (before tax/fees/pass-throughs)

| Scenario | Lean | Assistant | Full |
|---|---:|---:|---:|
| Standard: setup + first month | $1,049 | $1,500 | $3,000 |
| Founding: half setup + first month | $674 | $1,000 | $2,250 |
| Founding + AutoPay first month | $659.05 | $975 | $2,175 |
| Annual prepay (setup waived) | $3,588 | $6,000 | $18,000 |

### Open pricing-policy decisions (owner, before catalog build)

1. Does AutoPay 5% stack on annual prepay? Current files do not say. Do not
   encode stacking until decided.
2. Is setup charged in full on day one, split (e.g. 50/50), or due before
   provisioning starts? Recommendation: setup + first month collected before
   provisioning; work starts on cleared payment.
3. Refund policy for setup and annual prepay, and what happens to the
   grandfathered founding rate after a pause/cancel/restart.
4. Tax handling: whether prices are tax-exclusive and which processor tax
   tool/jurisdictions apply. Needs owner/accountant confirmation; do not guess
   in the catalog.
5. Which processor is primary (Stripe vs Square, §1) and whether the other is
   kept only as backup/in-person.
6. Elite/repackage: excluded until approved; if approved, add as separate
   products rather than editing live prices in place.

## 1. Stripe / Square product & payment-link setup checklist

Marketplace state on file: Stripe and Square were connected 2026-12-22, but
KYC, products, links, and live payment were **not verified**. Payment readiness
was deferred by owner decision (in-person first clients; KYC at conversion).
Nothing below has been created.

Recommendation: pick **one primary** processor for subscriptions/payment links
to avoid duplicate catalogs, dunning rules, and reconciliation. Keep the other
only if there is a named job for it (e.g. in-person card reader). Owner picks.

### Owner-only account steps (cannot be delegated)

- [ ] Complete processor KYC/identity verification and business profile
      (legal name, EIN/SSN as required by the processor, address, industry).
- [ ] Connect the payout bank account; confirm payout schedule and holds.
- [ ] Confirm tax settings and whether automatic tax calculation is enabled.
- [ ] Approve final product names/descriptions, refund/cancel terms, and the
      statement descriptor clients will see.
- [ ] Approve any live-mode activation and the first real charge.
- [ ] Decide primary processor and whether test-mode products are mirrored.

### Agent-doable catalog build (after owner approval, test mode first)

Create products/prices exactly once; never edit a live price in place — add a
new price and archive the old one so existing subscribers keep their rate
(protects founding grandfathering).

- [ ] Product: `NostLink Lean` — recurring $299/mo; annual $3,588/yr.
- [ ] Product: `NostLink Assistant` — recurring $500/mo; annual $6,000/yr.
- [ ] Product: `NostLink Full` — recurring $1,500/mo; annual $18,000/yr.
- [ ] One-time setup prices: Lean $750, Assistant $1,000, Full $1,500.
- [ ] Founding setup: either separate one-time prices ($375/$500/$750) or a
      50%-off setup coupon restricted to founding cohort; record which.
- [ ] AutoPay: 5% recurring discount applied only when a saved payment method
      with automatic collection is active; define removal if AutoPay lapses.
      (Mechanism differs by processor — verify coupon/discount/subscription
      behavior live; do not promise until tested in test mode.)
- [ ] Annual prices carry no setup line item (setup waived), not a $0 setup
      that later tooling might re-charge.
- [ ] Overage/pass-through: metered or invoice-line process for phone/SMS/
      posts/video/support overages at approved rates; $250/mo pass-through
      cap with pause-at-cap alert.
- [ ] Metadata on every product/subscription: tier, founding cohort flag,
      client id, card id, instance id — so billing, card, and instance can be
      reconciled without spreadsheets.
- [ ] Payment links (only after approval): one per tier for
      setup+first month, founding variant, and annual variant; collect
      business name, contact email/phone, and agreement acceptance at
      checkout; success page states next step (intake/confirmation), not
      instant provisioning.
- [ ] Dunning: retry schedule, grace period, service-pause rule, and owner
      alert before any client-facing pause. Late fee 1.5%/mo only if terms
      and processor settings both support it.
- [ ] Receipts/invoices show tier, setup vs subscription, founding/AutoPay/
      annual adjustments as separate lines; client stack subscriptions are
      **not** on NostLink invoices (client pays vendors direct).
- [ ] Test-mode end-to-end: subscribe, founding setup, AutoPay discount,
      annual waiver, failed payment retry, cancel at term end, refund path.
      Record evidence before live mode.
- [ ] Webhook/reconciliation: payment success → provisioning queue (§4);
      payment failure/cancel → pause/offboarding queue; no provisioning on
      an unpaid or disputed first invoice.

### Square-specific notes to verify live

- Subscription plan cadence, setup-fee handling, discount/AutoPay mechanics,
  and payment-link capabilities differ from Stripe; verify each locked term
  can be represented exactly before choosing Square as primary.
- If Square is kept for in-person payments, define how an in-person setup
  payment is recorded against the subscription so provisioning still gates
  on cleared funds.

## 2. What the client pays NostLink vs vendors

Client all-in (tier + client-funded stack, from stack cost map; verify live):

| Tier | NostLink tier | Client-funded stack/mo | Client all-in/mo |
|---|---:|---:|---:|
| Lean | $299 | ~$31 | ~$330 |
| Assistant | $500 | ~$90 | ~$590 |
| Full | $1,500 | ~$163 (Gemini Pro) | ~$1,663 |
| Full + Gemini Ultra option | $1,500 | ~$243 | ~$1,743 |

Stack by tier (client-owned accounts, NostLink operates):

- Lean: Cartesia Pro $5, Gemini Pro $19.99, CapCut Free, client VPS ~$5–7,
  Buffer Free. Signal House US SMS/number/SIP is the approved carrier
  direction (client-zero trial created 2026-12-23, $25 credit, KYC call
  2026-12-28) — client pricing/terms still to verify post-KYC before quoting.
- Assistant: Lean stack + Higgsfield Plus $59.
- Full: Cartesia Startup $49, Gemini Pro $19.99, Higgsfield Plus $59,
  HeyGen Creator $29, VPS ~$5–7. One video aggregator per client; never
  free/watermarked tiers for client posts.
- If a client already pays a subscription direct, credit actuals; no
  double-charge. Annual vendor billing discounts exist; quote monthly as
  list, annual as an option, verified at checkout.

## 3. Client-funded stack account checklist (per client)

Owner/client steps are marked (C); NostLink agent steps (A). Credentials go
through secure vault/flows only — never chat, email, or shared documents.

- [ ] (C) Client creates/owns accounts: Google/Gemini, Cartesia, Signal House
      (US SMS/number/SIP where applicable), Buffer, Higgsfield/HeyGen by
      tier, Cloudflare/HubSpot/Pomelli as needed, VPS provider.
- [ ] (C) Client adds own payment method to each vendor; NostLink never puts
      client usage on NostLink cards.
- [ ] (A) Record account inventory: vendor, plan, owner email, renewal date,
      monthly cost, caps/credits, where keys live (vault reference only).
- [ ] (A) Set usage caps/alerts: Cartesia overages enabled deliberately with
      client-approved cap (off by default); pass-through $250/mo cap;
      credit-expiry reminders (monthly credits generally do not roll over).
- [ ] (A) Verify commercial-use terms per vendor/tier before client work;
      disclose Gemini commercial-licence ambiguity; no free-tier client posts.
- [ ] (A) Confirm number/voice setup: Cartesia number vs Signal House
      SIP/number routing, forwarding/escalation to client, recording/
      transcription pricing verified before promising inclusion.
- [ ] (A) Offboarding export list per account: what transfers, what the
      client keeps paying, what NostLink access is revoked.

## 4. Per-client VPS / OpenBot provisioning runbook (manual first)

Doctrine: paid + confirmed client gets their **own** ~$5–7 VPS and own OpenBot
instance from client one. Never pile clients into HQ. HQ is owner-only.
Provisioner/connect-order templates were tested 2026-12-22 (checklist 5.2);
this is the manual runbook until automation is proven.

### Gate 0 — before provisioning

- [ ] Signed agreement + confirmation answers approved; CARD.md owner-confirmed
      (draft = untrusted; nulls stay null; inferred never overwrites confirmed).
- [ ] First invoice cleared (setup + first month, or annual). No cleared
      payment, no provisioning.
- [ ] Tier, founding status, AutoPay/annual terms recorded in billing metadata.
- [ ] Client stack accounts created/funded (§3) or a dated plan for each.

### Provision

- [ ] Create client VPS in client's name/account where possible; record
      provider, region, size, IP/hostname, renewal, snapshot policy.
- [ ] Harden host: updates, SSH keys only, firewall default-deny, fail2ban or
      equivalent, automatic security updates, time sync, disk alerts.
- [ ] Install OpenBot instance; pin version; record version/commit. Do not
      auto-upgrade a client instance without a tested rollback.
- [ ] Duplicate only proven HQ seats for the tier; lead/closer/social/brand/
      flow seats are HQ-only and never client seats.
- [ ] Inject confirmed CARD.md + SID (cast status unless owner/client directs
      mint/anchor); wire QR/chat/phone/social doors for the tier.
- [ ] Connect client-funded providers/models; set caps and fallbacks; test
      each lane with a harmless prompt/call.
- [ ] Backups: scheduled snapshot/backup of instance + card + config; test a
      restore before go-live, not after an incident.
- [ ] Monitoring: uptime, disk/RAM, provider-lane health, failed-payment and
      cap alerts routed to HQ, client summary weekly.

### Acceptance tests (evidence required)

- [ ] Agent answers known questions only from confirmed CARD; unknown →
      escalates; null price/phone never invented.
- [ ] QR/chat/phone/social doors reach the same card/agent; forwarding/
      escalation reaches the client.
- [ ] Lead capture lands in CRM with dedupe/consent; follow-up draft created;
      weekly summary generated from real events.
- [ ] Billing metadata matches tier/founding/AutoPay; stack inventory matches
      actual client accounts.
- [ ] Restore-from-backup test passed; rollback version recorded.

### Pause / cancel / offboard

- [ ] Pause: stop doors/agents cleanly, keep data/card exportable, note
      grandfathering effect of pause vs cancel (owner policy, §1 decisions).
- [ ] Cancel: 30-day rule after initial term; export card, SID, data, media,
      CRM records, and account inventory to client; revoke NostLink access;
      client keeps instance/accounts (no lock-in).
- [ ] Failed payment: dunning/grace per §1; pause only after owner alert and
      agreed grace; never delete client data for non-payment without terms.

## 5. Contabo HQ hardening checklist (checklist 5.3)

HQ host: Contabo `vmi3841448`, 4 vCPU / ~8GB RAM, renewal 2027-01-12. Cue is
a separate hosted machine (8 vCPU / 23GiB) — do not pace Cue by Contabo RAM,
and do not treat local clones as deploy truth. Current gaps on file: no MFA,
snapshots, backup, or firewall verified yet.

### Owner-only

- [ ] Enable MFA on Contabo account; store recovery codes in secure vault.
- [ ] Approve snapshot/backup plan and any added monthly cost.
- [ ] Approve firewall rule changes and any maintenance/restart window.
- [ ] Confirm who holds Contabo, Cloudflare, DuckDNS, and domain registrar
      access; remove stale access.

### Agent-doable (after owner approval where marked)

- [ ] Inventory: services/ports/processes, OpenBot version/commit, tunnel
      ingress (dashboard/SID/mesh/voice/caller doors), DuckDNS updater,
      Caddy config, cron/routines, disk/RAM headroom.
- [ ] Firewall: default-deny inbound; expose only required doors, preferably
      via Cloudflare Tunnel; SSH key-only, no password auth; document rules.
- [ ] Snapshots: enable provider snapshot schedule if approved; label
      pre-change snapshots before upgrades/restarts.
- [ ] Backups: off-box backup of HQ config, Library/templates, card/SID
      files, routines, and repo mirrors; encrypted; retention defined.
- [ ] Restore test: rebuild HQ services from backup on a scratch target or
      documented dry run; record time and gaps.
- [ ] Updates: OS security updates, OpenBot update policy (0.95.0 deferred;
      upgrade only with snapshot + rollback + owner word).
- [ ] Monitoring/alerts: host up, tunnel healthy, doors HTTP 200, disk/RAM,
      Flow Keeper routine success, provider-lane failures.
- [ ] Secrets hygiene: keys in vault only; rotate anything exposed; blank
      provider slots (openrouter2/nvidia-nim) are owner-paste only.
- [ ] Record completion evidence against checklist 5.3; do not check it off
      on intention.

## 6. Owner-only summary (one list)

1. Pick primary processor (Stripe vs Square) and complete KYC/payout/tax setup.
2. Decide AutoPay-on-annual stacking, setup timing/split, refund policy,
   grandfathering after pause/cancel, and tax treatment.
3. Approve product names/descriptions, terms, descriptor, live activation,
   and first real charge.
4. Attend Signal House KYC call 2026-12-28 11:30 AM ET; approve any client
   telephony pricing after post-KYC verification.
5. Contabo MFA, snapshot/backup spend, firewall/restart approvals.
6. Elite/repackage approval before either enters the catalog.
7. Outreach launch word and closer-draft approval (checklist 6.2–6.3) —
   payment readiness does not authorize outreach.

## 7. Agent next steps (no owner input needed)

- [ ] Keep this packet reconciled with HQ checklist status and tier files.
- [ ] Draft exact product descriptions, checkout fields, receipt lines, and
      dunning messages for owner approval (drafts only).
- [ ] Draft client stack-account inventory template and provisioning evidence
      checklist from §3–4.
- [ ] Verify processor feature fit (AutoPay discount mechanics, setup fees,
      founding coupons, annual waiver) from official docs; flag any term that
      cannot be represented exactly.
- [ ] Prepare Contabo inventory/hardening plan with exact commands for owner
      approval; execute nothing that changes host state without that approval.
