# Agent IP + Nostr npub Provenance Spec

Date: 2026-12-23  
Status: Draft spec. No filing, spending, publication, or external submission authorized by this document.  
Scope: Agents that create patterns, inventions, names, designs, code, media, and protocol ideas; sign provenance records with a Nostr npub/SID; prepare patent/trademark/copyright packets **on behalf of a natural person or LLC/entity, never for the agent itself**; route every legally binding act to a human or attorney. The agent is preparer, record-keeper, and docket clerk. The principal is the human/entity. The agent is never inventor, author, applicant, owner, assignee, or government signer.

## 1. Core idea

Give every agent a durable cryptographic identity (SID + Nostr npub) and make it sign a hash-chained provenance log for everything it creates. That log proves, as evidence:

- which agent instance produced or transformed an artifact;
- what inputs, prompts, tools, models, and prior artifacts it used;
- when each version existed;
- which human directed, selected, edited, conceived, approved, or assigned it;
- whether the artifact was kept secret, defensively published, open-sourced, or prepared for filing.

The npub signature is **provenance evidence**, not legal personhood. It does not make the agent an inventor, author, trademark applicant, signer, or owner. Legal rights vest only through natural persons and legally recognized entities.

## 2. Legal limits that shape the design

### 2.1 Patents: only natural persons are inventors

USPTO revised guidance (2025) states the same inventorship standard applies whether AI was used or not: only natural persons can be named inventors; AI systems are tools used by human inventors, analogous to laboratory equipment/software/databases. Applications listing an AI system as inventor/joint inventor are rejected under 35 U.S.C. §§ 101 and 115. Conception remains a human act: a definite and permanent idea of the complete and operative invention in a natural person's mind.

Design consequence:

- The agent may generate candidate patterns, search prior art, draft claims, and maintain evidence.
- A named human must actually conceive the claimed invention, or jointly conceive with other humans. Merely pressing a button, owning the agent, funding it, or picking an output the human does not understand is not enough.
- The human conception attestation must describe the human's contribution in claim-relevant terms: problem framed, constraints chosen, mechanism recognized, alternatives rejected, modifications made, reduction to practice directed/tested.
- If no human can truthfully attest conception, do not file a patent naming that human. Options are defensive publication, trade secret, open-source release, copyright in human-authored expression, trademark for brand, or abandonment.
- Assignment is separate from inventorship: human inventor(s) assign to owner/LLC by signed written assignment; the agent cannot assign rights it does not hold.

Sources:
- USPTO revised inventorship guidance for AI-assisted inventions: https://www.uspto.gov/subscription-center/2025/revised-inventorship-guidance-ai-assisted-inventions
- USPTO inventorship guidance PDF: https://www.uspto.gov/sites/default/files/documents/inventorship-guidance-for-ai-assisted-inventions.pdf

### 2.2 Trademarks: applicant must be a person/entity capable of suing; AI cannot sign/file

A trademark applicant must be a natural person or a juristic entity (company/LLC/corporation/partnership etc.) that owns/controls the mark and can sue/be sued. An AI agent/npub is neither. USPTO signature rules require a proper person, personally entering their signature, with name/title; authority to sign cannot be delegated to a bot, and an improperly signed submission can be void/abandoned. AI may help prepare clearance notes, descriptions, specimens, and drafts, but a verified human account holder or authorized attorney signs and files, and that human is responsible for accuracy after reasonable inquiry.

Design consequence:

- Agent proposes names/logos, runs clearance searches, drafts goods/services, collects specimens, and signs provenance only.
- Applicant is owner personally or the LLC/entity that actually owns and controls quality of goods/services under the mark.
- Human/attorney sign-off gate is mandatory before filing, response to office action, statement of use, renewal, assignment recordation, or any declaration.
- Never let the agent hold USPTO.gov credentials, enter a human signature, or submit as the human.

Sources:
- USPTO office action on improper signature / authorized signers: https://tmng-al.uspto.gov/resting2/api/casedoc/cms/case/99794777/office-action/OfficeAction19888743.pdf
- USPTO disciplinary order summarizing trademark signature rules: https://foiadocuments.uspto.gov/oed/Toledano-Order-D2025-07.pdf

### 2.3 Copyright: human authorship only

U.S. copyright protects human authorship. Copyright Office guidance: disclose more-than-trivial AI-generated material, claim only human-authored parts, never list AI as author. Prompts alone generally do not make the prompter author of output; human text/art perceptible in output, creative selection/arrangement, and creative modifications can be protected.

