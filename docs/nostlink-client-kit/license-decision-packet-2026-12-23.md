# NostLink license decision packet — 2026-12-23

Prepared from `repo-deploy-audit-local-2026-12-23.md` plus read-only
inspection of local README/LICENSE files. **Nothing was modified, committed,
pushed, deployed, or published.** Local clones are stale vs Cue/Contabo, so
re-verify each repo's current LICENSE/README on Cue before applying any
change. This is a business-posture packet, not legal advice; have counsel
review before client contracts rely on it.

## Governing principle: open protocol, proprietary company

NostLink's model splits cleanly into two layers, and the licenses should too:

- **Open layer (adoption wins):** the CARD protocol and the door/adapter
  surfaces anybody's agent must be able to read or call — card-protocol,
  mesh-voice, minipae. MIT. NostLink is custodian of the standard, not its
  gatekeeper. This is what makes "anybody's agent can read the card" true.
- **Company layer (IP protected):** the extraction/compiler pipeline, the
  sovereign voice stack, and the identity/signaling core — helixmain,
  agent-voice, agent-phone. Proprietary (All Rights Reserved), delivered to
  clients under a service/deployment license.
- **Client-owns is about data, not source:** the client owns their card,
  SID, data, accounts, instance, and exports outright, and gets a perpetual
  right to run the software deployed for them. They do not get ownership of
  NostLink's source IP. Portability promises stay intact without giving away
  the company.
- **Trademark is separate:** no MIT grant licenses the NostLink name, logo,
  or brand. Keep that explicit in every open repo.

## Summary — one recommended choice per repo

| Repo | Current state (local) | **Recommended license** | Owner decision |
|---|---|---|---|
| card-protocol | MIT committed, "The standard wins by adoption" | **Keep MIT** (code + spec) | Yes / No |
| mesh-voice | Untracked MIT, uncommitted | **MIT** — commit the existing file | Yes / No |
| minipae | No LICENSE; public GitHub origin | **MIT** — add LICENSE | Yes / No |
| helixmain | Untracked MIT, uncommitted | **Proprietary** — do not commit MIT | Yes / No |
| agent-voice | **CONFLICT:** untracked MIT vs README "Private — HelixMain IP" | **Proprietary** — README wins, MIT file must not ship | Yes / No |
| agent-phone | No LICENSE; public GitHub origin | **Proprietary core + MIT client adapters** | Yes / No |

---

## Per-repo detail

### 1. card-protocol — KEEP MIT

- **Evidence:** `LICENSE` committed (MIT, © 2026 card-protocol contributors);
  README: "This repo holds the protocol, not any company's implementation of
  it… MIT. The standard wins by adoption."
- **Why:** This is the open CARD standard that lives outside NostLink by
  design. MIT maximizes adoption by other builders and customers' agents,
  which is the moat (custodianship + conformance), not exclusivity.
- **Watch-outs:** (a) The `business-card/0.1` spec also sits in helixmain's
  `agent-os/contracts/` — card-protocol must be the single spec of record so
  the MIT grant is unambiguous. (b) Add a trademark notice: MIT covers code
  and spec text, not the CARD/NostLink names or marks. (c) Adopt DCO or a
  lightweight CLA before accepting outside contributions, so the project can
  relicense or dual-license later if ever needed.
- **Owner yes/no:** Keep card-protocol MIT as-is? **Yes / No**

### 2. mesh-voice — MIT (commit the existing file)

- **Evidence:** Untracked MIT `LICENSE` (© 2026 Justin Albino), uncommitted;
  README describes a Meshenger-compatible bot endpoint (QR → call → agent).
- **Why:** This is a door/adapter, not the moat. An open endpoint grows the
  surface customers can reach NostLink agents through. The value is the
  CARD-grounded agent behind it, which stays proprietary.
- **Watch-outs:** Confirm no GPL-3.0 code from meshenger-android was copied
  into this repo (protocol compatibility alone is fine; copied code would
  force GPL). Audit before committing the MIT file.
- **Owner yes/no:** License mesh-voice MIT and commit the LICENSE? **Yes / No**

### 3. minipae — MIT (add LICENSE)

- **Evidence:** No LICENSE file; origin is public GitHub
  (`cryptonomicsed-byte/minipae`). README: portable agent memory over Nostr
  (NIP-AE), "no vendor store, no framework lock-in."
- **Why:** It is a protocol reference implementation in the Nostr ecosystem;
  its entire pitch is portability. MIT matches that pitch and the open layer.
  Right now, public-with-no-license means all-rights-reserved by default —
  the worst of both worlds: visible code nobody may legally reuse.
- **Watch-outs:** The hosted/bridge integrations on top of the library can
  stay proprietary services even with the library MIT. Decide the boundary
  (core `minipae.py` vs `docker/`/bridge adapters) when adding the file; the
  recommendation is MIT for the whole repo for simplicity unless a specific
  integration is meant to be company IP.
