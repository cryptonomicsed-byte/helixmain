# YouTube 4-video review — NostLink / ecosystem / agent orchestration
Reviewed 2026-12-22 evening ET. Sources: YouTube descriptions/summaries + transcript mirrors + independent checks. Nothing here is canonical; claims graded below. No signup/spend/install.

## Verdict in one line
All four episodes describe the same machine NostLink is already building: **specialist agent departments + skills + a company brain (facts/logbook/lessons) + scheduled routines + eval/feedback loops + human gates on publish/spend**, sold as a managed outcome (permissionless demo → 30-day implementation → rented AI employees), not as a cheap chatbot. The transferable parts are the loops and department anatomy; the headline money numbers are self-reported.

---

## 1. Grok Bot is scary good at marketing — James Dickerson (Boring Marketer)
https://youtu.be/d-M1mV0rUmc
- **Treg as one key** for marketing/sales APIs (scraping, SEO/AEO, enrichment waterfall Hunter/Apollo/FullEnrich, ads, social posting, Search Console/Analytics) via OAuth; ~20 specialist sub-agents spun up in minutes; live Meta ad spy on 11 DTC brands ~6¢.
- **Three layers:** team (chief of staff + specialists) / skills (open-source marketing skills) / company brain (Obsidian-style: what you sell, to whom, what shipped, what worked).
- **Eval loop is the moat:** weekly collect assets+stats → judge agent labels patterns (real / likely / not clear / too small) → lessons back into skills. Change one thing, keep only if score rises. 2–3%/week compounding is illustrative, not measured.
- **Model routing by task** (his blind evals): Sol long sales pages, Opus video editing/copy/Meta ads, Gemini Google search ads/YouTube packaging. Skills raised scores on 25/26 models in his study.
- Swipe file → service; zig when everyone has same tools (IRL, community, one 10x piece, underserved channels/ICPs).
- **Verify:** Treg is real — third-party checks 2026-12-22: 4,200–4,300+ endpoints, 140+ providers, pay-per-call at provider rate, claimed 0% markup, $1 free credit, MCP connector, early access/no uptime SLA. 6¢ ad-spy and model rankings: **unverified** (no billing record/benchmark design shown). Google sponsor segment in episode.
- **NostLink fit / caution:** Ad-spy + AEO/SEO + enrichment per-call fits Lead Finder/Deep Scrape and the footprint repackage (GBP/AEO/ads) without SaaS seats. **But prior standing caution stands: treg license bars hosted/managed/embedded third-party use without authorization, and a 2026-10-23 breach exposed server command/stored keys — no client instances, no hosted client keys, no signup without owner word.** If ever tested: own-team only, capped key, own keys win. Eval loop + judge labels map directly onto Flow Keeper weekly cycle and the weekly client summary.

## 2. Self-Running AI Businesses Are Here with Grok Bot — Alex Finn
https://youtu.be/14dHmsTnBpk
- agentusecases.ai directory built/run by GrokBot agent "Milo": daily scrape Reddit/X → publish with SEO/AEO → morning newsletter. Reported **$1,800/mo sponsor revenue, ~6,000 subscribers, ~25 min total hands-on**.
- **Reverse prompting:** give agent your interests/skills/audience, ask what micro-business it can build+run; >half his prompts are questions ("what's the best way?").
- **Routines = cron:** morning health check (spam), pre-send slop review, daily improvement pass from analytics, win-back email ~every 2 weeks. Approval gate before send/publish.
- Build where better models help you (directory/SEO) not hurt you (photo-edit wrappers). Stack 3–4 small bets; each feeds next (newsletter pushed a $30K/2-day product sale). Competitor = validation. ~$200/mo token cost framing.
- **Verify:** Site/revenue/subs **self-reported, no audit**; secondary write-ups flag he seeded traffic from an existing audience — zero-audience baseline will not match. $18K newsletter value is $3/subscriber arithmetic, not cash.
- **NostLink fit:** This is the directory bet already in the ecosystem (card/SID directory, "new age phone book for agents") plus a travel-use-case directory/newsletter as a client-zero asset that compounds and feeds NostLink sales. Routines list is a ready template for HQ/client seats: health check, pre-send review, daily improvement, win-back. Reverse prompting = how to pick the next micro-bet without brainstorming in circles.

