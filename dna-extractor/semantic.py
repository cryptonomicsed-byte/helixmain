#!/usr/bin/env python3
"""Semantic layer interface + deterministic heuristics. Stdlib only.

Evidence-span-or-null: every semantic claim carries a verbatim span from
extracted text. No span -> no claim (null stays null). No LLM, no key,
no invented facts. A future LLM extractor implements the same interface
and must pass the same evidence gate in validate_semantic_claims().
"""
from __future__ import annotations
import re
from dataclasses import dataclass

VERSION = "0.2.0"
TEXT_FIELDS = ("brand.text_sample", "identity.description", "identity.title",
               "identity.name", "identity.og_title", "identity.og_description",
               "identity.slogan", "identity.schema_type", "visual.image_alt",
               "documents.text_sample")

# Evidence-weighted taxonomy: schema @type >> name/title/description/OG >>
# headings >> body text. A stray body keyword ("dining" on a tour page,
# "rooms" on a barbershop page, "tours" at a museum) can no longer win.
# (category, schema types, strong regex, weak regex)
TAXONOMY_RULES = [
    ("food/restaurant/pizza", {"Pizzeria"}, r"\bpizza|pizzeria\b", None),
    ("food/restaurant", {"Restaurant", "FoodEstablishment", "CafeOrCoffeeShop",
                         "Bakery", "BarOrPub", "FastFoodRestaurant"},
     r"\brestaurant|cafe|coffee shop|bakery|bar and grill\b",
     r"\bmenu|dining|cuisine\b"),
    ("travel/tours", {"TouristTrip"}, r"\bguided tours?|tour operator|small[- ]group tours?|escorted tours?\b",
     r"\btours?|destinations?|itinerar(?:y|ies)\b"),
    ("travel/agency", {"TravelAgency"},
     r"\btravel agency|travel advisor|travel agent\b",
     r"\bbook your (?:trip|vacation|travel)|travel businesses|travel industry\b"),
    ("travel/lodging", {"Hotel", "LodgingBusiness", "BedAndBreakfast", "Resort",
                        "Motel", "Hostel"},
     r"\bhotel|resort|bed and breakfast|motel|hostel\b",
     r"\brooms?|suites?|lodging|accommodations?\b"),
    ("beauty/barber", {"BarberShop", "HairSalon"},
     r"\bbarbershop|barber shop|barber\u00eda|barbers\b",
     r"\bhaircuts?|fades?|beard grooming\b"),
    ("beauty/salon", {"HairSalon", "BeautySalon", "NailSalon", "DaySpa"},
     r"\bhair salon|beauty salon|nail salon|day spa\b",
     r"\bsalon|spa|grooming\b"),
    ("culture/museum", {"Museum", "ArtGallery"},
     r"\bmuseum|art gallery\b", r"\bexhibitions?|galleries\b"),
    ("real-estate/brokerage", {"RealEstateAgent"},
     r"\brealty|real estate|realtors?|brokerage|homes for sale|listed for sale\b",
     r"\bproperties|listings?|for sale\b"),
    ("health/clinic", {"MedicalClinic", "Dentist", "Physician", "Hospital",
                       "MedicalBusiness"},
     r"\bclinic|dental|dentist|hospital|medical center\b",
     r"\bpatients?|appointments?\b"),
    ("fitness/gym", {"ExerciseGym", "HealthClub"},
     r"\bgym|fitness center|health club\b", r"\bworkouts?|training\b"),
    ("education/school", {"EducationalOrganization", "School", "CollegeOrUniversity"},
     r"\bschool|academy|university|college\b", r"\bstudents?|classes\b"),
    ("legal/law-firm", {"Attorney", "LegalService"},
     r"\blaw firm|attorneys? at law\b", r"\blegal services\b"),
    ("auto/repair", {"AutoRepair", "AutoBodyShop"},
     r"\bauto repair|mechanic|body shop\b", r"\bbrakes|oil change\b"),
    ("retail/store", {"Store", "ClothingStore", "GroceryStore"},
     r"\bgrocery store|clothing store|retail store\b",
     r"\bshop|store|products?\b"),
    ("technology/ai-integration", {"SoftwareApplication"},
     r"\bAI integration|artificial intelligence|software platform|SaaS\b",
     r"\bagents?|automation\b"),
]
# source-field weights + per-bucket caps so volume of weak text cannot
# outvote one strong schema/title signal
_FIELD_WEIGHT = {"identity.schema_type": ("schema", 100, 100),
                 "identity.name": ("name", 45, 45),
                 "identity.title": ("title_desc", 32, 80),
                 "identity.og_title": ("title_desc", 32, 80),
                 "identity.description": ("title_desc", 26, 80),
                 "identity.og_description": ("title_desc", 26, 80),
                 "identity.slogan": ("title_desc", 26, 80),
                 "brand.text_sample": ("body", 2, 10),
                 "visual.image_alt": ("body", 3, 12),
                 "documents.text_sample": ("body", 3, 12)}
