# Scrape Cadence + Canonical CARD Cost Model
2026-12-28 — proposal, not yet owner-locked into tier pack

## Flow
1. Onboarding: full sweep, all lanes — own DNA extractor, gosom Maps,
   Agent-Reach, MinerU (documents), Botasaurus/Moltskin (JS-heavy/profile),
   Pomelli seed, Apify only as paid fallback.
2. Every source writes provenance claims (source, fetched_at, evidence,
   confidence, hash). Nothing writes CARD directly.
3. Diff vs canonical CARD: unchanged / drifted / new / conflict / vanished.
4. Jev (TypeSafe decision model) adjudicates suggestions only:
   which candidate is most trustworthy, drift severity, ask-owner priority.
   Guard rules already built/tested in jev_decision.py (mock, 22/22):
   never overwrites owner-confirmed, never invents outside candidates,
   exact fields (phone/email/address/hours/price) go to owner question,
   confidence < 0.70 becomes owner question.
5. Client gets a conflict packet (book page / Liaison message):
   "Your site says X, Google says Y, Instagram says Z — which is canonical?"
   One tap per conflict. Answer bumps CARD version + hash chain.
6. Approved CARD re-renders book, QR door, voice/chat grounding. Receipt per run.

## Cadence by tier (proposed)
- Lean $299: full sweep monthly. Cheap hash/drift check on key doors weekly
  (silent, only surfaces if drift).
- Assistant $500: full sweep weekly, drift check daily.
- Full $1,500: drift check daily, full sweep weekly, same-day conflict packet.
  (Daily FULL sweep of all 8 lanes is waste + ToS/rate-limit risk;
  daily drift + weekly full gives the same accuracy.)
- Elite custom: cadence in contract.

## Marginal cost per client (estimates, verify on first client)
Per full sweep:
- Own extractor / Maps / Agent-Reach: local compute, ~$0.00–0.05
- MinerU: CPU minutes on client VPS, ~$0.00–0.10 (only when documents change)
- Botasaurus/Moltskin browser lane: ~$0.05–0.25 compute/proxy if used
- Jev adjudication: $0.042 per million input tokens; a sweep's conflicts
  ≈ 0.2–1M tokens ≈ $0.01–0.04
- LLM semantic pass (BAML-typed, cheap model): ~$0.10–0.50
- Storage: claims/snapshots hash-deduped, MBs ≈ $0.10–1.00/mo
- Apify fallback: only on failure, capped; client-funded account

Monthly marginal total:
- Lean (1 sweep):        under $1
- Assistant (4 sweeps):  ~$2–5
- Full (daily drift + 4 full): ~$5–15, hard cap via Apify budget
Plus client VPS $5–7 already in stack. Human time is the real cost:
conflict packet review is client taps; Liaison spot-check ~15–30 min/mo
at Full, near zero at Lean when no drift.

## Why this sells
"Your digital footprint, audited on schedule. We catch the wrong phone
number on Google, the old menu on your site, the dead booking link —
before your customers do. You approve every change; the CARD is canonical."
Drift report becomes a monthly deliverable even when nothing changed:
"checked 8 sources, 0 drift" is proof of work.

## Elaboration

### Trust ladder (who wins before the client is asked)
1. Owner-confirmed CARD value — never overwritten by any scrape or model.
2. Client's own website schema/structured data + owner-verified GBP.
3. Client's own social profiles (claimed handles only).
4. Aggregators/directories (TripAdvisor, Yelp, Booking, etc.).
5. Inferred/semantic — suggestion only, never canonical.
A lower rung disagreeing with a higher rung = drift report, not a CARD change.
Two same-rung sources disagreeing = conflict packet to client.

### Drift types we classify
- Changed: value differs from canonical (new hours, new phone).
- Vanished: door/link/profile that existed is gone or 404.
- New: new profile, review surge, new offer/menu/document appeared.
- Stale: source still shows old value after CARD updated (fix-the-source task).
- Impostor/duplicate: second GBP/profile claiming the business (Conga flag
  from Batch B QA is exactly this).
- Broken door: booking link dead, QR target down, menu PDF replaced.

### Jev questions per conflict (typed, closed answer space)
- Choice: which candidate is most likely canonical? (candidates only)
- Score: drift severity 1-5 (cosmetic -> revenue-blocking)
- Noul: is this safe to auto-apply without owner? (exact fields: always no)
- Choice: route to owner now / batch weekly / log only
Confidence < 0.70 -> owner question. Jev output is a suggestion record
stored with the claim; the CARD mutation receipt cites owner tap or
auto-apply rule, never "the model decided".

### Conflict packet (client experience)
Delivered in the DNA book + Liaison message. Each item: field, candidates
with source logos/dates, Jev recommendation marked as recommendation,
one-tap [This one] [Neither - type it] [Ignore]. Batch: a monthly packet
is 0-5 taps in the normal case. No packet when zero drift - instead the
proof-of-work line in the monthly report.

### Worked example
Hotel, Assistant tier. Weekly sweep: site schema says check-in 15:00,
Booking says 14:00, GBP hours changed Sunday. Jev: severity 3, route
batch. Packet: 2 taps. CARD v14 -> v15, hash chained, book re-rendered,
voice agent now answers 15:00, stale-source task opened to fix Booking.
Receipt shows sources, Jev suggestion, owner tap, new hash.

### Tier wording (customer-facing draft)
- Lean: "Monthly footprint audit across your website, Google, and socials.
  We flag anything that drifted; you approve every fix."
- Assistant: "Weekly footprint audit + daily drift watch. Conflicts batched
  to you weekly, one tap each."
- Full: "Daily drift watch, weekly full audit, same-day conflict packet.
  Your CARD, book, QR and phone agent always answer from the same truth."

### Risks / guardrails
- Rate limits + ToS: polite crawl, robots respected, official APIs first,
  browser lane only for client's own public pages, Apify capped fallback.
- False drift: hash + evidence span required before a conflict is raised;
  layout-only changes do not raise conflicts.
- Client fatigue: batch, severity-gate, zero-drift = no packet.
- Privacy: public footprint only; no customer data in scrape claims.

### Build order (when authorized)
1. Diff engine on existing extractor claims (have) + drift classifier.
2. Jev live route (needs owner-funded key; mock already tested).
3. Conflict packet page in DNA book + Liaison delivery.
4. Scheduler per tier + receipts + monthly proof-of-work report.
5. Add lanes in order: Maps, Agent-Reach, MinerU, browser lane, Apify cap.
