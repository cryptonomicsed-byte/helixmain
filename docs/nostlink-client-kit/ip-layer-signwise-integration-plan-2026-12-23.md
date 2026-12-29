# ip-layer + Sign-wise Integration Build Plan

Date: 2026-12-23  
Status: build plan only. No code, filing, signup, spending, publication, or external submission is authorized by this document.

## 1. Objective

Combine existing assets into one agent-native IP system:

- **`cryptonomicsed-byte/ip-layer`** — provenance substrate: IP Root, Creation Receipt, Attestation, Twin Binding on Nostr.
- **`cryptonomicsed-byte/Sign-wise`** — human-facing review/signing front door: upload, AI contract-risk analysis, ContractCreator, SignaturePad, auth, dashboard.
- **SID + npub per agent instance** — cryptographic identity for provenance countersignatures.
- **Natural person** — inventor/author/owner/signatory where law requires a human.
- **Wyoming DAO LLC or plain Wyoming LLC** — optional legal owner/assignee/trademark applicant wrapper.
- **Optional external registries** — Story Protocol/Camp for programmable licensing after disclosure decision; Irys/Arweave/Bernstein/OpenTimestamps-style anchoring for timestamps.

Core rule: agent creates, signs provenance, searches, drafts, prepares packets, tracks deadlines **on behalf of** a natural person or LLC. Agent is never inventor, author, applicant, owner, assignee, member, or government signer.

## 2. Source findings carried into the plan

### ip-layer

- Rust, updated 2026-09-23, latest inspected commit `c5a9b5c`.
- Schemas: IP Root genesis kind `31900`, Creation Receipt kind `1901`, Attestation kind `1902`, Twin Binding kind `1903`.
- Publisher code exists for Creation Receipt and Attestation; relay code exists.
- Gaps: no `LICENSE`, no Cargo crate packaging in root, README lags code, public-provenance v1 scope, no hash-only private mode, no human e-sign/assignment flow, no USPTO packet.

### Sign-wise

- TypeScript/React/Firebase, latest inspected commit `73463a1` dated 2026-04-03.
- Real product: AI contract analysis before signing, not a complete e-signature execution platform.
- Reusable: `SignaturePad.tsx`, `ContractCreator.tsx`, auth, UID-scoped rules, upload pipeline, document lifecycle, AI red-flag analysis, dashboard/history, rate limiting, Stripe webhook verification pattern.
- Gaps: no document-hash binding, ESIGN/UETA consent, identity proofing, audit certificate, tamper-evident seal, multi-party/countersignature workflow, Nostr/SID binding, IP assignment templates, USPTO packet, tests.
- README says MIT but no `LICENSE` file exists.
- Remove or substantiate the “Encrypted Signature Trace Active” claim; inspected code shows no encryption.

### Legal shape

- Patent inventor: natural person only; AI/agent is a tool/preparer.
- Patent assignee/applicant: LLC/DAO LLC possible after written assignment or obligation to assign.
- Trademark applicant/owner: natural person or entity capable of suing/being sued; human officer/member/manager or attorney signs.
- Copyright: claim human-authored material only; separate/disclaim AI-generated material where required.
- Wyoming DAO LLC: at least one member, Wyoming registered agent, public smart-contract identifier, algorithmic-management statement, natural-person control required; dissolution risk if no natural-person control or one year inactivity.
- Plain Wyoming LLC may be simpler unless DAO governance/community ownership is itself wanted.

### Crypto IP registries

- Story Protocol: best programmable IP licensing registry candidate.
- Camp Network: AI-agent IP/provenance candidate, younger/less proven.
- Irys/Arweave: timestamp/permanent public anchor; never secret patent material.
- Bernstein/OpenTimestamps-style: private hash/timestamp evidence.
- None replaces human conception, assignment, e-signature, or USPTO filing.

## 3. Target architecture

