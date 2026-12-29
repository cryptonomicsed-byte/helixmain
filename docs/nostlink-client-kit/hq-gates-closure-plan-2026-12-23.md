# NostLink HQ gates closure plan — 2026-12-23

Internal plan only. No external action, spending, outreach, publishing,
signup, deletion, credential entry, or push is authorized by this file.
Each gate closes only on evidence listed below, not on a status claim.
Owner items are surfaced **one at a time**; a yes authorizes only that
item's next agent step.

Current state entering this plan:

- Instances verified 2026-12-23: **Helixmain** (formerly Cue, coding),
  **Techgnosis** (formerly OmoKoda, separate ecosystem), **NostLink**
  (formerly OpenBot HQ, ops). Main agent in each: **Bino**.
- NostLink HQ: Flow Keeper recovered (Cycle 59 posted 12:43 EST, 13:00 run
  started on time); gates **0/6 HOLD**; 7 tools>512 seats parked; all other
  seats ready, 0 queued, 0 reviews waiting.
- Helixmain was listed offline at the 12:56–13:01 EST check
  ("Signal closed: session_revoked"). Agent-side Helixmain steps below wait
  on session restoration; NostLink HQ steps do not.
- Licensing was delegated to Muse and applied locally in Helixmain
  (uncommitted/unpushed): open protocols (CARD Protocol, SID, mesh-voice,
  minipae MIT), proprietary company (Helixmain, agent-voice, agent-phone
  core + MIT adapters). Licensing is **not** one of the six HQ gates and
  must not block them.

## Gate map

| Gate | Name | Closes when | Primary blocker type |
|---|---|---|---|
| G1 | Confirmation answers | Owner approves locked answers; proposals separated from facts | Owner decision |
| G2 | Cartesia number | Assigned number proven active, or formally replaced/parked | Agent verification, owner only if purchase/plan |
| G3 | HubSpot 403 | Contacts/owners read succeeds with least-privilege scope; TEST lead round-trip proven | Admin scope, then owner TEST approval |
| G4 | Tools>512 (7 seats) | Each parked seat loads ≤512 tools and passes a smoke task | Platform/tool-surface |
| G5 | Buffer reconciled | HQ records match verified Buffer queue; no duplicate scheduling | Agent reconciliation |
| G6 | Signal House KYC | KYC call completed 2026-12-28 and account restrictions lifted | Owner attendance, then agent verification |

Order of work (parallel where possible): G5 and G2 verification first
(agent-only), G4 smoke-test design while G1 decision is queued, G3 admin
diagnosis, G6 on its fixed date. G1 is the first owner item because other
gates' copy/claims depend on it.

---

## G1 — Confirmation answers

**Now:** Draft exists (`CONFIRMATION-ANSWERS-DRAFT-2026-12-22.md` and HQ
`NostLink/06-confirmation/confirmation-answers-2026-12-23.md`). Locked
material: NostLink, travel first, tiers $299/$500/$1,500, setup
$750/$1,000/$1,500, founding five half setup + grandfathering, client-owns,
agent-first support, contact `swibe.techgnosis@gmail.com`, no
unsubstantiated claims, internal hold on outreach. **Proposals, not
facts:** legal name/entity, registered address, EIN, domain, public phone,
website claims. Five confirmation answers were still owner-pending at the
12:55 EST check.

**Agent steps (no owner needed):**
1. Diff the local draft against the HQ confirmation file; produce one
   consolidated answer sheet with every line tagged `locked`,
   `proposal`, or `null`.
2. Strip or quarantine every proposal line from anything client-facing;
   null phone/domain/legal-entity stay null, never invented.
3. Cross-check tier/setup/founding numbers against the approved tier
   matrix; flag any mismatch as a contradiction, do not silently fix.
4. Prepare the exact one-screen approval summary for the owner item below.

**Owner item (one at a time):**
> "Yes, approve the confirmation answers" — or "No, change item [n]: …"
Proposal lines (legal entity, address, EIN, domain, public phone) are
approved separately, one at a time, only when an external use needs them.

**Evidence to close G1:**
- Consolidated answer sheet with tags, stored in HQ and client-kit.
- Owner approval recorded with date; proposal lines still tagged proposal.
- HQ gate board updated by Bino citing the approval, not asserting it.

**Not authorized by G1:** publishing, outreach, domain purchase, putting a
phone number in CARD/social/QR.

## G2 — Cartesia number

**Now:** Two agents and one assigned number were seen 2026-12-22; number
identity/plan/publishability unverified. Candidate number
`+1 218-231-0953` had a 2026-12-13 release date; HQ phone lookup returned
empty data. CARD phone stays null. Cartesia remains the voice-agent brain;
Signal House is the carrier candidate; Rosie is benchmark only.

**Agent steps (harmless, read-only):**
1. In the company Cartesia account, record: account email, plan, credits,
   numbers list with status/expiry, agent assignments. Screenshot or export
   the numbers page as evidence; never print keys.
