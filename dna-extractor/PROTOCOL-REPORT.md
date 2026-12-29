# CARD protocol hardening report — v0.9.0 (2026-12-25)

Local/mock only. Spec: `CARD-PROTOCOL.md`; implementation:
`protocol.py`; fixtures: `conformance/fixtures/` (8).

## Built
- **Formal spec** `CARD-PROTOCOL.md`: objects, versioning (protocol
  minor/major rules + per-card hash chain), conformance L0 draft /
  L1 validated / L2 owner-confirmed / L3 signed-door, consumer rules.
- **Signed QR payload** `CARD1.<b64 body>.<b64 sig>`: card_id +
  record_hash + resolver + surface + card_version + iat/exp + alg/kid.
  Verify = signature, signer, expiry, card/hash/surface/resolver-host
  expectations, changelog state — distinct error codes, sticker-swap
  fails closed. HMAC mock signer for tests; Ed25519 interface stub
  raises (stdlib has none; production MUST be Ed25519 public-verify,
  gated on crypto dep + Vault key custody — never fake-signed).
- **Offline mini-CARD** `MINI1.…` 512-byte budget, priority drop,
  nulls omitted, record_hash prefix anchor, QR EC-M version estimate.
- **Claim expiry enforced in CARD-only eval**: expired critical ->
  refusal, expired non-critical -> stale warning. Eval now
  114/114 (was 99/99 before
  expiry cases).
- **Changelog/tombstone/revocation**: append-only hash-chained
  entries, reason required for tombstone/revocation, latest state
  wins, QR verify consults it; tamper breaks chain (tested).
- **Negative evidence**: searched-not-found record per null with
  sources/methods/scope; missing record blocks L3.
- **Conformance suite**: 8 fixtures (2 valid L1/L2,
  6 invalid) — all pass.

## Benchmark CARDs under the protocol
| card | level | mini bytes | QR EC-M | neg-evidence/nulls | dropped for budget |
|---|---|---:|---|---:|---|
| collette | L1 | 460 | v20 | 4/4 | — |
| kn-premier-realty | L1 | 222 | v15 | 8/8 | — |
| maracana-barbers | L1 | 461 | v20 | 4/4 | doors.website |
| marios-pizza-orlando | L1 | 480 | v20 | 2/2 | doors.ordering, doors.website |
| nostlink | L1 | 238 | v15 | 8/8 | — |
| orlando-museum-of-art | L1 | 505 | v20 | 4/4 | — |

All six L1: validated drafts, L2 blocked on owner-confirm
(nulls/conflicts), exactly the honest gate. Minis 222–505 bytes, all
within the 512 budget.

## Honest limits / next gates
HMAC is mock-only (not public-verifiable — must not print). Ed25519,
resolver hosting, changelog endpoint, QR rendering, and lifting any
CARD to L2/L3 need separate authorization (dependency, hosting,
owner-confirm). Nothing published, signed with a real key, or sent.
