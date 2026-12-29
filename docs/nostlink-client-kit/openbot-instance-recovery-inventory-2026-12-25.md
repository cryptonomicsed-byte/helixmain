# OpenBot Instance Recovery Inventory — 2026-12-25

Owner report 2026-12-25: Helixmain and Techgnosis OpenBot instances were run by Q from Manus in its local sandbox; sandbox restarted; none of the data was backed up; both offline. NostLink HQ is on Contabo and is a separate host.

Short answer: **not everything is lost.** The live NostLink product surface, pushed code, and the full Muse-side record survive. What is at risk is the *instance state* that lived only inside the Manus sandbox: seats, threads, skill installs, provider wiring, and any unpushed/local-only files. That state is mostly reconstructable from reports, but thread history and unpushed work with no copy elsewhere are not.

## 1. Proven surviving

### Contabo / NostLink live surface
- NostLink HQ OpenBot on Contabo `vmi3841448` (4 vCPU/7.8GiB, renewal 2027-01-12) — separate host from Manus sandbox; Flow Keeper Cycle 87/88 delivered 2026-12-25 on Cline Free lane, gates 1/6 (directory/submit DONE).
- agent-voice live: caller `https://caller.helixmain.duckdns.org/` canonical QR target with `auto=1`, voice health ok (`dna_nostlink_v1`, `qr_backend: gemini_live`, `gemini-3.8-live`), Talking Avatar 0.3.2 vendored self-hosted with AI label + honest fallback, synthetic lip-sync proof. Real-phone proof still pending.
- Landing `https://helixmain.duckdns.org/`, card `card.html`, directory `https://dashboard.iadooh.duckdns.org/directory/` public read-only + submit-for-review, 0 listed.
- Muse SSH to Contabo verified 2026-12-25: user `muse`, key-only, writable `/opt/helixmain/repos/agent-voice` + `/opt/helixmain/caller-site`, sudo only `helix-agent-voice` service controls. This is now the durable coding path while Helixmain instance is down.
- NostLink Vault entries verified by name/scope only: `CARTESIA`, `GEMINI_AI_STUDIO`, `GEMINI_AI_STUDIO2`, `ELEVEN_LABS` (All-agents scope flagged as debt). Values never printed.

### GitHub pushed commits (reported pushed/synced, spot-verified)
- agent-voice `80bc36a` fast-forward pushed to main; Talking Avatar `02d9277` pushed/synced 2026-12-25 03:28 EST, 261 tests passed/5 skipped.
- OMO `ecd94f8` pushed to `dashboard-key-login-fixes` (main untouched).
- All 14 HelixMain repos matched GitHub HEAD 2026-12-23 with 11 new commits at that check.
- Licensing applied/pushed: card-protocol MIT, sid MIT, mesh-voice MIT, minipae MIT, OMO/HelixMain proprietary, agent-phone proprietary core + MIT adapters, agent-voice proprietary.
- Caveat: agent-voice audit found GitHub sync unverifiable from `muse` SSH account (origin is inaccessible local OpenBot mirror, ahead-10 vs stale mirror). Re-verify remote HEAD via API before any push; `gh-push.py` rewrites SHAs.

### Local Muse workspace / memory / deliverables
- Full memory tree: `~/MEMORY.md`, `~/memory/2026-12-24.md`, `~/memory/2026-12-25.md`, topic files (helixmain, ecosystem, travel, job-search, personal, SID/architecture).
- Client kit `~/workspace/your_files/nostlink-client-kit/`: CARD.md, SID.md, brand kit, social assets Days 2–14, Pomelli creatives, QR assets, and 2026-12-25 deliverables: repo-pattern matrix, HQ gates closure plan, agent-voice audit, QR proof pack, CARD worksheet, SEO/agent-readiness audit, CARD eval harness design, API-key provisioner spec.
- Checklists: `MASTER-CHECKLIST.md`, `NUDGE-CHECKLIST-2026-12-22.md`, stack decisions, architecture reconciliation.
- Flow-check logs every ~20 min under goal hidden_files, including Helixmain offline UI-verified 08:28–09:37 EST 2026-12-25.
- Finish-list outputs reported under `~/helix-workspace/finish-list/` (QR proof, CARD templates, directory taxonomy, HubSpot/payment drafts) — verify which copies exist locally vs only in Helixmain thread; templates/taxonomy content is described in reports even if files were sandbox-only.

## 2. At-risk / lost if only in Manus sandbox

### Helixmain instance (coding, 11 seats)
- Seat definitions/profiles: Bino + Agent-Voice, Card-Protocol, Mesh-Voice, Agent-Mesh, Agent-phone, Helixmain, Minipae, Helix-agent, SID, Test. Prompts, tool grants, memory namespaces, thread history.
- Skill installs: 17 local custom skills, 71 enabled installations across 11 seats, Agency 11/11, Anti-slop 11/11, UI/UX 9/11. Native Marketplace 42 skills, 0 installed (401/desktop sign-in blocker) — nothing to lose there.
- Provider configs: opencode2–7 lanes (six OpenCode accounts), all 11 seats on `deepseek-v4.1-flash-free` primaries, Grok `grok-4.7` fallbacks, READY probes. Key *references* lost; keys themselves must be re-entered via secure paste/Vault, never chat. Do not farm new accounts to replace.
- Threads/reports only in Bino chat: skills inventory, opencode lanes report, avatar proof pack `deliverables/avatar3d-proof-20261225/`, consolidated report, finish-list proof screenshots. Summaries survive in Muse memory; raw artifacts may not.
- Unpushed/local-only: agent-voice instrumentation patch (uncommitted, on Contabo working tree — survives if Contabo intact, verify), sid-saas `1a500d7` push status unconfirmed, Mesh-Voice `a05d5bd` repo path not found at checked paths, minipae `b730ab7` reported deployed/up to date.
- `~/helix-workspace/` finish-list tree if it lived in sandbox rather than Contabo/local.

