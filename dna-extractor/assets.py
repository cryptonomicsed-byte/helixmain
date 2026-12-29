#!/usr/bin/env python3
"""Generate QR landing + footprint drafts + directory packet from a CARD dir.

Evidence only: every rendered fact comes from claims.json; nulls are
omitted, never invented. Drafts only — nothing posted, submitted, or sent.
Static HTML landing is the QR target once hosted; no fake QR is drawn.
"""
from __future__ import annotations
import argparse, html, json, re
from pathlib import Path
from urllib.parse import urlparse

JUNK_SOCIAL = ("sharer", "intent/", "policy", "about/basics", "legal/", "/share")
DOOR_LABELS = [("doors.ordering", "Order"), ("doors.booking", "Book"),
               ("doors.menu", "Menu"), ("doors.website", "Website")]


def load(card_dir):
    d = Path(card_dir)
    doc = json.loads((d / "claims.json").read_text())
    by = {}
    for c in doc["claims"]:
        by.setdefault(c["field"], []).append(c)
    for cs in by.values():
        cs.sort(key=lambda c: (-c.get("source_rank", 0), -c.get("confidence", 0),
                               -len(c.get("sources") or [])))
    return doc, by


def best(by, field):
    cs = by.get(field) or []
    return cs[0]["value"] if cs else None


def primary(doc, by, field):
    pick = (doc.get("primary_picks") or {}).get(field)
    return pick["primary_suggested"] if pick else best(by, field)


def fmt_address(v):
    if isinstance(v, dict):
        parts = [v.get("streetAddress"), v.get("addressLocality"),
                 v.get("addressRegion"), v.get("postalCode")]
        return ", ".join(str(p) for p in parts if p) or None
    return str(v) if v else None


def safe_url(u):
    """Only http(s) hrefs/srcs render; javascript:/data:/vbscript: from
    extracted claims must never reach the landing page."""
    return str(u) if urlparse(str(u)).scheme in ("http", "https") else None


def clean_social(by):
    out, seen = [], set()
    for c in by.get("doors.social", []):
        u = str(c["value"])
        path = urlparse(u).path.strip("/")
        if not safe_url(u) or any(j in u for j in JUNK_SOCIAL) or not path or u in seen:
            continue
        seen.add(u)
        out.append(u)
    return out


def palette(by):
    colors = []
    tc = best(by, "visual.theme_color")
    if tc:
        colors.append(str(tc))
    for c in by.get("visual.palette_candidate", []):
        col = (c["value"] or {}).get("color") if isinstance(c["value"], dict) else None
        if col and col not in colors and col.lower() not in ("#fff", "#ffffff", "#000", "#000000"):
            colors.append(col)
    return colors[:5] or ["#1f2937", "#b45309", "#f7f3ea"]  # neutral fallback, no palette evidence


def landing_html(doc, by):
    name = best(by, "identity.name") or best(by, "identity.title") or "Business"
    desc = best(by, "identity.description")
    logo = safe_url(best(by, "visual.logo") or best(by, "visual.icon")
                    or best(by, "visual.og_image") or "")
    colors = [c for c in palette(by)
              if re.fullmatch(r"#[0-9a-fA-F]{3,8}", str(c))] or ["#1f2937", "#b45309", "#f7f3ea"]
    doors = []
    for field, label in DOOR_LABELS:
        v = safe_url(best(by, field) or "")
        if v:
            doors.append((label, v))
    phone, email = primary(doc, by, "identity.phone"), primary(doc, by, "identity.email")
    address = fmt_address(primary(doc, by, "identity.address"))
    hours = best(by, "identity.hours")
    offers = [c["value"] for c in by.get("offers.items", [])[:8]
              if isinstance(c["value"], dict) and c["value"].get("name")]
    esc = html.escape
    door_html = "".join(f'<a class="door" href="{esc(u)}">{esc(l)}</a>' for l, u in doors)
    social_html = "".join(f'<a href="{esc(u)}">{esc(urlparse(u).netloc.replace("www.",""))}</a>'
                          for u in clean_social(by))
    offer_html = "".join(
        f"<li>{esc(str(o['name']))}" + (f" — {esc(str(o['price']))}" if o.get("price") else "") + "</li>"
        for o in offers)
    contact = "".join(f"<p>{esc(str(x))}</p>" for x in
                      [phone, email, address,
                       " · ".join(hours) if isinstance(hours, list) else hours] if x)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(str(name))}</title>
