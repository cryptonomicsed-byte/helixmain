# NostLink HQ gates — agent-doable closure plan (2026-12-25)

Purpose: idle seats stop waiting on owner items. Every blocked item is split
into work agents can finish now, the exact owner decision that remains, and
credential/KYC/spending/outreach gates. No outreach, spending, signups,
publishing, deletions, credential printing, or push is authorized by this plan.

Sources: MASTER-CHECKLIST.md, ~/memory/2026-12-25.md, flow checks
2026-12-25 05:35 / 06:55 / 07:15 / 07:35 EST, hq-gates-closure-plan-2026-12-23.md,
hubspot-dry-run-proof/, money-provisioning-readiness-2026-12-23.md, CARD.md.

## Gate-definition conflict — reconcile first (agent-doable)

Two different 6-gate lists are in circulation and seats cite both:

- **2026-12-23 list:** G1 confirmation answers, G2 Cartesia number,
  G3 HubSpot 403, G4 tools>512, G5 Buffer reconciled, G6 Signal House KYC.
- **2026-12-25 Liaison list (current board, 1/6):** 1 QR destination,
  2 CARD draft (19 nulls + 3 conflicts), 3 directory submit (**DONE**,
  rendered-verified 06:55–07:21 EST), 4 handles approval, 5 Facebook cover,
  6 domain parked.

**Task R0 — one gate board.** Owner seat: NostLink Liaison, verified by
NostLink Bino. Merge both lists into one board where every item from either
list appears once with status/evidence/blocker type; retire duplicate numbers.
Evidence: board file in HQ + client-kit, dated, each DONE citing rendered/live
proof, each BLOCKED naming exactly one next action and its owner (seat or
owner). Muse can draft this from files now; Liaison/Bino adopt it in HQ.
Until R0 lands, no seat reports a bare "x/6" without naming which list.

## Done (evidence on file, do not redo)

- Directory public read-only, passkey-free, 0 listed, "Submit a card" link and
  /submit no-account untrusted-draft form — rendered-verified 2026-12-25
  05:55, 06:38, 06:59, 07:17 EST (Brand Builder + Social Operator + checker).
  Nothing submitted. Gate 3 (2026-12-25 list) DONE.
- Talking Avatar 0.3.2 vendored browser-only into agent-voice caller, live,
  synthetic lip-sync proof, commit 02d9277 pushed/synced, 261 tests pass.
  Real-phone/mic proof still pending (owner).
- QR visible on landing/caller/card, canonical auto=1 caller target, abandoned
  Worker 302-repointed, scan target HTTP 200 (finish-all, spot-verified).
- OMO ecd94f8 pushed to dashboard-key-login-fixes; agent-voice 80bc36a and
  02d9277 pushed to main. CARD vertical templates + directory taxonomy files done.
- Helixmain skills: Agency 11/11, Anti-slop 11/11, UI/UX 9/11 seats, explicitly
  loaded for avatar UI. Native Marketplace: 42 found, 0 installed (blocked, below).
- Muse SSH to Contabo verified 2026-12-25 08:02 EST: `ssh -F ~/.ssh/config
  contabo-nostlink`, user muse, agent-voice + caller-site writable, sudo only
  helix-agent-voice start/stop/restart/is-active, service active.
- HubSpot local dry-run packet complete (synthetic lead, mapping, dedupe,
  rollback, follow-up draft, weekly summary). No live write.
- Payment terms arithmetic locked in money-provisioning packet
  ($299/$500/$1,500; setup $750/$1,000/$1,500; founding half setup; AutoPay −5%;
  annual prepay waives setup). No live link.
- Facebook cover asset exists: brand-kit/cover-facebook-1640x924.png.

## Agent-doable now (no owner needed)

Format: exact task → seat/instance → evidence required → Muse route.

### A1. CARD nulls/conflicts prep (Gate 2)
- Task: extract the exact 19 nulls + 3 conflicts from the HQ CARD draft into a
  one-screen worksheet; prefill every field answerable from locked decisions
  (name, tagline, tiers, setup, founding, AutoPay, contact email, palette,
  socials) tagged `locked`; tag the rest `owner-answer` or `stay-null`
  (phone, LinkedIn, legal entity, domain). Flag known stale values as
  conflicts, do not silently fix: CARD.md website/qr_destination still point at
  the abandoned workers.dev URL while canonical caller is
  caller.helixmain.duckdns.org auto=1; Pomelli phrases unconfirmed.
  Reduce to ≤10 owner questions, each with a recommended default.