_HEADING_WEIGHT = {"h1": 22, "h2": 12, "h3": 6}
TAXONOMY_MIN_SCORE = 25

def classify_taxonomy(claims):
    """Return (value_dict, evidence_span, source_url, confidence) or None.
    Scores every category from weighted evidence; reports top-3 scores and
    margin so a close call is visible and routed to owner confirm."""
    schema_types = {str(c["value"]) for c in claims
                    if c["field"] == "identity.schema_type"}
    contributions = []  # (category, bucket, points, span, url)
    for cat, types, strong, weak in TAXONOMY_RULES:
        for t in sorted(schema_types & types):
            src = next(c["source_url"] for c in claims
                       if c["field"] == "identity.schema_type" and str(c["value"]) == t)
            contributions.append((cat, "schema", 100, t, src))
    for c in claims:
        f = c["field"]
        if f == "brand.headings" and isinstance(c["value"], dict):
            text, w = c["value"].get("text", ""), _HEADING_WEIGHT.get(c["value"].get("level"), 6)
            bucket = "headings"
        elif f in _FIELD_WEIGHT and isinstance(c["value"], str):
            bucket, w, _cap = _FIELD_WEIGHT[f]
            text = c["value"]
            if f == "identity.schema_type":
                continue
        else:
            continue
        if not text:
            continue
        for cat, _types, strong, weak in TAXONOMY_RULES:
            m = re.search(strong, text, re.I)
            pts = w
            if not m and weak:
                m = re.search(weak, text, re.I)
                pts = w * 0.25
            if m:
                contributions.append((cat, bucket, pts, _span(text, m), c["source_url"]))
    caps = {"schema": 100, "name": 45, "title_desc": 80, "headings": 50, "body": 12}
    scores, best_span = {}, {}
    by_bucket = {}
    for cat, bucket, pts, span, url in contributions:
        by_bucket.setdefault((cat, bucket), []).append((pts, span, url))
    for (cat, bucket), items in by_bucket.items():
        items.sort(key=lambda x: -x[0])
        total, taken = 0.0, []
        seen_spans = set()
        for pts, span, url in items:  # diminishing repeats; identical spans once
            key = span.strip().lower()
            if key in seen_spans:
                continue
            seen_spans.add(key)
            add = pts if not taken else pts * (0.25 if len(taken) == 1 else 0.1)
            if total + add > caps[bucket]:
                add = max(0.0, caps[bucket] - total)
            total += add; taken.append((pts, span, url))
            if total >= caps[bucket]:
                break
        scores[cat] = scores.get(cat, 0) + total
        top = max(items, key=lambda x: x[0])
        if cat not in best_span or top[0] > best_span[cat][0]:
            best_span[cat] = top
    if not scores:
        return None
    # schema inheritance: pizza child inherits Restaurant @type evidence
    # (discounted) when its own keyword evidence is real (>=20)
    schema_cats = {c for c, b, *_ in contributions if b == "schema"}
    for cat in list(scores):
        parent = cat.rsplit("/", 1)[0]
        if parent in schema_cats and cat not in schema_cats and scores[cat] >= 20:
            scores[cat] += 60
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    # specificity: a child category (pizza) beats its parent (restaurant)
    # when it carries comparable evidence; parent is not a real runner-up
    if len(ranked) > 1 and ranked[1][0].startswith(ranked[0][0] + "/") \
            and ranked[1][1] >= 0.6 * ranked[0][1]:
        ranked = [ranked[1], ranked[0]] + ranked[2:]
    top_cat, top_score = ranked[0]
    if top_score < TAXONOMY_MIN_SCORE:
        return None
    runner = next(((c, s) for c, s in ranked[1:]
                   if not c.startswith(top_cat + "/")
                   and not top_cat.startswith(c + "/")), (None, 0))
    margin = (top_score - runner[1]) / top_score if top_score else 0
    # subcategory beats its parent when both score (pizza > restaurant)
    basis = "schema" if any(c[0] == top_cat and c[1] == "schema" for c in contributions) else "weighted-evidence"
    conf = round(min(0.95, 0.55 + 0.25 * margin + min(top_score, 150) / 150 * 0.2), 3)
    value = {"category": top_cat, "basis": basis,
             "score": round(top_score, 1),
             "runner_up": {"category": runner[0], "score": round(runner[1], 1)} if runner[0] else None,
             "margin": round(margin, 3),
             "top_scores": [{"category": c, "score": round(s, 1)} for c, s in ranked[:3]],
             "needs_owner_confirm": bool(margin < 0.15 or conf < 0.7)}
    # a technology winner serving a vertical records it instead of losing it
    if top_cat.startswith("technology/"):
        serves = [c.split("/")[0] for c, s in ranked[1:]
                  if s >= 5 and not c.startswith("technology/")]
        if serves:
            value["serves"] = sorted(set(serves))
    if value["needs_owner_confirm"]:
        conf = min(conf, 0.65)
    _pts, span, url = best_span[top_cat]
    return value, span, url, conf

