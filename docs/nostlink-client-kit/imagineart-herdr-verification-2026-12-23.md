# ImagineArt and Herdr verification — 2026-12-23

Scope: official ImagineArt/Herdr sites, docs, terms, privacy policy, and official GitHub repository only. No install, signup, purchase, publishing, or contact.

## Verdicts

- **ImagineArt: CONDITIONAL GO as an optional paid media lane; NO-GO as a core/client-confidential stack dependency today.** Paid output may be used commercially, but Free/Basic generations are not private, prompts/reference files go to third-party model providers, account sharing is prohibited, and agency/resale/client-account terms were not verified. For client work, use a client-owned paid account at Ultimate or above, or verify API/agency terms in writing before NostLink resells or operates it across clients.
- **Herdr TUI: GO for a pinned, no-plugin Cue pilot; NO-GO for HQ/client instances until piloted.** Apache-2.0, one Rust binary, local socket/CLI, persistent panes and blocked/working/idle state fit Cue. Main risks are unsandboxed plugins, powerful local socket control, remote-manifest/update network checks, and unverified TUI telemetry/privacy documentation.

## ImagineArt

### What it is

AI image/video/audio/model-training/API platform. Official terms describe image generation, video creation, audio tools, model training, and API access. Privacy policy also documents an MCP connector for connected assistants.

### Pricing/free tier — verified

Official subscription documentation, updated 2026-12-10:

| Plan | Monthly | Yearly effective | Allowance | Key limits |
|---|---:|---:|---:|---|
| Free | $0 | $0 | 1 credit/day | Select image models; no premium models; no video; not private |
| Basic | $13 | $9/mo, $108/yr | 30 credits/mo | Video 3–6s up to 768p; not private; no Ad/Fashion/Film Studios |
| Ultimate | $50 | $34/mo, $410/yr | 160 credits/mo | Private generations; studios; 10 unlimited select models; video up to 4K; 6 collaborators |
| Creator | $120 | $83/mo, $1,000/yr | 450 credits/mo | Private; 20 unlimited models; 20 collaborators |
| Creator 1,000 | $250 | $175/mo, $2,100/yr | 1,000 credits/mo | Higher volume |
| Teams | $60/seat/mo | Not stated in table | 160 credits/seat/mo pooled | 2–5 seats; studios; usage tracking |
| Scale | $200/seat/mo | Not stated in table | 1,000 credits/seat/mo pooled | 5–15 seats; SSO/spend controls |
| Enterprise | Custom | Custom | Custom | SSO/SAML, SOC 2, DPA, privacy controls, SLA/support |

Credits refresh monthly and unused credits expire; they do not roll over. Official page warns local-currency/promotional pricing can differ and final subscription-page price controls.

API is pay-as-you-go with no subscription/seats/minimum stated. Examples on official API pricing page: ImagineArt 2.0 $0.045/image, 2.0 Edit $0.075/image, Z-Image Turbo $0.015/image, Frame 1.0 $0.035/sec, Video Upscale $0.012/sec, Seedance 2.5 Flash from $0.057/sec at 480p. Prices/model availability can change.

### Commercial/license terms — verified

- Free/trial outputs may be limited to non-commercial personal use unless explicitly permitted.
- Paid subscribers/proper commercial licensees may use outputs commercially in business projects, products, and monetized content.
- User remains solely responsible for input rights/consents and output use; ImagineArt does not warrant outputs are safe/non-infringing.
- ImagineArt claims ownership of platform/generated content except outputs licensed to the user.
- User grants ImagineArt a perpetual, irrevocable, worldwide, royalty-free, fully sublicensable license to host/use/reproduce/modify/adapt/publicly perform/display content to operate/provide and improve/promote/enhance the service, subject to account settings.
- Terms say personal content is not used for AI model training without consent by default; MCP privacy section says prompts/uploads/generated content are not used to train/improve any AI model.
- One account per user; account sharing prohibited. Service license is personal/internal business, non-transferable and non-sublicensable.
- Resale, white-label, agency operation for multiple clients, and whether one NostLink account may generate deliverables for many clients were **not verified** in the official pages reviewed. Do not assume allowed.

### Privacy/security — verified

- Collects account/contact, subscription/usage, prompts/uploads/outputs, IP/device/browser/logs, cookies/analytics, communications.
- Stripe processes payments; ImagineArt says it does not store full card details.
- Prompts/inputs are sent to third-party model providers. Privacy policy examples include Stability AI/OpenAI generally; MCP section names Seedance, Veo, Kling, LTX, Wan for video and nano-banana/GPT Image for images.
- Policy explicitly warns not to include personal/sensitive information in prompts/uploads because third-party models process them.
- Free and Basic generations are not private. Ultimate/Creator private generations are documented. Teams/Scale private-generation status was not verified from the feature table reviewed.
- Creations/reference uploads remain until deleted; request/usage records retained for billing/accounting/security/legal needs.
- Generated/uploaded files are served from unique random CDN URLs; anyone with the link can open without sign-in. Treat links as private.
- Security language is generic industry-standard measures; no absolute-security guarantee. SOC 2/DPA/SSO are Enterprise features, not verified for standard plans.
- Company named in privacy policy: Vyro Turkey Teknoloji Limited Sirketi, Istanbul, Turkey.

### Install/access requirements

No local install verified. Browser account for subscription product; API key/balance for API; MCP connector requires ImagineArt sign-in and revocable token. Exact browser/system requirements and API rate limits were not verified in this pass.

### NostLink fit/risk