<meta name="description" content="{esc(str(desc or ''))}">
<style>
:root{{--ink:{colors[0]};--accent:{colors[1] if len(colors)>1 else colors[0]};--paper:#F7F3EA}}
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,sans-serif;background:var(--paper);color:#14201e}}
main{{max-width:560px;margin:0 auto;padding:32px 20px 48px}}
header{{background:var(--ink);color:#fff;border-radius:20px;padding:28px 24px}}
header img{{max-height:72px;max-width:200px;object-fit:contain;background:#fff;border-radius:12px;padding:6px}}
h1{{margin:14px 0 6px;font-size:28px;line-height:1.15}}p{{line-height:1.5}}
.doors{{display:grid;gap:12px;margin:22px 0}}
.door{{display:block;text-align:center;padding:16px;border-radius:14px;background:var(--accent);
color:#fff;text-decoration:none;font-weight:700;font-size:17px}}
.card{{background:#fff;border-radius:16px;padding:18px 20px;margin:14px 0}}
.social a{{margin-right:14px;color:var(--ink);font-weight:600}}
footer{{font-size:12px;opacity:.65;margin-top:26px;word-break:break-all}}
</style></head><body><main>
<header>{f'<img src="{esc(str(logo))}" alt="{esc(str(name))} logo">' if logo else ''}
<h1>{esc(str(name))}</h1>{f'<p>{esc(str(desc))}</p>' if desc else ''}</header>
<nav class="doors">{door_html}</nav>
{f'<section class="card"><h2>Offerings</h2><ul>{offer_html}</ul></section>' if offer_html else ''}
{f'<section class="card"><h2>Contact</h2>{contact}</section>' if contact else ''}
{f'<section class="card social">{social_html}</section>' if social_html else ''}
<footer>AI-generated draft from public sources — owner confirmation required before publishing.
CARD {esc(str(doc.get('record_hash','')))} · Source {esc(str(doc.get('url','')))}</footer>
</main></body></html>
"""


def footprint(doc, by):
    """Social/post copy drafts; each cites the claim fields it used."""
    name = best(by, "identity.name") or best(by, "identity.title")
    desc = best(by, "identity.description")
    taxonomy = best(by, "taxonomy.category")
    cat = taxonomy.get("category") if isinstance(taxonomy, dict) else None
    ordering, booking = best(by, "doors.ordering"), best(by, "doors.booking")
    menu = best(by, "doors.menu")
    offers = [c["value"]["name"] for c in by.get("offers.items", [])[:3]
              if isinstance(c["value"], dict) and c["value"].get("name")]
    drafts = []
    if name and desc:
        drafts.append({"kind": "intro_post", "text": f"{name} — {desc}",
                       "evidence": ["identity.name", "identity.description"]})
    if name and offers:
        drafts.append({"kind": "offerings_post",
                       "text": f"At {name}: " + ", ".join(map(str, offers)) + ".",
                       "evidence": ["identity.name", "offers.items"]})
    if name and (ordering or booking or menu):
        door = ordering or booking or menu
        kind = "ordering" if ordering else "booking" if booking else "menu"
        drafts.append({"kind": "door_post",
                       "text": f"{'Order from' if kind=='ordering' else 'Book with' if kind=='booking' else 'See the menu at'} {name}: {door}",
                       "evidence": ["identity.name", f"doors.{kind}"]})
    if name:
        drafts.append({"kind": "review_request_draft",
                       "text": f"Visited {name} recently? A review helps neighbors find us. Thank you!",
                       "evidence": ["identity.name"],
                       "note": "draft only; send only to consenting customers, no incentives"})
    if name and desc:
        drafts.append({"kind": "gbp_post_draft", "text": f"{name}: {desc}",
                       "evidence": ["identity.name", "identity.description"]})
    return {"status": "drafts-evidence-only-not-posted", "name": name,
            "category": cat, "drafts": drafts,
            "nulls_not_invented": doc.get("nulls", [])}


def directory_packet(doc, by):
    return {
        "status": "draft-not-submitted-owner-confirm-required",
        "submit_surface": "https://dashboard.iadooh.duckdns.org/submit",
        "name": best(by, "identity.name") or best(by, "identity.title"),
        "category": (best(by, "taxonomy.category") or {}).get("category")
                    if isinstance(best(by, "taxonomy.category"), dict) else None,
        "description": best(by, "identity.description"),
        "website": best(by, "doors.website") or doc.get("url"),
        "phone_primary_suggested": primary(doc, by, "identity.phone"),
        "email_primary_suggested": primary(doc, by, "identity.email"),
        "address_primary_suggested": fmt_address(primary(doc, by, "identity.address")),
        "hours": best(by, "identity.hours"),
        "doors": {f: best(by, f) for f, _ in DOOR_LABELS if best(by, f)},
        "social": clean_social(by),
        "card_record_hash": doc.get("record_hash"),
        "nulls": doc.get("nulls", []),
        "conflicts": [c["field"] for c in doc.get("conflicts", [])],
        "owner_checklist": ["confirm primary phone/email/address",
                            "confirm hours and doors", "approve listing text",
                            "submit manually — packet never auto-submits"],
    }


def generate(card_dir, out_dir):
    doc, by = load(card_dir)
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    (out / "landing.html").write_text(landing_html(doc, by))
    fp = footprint(doc, by)
    (out / "footprint.json").write_text(json.dumps(fp, indent=2, default=str))
    md = ["# Footprint drafts — evidence only, not posted", ""]
    for d in fp["drafts"]:
        md += [f"## {d['kind']}", "", d["text"], "",
               f"_evidence: {', '.join(d['evidence'])}_", ""]
    md += ["Nulls not invented: " + ", ".join(fp["nulls_not_invented"])]
    (out / "footprint.md").write_text("\n".join(md) + "\n")
    pkt = directory_packet(doc, by)
    (out / "directory-submit-packet.json").write_text(json.dumps(pkt, indent=2, default=str))
    (out / "qr-target.txt").write_text(
        "QR encodes the hosted landing.html URL once deployed.\n"
        f"CARD source: {doc.get('url')}\nCARD hash: {doc.get('record_hash')}\n")
    return {"out": str(out), "drafts": len(fp["drafts"]),
            "doors": list(pkt["doors"]), "social": len(pkt["social"]),
            "palette": palette(by), "name": pkt["name"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description="CARD -> landing/footprint/directory drafts")
    ap.add_argument("card_dir"); ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    print(json.dumps(generate(a.card_dir, a.out), indent=2, default=str))


if __name__ == "__main__":
    main()
