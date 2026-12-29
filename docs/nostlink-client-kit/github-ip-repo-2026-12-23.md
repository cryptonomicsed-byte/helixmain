# GitHub IP repo inspection — cryptonomicsed-byte — 2026-12-23

Read-only via GitHub connector. Account has 171 public repos in search index.

## Exact match

### cryptonomicsed-byte/ip-layer
- URL: https://github.com/cryptonomicsed-byte/ip-layer
- Description: "Ọmọ Kọ́dà IP Layer — portable Nostr-based IP identity, provenance, and licensing layer"
- Language: Rust
- Updated: 2026-09-23T14:53:17Z
- Latest commit: c5a9b5c4ee706a40fdb5f4c3de5627652b9194f3 — "feat: kind-1901 CreationReceipt + kind-1902 Attestation publishers (E-37)"
- License: **none** — no LICENSE file in repo root (all-rights-reserved by default; needs decision, recommend MIT for protocol schemas per delegated licensing strategy)
- No Cargo.toml in root — Rust sources present but not a standalone cargo crate as-is

### README summary
Portable IP identity/provenance layer on Nostr. Every agent born with one; usable by any framework or human creator. Coordinated optionally by a Wyoming DAO LLC legal wrapper — DAO does not take ownership of creators' content.

Status per README: schema-draft stage, verified; implementation not started (note: later commits added publisher/relay Rust, so README lags code).

Four core event schemas:
- IP Root genesis — kind 31900
- Creation Receipt — kind 1901, unified with OSOVM RECEIPT opcode via `osovm_op`, license via NIP-32 `l`/`L` tags, `twin` tag extension
- Attestation — kind 1902, vouch/challenge/confirm
- Twin Binding — kind 1903, 1:1 digital-twin ownership

v1 in scope: IP Root at birth, Creation Receipts, license declaration, public provenance on Nostr, NIP-57 zap payment hooks, basic attestation, optional Wyoming DAO binding.
Out: streaming platform, automated royalty accounting, automated legal enforcement, taking ownership of user content, algorithmic discovery.

Build order status: schemas done, verification pass done, Twin Binding done; next was Omo-Koda2 birth-flow hook (not started), then Creation Receipt emission, shared Nostr publish library, Wyoming DAO binding.

Open questions: authorization rule for pubkeys emitting receipts under an IP Root; challenge attestation protocol effect; attestation weight policy; twin count/fidelity checks. Kind numbers provisional pending NIP submission, no collision found.

### Structure
- README.md (2,925 B)
- docs/nip-gc-assessment.md (5,100 B) — NIP-GC evaluated and shelved
- docs/verification-pass-1.md (4,738 B)
- schemas/ip_root.md (2,853 B)
- schemas/creation_receipt.md (5,938 B)
- schemas/attestation.md (3,248 B)
- schemas/twin_binding.md (4,461 B)
- src/publisher/sovereign_publisher.rs (18,851 B) — publish_creation_receipt(), publish_attestation(), reads AGENT_NSEC env
- src/relay/sovereign_relay.rs (8,732 B)

## Other IP-adjacent repos found
- cryptonomicsed-byte/okf-security-pipeline — Python, updated 2026-11-15 — security pipeline with Bitcoin-rooted provenance clock, merkle receipt chain, Nostr anchoring, OpenTimestamps. Provenance machinery, not IP-specific.
- cryptonomicsed-byte/sid — TypeScript, updated 2026-11-12 — SID agent birth-certificate standard (sid/0.1), derived from card-protocol.
- sid-saas, sid-memory-adapters, sid-asset-gateway, sid-render-adapters — TypeScript/Python, updated 2026-12-13.
- Searches for patent/trademark/copyright/intellectual-property in repo metadata: 0 results. Only ip-layer matches "IP" in name.

## Relevance to agent IP provenance
Direct hit. This repo already designs exactly the layer discussed 2026-12-23:
- Agent born with IP Root (kind 31900) = SID/npub identity anchor
- Creation Receipt (kind 1901) = signed provenance record per creation, with license labels
- Attestation (kind 1902) = vouch/challenge/confirm — fits human conception attestation
- Optional Wyoming DAO LLC wrapper that coordinates without taking ownership — matches "agent prepares on behalf of natural person/LLC" model
- Publisher code exists (sovereign_publisher.rs) for receipts + attestations

Gaps vs patent/trademark filing spec: no human e-signature/assignment flow, no USPTO packet generation, no private/hash-only anchoring mode documented (public provenance is v1 scope — conflicts with patent secrecy), no LICENSE file, README stale vs code, no Cargo crate packaging.

Recommendation: adopt ip-layer as the provenance substrate; add hash-only private receipt mode, human attestation + e-sign assignment events, and MIT license for schemas. Do not create a new IP repo.