```text
Agent instance (Helixmain / Techgnosis / NostLink / client)
  SID + npub in vault/remote signer
        |
        | creates pattern / invention / mark / code / media
        v
IP Vault (private by default)
  artifact bytes + canonical metadata + hash chain + lineage
        |
        +--> ip-layer events
        |      31900 IP Root
        |      1901 Creation Receipt
        |      1902 Attestation
        |      1903 Twin Binding
        |      proposed 1904 Assignment Record
        |      proposed 1905 Scoped Authorization
        |      proposed 1906 E-sign Audit Commitment
        |      proposed 1907 Filing Receipt Record
        |      proposed 1908 Revocation / Rotation
        |
        +--> hash-only anchor (private) or public disclosure (approved)
        |
        v
Sign-wise human front door
  review packet -> AI risk analysis -> human edits -> ESIGN consent
  -> identity proofing -> SignaturePad/passkey -> audit certificate
        |
        v
Human legal gates
  conception/authorship attestation -> strategy -> assignment to LLC/DAO
  -> attorney/human review -> human/attorney USPTO signature + filing
        |
        v
Optional registries after disclosure decision
  Story/Camp licensing metadata, Irys/Arweave public anchor, directory listing
```

Kind numbers `1904`–`1908` are provisional planning labels only. Verify Nostr kind collisions and NIP process before assigning or publishing them. Safer interim design: encode subtypes as tags inside kind `1902` Attestation until kind allocation is settled.

## 4. Canonical data model

### 4.1 Artifact record

```yaml
artifact_id: ip_YYYYMMDD_<short-hash>
artifact_type: pattern | invention | trademark_candidate | logo | code | spec | media | dataset | contract
title_private: string | null
status: draft | human_review | secret | patent_candidate | trademark_candidate | defensive_publication_candidate | open_source | filed | abandoned
visibility: private | hash_only | internal | public
canonical_hash: sha256:<hash>
previous_artifact_hash: sha256:<hash> | none
created_by:
  sid: sid:...
  npub: npub1...
  instance: Helixmain | Techgnosis | NostLink | client-instance-id
  role: string
principal:
  type: natural_person | llc | dao_llc
  private_ref: string
inputs:
  - kind: prompt | file | url | repo_commit | dataset | human_note
    ref_private: string
    hash: sha256:<hash>
tools:
  - name: string
    version: string
    model: string | null
human_contributions:
  - person_private_ref: string
    kind: conception | direction | selection | edit | test | approval
    summary_private: string
    attestation_event_id: string | null
license_intent: proprietary | MIT | Apache-2.0 | GPL | CC-BY | undecided
disclosure:
  first_public_at: null
  channels: []
legal:
  patent: not_started | disclosure_drafted | attorney_review | ready_to_file | filed | abandoned
  trademark: not_started | clearance | attorney_review | ready_to_file | filed | abandoned
  copyright: not_started | human_parts_identified | ready_to_register | registered | not_claimed
  assignment: none | drafted | signed | recorded
created_at: ISO-8601
updated_at: ISO-8601
```

Canonical hash input: normalized artifact bytes plus sorted immutable metadata, excluding signatures, mutable status, and private legal identity fields. Any content change creates a new artifact version/hash; history is append-only.

### 4.2 Provenance event envelope

```json
{
  "event_id": "evt_...",
  "artifact_id": "ip_...",
  "seq": 1,
  "type": "created",
  "actor": {"sid": "sid:...", "npub": "npub1...", "instance": "Helixmain", "role": "Bino"},
  "principal_ref": "private-principal-ref",
  "timestamp": "2026-12-23T00:00:00Z",
  "artifact_hash": "sha256:...",
  "previous_event_hash": "sha256:...",
  "payload_hash": "sha256:...",
  "payload_ref": "private://ip-vault/...",
  "visibility": "private",
  "signature": "schnorr-signature-over-canonical-event"
}
```

Event types:

```text
created
transformed
classified
secrecy_hold
human_conception_attested
human_authorship_attested
human_selected
human_edited
prior_art_search_completed
trademark_clearance_completed
strategy_decided
assignment_drafted
assignment_signed
authorization_granted
authorization_revoked
esign_completed
attorney_review_requested
attorney_review_completed
filing_ready
filed
filing_receipt_recorded
defensive_publication_approved
published
open_source_released
key_rotated
key_revoked
abandoned
```

### 4.3 ip-layer event mapping