## 3. Build a 1-Person Business with AI Agents — Kenshi Arasaki (heyyyy)
https://youtu.be/oYPrhYiPaMY
- 3 founders, **9 virtual departments** on cloud servers, coordinated in **Slack**: Customer Support, Product Performance, Creative Ops (~3,000 ads/mo), Chat QA, Marketing Ops, UGC Ops, SEO Ops, **LLM Ops** (quality/cost/P50-P90 latency per provider), **New Agent** (builds new departments).
- **Department anatomy (5 parts):** skills + memory + self-improvement loop + configurable model + scheduled jobs.
- **Memory:** thousands of Git markdown files in 3 kinds — **facts** (loaded every run), **logbook** (history/state), **lessons/rules** (from corrections) — small local embedding model → Postgres retrieval, small context per task. Inspired by Garry Tan's G-Brain.
- **Autonomy is earned:** start semi-manual/terrible; feedback explaining *why* + principles; passable ~iteration 6, beats founder on narrow tasks ~iteration 20. Humans still approve anything published externally or spending money.
- **New Agent interviews** the founder, decides extend-vs-spawn, writes spec across 9 categories (mission, tasks, data sources, tools, guardrails, scheduled loops, success metrics…). Departments share a company brain; when they argue, human names authoritative source.
- Cost ~**$1,700/day** frontier-model API (~$620K/yr) — leverage, not free.
- **Verify:** $80M run rate/7 months is **founder-reported, December partly projected**; third-party app-store estimate for October ~$3.13M vs ~$4.67M/mo implied. Architecture is detailed/consistent; scoreboard is not audited. Taste/domain (13 yrs games for women) credited heavily.
- **NostLink fit — highest of the four:** This is HQ + Cue described back to us. HQ OpenBot = ops departments (Ọmọ Kọ́dà orchestrator), Cue = coding with Bino orchestrator + repo stewards. Adopt explicitly: (a) facts/logbook/lessons memory per seat — CARD.md is the facts layer, Flow Keeper log is logbook, lessons file per seat is the missing piece; (b) LLM Ops as a named function (provider quality/cost/latency — we already audit providers ad hoc); (c) New Agent interview spec = SID L1 / agent-designer template for client seats; (d) earned-autonomy gates = owner media-review + no-spend rules, relax per seat only after clean iterations; (e) Slack-channel-per-department = OpenBot seat chats today, 3D office as view layer later.

## 4. Start 1 Person AI Agency in 2027 ($100k/mo+) — Nick Vasilescu (Orgo)
https://youtu.be/-TKvXpmISKE
- **Four steps:** diagnose bottleneck (Theory of Constraints) → **permissionless project** (send finished fix + Loom with your face; ~80% of sale is trust/character) → **30-day implementation** (half up front, half on completion) → **rent managed AI employees** recurring (he cites $5,000/mo some clients).
- **Service-as-software:** $1,500/mo outcome replaces $39/mo tool; claimed **70–90% gross margins**; installation alone commoditized, remaining offer = outcomes + security/management of agent fleets in sandboxes.
- **Four factories:** software (cloud coding agents), design (Gemini + Paper MCP + swipe file), data (Treg), content (Riverside + Claude edit + vidIQ + Higgsfield thumbnails).
- Land client #1: 50 warm contacts, nail one, referrals + content, ads at 3–10 clients. Tier list: S = fractional AI operator / managed agent fleets; F = cheap AI receptionist/chatbot, Fiverr gigs.
- **Verify:** Margins, $5K/mo, "99.9% of businesses have zero AI employees" — **asserted without data**; his $3,500 first client in week one is self-reported. **OpenWorks is real and official:** OpenAI funds local partners up to **$8,000/mo stipend**, 4 days/mo in-person + monthly workshop, free for independent US small businesses + 3 months ChatGPT Business (openai.com/openworks, checked 2026-12-22). NostLink's OpenWorks application is already under review per memory — watch only.
- **NostLink fit:** Permissionless project = our free demo packet (Pomelli DNA + CARD + QR) — already the plan; add face-on-Loom walkthrough for trust. 30-day implementation = setup fee framing. Renting managed employees = $299/$500/$1,500 tiers (our costed gross ~41–50% at caps, honest vs their 70–90% claim; Elite $2,500 proposal still under his $5K anchor). Four factories map to Cue (software), Brand Builder (design), Lead Finder/Deep Scrape (data), Social Operator (content). F-tier warning confirms: never sell "AI receptionist" alone — sell footprint + front desk outcome.