- **Owner yes/no:** Add MIT LICENSE to minipae? **Yes / No**

### 4. helixmain — PROPRIETARY (do not commit the MIT file)

- **Evidence:** Untracked MIT `LICENSE`, uncommitted. README: the company
  product loop — dna-foundry extraction → CARD compiler → spawn
  card-grounded specialist agents → role packs. Contains `agent-os/`
  contracts and the Hugo `site/`.
- **Why:** This is the NostLink company implementation: extraction pipeline,
  compiler, role packs. MIT here would let any competitor legally take the
  whole engine. Client-owns does not require it — clients own their card,
  SID, data, and instance, and receive a deployment/use license for the
  software running their instance.
- **Watch-outs:** (a) The `business-card/0.1` spec copy in
  `agent-os/contracts/` should reference card-protocol (MIT) rather than
  re-host the standard inside a proprietary repo. (b) If an open-core
  marketing move is wanted later, Apache-2.0 on the compiler alone is the
  candidate — that is a later, deliberate decision, not today's default.
  (c) The untracked MIT file should be removed from the working tree once
  proprietary is confirmed, so it can never be committed by accident.
- **Owner yes/no:** helixmain proprietary, MIT file discarded? **Yes / No**

### 5. agent-voice — PROPRIETARY ⚠️ CONFLICT TO RESOLVE

- **Evidence — direct conflict:** untracked MIT `LICENSE` in the working
  tree vs README §License: **"Private — HelixMain IP."** Both cannot be
  true. The MIT file is uncommitted and the repo has no remote, so nothing
  has been granted yet — but one accidental commit/push would MIT-license
  the sovereign voice stack.
- **Why proprietary:** This is core company IP — the browser caller, Nostr
  gift-wrapped signaling, WebRTC media endpoint, CARD-grounded voice
  pipeline. It is the phone door NostLink sells. The README's "Private"
  posture is the correct one; the MIT file is the error.
- **Watch-outs:** (a) Resolve before any remote is added or push happens.
  (b) The static caller assets customers' browsers load still need terms of
  use at the service layer; proprietary source does not block that.
  (c) Update "HelixMain IP" wording to NostLink when the license notice is
  written.
- **Owner yes/no:** agent-voice proprietary, MIT file discarded, README
  stands? **Yes / No**

### 6. agent-phone — PROPRIETARY CORE + MIT CLIENT ADAPTERS

- **Evidence:** No LICENSE file; origin is public GitHub
  (`cryptonomicsed-byte/agent-phone`). README's "open-source split" note
  describes **agentphone.ai** (a third-party SaaS), not this repo — this
  repo's own posture is currently unstated, which on a public repo defaults
  to all-rights-reserved with maximum confusion.
- **Why split:** Identity + signaling is SID-adjacent core IP (the number,
  the ringing, agent identity binding) — proprietary. Client adapters/SDKs
  that other builders use to reach NostLink agents should be MIT, mirroring
  the open-door logic of mesh-voice and the agentphone.ai adapter pattern
  the README already endorses.
- **Watch-outs:** (a) Until the split is executed, add an explicit
  proprietary notice so the public repo's status is unambiguous.
  (b) The README flags an exposed agentphone.ai account key — rotate it
  (separate from licensing, still open). (c) Decide whether the repo stays
  public at all once proprietary; public-proprietary is legal but invites
  misuse and support burden.
- **Owner yes/no:** agent-phone proprietary core with MIT adapters when
  split? **Yes / No**

---

## Cross-cutting rules to adopt with these choices

1. **SID follows agent-phone/agent-voice:** proprietary identity layer;
   clients own their SID instance/data and can export it, NostLink owns the
   SID engine. (No local SID clone; apply when its repos are in hand.)
2. **Client contract language:** "Client owns card, SID, data, accounts, and
   exports. NostLink grants a perpetual, non-exclusive license to run the
   deployed instance software for client's business. NostLink retains all
   IP in its platform, pipelines, and agent stack." This keeps the
   no-lock-in promise honest without source transfer.
3. **Open repos get:** MIT LICENSE committed, trademark notice, DCO/CLA
   before outside contributions, copyright holder named consistently.
4. **Proprietary repos get:** explicit "© 2026 NostLink. All Rights
   Reserved." notice; no stray MIT files in working trees.
5. **Order of operations after owner yes:** verify current state on
   Cue/Contabo (local is stale) → prepare license patches → reconcile remote
   HEAD → commit/push only on owner word. Nothing in this packet authorizes
   any of that by itself.

## Owner decisions needed (one yes/no each)

1. card-protocol: keep MIT? 
2. mesh-voice: MIT, commit LICENSE (after GPL-copy check)?
3. minipae: add MIT LICENSE?
4. helixmain: proprietary, discard untracked MIT?
5. agent-voice: proprietary, discard untracked MIT, README stands?
6. agent-phone: proprietary core + MIT adapters?
