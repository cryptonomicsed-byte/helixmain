# Paperclip verification and NostLink pilot readiness — 2026-12-23

## Verdict

**GO for a bounded pilot on Cue; NO-GO for adoption/replacement yet.**

Paperclip is verified from its official repository/docs as a self-hosted, MIT-licensed control plane above agent runtimes. It fits NostLink as a ticket, routine, budget, approval, blocker, and audit layer above OpenBot HQ + Cue. It does **not** replace OpenBot, and no built-in OpenBot adapter was found in the official adapter list. Direct control of OpenBot seats therefore remains unproven and would need a small `process`/`http` shim or an external adapter after the pilot proves the governance loop.

No install, signup, spending, publishing, outreach, or credential use was performed for this verification.

## Official sources checked

- Repository: https://github.com/paperclipai/paperclip
- README: https://raw.githubusercontent.com/paperclipai/paperclip/master/README.md
- Key concepts: https://docs.paperclip.ing/guides/welcome/key-concepts/
- Agents: https://docs.paperclip.ing/guides/org/agents/
- Heartbeats and routines: https://docs.paperclip.ing/guides/projects-workflow/routines/
- Adapters overview: https://docs.paperclip.ing/reference/adapters/overview/
- HTTP adapter: https://docs.paperclip.ing/reference/adapters/http/
- Process adapter: https://docs.paperclip.ing/reference/adapters/process/
- CLI installation: https://docs.paperclip.ing/reference/cli/installation/
- Deployment modes: https://docs.paperclip.ing/reference/deploy/deployment-modes/
- API authentication: https://docs.paperclip.ing/reference/api/authentication/
- Database: https://docs.paperclip.ing/reference/deploy/database/

Local operating reference read first: `~/workspace/custom-skills/local-paperclip/SKILL.md`. It is a local skill, not treated as upstream proof where official docs were available.

## Verified

### Identity and license

- Paperclip is a Node.js server plus React UI for orchestrating teams of AI agents: goals, org chart, tasks, budgets, governance, approvals, routines, and run history.
- It is explicitly **not an agent framework** and does not replace the runtime that does the work.
- Official README license line: **MIT © 2026 Paperclip Labs, Inc**.
- Self-hosted quickstart requires no Paperclip account. Paperclip Cloud is separate and not needed for this pilot.

### Self-host requirements

- Packaged CLI path: **Node.js 24.11.0 or newer**.
- Quickstart: `npx paperclipai@latest onboard --yes`.
- Default local setup uses embedded PostgreSQL and local file storage under `~/.paperclip`, serving UI/API at `http://localhost:3100`.
- Source development additionally requires **pnpm 9.15+**; local Claude/Codex subscription sign-in may require Python 3 and provider CLIs. The pilot should use the packaged CLI, not a source build.
- Production/shared deployments should use external PostgreSQL via `DATABASE_URL` and Docker or another managed deployment. Embedded PostgreSQL is appropriate for the isolated pilot, not yet proven as NostLink production storage.
- Do not run onboarding as root/admin; embedded PostgreSQL refuses administrative users. Use a dedicated non-root user on Cue.
- No official minimum CPU/RAM figure was verified in the pages checked. Cue's 23 GiB host is ample by inspection, but actual Paperclip RSS under NostLink load remains a pilot measurement, not a verified claim.

### Security and auth model

- Two deployment modes:
  - `local_trusted`: loopback/local operator, no login, implicit board trust. Suitable only for the first isolated pilot on Cue.
  - `authenticated`: login required; `private` for LAN/Tailscale/VPN, `public` only with explicit public base URL and stricter checks.