---

## Cross-video synthesis → NostLink/ecosystem actions (proposals, not locked)
1. **Department standard:** every HQ/Cue/client seat gets skills + facts/logbook/lessons memory + scheduled routine + model choice + eval loop. CARD.md/SID already cover facts/identity; add per-seat lessons file and weekly judge pass (Flow Keeper).
2. **Eval loop weekly:** assets + stats → judge labels real/likely/unclear/too-small → update skills. Applies to NostLink's own Buffer posts first (client zero), then client weekly summaries.
3. **LLM Ops function:** track provider quality/cost/latency per seat; route by task (coding vs copy vs Google/video), not by brand loyalty.
4. **New-agent interview spec** (9 categories) as the template when spawning seats/client SIDs — extend-vs-spawn decision included.
5. **Earned autonomy ladder:** semi-manual → passable (~6 iterations) → trusted narrow task (~20); publish/spend gates stay human until lessons stop growing. Matches owner media-review gate.
6. **Permissionless demo + face Loom** as the outreach unit once outreach is authorized; warm-50 list before ads.
7. **Directory/newsletter micro-asset** (travel agent use cases / card directory) as compounding top-of-funnel, routines-run, approval-gated.
8. **Treg:** data-factory candidate for own-team research only; license/breach caution blocks client/managed use. No signup/spend without owner word.
9. **Discount all headline numbers** ($80M, $1,800/25min, 70–90%, 6¢) — architecture yes, scoreboard no. Our tier economics stay costed from our own caps.

## Claim grades
| Claim | Grade |
|---|---|
| Treg exists, 4,200+ endpoints, pay-per-call, MCP | Verified (third-party, 2026-12-22) |
| 6¢ ad spy; model rankings; 2–3%/wk compounding | Unverified / illustrative |
| agentusecases.ai $1,800/mo, 6K subs, 25 min | Self-reported, audience-seeded |
| Kenshi $80M run rate, $1,700/day, 3,000 ads/mo | Founder-reported, partly projected |
| Department/memory/autonomy architecture | Detailed, consistent, adoptable |
| AI agency 70–90% margins, $5K/mo managed | Asserted, no data |
| OpenAI OpenWorks up to $8K/mo partner stipend | Verified official (openai.com/openworks) |


---

# DEEP DIVE EXTENSION — 2026-12-22 evening (second pass)
Full transcripts reviewed per video + primary checks (GitHub repos, vendor pricing, SEC Form D, live sites). No signup/spend/install/outreach. Grades: A primary-verified · B self-reported consistent · C estimate/projection · D contradicted/misleading.

## Cross-video operating system (the synthesis)
All four converge on one stack, which NostLink already has most of:
**Truth (CARD.md) + Identity (SID) + Skills (know-how) + Departments (HQ ops / Cue coding) + Routines (cron) + Eval ledger (fixed-code judge) + Lessons memory + Owner publish/spend gates.**
Missing/weak pieces found: (1) eval ledger with deterministic judge, (2) per-seat lessons/logbook beside facts, (3) dispatch receipts proving specialists actually ran, (4) iteration-counted gate removal, (5) routine-liveness checks, (6) permissionless packet + face Loom as outreach unit (prep only).

