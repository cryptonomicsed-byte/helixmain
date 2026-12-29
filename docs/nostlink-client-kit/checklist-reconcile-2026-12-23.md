# NostLink master checklist reconciliation — 2026-12-23

Source: `~/workspace/your_files/helixmain-checklist/MASTER-CHECKLIST.md`
(2026-12-22) reconciled against verified 2026-12-23 evidence in client-kit
files and daily memory. No publish, spend, outreach, deletion, or push was
performed for this report. The master file itself was not edited; apply the
patch notes below when updating it.

## Count

- **Done: 11**
- **Partial: 8** (was 6 — 3.2 and 3.3 moved open → partial on local proof)
- **Open: 8** (was 10)
- Total tracked: 27 (including the repackage draft line)

Launch gates remain **0/6 HOLD**. Client zero is not yet proven end to end.

## Item-by-item

### 1 Name & identity
- [x] 1.1 Final company name — NostLink (2026-12-22). **Done.**
- [ ] 1.2 Domain check + purchase — **Open, parked.** No spending until owner
  word. Later `nostlink.com` 200 reports do not prove ownership; verify
  ownership/routing before treating it as canonical.
- [~] 1.3 Handles — **Partial.** X/YouTube/Instagram/Threads/Facebook/TikTok
  `@nostlink` claimed; Facebook cover still pending owner takeover upload;
  LinkedIn blocked on connections; GitHub unclaimed (DataDome restriction).
- [x] 1.4 Logo/palette/typography/voice — Signal palette locked, brand kit
  built and approved. **Done.**
- [x] 1.5 Company email + Drive vault — `techgnosis.swibe@gmail.com`; Drive is
  harvest vault. **Done.** Caveat: Drive packet completeness is asserted by
  IDs, not yet proven by a local manifest (proof-gap audit gap 6).

### 2 Greenfield DNA (client zero)
- [x] 2.1 Intake answers drafted. **Done as draft.** HQ confirmation file
  contains unapproved legal/domain/phone/claims items — proposals, not facts.
- [x] 2.2 Full DNA + draft CARD.md. **Done as draft.**
- [x] 2.3 Greenfield/no-website template. **Done.**
- [~] 2.4 Owner confirmation — **Partial.** Local CARD merged, nulls preserved
  (phone/LinkedIn null); HQ reconciliation and final CARD confirmation open.
- [~] 2.5 Website/door — **Partial.** Pomelli DNA/campaign done, assets in
  Drive; landing artifact internal only (public link null); QR Worker live
  static-only, no chat/test surface. Directory public read-only + submit queue
  verified live 2026-12-23 (directory/submit 200, review queue 401, passkey
  gate absent).
- [~] 2.6 Social — **Partial, advanced 2026-12-23.** Day 2 published
  2026-12-23 (X 09:00, Facebook 09:02, Instagram 09:05 ET). Day 13
  Instagram/Facebook scheduled **2027-01-03 09:00 ET** — the master file's
  "Day13 drafts slot-limit" line is stale. Queue 29: Instagram 10/10,
  Facebook 10/10, X 9/10; 7 drafts remain (Jan 2–4). Jan 2/4 Instagram/Facebook
  schedule after Dec 24 posts free slots; X Jan 3 video silence must be
  verified locally before scheduling. No text-only posts; audio held;
  future unreviewed media needs owner review. Buffer sign-in is via Google,
  not the rejected password.

### 3 Card engine
- [x] 3.1 Step-one conversion — 57/57 tests. **Done.**
- [~] 3.2 Deterministic MCP/API endpoint — **Partial (was open).** Local proof
  built 2026-12-23: `card-endpoint-proof/`, stdlib-only, routes `/card.json`,
  `/CARD.md`, `/health`, `/verify`, `/answer`; **12 tests pass**. Not deployed.
  Deploy blockers: owner deploy word, final CARD confirmation, canonical repo
  choice with remote-HEAD reconciliation, acting_hash/provenance not yet in
  source card.
- [~] 3.3 Round-trip verify + hash chain — **Partial (was open).** Local proof
  verifies version 1, `previous_hash: "none"`, hash
  `sha256:97175e08…361fb3`, tamper detection, null preservation. Live
  confirmed-card round-trip still pending deployment.

### 4 Demo & door
- [x] 4.1 Demo package template — **Done, INTERNAL HOLD.**
- [~] 4.2 QR door — **Partial.** Worker live HTTP 200 static; local qr-door
  proof passes; Agent-Mesh two-browser QR/ring/audio/chat passed (182/182,
  later 191/191 with avatar). Still missing: live chat-agent answering only
  from CARD, exact `?npub=` known/unknown caller test, HubSpot lead proof.
  HubSpot dry-run proof completed 2026-12-23 (`hubspot-dry-run-proof/`):
  synthetic consent-gated lead, dedupe/idempotency, mapping, rollback plan,
  generated follow-up draft and weekly summary — local only, no live write.
  Live TEST lead needs owner approval + portal/scope/pipeline verification;
  HubSpot contacts/owners still 403 (owners-read scope missing).
- [x] 4.3 Owner confirmation package — **Done, HOLD.**

### 5 Money & provision
- [ ] 5.1 Payment link/method — **Open.** Money/provisioning readiness packet
  completed 2026-12-23 (`money-provisioning-readiness-2026-12-23.md`): catalog
  arithmetic, Stripe/Square setup order, founding/AutoPay/annual mechanics,
  per-client VPS/OpenBot runbook. No payment links, products, or KYC verified;
  processor choice/KYC/payout/tax and policy decisions are owner-only.