- On Linux/macOS, `local_trusted` attempts to deny implicit board access to processes descended from agent runs; agents must use run credentials. This is a useful guardrail, not a reason to expose the pilot.
- Board auth and agent auth are separate. Agent API calls use bearer credentials; local adapters receive short-lived run JWTs. Never paste keys/JWTs into tasks, comments, files, or logs.
- Company-scoped access checks separate organizations, agents, tasks, permissions, and activity inside one deployment.
- Secrets can be stored encrypted and supplied by reference to authorized runs. Company export omits referenced secret values, but plain environment values/local paths may remain, so exports still require review.
- HTTP adapter has SSRF protections: private/loopback/reserved origins are rejected unless the exact origin is allowlisted with `PAPERCLIP_HTTP_ADAPTER_PRIVATE_ENDPOINT_ALLOWLIST`; link-local metadata endpoints remain blocked.
- Telemetry is enabled by default. Official opt-outs include `PAPERCLIP_TELEMETRY_DISABLED=1` and `DO_NOT_TRACK=1`. The pilot command below disables it.
- Mutating actions, approvals, cost events, comments, work products, and heartbeat state are recorded in activity/audit history.

### Heartbeats, routines, budgets, approvals

- Agents do not run continuously. A heartbeat is a bounded execution window triggered by assignment, comment, manual invoke, approval resolution, routine, or optional timer.
- Timer heartbeats are off by default for new agents. Recommended default is timer off, wake-on-demand on.
- Routines are reusable scheduled/webhook/API-triggered jobs. Each firing creates/reopens an execution task, assigns it, wakes the agent, and leaves run history. Concurrency and catch-up policies exist; defaults are intended to avoid pile-ups/missed-run floods.
- Tasks support atomic checkout, blockers, comments, documents, attachments, work products, and status lifecycle. Resolved blockers and completed children can wake dependents/parents.
- Budgets can be company, agent, and project scoped. Official docs describe an 80% warning and 100% pause/no further heartbeats. README caveat: enforcement uses recorded spend, so usage reporting delay or in-flight work can delay a hard stop. Keep provider-side hard caps; Paperclip budget is not a substitute for provider billing controls.
- Approvals are governance gates for strategy, hires, budget overrides, review stages, and board requests. Approval resolution can wake the requester. A Paperclip approval/interaction is a coordination record; it does not itself authorize spending, publishing, outreach, credential access, or deployment.

### Adapter fit above OpenBot HQ + Cue

Official built-ins include Claude Code, Codex, Gemini CLI, OpenCode, Cursor, Pi, Hermes, Grok, Kimi, OpenClaw Gateway, `process`, and `http`, plus external adapter packages.

Fit assessment:

- **No built-in OpenBot adapter was verified.** Do not claim Paperclip can directly wake, assign, or read OpenBot HQ/Cue seats today.
- `process` adapter: runs a local command on the Paperclip host, injects `PAPERCLIP_*` context, streams stdout/stderr, and lets the command call back to Paperclip. Good for a Cue-side shim that mirrors checklist state or invokes an already-authorized local tool.
- `http` adapter: POSTs JSON with `runId`, `agentId`, and `context` to a controlled webhook; non-2xx is failure. Good for a future OpenBot bridge service, but private endpoints require exact-origin allowlisting and the bridge must authenticate/idempotently handle retries.
- `process` and `http` are functional but not selectable in the current agent-form Harness dropdown; configure via API or imported company export.
- Safest pilot shape: Paperclip mirrors NostLink checklist/governance only. OpenBot HQ remains operations, Cue remains coding, Muse's 20-minute external check remains independent. No client data, no provider keys, no autonomous spend/publish/outreach path.

## Unverified / risks

- Whether Bino/Cue already has a Paperclip instance, version, company, or service installed. Historical local memory shows prior Paperclip use, so **check before installing anything** to avoid a duplicate instance.
- OpenBot API/webhook surface sufficient for a reliable Paperclip adapter: wake semantics, idempotency, task/comment writeback, run/cost reporting, and session revocation behavior are unproven.
- Actual RAM/CPU/disk use on Cue beside OpenBot, embedded PostgreSQL durability/backup/restore, upgrade/rollback behavior, and long-run scheduler reliability.
- Whether budget accounting will see OpenBot/provider spend accurately enough to enforce NostLink caps. Until proven, treat budgets as visibility + pause for Paperclip-launched work only.
- Hosted Paperclip Cloud pricing/terms were not needed and were not verified; do not quote them.
- Security posture beyond official docs, dependency vulnerabilities, and release provenance were not independently audited in this pass. Pin a version after the first successful pilot run and record it before wider use.

## Exact pilot plan — Cue, one company, no client data