- Seat: NostLink Card Steward; Helixmain Card-Protocol verifies hash/version rules.
- Evidence: worksheet file + count check (19+3 accounted for, none dropped),
  proposed CARD diff prepared but not applied/published.
- Muse: yes, files now for the local CARD.md half; HQ draft extraction needs
  parent browser task into NostLink.

### A2. QR destination proof pack (Gate 1)
- Task: verify end-to-end destination chain read-only: canonical caller URL
  200 + auto=1, Worker 302 → canonical, QR PNGs on landing/caller/card decode
  to canonical, voice /health 200 gemini_live. Produce the one-line owner
  approval ask ("approve canonical caller as QR destination") with proof attached.
- Seat: Helixmain Agent-Voice (probes) + NostLink Liaison (gate record).
- Evidence: dated probe log with status codes + decoded QR payloads, screenshots.
- Muse: yes — SSH (agent-voice/caller-site read), files, and public URL checks
  via parent browser/search tools. No deploy/push.

### A3. Handles verification (Gate 4)
- Task: read-only check of every claimed handle (X, YouTube, Instagram,
  Threads, Facebook, TikTok @nostlink): live URL, avatar/bio present, link
  target correct. Check GitHub `nostlink` and LinkedIn availability/existence
  only — claim nothing. Produce claim-ready packet for unclaimed handles
  (exact steps, assets, bio copy from locked CARD facts).
- Seat: NostLink Social Operator + Brand Builder.
- Evidence: table handle → URL → status → screenshot/timestamp; unclaimed list
  with exact claim steps.
- Muse: partially — public pages via parent browser task; no claiming/signups.

### A4. Facebook cover prep + retry (Gate 5)
- Task: validate cover-facebook-1640x924.png dimensions/brand, prepare upload
  packet (file, crop/position notes, no-post rule), retry the Page cover upload
  through the already-signed-in browser route that previously misrouted file
  inputs to Create reel; stop and hand to owner only if the same misroute recurs.
- Seat: NostLink Social Operator (packet), parent browser task (upload attempt).
- Evidence: asset validation log; either live cover screenshot or exact
  failure step reproduced for the owner manual step in owner-only-final §3.
- Muse: files yes; upload only via parent browser (publishing-adjacent —
  cover upload itself was owner-directed; no posts/intro draft).

### A5. Domain parked — decision packet (Gate 6)
- Task: read-only availability + registrar price check for nostlink.com and
  obvious variants, DNS cutover plan (landing/caller/directory/QR Worker
  targets), what breaks/doesn't if bought later, interim DuckDNS risk note.
  No purchase, no account creation.
- Seat: NostLink VPS Scout or Bino.
- Evidence: dated availability/price table from registrar pages, cutover checklist.
- Muse: yes via parent browser/search; verify price live before quoting.

### A6. Mesh-voice QR route — prep now, code on owner word
- Task now: write the exact patch spec + test harness for
  `GET /api/qr/:id` PNG + `/healthz` in mesh-voice server.cjs (pairing-API-only
  today; static loopback QR 127.0.0.1:8097/qr.png 200 already proven), including
  loopback curl tests and rollback. Do not apply until owner picks option (b);
  if owner picks (a), file static-QR proof as the gate evidence instead.
- Seat: Helixmain Mesh-Voice, Bino reviews.
- Evidence: spec + failing-test-first harness ready to run; after (b): loopback
  200 image/png + /healthz 200 logs, tests pass, no push/public deploy.
- Muse: spec/files yes. SSH write access does **not** cover mesh-voice
  (denied path) — code change is Helixmain Bino/Mesh-Voice seat work.

### A7. HubSpot lead — everything except the write
- Task: harmless read-only diagnosis: confirm portal (245833695 vs 246992747
  conflict), app, granted scopes, pipeline/stage internal names; replace assumed
  mapping in hubspot-mapping.json with read values; re-run dry-run generator;
  finalize TEST-lead packet (TEST label, example.invalid, consent fields,
  dedupe/idempotency, rollback order note→deal→associations→contact→company).
- Seat: NostLink Bino/Liaison (HQ Marketplace connection), parent browser for
  any signed-in HubSpot read. Stop at Google 2SV/password — owner step.