## 1. Dickerson / Boring Marketer — deep findings
- **Boring Marketing Skills verified:** github.com/boringmarketer/boring-marketing-skills — 32 skills, MIT, created 2026-11-16, ~1.1k stars, every skill works without paid tool, `/start-here` ~3 min, per-client folders. Groups: start-here (5) / get found (8: GBP, local-seo, service-area-pages, ai-search, site-audit, keyword-research, seo-content, programmatic-seo) / get chosen (5: reviews, first-screen-check, landing-page, direct-response-copy, lead-magnet) / get the call (6: paid-ads, google-ads-tracking, ads-incrementality-check, meta-ads, speed-to-lead, creative) / bring back (3) / win clients (2: find-local-clients, pitch-the-fix) / market yourself (3). Caution: third-party security scan flagged 8 write-capable skills (GBP, meta-ads, landing-page etc.) — audit before install, never blind-install into HQ. Thin programmatic/service-area pages = reject for travel trust.
- **Team:** slide = chief of staff + 5 specialists (Scout/Site/Creator/Ads/Pipeline); screen showed 13 bots, "about 20" self-reported. **Live failure:** chief bypassed specialists, made 40+ calls itself, stale specialist memory. Lesson = dispatch receipts + specialist-use audit in HQ (Ọmọ Kọ́dà logs seat/tool/cost/CARD version/output/review status).
- **Brain:** collect counts daily → **judge is fixed code** labeling real/likely/not-clear/too-small → learn (bet→ship→check→pattern→principle). Outputs whats_working/dig/moves/backlog. Brain-as-MCP self-reported, no auth/isolation shown — NostLink CARD provenance rules must govern any brain MCP.
- **Demo numbers (bot-reported, no invoices):** 11 DTC brands, 39 ads, ~$0.06; 14 sites scraped $0.001 under $3 cap; 6 images $0.21 ($0.035 ea); 12 keywords $0.004. Sample inconsistent 300 vs 336. Bot self-critique = CARD doctrine: templates not ads until real price/reviews/slots supplied; image models cannot fake proof; scarcity needs live inventory.
- **Treg verified + caution sharpened:** one key/bill, MCP https://treg.to/mcp/, $1 free credit, pay-per-call claimed 0% markup, catalog counts unstable 3,700–4,406 endpoints / 116–150 providers. Skill ask-threshold $0.01/call; James's slide loosened to $1 = 100× weaker, reject. License Apache-2.0+terms: own-org use OK, offering as hosted/managed/embedded service needs written authorization. 2026-10-23 incident primary-verified: server command execution, tokens/sessions invalidated, connected accounts revoked where possible, keys added to Treg to be treated exposed. Rule stands: no signup/client keys/PII; internal capped research pilot only with owner word.
- **Model routing eval (self-run, detailed):** 15 jobs, 35 brands, 661 assets, 4,774 AI-judge votes. Sol 58% ~$0.04/piece (cold email 92%, campaign plans 91%, long sales pages 78%, zero unsupported claims), Opus 52% ~$0.10 (video editing 77%, Meta ads 64%, landing 62%; adds unsupported details — fact-check gate required), Gemini Neon 40% ~$0.21 (video ads 75%, Google search ads 70%, YouTube packaging 61%; copy too long for feed, equal-length drops to last). Routed 19-piece week ~$2.10. AI beat proven human winners only 19%; judges ID'd AI 98%; <1/5 AI video ads preserved product. Skills helped 20/21 or 25/26 models (denominator inconsistent). Use as routing hypothesis logged vs real outcomes, not gospel; AI-judge ≠ customer demand.
- **Frameworks to steal:** fact-constrained writing ([NEED: fact] placeholders, never invent), cross-lab fact-check (supported/inferred/unsupported/contradiction vs CARD hash), swipe-file schema (hook/offer/proof/CTA/landing match/guarantee/price anchor/gaps/transferable vs non-transferable), template+proof-intake, weekly 10-concept cadence draft-only, zig (IRL/community, 10× asset, underserved channel/ICP).
- **2–3%/week compounding: unverified, never sell it.**

