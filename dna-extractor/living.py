#!/usr/bin/env python3
"""Living CARD layer v0.7.0 — one layer, six faces. Stdlib only, local/mock.

1. Freshness decay per claim type (hours decay fast, brand slow).
2. CARD diff / mutation report between two snapshots.
3. Inter-CARD negotiation mock (bundle + referral rules; never executes).
4. Context-scan job routing (surface x time x audience; job changes,
   personality does not).
5. Trust passport: signed instance (HMAC demo) proving visit / purchase /
   warranty / ticket minutes. Mock only — no real keys, no payment.
6. Franchise inheritance: parent genes + location overrides, locked fields,
   one-confirm propagation list.

Hard rules carried from the extractor: draft = untrusted, null stays null,
inferred never overwrites owner-confirmed, stale critical claims are not
quoted without asking the owner, negotiation/passport never move money.
"""
from __future__ import annotations
import argparse, hashlib, hmac, json, math, secrets
from datetime import datetime, timezone, timedelta
from pathlib import Path

VERSION = "0.7.0"
CRITICAL = {"identity.name", "identity.phone", "identity.email",
            "identity.address", "identity.hours", "offers.items",
            "policies.allergen", "doors.booking", "doors.ordering"}

# ---------------------------------------------------------------- freshness
# Half-life in days per field (exact match wins, else layer prefix).
HALF_LIFE_DAYS = {
    "identity.hours": 7, "offers.items": 14, "offers.price_range": 30,
    "doors.ordering": 30, "doors.booking": 30, "proof.aggregate_rating": 30,
    "identity.phone": 90, "identity.email": 90, "identity.address": 90,
    "people.team": 90, "competitors.items": 60, "swot.items": 90,
    "identity.name": 365, "identity.schema_type": 365,
    "brand": 180, "visual": 180, "voice": 365, "sonic": 365,
    "taxonomy": 365, "personas": 180, "services": 60, "policies": 90,
    "doors": 90, "identity": 180,
}
DEFAULT_HALF_LIFE = 90


def half_life(field: str) -> float:
    if field in HALF_LIFE_DAYS:
        return HALF_LIFE_DAYS[field]
    return HALF_LIFE_DAYS.get(field.split(".")[0], DEFAULT_HALF_LIFE)


