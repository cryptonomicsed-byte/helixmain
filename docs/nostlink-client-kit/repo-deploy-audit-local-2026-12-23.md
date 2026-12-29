# NostLink repo/deploy audit — local clones, 2026-12-23

Read-only audit of local clones under `~/workspace`. Nothing pushed, deployed,
deleted, reset, stashed, committed, or installed. Local clones are **stale**
relative to Cue/Contabo work (local HEADs are Sep–Oct 2026; Cue stewards
reported Dec 2026 commits/tests) — treat this as local-state evidence only,
not deploy truth. No SID or Agent-Mesh clone exists locally.

## Per-repo state

| Repo | Branch / HEAD | Dirty | Remote | License | Tests (obvious command) | Deploy evidence / blocker |
|---|---|---|---|---|---|---|
| helixmain | detached HEAD at origin/main, `41729d5` 2026-10-01 "Initial commit: dna-foundry, agent-os contracts, business-card/0.1 spec"; local `main` also present | 3 untracked: `LICENSE`, `docs/`, `site/` (Hugo site) | none configured locally | Untracked MIT (© 2026 Justin Albino), not committed | none obvious (no tests dir) | Hugo `site/` local only, untracked; stale pricing/baseURL per prior audit — do not publish as-is. No remote = cannot push from here. |
| mesh-voice | `master` `fcfcf8e` 2026-10-02 "Conversational voice pipeline: VAD -> faster-whisper -> DeepSeek -> edge-tts" | 1 untracked: `LICENSE` | none | Untracked MIT, not committed | `test_phone.py`, `test_pipeline.py` (pytest-style files, no runner config seen) | `DEPLOY.md` targets grokbot-box; README says deploy needs Tailscale tunnel approval for grokbot-box, still not surfacing. Meshenger endpoint TCP 10001. |
| agent-voice | `master` `6631c42` 2026-10-05 "GAP-3: functional browser caller (nostr-tools + WebRTC, NIP-17 gift-wrap)" | 1 untracked: `LICENSE` | none | **Conflict:** untracked MIT file vs README "Private — HelixMain IP" | `tests/test_nostr_call.py`; pyproject has pytest + pytest-asyncio → `pytest` | Caller static assets in `caller/`; live caller door served from Contabo per prior probes, but no deploy config in this clone. |
| agent-phone | `master` `fe98378` 2026-09-28 | clean | origin `github.com/cryptonomicsed-byte/agent-phone` (no credentials in URL); upstream origin/master, ahead/behind 0/0 | No LICENSE file; README: platform proprietary, client adapters open-source split (undecided in-repo) | `tests/` (test_agent_phone.py, test_reticulum.py) → `pytest` | Identity/signaling service; no deploy config in clone. Local HEAD far behind Cue-reported state (master `a7680d2` reconciled there). |
| card-protocol | `main` `ee959c9` 2026-10-03 "feat(impl): tierViews() in TS + Python with exit proof" | clean | none | MIT committed (© 2026 card-protocol contributors) | `conformance/check_tier_parity.py` + fixtures; implementations in python/ + typescript/ | Spec/protocol repo, no deploy target. Local HEAD predates directory contract `20f864e` verified on Cue — local clone is behind. |
| minipae | `main` `3be9f99` 2026-09-20 | clean | origin `github.com/cryptonomicsed-byte/minipae`; upstream origin/main, ahead/behind 0/0 | No LICENSE file | `tests/run_tests.py` + pytest files | `docker/` bridge/GenTeam daemon deployment; README claims supervised Docker on production Buzz relay. Local HEAD predates Contabo mirror main `6211853`. |
| mesh-bot | not a git repo (README, mesh_daemon.py, mesh_send.py, peers.json) | n/a | n/a | none | none | Tailnet daemon, health on :8787 per README; peers.json holds tailnet addresses — do not publish. |
| meshenger-android | `master` `ce9fc03` 2026-09-21 | clean | origin `github.com/meshenger-app/meshenger-android` (upstream, not owner repo); 0/0 | GPL-3.0 (upstream) | Android/Gradle (not run) | Upstream app; do not push owner changes here. |
| sid / Agent-Mesh | **no local clone present** | — | — | — | — | Evidence exists only via Cue/Contabo reports (Agent-Mesh 191/191 + avatar `820c929`; SID repos reconciled there). Clone locally only on owner word. |

## Owner/admin blockers (exact)

1. **License decisions:** agent-voice MIT-file vs "Private — HelixMain IP"
   conflict; helixmain + mesh-voice MIT files untracked/uncommitted;
   agent-phone + minipae have no LICENSE. Owner picks wording per repo
   before any commit/push/publish.
2. **Git credentials/remotes:** helixmain, mesh-voice, agent-voice,
   card-protocol have no local remote. Pushing needs owner-approved remote
   URLs + credentials, and remote-HEAD reconciliation first (gh-push.py
   rewrites SHAs — never push over others' commits).
3. **Deploy authorization:** avatar tile 1 commit ahead undeployed (Cue
   report); mesh-voice deploy needs grokbot-box Tailscale tunnel approval
   (owner tap); helixmain Hugo site must not publish until pricing/baseURL
   fixed and owner approves.
4. **Operator keys:** `/auth/me` owner role returns company/admin:false —
   platform/auth owner fix; external directory submission still owner call.
5. **Stale local clones:** agent-phone, card-protocol, minipae local HEADs
   are months behind Cue/Contabo state. Owner decides whether local clones
   get refreshed (fetch/pull) or Cue/Contabo stays sole source of truth.

## Agent-doable next steps (no owner input needed)

1. Re-run this audit against Cue/Contabo state via Bino and diff against
   local HEADs above; flag any repo where local has unique work
   (helixmain `docs/`+`site/`, the three untracked LICENSE files).
2. Prepare (not apply) license-commit patches once owner picks wording.
3. Run test suites read-only where deps already exist (agent-voice,
   agent-phone, minipae, card-protocol conformance) and record pass/fail —
   no installs without owner word.
4. Keep public-door probes (directory/submit/caller/mesh/QR) in the 20-min
   sweep; deploy nothing.
5. Draft remote-add + push plan per repo (reconcile-first) for owner sign-off.
