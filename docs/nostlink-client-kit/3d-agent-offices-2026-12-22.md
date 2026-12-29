# 3D / virtual offices for agents — 2026-12-22

GitHub API verified 2026-12-22 ~19:48 ET. No install/signup/spend. Stars = that moment; `updated_at` is repo metadata update, not necessarily last commit.

## Verdict
Yes, real and trending — but mostly **visualization/observability layers**, not the bus that connects closed agents. The office shows agents working; MCP/A2A underneath does the talking. Best fit: keep OpenBot HQ cockpit + Cue coding, add a 3D office as a **view** fed by our A2A/MCP adapter hub (CARD.md/SID registry), not a replacement platform. Don't run heavy 3D + agents on 8GB HQ at 90–95% RAM; browser renders 3D, server should stay light.

## Trending / notable

| Project | Stars | License | Updated | What / external-agent hook |
|---|---:|---|---|---|
| [pixel-agents-hq/pixel-agents](https://github.com/pixel-agents-hq/pixel-agents) | 10,757 | MIT (LICENSE read) | 2026-12-22 | Pixel (2D) office, Claude Code today, Codex/Gemini/Cursor roadmap; hooks/transcripts; Pixel Office MCP in v1.7. Biggest, but single-harness. |
| [ringhyacinth/Star-Office-UI](https://github.com/ringhyacinth/Star-Office-UI) | 7,620 | Code MIT, **art non-commercial only** (repo description) | 2026-12-22 | Pixel office for OpenClaw, guest agents. Art licence blocks client/commercial use as-is. |
| [workadventure/workadventure](https://github.com/workadventure/workadventure) | 6,001 | AGPL-3.0 + Commons Clause reported; no root LICENSE file found via API — verify before client use | 2026-12-22 | Mature 2D human virtual office, proximity video, self-host Docker/K8s, heavy (play+WebRTC/TURN). Humans, not agents; bots would be custom. |
| [iamlukethedev/Claw3D](https://github.com/iamlukethedev/Claw3D) | 2,538 | MIT (LICENSE read) | 2026-12-22 | **True 3D office**, OpenClaw gateway / Hermes WS adapter / direct HTTP `custom` runtime (`/health /state /registry POST /v1/chat/completions`), demo gateway. Best external-runtime seam. Unofficial, single maintainer, 50 open issues. |
| [kevinshen56714/SkyOffice](https://github.com/kevinshen56714/SkyOffice) | 1,324 | MIT | 2026-12-09 metadata; last commit reported 2025-12-20 | 2D human office Phaser/Colyseus/WebRTC. Quiet/stale, no agent hooks. Reference only. |
| [ajsahni/agents-office](https://github.com/ajsahni/agents-office) | 936 | verify LICENSE | 2026-12-22 | Isometric/Three.js headless office, agents do real work, Claude-centric. Worth a look. |
| [JuniorXcoder/hermes-virtual-office](https://github.com/JuniorXcoder/hermes-virtual-office) | 197 | MIT (LICENSE read) | 2026-12-21 | **True 3D + real A2A**: agent cards, direct agent calls, meetings/minutes, Kanban synced to Hermes CLI, Next.js+Three.js. A2A loopback-only. Closest to our Hermes/A2A plan; small/young. |
| [vitormenoli/agent-office-3d](https://github.com/vitormenoli/agent-office-3d) | 141 | MIT (LICENSE read) | 2026-12-22 | 3D isometric Claude Code hook visualizer, walk-in/first-person, local-first, no tokens. Observability only; Codex/Antigravity on roadmap. |
| [rockcat/HATS](https://github.com/rockcat/HATS) | 49 | no root LICENSE found via API — verify | 2026-11-27 | 3D avatar meetings w/ voices, Kanban, MCP tools, agents lend across teams/machines. Concept-rich, small. |
| [atlassian-labs/roving-office](https://github.com/atlassian-labs/roving-office) | 21 | Apache-2.0 (LICENSE read; brand marks excluded) | 2026-12-16 | Soft-3D isometric, Agent Office Protocol + adapters Rovo/Claude Code/Cursor/Codex/OpenClaw, multi-harness one room. Very alpha, tiny stars, but protocol idea is right. |
| [adrianeyre/ai-office](https://github.com/adrianeyre/ai-office) | 20 | verify | 2026-12-22 | 3D, repo=floor, manager+coder/reviewer/QA, account load-balancer. Young. |
| [brstic/orchestrator](https://github.com/brstic/orchestrator) | 7 | Apache-2.0 reported, NOTICE attribution | 2026-12-02 | Walkable 3D, real Claude Code tmux/worktrees, MCP endpoint, agents hand over/review. Tiny, Claude-only. |
| [nanocoai/agentontheboard](https://github.com/nanocoai/agentontheboard) | 6 | Apache-2.0 (LICENSE read), content CC-BY | 2026-12-15 | Live 3D Godot office people+agents, **agents connect over MCP with admin token**, board threads approve/resolve, self-host. v0.1, spec may change. Clean MCP model. |

Also seen: private Agent Office (roanvanderduim.nl, not OSS yet) — first-person 3D, MCP teamwork tools, SSH server-rooms; concept only.

## Fit for OpenBot HQ / Cue
- **Pattern, not platform:** office = AG-UI-style cockpit skin over A2A (agent↔agent) + MCP (`ask_<agent>`, `report_status`) hub. Closed agents (Muse/GrokBot/Manus) still owner/API-mediated; no office fixes that.
- **Shortlist to trial later (owner word, off HQ RAM):** 1) Claw3D — custom HTTP runtime seam maps to our hub, Hermes adapter included; 2) hermes-virtual-office — real A2A + Hermes Kanban, fork patterns; 3) roving-office AOP / agentontheboard MCP-token model for multi-harness presence.
- **Avoid for client/commercial:** Star-Office art licence, WorkAdventure Commons Clause/heavy stack, SkyOffice stale.
- **Our version if built:** TypeScript/Three.js (or React Three Fiber) browser office, Python/Rust light event hub on Contabo, desks = HQ seats + Cue repo stewards (Bino orchestrator), rooms = NostLink/Cue/ecosystem, avatar state from A2A/MCP events, CARD.md/SID as agent card. Sellable demo layer for NostLink clients later; internal first.
