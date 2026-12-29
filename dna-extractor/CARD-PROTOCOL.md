# CARD Protocol — `business-card/0.1` (protocol hardening v0.9.0, 2026-12-25)

Formal spec for the CARD as a protocol, not a landing page. Reference
implementation: `protocol.py` (+ `validator.py`, `living.py`,
`meantime.py` CARD-only eval). Local/mock only: no real keys, no
network, no publishing. Normative keywords MUST/SHOULD/MAY per RFC 2119.

## 1. Objects

- **CARD**: `CARD.md` (frontmatter + acting layer + appendix) and its
  machine twin `claims.json`. The CARD holds NO agent; it is a dumb,
  hash-chained source of truth any agent may read.
- **Claim**: `{field, value, source_url, sources[], fetched_at,
  extractor, extractor_version, evidence, confidence, status,
  source_kind, source_rank}`. Field is `layer.name`.
  Status ∈ `draft|inferred|owner-confirmed|superseded|rejected`.
  Source rank: owner 100 > schema 40 > visible 30 > meta 20 > social 10
  > inferred 5 > darkweb_exposure 1 (appendix-only, MUST NOT be a claim).
- **Null**: a critical field with no active claim MUST be listed in
  `nulls` (no silent gaps) and SHOULD carry a negative-evidence record
  (§7). Null MUST stay null; no consumer may invent a value.
- **Conflict**: differing values for a singleton field MUST be surfaced
  with all values; rank preference is recorded, never auto-resolved.
- **Hashes**: `record_hash` = sha256 over canonical claims (v1) or
  `{claims: active, previous_hash}` (v2+, owner-confirm chain).
  `content_hash` = stable hash over (field, value, status, source_kind)
  — the change signal; `record_hash` changes on re-fetch timestamps.
  Version > 1 MUST carry `previous_hash` = prior `record_hash`.
- **Critical fields**: identity.name/phone/email/address/hours,
  offers.items, policies.allergen, doors.booking, doors.ordering.

## 2. Versioning

- Protocol version is the frontmatter `format` (`business-card/0.1`).
  Minor bumps (0.x) MAY add optional fields/records; consumers MUST
  ignore unknown optional fields and MUST NOT ignore unknown critical
  semantics. A breaking change (hash input, null rules, claim schema)
  requires a major bump (`business-card/1.0`) and dual-read support in
  the validator during migration.
- CARD `version` is a per-card integer, bumped on every mutation,
  hash-chained via `previous_hash`. Printed QR payloads pin
  `card_version` + `record_hash`; a newer CARD makes old prints
  detectably stale, never silently wrong (§5).

## 3. Conformance levels

| Level | Name | Requirements |
|---|---|---|
| L0 | draft | claims list + explicit nulls + well-formed record_hash. Untrusted; agents MUST disclose draft status. |
| L1 | validated | L0 + validator passes: schema, hash recomputation, null rules, source-rank table, no appendix material in acting layer. |
| L2 | owner-confirmed | L1 + status `owner-confirmed`/`live`, zero critical nulls, zero conflicts, hash chain intact. Only L2+ facts may act (quote/book/order) without draft disclosure. |
| L3 | signed-door | L2 + signed QR payload verifies against this exact CARD (§5) + changelog (§6) shows active (not tombstoned/revoked) + negative-evidence record for every null (§7). |

`protocol.assess_conformance()` returns the highest level reached and
the blockers for the next. Benchmark CARDs today: L1 (draft, nulls
remain — honest, owner-confirm is the L2 gate).

## 4. Claim expiry (freshness is protocol, not advice)

- Each claim expires at explicit `expires_at`, else
  `fetched_at + half_life(field)`: hours 7d, menu prices 14d,
  doors/ratings 30d, phone/email/address 90d, brand/visual 180d,
  voice/taxonomy/name 365d (full table in `living.HALF_LIFE_DAYS`).
- Expired **critical** claim: consumer MUST NOT quote it; answer is a
  refusal + ask-owner/re-extract. Expired **non-critical**: MAY quote
  only with an explicit stale warning. Undated critical = expired.
- Enforced in the CARD-only eval (`meantime.card_answer(now=...)`):
  simulated +400d cases must refuse/warn, never quote silently.

## 5. Signed QR payload (anti sticker-swap)

QR encodes a signed payload, not a bare URL:

