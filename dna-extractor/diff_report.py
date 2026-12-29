#!/usr/bin/env python3
"""Real re-extraction diff: prior claims.json vs fresh claims.json.

record_hash churns every run (fetched_at + extractor_version are inside
the canonical claims), so content identity uses content_hash: sha256 over
sorted (field, value, status, source_kind) only. A zero content diff with
a changed record_hash means the site did not change — only the clock did.
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path

import living


def content_hash(claims) -> str:
    rows = sorted(
        (c["field"], json.dumps(c["value"], sort_keys=True, default=str),
         c.get("status", "draft"), c.get("source_kind", "visible"))
        for c in claims)
    return "sha256:" + hashlib.sha256(
        json.dumps(rows, sort_keys=True).encode()).hexdigest()


def diff_dirs(old_dir, new_dir) -> dict:
    old = json.loads((Path(old_dir) / "claims.json").read_text())
    new = json.loads((Path(new_dir) / "claims.json").read_text())
    d = living.card_diff(old, new)
    d.update({
        "url": new.get("url"),
        "old_content_hash": content_hash(old["claims"]),
        "new_content_hash": content_hash(new["claims"]),
        "content_identical": content_hash(old["claims"]) == content_hash(new["claims"]),
        "record_hash_changed": old.get("record_hash") != new.get("record_hash"),
        "old_claims": len(old["claims"]), "new_claims": len(new["claims"]),
        "note": "record_hash includes fetched_at/extractor_version and churns "
                "per run; content_hash is the change signal.",
    })
    return d


def main(argv=None):
    ap = argparse.ArgumentParser(description="Diff two extraction dirs (real re-extraction)")
    ap.add_argument("old_dir"); ap.add_argument("new_dir")
    ap.add_argument("--out", help="write diff.json + DIFF.md here")
    ap.add_argument("--title", default="Re-extraction diff")
    a = ap.parse_args(argv)
    d = diff_dirs(a.old_dir, a.new_dir)
    if a.out:
        out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
        (out / "diff.json").write_text(json.dumps(d, indent=2, default=str))
        md = living.diff_markdown(d, a.title)
        md += (f"\n- Content identical: {d['content_identical']} "
               f"({d['old_claims']} -> {d['new_claims']} claims)\n"
               f"- content_hash: `{d['old_content_hash'][:23]}…` -> "
               f"`{d['new_content_hash'][:23]}…`\n"
               f"- record_hash changed (clock/version churn): "
               f"{d['record_hash_changed']}\n")
        (out / "DIFF.md").write_text(md)
    print(json.dumps(d, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
