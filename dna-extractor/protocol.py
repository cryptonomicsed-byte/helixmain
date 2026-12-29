#!/usr/bin/env python3
"""CARD protocol hardening v0.9.0 — local/mock, stdlib only.

Implements the machine-checkable parts of CARD-PROTOCOL.md:
- conformance levels L0 draft / L1 validated / L2 owner-confirmed /
  L3 signed-door
- signed QR payload (hash + resolver + surface) with HMAC mock signer and
  an Ed25519 interface stub (no stdlib Ed25519; real key = later, gated)
- anti sticker-swap verification (card id / record hash / surface /
  resolver host / expiry / revocation must all match expectations)
- offline mini-CARD payload with byte budget + QR capacity estimate
- claim expiry enforcement (explicit expires_at, else fetched_at +
  living half-life) for CARD-only answering
- append-only hash-chained changelog with tombstone/revocation records
- negative evidence (searched-not-found) records for null fields
- conformance fixture runner (valid + invalid fixtures)

No network, no real keys, no spending/outreach/push. HMAC demo keys are
mock-only: a shared secret cannot be verified by the public, so
production QR signing must be Ed25519 (public verify) — interface here,
implementation gated on a crypto dependency + key custody decision.
"""
from __future__ import annotations
import base64, hashlib, hmac, json, re, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import urlparse
sys.path.insert(0, str(Path(__file__).parent))
import living
import validator as _validator

VERSION = "0.9.0"
PROTOCOL = "business-card/0.1"
QR_PREFIX = "CARD1"
MINI_PREFIX = "MINI1"
SURFACES = {"table", "receipt", "door", "box", "wristband", "plaque",
            "product", "window", "card", "web", "other"}
CRITICAL = set(_validator.CRITICAL)
HASH_RE = re.compile(r"^sha256:[0-9a-f]{64}$")

CONFORMANCE_LEVELS = {
    0: "draft — claims + explicit nulls + record_hash present; untrusted",
    1: "validated — validator passes (schema, hash recompute, null rules)",
    2: "owner-confirmed — status owner-confirmed/live, zero critical "
       "nulls/conflicts, hash chain intact",
    3: "signed-door — L2 + signed QR verifies against this CARD + "
       "changelog shows not tombstoned/revoked + negative evidence "
       "present for every null",
}


def _canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      default=str).encode()