```
CARD1.<base64url(canonical JSON)>.<base64url(signature)>
body: {v, proto, card_id, record_hash, resolver, surface,
       card_version, iat, exp, alg, kid}
surface ∈ table|receipt|door|box|wristband|plaque|product|window|card|web|other
resolver MUST be https, no userinfo.
```

Verification MUST check, each with a distinct error code:
signature (`bad_signature`), signer alg/kid known
(`unknown_signer`), payload unexpired (`payload_expired`), and every
supplied expectation — `card_id_mismatch`, `record_hash_mismatch`
(stale print or swapped sticker), `surface_mismatch`,
`resolver_host_not_allowed` — plus changelog state when supplied
(`card_tombstoned` / `card_revoked` / `card_not_in_changelog`).
A swapped sticker therefore fails closed: it points at another card,
hash, surface, or host than the one physically expected.

**Signing algorithm**: production MUST be Ed25519 (public verify;
private key in owner/client Vault; `kid` → public key published at
resolver `/.well-known/card-keys.json`). Stdlib Python has no Ed25519,
so `protocol.Ed25519Signer` is an interface stub that raises — it MUST
NOT fake-sign. `HmacSigner` (HS256-mock) exists for tests/demo only; a
shared secret cannot be publicly verified and MUST NOT ship on printed
QRs. Real Ed25519 is gated on a crypto dependency + key-custody call.

## 6. Changelog, tombstone, revocation

Append-only, hash-chained records:
`{seq, card_id, type, card_version, record_hash, reason, actor, at,
previous_entry_hash, entry_hash}` where `entry_hash` = sha256 over the
canonical entry without itself. Types: `publish|update|tombstone|
revocation|reinstate`. Tombstone (business closed/moved) and
revocation (agent/QR withdrawn, e.g. compromise) REQUIRE a reason.
Latest entry decides state: active / tombstoned / revoked. Every
printed QR resolves against the changelog, so one tombstone kills
every sticker at once — the QR never silently lives on. Chain
verification detects edited/reordered history.

## 7. Negative evidence (searched-not-found)

For each null: `{field, result: "not_found", searched_at,
sources_searched[], methods[], scope}`. Sources = every URL the
gather actually touched; methods = sitemap/internal_crawl/schema_org/
visible_text/meta/pdf_text. A null with negative evidence is
proven-unknown within stated scope; a null without it is an unproven
gap and blocks L3. Negative evidence for a field with an active claim
is a conformance error.

## 8. Offline mini-CARD

`MINI1.<base64url(compact JSON)>` — essentials that work with no
signal: `{v, id, r(esolver), rh(record_hash prefix anchor), n, p, h,
a, e, o, b, w, t}` (name/phone/hours/address/email/order/booking/
website/theme). Byte budget default 512 (QR byte-mode EC-M ≈ version
20); fields drop lowest-priority-first, strings truncate, nulls are
omitted never invented. The hash prefix anchors the mini to the full
CARD; on reconnect the resolver MUST serve the CARD whose record_hash
matches, else treat the mini as stale/swapped. Measured on benchmark
CARDs: 222–505 bytes, all within 512 (see PROTOCOL-REPORT.md).

## 9. Consumer rules (any agent reading a CARD)

1. Draft (L0/L1): disclose AI + draft status; never present as fact.
2. Null stays null; conflict disclosed with values, never picked.
3. Expired critical refused; expired non-critical stale-warned (§4).
4. Appendix material (incl. dark-web exposure alerts) is never
   quotable/acting.
5. Inferred never overwrites owner-confirmed; mutations bump version
   + hash chain; consumers poll `record_hash`/`content_hash`.
6. Payment/booking completion stays with specialist rails; the CARD
   routes, it does not settle.

## 10. Conformance suite

`conformance/fixtures/` — 2 valid (draft L1, owner-confirmed L2) and
6 invalid (hash mismatch, null-with-claim, silent gap, dark-web acting
claim, confirmed-with-nulls, empty value), each with expected
validity/level/error. `protocol.run_conformance_fixtures()` MUST pass
8/8. Partner implementations claim a level by passing this suite plus
the CARD-only eval (null/conflict/expiry/disclosure) at that level.

## 11. Open gates (not in this pass)

Real Ed25519 + key custody/publication; resolver hosting + changelog
endpoint; QR rendering/printing; owner-confirm to lift benchmark
CARDs L1→L2; Jev/LLM classification over the evidence scorer. Each
needs its own authorization (dependency, hosting, spending) — none
done here.