| Record | Existing/proposed kind | Public payload | Private payload |
|---|---:|---|---|
| IP Root genesis | `31900` existing | SID, npub, instance, grants summary, denied legal acts | principal legal identity, vault location |
| Creation Receipt | `1901` existing | artifact hash, license label, parent hash, timestamp commitment | title, content, prompts, inputs, tool lineage |
| Attestation | `1902` existing | attestation type, artifact hash, attester npub or human-key hash | conception statement, authorship map, search report |
| Twin Binding | `1903` existing | twin public binding hash | ownership documents, identity proofing |
| Assignment Record | proposed `1904` or `1902` subtype | assignment document hash, assignor/assignee type, effective date | signed assignment, legal names/addresses |
| Scoped Authorization | proposed `1905` or `1902` subtype | authorization hash, agent SID/npub, scope codes, expiry/revocation status | signed authorization, principal identity |
| E-sign Audit Commitment | proposed `1906` or `1902` subtype | document hash, audit-certificate hash, signer-key hash, timestamp | consent record, identity-proofing method, IP/device audit trail |
| Filing Receipt Record | proposed `1907` or `1902` subtype | filing type, receipt hash, jurisdiction, status | serial/application numbers if sensitive, attorney correspondence |
| Revocation/Rotation | proposed `1908` or `1902` subtype | revoked/rotated SID/npub, effective time, successor npub | compromise notes, disputed-window evidence |

## 5. Hash-only private mode

Default for every new artifact: **private**. Public provenance is opt-in after strategy gate.

### Modes

| Mode | What leaves the vault | Use |
|---|---|---|
| `private` | Nothing | Drafts, trade secrets, unreviewed patterns |
| `hash_only` | Artifact hash, previous-event hash, timestamp commitment, agent npub/SID, opaque artifact ID | Patent candidates, trade secrets, pre-filing evidence |
| `internal` | Metadata visible to authorized instance/principal only | Human review, attorney packet, client instance |
| `public` | Full disclosure or public metadata | Defensive publication, open-source release, trademark/brand proof, Story/Camp registration |

### Hash-only rules

- No title, abstract, prompt, filename, customer name, claim language, logo image, or descriptive tags in public event.
- Use opaque artifact IDs; do not encode invention topic in ID.
- Salt private commitments where dictionary guessing is plausible: publish `sha256(salt || artifact_hash || event_hash)` and keep salt in vault. Reveal salt only to verifier/attorney/court as needed.
- Batch anchors where timing metadata itself is sensitive.
- Relay timestamps are weak evidence. High-value artifacts also get one or more of: git history, RFC 3161 timestamp, OpenTimestamps/Bitcoin anchor, Bernstein-style private certificate, attorney-held receipt.
- Public hash anchor proves existence/possession at a time only when paired with later reveal and verification. It does not prove inventorship, ownership, novelty, or legal rights.
- Defensive publication is a separate human-approved act. A hash-only commitment is not defensive publication and does not create enabling prior art.

### Verification reveal

Verifier receives, under appropriate confidentiality:

1. Artifact bytes and canonical metadata.
2. Salt, if used.
3. Event chain and signatures.
4. SID→npub binding and grant/revocation status at signing time.
5. Human attestation and assignment document hashes.
6. Anchor receipts.

Verifier recomputes hashes, checks signatures/sequence/previous-hash chain, and outputs pass/fail per gate without needing public content.

## 6. Sign-wise e-signature upgrade

Sign-wise becomes the human review and internal e-signature surface. It must not be represented as legally compliant e-signature until the controls below exist and are tested.

### 6.1 Signing packet

Each signing session binds to one immutable packet:

```yaml
signing_packet_id: sign_...
artifact_id: ip_...
document_type: conception_attestation | authorship_statement | assignment | scoped_authorization | strategy_decision | contributor_assignment | dao_operating_agreement | trademark_ownership_statement
document_hash: sha256:<hash>
document_version: integer
signer_role: inventor | author | assignor | principal | llc_signer | contributor
principal_ref: private-ref
agent_sid: sid:...
agent_npub: npub1...
authorization_id: auth_... | null
expires_at: ISO-8601
```

Any byte change after packet creation creates a new packet/version and invalidates prior signature for that document.

### 6.2 ESIGN/UETA consent

Before first signing, capture affirmative consent with:

- Electronic records/signatures disclosure.
- Right to paper copy and how to request it.
- Hardware/software requirements.
- How to withdraw consent and consequences.
- Consent timestamp, account identity, disclosure version/hash.
- Copy/access method for signed record and audit certificate.

Consent is versioned. Material disclosure changes require new consent.