TONE_MARKERS = {
    "warm/family": r"\bfamily[- ](?:owned|friendly)|warm|welcoming|home[- ]style\b",
    "premium": r"\bpremium|finest|luxury|curated|crafted\b",
    "playful": r"\bfun|delicious|savor|tasty|yum\b",
    "trust/grounded": r"\bowner-confirmed|never inventing|grounded|trusted|since \d{4}\b",
    "urgent/action": r"\border now|book now|call now|limited time\b",
}
PERSONA_PATTERNS = [
    r"\bfor (families|family dining|couples|business travelers|tourists|"
    r"travel businesses|small businesses|restaurants|groups|kids|children|"
    r"food lovers|locals|guests)\b",
    r"\b(family-friendly|kid-friendly|pet-friendly|group-friendly)\b",
]
STRENGTH_PATTERNS = [
    r"\bfamily[- ]owned\b", r"\bsince \d{4}\b", r"\baward[- ]winning\b",
    r"\bhouse-made\b", r"\bpremium ingredients\b", r"\bbest [a-z ]{3,30}\b",
    r"\bowner-confirmed\b", r"\bnever inventing\b",
]
SERVICE_WORDS = ("catering", "delivery", "takeout", "reservations", "booking",
                 "consulting", "integration", "support", "training", "tours")


@dataclass
class SemanticClaim:
    field: str
    value: object
    evidence_span: str
    source_url: str
    confidence: float
    status: str = "inferred"
    extractor: str = "semantic-heuristics"
    extractor_version: str = VERSION


class SemanticExtractor:
    """Interface: claims (dicts) -> list[SemanticClaim]. Mock/LLM swap here."""
    def extract(self, claims):  # pragma: no cover - interface
        raise NotImplementedError


