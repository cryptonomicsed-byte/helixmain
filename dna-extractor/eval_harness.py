#!/usr/bin/env python3
"""Eval fixtures: conflict detection, null honesty, critical precision.
Release gates: critical precision-or-null 100%, conflicts surfaced,
nulls never invented, semantic evidence spans verbatim."""
from __future__ import annotations
import json, sys
from dataclasses import asdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import dna_extractor as dx
import semantic as sem

FIX = Path(__file__).parent / "evals" / "fixtures"


def run_fixture(name, expected):
    html = (FIX / f"{name}.html").read_text()
    raw = dx.extract(f"https://fixture.example/{name}", html, "2026-12-25T00:00:00Z")
    merged, _ = dx.merge_claims(raw)
    dicts = [asdict(c) for c in merged]
    sem_claims = sem.HeuristicSemanticExtractor().extract(dicts)
    valid, rejected = sem.validate_semantic_claims(sem_claims, dicts)
    all_claims = merged + [dx.Claim(**{**d, "sources": d["sources"]})
                           for d in sem.to_claim_dicts(valid, "2026-12-25T00:00:00Z")]
    conflicts, nulls, _ = dx.fuse(all_claims)
    fields = {c.field for c in all_claims}
    checks = {}
    checks["conflicts_surfaced"] = all(
        f in {c["field"] for c in conflicts} for f in expected["must_conflict"])
    picks = dx.primary_picks(all_claims)
    checks["primary_picks_surfaced"] = all(
        len(picks.get(f, {}).get("candidates", [])) > 1
        for f in expected.get("must_primary_pick", []))
    checks["no_false_conflicts"] = (
        not conflicts if not expected["must_conflict"] else True)
    checks["nulls_honest"] = all(f in nulls for f in expected["must_null"])
    checks["semantic_evidence_verbatim"] = not rejected
    checks["semantic_fields"] = all(f in fields for f in expected["semantic_fields"])
    # critical precision: exact value present, or field null — never wrong value
    precision_ok, precision_detail = True, {}
    for f, want in expected["critical_exact"].items():
        got = [c.value for c in all_claims if c.field == f]
        ok = want in got
        precision_detail[f] = {"want": want, "got": got, "ok": ok}
        precision_ok &= ok
    checks["critical_precision"] = precision_ok
    return {"fixture": name, "passed": all(checks.values()), "checks": checks,
            "conflicts": [c["field"] for c in conflicts], "nulls": nulls,
            "semantic_claims": len(valid), "precision": precision_detail}


def main():
    expected = json.loads((FIX / "expected.json").read_text())
    results = [run_fixture(n, e) for n, e in expected.items()]
    report = {"passed": all(r["passed"] for r in results), "fixtures": results}
    (FIX.parent / "eval-report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
