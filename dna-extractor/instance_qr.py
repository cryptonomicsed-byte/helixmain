#!/usr/bin/env python3
"""Instance QR — static parent CARD, ephemeral signed child (local mock).

Implements CARD Bible Chapter 8A / protocol shape:
INST1.<b64url canonical JSON>.<b64url signature>

The static parent QR names a CARD; the agent/machine mints a fresh child
per purchase/rental/session/delivery/visit/ticket/loan. The child is a
capability (grants), not a link and not a new CARD: no DNA, no agent, no
money/card numbers/personal data — amounts live on specialist rails and
are referenced, never carried.

Parent-child hash chain:
  instance_hash = sha256(parent_record_hash || instance_id ||
                         canonical(record) || prev_instance_hash?)

Expiry is mandatory and grant-capped; one-time grants (unlock, return)
burn their nonce on redemption (screenshot replay -> nonce_spent);
optional session binding makes forwarded screenshots worthless.
Revocation is layered: instance, or parent tombstone/revocation via the
protocol changelog (warranty grant may explicitly survive tombstone).

Mock only: HMAC signer from protocol.py (not public-verifiable, must not
print); production needs Ed25519 + key custody + hosted resolver/nonce
registry. No network, no real keys, no payment settlement here.
"""
from __future__ import annotations
import hashlib, json, re, secrets, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import urlparse
sys.path.insert(0, str(Path(__file__).parent))
import protocol as pr

VERSION = "0.1.0-mock"
PREFIX = "INST1"
KINDS = {"purchase", "rental", "session", "delivery", "visit",
         "ticket", "loan"}
GRANTS = {"receipt", "unlock", "return", "warranty", "dispute",
          "session"}
ONE_TIME_GRANTS = {"unlock", "return"}
# Mandatory short expiry, capped by the shortest-lived grant held.
GRANT_MAX_TTL_SECONDS = {
    "unlock": 3600,                 # minutes-scale door
    "session": 24 * 3600,
    "return": 30 * 24 * 3600,
    "receipt": 90 * 24 * 3600,
    "dispute": 90 * 24 * 3600,
    "warranty": 10 * 365 * 24 * 3600,  # deliberate long-lived child
}
# Money/personal data never enters QR or instance record body.
FORBIDDEN_KEYS = {"amount", "total", "price", "card_number", "pan",
                  "cvv", "password", "secret", "token", "private_key",
                  "nsec", "ssn", "email", "phone", "name", "address"}