Fit: optional client-funded image/video/avatar generation, especially API/MCP automation and multi-model access. Ultimate is the first clearly private individual tier. Basic is cheap but public-generation risk makes it unsuitable for unreleased client assets. Free is unsuitable for client/commercial work.

Risk: another aggregator overlapping Gemini/Higgsfield/HeyGen/CapCut; credits expire; model/provider terms can change; broad content license; third-party processing; public Basic; account-sharing ban; unclear multi-client agency/resale rights; no standard-plan DPA/SOC 2 verified.

Recommendation: **do not add to locked stack yet.** If tested, client-owned Ultimate/API account, non-sensitive assets first, owner media review, download/archive outputs and prompts, delete workspace copies when appropriate, and get written agency/API commercial terms before multi-client use.

## Herdr / herdr

### What it is

Official `herdrdev/herdr` repository describes Herdr TUI as “the runtime your coding agents live on”: a Rust terminal multiplexer/workspace manager that owns real terminal panes for coding agents such as Claude Code, Codex, Cursor, OpenCode, and Grok. It provides persistent background sessions, detach/reattach, SSH machines, working/blocked/idle state, CLI, local socket API, integrations, and plugins. It does not replace the agents or model providers.

Naming caution: Herdr also has desktop app/herdr-core surfaces. This verdict is for the terminal TUI in `herdrdev/herdr`, not automatically for the desktop app.

### Pricing/free tier/license — verified

- Repository is public and licensed Apache License 2.0.
- No paid TUI tier/account requirement was found in official repo/docs reviewed.
- README lists enterprise/partnership contact, but no enterprise pricing/terms verified.
- Apache-2.0 permits commercial use/modification/distribution subject to license notice/conditions; it is not a hosted-service restriction like AGPL/source-available terms. Older AGPL references found in search results were not treated as current because official repo/README now state Apache-2.0.

### Install requirements — verified

Stable binaries for Linux, macOS, Windows x86_64; Linux x86_64/aarch64 and macOS Intel/Apple silicon assets documented. Windows ARM64 uses x86_64 emulation.

Official install paths include direct installer script, Homebrew, mise, Nix flake, manual GitHub release binary, or build from source with Cargo. For Cue, prefer a pinned manual release binary or package-manager install over piping a remote script into shell. Verify checksum/signature if the release provides it; checksum availability for TUI releases was not verified in this pass.

Agents/providers remain separate installs/accounts/keys. SSH remote use relies on existing SSH configuration/keys; CLI docs say Herdr does not store SSH passwords/private keys/credentials.

### Privacy/security — verified and unverified

Verified:

- CLI/socket API is local: Unix domain socket on Unix, named pipe on Windows.
- Socket/CLI can create/close workspaces/tabs/panes, read pane output, send text/keys/input, prompt/wait/attach agents, install integrations, reload config, and stop server. Any local process/user able to access the socket must be treated as able to control agent terminals.
- Plugins are ordinary executable code, run as the user, inherit environment, can call full Herdr CLI, and are **not reviewed or sandboxed** by Herdr. Install preview and pinning are available; only trusted/pinned plugins should ever be considered.
- Herdr checks for new releases and notifies in app. Direct installs can update through Herdr.
- Agent detection manifests can be remotely updated from herdr.dev and applied automatically; docs say `[update] manifest_check = false` disables background remote manifest checks.
- Saved SSH machine profiles store label, SSH target, session, enabled state; docs say no SSH passwords/private keys/credentials stored.

Unverified:

- A TUI-specific privacy policy/telemetry statement was not verified. Desktop app/herdr-core security page describes local operation, update endpoints, and optional anonymous telemetry for that app/core surface; do not transfer those claims to TUI without confirmation.
- Exact local state paths/retention/encryption for TUI, socket filesystem permissions, release checksum/signing process, and vulnerability-disclosure/SLA terms were not verified.
- Whether Cue/OpenBot hosted environment permits a persistent background terminal server and socket access is an operational test, not established by docs.

### NostLink/Cue fit/risk

Fit: strong for Cue coding operations—persistent repo-agent panes, blocked-state visibility, SSH reattach, CLI/socket automation, worktrees, and agent-to-agent prompting/waiting. It complements OpenBot; it does not fix HQ RAM, provider limits, tools>512 seats, or OpenBot session/Publish failures.

Risk: another control plane/process layer; socket becomes a high-privilege local control surface; plugins are unsandboxed; remote manifest/update checks create network/supply-chain surface; agent state detection can be wrong; preview builds can regress.

Recommendation: **GO for Cue-only pilot** on stable pinned version, dedicated user/workspace, no plugins, manifest checks disabled if compatible, update checks controlled, socket permissions inspected, one repo/agent first, then Bino/steward panes only after detach/reattach/blocked-state proof. **NO-GO** for HQ 8GB or client instances until Cue pilot proves resource use, recovery, and security boundaries.

## Sources

ImagineArt:

- https://docs.imagine.art/account/subscription-plans
- https://www.imagine.art/terms-and-conditions
- https://docs.imagine.art/policies/privacy-policy
- https://platform.imagine.art/pricing
- https://www.imagine.art/api

Herdr:

- https://github.com/herdrdev/herdr
- https://herdr.dev/tui/docs/preview/install/
- https://herdr.dev/tui/docs/plugins/
- https://herdr.dev/tui/docs/cli-reference/
- https://herdr.dev/tui/docs/0.8.2/socket-api/
- https://herdr.dev/tui/docs/0.8.2/agents/
- https://herdr.dev/security/ (desktop app/herdr-core only; not used as TUI privacy proof)
