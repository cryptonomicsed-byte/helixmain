# Repo-pattern coverage matrix — 2026-12-25

Answer first: **yes, the live avatar came from Talking Avatar.** Verified in source on Contabo, not from memory: agent-voice commit `02d9277` "caller: self-hosted 3D talking avatar (Talking Avatar 0.3.2) with honest fallback", vendored at `caller/vendor/talking-avatar/` (bundle, viseme model, `female.glb`, MIT `LICENSE` © InterviewFlowAI 2026, `LICENSE-avatars` = Microsoft Rocketbox business female 04, `LICENSE-three`). No CyberVerse, Stork Live, Simli, Nuance, HeyGen, Tavus, Anam, Duix, OpenAvatarChat, LiveKit, mediasoup, Pion, PocketBase, RNNoise, or DeepFilterNet code exists in agent-voice — grep-verified 2026-12-25. Those are reference/commercial options only.

Why the rest isn't covered: the saved lists were a **reference library, never an adoption queue**. Only two items ever got an explicit build word: Talking Avatar (plugged in, live) and the finish-list (QR, CARD templates, directory). Everything else stayed "save/audit" because (1) no owner build word per item, (2) several are GPL/AGPL or license-unverified, (3) commercial ones need signup/spending, (4) the current Python/aiortc + Gemini Live chain works synthetic-proven, so media-core swaps wait for a proven bottleneck. This matrix turns the library into an explicit queue.

Status key: **ADOPTED** = code live in a NostLink repo · **REFERENCE** = patterns only, no code taken · **REJECTED** = decided against · **NEXT** = queued code task · **BLOCKED** = needs owner word/spending/signup/license check.

## 1. WebRTC / media core

| Repo | Pattern worth taking | License | Status | Maps to | Priority |
|---|---|---|---|---|---|
| pion/webrtc (Go) | Server-side WebRTC peer, ICE/TURN, datachannel; Go media gateway if aiortc bottlenecks | MIT | REFERENCE → NEXT when aiortc proven bottleneck | agent-voice media gateway (new Go sidecar) | P2 |
| webrtc-rs (Rust) | Rust media core, perf + sandbox | Apache/MIT | REFERENCE | agent-voice long-term core | P3 |
| versatica/mediasoup | SFU for multi-party rooms (customer + avatar + human) | ISC | REFERENCE → NEXT for group/room feature | agent-voice rooms / mesh-voice | P2 |
| LiveKit (Go) | Realtime SFU + agents framework, SIP bridge, room model | Apache-2.0 | REFERENCE; strongest room/SIP candidate | agent-voice SIP bridge, avatar rooms | P1 |
| janus-gateway | SFU/SIP/video rooms/recording | GPL-3.0 | REJECTED (GPL + ops weight; mediasoup/LiveKit lighter) | — | — |
| webrtc/samples | Official browser patterns: stats, echo test, getUserMedia constraints | BSD | REFERENCE (use in caller fixes) | agent-voice caller/index.html | P1 |
| peers/peerjs, simple-peer | Easy browser P2P | MIT | REFERENCE (caller already works; no need) | caller prototype only | P3 |
| muaz-khan/WebRTC-Experiment | Demos/record/screen | MIT, stale 2022 | REFERENCE only | — | P3 |
| SimpleWebRTC, ScaleDrone demo | Signaling demos | unclear/stale | REJECTED | — | — |
| flutter-webrtc / react-native-webrtc / stasel | Native app WebRTC | MIT | REFERENCE (only if native app) | future mobile app | P3 |
| AlexxIT/WebRTC + go2rtc, mpromonet/webrtc-streamer, MediaMTX, SRS | Camera/RTSP→WebRTC ingestion, recording, MoQ | MIT/Unlicense (ZLMediaKit: check) | REFERENCE → NEXT for property-tour/camera QR | spatial CARD / tour ingestion | P2 |
| node-webrtc | Node native peer | BSD | REFERENCE (heavier than Pion) | — | P3 |
| diafygi/webrtc-ips | IP-leak privacy test | — | REFERENCE (privacy QA) | caller QA | P3 |
| HackWebRTC | Learning/debug | BSD | REFERENCE | — | P3 |
| coturn (already running) | TURN relay | BSD | **ADOPTED** (173.249.19.47:3478) | agent-voice | done |
| aiortc (current) | Python WebRTC peer | BSD | **ADOPTED** (current media core) | agent-voice endpoint.py | done |