## 2. Finn / agentusecases.ai — deep findings
- **Live site verified:** 2,584 use cases, 27 agents, Daily 5 at 6:30am PT, sponsor page $500/week, 3 sold, 5,431 subscribers (Dec 16), 1,547 avg opens, 28.5% open rate, ~2,180 visits/day. Newest entries dated 2026-12-07 at check — routine-liveness failure/pause, contradicts unqualified daily-update claim.
- **$1,800 grade D as monthly recurring:** same total reported October as cumulative sponsor revenue ($500 Pane + $600 Lasso + implied $700). No P&L (Grok Bot, tokens, Vercel, Resend, Stripe fees, audience cost missing). $30k Black Friday unattributed. $18k list value = $3/sub assumption. 25-min claim omits his X announcement/audience seeding; sponsor page says most readers find via X.
- **Hidden stack:** Cursor agents, GitHub PRs, Resend, Stripe — video implies Grok Bot alone. Governance risk: silence = ship, autonomous account/password creation + purchasing normalized. Reject both.
- **Routines (adopt):** daily scrape/publish, newsletter, morning health check (spam), pre-send slop review, daily improvement from analytics, bug/PR loop, subject A/B, bounce cleanup (85/5,200), win-back ~2wk. Add 5th: routine-liveness alert.
- **Frameworks:** reverse prompting (brief audience/assets/constraints, ask simplest maintainable business + which routines), >50% questions in discovery only, model-improvement test (better models help vs hurt), directory→email→tools→community ladder, repeated-question mining, competitor=validation (weak: proves existence not obtainable demand), NZ framework actually 4 elements incl independence from platforms — cuts against X/Google/Vercel dependence.
- **NostLink version:** verified travel-card directory (owner-confirmed CARD, source+last-verified per entry, null stays null, machine-readable feed) → health/pre-send/improvement/liveness routines → owner review → tier tools → community after proof. Sponsor template internal only.

## 3. Arasaki / heyyyy — deep findings (highest fit)
- **Departments:** New Agent, Customer Support (fully automated claimed >15–20 human team, no metrics), Product Performance (fully automated), Creative Ops ~3,000 ads/mo (gate now only launch go/no-go), Chat QA, Marketing Ops, UGC Ops, SEO Ops, LLM Ops (quality/cost/P50/P90). 4 of 9 feed paid UA — performance-UA company. 1 Slack channel/dept, 1 thread/task, dispatcher polls 10s, replicated cloud workers hundreds parallel, Render+AWS, git worktree/task, setup script/dept in Git.
- **Anatomy:** skills + memory + self-improvement + configurable model (Gemini Neon/Argon preferred writing) + scheduled jobs. Simplify ~20× loop vs model over-engineering. Half-day build claim grade C− (3 CS founders, prior exit).
- **Memory:** thousands Git markdown/dept: facts (load every run) / logbook / lessons-rules; small local embedding → Postgres recall subset. GBrain inspiration verified MIT markdown-in-git, PGLite/Postgres+pgvector, MCP, keyless local — evaluate later on client VPS, NOT HQ at 90–95% RAM. Departments argue → human names authoritative source (NostLink: owner-confirmed CARD > client sources > Pomelli/DeepScrape inferred > model inference).
- **New Agent interview 9 categories:** identity/mission, responsibilities, data/tools/deps, decision-making, guardrails, Slack-appropriate scope, scheduled loops, success metrics, self-improvement. Extend-vs-spawn first. SID mapping: identity locked, lessons append-only, identity change = re-interview.
- **Trust:** start semi-manual terrible, gates off one at a time, feedback = why + principle not what, ~6 iterations passable, ~20 better-than-founder narrow. Publish + spend gates stay human even at scale — validates owner gates. No formal eval suite; human judgment + ROAS + ICP judge panel (only structured eval).
- **Numbers graded:** app/founders/prior exit A (Embracer $31M + up to $74M earnout). **"No VC" D:** SEC Form D $11.3M securities sold Jul–Aug 2026. $80M run rate C (Dec projected, annualized month, profit unaudited; Sensor Tower ~$70M gross pace B−, other tracker Oct ~$3.1M vs $4.7M implied). $1,700/day B plausible no invoices. 60-FTE equivalence C never quote. Taste: 13 yrs games for women, ICP women 24+, narrative cost collapse 300–1,000 writers → infinite content.

