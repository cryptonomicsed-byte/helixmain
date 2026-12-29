# Agent-voice code audit — 2026-12-25

Direct SSH audit as `muse@contabo-nostlink`, repo `/opt/helixmain/repos/agent-voice`. No push, deploy, restart, spending, signup, outreach, publishing, deletion, or secret printing.

## Git / deploy state

- HEAD `02d9277` — Talking Avatar 0.3.2 self-hosted integration.
- Working tree was clean before this audit; now 2 modified files from the instrumentation patch below, uncommitted.
- `git status` says `main...origin/main [ahead 10]`, but `origin` is a local OpenBot mirror path inaccessible to `muse`; `git ls-remote origin` fails permission/path. GitHub sync therefore could not be independently verified from this SSH account. Do not treat ahead-10 as proof GitHub is behind; reconcile through Helixmain Bino/GitHub before any push.
- Production `/opt/helixmain/caller-site/index.html` was byte-identical to repo caller before patch: 85,860 bytes, `cmp` clean.

## Talking Avatar

- Yes: live avatar is Talking Avatar 0.3.2, vendored self-hosted under `caller/vendor/talking-avatar/` (`talking-avatar.bundle.js` 914,646 B, `viseme-model.bin` 1,040,276 B, `female.glb` 821,360 B) with MIT/Rocketbox/three.js notices.
- `caller/index.html` mounts `#avatar3d`, routes remote WebRTC audio once via `routeRemoteAudio(stream)` → `talkingAvatar.attachStream(stream)`, pauses/mutes duplicate `<audio>` only after attach, honest `placeholder-fallback` on WebGL2/asset/attach failure, AI label retained.
- Gap: synthetic proof only. Real-phone scan/mic/lip-sync/background-noise/reconnect still unproven.

## QR / Gemini routing fallback

- QR primary: server-side Gemini Live (`src/agent_voice/gemini_live.py`, model `gemini-3.8-live`) when `AGENT_VOICE_QR_BACKEND=gemini_live`.
- Fallback still present by design: Gemini config/start/transport failure falls to legacy STT → CARD LLM → Piper (`src/agent_voice/pipeline.py` ~881–900). Legacy LLM itself has primary route + optional OpenRouter fallback route + spoken fallback (`pipeline.py` ~769–828). This is caller-side/legacy fallback, not OpenBot seat auto-chain. Removing it would make QR fail silent on Gemini quota/key failure; recommend keep, but log/announce fallback state in health/metrics so a degraded call is visible.
- No Cartesia strings in caller HTML; test pins that.

## CARD grounding / tools / end-call

- `build_voice_system_prompt(card)` in `pipeline.py` compiles CARD prompt with null-price stripping/refusal.
- Gemini tools bounded to confirmed CARD destinations in `src/agent_voice/caller_actions.py`: `navigate_caller` only when targets exist, `end_call` always with optional confirmed route; no invented URL/booking.
- `gemini_live.py` `_handle_tool_call` emits action; `endpoint.py` relays over data channel and schedules `_end_call_by_agent`; caller `handleAgentAction` shows route panel, scrolls `#plans`, end-call routes to webpage panel.
- Gap: booking only if confirmed booking URL in CARD; no live booking executor, HubSpot lead, or specialist MCP relay proven in this repo audit.

## Cartesia SIP lane isolation

- `src/agent_voice/tts.py`: Cartesia key resolved only when lane is `managed|sip|sip_managed|sip-managed|layer3`; unknown lane fails closed to QR with Cartesia disabled. QR lane Piper-first, never Cartesia.
- Tests in `tests/test_streaming_tts.py` cover managed preference, Vault key file, world-readable refusal.
- Live SIP still blocked: docs/README state FreeSWITCH SIP gateway has no agent-voice media bridge yet; managed TTS selector tested, no live SIP runtime proof.

## Real-phone instrumentation gaps + patch made

Before patch:
- `firstAudioAt` was audio-track arrival, displayed as “first audio” — misleading vs audible sound.
- `firstSoundAt` existed in visual loop but was not displayed.
- Reconnect overwrote `connectedAt`, losing initial connect time; no reconnect count/duration.
- Mic-ready and avatar-ready times not recorded; mic settings console-only; no server beacon.

Patch applied in repo working tree, uncommitted, not deployed:
- `caller/index.html`: `initialConnectedAt`, `micReadyAt`, `avatarReadyAt`, `reconnectStartedAt`, `reconnectCount`, `reconnectMsTotal`; stats now show initial connected, first sound (or first audio track), reconnect count/total ms.
- `tests/test_talking_avatar.py`: new static contract test for timing markers.
- Tests: targeted suite 30 passed (`test_talking_avatar`, `test_gemini_live`, `test_caller_actions`, `test_caller_fail_closed`, `test_placeholder_avatar`).
- `test_avatar_delivery.py` could not collect as `muse`: editable-install finder hits permission-denied `/opt/helixmain/repos/sid-render-adapters/...`. That is an environment/ACL issue, not a test failure in agent-voice logic.

Next: Helixmain Bino review/commit/deploy caller patch, then owner real-phone retest reading connected/first-sound/reconnect stats. Add server-side timing beacon only with consent/privacy review; do not log transcript/audio.