Design consequence:

- Provenance log must separate human-authored expression, AI-generated material, third-party/open-source material, and human selection/arrangement/edits.
- Registration packet claims only human parts and disclaims/excludes AI material as required.
- Code licensing still matters contractually even where copyright scope is thin; keep license headers, NOTICE, DCO/CLA, and dependency licenses.

Sources:
- Copyright Office AI guidance summary: https://copyrightinformation.org/ai/copyright-office-ai-guidance/
- Human authorship test: https://copyrightinformation.org/ai/can-you-copyright-ai-generated-content/

### 2.4 Other limits

- Trade secret: protection depends on secrecy and reasonable measures. Public Nostr publication destroys secrecy for disclosed material.
- Defensive publication: can create prior art to block others, but usually destroys own later patent novelty if published before filing, subject to limited grace periods/jurisdiction differences. Treat as irreversible legal decision.
- Patent bars: public disclosure, offer for sale, public use, and publication can start clocks or bar rights. Agent must flag any external disclosure before patent gate clears.
- Foreign rights: some jurisdictions differ, but do not design around AI-as-inventor claims; priority claims into the U.S. still need natural-person inventors.
- Attorney gate: patent drafting/prosecution and trademark legal advice require qualified counsel where required; agent output is preparation, not legal advice.

## 3. Identity model

### 3.1 SID + npub binding

Each agent instance gets:

```yaml
sid: sid:...            # stable agent identity, status cast/minted/anchored
npub: npub1...          # Nostr public key, public identifier
nsec_location: vault    # secret key never in repo/card/log; HSM/vault/remote signer
principal: human-or-entity-id
instance: HelixMain | Techgnosis | NostLink | client-instance-id
role: Bino | repos | card-steward | brand-builder | ...
grants:
  - create_pattern
  - sign_provenance
  - prepare_ip_packet
  - publish_defensive   # only if explicitly granted per artifact
denied:
  - sign_legal_filing
  - hold_uspto_credentials
  - assign_rights
  - represent_as_inventor_author_applicant
created_at: ISO-8601
key_rotation:
  previous_npub: null
  rotation_event_id: null
```

Rules:

- `CARD.md` may publish npub/SID and grants; never nsec.
- Signing should happen through a remote signer/vault policy so the agent process cannot export the key.
- Key compromise = revoke/rotate with a signed rotation event from principal key + old key if available; mark provenance after compromise time as disputed.
- Human principal also has an identity record, but legal name/address for filings stays in private legal packet, not public card.

### 3.2 Artifact identity

Every pattern/invention/name/design/code/media artifact gets:

```yaml
artifact_id: ip_20261223_<short-hash>
type: pattern | invention | trademark_candidate | logo | code | spec | media | dataset
title: string
status: draft | human_review | secret | defensive_publication_candidate | patent_candidate | trademark_candidate | open_source | abandoned
visibility: private | internal | public
hash: sha256:<canonical-content-hash>
previous_hash: sha256:... | none
created_by_sid: sid:...
created_by_npub: npub1...
principal_id: ...
instance: ...
created_at: ISO-8601
parent_artifacts: [artifact_id]
inputs:
  - kind: prompt | file | url | repo_commit | dataset | human_note
    ref: string
    hash: sha256:...
tools:
  - name: string
    version: string
    model: string|null
human_contributions:
  - person_id: private-id
    kind: conception | direction | selection | edit | test | approval
    summary: string
    attestation_event_id: string|null
license_intent: proprietary | MIT | Apache-2.0 | GPL | CC-BY | undecided
disclosure:
  first_public_at: null
  channels: []
legal:
  patent: not_started | disclosure_drafted | attorney_review | ready_to_file | filed | abandoned
  trademark: not_started | clearance | attorney_review | ready_to_file | filed | abandoned
  copyright: not_started | human_parts_identified | ready_to_register | registered | not_claimed
  assignment: none | drafted | signed | recorded
```

Canonical hash input: normalized artifact bytes + sorted metadata excluding signatures and mutable status. Any content change creates a new version/hash; never mutate history.

## 4. Provenance events

Append-only event log, hash-chained locally and optionally anchored to Nostr relays / git / transparency log. Private artifacts publish only hash commitments publicly, never content.

Event envelope:

```json
{
  "event_id": "evt_...",
  "artifact_id": "ip_...",
  "seq": 7,
  "type": "created|transformed|human_conception_attested|human_selected|human_edited|prior_art_search|clearance_search|secrecy_hold|defensive_publication_approved|published|assignment_drafted|assignment_signed|attorney_review|filing_ready|filed|abandoned|key_rotated|revoked",
  "actor": {"sid": "sid:...", "npub": "npub1...", "role": "Bino"},
  "principal_id": "...",
  "instance": "HelixMain",
  "timestamp": "2026-12-23T17:39:02Z",
  "artifact_hash": "sha256:...",
  "previous_event_hash": "sha256:...",
  "payload_hash": "sha256:...",
  "payload_ref": "private://ip-vault/...",
  "visibility": "private|hash_only|public",
  "signature": "schnorr-sig-over-canonical-event"
}
```

Nostr mapping:

- Private mode: store signed events in vault/git; optionally publish kind 30078/app-data or custom kind with only `artifact_id`, `artifact_hash`, `previous_event_hash`, timestamp, and signature. No title/content if secrecy matters.
- Public/defensive mode: publish full disclosure as Nostr long-form/note + repo release + archive mirror, with artifact hash in content.
- Human attestation: human signs with their own key/passkey/document signature; agent countersigns receipt only.
- Timestamp strength: Nostr relay timestamps are weak evidence. For high-value artifacts, add git commit history, RFC 3161 timestamp, OpenTimestamps/Bitcoin anchoring, or attorney-held disclosure receipt.

Verification algorithm:

1. Recompute artifact hash from canonical bytes.
2. Verify each event signature against actor npub.
3. Verify sequence numbers and previous_event_hash chain.
4. Verify SID→npub binding and grants at event time; check revocation/rotation.
5. Verify human attestation signature and that attestation payload hash matches conception statement.
6. Verify assignment document hash matches signed assignment; check signer authority.
7. Output evidence bundle: artifact, events, signatures, timestamps, disclosure history, legal gate decisions.

## 5. Workflow gates

### Gate 0 — Capture

Agent creates pattern/invention/name/design. System assigns artifact_id, hash, SID/npub signature, input/tool lineage, visibility=private by default.

Exit: artifact exists in IP vault, not public.

### Gate 1 — Classify

Agent classifies: patent candidate, trademark candidate, copyright/open-source, trade secret, defensive publication, brand asset, or abandon. Flags disclosure risk, third-party material, license contamination (e.g. GPL code copied into MIT repo), and personal/confidential data.

Exit: classification + risk flags signed.

### Gate 2 — Human conception / authorship attestation

For patent: human writes/signs conception statement in own words, tied to claim elements. For copyright: human identifies human-authored parts. For trademark: human/entity confirms ownership/control and actual/intended use.

Exit: attestation event signed by human. No attestation = no filing packet marked ready.

### Gate 3 — Search and clearance

Patent: prior-art search, novelty/obviousness notes, bar-date check, inventorship among humans, assignment chain.  
Trademark: identical/similar mark search, goods/services, descriptiveness, famous marks, domain/social, specimen readiness, use vs intent-to-use.  
Copyright/open-source: license scan, dependency notices, human-parts map.

Exit: search report signed by agent; human/attorney reviews material risks.

### Gate 4 — Strategy decision

Human chooses one primary path per artifact:

- Keep secret / trade secret
- File provisional/nonprovisional patent
- Defensive publication
- Open-source release with license
- Trademark filing
- Copyright registration
- Abandon / park

Decision event signed by human. Agent cannot choose defensive publication or filing alone.

### Gate 5 — Assignment and ownership

Human inventor/author/owner signs assignment to LLC/entity if desired. Record chain: human → entity. For contractors/community contributors, use written assignment/license/CLA before incorporation into proprietary core. Agent is never assignor/assignee.

Exit: signed assignment hash in provenance; original stored in legal vault.

### Gate 6 — Attorney/human sign-off and filing

Attorney or authorized human reviews final packet, signs, files, pays fees from approved account. Agent prepares packet and checklist only; no USPTO credentials, no signature entry, no payment.

Exit: filing receipt/serial number recorded by human/attorney; agent logs receipt hash.

### Gate 7 — Post-filing maintenance

Agent tracks deadlines, office actions, specimens, renewals, assignments, license obligations, and public disclosures. Every response/declaration returns to Gate 6.

## 6. Defensive publication vs patent secrecy tradeoff