- Evidence: portal/scopes/pipeline recorded (token value never recorded),
  updated mapping diff, dry-run output, one-line owner ask for TEST write.
- Muse: files/dry-run yes; live read via parent browser/connector only.

### A8. Payment link/terms — catalog-ready draft
- Task: turn money-provisioning packet into a build-ready catalog spec:
  products/prices per tier incl. founding/AutoPay/annual variants, first-invoice
  arithmetic rechecked, terms draft (6-month initial, 30-day cancel, late fee,
  pass-through cap, pause allowance), open-policy list reduced to owner
  decisions (AutoPay×annual stacking, setup timing, refunds, tax, Stripe vs
  Square primary). Create nothing in any processor.
- Seat: NostLink Bino (ops) with Muse drafting from files.
- Evidence: catalog spec + terms draft files, arithmetic table verified,
  decision list ≤5 items each with recommendation.
- Muse: yes, files now. Live link creation is KYC/owner-gated (below).

### A9. Cartesia SIP/phone — read-only verification + code tests
- Task: read-only account check (plan, credits, agents, assigned number
  identity/status/expiry — candidate +1 218-231-0953, release date 2026-12-13
  passed); record present/absent plainly. Run existing SIP media-bridge unit
  tests; write endpoint/credential provisioning checklist for live SIP.
  CARD phone stays null; publish nothing; no test calls to real people.
- Seat: Helixmain Agent-Voice/Agent-phone (code/tests), NostLink Bino (account record).
- Evidence: numbers-page screenshot/export (no keys), test log, checklist file.
- Muse: connector read-only checks yes (names/scopes/balance only);
  SSH for agent-voice tests yes; SIP live endpoint is credential-gated.

### A10. Marketplace skills — shortlist + assignment matrix
- Task: from the 42 native Marketplace skills, produce install shortlist with
  seat assignments for Helixmain and NostLink separately (design:
  distinctive-frontend-design, interface-critique, accessibility-audit,
  prototype-build, build-spec, alt-text; coding: acceptance-check,
  secure-code-guidance, etc.), map each to the local custom skill it
  complements/replaces, and write the post-sign-in install runbook + usage-proof
  requirement (explicit load in a real UI build, not install alone).
  Reconcile 44 vs 42 count by instance/date.
- Seat: NostLink Skill Smith + Helixmain Bino.
- Evidence: matrix file skill → instance → seats → first real use task.
- Muse: files yes. Install itself blocked: Marketplace download 401,
  TeamApiServer 401/0 sessions, desktop UI blank under Xvfb — owner desktop
  sign-in required (below).

### A11. Directory listing proof — prep + moderation runbook
- Task: prepare a clearly-labeled TEST card submission payload from locked
  CARD facts, reviewer moderation runbook (approve → separately publish,
  never auto-publish), and listing-proof checklist (public listing renders,
  agent query by category/location/capability returns it, CARD id/hash/status).
  Reconcile the earlier agent-claimed 1 waiting-review draft vs Card Steward
  "queue clean" claim — state which is true with evidence.
- Seat: NostLink Card Steward + Liaison; Helixmain directory steward for query proof.
- Evidence: payload + runbook files; queue state verified with timestamp.
  Actual TEST submission + approval is a separate owner-approved step.
- Muse: files yes; live queue read via parent browser.

### A12. Provider / Flow Keeper failure fix
- Task: stop the churn loop. (1) Flow Keeper: fresh thread, minimal prompt,
  trimmed tool profile — failures are seat/thread-specific
  (context_length_exceeded on Cloudflare Llama, prior Z.ai/Gemini Flash-Lite
  failures, tool counts 37–45, tools.openbot unavailable since 02:43 EST,
  queued banners contradicting queue-0 claims). Diagnose namespace
  registration; cap queued routine cycles so banners stop stacking.
  (2) Publish one current provider table per instance (Helixmain: 11 seats
  deepseek-v4.1-flash-free on opencode2–7, Grok fallbacks, READY probes
  2026-12-25; fix stale saved-table entries flagged 07:35 EST).
  (3) NostLink: sticky high-TPM lane rule — no auto-chain into 7–8k TPM lanes
  for 30–44k-token seats; record which seats still fail and why.
  (4) Smoke-test one parked/tools>512 seat with trimmed profile (Card Steward first).
