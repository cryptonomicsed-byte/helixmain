#!/usr/bin/env python3
"""Onboarding clock report: seed -> draft CARD timing + coverage per sample."""
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).parent


def collect(samples_dir=ROOT / "samples"):
    rows = []
    for d in sorted(Path(samples_dir).iterdir()):
        if not (d / "clock.json").exists():
            continue
        clock = json.loads((d / "clock.json").read_text())
        cov = json.loads((d / "coverage.json").read_text())
        claims = json.loads((d / "claims.json").read_text())
        totals = cov["coverage"]["totals"]
        total = clock["total_seconds"]
        rows.append({
            "sample": d.name, "url": clock.get("url", ""),
            "total_seconds": total, "stages": clock.get("stages", {}),
            "pages_crawled": cov["gate"]["pages_crawled"],
            "merged_claims": cov["gate"]["merged_claims"],
            "claims_per_second": round(cov["gate"]["merged_claims"] / total, 1) if total else None,
            "coverage_pct": totals["coverage_pct"],
            "filled": totals["filled"], "expected": totals["expected"],
            "critical_nulls": claims.get("nulls", []),
            "conflicts": len(claims.get("conflicts", [])),
            "owner_questions": len(claims.get("owner_questions", [])),
            "version": claims.get("version", 1), "status": claims.get("status", "draft"),
        })
    return rows


def render(rows):
    lines = ["# Onboarding clock report", "",
             "Seed URL -> gathered claims -> draft CARD. Owner-confirm time excluded.",
             "", "| sample | seconds | pages | claims | claims/s | coverage | critical nulls | conflicts | questions |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['sample']} | {r['total_seconds']} | {r['pages_crawled']} | "
                     f"{r['merged_claims']} | {r['claims_per_second']} | "
                     f"{r['coverage_pct']}% ({r['filled']}/{r['expected']}) | "
                     f"{len(r['critical_nulls'])} | {r['conflicts']} | {r['owner_questions']} |")
    lines += ["", "## Stages", ""]
    for r in rows:
        lines.append(f"- {r['sample']}: " + ", ".join(
            f"{k} {v}s" for k, v in r["stages"].items()))
    lines += ["", "## Critical nulls remaining (owner answers needed)", ""]
    for r in rows:
        lines.append(f"- {r['sample']}: {', '.join(r['critical_nulls']) or 'none'}")
    return "\n".join(lines) + "\n"


def main():
    rows = collect()
    (ROOT / "ONBOARDING-CLOCK.md").write_text(render(rows))
    (ROOT / "onboarding-clock.json").write_text(json.dumps(rows, indent=2))
    print(json.dumps(rows, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