### 6.3 Identity proofing

Proportionate tiers:

| Tier | Use | Minimum proofing |
|---|---|---|
| Baseline | Strategy approval, internal review | Authenticated account + verified email/phone + MFA/passkey |
| Elevated | Conception/authorship attestation | Baseline + passkey/WebAuthn or authenticator MFA + signer declaration |
| High | Assignment, scoped authorization, DAO/LLC documents | Elevated + government-ID verification or KBA through provider + authority check for entity signer |

Store proofing method/result/provider reference, not raw ID images, in the IP vault. Keep provider evidence under provider retention/access controls.

### 6.4 Signature capture

- Keep SignaturePad as drawn-signature UI.
- Add typed-name and click-to-sign alternatives for accessibility.
- Prefer passkey/WebAuthn cryptographic signature where available.
- Show signer: document title/type, artifact ID, document hash short form, legal effect summary, strategy warnings, and exact scope being authorized.
- Require explicit intent action: “I intend to sign this record” separate from drawing strokes.
- Remove “Encrypted Signature Trace Active” unless encryption is implemented, specified, and tested.

### 6.5 Audit certificate

Every completed signing emits an audit certificate containing:

```yaml
certificate_id: cert_...
signing_packet_id: sign_...
document_hash: sha256:<hash>
consent_record_hash: sha256:<hash>
signer:
  private_ref: string
  role: string
  authentication_method: password_mfa | passkey | provider_idv | kba
identity_proofing:
  tier: baseline | elevated | high
  method: string
  provider_ref: string | null
  result: pass | fail
signature:
  method: drawn | typed | click | passkey
  signature_image_hash: sha256:<hash> | null
  completed_at: ISO-8601
session:
  ip_hash: sha256:<hash>
  device_hash: sha256:<hash>
  user_agent_hash: sha256:<hash>
agent_countersignature:
  sid: sid:...
  npub: npub1...
  event_id: string
  meaning: receipt_and_lineage_only
tamper_evident_seal:
  type: provider_certificate | pades | cades | hash_chain
  seal_hash: sha256:<hash>
retention:
  record_location_private: string
  signer_copy_delivered_at: ISO-8601
```

Public ip-layer commitment contains only document hash, certificate hash, artifact hash, timestamp, and agent countersignature. Audit details stay private.

### 6.6 Multi-party and countersignature

- Human inventor/author signs first where conception/assignment is required.
- LLC/DAO signer countersigns acceptance where entity is assignee/owner.
- Agent countersigns provenance receipt only; agent signature never substitutes for human/entity signature.
- Signing order, reminders, expiry, decline, and void/reissue states are explicit.
- Declined/expired packets remain in audit history; they do not silently disappear.

## 7. Scoped authorization enforcement

Human e-signs scoped authorization before agent prepares filing-ready packets.

Default limits:

```yaml
max_spend_usd: 0
public_disclosure: forbidden_without_per_artifact_approval
defensive_publication: forbidden_without_per_artifact_approval
government_signature: forbidden
uspto_account_access: forbidden
assign_or_license_rights: forbidden
represent_as_inventor_author_applicant: forbidden
external_registry_registration: forbidden_without_per_artifact_approval
```

Allowed scope examples:

```yaml
- create_patterns
- sign_provenance
- classify_artifacts
- search_prior_art_and_clearance
- draft_packets
- prepare_filing_ready_packet
- track_deadlines
- publish_hash_only_commitment
```

Enforcement points:

- Vault write service checks authorization before agent event signing.
- Sign-wise checks authorization before creating signing packet.
- Packet service checks gates before marking `ready_to_file`.
- Registry adapter checks per-artifact disclosure approval before Story/Camp/Irys/Arweave public action.
- Revocation/expired authorization blocks new acts and logs attempts; historical signatures remain verifiable with status-at-signing-time.

## 8. Wyoming entity integration

Two entity paths:

| Path | Use when | Notes |
|---|---|---|
| Plain Wyoming LLC | IP holding/filing wrapper only | Simpler; fewer smart-contract/dissolution triggers |
| Wyoming DAO LLC | Community governance, member voting, algorithmic management, protocol stewardship | Registered agent, public smart-contract identifier, natural-person control, annual report, smart-contract supremacy risk |

Entity records in system:

```yaml
entity_id: ent_...
entity_type: natural_person | wyoming_llc | wyoming_dao_llc
legal_name_private: string
formation_status: not_formed | formation_planned | formed | dissolved
registered_agent_private_ref: string | null
smart_contract_identifier_public: string | null
natural_person_controller_private_ref: string
ip_role: owner | assignee | trademark_applicant | licensor | steward
assignment_record_ids: []
trademark_record_ids: []
patent_record_ids: []
```

Rules:

- No entity formation, registered-agent purchase, EIN, banking, token, or membership sale in this plan.
- Smart contract, if any, is narrow: hash registry pointer, voting record, treasury limits. Legal title stays in signed writing off-chain.
- Operating agreement restores fiduciary/IP authority duties and names human authority for assignment, licensing, filing, sale, abandonment, settlement, open-source release.
- Community contribution terms precede incorporation into proprietary or DAO-owned IP.
- Trademark ownership requires actual control/quality control; open-source license does not grant brand rights.

## 9. Optional registry adapters

Adapters are Phase 6+, after disclosure strategy and human approval.

| Adapter | Input | Output record | Guardrail |
|---|---|---|---|
| Story Protocol | Public IP metadata, SID/npub, provenance hash, owner wallet/LLC, license terms | IP Asset ID, transaction hash, license terms hash | Only after public-disclosure approval; wallet holder is human/LLC |
| Camp Network | Public/agent IP metadata, provenance hash | IpNFT/provenance record | Verify docs, SDK, license, chain status before build |
| Irys/Arweave | Public packet or defensive publication | Permanent anchor ID/URL | Never secret patent/trade-secret content |
| Bernstein/OpenTimestamps-style | Hash only | Timestamp certificate/receipt | Private evidence; verify API/terms/cost before use |
| Directory | Public artifact/card listing | Directory entry | Read-only public listing; submitted cards reviewed, nulls preserved |

Registry registration is evidence/licensing metadata, not a substitute for assignment, trademark registration, patent filing, or copyright registration.

## 10. License files and repo hygiene

### ip-layer

Needed before public reliance/contribution:

- Add `LICENSE` — recommended **MIT** for schemas/reference protocol code under open-protocol strategy.
- Add `LICENSE-DECISION.md` recording: protocol/schemas open, trademark/brand separate, company implementation may remain proprietary, contributor terms.
- Add trademark notice: MIT grant does not grant NostLink/Helixmain/SID/CARD brand rights.
- Add `CONTRIBUTING.md` with DCO sign-off; CLA only if relicensing/dual-license need is proven.
- Add `NOTICE` if third-party material/notices exist.
- Update README to match publisher/relay code and hash-only mode.
- Add Cargo workspace/package metadata if Rust code is meant to build standalone.
- Add schema versioning and kind-collision note.

Alternative: Apache-2.0 if explicit patent grant/contributor patent protection is preferred after counsel review. Do not mix MIT/Apache language without a decision record.

### Sign-wise

Needed before public reliance/contribution:

- Add `LICENSE` matching README MIT claim, or change README if proprietary product code is intended.
- Add `LICENSE-DECISION.md`: front-door UI/library open vs hosted service/brand proprietary boundary.
- Add trademark notice separate from MIT.
- Add `CONTRIBUTING.md` with DCO; contributor assignment/CLA only where needed.
- Audit dependencies and Firebase/Gemini/Stripe terms for hosted/commercial use.
- Remove unsupported encryption claim or implement and document encryption.
- Add `.env.example` completeness check; no secrets in repo.
- Add test script and CI before e-sign claims.

### Adjacent repos

- CARD Protocol and SID: open protocol license, trademark separate.
- Mesh-voice/minipae: MIT after provenance checks already planned.
- Helixmain/agent-voice/agent-phone core: proprietary; adapters MIT where community integration helps.
- Every repo: license file, decision record, README license section, package metadata, and dependency notices must agree.

## 11. Build phases

### Phase 0 — Decision and repo hygiene

Deliverables:

- License files/decision records for ip-layer and Sign-wise.
- README truth pass: implemented vs planned, no unsupported e-sign/encryption claims.
- Schema version table and provisional-kind policy.
- Threat model: key compromise, public disclosure, assignment chain, identity proofing, Firebase/vendor lock-in.
- Entity path decision: plain LLC vs DAO LLC vs defer entity.