| Path | Benefit | Cost / risk | Use when |
|---|---|---|---|
| Keep secret, then patent | Preserves novelty, possible exclusion rights | Filing cost, disclosure in patent, prosecution burden, inventorship must be human | Core mechanism, monetizable, human conception clear, prior art not fatal |
| Trade secret | No filing, indefinite if secret | Lost if leaked/reverse-engineered; no right against independent invention | Server-side methods, datasets, prompts, ops know-how with access control |
| Defensive publication | Cheap prior art, community freedom, blocks others patenting | Kills own patent novelty in most cases, teaches competitors | Protocol patterns meant to stay open, low filing value, ecosystem standard |
| Open-source license | Community adoption, contributions, trademark/brand still separate | Copyright license grants rights; patent grant depends license (Apache-2.0 explicit, MIT silent) | CARD/SID protocols, adapters, reference implementations |
| Do nothing / park | No cost | Someone else may file/use; evidence still preserved privately | Early patterns, unclear value |

Default rule: private hash commitment first; public disclosure only after human strategy gate. A public Nostr post is a publication. A hash-only Nostr commitment is not disclosure of content, but metadata can leak timing/existence.

## 7. Patent preparation packet

Agent prepares, human/attorney decides:

- Invention disclosure: problem, prior solutions, mechanism, variations, embodiments, drawings/diagrams, test results, reduction to practice.
- Claim chart: each proposed claim element → human conception evidence → artifact version/hash → supporting disclosure page.
- Inventorship memo: natural persons only, contribution per claim, joint inventorship among humans, AI tool use summary.
- Prior-art report: search strings, databases, closest references, distinctions, bar dates, public disclosures/offers.
- Assignment draft: inventor(s) → owner/LLC, with human signature blocks.
- Filing checklist: provisional vs nonprovisional, entity status, fees, declarations, ADS data, attorney docket.
- Secrecy log: who accessed, NDAs, public posts, demos, sales offers, repo visibility changes.

Hard stops:

- No human conception attestation.
- Public disclosure already made and bar analysis not done.
- AI listed as inventor anywhere in packet.
- Assignment chain missing for entity applicant/owner claims.
- Agent asked to sign declaration, file, pay, or use human USPTO account.

## 8. Trademark preparation packet

Agent prepares, human/attorney decides:

- Mark: word/logo/slogan, drawing, color claim, standard character vs stylized.
- Owner: natural person or entity capable of suing; control over quality; related company/licensee use if any.
- Goods/services: specific, accurate, classed; avoid overclaiming.
- Basis: use in commerce with dates/specimens, or intent-to-use with bona fide intent evidence.
- Clearance: USPTO search, common-law/web/social/domain, similar marks, descriptiveness/genericness, geographic/surname issues, famous-mark dilution flags.
- Specimen: real use specimen per class; mockups/ads alone may fail for goods; website specimen must show mark, goods, ordering info where required.
- Chain: assignments, name changes, licenses, quality control.
- Signer: authorized human/attorney personally signs; agent never signs/files.

Hard stops:

- Applicant is agent/npub/SID or non-entity project name with no legal owner.
- No clearance search or known confusingly similar mark unresolved.
- Specimen fabricated or not showing actual use.
- Human signer not authorized or not personally signing.

## 9. Copyright / open-source packet

- Human-parts map: human text/code/art, selection/arrangement, edits.
- AI-material map: generated parts excluded/disclaimed where required.
- Third-party map: dependencies, licenses, notices, GPL/AGPL contamination check.
- License decision: MIT for simple permissive protocol/reference code; Apache-2.0 where patent grant/contributor protection matters; GPL only where copyleft intended and compatible; proprietary for company implementation.
- Contributor terms: DCO sign-off for open protocol, CLA/assignment only where relicensing/proprietary dual-use is truly needed.
- Trademark notice separate from copyright license: open code does not grant brand rights.

Recommended default for this ecosystem: CARD Protocol and SID specification/reference implementation open (MIT or Apache-2.0 after counsel check), company implementation/agent-voice/agent-phone core proprietary, adapters MIT, brand/trademarks owned by entity, defensive publications for protocol patterns not patented.

## 10. Security and privacy

