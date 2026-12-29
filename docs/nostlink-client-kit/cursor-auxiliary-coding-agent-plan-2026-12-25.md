# Cursor / Grok Build as ONE Auxiliary Coding Agent — Plan
2026-12-25. No signup, spending, or credential entry performed. Verify primary pricing/docs before any purchase.

## Answer in one line
Yes — as one extra coding seat that takes bounded repo tasks and returns branches/PRs for review. Not as ecosystem runtime, not as an OpenBot provider lane, not unattended on Contabo.

## Facts used (secondary, recheck primary)
- Cursor renamed Grok Build 2026-11-30.
- Free: limited Agent/Chat/Tab, Grok + Composer models only, no Claude/GPT/Gemini, no BYOK, no Cloud Agents.
- Premium $30/mo+: BYOK OpenAI/Anthropic/Google/Azure/Bedrock, local Chat/Agent only. BYOK excluded from Tab, Auto, Cloud/Background Agents, Automations, CLI, API/SDK.
- Therefore: no Cursor API key plugs into NostLink/OpenBot as a free model lane. Value is a human-supervised coding seat.

## Option A — Free-plan seat (start here, $0)
- Owner machine, Grok Build desktop, company GitHub account.
- Models: Grok/Composer limited pool. Unknown request cap — treat as scarce, spend on high-value tasks only.
- Fit: code review second opinion, small fixes, tests, docs, refactor proposals.
- Limit: rate/pool exhaustion mid-task; no Gemini free key; no cloud/background runs.

## Option B — Premium $30 + free Gemini key (only if A proves value)
- BYOK Google key from AI Studio free tier, entered by owner in Settings > Models, never in chat/logs/repo.
- Gemini free-tier limits apply (RPD/RPM, data-use terms — no client-confidential code on free tier).
- Still local Chat/Agent only; Tab stays Cursor models; no API/SDK lane for OpenBot.
- Decision gate: 2 weeks of Option A tasks merged cleanly + pool repeatedly exhausted on useful work. Otherwise $30 buys nothing NostLink lacks.

## Where it runs
- Owner machine (recommended): GUI app, owner taps, repos cloned locally, push branches only.
- Contabo: NO. 4 vCPU/7.8 GiB HQ already loaded; GUI-under-Xvfb already failed for OpenBot Marketplace; no unattended desktop agent on production host; credential/session risk.
- Muse workspace: no GUI route; Muse SSH already covers headless coding on agent-voice/caller-site.

## Workflow (agent-native handoff)
1. Bino/Platform Coder (NostLink) writes task as GitHub issue: goal, repo, branch name `cursor/<slug>`, files in scope, acceptance tests, out-of-scope list, CARD/null rules if relevant.
2. Owner opens issue in Grok Build, pastes issue link, lets Agent work on branch only. Never main, never force-push.
3. Cursor pushes branch + opens PR with test output. No secrets in PR, no .env edits.
4. Review gate: Platform Coder or Muse reviews diff, runs tests, secret-sweep; Bino approves merge. Reconcile remote HEAD before merge (gh-push SHA-rewrite lesson).
5. Merge = Bino/owner word. Deploy = separate step, Contabo via existing SSH/OpenBot route, never Cursor directly to production.
6. Close issue with evidence link; log model used + pool cost in provider audit.

## Secret handling
- Keys entered only by owner in app settings / Secure Vault. Never chat, issue, PR, screenshot.
- No Vault values, client data, CARD appendix, or provider keys in Cursor context. Public/client-zero code only on free tiers.
- Zero-data-retention does not cover BYOK requests; provider policy applies.

## Task fit
Good: isolated bugfix, test writing, SEO/head patches, eval harness code, docs/spec drafting, UI polish on a branch, dependency/license audit.
Bad: production deploy, credential provisioning, HubSpot/payment writes, outreach, anything needing OpenBot seat state, long autonomous multi-repo runs, client-confidential code on free tier.

## Limits vs existing seats
- Platform Coder (NostLink): persistent, HQ context, 26/26 apps, but 0 skills, blank-turn/rate-limit prone on free lanes. Cursor seat = independent second coder, fresh context per task, stronger IDE agent loop, no HQ memory.
- Muse SSH: headless, can code/deploy agent-voice directly, audit-proven. Cursor adds parallel capacity + Tab/Agent UX owner can watch; does not replace SSH.
- Neither replaces Bino orchestration or owner gates.

## Pilot — top 5 tasks (from recovery/closure queue)
1. SEO/agent-readiness drafts → branch: llms.txt, robots, sitemap, JSON-LD, caller head patch (drafts exist in seo-agent-readiness-audit-2026-12-25.md). No deploy.
2. CARD-only eval harness steps 1–2: fixtures + manifest + pytest runner skeleton (design exists). No live HubSpot cases.
3. Agent-voice instrumentation patch review: read uncommitted Contabo patch via PR copy, add tests, propose commit. No deploy.
4. Directory rebrand/SSR patch proposal: HelixMain→NostLink strings, submit-link SSR, ItemList schema. Branch only.
5. Mesh-voice `/api/qr/:id` PNG + `/healthz` spec-to-code on branch, tests included. Merge only after owner mesh-voice choice.

Success metric: 3 of 5 merged after review with tests green and zero secret/scope violations → consider Premium. Else stay Free or drop.

## Owner taps (only when ready)
Install/sign in Grok Build on own machine; clone repos; later, Premium + Gemini key entry if gate met. Nothing else.