## 2. Voice pipeline: VAD / noise / STT / TTS / turn-taking

| Repo/pattern | Pattern | License | Status | Maps to | Priority |
|---|---|---|---|---|---|
| wiseman/py-webrtcvad | Speech/end-of-turn detection | MIT | TRIED + REMOVED: misclassifies resampled Opus; live path uses energy segmenter (pipeline.py comments) | agent-voice pipeline | done/rejected |
| Silero VAD | Neural VAD, better than energy/webrtcvad | MIT | NEXT: evaluate vs energy segmenter on real-phone audio | agent-voice segmenter | P1 |
| RNNoise / DeepFilterNet | Noise suppression for background-noise barge-in | BSD / MIT+Apache (check weights) | NEXT: server-side NS before VAD; current fix is browser constraints + adaptive VAD only | agent-voice inbound audio | P1 |
| garyyu VoiceEngine | AEC+NS+VAD reference | old C++ | REFERENCE | agent-voice | P3 |
| libfvad / cpuimage VAD | Lightweight VAD | BSD | REFERENCE | edge/pet-tag devices | P3 |
| Moonshine STT | Fast local STT | MIT | **ADOPTED** (base-en) | agent-voice | done |
| Piper TTS | Fast local TTS fallback | MIT | **ADOPTED** | agent-voice fallback lane | done |
| Kokoro TTS | Better local TTS | Apache-2.0 | **ADOPTED** (in code; slower) | agent-voice | done |
| VoxCPM2 | Voice cloning TTS | Apache (check) | REFERENCE (heavier, not installed) | premium voice | P3 |
| Gemini Live | QR/WebRTC voice front door | commercial API | **ADOPTED** synthetic-proven; real-phone pending | agent-voice QR lane | done/P0 verify |
| Cartesia (Colby, sonic) | SIP/phone managed agent | commercial | PARTIAL: code + lane tests done, live SIP blocked on endpoint/bridge | agent-voice SIP lane | P1 |
| Pipecat / Daily | Voice-agent framework patterns (turn-taking, interruption) | BSD / commercial | REFERENCE (patterns for barge-in) | agent-voice pipeline | P2 |
| lalanikarim/webrtc-ai-voice-chat | Python LLM speech reference | check | REFERENCE | agent-voice | P3 |
| miuda-ai/active-call | Rust SIP/WebRTC voice agent | unverified | REFERENCE, license audit first | SIP lane | P3 |
| Speech-to-speech / streaming Whisper / WebTransport / MoQ / Nostr signaling | Search terms saved | varies | REFERENCE backlog | agent-voice / mesh-voice | P3 |

## 3. Avatar

| Project | Pattern | License/cost | Status | Maps to | Priority |
|---|---|---|---|---|---|
| **Talking Avatar 0.3.2** | Browser 3D lip-sync from remote audio, no server/key, GLB avatars | MIT (SDK+model+three.js+Rocketbox GLB) | **ADOPTED + LIVE** commit 02d9277, synthetic lip-sync proven, honest placeholder fallback | agent-voice caller #avatar3d | done; P0 real-phone |
| CyberVerse | Self-hosted digital-human platform: WebRTC, persona memory, RAG, tools, video | GPL-3.0; demo characters not commercial | REFERENCE only (GPL blocks product embedding) | architecture reference | P3 |
| Stork Live | Browser-drawn talking avatar, LiveKit/Pipecat/Gemini examples | Apache-2.0 | REFERENCE / backup face layer | caller fallback option | P2 |
| FLOAT / fast-float | GPU avatar generation server, LiveKit/WebRTC | MIT code, model-weight commercial caution | REFERENCE | premium GPU avatar later | P3 |
| Duix-Avatar / Duix-Mobile | Offline/realtime digital human <1.5s claim | unverified | REFERENCE, license audit first | on-device avatar | P3 |
| OpenAvatarChat | Realtime avatar chat framework | Apache-2.0 (verify) | REFERENCE | avatar pipeline patterns | P2 |
| Open-LLM-VTuber, ai-avatar-bot | Live2D/VRM voice interruption, KB dashboard | check | REFERENCE (interruption patterns) | caller | P3 |
| PunithVT / openspline / antitype / AIAvatar / three.ws | Photo clone lip-sync, 5-line face, live clone calls, 3D GLB MCP | MIT/Apache claims | REFERENCE; three.ws MCP pattern interesting | caller / MCP door | P3 |
| avatarify, Deep-Live-Cam | Face swap | AGPL + consent risk | REJECTED for client product | — | — |
| DiceBear / boring-avatars | SVG identity avatars | MIT | REFERENCE → NEXT for directory/SID identicons | directory, SID | P2 |
| Simli | Cheap face layer over own voice (~$0.05/min claimed) | commercial | BLOCKED: signup/spending + verify primary pricing | premium QR tier | P2 |
| Nuance Live (Mira) | Managed video persona, JS SDK, tool calls ($0.10/min claimed; Emma/Nora not API) | commercial preview | BLOCKED: signup/spending/terms | Elite tier | P2 |
| HeyGen LiveAvatar / Tavus / Anam | Premium realtime avatar APIs | commercial, conflicting prices | BLOCKED: verify primary + spending | premium tier options | P3 |

