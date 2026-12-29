# NostLink / HelixMain Access Map — verified 2026-12-22 21:19 EST, corrected 21:28 EST
No publish/spend in this audit. HTTP checked live from this VM.

## Correction 21:28 EST — Cloudflare Tunnel to Contabo
Cloudflare API read (company account) shows tunnel **contabo-dashboards = healthy**, 4 connections, origin on Contabo. Ingress:
- `dashboard.omokoda.duckdns.org` → `http://127.0.0.1:3102` (HelixMain dashboard on Contabo)
- `sid.omokoda.duckdns.org` → `http://127.0.0.1:3103` (SID SaaS on Contabo)
- `mesh.omokoda.duckdns.org` → `http://127.0.0.1:3104` (Agent-Mesh UI / Meshenger-facing UI on Contabo)
- fallback 404
Dec 21 Contabo inventory also listed api 3101, dashboard 3102, sid-saas 3103, agent-mesh-ui 3104, agent-voice 8011, caddy, sip-gateway.
So apps run on **Contabo**, Cloudflare is the tunnel/door — not Workers hosting for SID/dashboard/mesh. Public reachability depends on DuckDNS DNS for those subdomains; Cloudflare zone `omokoda.duckdns.org` is **pending** (not active), so tunnel hostnames may not resolve publicly until DNS is fixed. Workers in account: nostlink, ecc, kgrelay, resume-card-mcp, open-source-review. Pages: oss-weekly-2026-10-04-review only. Second tunnel ecc-openbot inactive.
How to find where an app runs: Cloudflare dashboard → Zero Trust → Networks → Tunnels → contabo-dashboards → Public Hostnames (hostname → localhost port), plus Workers & Pages for Workers; Contabo/OpenBot HQ VPS Scout for processes/ports on the box.
Public check 21:29 EST: dashboard/sid/mesh/omokoda/helixmain DuckDNS HTTPS all timed out (10s, 0 bytes) — tunnel healthy but public DNS path broken. Workers: nostlink 200, kgrelay 200, ecc 401 (auth expected), resume-card-mcp 404 at root (MCP path expected), open-source-review 502.

## Working public door 21:33 EST — iadooh.duckdns.org
HQ table + independent curl verify:
- https://dashboard.iadooh.duckdns.org → 302 /dashboard/ → HelixMain Owner Dashboard (3102, OMO)
- https://sid.iadooh.duckdns.org → 200 SID Template Library (3103)
- https://mesh.iadooh.duckdns.org → 200 Meshenger P2P Voice & Video (3104)
- https://iadooh.duckdns.org → 302 dashboard
Caddy active, DuckDNS timer/update success on Contabo. Broken door remains omokoda/helixmain DuckDNS names. Owner 21:33 EST: get everything up and running properly, don't stop until all up.

## Answer first: why builds aren't all up
- **Hostinger VPS canceled 2026-12-16** (non-payment, per memory). Old HelixMain landing/directory/dashboard/demos lived there.
- **DuckDNS names still point at dead host**: `helixmain.duckdns.org` and `omokoda.duckdns.org` = connection closed/no response tonight. That breaks HelixMain site, directory, and agent-voice caller (`caller_base=https://omokoda.duckdns.org/caller/` in `helixmain/site/hugo.toml`).
- **Hugo site exists locally, not deployed**: `~/workspace/helixmain/site/` source + `public/` built output (index, /directory/, /for-business/, /b/dna_51aeb3da/). baseURL `https://helixmain.com/` — domain not owned/parked, no spend. Old draft pricing in Hugo ($149/$549/$1,100) ≠ approved NostLink $299/$500/$1,500 — do not publish as-is.
- **Contabo HQ/Cue is up but saturated**: OpenBot HQ + Cue (Bino+repo stewards) on same 8GB box, RAM 90-97%, queues/tools>512. That's ops/coding cockpit, not a public dashboard.
- **Landing artifact internal**: `nostlink-landing-page` v1, public_link null — owner Share/publish step.
- Fix path (no-spend, needs owner word to publish): deploy Hugo/QR-door static to Cloudflare Workers/Pages free (already proven Worker), repoint DuckDNS or retire it, update caller_base to Worker, refresh pricing/branding to NostLink first. Dashboard = OpenBot HQ until a client dashboard is built/deployed.

