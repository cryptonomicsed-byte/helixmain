#!/usr/bin/env python3
"""Nostr CARD pointer events — builder/verifier, local mock, no network.

CARD stays dumb and portable; Nostr is the optional identity/signing/
distribution layer (Bible Chapter 15A.3, PROPOSED): the owner npub
publishes signed pointer events naming card_id + record_hash + resolver,
relays distribute them, the directory becomes an indexer not a
gatekeeper. Nostr is never the system of record, access enforcement,
or settlement.

This module builds UNSIGNED pointer event templates and verifies their
structure/content binding. It holds no keys, signs nothing, and talks
to no relay: signing (Schnorr, owner key custody / remote signer) and
publishing are gated. An nsec anywhere in the input is rejected unread
beyond the prefix check.

Pointer = parameterized-replaceable app-data event (NIP-78 kind 30078)
with d=card_id, so relays keep the latest pointer per CARD; the
addressable coordinate is 30078:<pubkey>:<card_id>, shareable as a
NIP-19 naddr (bech32 TLV) for QR fallback alongside the signed CARD1
payload. Event id, when a pubkey is supplied, is the NIP-01 id:
sha256 of the canonical [0, pubkey, created_at, kind, tags, content].
Signature verification is explicitly NOT done here (no crypto dep):
verify_pointer reports signature_status unsigned/not_checked, never
"valid signature".
"""
from __future__ import annotations
import hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
sys.path.insert(0, str(Path(__file__).parent))
import protocol as pr

VERSION = "0.1.0-mock"
POINTER_KIND = 30078          # NIP-78 app-specific data, replaceable
POINTER_TYPES = {"publish", "update", "tombstone", "revocation",
                 "reinstate"}
PUBKEY_RE = re.compile(r"^[0-9a-f]{64}$")


