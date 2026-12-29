#!/usr/bin/env python3
"""Owner-confirm CLI. Applies owner answers only; invents nothing.

Answers JSON format:
{
  "identity.phone": "555-123-4567",                  // supply/correct value
  "identity.name": {"value": "Joe's Pizza", "confirm": true},
  "_confirm_fields": ["identity.hours"],             // confirm top-ranked draft
  "_reject_fields": ["visual.logo_candidate"],       // drop draft claims
  "_confirm_null": ["doors.booking"]                 // owner confirms null
}
Output: new CARD.md version+1, previous_hash = prior record_hash,
hash chain over canonical claims + previous_hash. Status becomes
owner-confirmed only when no critical nulls/conflicts remain, else
partially-confirmed. Draft claims superseded by an owner value are kept
in appendix history with status superseded, never silently deleted.
"""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path

CRITICAL = ["identity.name", "identity.phone", "identity.email", "identity.address",
            "identity.hours", "offers.items", "policies.allergen",
            "doors.booking", "doors.ordering"]
OWNER_RANK = 100


def now():
    return datetime.now(timezone.utc).isoformat()


def parse_frontmatter(md):
    fm = {}
    m = re.match(r"^---\n(.*?)\n---", md, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip()
    return fm


def record_hash(claims, previous_hash):
    canonical = json.dumps({"claims": claims, "previous_hash": previous_hash},
                           sort_keys=True, default=str)
    return hashlib.sha256(canonical.encode()).hexdigest()


def apply_answers(claims_doc, answers, previous_version=1, previous_hash=None,
                  card_id="dna-card", source_url=""):
    claims = [dict(c) for c in claims_doc.get("claims", [])]
    applied, confirmed_null = [], []
    for field_, ans in answers.items():
        if field_.startswith("_"):
            continue
        value = ans.get("value") if isinstance(ans, dict) else ans
        if value in (None, "", [], {}):
            continue
        for c in claims:
            if c["field"] == field_ and c.get("status") != "owner-confirmed":
                c["status"] = "superseded"
        claims.append({
            "field": field_, "value": value, "source_url": "owner-confirm",
            "fetched_at": now(), "extractor": "owner-confirm",
            "extractor_version": "0.1.0", "evidence": "owner supplied answer",
            "confidence": 1.0, "status": "owner-confirmed",
            "source_kind": "owner", "source_rank": OWNER_RANK,
            "sources": ["owner-confirm"]})
        applied.append(field_)
    for field_ in answers.get("_confirm_fields", []):
        cands = [c for c in claims if c["field"] == field_
                 and c.get("status") in ("draft", "inferred")]
        if cands:
            top = max(cands, key=lambda c: (c.get("source_rank", 0),
                                            c.get("confidence", 0)))
            top["status"] = "owner-confirmed"
            top["confidence"] = 1.0
            applied.append(field_)
            for c in cands:
                if c is not top:
                    c["status"] = "superseded"
    for field_ in answers.get("_reject_fields", []):
        for c in claims:
            if c["field"] == field_ and c.get("status") != "owner-confirmed":
                c["status"] = "rejected"
        applied.append(f"reject:{field_}")
    confirmed_null = list(answers.get("_confirm_null", []))
    active = [c for c in claims if c.get("status") not in ("superseded", "rejected")]
    fields_present = {c["field"] for c in active}
    nulls = [f for f in CRITICAL if f not in fields_present and f not in confirmed_null]
    # conflicts remain only among active singleton values
    conflicts = []
    for f in ("identity.name", "identity.phone", "identity.email",
              "identity.address", "identity.hours"):
        vals = {json.dumps(c["value"], sort_keys=True, default=str)
                for c in active if c["field"] == f}
        if len(vals) > 1:
            conflicts.append(f)
    version = int(previous_version) + 1
    digest = record_hash(active, previous_hash)
    status = ("owner-confirmed" if not nulls and not conflicts
              else "partially-confirmed")
    questions = [f"{f} still null — owner to supply or confirm null." for f in nulls]
    questions += [f"{f} still has multiple active values — owner picks one."
                  for f in conflicts]
    doc = {"url": source_url or claims_doc.get("url", ""), "version": version,
           "status": status, "record_hash": f"sha256:{digest}",
           "previous_version": int(previous_version),
           "previous_hash": previous_hash, "claims": claims,
           "active_claims": len(active), "applied": applied,
           "confirmed_null": confirmed_null, "nulls": nulls,
           "conflicts": conflicts, "owner_questions": questions}
    md = render_card(doc, card_id)
    return doc, md


def render_card(doc, card_id):
    lines = ["---", "format: business-card/0.1", f"id: {card_id}",
             f"version: {doc['version']}", f"status: {doc['status']}",
             f"record_hash: {doc['record_hash']}",
             f"previous_version: {doc['previous_version']}",
             f"previous_hash: {doc['previous_hash']}",
             f"source_url: {doc['url']}", f"confirmed_at: {now()}", "---", "",
             f"# CARD v{doc['version']} — {doc['status']}", "",
             "## Acting layer", ""]
    active = [c for c in doc["claims"]
              if c.get("status") not in ("superseded", "rejected")]
    for c in sorted(active, key=lambda x: x["field"]):
        v = c["value"] if isinstance(c["value"], str) else json.dumps(c["value"], default=str)
        lines.append(f"- **{c['field']}**: {v} _({c['status']}, conf {c['confidence']}, "
                     f"evidence: {c['evidence']})_")
    lines += ["", "## Nulls (never invented)", ""]
    lines += [f"- {n}: null" for n in doc["nulls"]] or ["- none"]
    lines += [f"- {n}: null (owner-confirmed)" for n in doc["confirmed_null"]]
    lines += ["", "## Owner questions", ""]
    lines += [f"{i+1}. {q}" for i, q in enumerate(doc["owner_questions"])] or ["- none"]
    lines += ["", "## Appendix — superseded/rejected history (never quoted)", ""]
    hist = [c for c in doc["claims"] if c.get("status") in ("superseded", "rejected")]
    lines += [f"- {c['field']}: {c['value']} ({c['status']}, {c['source_url']})"
              for c in hist] or ["- none"]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Apply owner answers, bump CARD version")
    ap.add_argument("--dir", required=True, help="sample dir with CARD.md + claims.json")
    ap.add_argument("--answers", help="answers JSON path")
    ap.add_argument("--init-answers", action="store_true",
                    help="write answers template from owner questions, then exit")
    ap.add_argument("--out", help="output dir (default: same dir)")
    a = ap.parse_args(argv)
    d = Path(a.dir)
    claims_doc = json.loads((d / "claims.json").read_text())
    fm = parse_frontmatter((d / "CARD.md").read_text())
    if a.init_answers:
        tmpl = {f: None for f in claims_doc.get("nulls", [])}
        tmpl["_confirm_fields"] = []
        tmpl["_confirm_null"] = []
        tmpl["_questions"] = claims_doc.get("owner_questions", [])
        (d / "answers.template.json").write_text(json.dumps(tmpl, indent=2))
        print(json.dumps({"template": str(d / "answers.template.json"),
                          "questions": len(tmpl["_questions"])}, indent=2))
        return 0
    if not a.answers:
        ap.error("--answers required unless --init-answers")
    answers = {k: v for k, v in json.loads(Path(a.answers).read_text()).items()
               if v is not None and not k.startswith("_questions")}
    prev_hash = fm.get("record_hash") or claims_doc.get("record_hash")
    doc, md = apply_answers(claims_doc, answers,
                            previous_version=int(fm.get("version", 1)),
                            previous_hash=prev_hash,
                            card_id=fm.get("id", "dna-card"),
                            source_url=fm.get("source_url", ""))
    out = Path(a.out or a.dir); out.mkdir(parents=True, exist_ok=True)
    (out / "CARD.md").write_text(md)
    (out / "claims.json").write_text(json.dumps(doc, indent=2, default=str))
    print(json.dumps({k: doc[k] for k in
                      ("version", "status", "record_hash", "previous_version",
                       "previous_hash", "applied", "nulls", "conflicts")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
