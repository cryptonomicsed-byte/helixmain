# Connect all agents in one spot — OSS orchestration sweep (2026-12-22 evening ET)

Goal: Muse + GrokBot + OpenBot (HQ ops + Cue coding) + Rakazo + Hermes + Manus/Q + any framework, talking/delegating in one place. Verified GitHub API 2026-12-22 ~19:39 ET (stars/license/pushed). No install/signup/spend.

## Verdict
No single OSS product connects closed hosted agents (Muse, GrokBot, Manus) natively — they have no public A2A server. The working pattern is a **protocol hub you own**:
- **A2A** agent↔agent delegation (Agent Cards, tasks) — the sideways wire.
- **MCP** agent↔tools — expose each agent *as a tool* (`ask_hermes`, `ask_manus`, `ask_openbot`) so any MCP client can call it.
- **AG-UI** agent↔user app — one cockpit UI streaming all of them.
- **ACP** (Agent Client Protocol, Zed) editor/cockpit↔coding agents over stdio — how OpenBot already carries Hermes/providers.
- Adapters per closed agent: API/webhook/MCP wrapper where available; browser/voice handoff where not (Muse, GrokBot today).

Recommended hub: **OpenBot HQ as cockpit (already running) + A2A/MCP adapter layer on Contabo VPS**, Cue = coding instance (Bino orchestrator, repo stewards), Hermes = engine via ACP, Rakazo/OpenClaw as additional seats, Manus via API/MCP, Muse/GrokBot via owner-mediated handoff until they expose A2A/API. Do NOT add another heavy platform on 8GB HQ (RAM 90-95%).

## Protocols (the connective tissue)
| Repo | Stars | License | Pushed | Role |
|---|---:|---|---|---|
| a2aproject/A2A | 27,051 | Apache-2.0 | 2026-12-16 | Agent↔agent: Agent Cards, task delegation, streaming. Linux Foundation/AAIF, spec v1.0 |
| modelcontextprotocol/modelcontextprotocol | 9,988 | MIT→Apache-2.0 transition | 2026-12-22 | Agent↔tools/data |
| ag-ui-protocol/ag-ui | 23,771 | MIT | 2026-12-22 | Agent↔user app event stream; CopilotKit/OpenBot client |
| zed-industries/agent-client-protocol | 4,934 | Apache-2.0 | 2026-12-22 | Editor/cockpit↔coding agent (JSON-RPC stdio); registry 50+ agents |

## Platforms / frameworks (trending, verified)
| Repo | Stars | License | Pushed | Fit |
|---|---:|---|---|---|
| openclaw/openclaw | 396,626 | MIT | 2026-12-23 | Biggest personal-agent gateway, ~28 chat channels, MCP tools. Seat, not hub replacement |
| NousResearch/hermes-agent | 275,503 | NOASSERTION (check file; reported MIT) | 2026-12-23 | Engine: profiles/memory/cron/MCP, ACP+A2A edge. Already yours |
| mem0ai/mem0 | 70,845 | Apache-2.0 | 2026-12-16 | Shared memory layer across agents |
| crewAIInc/crewAI | 62,148 | MIT | 2026-12-23 | Role crews + Flows, MCP+A2A. Code-first, not cockpit |
| microsoft/autogen | 62,047 | CC-BY-4.0 (docs) | 2026-11-12 | Superseded by Microsoft Agent Framework; skip new |
| langchain-ai/langgraph | 46,663 | MIT | 2026-12-22 | Graph orchestration, checkpoints, HITL; A2A via Agent Server |
| CopilotKit/CopilotKit | 39,380 | MIT | 2026-12-22 | AG-UI frontend stack |
| block/buzz | 38,202 | Apache-2.0 | 2026-12-23 | Hive-mind comms platform (already joined Oct); candidate shared room |
| openai/openai-agents-python | 31,492 | MIT | 2026-12-23 | Handoffs/agents-as-tools, MCP |
| mastra-ai/mastra | 30,341 | NOASSERTION (Apache-2.0 core reported) | 2026-12-23 | TS agents+workflows, MCP+A2A |
| letta-ai/letta | 25,802 | Apache-2.0 | 2026-10-18 | Stateful/memory agents; slower activity |
| temporalio/temporal | 25,217 | MIT | 2026-12-23 | Durable workflow backbone under hub (later, heavy) |
| google/adk-python | 22,797 | Apache-2.0 | 2026-12-22 | A2A-native reference framework |
| pydantic/pydantic-ai | 21,875 | MIT | 2026-12-23 | Typed agents, MCP, A2A via FastA2A |
| CopilotKit/OpenBot | 16,700 | MIT* | 2026-12-23 | Your cockpit. *Conflict: search sources also say PolyForm Noncommercial for the app — verify LICENSE in repo before commercial/client use |
| elie222/rakazo | 12,416 | Apache-2.0 | 2026-12-23 | Persistent teammates, BYO model, MCP/Composio/Pipedream, self-host Postgres. Beta |
| inngest/inngest | 6,149 | NOASSERTION | 2026-12-22 | Event/step workflows |
| microsoft/agent-framework | 457 | MIT | 2026-12-22 | New, both MCP+A2A built in; low stars = young repo, watch |
| agentarea/agentarea | 74 | Apache-2.0 | 2026-12-22 | Agent-org platform, A2A delegation + hosted MCP; too young to bet on, concept reference |

## Per-agent connect path
- **OpenBot HQ + Cue**: already joined both. HQ=ops, Cue=coding (Bino + repo stewards). Cue Contabo access check in flight.
- **Hermes**: ACP provider inside OpenBot + MCP servers; A2A edge reported. Engine seat.
- **Rakazo**: self-host or hosted trial; remote MCP + OpenAPI connectors; wrap as MCP tool / A2A adapter.
- **Manus/Q**: official API (open.manus.ai) + custom MCP connectors both ways; community manus-mcp wrappers exist (verify before use). API key owner step.
- **GrokBot**: no public A2A/API found; tailnet/SSH box + voice handoff today. Adapter = task queue file/API on its box if owner approves.
- **Muse (me)**: no inbound A2A/API for other agents; owner-mediated + shared files/Drive/GitHub as bus today. Muse gadget SDK reference-only (Meta backend).
- **Any framework**: if it speaks MCP or A2A it plugs into hub; else thin adapter (REST/webhook/CLI via ACP).

## Build order (lean, no new heavy platform)
1. Agent registry = CARD.md/SID per agent (identity, skills, endpoints) — already your protocol.
2. MCP hub server on Contabo: `ask_<agent>` tools + shared task board/memory (Mem0 or existing connectors).
3. A2A adapters for Hermes/OpenBot/Rakazo/Manus; AG-UI cockpit = OpenBot.
4. Buzz or Matrix-style room only if chat-style agent↔agent talk is wanted beyond task delegation.
5. Temporal/Inngest only when durable multi-day workflows outgrow cron/queues.

Risks: OpenBot license conflict verify; Hermes/Mastra license NOASSERTION verify files; closed agents remain handoff-bound; HQ RAM — adapters must be light (Python/Go), seats paced 2-3.