def _reject_secrets(obj, path="input"):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in ("nsec", "private_key", "secret",
                                  "password"):
                raise ValueError(f"{path}.{k}: secret material forbidden")
            _reject_secrets(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _reject_secrets(v, f"{path}[{i}]")
    elif isinstance(obj, str) and obj.startswith("nsec1"):
        raise ValueError(f"{path}: nsec forbidden — builder holds no keys")


def _check_resolver(resolver):
    u = urlparse(resolver or "")
    if u.scheme != "https" or not u.netloc or u.username:
        raise ValueError("resolver must be https URL without userinfo")


def _check_relays(relays):
    for r in relays or []:
        u = urlparse(r)
        if u.scheme != "wss" or not u.netloc or u.username:
            raise ValueError(f"relay {r!r} must be wss:// without userinfo")
    return list(relays or [])


def event_id(pubkey, created_at, kind, tags, content):
    """NIP-01 event id over the canonical serialization."""
    serial = json.dumps([0, pubkey, created_at, kind, tags, content],
                        separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(serial.encode()).hexdigest()


def build_pointer(*, card_id, record_hash, resolver, card_version=1,
                  pointer_type="publish", reason=None, pubkey=None,
                  relays=None, created_at=None, status=None,
                  previous_record_hash=None):
    """Unsigned CARD pointer event template. pubkey optional: without it
    the template has pubkey/id/sig = None and must be completed by the
    owner's signer; with it, id is computed but sig stays None."""
    _reject_secrets({"card_id": card_id, "reason": reason,
                     "status": status})
    if pointer_type not in POINTER_TYPES:
        raise ValueError(f"pointer_type {pointer_type!r} unknown")
    if pointer_type in ("tombstone", "revocation") and not reason:
        raise ValueError(f"{pointer_type} pointer requires a reason")
    if not pr.HASH_RE.match(record_hash or ""):
        raise ValueError("record_hash must be sha256:<64 hex>")
    if previous_record_hash and not pr.HASH_RE.match(previous_record_hash):
        raise ValueError("previous_record_hash must be sha256:<64 hex>")
    _check_resolver(resolver)
    relays = _check_relays(relays)
    if pubkey is not None and not PUBKEY_RE.match(pubkey):
        raise ValueError("pubkey must be 64 lowercase hex (not npub/nsec)")
    created = int(created_at) if created_at is not None else \
        int(datetime.now(timezone.utc).timestamp())
    content_obj = {"proto": pr.PROTOCOL, "type": "card-pointer",
                   "pointer_type": pointer_type, "card_id": card_id,
                   "record_hash": record_hash,
                   "previous_record_hash": previous_record_hash,
                   "card_version": int(card_version),
                   "resolver": resolver, "status": status,
                   "reason": reason}
    content = json.dumps(content_obj, sort_keys=True,
                         separators=(",", ":"))
    tags = [["d", card_id], ["t", "nostlink-card"],
            ["card", card_id], ["record_hash", record_hash],
            ["version", str(int(card_version))],
            ["pointer_type", pointer_type], ["r", resolver]]
    tags += [["relay", r] for r in relays]
    event = {"kind": POINTER_KIND, "created_at": created,
             "tags": tags, "content": content,
             "pubkey": pubkey, "id": None, "sig": None,
             "unsigned": True}
    if pubkey:
        event["id"] = event_id(pubkey, created, POINTER_KIND, tags,
                               content)
    return event


def coordinate(event):
    """Addressable coordinate 30078:<pubkey>:<card_id> or None."""
    d = _tag(event, "d")
    if not event.get("pubkey") or not d:
        return None
    return f"{POINTER_KIND}:{event['pubkey']}:{d}"


def _tag(event, name):
    for t in event.get("tags") or []:
        if isinstance(t, list) and len(t) >= 2 and t[0] == name:
            return t[1]
    return None


def verify_pointer(event, *, expected_card_id=None,
                   expected_record_hash=None, expected_pubkey=None,
                   min_card_version=None, allowed_resolver_hosts=None):
    """Structural/content verification only. Distinct error codes;
    signature_status is 'unsigned' or 'not_checked' — this mock never
    claims a Schnorr signature verified."""
    errors = []
    try:
        _reject_secrets(event, "event")
    except ValueError as e:
        return {"valid": False, "errors": [str(e)],
                "signature_status": "unsigned", "pointer": None}
    if event.get("kind") != POINTER_KIND:
        errors.append(f"wrong_kind: {event.get('kind')} != {POINTER_KIND}")
    if not isinstance(event.get("created_at"), int):
        errors.append("created_at_missing")
    try:
        pointer = json.loads(event.get("content") or "")
    except Exception:
        pointer = None
        errors.append("content_not_json")
    pubkey = event.get("pubkey")
    if pubkey is not None and not PUBKEY_RE.match(str(pubkey)):
        errors.append("pubkey_malformed")
    if expected_pubkey and pubkey != expected_pubkey:
        errors.append("pubkey_mismatch: not the CARD owner's key")
    if pubkey and event.get("id"):
        expect = event_id(pubkey, event.get("created_at"),
                          event.get("kind"), event.get("tags"),
                          event.get("content"))
        if expect != event["id"]:
            errors.append("event_id_mismatch: content/tags tampered")
    if pointer:
        if pointer.get("type") != "card-pointer":
            errors.append("not_a_card_pointer")
        if pointer.get("proto") != pr.PROTOCOL:
            errors.append("proto_mismatch")
        if pointer.get("pointer_type") not in POINTER_TYPES:
            errors.append("pointer_type_unknown")
        if pointer.get("pointer_type") in ("tombstone", "revocation") \
                and not pointer.get("reason"):
            errors.append("tombstone_without_reason")
        if not pr.HASH_RE.match(pointer.get("record_hash") or ""):
            errors.append("record_hash_malformed")
        # Tags must agree with content — relays/indexers read tags.
        for tag_name, key in (("d", "card_id"), ("card", "card_id"),
                              ("record_hash", "record_hash"),
                              ("pointer_type", "pointer_type"),
                              ("r", "resolver")):
            if _tag(event, tag_name) != pointer.get(key):
                errors.append(f"tag_content_mismatch: {tag_name}")
        if _tag(event, "version") != str(pointer.get("card_version")):
            errors.append("tag_content_mismatch: version")
        try:
            _check_resolver(pointer.get("resolver"))
        except ValueError:
            errors.append("resolver_not_https")
        host = urlparse(pointer.get("resolver") or "").netloc
        if allowed_resolver_hosts and host not in allowed_resolver_hosts:
            errors.append(f"resolver_host_not_allowed: {host}")
        if expected_card_id and pointer.get("card_id") != expected_card_id:
            errors.append("card_id_mismatch")
        if expected_record_hash and \
                pointer.get("record_hash") != expected_record_hash:
            errors.append("record_hash_mismatch: pointer names another "
                          "CARD version")
        if min_card_version is not None and \
                (pointer.get("card_version") or 0) < min_card_version:
            errors.append("stale_pointer: older card_version than known")
    sig_status = "unsigned" if not event.get("sig") else "not_checked"
    return {"valid": not errors, "errors": errors,
            "signature_status": sig_status, "pointer": pointer,
            "coordinate": coordinate(event)}


# ------------------------------------------------------------- NIP-19 naddr
# Bech32 (BIP-173) + TLV, enough for naddr/nprofile QR fallback strings.
_CHARSET = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"


def _bech32_polymod(values):
    gen = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]
    chk = 1
    for v in values:
        b = chk >> 25
        chk = (chk & 0x1ffffff) << 5 ^ v
        for i in range(5):
            if (b >> i) & 1:
                chk ^= gen[i]
    return chk


def _hrp_expand(hrp):
    return [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]


def _convertbits(data, frm, to, pad=True):
    acc = bits = 0
    ret, maxv = [], (1 << to) - 1
    for value in data:
        acc = (acc << frm) | value
        bits += frm
        while bits >= to:
            bits -= to
            ret.append((acc >> bits) & maxv)
    if pad and bits:
        ret.append((acc << (to - bits)) & maxv)
    elif bits >= frm or ((acc << (to - bits)) & maxv):
        return None
    return ret


def bech32_encode(hrp, payload: bytes) -> str:
    data = _convertbits(payload, 8, 5)
    values = _hrp_expand(hrp) + data
    const = _bech32_polymod(values + [0] * 6) ^ 1
    checksum = [(const >> 5 * (5 - i)) & 31 for i in range(6)]
    return hrp + "1" + "".join(_CHARSET[d] for d in data + checksum)


def bech32_decode(s):
    if s != s.lower() and s != s.upper():
        raise ValueError("mixed-case bech32")
    s = s.lower()
    pos = s.rfind("1")
    if pos < 1:
        raise ValueError("no bech32 separator")
    hrp, data_part = s[:pos], s[pos + 1:]
    if len(data_part) < 6 or any(c not in _CHARSET for c in data_part):
        raise ValueError("bad bech32 data")
    data = [_CHARSET.index(c) for c in data_part]
    if _bech32_polymod(_hrp_expand(hrp) + data) != 1:
        raise ValueError("bech32 checksum mismatch")
    payload = _convertbits(data[:-6], 5, 8, pad=False)
    if payload is None:
        raise ValueError("bad bech32 padding")
    return hrp, bytes(payload)


def _tlv(entries):
    out = b""
    for t, v in entries:
        if len(v) > 255:
            raise ValueError("TLV value too long")
        out += bytes([t, len(v)]) + v
    return out


def _parse_tlv(payload):
    entries, i = [], 0
    while i < len(payload):
        if i + 2 > len(payload):
            raise ValueError("truncated TLV")
        t, ln = payload[i], payload[i + 1]
        v = payload[i + 2:i + 2 + ln]
        if len(v) != ln:
            raise ValueError("truncated TLV value")
        entries.append((t, v))
        i += 2 + ln
    return entries


def encode_naddr(*, card_id, pubkey, relays=None, kind=POINTER_KIND):
    """NIP-19 naddr for the CARD pointer coordinate (QR fallback)."""
    if not PUBKEY_RE.match(pubkey or ""):
        raise ValueError("pubkey must be 64 lowercase hex")
    relays = _check_relays(relays)
    entries = [(0, card_id.encode())]
    entries += [(1, r.encode()) for r in relays]
    entries += [(2, bytes.fromhex(pubkey)),
                (3, int(kind).to_bytes(4, "big"))]
    return bech32_encode("naddr", _tlv(entries))


def decode_naddr(s):
    hrp, payload = bech32_decode(s)
    if hrp != "naddr":
        raise ValueError(f"not an naddr (hrp={hrp})")
    out = {"relays": []}
    for t, v in _parse_tlv(payload):
        if t == 0:
            out["card_id"] = v.decode()
        elif t == 1:
            out["relays"].append(v.decode())
        elif t == 2:
            out["pubkey"] = v.hex()
        elif t == 3:
            out["kind"] = int.from_bytes(v, "big")
    return out
