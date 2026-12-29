# Free delegate-agent provider sweep — 2026-12-26

Scope: official pricing/docs first. No signup, spending, or credentials used. “Unpublished” means the official pages checked did not state it; do not infer. One account per provider; no quota-evasion multi-accounting.

## Rank for NostLink MCP delegate use

| Rank | Provider | Free allowance / reset | Programmatic surface | Card / signup gate | Main limit |
|---:|---|---|---|---|---|
| 1 | JetBrains Junie Lite | Virtually unlimited normal use; no published quota/tool-call cap | Junie CLI, Air/IDE, GitHub/GitLab, MCP, ACP ecosystem | JetBrains account; official docs say no card | Marketing says offer valid until 2026-12-31; docs call it standing free tier — conflict. API-key auth does not include Lite, so account sign-in on host required |
| 2 | Manus | 300 credits/day, 1,500/month cap, Lite only, 1 concurrent task reported | REST API v2 task create/poll/webhooks; deprecated OpenAI Responses v1 | Account + API key; card requirement unpublished in pages checked | Credit cost per task variable/unpublished; full-access keys; async only |
| 3 | Genspark / GenCode | 100 credits/day until unpublished lifetime allowance; daily grant expires 24h, no stacking | `gsk` CLI, GenCode CLI scripted JSON/headless, API key env, MCP connectors | Account; official marketing says no card to start | Lifetime cap unpublished; GenCode billed straight to credits; SB-Box paid only |
| 4 | Kiro | 50 credits/month perpetual Free | IDE, CLI, web, mobile, Crew, ACP, MCP, CI automation | Account/social/AWS Builder ID; official video says no card | Small monthly pool; model limits |
| 5 | Qoder | 14-day Pro trial, 300 credits once; then Free basic models with unpublished daily/monthly limits + BYOK | IDE, CLI, JetBrains plugin, Cloud Agents, MCP, Skills/Hooks | Account; trial first account only, VM restriction noted | Trial not recurring; free quota unpublished |
| 6 | Tencent CodeBuddy | International Free reported 100 credits/month + 250 welcome/14d | CLI, headless, ACP server, IDE/plugins | Account; card unpublished | Official pricing page not text-retrieved in this sweep, figures secondary-checked against vendor docs; region split |
| 7 | Autohand Code | 15 credits/rolling 5h; monthly cap conflict 50 vs 100 in official pages | CLI, ACP, Agent SDK/API on every plan, local MCP | Account; card unpublished | Hosted MCP integration gated Pro+; free hosted model narrow; quota conflict |
| 8 | GitHub Copilot Free | 2,000 completions + 50 chat/agent requests/month | IDE, CLI, MCP in supported clients | GitHub personal account; no card reported | Tiny agent pool; auto model only; official page not text-retrieved, figures corroborated secondary |
| 9 | Devin / Windsurf | Free light local quota, amount unpublished; unlimited inline/Tab | Devin Desktop, CLI, ACP; cloud agents from Pro | Account; card unpublished | No Devin Cloud on Free; quota opaque |
| 10 | Cursor Hobby/Free | Limited Agent requests + Tab, amount unpublished | IDE, CLI, MCP, cloud agents on paid surfaces | Account; no card reported | Opaque quota; already known no free model lane for NostLink seats |

## Provider notes

### JetBrains Junie Lite
- Official docs modified 2026-12-21: free baseline, not trial/countdown, every JetBrains account, Air or Junie CLI, `/model`, no card, virtually unlimited normal use, no published quota or tool-call limit.
- Model identity conflict across official pages: blog says Qwen 3.6 27B, docs say OpenAI GPT-6 Luna. Treat model as rotating/unverified.
- Offer-valid-until 2026-12-31 appears on marketing pages while docs say standing. Plan as high-value but expiring-risk lane.
- Sources: https://junie.jetbrains.com/docs/junie-lite.html · https://junie.jetbrains.com/ · https://junie.jetbrains.com/blog/junie-lite/

### Manus
- Official help updated 2026-12-17: Free daily refresh 300 credits after initial 1,000 registration credits. Other official Manus pages state Lite-only and 1,500/month cap.
- API v1 OpenAI Responses compatibility is deprecated. Build delegate wrapper on v2 task API, not chat-completions assumptions. Parent test 2026-12-26 proved v1 task completion at 1 credit for a trivial prompt, output extraction incomplete.
- Sources: https://help.manus.im/en/articles/14134826-understanding-credit-consumption-in-the-manus-desktop-app · https://open.manus.ai/docs/v1/openai-compatibility/overview

