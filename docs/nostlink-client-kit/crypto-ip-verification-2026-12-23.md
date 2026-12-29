# Crypto IP verification — 2026-12-23

## Verdict
Likely half-remembered project is **Story Protocol** or **Camp Network**, not Storj (storage). For SID/npub: keep Nostr/SID as identity/provenance, use Story/Camp only as optional licensing registry, Arweave/Irys/Bernstein for timestamp anchoring. None replaces USPTO/human signature.

| Project | Actually does | Chain | Open/API | Fit |
|---|---|---|---|---|
| Story Protocol | IP Asset registry, PIL licensing, royalties, disputes. Mint/register ERC-721 as IP Asset. | Story L1 EVM | Core/periphery GitHub, TS/Python SDK, API | Best programmable licensing layer. Map SID/npub + hash in metadata; owner wallet/LLC holds NFT. |
| Camp Network | Autonomous IP L1, Origin IpNFT, Proof of Provenance, licensing/royalties, AI-agent IP | Camp L1 EVM | Origin SDK/API reported; verify docs/repo licenses before build | Strong AI-IP fit, younger/less proven than Story. |
| Irys | Provenance receipts, millisecond timestamp, permanent data via Arweave bundles | Arweave + multi-token payment | SDK; note old @irys/sdk deprecation/migration to programmable datachain | Excellent hash/receipt anchor; no licensing rights. |
| Arweave | Permanent storage | Arweave | Open, SDKs/GraphQL | Public defensive publication / permanent packet; never secret patent material. |
| AR.IO | Gateway network + ArNS names for Arweave data | AO/Arweave ecosystem | ar-io-node AGPL-3.0, SDK Apache-2.0 | Human-readable permanent proof URL; not IP registry/licensing. |
| Bernstein | Private encrypted IP vault, Bitcoin hash certificate + qualified TSA timestamps | Bitcoin + TSA | Closed SaaS, pricing public; API not verified | Best private pre-patent evidence service; paid, centralized. |
| Origin Protocol | Commerce/Dshop/NFT storefronts, OUSD | Ethereum | Open source commerce | Not IP registration/licensing protocol. Skip. |
| Po.et | Historical publishing attribution/timestamp | Bitcoin/Ethereum legacy | Legacy/inactive | Skip. |
| Binded | Historical image copyright fingerprint on Bitcoin; migrated to Pixsy | Bitcoin legacy | Closed/legacy | Skip for agent IP. |
| Storj | Decentralized storage | Storj network | Open components/SDK | Storage only, not IP verification. |

## Recommended stack
1. SID + npub signs invention/provenance record locally.
2. Hash-only anchor: Bernstein or Bitcoin/OpenTimestamps-style for private patent candidates; Irys/Arweave for public/defensive.
3. Human e-signs conception/assignment/authorization.
4. Optional Story registration after disclosure decision: IP metadata includes SID, npub, provenance hash, human/LLC owner, license terms. Camp as alternate pilot.
5. USPTO human/attorney filing remains legal gate.

## Sources
- Story docs: https://docs.story.foundation/quickstart
- Story register: https://docs.story.foundation/developers/typescript-sdk/register-ip-asset
- Camp report: https://app.blockworks.com/report-pdf/26a5c28b83c82a41524f77d2f9ed7216bbf503c0.pdf?_rsc=ces8fJVMfpMbFBaV
- Irys receipts: https://bundlr-docs.vercel.app/overview/receipts
- AR.IO docs: https://docs.ar.io/build/access/arns
- Bernstein: https://www.bernstein.io/
- Origin Dshop: https://github.com/originprotocol/dshop/blob/HEAD/docs/dshop/dshop.md

No signup/spending/external submission.