- Seat: NostLink Flow Keeper + Bino; Helixmain Bino for its table.
- Evidence: Flow Keeper completes a cycle log citing UI-verified seat states
  (no queue-0 claim contradicted by banners), provider tables dated with probe
  results, one seat smoke-test log with tool count ≤512.
- Muse: analysis/files yes; seat/thread/provider changes via parent browser
  task in OpenBot only. Existing lanes/keys only — no new accounts/keys.

### A13. Caller routing fallback removal (finish-all partial)
- Task: remove/neutralize caller-side fallback path so sticky high-TPM routing
  (provider-router sticky=true, fallback_chain=[]) is actually enforced;
  prove with synthetic call + logs. Coordinate with Helixmain Bino before deploy.
- Seat: Helixmain Agent-Voice; Muse can code directly via SSH in agent-voice.
- Evidence: diff, tests pass, synthetic auto-call log, service restart + health 200.
- Muse: yes via SSH (writable path, sudo restart allowed). No push without
  remote-HEAD reconcile.

### A14. Security flag prep: /etc/helix/layer3.env mode 644
- Task: identify consuming services/processes (names only, never read/print
  contents), confirm chmod 600 breaks nothing, prepare exact command for
  Bino/root execution.
- Seat: Helixmain Bino (root route). Muse SSH user cannot chmod root files.
- Evidence: consumer list + proposed command; owner/Bino executes.

## Owner-only decisions (one at a time, exact asks ready above)

1. CARD worksheet answers (A1) — ≤10 questions with defaults; approve confirmed CARD.
2. QR destination approval (A2) — approve canonical caller as destination.
3. Mesh-voice (a) accept static loopback QR proof vs (b) authorize internal
   /api/qr/:id + /healthz code change, no push/public deploy (A6).
4. Handles claiming approval for unclaimed handles, esp. GitHub/LinkedIn (A3).
5. Facebook cover manual upload only if A4 retry reproduces the misroute.
6. Real-phone QR/avatar retest: scan, mic, greeting, noise, reconnect, lip-sync.
7. Payment policy decisions from A8 (stacking, setup timing, refunds, tax,
   processor) + review payment terms draft before any live link.
8. HubSpot TEST-lead write + later delete/rollback approval (A7 packet ready).
9. Directory TEST submission + reviewer approval to list (A11 packet ready).
10. Low-end ladder ($10/$19/$29/$99), credit denomination, BYO price — not locked.

## Credential / KYC / spending / outreach gated (do not start)

- Signal House KYC call 2026-12-28 11:30 AM ET (owner attends); number/SIP
  setup only after KYC + separate approval; no payment method/spend beyond $25 credit.
- Domain purchase (Gate 6) — spending word required; A5 packet first.
- Cartesia paid plan / replacement number / live SIP endpoint credentials —
  only if A9 shows number gone; secure provisioning, never chat/logs.
- HubSpot token rotation / scope widening / Google 2SV — owner/admin secure entry.
- Stripe/Square KYC, payout bank, tax setup, live payment links — owner identity steps.
- Native Marketplace skill installs — owner sign-in to OpenBot desktop app on a
  working display, then A10 runbook executes.
- Blank provider slots (openrouter2, nvidia-nim) — owner secure paste only;
  agents test after. No paid multi-account/key farming.
- Contabo MFA/snapshots/firewall/backup account steps (checklist 5.3).
- Outreach, publishing beyond approved client-zero, prospect contact, partner
  contact (NetShow/ARAi/Deepaarogya/DirectMail) — explicit launch word only.
- OpenBot update — deferred, owner word only. SID mint/anchor — owner word only.

## Sequencing so seats stop idling

- Immediately parallel: R0 (Liaison), A1 (Card Steward), A2 (Agent-Voice),
  A3+A4 (Social/Brand), A5 (VPS Scout), A6 spec (Mesh-Voice), A10 (Skill Smith),
  A12 (Flow Keeper/Bino), A8+A11 drafts (Muse files), A13 (Muse SSH + Bino coord).
- Each seat reports evidence file + exact remaining owner ask, or a hard
  blocker with the exact error — "waiting on owner" without the A-item done
  first is not an acceptable status.
- Owner queue surfaces one item at a time in the order above; a yes authorizes
  only that item's next step.