- nsec in vault/remote signer; policy: sign provenance events only, rate limits, artifact allowlist, no legal documents.
- Separate keys per instance/agent; compromise of one Bino does not compromise all.
- Private IP vault encrypted, access logged, backups tested; public relays get hash-only commitments for secret artifacts.
- Redact personal data, client data, credentials, prompts containing secrets from provenance payloads; store hashes + private refs.
- Prompt/tool lineage may reveal trade secrets; classify payloads, not just artifacts.
- Revocation list for SID/npub; verifier must check status at signing time and now.

## 11. Minimal implementation plan

Phase 1 — Local evidence vault:

- `ip-vault/artifacts/<artifact_id>/artifact.*`, `metadata.yaml`, `events.jsonl`, `attestations/`, `search/`, `legal/`.
- CLI: `ip capture`, `ip sign`, `ip attest`, `ip verify`, `ip packet patent|trademark|copyright`.
- Hash chain + Schnorr signatures; export evidence bundle zip.

Phase 2 — Nostr anchoring:

- Publish hash-only commitments for private artifacts; full disclosure only after defensive-publication gate.
- Relay redundancy + local event archive; verifier checks relay copies against vault.

Phase 3 — Agent integration:

- Bino in each instance signs with instance-specific npub/SID.
- CARD publishes npub, grants, denied legal acts, verification endpoint.
- Directory lists public artifacts/defensive publications; private artifacts show nothing or hash-only existence if owner chooses.

Phase 4 — Legal packet automation:

- Templates for conception attestation, assignment, clearance report, specimen checklist, filing-ready checklist.
- Human/attorney sign-off queue; deadline tracker; no filing integration.

## 12. Acceptance tests

- Agent creates pattern; artifact hash, SID/npub signature, and event chain verify offline.
- Tampering with artifact or event breaks verification.
- Private artifact public anchor reveals hash only, no title/content.
- Patent packet cannot reach `ready_to_file` without human conception attestation, inventorship memo naming natural persons only, prior-art/bar check, assignment status, and attorney/human sign-off.
- Trademark packet cannot reach `ready_to_file` without legal owner entity/person, clearance report, specimen or intent-to-use basis, and authorized human signer.
- Copyright packet separates human vs AI material and never lists AI as author.
- Defensive publication requires explicit human approval event warning that patent novelty may be destroyed.
- Key rotation/revocation verifies old signatures and flags post-compromise events.

## 13. Bottom line

Yes: connect the agent to Nostr npub/SID so every pattern it creates is signed, timestamped, hash-chained, and attributable to that agent instance. That gives strong provenance and community-verifiable authorship-of-record for the agent's work product.

No: the npub does not let the agent be inventor, author, trademark applicant, signer, assignee, or filer. The winning shape is agent creates + signs provenance + prepares packets; human conceives/attests/owns/assigns; attorney/human signs and files.

## 14. E-signature design: internal authorization vs government signature

Owner clarification (2026-12-23): the agent files/prepares **on behalf of a natural person** (or their LLC), not for itself, and e-signature should be built into that flow. This section is that design.

### 14.1 Three different signatures — never conflate them

| Signature | Who signs | What it proves | Legal effect |
|---|---|---|---|
| Agent provenance countersignature | Agent, SID/npub Schnorr key in vault/remote signer | This agent instance created/prepared this exact hash at this time, under these grants | Evidence only. No legal personhood, no ownership, no filing authority |
| Human internal e-signature | Natural person principal (and LLC signer if entity) | Conception, authorship of human parts, assignment, strategy choice, and scoped authorization for the agent to prepare/submit-ready packets | Binding between the parties under ESIGN/UETA if intent, consent, attribution, and record-retention requirements are met |
| Government signature | Human inventor/applicant or authorized attorney, personally, in USPTO account | Declaration/oath, trademark verified statement, response, fee authorization | Filing act. Must be personal S-signature/account of that human/attorney. **Agent must never enter it, hold the account, or submit as the human** |

Rule: the agent may assemble everything up to the signature line and may transmit a packet to the human/attorney queue. The last mile — government signature and submit — is human/attorney hands on keyboard.

### 14.2 Internal e-signature flow (ESIGN/UETA-compliant)

Use a compliant e-sign provider or a self-hosted flow that satisfies ESIGN (15 U.S.C. §7001) and state UETA equivalents:

1. **Intent + consent:** signer sees clear disclosure: electronic records/signatures, right to paper copy, hardware/software needs, how to withdraw consent. Affirmative consent recorded before first signing.
2. **Identity proofing:** proportionate to value. Baseline: account login + email/phone verification. High-value assignment/filing authorization: government ID check or knowledge-based authentication via provider, plus passkey/WebAuthn or authenticator MFA. Record proofing method, not raw ID images in the IP vault.
3. **Document integrity:** exact document hash shown to signer; signature binds to that hash. Any change after signing creates a new version requiring re-sign. Tamper-evident seal (provider certificate or PAdES/CAdES equivalent) on final PDF.
4. **Attribution:** signature event records signer identity, authentication method, IP/device, timestamp, document hash, consent record, and audit trail. Typed name, drawn signature, or click-to-sign are all acceptable if intent/attribution are clear; cryptographic passkey signature is preferred where available.
5. **Retention + access:** signed record + audit certificate stored in legal vault, exportable, reproducible accurately for the retention period. Signer receives copy/link.
6. **Agent countersignature:** after human e-sign, agent countersigns provenance event containing: document hash, human signature event ID, artifact_id, scope granted. Countersignature attests receipt/preparation lineage only; it does not co-sign the legal act.

Documents signed this way: human conception attestation, human-parts/authorship statement, assignment human → LLC, strategy decision (secret/patent/defensive/open-source), scoped agent authorization, contractor/contributor assignment or CLA, trademark ownership/control statement for internal packet.

### 14.3 Scoped agent authorization (the “on behalf of” grant)

Human e-signs a scoped authorization; agent operates only inside it. Example grant record:

```yaml
authorization_id: auth_...
principal: natural-person-id | llc-id
agent_sid: sid:...
agent_npub: npub1...
instance: HelixMain | Techgnosis | NostLink
scope:
  - create_patterns
  - sign_provenance
  - search_prior_art_and_clearance
  - draft_patent_trademark_copyright_packets
  - prepare_filing_ready_packet
  - track_deadlines_and_office_actions
limits:
  max_spend_usd: 0            # fees require separate human approval + human payment
  public_disclosure: forbidden_without_per_artifact_approval
  defensive_publication: forbidden_without_per_artifact_approval
  government_signature: forbidden
  uspto_account_access: forbidden
  assign_or_license_rights: forbidden
  represent_as_inventor_author_applicant: forbidden
valid_from: ISO-8601
valid_until: ISO-8601 | until_revoked
revocation: principal may revoke anytime; revocation event signed by human, countersigned by agent, effective immediately for new acts
human_esign_event_id: ...
document_hash: sha256:...
```

Enforcement: signing service checks authorization + artifact gate state before agent signs provenance or marks packet `ready_to_file`. Expired/revoked/out-of-scope = hard stop, logged.

### 14.4 Government filing signature (USPTO)

- Patent declaration/oath, ADS, trademark application/verified statement, statements of use, office-action responses: signed personally by inventor/applicant/authorized attorney with their own USPTO.gov account and S-signature format where applicable. Attorney must be authorized practitioner of record where representation is required.
- Agent prepares final packet + checklist + fee estimate; human/attorney reviews, personally signs, submits, pays. Agent logs receipt/serial number hash afterward from human-provided confirmation.
- Never: agent holds USPTO credentials, shares human account, types human S-signature, auto-submits, or pays fees. Account sharing and improper signatures can void filings and trigger discipline.
- Copyright Office registration similarly: human claimant/author information truthful, AI material disclosed/excluded as required; agent prepares, human submits.

### 14.5 Revocation, rotation, disputes

- Principal revokes authorization or SID/npub grant: signed revocation event, immediate effect, verifier flags later agent signatures as unauthorized.
- Key compromise: rotate npub, publish rotation/revocation, mark disputed window, re-anchor hashes of unaffected artifacts.
- Human e-sign dispute: audit trail + identity proofing + document hash decide attribution; preserve provider certificate.
- Assignment recorded with USPTO only by human/attorney; internal signed assignment is effective between parties, recordation protects against later purchasers.

### 14.6 Acceptance tests (additions)

- Packet cannot reach `ready_to_file` without: human conception/ownership e-signature event, assignment status, scoped authorization covering preparation, and named human/attorney government signer.
- Agent signature alone never satisfies conception, assignment, authorization, or filing gates.
- Revoked/expired authorization blocks new agent provenance signatures for filing packets and logs the attempt.
- Changing one byte after human e-sign invalidates signature-to-hash match and requires re-sign.
- Audit bundle exports: document, hash, consent, identity-proofing method, signature certificate, agent countersignature event, authorization scope, revocation status at signing time.
