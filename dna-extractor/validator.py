#!/usr/bin/env python3
"""CARD validator: schema, hash chain, null rules. Stdlib only.

Validates a CARD directory (CARD.md + claims.json [+ coverage.json]) or an
in-memory claims doc + frontmatter dict. Errors fail validation; warnings
do not. Hash recomputation supports both emitters:
- extractor v1: sha256(canonical JSON list of claims)
- owner-confirm v2+: sha256(canonical {claims: active, previous_hash})
Null rules: a field listed null must have no active claim; every critical
field absent from active claims (and not owner-confirmed-null) must be
listed null; status owner-confirmed requires zero critical nulls/conflicts.
"""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path

CRITICAL = ["identity.name", "identity.phone", "identity.email", "identity.address",
            "identity.hours", "offers.items", "policies.allergen",
            "doors.booking", "doors.ordering"]
STATUSES = {"draft", "partially-confirmed", "owner-confirmed", "live"}
CLAIM_STATUSES = {"draft", "inferred", "owner-confirmed", "superseded", "rejected"}
RANKS = {"schema": 40, "visible": 30, "meta": 20, "social": 10,
         "inferred": 5, "darkweb_exposure": 1, "owner": 100}
CLAIM_KEYS = {"field", "value", "source_url", "fetched_at", "extractor",
              "extractor_version", "evidence", "confidence", "status",
              "source_kind", "source_rank", "sources"}
HASH_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
FIELD_RE = re.compile(r"^[a-z_]+\.[a-z_]+$")