Exit gate: licenses unambiguous; no repo claims legal e-signature yet.

### Phase 1 — Private IP vault and canonical hashing

Deliverables:

- Artifact record schema and canonicalization rules.
- Append-only event log with sequence + previous-event hash.
- SID/npub binding record with grants/denied legal acts.
- Vault storage abstraction: local encrypted vault first; object storage adapter later.
- Export evidence bundle.

Exit gate: create artifact privately; tamper detection works; no public payload emitted.

### Phase 2 — ip-layer hash-only mode

Deliverables:

- Creation Receipt private/hash-only variants.
- Attestation subtypes for conception, authorship, strategy, assignment, authorization, e-sign audit, filing receipt, revocation.
- Salted commitment and reveal/verify flow.
- Relay publish policy: hash-only allowlist, public-disclosure hard stop.
- Verifier CLI/library.

Exit gate: public anchor reveals hash/commitment only; reveal verifies; wrong salt/content fails.

### Phase 3 — Sign-wise internal e-signature

Deliverables:

- Signing packet model bound to document hash.
- ESIGN/UETA consent flow and versioned disclosure.
- Identity-proofing tiers and provider abstraction.
- SignaturePad upgrade: intent action, typed/click/passkey options, hash display, accessibility.
- Audit certificate, tamper-evident seal, signer copy delivery, retention/export.
- Multi-party order, decline/expire/void/reissue.
- Wire `onSign`/`onConfirm` into ip-layer attestation/audit commitment.

Exit gate: one-byte document change invalidates signature; audit bundle verifies; agent countersignature cannot satisfy human gate.

### Phase 4 — Legal packet workflows

Deliverables:

- Templates: conception attestation, authorship statement, assignment, scoped authorization, strategy decision, contributor assignment/CLA, trademark ownership/control statement.
- Patent packet checklist: disclosure, claim chart, inventorship memo, prior-art/bar-date report, assignment status, secrecy log.
- Trademark packet checklist: owner, clearance, goods/services, basis, specimen/intent evidence, signer authority.
- Copyright/open-source packet: human-parts map, AI-material map, third-party/license scan.
- Hard-stop rules in packet state machine.

Exit gate: packet cannot reach `ready_to_file` without required human attestation, assignment status, clearance/search, authorization scope, and named human/attorney government signer.

### Phase 5 — Entity and assignment workflow

Deliverables:

- Entity record for natural person/plain LLC/DAO LLC.
- Assignment chain graph: human/contributor → entity → licensee/operating company.
- DAO binding record: smart-contract identifier pointer, operating-agreement hash, controller attestation, annual-report/deadline tracker.
- Trademark quality-control/license records.
- Deadline tracker for annual report, trademark maintenance, patent office actions, renewals.

Exit gate: chain of title is queryable; missing assignment blocks entity-as-owner claims.

### Phase 6 — Optional public registries and directory

Deliverables:

- Story Protocol adapter behind disclosure approval.
- Camp adapter evaluation/pilot only after docs/license verification.
- Irys/Arweave public anchor adapter.
- Private timestamp adapter evaluation: Bernstein/OpenTimestamps/RFC 3161.
- Directory public listing for approved public artifacts/cards only.

Exit gate: no adapter can publish/register without per-artifact human disclosure approval and authorization scope.

### Phase 7 — Hardening and pilot

Deliverables:

- Security review: key vault/remote signer, Firebase rules, provider webhooks, rate limits, audit-log integrity.
- Privacy review: prompts, client data, legal identity, identity-proofing evidence, metadata leakage.
- Legal review: ESIGN/UETA flow, assignment templates, DAO/LLC documents, patent/trademark packet language.
- Pilot with one low-risk artifact: private capture → hash-only anchor → human attestation → assignment draft → packet review. No filing unless separately authorized.
- Runbooks: key compromise, revocation, disputed signature, accidental disclosure, relay failure, provider outage.

Exit gate: pilot evidence bundle verifies offline; accidental-disclosure and revocation drills pass.

## 12. Tests

### Unit tests