## 4. SEO / agent-readiness

| Repo | Pattern | License | Status | Maps to | Priority |
|---|---|---|---|---|---|
| claude-seo | 30 subskills: technical/E-E-A-T/schema/GEO/local, llms.txt, WebMCP | MIT | REFERENCE → NEXT: run against helixmain.duckdns.org + card pages | landing/card/directory SEO skill | P1 |
| open-seo | TS Semrush/Ahrefs alternative | MIT | REFERENCE | HQ SEO tooling | P2 |
| geo-seo-claude | AI citability (GEO) | check | REFERENCE | client footprint tier | P2 |
| iannuttall/seo | Agent fixes from competitor gaps | Apache | REFERENCE | client footprint tier | P2 |

None adopted yet — this is the $299 Lean "expand digital footprint" gap. First code task: schema.org + llms.txt + agent-readiness on landing/card/directory, using claude-seo patterns.

## 5. CRM / lead capture

| Repo | Pattern | License | Status | Maps to | Priority |
|---|---|---|---|---|---|
| HubSpot (current) | Lead pipeline | commercial | PARTIAL: portal/scope conflict, no test lead yet, credentials blocked finish-all | HQ lead flow | P0 |
| Twenty | Salesforce-alt CRM, AI | check (AGPL core reported) | REFERENCE; self-host CRM fallback if HubSpot stalls | per-client CRM | P2 |
| Comp AI CRM | Agentic-first CRM | MIT claim | REFERENCE, verify | agent-native CRM patterns | P2 |
| Monica | Personal CRM backend for agents | AGPL | REFERENCE (relationship memory patterns) | SID/memory | P3 |
| NocoBase / Krayin / ERPNext / Huly | Business software / Laravel CRM / ERP | varies/GPL/EPL | REFERENCE | client ops | P3 |

## 6. Customer service / helpdesk / handoff

| Repo | Pattern | License | Status | Maps to | Priority |
|---|---|---|---|---|---|
| chattermate | Omnichannel, human handoff, MCP, BYO LLM, lead capture | Apache claim | REFERENCE → strongest pattern source for QR→human handoff | agent-voice handoff + lead | P1 |
| Ailoom | Grounded handoff + CRM | check | REFERENCE (grounding = CARD fit) | handoff | P2 |
| Botpress | AI support agents | MIT core | REFERENCE | support door | P2 |
| Chatwoot | Omnichannel inbox | MIT core | REFERENCE → NEXT candidate for client inbox | client instance inbox | P2 |
| simba | Evals/monitoring for CS agents | Apache claim | REFERENCE → NEXT: eval harness for CARD-only answers | agent-voice QA | P1 |
| openai-cs-agents-demo | CS agent patterns | MIT | REFERENCE | executor patterns | P2 |
| tgo / Bytedesk / frappe-helpdesk | Agent teams RAG / IM+KB+CS / helpdesk | check/AGPL | REFERENCE | — | P3 |
| libredesk / papercups | Single-binary / Elixir live chat | AGPL/MIT | REFERENCE | lightweight chat door | P3 |
| venom (WhatsApp) | WhatsApp automation | Apache | REFERENCE (ToS risk) | WhatsApp door | P3 |

## 7. Backend / data