### Techgnosis instance (separate ecosystem)
- Seat/thread/skill/provider state for Techgnosis Bino ecosystem.
- **Unpushed osovm/vantage holds** explicitly protected during 2026-12-23 disk cleanup (9.0GB free/88% after ~4.4GB freed). If those holds were sandbox-only, they are the highest-value potential loss. Verify against GitHub remotes before declaring lost.
- Ecosystem repos: 80+ repos, 202 public checked 2026-12-07 — public/pushed portion survives on GitHub; local branches, uncommitted changes, and private state do not.

### Both
- OpenBot internal memory (512/agent cap), review queues, queued banners, Needs-you threads (130 in NostLink at one check; Helixmain/Techgnosis counts sandbox-only).
- Browser sessions/logins inside sandbox, Marketplace desktop sign-in state.
- Any `operator-keys.json`-style local files (already reported absent in NostLink check).

## 3. Reconstructable, with exact sources

| Item | Source |
|---|---|
| Seat roster + roles | Flow-check logs, memory 2026-12-25, closure plan |
| Skill assignment matrix | Skills audit summary in memory; agency/anti-slop/UI-UX sources `msitarzewski/agency-agents`, hallmark/taste-skill/impeccable keep list, persona pack `~/workspace/helixmain-notes/persona-pack-deep-dive-2026-12-15.md` |
| Provider lane map | opencode2–7 seat mapping + READY timings in memory; re-enter keys secure paste only |
| CARD templates + directory taxonomy | Finish-list description + CARD worksheet + spec `agent-os/contracts/business-card-spec.md` reference; rebuild from closure plan A1/A2 |
| Avatar integration | Pushed `02d9277` + vendored MIT notices on Contabo; proof re-runnable synthetically |
| QR/canonical links | QR proof pack 2026-12-25 |
| Gates/board state | HQ gates closure plan; reconcile two conflicting six-gate lists (R0) during rebuild |
| Provisioner playbooks | `api-key-provisioner-spec-2026-12-25.md`; Nous/SambaNova pending entries in NostLink HQ |
| Repo pattern queue | Repo-pattern coverage matrix Top 10 |
| Brand/social/Pomelli | Local client-kit files intact |

Not reconstructable: verbatim thread history, unpushed commits with no remote/local copy, sandbox browser sessions, internal memory contents not summarized in reports.

## 4. Rebuild plan — durable host, backups first

### Principles
- No instance lives in an ephemeral sandbox again. Each instance: durable VPS/host, persistent volume, automated snapshots + off-host backup, git-backed config export.
- Agent-native: each seat is a sandboxed agent instance with persistent profile (goals, preferences, skills, memory namespace), MCP-exposed tools, A2A via Bino coordinator, hot-swappable skills. Python orchestration, Rust/Zig sandbox/perf, Go/Elixir swarm, TypeScript web.
- Secrets only in Vault/broker, scoped per seat, never All-agents, never chat/logs. Account creation remains owner tap (Nous/SambaNova walls proved this); provisioner does verify/prep/vault/probe.
- Client instances remain separate, client-funded, never HQ-shared.

### Restore order
1. **Verify survivors first**: Contabo health, agent-voice HEAD vs GitHub API, NostLink Vault names/scopes, local deliverables checksum. No rebuild on unverified base.
2. **Helixmain coding instance** on durable host (existing larger host if truly durable, else new VPS): Bino first, then Agent-Voice + Card-Protocol (lane proof was unproven at loss), then Mesh-Voice, SID, Minipae, Agent-Mesh, Agent-phone, Helix-agent, Helixmain, Test.
3. **Skills**: reinstall 17 local custom, Agency/Anti-slop 11/11, UI/UX 9/11 (skip Agent-phone/Minipae), verify enabled + actually loaded in a UI build, not install-only. Marketplace after owner desktop sign-in.
4. **Providers**: re-enter existing keys secure paste, opencode2–7 mapping, sticky high-TPM routing, auto-chain override disabled, READY probe per seat, publish provider table with timestamp. Flow Keeper lesson: seat prompt/toolset must fit lane TPM (24,932-token message vs 8K TPM failed); trim tools per seat.
5. **Techgnosis** second, separate host/volume: check GitHub for osovm/vantage before recreating; restore only what owner directs, keep ecosystem separation.
6. **Backups**: nightly snapshot + config/skills/provider-table export to git (no secret values), weekly off-host copy, restore drill: spin clone from snapshot, Bino answers, one seat task completes, then declare recovered.

### Verification gates
- Instance online in UI, input accepted, no tab-contention reclaim.
- Each seat: fresh thread reply on assigned lane, tools ≤512, skill load evidenced.
- Agent-Voice/Card-Protocol post-switch proof (was UNPROVEN at loss).
- CARD standalone hash-chained file exists in HQ (Liaison verdict: only embedded Starter YAML, no record_hash — fix during rebuild).
- Gates board reconciled single list, evidence-cited.
- Backup restore drill passed before calling rebuild done.
- Owner real-phone QR/avatar retest still separate gate; synthetic proof does not close it.

### Owner-only items, one at a time
Host choice/spending for durable Helixmain/Techgnosis hosts; secure key re-entry; Marketplace desktop sign-in; Nous/SambaNova account creation taps; mesh-voice (a)/(b); CARD answers; QR destination approval.

No signups, spending, outreach, deletions, credential printing, or push performed for this inventory.