- Canonicalization: same artifact/metadata produces same hash across key order, whitespace, line endings.
- Hash chain: sequence, previous-event hash, artifact hash, payload hash.
- Signature verification: valid, tampered, wrong npub, revoked, rotated, expired authorization.
- Salted commitment: correct reveal passes; wrong salt/content fails.
- Packet state machine: every hard stop blocks `ready_to_file`.
- License metadata consistency: LICENSE, README, package metadata agree.

### Integration tests

- Agent creates artifact → private vault record → hash-only ip-layer commitment → Sign-wise packet → human e-sign → audit certificate → agent countersignature → evidence bundle verify.
- Assignment flow: human assignor → LLC/DAO signer acceptance → assignment record hash → chain-of-title query.
- Revocation flow: authorization revoked → new agent signing blocked → historical bundle still verifies with status-at-time.
- Disclosure flow: public publish blocked without per-artifact approval; approved defensive publication emits warning and record.
- Registry adapter dry-run: Story/Camp/Irys payloads generated without external submission; metadata contains no private fields.

### Security tests

- nsec never appears in repo, logs, CARD, events, audit certificate, or export bundle.
- Firebase rules: user cannot read/sign another user packet; signer cannot alter document hash.
- Webhook signature validation and replay protection.
- Rate limiting and abuse controls on upload/signing/anchor endpoints.
- Metadata leakage scan for hash-only public events.
- Dependency/license scan, secret scan, SBOM generation.

### Legal/acceptance tests

- Agent signature alone never satisfies conception, authorship, assignment, authorization, or filing gates.
- Patent packet names natural-person inventor(s) only; AI/agent/DAO never listed as inventor.
- Trademark packet applicant is natural person/entity capable of suing; signer authority present.
- Copyright packet separates human-authored, AI-generated, and third-party material.
- ESIGN consent, identity-proofing tier, document hash, audit certificate, signer copy, and retention record present before e-sign completion.
- Defensive publication requires explicit human approval warning that patent novelty may be destroyed.
- Wyoming DAO record cannot claim natural-person control without controller attestation; smart-contract identifier and annual-report deadline tracked if DAO path chosen.
- Story/Camp/Irys/Arweave action blocked until disclosure decision and per-artifact approval exist.

### Manual drills

- Key compromise and rotation.
- Accidental public disclosure.
- Signer disputes signature.
- Assignment chain gap discovered before filing.
- Relay/provider outage with local vault verification still passing.

## 13. Risks and open decisions

| Decision/risk | Default in plan | Needed before |
|---|---|---|
| ip-layer license MIT vs Apache-2.0 | MIT, trademark separate | Public contribution/reliance |
| Sign-wise MIT vs proprietary hosted product | Match README MIT unless product boundary changes | Public contribution/reliance |
| Provisional Nostr kinds vs Attestation subtypes | Subtypes first, kinds after collision/NIP check | Public relay publication |
| Plain LLC vs DAO LLC | Defer; plain LLC if only IP holding | Assignment to entity/trademark filing |
| E-sign provider vs self-hosted | Provider abstraction; evaluate both | High-value assignment signing |
| Firebase retention vs portability | Keep Sign-wise on Firebase initially; isolate storage/auth adapters | Client/multi-instance deployment |
| Story vs Camp | Story first adapter; Camp pilot evaluation | Public licensing registry |
| Private timestamp provider | Evaluate Bernstein/OpenTimestamps/RFC 3161 | High-value patent candidate |
| Contributor terms DCO vs CLA | DCO for open protocol; CLA only with proven need | External contributions |

## 14. Non-goals

- Agent as inventor, author, applicant, owner, assignee, DAO member, or government signer.
- Automated USPTO filing, fee payment, or use of human USPTO credentials.
- Token sale, membership offering, royalty accounting, or automated legal enforcement.
- Public disclosure of patent/trade-secret candidates.
- Replacing attorney review for patent, trademark, DAO/LLC, securities, tax, or e-signature compliance.
- Creating a new IP repo instead of adopting ip-layer.

## 15. Bottom line

Adopt **ip-layer as provenance substrate** and **Sign-wise as human review/signing front door**. Add hash-only private mode first, then ESIGN consent/identity/audit, then legal packet gates, then entity assignment workflow, and only then optional Story/Camp/public anchors.

That gives community-buildable open protocols, private patent-safe evidence, human-controlled legal acts, and an LLC/DAO wrapper that can own IP without pretending the agent is a legal person.