## 4. Vasilescu / Orgo — deep findings
- **Sequence:** diagnose bottleneck (Theory of Constraints) → permissionless project (finished fix + face Loom, just send the thing, no permission DM) → 30-day implementation half/half → rent managed intelligence/fractional operator. Origin: 50 warm contacts → 7 calls next day → $3,500 first client week 1 (B−). Paid ads only after 3–10 clients. Content parallel.
- **His own later correction (primary blog):** setup fee fixed scope/start/end/training + retainer for responsibility; one job first, screen-record → SKILL.md SOP with never-do list, approval on send/spend/delete, **10 reliable days before workflow #2**, overnight proactive deliverable day 1, agent in client's existing channel, 3 deep > 400 shallow, B2B2B resold agents churn less. This converges on NostLink setup+monthly — adopt SOP.
- **Tier list full:** S fractional operator / managed fleet / custom fine-tuned models. A company brain, IT-for-agents/security, reverse legacy, follow-up/customer-success, niche outbound, OSS stack lead magnet. B software factory, content factory, AEO/SEO/ads (crowded), niche AI-native firms, back office, audits-as-ascension, industry products. C lead-leak teardowns, revenue pilots, training. F receptionist, chatbot, AI websites (do inside delivery, can't sell), Zapier/n8n $20 gigs. **Headline follow-up department, not receptionist.**
- **Tools verified:** Orgo VM/computer per agent, Starter $29/Growth $99/Scale $399, hourly from ~$0.023, Medium $0.055/hr; security claims vendor-only, no SOC2 evidence surfaced, VM isolation ≠ agent safety. T3 Code MIT cockpit for existing subscriptions, not cloud/tokens (video conflates). Paper MCP free 100 calls/wk, Pro $20/editor 1M/wk, HTML/CSS canvas. Riverside MCP Grow+ ~$34–45, vidIQ free/Boost $19, Higgsfield credit paid. Bops FSL-1.1 (use/serve clients OK, no competing hosted service, Apache after 2y) Mac/OpenAI-only — reference only.
- **OpenWorks A but incomplete framing:** up to $8k/mo stipend ceiling unpublished calc, free in-person help min 4 days/mo + workshop, 20 communities no Florida listed, recipients get 3mo ChatGPT Business. Validates lab-funded SMB adoption, not $5k fleets. Acceptance = owner gate (in-person/local vs travel-first).
- **Economics D/C:** 70–90% margins no cost definition, $5k/mo unlimited segment-mismatched, $100k/mo title math never derived, 99.9% no AI employees asserted, trust=80% asserted. NostLink $1,500 Full validated by his outcome anchor; Elite $2,500 credible fractional step; setup $750/$1k/$1.5k founding half already his corrected shape; consider 50/50 setup terms owner-decides, don't stack confusing quarters. Math: 5×$500=$2,500/mo gross, 5×$1,500=$7,500, $10k needs Full/Elite mix.

## Adoption checklist — NostLink / HQ / Cue
### Adopt now $0 (internal, no outreach/spend)
- [ ] Eval ledger (Flow Keeper): asset ID/date/channel/offer/features/CARD version/model+skill versions/cost/tracked link/raw metrics/judge label/lesson/skill-change proposal/owner approval. Fixed-code judge real/likely/not-clear/too-small; too-small is legal answer.
- [ ] Facts/logbook/lessons file convention per HQ seat + Cue steward; grep recall now, no Postgres/embeddings on HQ. Lessons = what failed/why/principle/rule + iteration counter; gate loosens ≥6 reviewed iterations, better-than-owner claim ≥20.
- [ ] Trust-vs-autonomy matrix per seat; publish/spend gates permanent owner.
- [ ] Dispatch receipts + specialist-bypass audit (Ọmọ Kọ́dà/Bino).
- [ ] New-agent 9-category interview as on-demand skill (extend-vs-spawn), output SID spec; zero standing RAM.
- [ ] Authoritative-source registry written once; contradiction → owner question.
- [ ] LLM Ops logbook inside existing seat (quality/cost/latency/allowance resets, e.g. Mistral Jan 9); model-routing hypothesis table logged vs outcomes.
- [ ] Routine pack: health check, pre-send slop/fact review, daily improvement max 3 hypotheses w/ metric+period+sample+alt explanation, liveness check, list-hygiene draft-only.
- [ ] [NEED: fact] placeholders + cross-model fact check vs CARD hash; template+proof-intake product rule.
- [ ] Travel swipe file manual/free (Deep Scrape/Lead Finder): competitor offers/ads/landing match/proof/cancellation/price anchor/gaps; Meta Ad Library mining; ICP judge panel sequential free models (agency owner/front-desk/traveler) scoring drafts pre-owner-review.
- [ ] Audit/adapt selected Boring skills (start-here, GBP, ai-search, reviews, first-screen, speed-to-lead, pitch-the-fix patterns) — read code first, no blind install.
- [ ] Permissionless packet prep: Pomelli DNA + draft CARD labeled inferred + QR + one finished fix + face-Loom script; warm-50 list internal names only. No send without owner word.
- [ ] Headline copy shift proposal: follow-up/quote-chase/reactivation outcomes lead, receptionist mechanism second. Company brain = CARD said plainly.
- [ ] Delivery SOP: one job, record→SKILL.md never-do, send/spend/delete approval, 10 reliable days, overnight deliverable, existing channel, 3 deep.
- [ ] Cue: worktree/task + setup script/repo, concurrency cap 1–2 HQ RAM; eval-judge + dispatch-receipt schema as code with tests (inferred cannot overwrite confirmed, NEED blocks publish-ready); skill-audit checklist; simpler-and-better ×20 review prompt.
- [ ] Reverse-prompt routine design + model-improvement filter for next micro-asset; directory→email→tool ladder design internal.

### Later (owner gate / revenue / client VPS)
- [ ] Hosted Treg capped internal research pilot (no client keys/PII/people-search); Paper MCP free trial Brand; T3 Cue cockpit if subscriptions cover; Riverside/vidIQ/Higgsfield paid only after cadence proves need.
- [ ] GBrain/Postgres+pgvector recall on client VPS/future HQ; dispatcher/worker pool when volume demands; frontier budget % revenue; Creative Ops volume with ROAS.
- [ ] Publish card directory/newsletter, sponsor sales, scraping at scale, translations, A/B live, paid community.
- [ ] Elite fractional-operator narrative after fleet reliable; B2B2B host-agency packaging; niche travel outbound; fine-tuning only consented eval'd corpus.
- [ ] Ads automation client-owned accounts paused-first; Brain MCP after auth/isolation/provenance; IRL/community events.
- [ ] OpenWorks acceptance decision if offered.

### Reject
- Silence-as-approval, autonomous account/password/purchase, auto-merge/deploy/post/launch, 20 always-on bots, group-chat-everything, $1 auto-spend, client keys in Treg, self-host Treg managed service, fake proof/scarcity/before-after/reviews, thin programmatic pages, Slack migration, $1,700/day or 3,000 ads targets, fully autonomous client support pre-iterations, nine departments pre-client-zero, home-lab swarm, $5k unlimited, receptionist/chatbot/website/Zapier headline offers, infiltrate/lock-in language (client owns instance/card/data), security superlatives, Orgo default substrate vs client $5–7 VPS, quoting any headline number ($80M/$1,800-mo/70–90%/6¢/2–3%) in NostLink claims.

## Updated claim grades
| Claim | Grade |
|---|---|
| Boring skills 32 MIT free no-paid-tool | A |
| Treg product/MCP/$1/per-call; license restriction; 2026-10-23 breach | A |
| Ad spy 39 ads ~6¢; scrape $0.001; images $0.21 | B− bot-reported |
| Model routing Sol/Opus/Gemini; skills help most models | B self-run eval |
| 2–3%/wk compounding | D unverified |
| agentusecases live counts/sponsor $500wk/5,431 subs | A live site |
| $1,800/mo recurring; 25 min total; $30k attribution | D/C |
| heyyyy app/founders/prior exit; Form D $11.3M | A |
| $80M run rate; $1,700/day; 3,000 ads/mo | C/B |
| No-VC framing; 60-FTE equivalence | D/C |
| Orgo/T3/Paper/Riverside/vidIQ exist+pricing | A/B vendor |
| OpenWorks up to $8k/mo + in-person terms | A official |
| $5k/mo managed; 70–90% margins; $100k/mo | C/D asserted |