2. If the candidate number is present and active, run a no-cost internal
   check only (agent configuration, greeting grounded in CARD, unknown
   escalates). No test call to a real person without owner word.
3. If absent/released, record that plainly and mark G2 "replaced by
   Signal House path" rather than leaving it ambiguous.
4. Reconcile HQ records so no seat quotes the number until proven.

**Owner item (only if it appears):**
- If keeping Cartesia commercial use needs a paid plan, or a replacement
  number must be bought: one decision with exact price, client-funded
  model stated. Free tier is non-commercial testing only.
- Exact: "Yes, Cartesia [plan] at $[x]." / "No, park Cartesia number."

**Evidence to close G2:**
- Numbers-page evidence showing active status and expiry, **or**
  documented absence + decision to route phone door via Signal House
  after G6.
- CARD/SID phone binding updated only from that evidence; otherwise null.

**Not authorized by G2:** publishing the number, outbound calls, plan
purchase, enabling overages.

## G3 — HubSpot 403

**Now:** Standard plan, portal `245833695`, app "NostLink Ops", token
present (never read/print it). Company read works; contacts/owners return
403; no owners-read scope observed. Local dry-run proof is complete
(`hubspot-dry-run-proof/`): synthetic consent-gated lead, dedupe key
`contact.email`, idempotency, mapping, rollback plan, follow-up draft,
weekly summary. No live write has occurred. Client Onboarding workflow is
dormant/blocked and must not trigger until gates clear.

**Agent steps:**
1. Admin diagnosis (read-only): confirm portal, app, and granted scopes;
   identify exactly which scopes contacts/owners reads require.
2. Prepare least-privilege replacement scope list (contacts/companies/
   deals read-write, owners read only if assignment requires it) and the
   token-rotation steps. Do not rotate until owner/admin step below.
3. Re-run dry-run packet against the final scope list; confirm pipeline/
   stage names by harmless read once scopes allow.
4. Prepare TEST-lead packet: TEST-labeled contact/company/deal, consent
   fields, dedupe/idempotency keys, rollback/delete receipt steps,
   follow-up draft only (never sent).

**Owner items (one at a time):**
1. Admin/token step if the platform requires owner credentials or 2SV:
   secure entry only, never chat. Exact: "Yes, rotate the HubSpot token
   to the least-privilege scopes."
2. Live TEST lead: "Yes, create the TEST lead in HubSpot." Deleting the
   TEST records afterward needs its own word.

**Evidence to close G3:**
- Contacts and owners harmless reads return 200 with the narrowed scope.
- TEST contact/company/deal created, associated, deduplicated on re-run,
  follow-up draft generated unsent, rollback verified or TEST records
  retained by owner word with receipts.
- Portal/scopes/pipeline recorded in readiness file; token value never
  recorded.

**Not authorized by G3:** real-lead import, sending follow-ups, triggering
Client Onboarding, widening scopes beyond least privilege.

## G4 — Tools>512, 7 parked seats

**Now:** Exactly 7 parked seats — Brand Builder, Lead Finder, Pomelli
Operator, Deep Scrape, Card Steward, VPS Scout, Social Operator. Earlier
"eight" was a miscount. No fresh-thread/tool-trim mechanism found; this is
a platform/tool-surface problem, not a seat-behavior problem. Remaining
seats are ready on existing lanes (DeepSeek V4.1 Flash Free where switched).

**Agent steps:**
1. Inventory per parked seat: which MCP servers/tools it loads, total
   count, which tools its actual job uses in the last cycles.
2. Design per-seat minimal tool profiles (partition by job: e.g. Social
   gets Buffer/social only, Card Steward gets card/directory only) with
   target counts safely under 512.
3. Smoke-test one seat first (recommend Card Steward — smallest surface,
   gate-relevant): load trimmed profile, run one bounded real task,
   record tool count and result.
4. Roll the proven pattern seat by seat; keep a seat parked rather than
   trimming it into uselessness. Record each unpark with evidence.
5. If the platform offers no per-seat tool partitioning, document that as
   the hard blocker with the exact UI/API limitation, and propose the
   smallest platform change or seat-merge that preserves the work.

**Owner item (only if platform forces it):**
- If unparking requires a platform plan/setting change or merging seats:
  one decision naming the seats affected.
  Exact: "Yes, merge/park [seats] as proposed." / "No, keep all 7 parked."

**Evidence to close G4:**
- Per-seat tool counts ≤512 from the platform itself, not estimates.
- One completed smoke task per unparked seat, logged in HQ.
- Gate board shows 0 parked seats, or a documented platform blocker with
  owner decision recorded (gate then closes as "accepted constraint" only
  by owner word).

**Not authorized by G4:** buying seats/plans, deleting seats, sharing HQ
with clients, weakening credential scope to reduce tool count.

## G5 — Buffer reconciled