def _b64e(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def _b64d(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def _parse_ts(s):
    try:
        dt = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except Exception:
        return None


# ------------------------------------------------------------------ signers
class HmacSigner:
    """Mock signer. Demo/shared-secret only — NOT public-verifiable."""
    alg = "HS256-mock"

    def __init__(self, key: bytes, kid: str = "mock-hmac-1"):
        if not key:
            raise ValueError("empty key")
        self._key, self.kid = key, kid

    def sign(self, msg: bytes) -> bytes:
        return hmac.new(self._key, msg, hashlib.sha256).digest()

    def verify(self, msg: bytes, sig: bytes) -> bool:
        return hmac.compare_digest(self.sign(msg), sig)


class Ed25519Signer:
    """Interface stub. Production QR signing: Ed25519, public verify,
    private key in owner/client Vault, kid -> public key at resolver
    /.well-known/card-keys.json. Needs a crypto dependency (not stdlib)
    + key-custody decision; raises until then. Never fake-sign."""
    alg = "Ed25519"

    def __init__(self, kid: str = "ed25519-1", private_key=None,
                 public_key=None):
        self.kid = kid
        self._priv, self._pub = private_key, public_key

    def sign(self, msg: bytes) -> bytes:
        raise NotImplementedError(
            "Ed25519 signing gated: crypto dependency + Vault key custody")

    def verify(self, msg: bytes, sig: bytes) -> bool:
        raise NotImplementedError(
            "Ed25519 verify gated: crypto dependency + published kid key")


# --------------------------------------------------------------- signed QR
def make_qr_payload(*, card_id, record_hash, resolver, surface, signer,
                    version=1, issued_at=None, ttl_days=365):
    """CARD1.<b64url canonical json>.<b64url sig>. Payload carries the
    CARD hash + resolver + surface, not just a URL: a swapped sticker
    points at a different card/hash/surface and fails verification."""
    if surface not in SURFACES:
        raise ValueError(f"surface {surface!r} not in {sorted(SURFACES)}")
    if not HASH_RE.match(record_hash or ""):
        raise ValueError("record_hash must be sha256:<64 hex>")
    u = urlparse(resolver)
    if u.scheme != "https" or not u.netloc or u.username:
        raise ValueError("resolver must be https URL without userinfo")
    issued = issued_at or datetime.now(timezone.utc)
    body = {"v": 1, "proto": PROTOCOL, "card_id": card_id,
            "record_hash": record_hash, "resolver": resolver,
            "surface": surface, "card_version": int(version),
            "iat": issued.isoformat(),
            "exp": (issued + timedelta(days=ttl_days)).isoformat(),
            "alg": signer.alg, "kid": signer.kid}
    raw = _canon(body)
    return f"{QR_PREFIX}.{_b64e(raw)}.{_b64e(signer.sign(raw))}"


def decode_qr_payload(payload: str):
    parts = str(payload).split(".")
    if len(parts) != 3 or parts[0] != QR_PREFIX:
        raise ValueError("not a CARD1 payload")
    return json.loads(_b64d(parts[1])), _b64d(parts[1]), _b64d(parts[2])


def verify_qr_payload(payload, verifier, *, expected_card_id=None,
                      expected_record_hash=None, expected_surface=None,
                      allowed_resolver_hosts=None, now=None,
                      changelog=None):
    """Anti sticker-swap: every expectation supplied must match, the
    signature must verify, payload must be unexpired, and (if a
    changelog is supplied) the CARD must not be tombstoned/revoked.
    Returns {valid, errors[], body} — errors are distinct codes."""
    errors = []
    try:
        body, raw, sig = decode_qr_payload(payload)
    except Exception as e:
        return {"valid": False, "errors": [f"malformed_payload: {e}"],
                "body": None}
    if body.get("alg") != verifier.alg or body.get("kid") != verifier.kid:
        errors.append("unknown_signer: alg/kid mismatch")
    else:
        try:
            if not verifier.verify(raw, sig):
                errors.append("bad_signature")
        except NotImplementedError as e:
            errors.append(f"verifier_unavailable: {e}")
    now = now or datetime.now(timezone.utc)
    exp = _parse_ts(body.get("exp"))
    if exp is None or exp <= now:
        errors.append("payload_expired")
    if expected_card_id and body.get("card_id") != expected_card_id:
        errors.append("card_id_mismatch: sticker may be swapped")
    if expected_record_hash and body.get("record_hash") != expected_record_hash:
        errors.append("record_hash_mismatch: QR does not match this CARD "
                      "version (stale print or swapped sticker)")
    if expected_surface and body.get("surface") != expected_surface:
        errors.append("surface_mismatch: QR printed for another surface")
    host = urlparse(body.get("resolver", "")).netloc
    if allowed_resolver_hosts and host not in allowed_resolver_hosts:
        errors.append(f"resolver_host_not_allowed: {host}")
    if changelog is not None:
        st = changelog_status(changelog, body.get("card_id"))
        if st["state"] in ("tombstoned", "revoked"):
            errors.append(f"card_{st['state']}: {st.get('reason') or ''}")
        elif st["state"] == "unknown":
            errors.append("card_not_in_changelog")
    return {"valid": not errors, "errors": errors, "body": body}


# ------------------------------------------------------------ offline mini
# Byte-mode QR capacities (error-correction M), selected versions.
QR_CAPACITY_M = {5: 84, 10: 213, 15: 415, 20: 666, 25: 1063, 30: 1516,
                 40: 2331}
_MINI_FIELDS = [  # (claim field, compact key, max chars) priority order
    ("identity.name", "n", 48), ("identity.phone", "p", 20),
    ("identity.hours", "h", 64), ("identity.address", "a", 72),
    ("identity.email", "e", 48), ("doors.ordering", "o", 64),
    ("doors.booking", "b", 64), ("doors.website", "w", 64),
    ("visual.theme_color", "t", 8),
]


def _best(doc, field):
    cands = [c for c in doc.get("claims", []) if c.get("field") == field
             and c.get("status") not in ("superseded", "rejected")]
    return max(cands, key=lambda c: (c.get("source_rank", 0),
                                     c.get("confidence", 0))) if cands else None


def build_mini_card(doc, *, card_id, resolver, budget_bytes=512):
    """Offline mini-CARD: signed-hash-anchored essentials that fit a QR
    byte budget, fields dropped lowest-priority-first, nulls omitted
    (never invented). Full CARD stays online at the resolver."""
    mini = {"v": 1, "id": card_id, "r": resolver,
            "rh": (doc.get("record_hash") or "")[7:23]}  # hash prefix anchor
    included, dropped = [], []
    for field, key, cap in _MINI_FIELDS:
        c = _best(doc, field)
        if c is None:
            continue
        val = c["value"]
        if isinstance(val, dict):
            val = val.get("url") or json.dumps(val, sort_keys=True)
        mini[key] = str(val)[:cap]
        included.append(field)
        payload = f"{MINI_PREFIX}.{_b64e(_canon(mini))}"
        if len(payload.encode()) > budget_bytes:
            del mini[key]
            included.remove(field)
            dropped.append(field)
    payload = f"{MINI_PREFIX}.{_b64e(_canon(mini))}"
    size = len(payload.encode())
    qr_version = next((v for v, cap in sorted(QR_CAPACITY_M.items())
                       if size <= cap), None)
    return {"payload": payload, "bytes": size, "budget_bytes": budget_bytes,
            "within_budget": size <= budget_bytes,
            "qr_version_ec_m": qr_version,
            "included_fields": included, "dropped_for_budget": dropped,
            "mini": mini}


# ------------------------------------------------------------- claim expiry
def claim_expires_at(claim):
    """Explicit expires_at wins; else fetched_at + half-life (the stale
    threshold from living.py). None = cannot date -> treated expired
    for critical fields, unknown-age for the rest."""
    explicit = _parse_ts(claim.get("expires_at"))
    if explicit:
        return explicit
    fetched = _parse_ts(claim.get("fetched_at"))
    if fetched is None:
        return None
    return fetched + timedelta(days=living.half_life(claim.get("field", "")))


def claim_expired(claim, now=None):
    now = now or datetime.now(timezone.utc)
    exp = claim_expires_at(claim)
    if exp is None:
        return claim.get("field") in CRITICAL
    return exp <= now


# --------------------------------------------------------- changelog records
CHANGELOG_TYPES = {"publish", "update", "tombstone", "revocation",
                   "reinstate"}


def changelog_append(entries, *, card_id, entry_type, version,
                     record_hash, reason=None, actor="owner", at=None):
    if entry_type not in CHANGELOG_TYPES:
        raise ValueError(f"entry_type {entry_type!r} unknown")
    if entry_type in ("tombstone", "revocation") and not reason:
        raise ValueError(f"{entry_type} requires a reason")
    prev = entries[-1]["entry_hash"] if entries else None
    entry = {"seq": len(entries) + 1, "card_id": card_id,
             "type": entry_type, "card_version": int(version),
             "record_hash": record_hash, "reason": reason, "actor": actor,
             "at": (at or datetime.now(timezone.utc)).isoformat(),
             "previous_entry_hash": prev}
    entry["entry_hash"] = "sha256:" + hashlib.sha256(_canon(entry)).hexdigest()
    return entries + [entry]


def verify_changelog(entries):
    errors, prev = [], None
    for i, e in enumerate(entries):
        if e.get("seq") != i + 1:
            errors.append(f"seq gap at index {i}")
        if e.get("previous_entry_hash") != prev:
            errors.append(f"chain break at seq {e.get('seq')}")
        body = {k: v for k, v in e.items() if k != "entry_hash"}
        expect = "sha256:" + hashlib.sha256(_canon(body)).hexdigest()
        if e.get("entry_hash") != expect:
            errors.append(f"entry_hash mismatch at seq {e.get('seq')}")
        if e.get("type") not in CHANGELOG_TYPES:
            errors.append(f"unknown type at seq {e.get('seq')}")
        prev = e.get("entry_hash")
    return {"valid": not errors, "errors": errors, "entries": len(entries)}


def changelog_status(entries, card_id):
    mine = [e for e in entries if e.get("card_id") == card_id]
    if not mine:
        return {"state": "unknown", "card_id": card_id}
    last = mine[-1]
    state = {"publish": "active", "update": "active",
             "reinstate": "active", "tombstone": "tombstoned",
             "revocation": "revoked"}[last["type"]]
    return {"state": state, "card_id": card_id, "seq": last["seq"],
            "card_version": last["card_version"],
            "record_hash": last["record_hash"], "reason": last.get("reason"),
            "at": last["at"]}


# --------------------------------------------------------- negative evidence
def negative_evidence(doc, *, searched_at=None, methods=None):
    """Searched-not-found records: a null becomes proven-unknown with
    scope, instead of a silent gap. Sources = every source URL the
    gather actually touched (claim sources + gate seed)."""
    sources = sorted({s for c in doc.get("claims", [])
                      for s in (c.get("sources") or [c.get("source_url")])
                      if s})
    if doc.get("url"):
        sources = sorted(set(sources) | {doc["url"]})
    at = (searched_at or datetime.now(timezone.utc)).isoformat()
    return [{"field": f, "result": "not_found", "searched_at": at,
             "sources_searched": sources,
             "methods": methods or ["sitemap", "internal_crawl",
                                    "schema_org", "visible_text",
                                    "meta", "pdf_text"],
             "scope": "public same-host pages within gather caps"}
            for f in doc.get("nulls", [])]


def validate_negative_evidence(doc, records):
    errors = []
    present = {c["field"] for c in doc.get("claims", [])
               if c.get("status") not in ("superseded", "rejected")}
    seen = set()
    for r in records or []:
        f = r.get("field")
        seen.add(f)
        if f in present:
            errors.append(f"{f}: negative evidence but active claim exists")
        if r.get("result") != "not_found":
            errors.append(f"{f}: result must be not_found")
        if not r.get("sources_searched"):
            errors.append(f"{f}: sources_searched empty (unproven null)")
        if _parse_ts(r.get("searched_at")) is None:
            errors.append(f"{f}: searched_at missing/unparseable")
    for f in doc.get("nulls", []):
        if f not in seen:
            errors.append(f"{f}: null without negative-evidence record")
    return {"valid": not errors, "errors": errors,
            "records": len(records or [])}


# -------------------------------------------------------------- conformance
def assess_conformance(doc, frontmatter=None, *, qr_payload=None,
                       verifier=None, changelog=None, now=None):
    """Highest conformance level reached + what blocks the next one."""
    fm = frontmatter or {}
    blockers = []
    if not isinstance(doc.get("claims"), list) or "nulls" not in doc \
            or not HASH_RE.match(doc.get("record_hash") or ""):
        return {"level": -1, "label": "non-conformant",
                "blockers": ["L0: claims/nulls/record_hash missing"]}
    level = 0
    v = _validator.validate(doc, fm)
    if v["valid"]:
        level = 1
    else:
        blockers += [f"L1: {e}" for e in v["errors"]]
        return {"level": level, "label": CONFORMANCE_LEVELS[level],
                "blockers": blockers}
    status = fm.get("status") or doc.get("status")
    if status in ("owner-confirmed", "live") and not doc.get("nulls") \
            and not doc.get("conflicts"):
        level = 2
    else:
        blockers.append(f"L2: status={status!r}, "
                        f"nulls={len(doc.get('nulls', []))}, "
                        f"conflicts={len(doc.get('conflicts', []))}")
        return {"level": level, "label": CONFORMANCE_LEVELS[level],
                "blockers": blockers}
    neg = validate_negative_evidence(
        doc, doc.get("negative_evidence") or negative_evidence(doc))
    qr_ok, qr_errors = False, ["no signed QR payload supplied"]
    if qr_payload and verifier:
        r = verify_qr_payload(
            qr_payload, verifier, expected_card_id=fm.get("id"),
            expected_record_hash=doc.get("record_hash"), now=now,
            changelog=changelog)
        qr_ok, qr_errors = r["valid"], r["errors"]
    if qr_ok and neg["valid"] and changelog is not None:
        level = 3
    else:
        if not qr_ok:
            blockers += [f"L3 QR: {e}" for e in qr_errors]
        if not neg["valid"]:
            blockers += [f"L3 negative-evidence: {e}" for e in neg["errors"]]
        if changelog is None:
            blockers.append("L3: no changelog supplied")
    return {"level": level, "label": CONFORMANCE_LEVELS[level],
            "blockers": blockers}


def run_conformance_fixtures(fixtures_dir):
    """Each fixture: {name, expected:{valid, level?, error_contains?},
    doc, frontmatter}. Valid fixtures must reach >= expected level;
    invalid must fail validation with the named error."""
    results = []
    for f in sorted(Path(fixtures_dir).glob("*.json")):
        fx = json.loads(f.read_text())
        exp = fx["expected"]
        v = _validator.validate(fx["doc"], fx.get("frontmatter") or {})
        conf = assess_conformance(fx["doc"], fx.get("frontmatter") or {})
        ok = v["valid"] == exp["valid"]
        if exp.get("level") is not None:
            ok = ok and conf["level"] == exp["level"]
        if exp.get("error_contains"):
            ok = ok and any(exp["error_contains"] in e for e in v["errors"])
        results.append({"fixture": f.name, "passed": ok,
                        "valid": v["valid"], "level": conf["level"],
                        "errors": v["errors"][:3]})
    return {"passed": all(r["passed"] for r in results),
            "fixtures": len(results), "results": results}