## UP (HTTP 200 tonight)
| What | URL | Access |
|---|---|---|
| NostLink QR/public door | https://nostlink.oss-weekly-discovery-20261004.workers.dev | Public. Pricing/contact/socials. Current door to share. |
| OpenBot (HQ ops + Cue coding) | https://openbot.run/app | Sign-in, company/owner account. HQ=OpenBot ops, Cue=Bino coding. RAM saturated. |
| X / IG / YT / Threads / FB / TikTok | https://x.com/nostlink · https://www.instagram.com/nostlink/ · https://www.youtube.com/@nostlink · https://www.threads.com/@nostlink · https://www.facebook.com/nostlink · https://www.tiktok.com/@nostlink | Public profiles live. FB cover blank (owner takeover upload), LinkedIn not claimed. |
| AI Studio Jingle Generator | https://aistudio.google.com/apps/06cb5ede-d732-4f06-b6ee-d302dcdb318a | Private, sign-in company Gmail. Redirects to Google sign-in unauthenticated — expected. |
| Buffer queue | https://publish.buffer.com/schedule | Sign-in company Gmail. Queue 30, Day13 drafts slot limit. |

## DOWN / NOT PUBLIC
| What | URL | Why |
|---|---|---|
| HelixMain site/directory/dashboard | https://helixmain.duckdns.org | Dead host (Hostinger canceled). Local Hugo in ~/workspace/helixmain/site/public/ |
| OmoKoda / agent-voice caller | https://omokoda.duckdns.org (+/caller/) | Dead host; OmoKoda OpenBot offline. Caller code local ~/workspace/agent-voice/caller/ |
| HelixMain domain | https://helixmain.com/ | Not owned (Hugo baseURL only) |
| NostLink domain | nostlink.com / .ai | Not owned, parked/no spend (~$11/yr when approved) |
| Landing page artifact | nostlink-landing-page | Internal only, public_link null, owner publish |
| LinkedIn / GitHub org | linkedin.com/company/nostlink · github.com/nostlink | LinkedIn connections blocker; GitHub name appeared free, signup blocked |

## Repos (GitHub 200 tonight, cryptonomicsed-byte)
helixmain (platform/directory) · card-protocol (CARD standard) · sid (identity) · helix-agent (runtime) · agent-voice (QR/WebRTC caller) · mesh-voice (Meshenger voice endpoint) · Agent-Mesh (Nostr discovery) · agent-phone · minipae
- Local clones: ~/workspace/{helixmain,mesh-voice,agent-voice,agent-phone,card-protocol,minipae,meshenger-android,mesh-bot}
- meshenger-android = upstream meshenger-app (not ours); mesh-voice = our Meshenger-compatible bot endpoint, deploy target grokbot-box per DEPLOY.md — not verified live tonight (no public URL; QR/contact based, check contact online in Meshenger app).
- Cue/Contabo: 32 repos /opt/helixmain/repos per Bino 2026-12-22, 13 dirty trees, live OMO only product work; tests mostly pass, identity/brand fixes in progress. No push without HEAD reconcile.

## How owner accesses each thing today
1. Public NostLink: Worker URL above / QR card in brand-kit.
2. Ops dashboard: openbot.run/app → OpenBot (HQ) for NostLink ops; Cue OpenBot → Bino for coding/repos.
3. Socials: @nostlink links above; Buffer for queue.
4. HelixMain directory/dashboard: **no live access** until redeploy (Cloudflare free) + pricing/branding refresh + owner publish word.
5. Meshenger: Meshenger app contact (Grok Bot/mesh-voice QR) — verify online; no web dashboard.