### Genspark / GenCode
- Official help: Free 100/day up to lifetime allowance, 1 GB AI Drive, limited models/agents. Credits guide: each grant expires 24h after grant, next grant on first visit after expiry, no stacking, skipped days not made up.
- GenCode official help: npm CLI, device-flow login, `gencode run --format json`, hosted multi-family catalog, `GSK_API_KEY` bills key account, no paid plan required, billed to credits not Free Quota.
- Sources: https://jpw.genspark.ai/helpcenter/membership-plans · https://secc2.genspark.ai/helpcenter/credits-guide · https://jpw.genspark.ai/helpcenter/gencode

### Kiro
- Official FAQ: perpetual Free 50 credits/month, open-weight + Claude Sonnet 4.5/Haiku 4.5 with limits. Subscription spans IDE/CLI/web/mobile/Crew/ACP/CI. CLI reads steering + MCP config.
- Source: https://kiro.dev/faq/ · https://kiro.dev/cli/

### Qoder
- Official pricing/docs: Free includes 2-week Pro trial 300 credits, limited completions/NES, BYOK; after trial basic models subject to daily/monthly limits. Trial first account only; anti-abuse suspension for multiple trial accounts explicitly stated.
- CLI/IDE/plugin/mobile/web share credits; MCP/Skills/Hooks supported.
- Sources: https://docs.qoder.com/account/pricing · https://docs.qoder.com/troubleshooting/common-issue

### CodeBuddy
- Secondary reports checked against Tencent billing/docs in Nov–Dec 2026: international Free 100 credits/month, 250 welcome credits/14 days, CLI via npm, headless + ACP. Official pricing text was not retrieved here, so verify in-account before wiring.
- Do not use China/international region switching to multiply allowance.

### Autohand Code
- Official pricing/docs conflict: 15 credits/5h with 50/month on pricing page vs 100/month in docs/CLI page. Use 50/month as conservative planning number until account shows otherwise.
- SDK/API available every plan; hosted MCP integration Pro+; local MCP/client capabilities remain. BYOK/local does not consume credits.
- Sources: https://docs.autohand.ai/getting-started/plans-and-pricing · https://autohand.ai/code/pricing/ · https://autohand.ai/cli/

### GitHub Copilot Free
- Corroborated figures: 2,000 completions + 50 chat/agent requests/month, auto model selection, monthly reset, no rollover. Official GitHub page was not text-retrieved in this sweep; verify before relying.
- Best as occasional coding delegate, not swarm seat.

### Devin / Windsurf
- Official self-serve docs: Free limited usage, Review + DeepWiki; Pro $20 daily+weekly quota across sessions/CLI/Desktop; Teams $80 flat shared credits. Windsurf is now Devin Desktop.
- Free cloud-agent access not included per pricing summaries; quota unpublished.
- Source: https://docs.devin.ai/admin/billing/self-serve · https://docs.devin.ai/desktop/devin-desktop-faq

### Cursor
- Official start page: Hobby Free, Composer access, limited Agent requests, limited Tab. No numeric quota published.
- Source: https://cursor.com/start

## Recommended connection order

1. Junie Lite CLI on Contabo with JetBrains account sign-in — largest free delegate capacity, MCP/ACP native. Sandbox profile, read-only first, tool allowlist.
2. Manus v2 MCP wrapper — already key-connected in Muse; needs NostLink-side key custody decision before HQ use. Async research/deliverable delegate.
3. Genspark GenCode/`gsk` — scriptable CLI + API key; burn daily credits on research/slides/sheets delegates before lifetime cap.
4. Kiro CLI — small but clean MCP/ACP coding delegate.
5. Qoder trial — time-box 14 days/300 credits on one real repo task; do not build dependency.
6. CodeBuddy + Autohand — overflow coding delegates after in-account quota verification.
7. Copilot/Devin/Cursor — opportunistic only; opaque or tiny free pools.

## Terms / safety gates

- Every delegate gets sandboxed profile, scoped tools, no HQ secrets, no client data on free tiers until data terms reviewed.
- Free-tier prompts may train models at some providers; keep CARD/client-confidential material out.
- Account sign-in lanes (Junie, Kiro, Devin, Cursor) must run as the host user; do not share sessions across clients.
- Verify live quota in-account at connection time; all figures above are 2026-12-26 snapshots.