### Phase 0 — Bino host preflight, read-only

Run on Cue as the normal non-root operator user. Do not print env files, tokens, or secret paths' contents.

```bash
id
node --version
command -v paperclipai || true
paperclipai --version 2>/dev/null || true
free -h
df -h "$HOME"
ss -ltnp 2>/dev/null | grep ':3100 ' || true
ls -la "$HOME/.paperclip" 2>/dev/null || true
```

Report only: Node version, whether `paperclipai` exists/version, free RAM/disk, whether port 3100 is occupied, and whether `~/.paperclip` already exists. If an instance already exists, stop and report its version/service state; do not onboard a second one until owner/Bino decides whether to reuse or isolate.

### Phase 1 — isolated install, only after owner/Bino host go-ahead

If Phase 0 shows Node 24.11+ and no conflicting instance/port, run exactly:

```bash
PAPERCLIP_TELEMETRY_DISABLED=1 npx paperclipai@latest onboard --yes --data-dir "$HOME/paperclip-nostlink-pilot" --no-install-service
```

Constraints:

- Loopback only; do not use `--bind lan` or `--bind tailnet` in phase 1.
- No Paperclip Cloud signup, no provider API keys, no client data, no imported company package.
- Record the installed/reported version and data directory. Do not copy config/env/secret files into chat or the repo.
- If onboarding offers a CEO/agent/model setup that requires credentials or spending, stop at the healthy empty instance and report the exact prompt instead of entering credentials.

### Phase 2 — one-company governance proof

In `http://localhost:3100` on Cue, create exactly one company: **NostLink Pilot**. Goal: prove control-plane loop only.

Create mirror tasks only, with no client data:

1. `Pilot: checklist mirror`
2. `Pilot: blocker wake` blocked by task 1
3. `Pilot: approval gate`
4. `Pilot: routine execution`

Set conservative pilot budgets before any agent run: company and agent caps low enough that a reporting error cannot create meaningful spend; provider-side caps remain authoritative. Prefer a no-model `process` adapter proof configured via API/import: a local harmless script that reads Paperclip context, posts a completion comment/status through the API, and exits. Do not paste its run JWT anywhere.

Acceptance evidence required:

- Company boundary: only NostLink Pilot exists in the pilot instance.
- Task checkout prevents duplicate claim; status/comment history persists after restart.
- Completing the blocker wakes or makes actionable the dependent task.
- Approval request pauses work; approve/reject wakes the requester with the decision recorded.
- Routine firing creates exactly one execution task under the chosen concurrency/catch-up policy; missed/overlap behavior is observed, not assumed.
- Budget warning and hard-stop behavior are demonstrated with recorded test spend or a documented non-spending simulation; if simulation is not possible, mark budget enforcement unverified rather than spending to prove it.
- Restart Paperclip and confirm tasks/approvals/routine history survive; record RSS/CPU/disk before, during, and after.
- Backup/export review: export contains no secret values; restore path is documented before any real NostLink data enters.

### Phase 3 — OpenBot bridge decision

Only after Phase 2 passes, design the smallest bridge:

- Cue first: `process` shim mirrors Bino/checklist status into Paperclip tasks; no direct seat control.
- HQ second: `http` webhook only if OpenBot exposes a stable authenticated endpoint or Bino runs a dedicated bridge service with shared-secret auth, idempotency keys, exact-origin allowlist, and writeback limits.
- Keep Muse external 20-minute check and OpenBot internal routines running during the pilot; Paperclip must earn replacement of any layer with evidence.

## Go / no-go gates

**GO to Phase 0 now:** read-only Cue preflight by Bino/owner host access.

**GO to Phase 1 only if:** Node 24.11+, non-root user, port/data-dir conflict resolved, telemetry disabled, loopback-only, no credentials/client data.

**NO-GO for adoption until:** Phase 2 acceptance evidence passes, OpenBot bridge semantics are proven, backup/restore is tested, version is pinned, and budget reporting is reconciled against provider records.

## Next owner/Bino step

Bino runs Phase 0 on Cue and reports the six read-only facts above. That determines reuse-vs-isolated-install before any command changes the host.
