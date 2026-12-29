# Free app-builder avenues — Google AI Studio + similar (verified 2026-12-22)

Owner direction: take advantage of Google AI Studio to create full simple apps (e.g. jingle generator), not just one-off outputs; explore free avenues for NostLink/company/client apps. No spend/signup beyond company account in this research.

## Verdict
**Primary route: Google AI Studio Build → export ZIP/GitHub → host on Cloudflare Workers/Pages free (commercial allowed).** AI Studio itself can publish up to 10 apps free on Starter Tier if account eligible, but custom domain, scaling, and API-key exposure make export+Cloudflare the client-safe default. Bolt/Base44/Softr are free backups; Lovable/v0 free are prototype-only (invite/badge or non-commercial host); Replit free closed to new builders Nov 2026.

## Google AI Studio Build
- Builds: full-stack web (React + Node), native Android (Kotlin/Jetpack Compose, emulator, USB install, Play internal testing). Live preview, Antigravity agent edits multi-file.
- Free publishing (announced 2026-12-15): eligible personal Google accounts, up to **10 live apps** on Cloud Run Starter Tier, no billing/card, `*.ai.studio` subdomain, 1 region, max 1 instance, scales to zero. Shared Firestore: 1 GiB, 50k reads/day, 40k writes/day, 10 GiB egress/mo; max 2 apps Cloud SQL; filesystem wiped on redeploy; no custom domain (paid GCP), no Firebase Storage/Secret Manager on Starter.
- Eligibility traps: Google Workspace accounts excluded; active/past paid Cloud billing may exclude; insufficient account activity may exclude; support cannot override. **Company Gmail techgnosis.swibe@gmail.com eligibility unverified — test publish before promising.**
- Export: GitHub sync or ZIP download. Host elsewhere with `GEMINI_API_KEY` as server env var, never in frontend. This is the escape hatch / client-owns-instance path.
- API costs: AI Studio use free; published app's Gemini calls count against owner's key/quota — visitors spend your quota. Free tier models Dec 2026: Hydrogen/3.8 Flash/Flash-Lite/Live/Transcribe free-of-charge; Carbon/Neon paid-only; Nano Banana/Lyria not on free API tier (Lyria in AI Studio paid $0.04–0.10/song per earlier check). Free limits per project (not per key), dashboard-only numbers, examples ~20 req/day newest Flash, 500 Flash-Lite, reset midnight PT. Paid Flash-Lite ~$0.30/$2.50 per 1M in/out; billing setup min $5 prepay, Tier 1 $250/mo cap.
- Rights/data: Google won't claim ownership of generated content; may generate same/similar for others (no exclusivity/copyright promise). Unpaid: prompts/responses may improve Google products, human reviewers may read — **no client confidential/PII/card secrets in free prompts**. Paid services: no training use. EEA/UK/Switzerland end users: paid services only. 18+, professional/commercial developer use intended.
- Android: build/emulator/USB free; Play public needs $25 one-time developer account + closed test 12 testers/14 days new personal accounts. Park until paying need.

## Similar free builders (Dec 2026 checks)
| Tool | Free | Publish free? | Export | Catch |
|---|---|---|---|---|
| Bolt | 300k tokens/day, 1M/mo, no card | Yes, Bolt branding, ~333k req/mo | Code view/edit | Custom domain Pro $25 |
| Base44 | 25 msg + 100 integration credits/mo, 5 apps, auth+DB | Yes | GitHub on Builder+; code edits paid | Domain Starter $16/yr-billed |
| Softr | Unlimited apps, 5 AI credits, 5 users, 5k records | Yes, branding | No code export | Portal/internal only; domain $19 |
| Lovable | 5 credits/day, 30/mo | Invite-only, badge | Git sync free; edit/download Pro | Public site needs Pro $25 |
| v0 | 7 msgs/day | Deploy Vercel | GitHub sync | Vercel Hobby non-commercial only; Plus $30 |
| Replit | Starter closed new users Nov 2026, 3-day trial card | 1 app/30 days legacy | Full workspace | Core $20 |
| Glide/Bubble | Draft/dev only | No | No | Paid to publish |
| Streamlit Cloud | Unlimited public, 1 private, sleeps 12h | Yes | GitHub repo | Python data apps, BYO keys |
| HF Spaces | Static free; Gradio/Docker PRO $9, 2 ZeroGPU exception | Static yes | Repo | Model demos |

## Free hosting for exported apps
- **Cloudflare Workers/Pages free: commercial allowed, no card, static unlimited, 100k dynamic req/day, 500 Pages builds/mo** — already NostLink QR door host. Default.
- Netlify free: commercial allowed but 300 credits/mo total (deploy 15, GB 20) — pauses all sites at cap.
- Vercel Hobby + GitHub Pages: **non-commercial / no online business** — do not use for NostLink/client revenue apps.

## NostLink app ideas (simple, sellable, card-grounded)
1. **Jingle generator** — brief from CARD.md (name/tagline/tone), sung/sonic/whisper/percussive variants via Gemini TTS/Stable/Suno prompts, owner review, download pack. AI Studio Build first.
2. **Content studio** — Pomelli DNA + CARD → post/video scripts, captions, Buffer queue export; media review gate.
3. **Card/QR door builder** — CARD.md form → QR, chat door, vCard, directory listing; unknowns escalate, null stays null.
4. **Demo packet generator** — prospect public info → DNA/card/QR demo page (prepare-only, outreach gated).
5. **Review-reply / follow-up drafter** — grounded in card policies, human approves send.
6. **Client portal (Softr/Base44)** — leads, weekly summary, approvals; only if AI Studio export too heavy.
7. **Internal ops mini-apps** — checklist tracker, lead QA, tier calculator (break-even), handle checker.

## Rules
- Build in AI Studio/company account, export ZIP/GitHub immediately, host Cloudflare; never lock client in builder.
- Client apps: client-owned Google/Cloudflare accounts + own API key/billing when paying; free tier only demo/internal, disclose data-use + quota.
- No confidential client data in free prompts; card facts only as needed, secrets never.
- Verify eligibility/quota live in AI Studio dashboard before quoting limits; limits change often.
- No spend: no Lyria paid, Play $25, Pro builders, custom domains until owner word / client pays.

Sources checked 2026-12-22: datastudios/totalum/vpscost Dec 15-20 AI Studio publish; stacksmesh Dec 3 Build; poixeai/tadadak/shipyard Dec 18-22 Gemini free tier; rightshold/biegao terms; humanrank/bestaicodetools/createstuff Dec 3-16 builders; freevpslab/flaviocopes Dec 17-20 hosting; base44/plainenglish/techpost Dec 19-22 no-code; snapdeploy/skillsafe HF/Streamlit; Google codelab Android.
