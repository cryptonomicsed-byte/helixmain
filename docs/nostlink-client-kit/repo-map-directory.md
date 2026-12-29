# NostLink Repo Map & Directory Plan — verified 2026-12-22
GitHub connected as cryptonomicsed-byte. All main repos public, reachable.

| Repo | Role | Branch | Updated | Issues |
|---|---|---|---|---|
| helixmain | Company/platform home (NostLink; rename in place later), card generation, /directory | main | 2026-10-26 | 4 |
| card-protocol | Open CARD.md standard (business-card) | main | 2026-10-17 | 6 |
| sid | SID agent birth-certificate standard | main | 2026-11-12 | 3 |
| helix-agent | Agent runtime/liaison (Python) | master | 2026-11-25 | 10 |
| agent-voice | QR/WebRTC card-grounded voice door | main | 2026-11-05 | 1 |
| mesh-voice | Meshenger voice door (stub; description still copy of helixmain — fix) | main | 2026-10-17 | 3 |
| Agent-Mesh | Nostr identity/contact discovery (not registry; main unsafe per prior audit) | main | 2026-10-23 | 6 |

## Connection wiring (target)
card-protocol (format) → helixmain compiler/API/MCP (system of record) → CARD.md per client
sid (agent identity L0+L1) → auto-SID from card + Cartesia config, status cast
helix-agent / OpenBot seats (runtime) read card via MCP; agent-voice + Cartesia = voice doors; QR → landing/chat
/directory in helixmain lists confirmed cards + SIDs; Directory Agent concierge read-only; Agent-Mesh = contact discovery layer
HubSpot = CRM pipeline; Buffer = social; Cloudflare/DuckDNS = interim public door until domain

## Gaps to close (in order)
1. Push HQ card-engine work (authorized; reconcile remote HEAD first — gh-push rewrites SHAs; mirror/remote/gh blockers in HQ).
2. Platform Coder key-order hash decision + missing infra/provider_registry.py test fail.
3. mesh-voice description fix; licenses: only card-protocol MIT known — decide licenses before open launch (owner word).
4. Directory: seed with NostLink client-zero card + SID (cast), then founding clients; spin out only when listing density makes it a destination.
5. Rename helixmain → NostLink in place after handles/domain settled; keep redirects/history.