| Repo | Pattern | License | Status | Maps to | Priority |
|---|---|---|---|---|---|
| PocketBase | Single-binary Go+SQLite: auth, files, REST, SSE realtime, admin | MIT | REFERENCE → NEXT candidate: per-client backend/directory/lead/session store. Not adopted; pre-1.0, single-writer, pin + Litestream backups | client instance backend, directory | P1 |
| Supabase (self-hosted) | Postgres backend | Apache | REFERENCE (heavier than PocketBase) | HQ backend option | P3 |
| minipae (own) | Encrypted versioned agent memory | MIT (own) | ADOPTED as design; namespace wiring pending | SID memory | P1 |

## 8. Skills / sandbox / agent tooling

| Repo | Pattern | License | Status | Maps to | Priority |
|---|---|---|---|---|---|
| agency-agents / anti-slop (hallmark, taste, impeccable) / ui-ux-pro-max | Persona + design skills | varies | **ADOPTED** Helixmain: agency+anti-slop 11/11 seats, UI/UX 9/11, used on avatar UI. NostLink instance unverified | OpenBot seats | done / P1 NostLink |
| Native OpenBot Marketplace skills (42) | distinctive-frontend, interface-critique, a11y-audit, prototype-build, etc. | Marketplace | BLOCKED: 401 login, desktop sign-in needed; 0 installed Helixmain | OpenBot seats | P1 owner sign-in |
| anthropics skills + sandbox-runtime | Skill format + sandboxing | Apache/MIT | REFERENCE | SID skill packaging | P2 |
| google/skills | Skill patterns | Apache | REFERENCE | seats | P3 |
| pydantic/monty | Rust Python sandbox | MIT | REFERENCE → NEXT for safe tool execution | executor sandbox | P2 |
| NVIDIA/NOCA | Isolated computer-use | check | REFERENCE | provisioner agent | P3 |
| earendil pi / stablyai orca / reverse-api-engineer | Agent toolkit / fleet bots / API reverse | check | REFERENCE | HQ tooling | P3 |
| LiteLLM | LLM gateway/routing | MIT | REFERENCE → NEXT candidate for sticky high-TPM routing + fallback policy | provider router | P1 |
| DeepEval / Docling / SGLang-Omni | Evals / doc parsing / serving | Apache/MIT | REFERENCE | CARD extraction QA | P2 |
| Elixir Phoenix/Livebook/Ecto, Rust tooling list | Realtime, notebooks, CLI | varies | REFERENCE backlog | future services | P3 |

## Top 10 next code tasks (in order)

1. **Real-phone QR proof** — scan canonical QR, mic/greeting/noise/reconnect/avatar lip-sync/end-call. Blocks every claim. (agent-voice)
2. **Silero VAD + RNNoise/DeepFilterNet A/B** vs energy segmenter on real-phone audio; fix background-noise barge-in at the source. (agent-voice pipeline)
3. **HubSpot test lead end-to-end** — resolve portal/scope, consent → TEST lead → follow-up draft → rollback. (HQ)
4. **SEO/agent-readiness pass** — schema.org, llms.txt, WebMCP/agent door metadata on landing/card/directory using claude-seo patterns. (landing/card)
5. **LiteLLM-style sticky routing** — kill caller-side auto-chain fallback, high-TPM lane stays stuck. (provider router)
6. **PocketBase pilot** — one per-client backend instance: directory + lead + session store, pinned version, Litestream backup, migration path documented. (client instance)
7. **Handoff pattern build** — chattermate/Ailoom patterns: QR agent → human handoff with transcript + CARD context + lead capture. (agent-voice)
8. **Eval harness** — simba/DeepEval patterns: CARD-only answer tests, null-refusal tests, disallowed-tool negative tests. (agent-voice QA)
9. **LiveKit SIP bridge spike** — replace blocked FreeSWITCH bridge path for Cartesia SIP lane; time-boxed, no spending. (SIP lane)
10. **Directory identicons + submit→approve→list proof** — DiceBear-style SVG for cards without avatar; external submission end-to-end. (directory)

Explicitly not queued: Janus (GPL), Deep-Live-Cam/avatarify (AGPL/consent), CyberVerse embedding (GPL), any commercial avatar signup (Simli/Nuance/HeyGen/Tavus/Anam) until owner word + primary pricing/terms verified.
