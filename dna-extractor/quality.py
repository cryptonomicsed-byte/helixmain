#!/usr/bin/env python3
"""CARD quality score: completeness / evidence / conflict / freshness.

One comparable 0-100 number per CARD, with the breakdown exposed so the
score can never hide *why* a CARD is weak. Draft CARDs score what the
first scrape actually proved; owner confirmation raises evidence/trust,
it does not rewrite history. Stdlib only, no network.
"""
from __future__ import annotations
import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path

VERSION = "0.1.0"
CRITICAL = ["identity.name", "identity.phone", "identity.email",
            "identity.address", "identity.hours", "offers.items",
            "policies.allergen", "doors.booking", "doors.ordering"]
WEIGHTS = {"completeness": 0.35, "evidence": 0.30, "conflict": 0.15,
           "freshness": 0.20}


def _freshness_mean(claims, now):
    try:
        import living
        rows = [living.freshness(c, now) for c in claims]
        return (sum(r["freshness_ratio"] for r in rows) / len(rows)
                if rows else 0.0), sum(1 for r in rows if r["stale"])
    except Exception:
        return 0.0, 0


def quality_score(claims, conflicts=None, coverage=None, nulls=None,
                  now=None):
    """claims: list of claim dicts. Returns breakdown + total + grade."""
    now = now or datetime.now(timezone.utc)
    conflicts = conflicts or []
    present = {c["field"] for c in claims}
    # completeness: core coverage (34-field) blended with critical fill
    core_pct = (coverage or {}).get("totals", {}).get("coverage_pct")
    if core_pct is None:
        core_pct = 0.0
    critical_filled = sum(1 for f in CRITICAL if f in present)
    completeness = round(0.6 * core_pct + 0.4 * 100 * critical_filled
                         / len(CRITICAL), 1)
    # evidence: provenance completeness, source rank, confidence, taxonomy
    n = len(claims) or 1
    with_evidence = sum(1 for c in claims if c.get("evidence")) / n
    with_sources = sum(1 for c in claims if c.get("sources")) / n
    multi_source = sum(1 for c in claims
                       if len(c.get("sources") or []) > 1) / n
    avg_rank = sum(c.get("source_rank") or 0 for c in claims) / n  # 5..100
    avg_conf = sum(float(c.get("confidence") or 0) for c in claims) / n
    tax = next((c for c in claims if c["field"] == "taxonomy.category"), None)
    tax_conf = float(tax["confidence"]) if tax else 0.0
    tax_margin = ((tax.get("value") or {}).get("margin")
                  if tax and isinstance(tax.get("value"), dict) else None)
    evidence = round(100 * (0.25 * with_evidence + 0.15 * with_sources
                            + 0.10 * min(multi_source * 3, 1)
                            + 0.20 * min(avg_rank / 40, 1)
                            + 0.15 * avg_conf + 0.15 * tax_conf), 1)
    # conflict: each conflict costs, critical-field conflicts cost double
    penalty = sum(12 if c.get("field") in CRITICAL else 6 for c in conflicts)
    conflict_score = max(0.0, 100.0 - penalty)
    # freshness: living-layer decay mean
    fresh_mean, stale = _freshness_mean(claims, now)
    freshness = round(100 * fresh_mean, 1)
    total = round(WEIGHTS["completeness"] * completeness
                  + WEIGHTS["evidence"] * evidence
                  + WEIGHTS["conflict"] * conflict_score
                  + WEIGHTS["freshness"] * freshness, 1)
    grade = ("A" if total >= 85 else "B" if total >= 70 else
             "C" if total >= 55 else "D" if total >= 40 else "F")
    enrich = (coverage or {}).get("enrichment", {})
    return {
        "score": total, "grade": grade, "weights": WEIGHTS,
        "completeness": completeness, "evidence": evidence,
        "conflict": conflict_score, "freshness": freshness,
        "detail": {
            "core_coverage_pct": core_pct,
            "critical_filled": f"{critical_filled}/{len(CRITICAL)}",
            "critical_nulls": nulls if nulls is not None else
                [f for f in CRITICAL if f not in present],
            "claims": len(claims),
            "claims_with_evidence_pct": round(100 * with_evidence, 1),
            "multi_source_pct": round(100 * multi_source, 1),
            "avg_source_rank": round(avg_rank, 1),
            "avg_confidence": round(avg_conf, 3),
            "taxonomy": (tax.get("value") if tax else None),
            "taxonomy_confidence": tax_conf,
            "taxonomy_margin": tax_margin,
            "conflicts": len(conflicts), "stale_claims": stale,
            "enrichment_fields": enrich.get("present"),
            "enrichment_tracked": enrich.get("tracked"),
        },
        "note": "draft score = what the scrape proved; owner confirm is "
                "the truth gate, quality is the triage signal",
    }


def score_dir(path):
    d = Path(path)
    doc = json.loads((d / "claims.json").read_text())
    coverage = None
    if (d / "coverage.json").exists():
        coverage = json.loads((d / "coverage.json").read_text()).get("coverage")
    return quality_score(doc.get("claims", []), doc.get("conflicts", []),
                         coverage, doc.get("nulls"))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Score a CARD dir (quality breakdown)")
    ap.add_argument("dir")
    a = ap.parse_args(argv)
    print(json.dumps(score_dir(a.dir), indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
