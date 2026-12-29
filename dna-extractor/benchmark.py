#!/usr/bin/env python3
"""Multi-vertical benchmark: public sites, robots polite, honest failures.

Each site extracted with default caps (12 pages, depth 2), then validated.
Writes benchmark/<slug>/ CARD dirs + BENCHMARK.md + benchmark.json.
Failures (robots, fetch, no pages) are recorded, never hidden or retried
with bypass. No outreach, no spending, public info only.
"""
from __future__ import annotations
import json, sys, time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dna_extractor, validator, quality as quality_mod

SITES = [
    ("travel", "collette", "https://www.gocollette.com/en-us/travel-campaigns/small-group-explorations"),  # canonical; old http seed HTTP-errors on redirect
    ("restaurant", "marios-pizza-orlando", "https://mariospizzaorlando.com/"),
    ("beauty", "maracana-barbers", "https://www.maracanabarbers.com/en/"),
    ("museum", "orlando-museum-of-art", "https://omart.org/visit/tickets/"),
    ("real_estate", "kn-premier-realty", "https://www.knpremier.com/"),
    ("travel_agency_baseline", "nostlink", "https://helixmain.duckdns.org/"),
]


EXPECTED_TAXONOMY = {
    "collette": {"travel/tours", "travel/agency"},
    "marios-pizza-orlando": {"food/restaurant/pizza", "food/restaurant"},
    "maracana-barbers": {"beauty/barber", "beauty/salon"},
    "orlando-museum-of-art": {"culture/museum"},
    "kn-premier-realty": {"real-estate/brokerage"},
    "nostlink": {"technology/ai-integration", "travel/agency"},
}


def run_benchmark(sites=SITES, out_root=None):
    out_root = Path(out_root or HERE / "benchmark")
    rows = []
    for vertical, slug, url in sites:
        out = out_root / slug
        row = {"vertical": vertical, "slug": slug, "seed": url}
        t0 = time.perf_counter()
        try:
            s = dna_extractor.run(url, str(out))
            v = validator.validate_dir(str(out))
            row.update({
                "ok": True, "final_url": s["url"],
                "pages": s["pages_crawled"], "sitemap_urls": s["sitemap_urls"],
                "links_discovered": s["links_discovered"],
                "raw_claims": s["raw_claims"], "claims": s["claims"],
                "deduped": s["deduped"], "conflicts": s["conflicts"],
                "critical_nulls": s["nulls"],
                "coverage_pct": s["coverage"]["coverage_pct"],
                "filled": s["coverage"]["filled"],
                "expected": s["coverage"]["expected"],
                "seconds": s["clock"]["total_seconds"],
                "taxonomy": (s.get("taxonomy") or {}).get("category"),
                "taxonomy_correct": (s.get("taxonomy") or {}).get("category")
                    in EXPECTED_TAXONOMY.get(slug, set()),
                "quality": s.get("quality"),
                "enrichment_fields": json.loads(
                    (out / "coverage.json").read_text())["coverage"]
                    .get("enrichment", {}).get("present"),
                "valid": v["valid"], "validation_errors": v["errors"],
                "validation_warnings": v["warnings"]})
        except SystemExit as e:
            row.update({"ok": False, "error": f"SystemExit: {e}",
                        "seconds": round(time.perf_counter() - t0, 3)})
        except Exception as e:
            row.update({"ok": False, "error": f"{type(e).__name__}: {e}",
                        "seconds": round(time.perf_counter() - t0, 3)})
        rows.append(row)
        print(json.dumps(row, default=str))
    doc = {"generated_at": datetime.now(timezone.utc).isoformat(),
           "extractor_version": dna_extractor.VERSION,
           "caps": {"max_pages": 12, "max_depth": 2},
           "rows": rows}
    out_root.mkdir(parents=True, exist_ok=True)
    (out_root / "benchmark.json").write_text(json.dumps(doc, indent=2, default=str))
    (HERE / "BENCHMARK.md").write_text(render_md(doc))
    return doc


def render_md(doc):
    lines = ["# DNA extractor benchmark — multi-vertical, public sites", "",
             f"Generated {doc['generated_at']} · extractor {doc['extractor_version']} · "
             f"caps {doc['caps']['max_pages']} pages / depth {doc['caps']['max_depth']} · "
             "robots honored, no bypass, draft CARDs untrusted, null stays null.", "",
             "| vertical | site | ok | pages | claims (raw→merged) | coverage | "
             "taxonomy | quality | enrichment fields | conflicts | critical nulls | seconds | valid |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in doc["rows"]:
        if r["ok"]:
            lines.append(
                f"| {r['vertical']} | {r['slug']} | yes | {r['pages']} | "
                f"{r['raw_claims']}→{r['claims']} | {r['coverage_pct']}% "
                f"({r['filled']}/{r['expected']}) | {r.get('taxonomy')}"
                f"{'' if r.get('taxonomy_correct') else ' (WRONG)'} | "
                f"{(r.get('quality') or {}).get('score')} "
                f"{(r.get('quality') or {}).get('grade')} | "
                f"{r.get('enrichment_fields')} | {r['conflicts']} | "
                f"{len(r['critical_nulls'])} | {r['seconds']} | "
                f"{'yes' if r['valid'] else 'NO'} |")
        else:
            lines.append(f"| {r['vertical']} | {r['slug']} | **FAILED** | – | – | – | "
                         f"– | – | {r['seconds']} | – |")
    lines += ["", "## Per-site detail", ""]
    for r in doc["rows"]:
        lines.append(f"### {r['vertical']} — {r['slug']}")
        lines.append(f"- seed: {r['seed']}")
        if r["ok"]:
            lines += [f"- final_url: {r['final_url']}",
                      f"- sitemap_urls: {r['sitemap_urls']} · links_discovered: "
                      f"{r['links_discovered']} · deduped: {r['deduped']}",
                      f"- critical_nulls: {', '.join(r['critical_nulls']) or 'none'}",
                      f"- validation_errors: {r['validation_errors'] or 'none'}",
                      f"- validation_warnings: {r['validation_warnings'] or 'none'}",
                      f"- CARD: benchmark/{r['slug']}/CARD.md"]
        else:
            lines.append(f"- **failure: {r['error']}** (recorded, not bypassed)")
        lines.append("")
    ok = [r for r in doc["rows"] if r["ok"]]
    if ok:
        lines += ["## Aggregate (successful sites only)", "",
                  f"- sites ok: {len(ok)}/{len(doc['rows'])}",
                  f"- coverage range: {min(r['coverage_pct'] for r in ok)}–"
                  f"{max(r['coverage_pct'] for r in ok)}%",
                  f"- seconds range: {min(r['seconds'] for r in ok)}–"
                  f"{max(r['seconds'] for r in ok)}s",
                  f"- taxonomy accuracy: {sum(1 for r in ok if r.get('taxonomy_correct'))}/{len(ok)}",
                  f"- quality range: {min((r.get('quality') or {}).get('score', 0) for r in ok)}–"
                  f"{max((r.get('quality') or {}).get('score', 0) for r in ok)}",
                  f"- total conflicts surfaced: {sum(r['conflicts'] for r in ok)}",
                  f"- all CARDs validate: {all(r['valid'] for r in ok)}", ""]
    lines += ["Limits: no JS rendering (JS-heavy sites under-extract), no OCR/PDF "
              "in crawl (same-site PDF text layer only, capped), semantic layer is "
              "evidence-weighted deterministic heuristics evidence-or-null, "
              "price/allergen truth owner/POS-gated. Coverage is fields filled of "
              "34 expected, not correctness — owner confirm is the truth gate.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    run_benchmark()