**Now:** Verified in Buffer 2026-12-23: Day 2 published (X 09:00,
Facebook 09:02, Instagram 09:05 ET); Day 13 Instagram/Facebook scheduled
**2027-01-03 09:00 ET**; queue 29 (Instagram 10/10, Facebook 10/10,
X 9/10); 7 drafts remain for Jan 2–4. HQ records contradicted this
(zero channels / Day 13 as blocker) — HQ record is stale, Buffer is truth.
Sign-in is Continue with Google for the company account; the rejected
password must not be retried. No text-only posts; audio held; future
unreviewed media needs owner review before post/upload/schedule.

**Agent steps:**
1. Write the verified queue state into HQ (Social Operator record and
   gate board) citing Buffer evidence and dates; mark the stale
   zero-channel/Day-13-blocker lines superseded.
2. When Dec 24 posts publish and slots free, schedule Jan 2 then Jan 4
   Instagram/Facebook drafts unchanged (already owner-approved media).
3. Verify X Jan 3 video silence from the local silent file before
   scheduling any X draft; schedule X Jan 2–4 only within slot limits.
4. Keep a single queue manifest in client-kit updated after each change
   so HQ and Buffer cannot drift silently again.

**Owner item:** none for reconciliation. New media beyond Days 2–14 still
needs owner review before posting — that is a media rule, not a gate item.

**Evidence to close G5:**
- HQ record matches Buffer queue counts/dates with evidence links or
  timestamps.
- No duplicate Day 13 (or any day) scheduled from the stale record.
- Manifest and HQ agree after the next slot-free scheduling round.

**Not authorized by G5:** new unreviewed media, audio attachment while
held, text-only posts, plan upgrade, TikTok/Threads/YouTube expansion.

## G6 — Signal House KYC (2026-12-28)

**Now:** Account created 2026-12-23, email-verified, **$25.00 free
credit**, 0 messages/calls. No payment method, number, SIP, SMS, or calls.
KYC call booked **2026-12-28 11:30 AM–12:00 PM America/New_York** with
Shahzad. Account is pre-KYC; do not book a duplicate. In-account pricing
and limits are recorded in the telephony comparison; number regions are
US/Canada/UK only; transcription pricing, MCP connection, and subgroup
rebilling/resale remain unverified. One auto-created API key exists —
value never printed; restrict after KYC if controls allow.

**Agent steps before Dec 28:**
1. Prepare a one-page KYC brief: business description (NostLink, AI
   integration for travel businesses), expected volume 0–1,000 msgs/mo,
   use case (client front-door SMS/voice numbers, approval-gated replies),
   questions to ask (transcription price, MCP, rebilling/resale outside
   GoHighLevel, SIP-to-Cartesia routing, 10DLC timeline).
2. Confirm calendar hold and reminder; nothing else changes pre-KYC.

**Owner item:**
- Attend the KYC call 2026-12-28 11:30 AM ET. That is the only owner step
  for G6 itself.

**Agent steps after KYC clears:**
1. Verify banner cleared and account restrictions lifted; record evidence.
2. Re-check transcription pricing, MCP docs/connection, subgroup
   rebilling, API-key restrictions; restrict the auto-created key.
3. Price the exact first setup within the $25 credit (voice local number
   and/or SIP trunk/profile per recorded in-account pricing) and present
   it as one owner decision before committing any credit.
4. Only after that approval: create SIP connection toward Cartesia,
   internal test only, no SMS/calls to real people, no outreach.

**Owner item after KYC (one decision):**
> "Yes, set up Signal House [number/SIP] within the $25 credit." /
> "No, hold Signal House setup."

**Evidence to close G6:**
- KYC completion confirmed in-account (banner gone / verification status).
- Post-KYC verification notes for transcription/MCP/rebilling/key limits.
- Setup either completed within credit with receipts, or explicitly held
  by owner word — either closes the gate; ambiguity does not.

**Not authorized by G6:** payment method entry, spend beyond free credit,
number/SIP purchase before KYC + approval, SMS/calls/outreach, HIPAA
reliance without an actual BAA.

---

## Owner queue — strictly one at a time

1. **G1:** "Yes, approve the confirmation answers." (or name the edit)
2. **G3a:** HubSpot token rotation to least-privilege scopes, if admin
   step is required.
3. **G3b:** "Yes, create the TEST lead in HubSpot."
4. **G2:** only if a Cartesia plan/number purchase is needed.
5. **G4:** only if platform forces seat merge/plan change.
6. **G6:** attend KYC 2026-12-28 11:30 AM ET; then the within-credit
   setup decision.
7. Proposal lines from G1 (legal entity, domain, public phone) only when
   an external use forces them, one at a time.

Everything else above is agent work and proceeds in parallel without
waiting on the owner queue. A blocked lane (Helixmain session, KYC date,
platform limit) never stops the other gates.

## Definition of done — all gates

Gates move from 0/6 HOLD only as each gate's evidence lands in HQ with a
date and source. Client Onboarding workflow stays dormant until G1, G3,
and G4 evidence exists. Outreach, publishing beyond approved client-zero
social, spending, and client contact remain separate owner words even
after 6/6.
