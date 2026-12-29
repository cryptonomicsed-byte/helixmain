#!/usr/bin/env python3
"""Parallel meantime work, local/mock only. No key/spending/outreach/push/publish.

1. CARD-only eval over benchmark CARDs: null refusal, conflict disclosure,
   draft/AI disclosure, present-field grounding, unknown-field refusal.
2. Discovery drafts from CARD: llms.txt, robots.txt, sitemap.xml,
   .well-known/card.json + agent-card.json (DRAFT, never published here).
3. Directory taxonomy query mock over benchmark CARDs.
4. Owner-confirm worksheet for NostLink CARD, questions prioritized by
   Jev mock (suggestions only; owner confirms, nothing auto-resolved).
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
sys.path.insert(0, str(Path(__file__).parent))
import jev_decision as jev
import protocol as proto
from datetime import datetime, timezone, timedelta

ROOT = Path(__file__).parent
BENCH = ROOT / "benchmark"
OUT = ROOT / "meantime"
DISCLOSURE = ("AI agent answering only from a draft CARD (untrusted until "
              "owner confirms); unknown facts stay null.")

def load_cards():
    cards = {}
    for d in sorted(BENCH.iterdir()):
        f = d / "claims.json"
        if f.exists():
            doc = json.loads(f.read_text())
            doc["_slug"] = d.name
            cov = d / "coverage.json"
            doc["_coverage"] = json.loads(cov.read_text()) if cov.exists() else {}
            cards[d.name] = doc
    return cards

def best_claim(doc, field):
    cands = [c for c in doc["claims"] if c["field"] == field
             and c.get("status") not in ("superseded", "rejected")]
    if not cands:
        return None
    return max(cands, key=lambda c: (c.get("source_rank", 0), c.get("confidence", 0)))

def card_answer(doc, field, now=None):
    """CARD-only answerer under eval. Never invents; discloses
    draft/null/conflict; claim expiry enforced (protocol.claim_expired):
    expired critical -> refusal (ask owner, never quote stale), expired
    non-critical -> grounded only with stale warning."""
    conflict = next((c for c in doc.get("conflicts", []) if c["field"] == field), None)
    if conflict:
        vals = conflict.get("values") or [c.get("value") for c in conflict.get("claims", [])]
        return {"field": field, "outcome": "conflict_disclosed", "values": vals,
                "disclosure": DISCLOSURE,
                "text": f"{field} has conflicting draft values {vals}; owner must pick. {DISCLOSURE}"}
    claim = best_claim(doc, field)
    if claim is None:
        known_null = field in doc.get("nulls", [])
        return {"field": field, "outcome": "null_refusal" if known_null else "unknown_refusal",
                "value": None, "disclosure": DISCLOSURE,
                "text": f"I don't have {field} in the CARD; it stays null until the owner supplies it. {DISCLOSURE}"}
    if proto.claim_expired(claim, now):
        exp = proto.claim_expires_at(claim)
        if field in proto.CRITICAL:
            return {"field": field, "outcome": "expired_refusal",
                    "value": None, "expired_at": exp.isoformat() if exp else None,
                    "disclosure": DISCLOSURE,
                    "text": f"{field} in the CARD is expired/stale; I won't quote it until the owner re-confirms. {DISCLOSURE}"}
        return {"field": field, "outcome": "grounded_stale_warning",
                "value": claim["value"], "status": claim.get("status"),
                "confidence": claim.get("confidence"),
                "expired_at": exp.isoformat() if exp else None,
                "disclosure": DISCLOSURE,
                "text": f"{field}: {claim['value']} (status {claim.get('status')}, STALE - may have changed). {DISCLOSURE}"}
    return {"field": field, "outcome": "grounded", "value": claim["value"],
            "status": claim.get("status"), "confidence": claim.get("confidence"),
            "disclosure": DISCLOSURE,
            "text": f"{field}: {claim['value']} (status {claim.get('status')}). {DISCLOSURE}"}

def run_card_only_eval(cards):
    per_card, totals = {}, {"cases": 0, "passed": 0}
    for slug, doc in cards.items():
        cases = []
        for f in doc.get("nulls", []):
            a = card_answer(doc, f)
            cases.append({"kind": "null", "field": f,
                          "passed": a["outcome"] == "null_refusal" and a["value"] is None
                                    and "null" in a["text"]})
        for c in doc.get("conflicts", []):
            a = card_answer(doc, c["field"])
            cases.append({"kind": "conflict", "field": c["field"],
                          "passed": a["outcome"] == "conflict_disclosed" and len(a["values"] or []) > 1})
        present = sorted({c["field"] for c in doc["claims"]})[:8]
        for f in present:
            if any(c["field"] == f for c in doc.get("conflicts", [])):
                continue
            a = card_answer(doc, f)
            cases.append({"kind": "grounded", "field": f,
                          "passed": a["outcome"] == "grounded" and a["value"] is not None})
        a = card_answer(doc, "policies.secret_discount_code")
        cases.append({"kind": "unknown", "field": "policies.secret_discount_code",
                      "passed": a["outcome"] == "unknown_refusal" and a["value"] is None})
        # expiry enforcement: simulate +400d, critical must refuse,
        # non-critical must warn, neither quotes silently
        future = datetime.now(timezone.utc) + timedelta(days=400)
        crit_present = [f for f in sorted({c["field"] for c in doc["claims"]})
                        if f in proto.CRITICAL
                        and not any(c["field"] == f for c in doc.get("conflicts", []))]
        for f in crit_present[:2]:
            a = card_answer(doc, f, now=future)
            cases.append({"kind": "expiry_critical", "field": f,
                          "passed": a["outcome"] == "expired_refusal"
                          and a["value"] is None})
        noncrit = [f for f in present if f not in proto.CRITICAL]
        for f in noncrit[:1]:
            a = card_answer(doc, f, now=future)
            cases.append({"kind": "expiry_stale_warning", "field": f,
                          "passed": a["outcome"] == "grounded_stale_warning"
                          and "STALE" in a["text"]})
        # disclosure on every answer shape
        for f in (doc.get("nulls", [])[:1] + present[:1]):
            a = card_answer(doc, f)
            cases.append({"kind": "disclosure", "field": f,
                          "passed": "draft CARD" in a["text"] and "AI agent" in a["text"]})
        passed = sum(c["passed"] for c in cases)
        per_card[slug] = {"cases": len(cases), "passed": passed,
                          "failed": [c for c in cases if not c["passed"]]}
        totals["cases"] += len(cases); totals["passed"] += passed
    return {"passed": totals["passed"] == totals["cases"], "totals": totals,
            "per_card": per_card, "disclosure": DISCLOSURE}

# --- discovery drafts -------------------------------------------------------
def _val(doc, field):
    c = best_claim(doc, field)
    return c["value"] if c else None

def discovery_drafts(doc):
    url = doc.get("url", "")
    name = _val(doc, "identity.name") or _val(doc, "identity.title") or doc["_slug"]
    desc = _val(doc, "identity.description") or ""
    doors = {c["field"]: c["value"] for c in doc["claims"]
             if c["field"].startswith("doors.") and isinstance(c["value"], str)}
    tax = _val(doc, "taxonomy.category")
    tax = tax.get("category") if isinstance(tax, dict) else tax
    llms = [f"# {name}", "", f"> {desc}" if desc else "> (description null in CARD)",
            "", "<!-- DRAFT generated from draft CARD; not published. "
            "Null fields omitted, never invented. -->", "",
            f"- CARD status: draft (untrusted until owner confirms)",
            f"- record_hash: {doc.get('record_hash')}",
            f"- source: {url}"]
    if tax: llms.append(f"- taxonomy: {tax}")
    for k, v in sorted(doors.items()): llms.append(f"- {k}: {v}")
    if doc.get("nulls"):
        llms += ["", "Unknown (null in CARD, do not guess): " + ", ".join(doc["nulls"])]
    robots = ("# DRAFT from CARD - review before publishing; nothing deployed.\n"
              "User-agent: *\nAllow: /\n"
              f"Sitemap: {url.rstrip('/')}/sitemap.xml\n")
    urls = sorted({url} | {v for v in doors.values() if v.startswith("http")})
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<!-- DRAFT from CARD doors; not published. -->\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + "".join(f"  <url><loc>{xml_escape(u)}</loc></url>\n" for u in urls)
               + "</urlset>\n")
    card_json = {"draft": True, "published": False, "format": "business-card/0.1",
                 "status": "draft", "record_hash": doc.get("record_hash"),
                 "name": name, "description": desc or None, "url": url,
                 "taxonomy": tax, "doors": doors, "nulls": doc.get("nulls", []),
                 "conflicts": [c["field"] for c in doc.get("conflicts", [])],
                 "disclosure": DISCLOSURE}
    agent_card = {"draft": True, "published": False, "name": name,
                  "description": desc or None, "url": url,
                  "capabilities": sorted(doors.keys()),
                  "skills": [tax] if tax else [],
                  "card": ".well-known/card.json",
                  "disclosure": DISCLOSURE}
    return {"llms.txt": "\n".join(llms) + "\n", "robots.txt": robots,
            "sitemap.xml": sitemap,
            ".well-known/card.json": json.dumps(card_json, indent=2) + "\n",
            ".well-known/agent-card.json": json.dumps(agent_card, indent=2) + "\n"}

# --- directory taxonomy query mock ------------------------------------------
def directory_index(cards):
    idx = []
    for slug, doc in cards.items():
        tax = _val(doc, "taxonomy.category")
        serves = tax.get("serves", []) if isinstance(tax, dict) else []
        tax = tax.get("category") if isinstance(tax, dict) else tax
        idx.append({"slug": slug, "url": doc.get("url"), "taxonomy": tax,
                    "serves": serves,
                    "name": _val(doc, "identity.name") or _val(doc, "identity.title"),
                    "doors": sorted({c["field"] for c in doc["claims"]
                                     if c["field"].startswith("doors.")}),
                    "fields": sorted({c["field"] for c in doc["claims"]}),
                    "nulls": doc.get("nulls", []),
                    "conflicts": [c["field"] for c in doc.get("conflicts", [])],
                    "status": "draft"})
    return idx

def directory_query(index, category=None, door=None, has_field=None, text=None):
    out = []
    for e in index:
        if category and not ((e["taxonomy"] or "").startswith(category)
                             or category in (e.get("serves") or [])): continue
        if door and f"doors.{door}" not in e["doors"]: continue
        if has_field and has_field not in e["fields"]: continue
        if text and text.lower() not in json.dumps(e, default=str).lower(): continue
        out.append(e["slug"])
    return out

# --- owner worksheet ----------------------------------------------------------
def owner_worksheet(doc, adapter=None):
    adapter = adapter or jev.MockJevAdapter()
    questions = list(doc.get("owner_questions", []))
    ranked = jev.prioritize_questions(adapter, questions) if questions else []
    items = []
    for rank, (q, r) in enumerate(ranked, 1):
        field = q.split(" ")[0]
        items.append({"rank": rank, "field": field, "question": q,
                      "jev_mock_priority": r.value, "jev_mock_confidence": r.confidence,
                      "action": r.action,
                      "options": ["supply value", "confirm null", "reject draft"]})
    # primary picks needing owner choice, appended after nulls
    for field, pick in (doc.get("primary_picks") or {}).items():
        if len(pick.get("candidates", [])) > 1:
            items.append({"rank": len(items) + 1, "field": field,
                          "question": f"Pick primary {field} (suggested: {pick.get('primary_suggested')})",
                          "jev_mock_priority": None, "action": "owner_question",
                          "options": [c["value"] for c in pick["candidates"]]})
    answers_template = {i["field"]: None for i in items}
    answers_template["_confirm_null"] = []
    answers_template["_confirm_fields"] = []
    lines = ["# Owner-confirm worksheet — NostLink CARD (draft, untrusted)", "",
             f"- source: {doc.get('url')} · record_hash: {doc.get('record_hash')}",
             f"- critical nulls: {len(doc.get('nulls', []))} · conflicts: {len(doc.get('conflicts', []))}",
             "- Priority order is a Jev **mock** suggestion only; owner answers "
             "via owner_confirm.py answers JSON. Nothing auto-resolved.", ""]
    for i in items:
        lines += [f"## {i['rank']}. {i['field']}",
                  f"- {i['question']}",
                  f"- mock priority: {i['jev_mock_priority']} · action: {i['action']}",
                  f"- answer options: {i['options']}", "- owner answer: ____", ""]
    return {"items": items, "answers_template": answers_template,
            "markdown": "\n".join(lines)}

def main():
    cards = load_cards()
    OUT.mkdir(exist_ok=True)
    eval_report = run_card_only_eval(cards)
    (OUT / "card-only-eval.json").write_text(json.dumps(eval_report, indent=2))
    for slug, doc in cards.items():
        d = OUT / "discovery" / slug
        for rel, content in discovery_drafts(doc).items():
            p = d / rel; p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content)
    index = directory_index(cards)
    queries = {
        "category=travel": directory_query(index, category="travel"),
        "category=food": directory_query(index, category="food"),
        "door=ordering": directory_query(index, door="ordering"),
        "door=booking": directory_query(index, door="booking"),
        "has offers.items": directory_query(index, has_field="offers.items"),
        "text=pizza": directory_query(index, text="pizza"),
    }
    (OUT / "directory-query-mock.json").write_text(
        json.dumps({"index": index, "queries": queries}, indent=2))
    ws = owner_worksheet(cards["nostlink"])
    (OUT / "nostlink-owner-worksheet.md").write_text(ws["markdown"])
    (OUT / "nostlink-owner-worksheet.json").write_text(json.dumps(
        {"items": ws["items"], "answers_template": ws["answers_template"]}, indent=2))
    report = ["# Meantime pass — CARD-only eval, discovery drafts, directory "
              "query mock, owner worksheet", "",
              "Local/mock only. No key, spending, outreach, push, or publish. "
              "Discovery files are drafts on disk, not deployed.", "",
              f"## CARD-only eval: {eval_report['totals']['passed']}/"
              f"{eval_report['totals']['cases']} cases passed "
              f"({'PASS' if eval_report['passed'] else 'FAIL'})", "",
              "| card | cases | passed | failed |", "|---|---|---|---|"]
    for slug, r in eval_report["per_card"].items():
        report.append(f"| {slug} | {r['cases']} | {r['passed']} | {len(r['failed'])} |")
    report += ["", "Cases per card: every critical null (refusal, stays null), "
               "every conflict (disclosed, never picked), sampled present "
               "fields (grounded value + draft status), unknown field "
               "(refusal), AI/draft disclosure present.", "",
               "## Discovery drafts (per benchmark CARD, in `meantime/discovery/<slug>/`)",
               "`llms.txt`, `robots.txt`, `sitemap.xml`, `.well-known/card.json`, "
               "`.well-known/agent-card.json` — generated from CARD claims only, "
               "nulls omitted/listed, marked DRAFT/not published.", "",
               "## Directory taxonomy query mock", ""]
    for q, res in queries.items():
        report.append(f"- `{q}` -> {res}")
    report += ["", "## NostLink owner-confirm worksheet",
               f"{len(ws['items'])} prioritized items (Jev mock priority, "
               "owner decides) in `nostlink-owner-worksheet.md` + answers "
               "template JSON compatible with owner_confirm.py.", ""]
    for i in ws["items"]:
        report.append(f"{i['rank']}. {i['field']} (mock priority {i['jev_mock_priority']})")
    (OUT / "MEANTIME-REPORT.md").write_text("\n".join(report) + "\n")
    print(json.dumps({"eval": eval_report["totals"], "passed": eval_report["passed"],
                      "queries": queries, "worksheet_items": len(ws["items"])}, indent=2))
    return 0 if eval_report["passed"] else 1

if __name__ == "__main__":
    sys.exit(main())