def _texts(claims):
    out = []
    for c in claims:
        if c["field"] in TEXT_FIELDS and isinstance(c["value"], str):
            out.append((c["value"], c["source_url"]))
        elif c["field"] == "brand.headings" and isinstance(c["value"], dict):
            out.append((c["value"].get("text", ""), c["source_url"]))
    return [(t, u) for t, u in out if t]


def _span(text, m, window=90):
    s = max(0, m.start() - window // 2)
    return text[s:m.end() + window // 2].strip()


class HeuristicSemanticExtractor(SemanticExtractor):
    def extract(self, claims):
        texts = _texts(claims)
        corpus = "\n".join(t for t, _ in texts)
        schema_types = {str(c["value"]) for c in claims
                        if c["field"] == "identity.schema_type"}
        out, seen = [], set()

        def add(field_, value, span, url, conf):
            k = (field_, str(value), span[:80])
            if span and k not in seen:
                seen.add(k)
                out.append(SemanticClaim(field_, value, span[:240], url, conf))

        # taxonomy: evidence-weighted (schema/title/headings >> body)
        tax = classify_taxonomy(claims)
        if tax:
            value, span, url, conf = tax
            add("taxonomy.category", value, span, url, conf)
        # voice tone: >=1 marker, value lists only tones with spans
        tones = {}
        for tone, pat in TONE_MARKERS.items():
            for text, url in texts:
                m = re.search(pat, text, re.I)
                if m:
                    tones[tone] = (_span(text, m), url)
                    break
        if tones:
            first = next(iter(tones.values()))
            add("voice.tone", {"tones": sorted(tones),
                               "markers": {t: s for t, (s, _) in tones.items()}},
                first[0], first[1], 0.55)
        # personas: explicit audience phrases only
        for pat in PERSONA_PATTERNS:
            for text, url in texts:
                for m in re.finditer(pat, text, re.I):
                    add("personas.items", {"persona": m.group(1).lower()},
                        _span(text, m), url, 0.6)
        # SWOT: strengths from explicit phrases; other quadrants null
        # unless text explicitly states them (never inferred weakness/threat)
        for pat in STRENGTH_PATTERNS:
            for text, url in texts:
                m = re.search(pat, text, re.I)
                if m:
                    add("swot.items", {"quadrant": "strength",
                                       "statement": _span(text, m, 60)},
                        _span(text, m, 60), url, 0.55)
                    break
        # services: named service words in headings/text
        for word in SERVICE_WORDS:
            for text, url in texts:
                m = re.search(rf"\b{word}\b", text, re.I)
                if m:
                    add("services.items", {"service": word}, _span(text, m), url, 0.5)
                    break
        # competitors: explicit vs/unlike only
        for text, url in texts:
            for m in re.finditer(r"\b(?i:unlike|versus|vs\.?)\s+([A-Z][\w&' -]{2,40})", text):
                add("competitors.items", {"name": m.group(1).strip()},
                    _span(text, m), url, 0.5)
        # people: published role + name only
        for text, url in texts:
            for m in re.finditer(
                    r"\b(owner|chef|founder|manager)[:\s]+([A-Z][a-z]+ [A-Z][a-z]+)\b", text):
                add("people.team", {"role": m.group(1), "name": m.group(2)},
                    _span(text, m), url, 0.6)
        return out


def validate_semantic_claims(semantic_claims, source_claims):
    """Evidence gate: span must appear verbatim in some extracted text."""
    corpus = "\n".join(t for t, _ in _texts(source_claims))
    valid, rejected = [], []
    for c in semantic_claims:
        probe = c.evidence_span.strip()[:60]
        (valid if probe and probe in corpus else rejected).append(c)
    return valid, rejected


def to_claim_dicts(semantic_claims, fetched_at):
    return [{"field": c.field, "value": c.value, "source_url": c.source_url,
             "fetched_at": fetched_at, "extractor": c.extractor,
             "extractor_version": c.extractor_version,
             "evidence": c.evidence_span, "confidence": c.confidence,
             "status": c.status, "source_kind": "inferred", "source_rank": 5,
             "sources": [c.source_url]} for c in semantic_claims]