def parse_frontmatter(md):
    fm = {}
    m = re.match(r"^---\n(.*?)\n---", md, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip()
    return fm


def _canon(obj):
    return json.dumps(obj, sort_keys=True, default=str)


def recompute_hash(claims_doc):
    claims = claims_doc.get("claims", [])
    if "previous_hash" in claims_doc or "active_claims" in claims_doc:
        active = [c for c in claims
                  if c.get("status") not in ("superseded", "rejected")]
        payload = {"claims": active,
                   "previous_hash": claims_doc.get("previous_hash")}
    else:
        payload = claims
    return "sha256:" + hashlib.sha256(_canon(payload).encode()).hexdigest()


def validate(claims_doc, frontmatter=None, coverage_doc=None):
    errors, warnings = [], []
    fm = frontmatter or {}
    claims = claims_doc.get("claims")
    if not isinstance(claims, list):
        return {"valid": False, "errors": ["claims: missing or not a list"],
                "warnings": []}
    # frontmatter / schema
    if fm:
        if fm.get("format") != "business-card/0.1":
            errors.append(f"format: expected business-card/0.1, got {fm.get('format')!r}")
        if not fm.get("id"):
            errors.append("id: missing")
        try:
            version = int(fm.get("version", ""))
            if version < 1:
                errors.append("version: must be >= 1")
        except ValueError:
            errors.append(f"version: not an integer: {fm.get('version')!r}")
            version = None
        if fm.get("status") not in STATUSES:
            errors.append(f"status: {fm.get('status')!r} not in {sorted(STATUSES)}")
        if not HASH_RE.match(fm.get("record_hash", "")):
            errors.append("record_hash: missing or not sha256:<64 hex>")
        elif claims_doc.get("record_hash") and fm["record_hash"] != claims_doc["record_hash"]:
            errors.append("record_hash: CARD.md and claims.json disagree")
        prev = fm.get("previous_hash", "null")
        if version and version > 1 and not HASH_RE.match(prev or ""):
            errors.append("previous_hash: version > 1 requires sha256 previous_hash (hash chain)")
        if version == 1 and prev not in ("null", "", None):
            warnings.append("previous_hash: set on version 1")
    # hash recomputation
    stored = claims_doc.get("record_hash") or fm.get("record_hash")
    if stored:
        if not HASH_RE.match(stored):
            errors.append("claims record_hash: not sha256:<64 hex>")
        else:
            actual = recompute_hash(claims_doc)
            if actual != stored:
                errors.append(f"record_hash mismatch: stored {stored[:23]}… "
                              f"recomputed {actual[:23]}… (claims mutated after emit?)")
    else:
        errors.append("record_hash: missing from claims doc and frontmatter")
    # claim schema
    for i, c in enumerate(claims):
        where = f"claims[{i}] ({c.get('field', '?')})"
        missing = CLAIM_KEYS - set(c)
        if missing:
            errors.append(f"{where}: missing keys {sorted(missing)}")
            continue
        if not FIELD_RE.match(str(c["field"])):
            errors.append(f"{where}: field not layer.name form")
        if c["value"] in (None, "", [], {}):
            errors.append(f"{where}: empty value claim (nulls belong in nulls list, not claims)")
        if not isinstance(c["confidence"], (int, float)) or not 0 <= c["confidence"] <= 1:
            errors.append(f"{where}: confidence {c['confidence']!r} outside 0..1")
        if c["status"] not in CLAIM_STATUSES:
            errors.append(f"{where}: status {c['status']!r} unknown")
        if c["source_kind"] == "darkweb_exposure":
            errors.append(f"{where}: darkweb_exposure is appendix-only "
                          "alert material, never an acting claim")
        if c["source_kind"] not in RANKS:
            errors.append(f"{where}: source_kind {c['source_kind']!r} unknown")
        elif c["source_rank"] != RANKS[c["source_kind"]]:
            errors.append(f"{where}: source_rank {c['source_rank']} != "
                          f"{RANKS[c['source_kind']]} for kind {c['source_kind']}")
        if c["status"] == "owner-confirmed" and c["confidence"] != 1.0:
            warnings.append(f"{where}: owner-confirmed but confidence != 1.0")
        if not c["evidence"]:
            warnings.append(f"{where}: empty evidence")
        if not c["sources"]:
            errors.append(f"{where}: sources empty (provenance required)")
    active = [c for c in claims if c.get("status") not in ("superseded", "rejected")]
    present = {c["field"] for c in active}
    # null rules
    nulls = claims_doc.get("nulls", [])
    confirmed_null = set(claims_doc.get("confirmed_null", []))
    for f in nulls:
        if f in present:
            errors.append(f"nulls: {f} listed null but has an active claim")
    for f in CRITICAL:
        if f not in present and f not in nulls and f not in confirmed_null:
            errors.append(f"nulls: critical {f} absent but not listed null "
                          "(silent gap — null must be explicit)")
    for f in confirmed_null & present:
        errors.append(f"confirmed_null: {f} confirmed null but has an active claim")
    # conflicts + status consistency
    conflicts = claims_doc.get("conflicts", [])
    status = fm.get("status") or claims_doc.get("status")
    if status == "owner-confirmed" and (nulls or conflicts):
        errors.append("status owner-confirmed but critical nulls/conflicts remain")
    if status == "draft" and any(c.get("status") == "owner-confirmed" for c in active):
        warnings.append("status draft but contains owner-confirmed claims")
    # coverage consistency (optional)
    if coverage_doc:
        cov = coverage_doc.get("coverage", coverage_doc)
        totals = cov.get("totals", {})
        filled = sum(1 for layer in cov.get("layers", {}).values()
                     for d in layer.get("fields", {}).values()
                     if d.get("status") in ("filled", "conflict"))
        if totals.get("filled") is not None and totals["filled"] != filled:
            errors.append(f"coverage: totals.filled {totals['filled']} != "
                          f"field detail filled {filled}")
        if totals.get("expected"):
            pct = round(100 * totals.get("filled", 0) / totals["expected"], 1)
            if abs(pct - totals.get("coverage_pct", pct)) > 0.11:
                errors.append(f"coverage_pct {totals.get('coverage_pct')} != recomputed {pct}")
    return {"valid": not errors, "errors": errors, "warnings": warnings,
            "claims": len(claims), "active_claims": len(active),
            "fields_present": sorted(present), "nulls": nulls,
            "conflicts": len(conflicts), "status": status,
            "record_hash": stored}


def validate_dir(path):
    d = Path(path)
    claims_doc = json.loads((d / "claims.json").read_text())
    fm = parse_frontmatter((d / "CARD.md").read_text()) if (d / "CARD.md").exists() else {}
    cov = None
    if (d / "coverage.json").exists():
        cov = json.loads((d / "coverage.json").read_text())
    result = validate(claims_doc, fm, cov)
    result["dir"] = str(d)
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description="Validate CARD dir: schema/hash/nulls")
    ap.add_argument("dir")
    a = ap.parse_args(argv)
    result = validate_dir(a.dir)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