- [x] 5.2 Provisioner + connect-order templates — **Done** (templates tested;
  manual runbook in money packet).
- [ ] 5.3 Contabo MFA/snapshot/firewall/backup — **Open.** Hardening checklist
  in money packet; approvals pending.
- [ ] 5.4 Provider keys blank slots — **Open.** `openrouter2`/`nvidia-nim`
  blank, owner-paste only. HQ OpenCode Go lane failed 2026-12-23; Ọmọ Kọ́dà and
  Liaison switched to existing DeepSeek V4.1 Flash Free and confirmed working.

### 6 Clients
- [x] 6.1 Five prospect cards grounded (draft). **Done as draft.** 14
  Kissimmee/Orlando prospects verified 2026-12-06, none contacted.
- [ ] 6.2 Closer drafts approved — **Open, INTERNAL HOLD, not sent.**
- [ ] 6.3 Outreach sent — **Open, owner word only. None authorized.**
- [ ] 6.4 First client confirmed + paid — **Open.**
- [ ] 6.5 Client instance live — **Open.** Client Onboarding workflow exists
  in HQ but dormant/blocked (0 runs); do not trigger until gates clear.

### Repackage / Elite
- [~] Footprint repackage + Elite $2,500 — **Partial/proposed.** Drafts exist,
  not approved, not published. Tier matrix itself is APPROVED; repackage and
  Elite are not. Nuance verified: Mira only, never promise Emma/custom.

## New evidence not in the master file

- **Signal House:** account created 2026-12-23, email-verified, **$25.00 free
  credit**, no payment method/number/SIP/SMS/calls/outreach. KYC call booked
  **2026-12-28 11:30 AM–12:00 PM ET** with Shahzad; account pre-KYC until then.
  Cartesia stays voice brain; Signal House is US SMS/number/SIP carrier
  candidate; Rosie benchmark only. Cartesia number `+1 218-231-0953` still
  unverified — do not publish.
- **License packet:** `license-decision-packet-2026-12-23.md` recommends open
  protocol / proprietary company (card-protocol, mesh-voice, minipae MIT;
  helixmain, agent-voice proprietary; agent-phone proprietary core + MIT
  adapters). Six owner yes/no decisions pending. Urgent: agent-voice untracked
  MIT file vs README "Private — HelixMain IP" must not be pushed.
- **Cue host reconciled 2026-12-23 11:34 EST:** Cue is `vmi3441156`, 8 vCPU,
  **23 GiB RAM, 17 GiB available**, cgroup cap ~18.1 GiB, full KVM VM — the
  earlier cue-01 7.6 GiB/1.6 available figures do not describe Cue. Real Cue
  constraint is disk/inodes: 72G disk **90% used, 7.3G free, inodes 99%**.
  Paperclip/Herdr are not RAM-blocked; no install until disk/inode cleanup
  and seat inspection. Master file line "Cue OpenBot = coding (… on Contabo)"
  is **wrong** — Cue is hosted separately; HQ OpenBot is the Contabo instance
  (`vmi3841448`, 4 vCPU, 7.8 GiB RAM, disk 48%).
- **HQ tools>512:** exactly **7 parked seats** — Brand, Lead, Pomelli, Deep
  Scrape, Card Steward, VPS Scout, Social. The eight-seat count including
  Revenue Ops was a miscount. Unparking needs MCP tool-surface
  reduction/partitioning; no fresh-thread/trim mechanism found.
- **Instances:** Cue OpenBot (Bino, coding), OpenBot HQ (Ọmọ Kọ́dà, ops,
  Contabo), OmoKoda (separate ecosystem; coordinate only with its repos agent
  for disk space per 2026-12-23 12:24 EST direction). Do not delete OmoKoda.
- **Proof-gap audit:** `client-zero-proof-gap-audit-2026-12-23.md` — top gaps
  are live CARD endpoint, cross-door CARD-only proof, phone door null, HubSpot
  live lead, follow-up/weekly summary from real data, Drive manifest. Local
  CARD endpoint and HubSpot dry-run proofs now close the local halves of
  gaps 1, 4, and 5.

## Stale master-file lines to patch

1. 2.6: replace "Day13 IG/FB drafts slot-limit" with Day 2 published
   2026-12-23 and Day 13 scheduled 2027-01-03 09:00 ET; queue 29, IG/FB 10/10.
2. 3.2/3.3: change `[ ]` to `[~]` with local proof evidence; live deploy open.
3. Reconcile note: Cue is not on Contabo; HQ is. Cue disk 90%/inodes 99%.
4. Blockers: add Signal House KYC 2026-12-28, license packet decisions,
   HubSpot 403 scope, tools>512 exactly 7, Cue disk/inodes.
5. HubSpot blocker: company read works, contacts/owners 403 — narrower than
   the old three-way conflict.

## Owner-only gates (one at a time)

Gate answers; HubSpot token scope + live TEST lead approval; Cartesia number
ownership; Signal House KYC attendance 2026-12-28, then number/SIP credit
commitment; license packet six decisions; Elite/Repackage approval; Facebook
cover upload; landing publish; Cue disk cleanup approval; domain (parked);
outreach word.