def _parse_ts(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except Exception:
        return None


def freshness(claim: dict, now: datetime | None = None) -> dict:
    """Decay ratio + effective confidence + quote gate for one claim."""
    now = now or datetime.now(timezone.utc)
    fetched = _parse_ts(claim.get("fetched_at"))
    hl = half_life(claim.get("field", ""))
    if fetched is None:
        age_days, ratio = None, 0.0
    else:
        age_days = max(0.0, (now - fetched).total_seconds() / 86400)
        ratio = 0.5 ** (age_days / hl)
    conf = float(claim.get("confidence") or 0)
    stale = ratio < 0.5
    critical = claim.get("field") in CRITICAL
    if claim.get("status") == "owner-confirmed" and not stale:
        gate = "quote"
    elif stale and critical:
        gate = "ask_owner_before_quoting"
    elif stale:
        gate = "quote_with_stale_warning"
    else:
        gate = "quote"
    return {"field": claim.get("field"), "age_days": None if age_days is None
            else round(age_days, 2), "half_life_days": hl,
            "freshness_ratio": round(ratio, 4),
            "effective_confidence": round(conf * ratio, 4),
            "stale": stale, "critical": critical, "quote_gate": gate,
            "reextract_due_in_days": None if age_days is None else
            round(max(0.0, hl - age_days), 2)}


def freshness_report(claims: list, now: datetime | None = None) -> dict:
    rows = [freshness(c, now) for c in claims]
    stale = [r for r in rows if r["stale"]]
    return {"generated_at": (now or datetime.now(timezone.utc)).isoformat(),
            "claims": len(rows), "stale": len(stale),
            "stale_critical": sum(1 for r in stale if r["critical"]),
            "ask_owner_fields": sorted({r["field"] for r in rows
                                        if r["quote_gate"] == "ask_owner_before_quoting"}),
            "mean_freshness": round(sum(r["freshness_ratio"] for r in rows) / len(rows), 4) if rows else 0,
            "rows": rows}


# ------------------------------------------------------------------- diff
def _claim_key(c: dict) -> str:
    return c.get("field", "") + "|" + json.dumps(c.get("value"), sort_keys=True, default=str)


def card_diff(old: dict, new: dict) -> dict:
    """Mutation report between two claims.json-shaped snapshots."""
    old_claims, new_claims = old.get("claims", []), new.get("claims", [])
    old_map = {_claim_key(c): c for c in old_claims}
    new_map = {_claim_key(c): c for c in new_claims}
    added = [new_map[k] for k in new_map.keys() - old_map.keys()]
    removed = [old_map[k] for k in old_map.keys() - new_map.keys()]
    # Singleton-ish pairing: same field, one removed + one added = changed.
    changed, paired_a, paired_r = [], set(), set()
    for r in removed:
        match = next((a for a in added if a["field"] == r["field"]
                      and id(a) not in paired_a), None)
        if match is not None:
            paired_a.add(id(match)); paired_r.add(id(r))
            changed.append({"field": r["field"], "from": r.get("value"),
                            "to": match.get("value"),
                            "severity": "high" if r["field"] in CRITICAL else "normal"})
    added = [a for a in added if id(a) not in paired_a]
    removed = [r for r in removed if id(r) not in paired_r]
    def slim(c): return {"field": c.get("field"), "value": c.get("value"),
                         "severity": "high" if c.get("field") in CRITICAL else "normal"}
    return {"old_hash": old.get("record_hash"), "new_hash": new.get("record_hash"),
            "added": [slim(c) for c in added], "removed": [slim(c) for c in removed],
            "changed": changed,
            "nulls_added": sorted(set(new.get("nulls", [])) - set(old.get("nulls", []))),
            "nulls_resolved": sorted(set(old.get("nulls", [])) - set(new.get("nulls", []))),
            "conflicts_old": len(old.get("conflicts", [])),
            "conflicts_new": len(new.get("conflicts", [])),
            "summary": {"added": len(added), "removed": len(removed),
                        "changed": len(changed),
                        "high_severity": sum(1 for x in added + removed + changed
                                             if (x.get("field") in CRITICAL))}}


def diff_markdown(diff: dict, title: str = "CARD mutation report") -> str:
    s = diff["summary"]
    lines = [f"# {title}", "",
             f"Added {s['added']} · Removed {s['removed']} · Changed {s['changed']} "
             f"· High severity {s['high_severity']}", ""]
    for c in diff["changed"]:
        lines.append(f"- CHANGED [{c['severity']}] `{c['field']}`: {c['from']!r} -> {c['to']!r}")
    for c in diff["added"]:
        lines.append(f"- ADDED [{c['severity']}] `{c['field']}`: {c['value']!r}")
    for c in diff["removed"]:
        lines.append(f"- REMOVED [{c['severity']}] `{c['field']}`: {c['value']!r}")
    if diff["nulls_resolved"]:
        lines.append(f"- Nulls resolved: {', '.join(diff['nulls_resolved'])}")
    if diff["nulls_added"]:
        lines.append(f"- New nulls: {', '.join(diff['nulls_added'])}")
    lines.append(f"- Conflicts: {diff['conflicts_old']} -> {diff['conflicts_new']}")
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------ negotiation
def propose_bundle(card_a: dict, card_b: dict, bundle: dict) -> dict:
    """Mock inter-CARD bundle. Rules approved once by owners; agents propose
    inside them. Never executes payment/booking. Out-of-rules = blocked,
    not silently bent."""
    ra, rb = card_a.get("negotiation_rules", {}), card_b.get("negotiation_rules", {})
    discount = float(bundle.get("discount_pct", 0))
    referral = float(bundle.get("referral_pct", 0))
    reasons = []
    for name, rules in ((card_a.get("name", "A"), ra), (card_b.get("name", "B"), rb)):
        if bundle.get("category") not in rules.get("allowed_categories", []):
            reasons.append(f"{name}: category {bundle.get('category')!r} not pre-approved")
        if discount > float(rules.get("max_discount_pct", 0)):
            reasons.append(f"{name}: discount {discount}% exceeds cap {rules.get('max_discount_pct')}%")
        lo, hi = rules.get("referral_pct_range", [0, 0])
        if not (lo <= referral <= hi):
            reasons.append(f"{name}: referral {referral}% outside agreed {lo}-{hi}%")
    price = float(bundle.get("list_price", 0))
    net = round(price * (1 - discount / 100), 2)
    referral_amt = round(net * referral / 100, 2)
    preapproved = bool(ra.get("owner_preapproved")) and bool(rb.get("owner_preapproved"))
    if reasons:
        status = "blocked_outside_rules"
    elif preapproved:
        status = "mock_proposed_within_preapproved_rules"
    else:
        status = "mock_proposed_needs_owner_approval"
    return {"status": status, "executed": False, "reasons": reasons,
            "parties": [card_a.get("name"), card_b.get("name")],
            "bundle": bundle.get("label"), "list_price": price,
            "discount_pct": discount, "customer_price": net,
            "referral_pct": referral, "referral_amount": referral_amt,
            "seller_receives": round(net - referral_amt, 2),
            "note": "Mock proposal only. Payment/booking stays with the "
                    "specialist rails and owner-approved rules."}


# ------------------------------------------------------------- context scan
SURFACE_JOBS = {
    "table": ("order_and_story", ["ordering", "menu", "booking"]),
    "receipt": ("review_reorder_warranty", ["ordering", "website"]),
    "box": ("reorder_and_instructions", ["ordering", "website"]),
    "door": ("hours_and_booking", ["booking", "website"]),
    "wristband": ("quest_and_itinerary", ["website"]),
    "plaque": ("guide_and_story", ["website", "booking"]),
    "product": ("instructions_and_warranty", ["website", "ordering"]),
}


def route_context(surface: str, hour: int, audience: str = "first_time",
                  open_now: bool | None = None) -> dict:
    job, doors = SURFACE_JOBS.get(surface, ("answer_from_card", ["website"]))
    if open_now is False or hour >= 23 or hour < 6:
        job, doors = "closed_preorder_and_hours", ["booking", "website"]
        minutes = 3
    elif audience == "member":
        minutes = 15
    elif audience == "regular":
        minutes = 10
    else:
        minutes = 5
    intent = {"tourist": "orient_and_recommend", "regular": "fast_reorder",
              "member": "member_perks_and_balance",
              "first_time": "introduce_and_answer"}.get(audience, "introduce_and_answer")
    return {"surface": surface, "hour": hour, "audience": audience,
            "job": job, "intent": intent, "allowed_doors": doors,
            "minute_cap": minutes,
            "personality": "unchanged — context changes the job, not the SID",
            "grounding": "CARD acting layer only; stale critical claims ask owner"}


# ----------------------------------------------------------- trust passport
def issue_passport(card_hash: str, holder: str, proofs: list,
                   ticket_minutes: int = 0, days_valid: int = 365,
                   key: bytes = b"demo-only-not-a-real-key",
                   now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    payload = {"passport_id": "pp_" + secrets.token_hex(6), "card_hash": card_hash,
               "holder": holder, "proofs": proofs,
               "ticket_minutes": ticket_minutes,
               "issued_at": now.isoformat(),
               "expires_at": (now + timedelta(days=days_valid)).isoformat(),
               "mock": True}
    payload["signature"] = _sign(payload, key)
    return payload


def _sign(payload: dict, key: bytes) -> str:
    body = {k: v for k, v in payload.items() if k != "signature"}
    return hmac.new(key, json.dumps(body, sort_keys=True).encode(),
                    hashlib.sha256).hexdigest()


def verify_passport(passport: dict, key: bytes = b"demo-only-not-a-real-key",
                    now: datetime | None = None, proof: str | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    sig_ok = hmac.compare_digest(passport.get("signature", ""), _sign(passport, key))
    exp = _parse_ts(passport.get("expires_at"))
    expired = exp is None or now > exp
    has_proof = proof is None or proof in passport.get("proofs", [])
    return {"valid": bool(sig_ok and not expired and has_proof),
            "signature_ok": sig_ok, "expired": expired,
            "proof_present": has_proof,
            "ticket_minutes": passport.get("ticket_minutes", 0)}


def consume_minutes(passport: dict, minutes: int,
                    key: bytes = b"demo-only-not-a-real-key",
                    now: datetime | None = None) -> dict:
    v = verify_passport(passport, key, now=now)
    if not v["valid"]:
        return {"ok": False, "reason": "passport invalid/expired"}
    if minutes > passport.get("ticket_minutes", 0):
        return {"ok": False, "reason": "insufficient ticket minutes",
                "balance": passport.get("ticket_minutes", 0)}
    updated = dict(passport, ticket_minutes=passport["ticket_minutes"] - minutes)
    updated["signature"] = _sign(updated, key)
    return {"ok": True, "passport": updated, "balance": updated["ticket_minutes"]}


# ------------------------------------------------------- franchise inheritance
GENE_LAYERS = {"brand", "visual", "voice", "sonic", "taxonomy", "personas"}
LOCKED_FIELDS = {"identity.name", "visual.logo", "visual.theme_color",
                 "voice.tone", "policies.allergen"}


def inherit(parent_claims: list, location_claims: list,
            corporate_override: bool = False) -> dict:
    """Parent genes flow down; location facts override; locked gene fields
    cannot be overridden locally unless corporate says so."""
    merged, blocked = {}, []
    for c in parent_claims:
        if c["field"].split(".")[0] in GENE_LAYERS or c["field"] in LOCKED_FIELDS:
            merged[c["field"]] = dict(c, inherited_from="parent")
    for c in location_claims:
        f = c["field"]
        if f in LOCKED_FIELDS and f in merged and not corporate_override:
            blocked.append({"field": f, "location_value": c.get("value"),
                            "kept": merged[f].get("value"),
                            "reason": "locked gene — corporate confirm required"})
            continue
        merged[f] = dict(c, inherited_from="location")
    return {"claims": list(merged.values()), "blocked_overrides": blocked,
            "inherited": sum(1 for c in merged.values() if c["inherited_from"] == "parent"),
            "local": sum(1 for c in merged.values() if c["inherited_from"] == "location")}


def propagation_list(parent_field: str, locations: list) -> dict:
    """One corporate confirm -> every location inheriting that gene updates,
    except locations with a local override on a non-locked field."""
    updates, skipped = [], []
    for loc in locations:
        if parent_field in loc.get("local_overrides", []) and parent_field not in LOCKED_FIELDS:
            skipped.append(loc["name"])
        else:
            updates.append(loc["name"])
    return {"field": parent_field, "updates": updates, "skipped_local_override": skipped}


# -------------------------------------------------------------------- demo
def demo(out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    base = Path(__file__).parent
    marios = json.loads((base / "benchmark/marios-pizza-orlando/claims.json").read_text())
    fetched = _parse_ts(marios["claims"][0]["fetched_at"]) or datetime.now(timezone.utc)
    fresh_now = freshness_report(marios["claims"], fetched)
    fresh_90 = freshness_report(marios["claims"], fetched + timedelta(days=90))
    # Simulated next snapshot (labeled): hours + one price change, null resolved.
    sim = json.loads(json.dumps(marios))
    sim["record_hash"] = "sha256:simulated-next-snapshot"
    for c in sim["claims"]:
        if c["field"] == "identity.hours":
            c["value"] = {"simulated": "hours changed in simulation"}
            break
    sim["nulls"] = [n for n in sim.get("nulls", []) if n != "doors.booking"]
    diff = card_diff(marios, sim)
    hotel = {"name": "Fictional Hotel (demo)",
             "negotiation_rules": {"allowed_categories": ["dinner_bundle"],
                                   "max_discount_pct": 15,
                                   "referral_pct_range": [5, 10],
                                   "owner_preapproved": True}}
    restaurant = {"name": "Fictional Restaurant (demo)",
                  "negotiation_rules": {"allowed_categories": ["dinner_bundle"],
                                        "max_discount_pct": 10,
                                        "referral_pct_range": [5, 10],
                                        "owner_preapproved": True}}
    bundle_ok = propose_bundle(hotel, restaurant,
                               {"label": "Dinner + tour bundle", "category": "dinner_bundle",
                                "list_price": 120, "discount_pct": 10, "referral_pct": 8})
    bundle_blocked = propose_bundle(hotel, restaurant,
                                    {"label": "Deep discount", "category": "dinner_bundle",
                                     "list_price": 120, "discount_pct": 25, "referral_pct": 8})
    contexts = [route_context("table", 12, "tourist", True),
                route_context("receipt", 20, "regular", True),
                route_context("box", 1, "first_time", False),
                route_context("plaque", 10, "member", True)]
    passport = issue_passport(marios.get("record_hash", ""), "holder-pseudonym-demo",
                              ["visit", "purchase", "warranty"], ticket_minutes=30)
    consumed = consume_minutes(passport, 10)
    parent = [c for c in marios["claims"]
              if c["field"].split(".")[0] in GENE_LAYERS or c["field"] in LOCKED_FIELDS][:20]
    location = [{"field": "identity.hours", "value": "local hours demo",
                 "confidence": 0.9, "status": "draft"},
                {"field": "visual.theme_color", "value": "#000000",
                 "confidence": 0.9, "status": "draft"}]
    inheritance = inherit(parent, location)
    propagation = propagation_list("visual.theme_color",
                                   [{"name": "Loc A", "local_overrides": []},
                                    {"name": "Loc B", "local_overrides": ["visual.theme_color"]}])
    result = {"version": VERSION, "mock": True,
              "freshness_at_fetch": {k: fresh_now[k] for k in
                                     ("claims", "stale", "mean_freshness")},
              "freshness_plus_90d_simulated": {k: fresh_90[k] for k in
                                               ("claims", "stale", "stale_critical",
                                                "ask_owner_fields", "mean_freshness")},
              "diff_simulated": diff, "bundle_ok": bundle_ok,
              "bundle_blocked": bundle_blocked, "contexts": contexts,
              "passport_verify": verify_passport(passport, proof="warranty"),
              "passport_consume_10min": {"ok": consumed["ok"], "balance": consumed.get("balance")},
              "inheritance": {"inherited": inheritance["inherited"],
                              "local": inheritance["local"],
                              "blocked_overrides": inheritance["blocked_overrides"]},
              "propagation": propagation}
    (out / "living-demo.json").write_text(json.dumps(result, indent=2))
    (out / "MUTATION-REPORT-simulated.md").write_text(
        diff_markdown(diff, "CARD mutation report (simulated snapshot)"))
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Living CARD layer (local/mock)")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--out", default="demo/living")
    a = ap.parse_args()
    if a.demo:
        r = demo(Path(a.out))
        print(json.dumps({k: r[k] for k in ("freshness_at_fetch",
                                            "freshness_plus_90d_simulated",
                                            "bundle_ok", "passport_verify")}, indent=2))
    else:
        ap.print_help()