def _check_record(obj, path="record"):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in FORBIDDEN_KEYS:
                raise ValueError(
                    f"{path}.{k}: money/personal/secret data forbidden in "
                    "instance record (reference the rail instead)")
            _check_record(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _check_record(v, f"{path}[{i}]")
    elif isinstance(obj, str) and obj.startswith("nsec1"):
        raise ValueError(f"{path}: nsec forbidden")


def instance_hash(parent_record_hash, instance_id, record,
                  prev_instance_hash=None):
    material = b"||".join([
        parent_record_hash.encode(), instance_id.encode(),
        pr._canon(record or {}),
        (prev_instance_hash or "").encode()])
    return "sha256:" + hashlib.sha256(material).hexdigest()


def mint_instance(*, parent_card_id, parent_record_hash, kind, grants,
                  resolver, signer, record=None, instance_id=None,
                  surface="other", ttl_seconds=None, issued_at=None,
                  nonce=None, session_binding=None,
                  prev_instance_hash=None,
                  warranty_survives_tombstone=False):
    """Mint a signed child instance QR payload. Returns
    {payload, body, record}. Does not register/redeem — see registry."""
    if kind not in KINDS:
        raise ValueError(f"kind {kind!r} not in {sorted(KINDS)}")
    grants = sorted(set(grants or []))
    if not grants or not set(grants) <= GRANTS:
        raise ValueError(f"grants must be non-empty subset of {sorted(GRANTS)}")
    if "warranty" in grants and set(grants) & {"unlock", "session"}:
        raise ValueError("warranty child carries read/claim grants only, "
                         "never unlock/session")
    if not pr.HASH_RE.match(parent_record_hash or ""):
        raise ValueError("parent_record_hash must be sha256:<64 hex>")
    if prev_instance_hash and not pr.HASH_RE.match(prev_instance_hash):
        raise ValueError("prev_instance_hash must be sha256:<64 hex>")
    u = urlparse(resolver)
    if u.scheme != "https" or not u.netloc or u.username:
        raise ValueError("resolver must be https URL without userinfo")
    record = record or {}
    _check_record(record)
    cap = min(GRANT_MAX_TTL_SECONDS[g] for g in grants)
    ttl = cap if ttl_seconds is None else int(ttl_seconds)
    if ttl <= 0:
        raise ValueError("expiry is mandatory: ttl_seconds must be > 0")
    if ttl > cap:
        raise ValueError(f"ttl {ttl}s exceeds grant cap {cap}s for {grants}")
    issued = issued_at or datetime.now(timezone.utc)
    iid = instance_id or ("inst_" + secrets.token_hex(8))
    body = {"v": 1, "proto": pr.PROTOCOL,
            "parent_card_id": parent_card_id,
            "parent_record_hash": parent_record_hash,
            "instance_id": iid,
            "instance_hash": instance_hash(parent_record_hash, iid,
                                           record, prev_instance_hash),
            "prev_instance_hash": prev_instance_hash,
            "kind": kind, "surface": surface, "resolver": resolver,
            "grants": grants,
            "iat": issued.isoformat(),
            "exp": (issued + timedelta(seconds=ttl)).isoformat(),
            "nonce": nonce or secrets.token_hex(16),
            "session_binding": session_binding,
            "warranty_survives_tombstone": bool(
                warranty_survives_tombstone and "warranty" in grants),
            "alg": signer.alg, "kid": signer.kid}
    raw = pr._canon(body)
    payload = f"{PREFIX}.{pr._b64e(raw)}.{pr._b64e(signer.sign(raw))}"
    return {"payload": payload, "body": body, "record": record}


def decode_instance(payload):
    parts = str(payload).split(".")
    if len(parts) != 3 or parts[0] != PREFIX:
        raise ValueError("not an INST1 payload")
    return json.loads(pr._b64d(parts[1])), pr._b64d(parts[1]), \
        pr._b64d(parts[2])


def verify_instance(payload, verifier, *, grant=None,
                    expected_parent_card_id=None,
                    expected_parent_record_hash=None, record=None,
                    session_binding=None, now=None, registry=None,
                    changelog=None):
    """Fail-closed verification with distinct error codes (Bible 8A.4):
    malformed_payload, unknown_signer, bad_signature, instance_expired,
    parent_mismatch, parent_hash_mismatch, instance_hash_mismatch,
    grant_not_held, nonce_spent, instance_revoked, unknown_instance,
    session_binding_mismatch, parent_tombstoned, parent_revoked."""
    errors = []
    try:
        body, raw, sig = decode_instance(payload)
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
    exp = pr._parse_ts(body.get("exp"))
    if exp is None or exp <= now:
        errors.append("instance_expired")
    if expected_parent_card_id and \
            body.get("parent_card_id") != expected_parent_card_id:
        errors.append("parent_mismatch: child of another CARD")
    if expected_parent_record_hash and \
            body.get("parent_record_hash") != expected_parent_record_hash:
        errors.append("parent_hash_mismatch: parent CARD version moved")
    if record is not None:
        expect = instance_hash(body.get("parent_record_hash", ""),
                               body.get("instance_id", ""), record,
                               body.get("prev_instance_hash"))
        if expect != body.get("instance_hash"):
            errors.append("instance_hash_mismatch: record tampered")
    if grant and grant not in (body.get("grants") or []):
        errors.append(f"grant_not_held: {grant}")
    bound = body.get("session_binding")
    if bound and bound != session_binding:
        errors.append("session_binding_mismatch: forwarded screenshot")
    if registry is not None:
        errors += registry._state_errors(body, grant)
    if changelog is not None:
        st = pr.changelog_status(changelog, body.get("parent_card_id"))
        if st["state"] in ("tombstoned", "revoked"):
            survives = body.get("warranty_survives_tombstone") and \
                set(body.get("grants") or []) <= {"warranty", "receipt",
                                                  "dispute"}
            if not survives:
                errors.append(f"parent_{st['state']}")
    return {"valid": not errors, "errors": errors, "body": body}


class InstanceRegistry:
    """In-memory mock of the resolver-side nonce/state registry.
    Production: hosted, durable, per-parent velocity caps (owner policy).
    State entries hash-chain per instance (paid -> dispensed -> closed)."""

    def __init__(self):
        self._instances = {}   # instance_id -> {body, record, revoked}
        self._spent_nonces = set()
        self._state_log = {}   # instance_id -> [entries]

    def register(self, minted):
        body = minted["body"]
        if body["instance_id"] in self._instances:
            raise ValueError("instance_id already registered")
        self._instances[body["instance_id"]] = {
            "body": body, "record": minted.get("record") or {},
            "revoked": False}
        self._state_log[body["instance_id"]] = []
        return body["instance_id"]

    def mint(self, **kw):
        minted = mint_instance(**kw)
        self.register(minted)
        return minted

    def revoke(self, instance_id):
        if instance_id not in self._instances:
            raise KeyError(instance_id)
        self._instances[instance_id]["revoked"] = True

    def _state_errors(self, body, grant):
        rec = self._instances.get(body.get("instance_id"))
        if rec is None:
            return ["unknown_instance: not in registry"]
        errors = []
        if rec["revoked"]:
            errors.append("instance_revoked")
        if rec["body"].get("instance_hash") != body.get("instance_hash"):
            errors.append("instance_hash_mismatch: registry record differs")
        if grant in ONE_TIME_GRANTS and \
                body.get("nonce") in self._spent_nonces:
            errors.append("nonce_spent")
        return errors

    def append_state(self, instance_id, state, *, at=None, note=None):
        if instance_id not in self._instances:
            raise KeyError(instance_id)
        log = self._state_log[instance_id]
        prev = log[-1]["entry_hash"] if log else \
            self._instances[instance_id]["body"]["instance_hash"]
        entry = {"seq": len(log) + 1, "instance_id": instance_id,
                 "state": state, "note": note,
                 "at": (at or datetime.now(timezone.utc)).isoformat(),
                 "previous_entry_hash": prev}
        entry["entry_hash"] = "sha256:" + \
            hashlib.sha256(pr._canon(entry)).hexdigest()
        log.append(entry)
        return entry

    def state_log(self, instance_id):
        return list(self._state_log.get(instance_id, []))

    def verify_state_log(self, instance_id):
        log = self._state_log.get(instance_id, [])
        prev = self._instances[instance_id]["body"]["instance_hash"] \
            if instance_id in self._instances else None
        for i, e in enumerate(log):
            body = {k: v for k, v in e.items() if k != "entry_hash"}
            if e.get("seq") != i + 1 or \
                    e.get("previous_entry_hash") != prev or \
                    e.get("entry_hash") != "sha256:" + \
                    hashlib.sha256(pr._canon(body)).hexdigest():
                return {"valid": False, "at_seq": e.get("seq")}
            prev = e["entry_hash"]
        return {"valid": True, "entries": len(log)}

    def redeem(self, payload, verifier, *, grant, session_binding=None,
               now=None, changelog=None, state=None):
        """Verify + exercise a grant. One-time grants burn the nonce;
        reusable grants (receipt/dispute/warranty/session) may redeem
        until expiry. Appends a hash-chained state entry on success."""
        r = verify_instance(payload, verifier, grant=grant,
                            session_binding=session_binding, now=now,
                            registry=self, changelog=changelog)
        if not r["valid"]:
            return {"redeemed": False, "errors": r["errors"],
                    "body": r["body"]}
        body = r["body"]
        burned = grant in ONE_TIME_GRANTS
        if burned:
            self._spent_nonces.add(body["nonce"])
        entry = self.append_state(
            body["instance_id"], state or f"redeemed:{grant}", at=now)
        return {"redeemed": True, "errors": [], "body": body,
                "grant": grant, "nonce_burned": burned,
                "state_entry": entry}
