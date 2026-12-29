#!/usr/bin/env python3
"""Optional Jev (TypeSafe System One) decision layer for DNA extractor.

Design only + deterministic mock. No key, no signup, no network call here.
Verified facts supplied 2026-12-25: Choice/Score/Noul primitives, calibrated
confidence, ~70-500ms, $0.042/M input tokens (output free),
jev-1.16 promo $0.021/M through 2026-12-31, OpenRouter model
``typesafe/jev-1.16``, Cloudflare/Vercel routes, 64k context.

Hard rules (enforced in code, not just prompt):
- Jev NEVER overwrites an owner-confirmed claim.
- Jev NEVER invents facts: Choice must pick an existing candidate,
  Score only rates supplied evidence, Noul only gates supplied state.
- Deterministic code owns exact fields (phone/email/price/hours/address).
- Low confidence -> owner question, never silent resolution.
"""
from __future__ import annotations
import json, os, re, time
from dataclasses import dataclass, field, asdict
from typing import Protocol

MODEL = "typesafe/jev-1.16"
CONTEXT_TOKENS = 64_000
LOW_CONFIDENCE = 0.70
EXACT_FIELDS = {"identity.phone", "identity.email", "identity.address",
                "identity.hours", "offers.items", "offers.price_range"}
KINDS = {"conflict_adjudication", "claim_trust", "layer_classification",
         "vertical_taxonomy", "question_priority", "null_gate",
         "specialist_routing", "card_readiness"}
LAYERS = ["identity", "brand", "voice", "visual", "sonic", "offers",
          "services", "people", "policies", "competitors", "personas",
          "swot", "proof", "doors", "taxonomy"]
VERTICALS = ["restaurant", "travel", "clinic", "retail", "museum",
             "real_estate", "beauty_wellness", "home_services", "creator",
             "events", "education", "other"]
SPECIALISTS = ["voicebit_ordering", "deepaarogya_clinic", "cartesia_sip",
               "gemini_live_qr", "hubspot_lead", "owner_handoff", "none"]

@dataclass
class DecisionRequest:
    kind: str                      # one of KINDS
    primitive: str                 # "choice" | "score" | "noul"
    state: dict                    # supplied evidence only, <=64k tokens
    criteria: dict = field(default_factory=dict)   # choice options / score rubric
    def validate(self):
        if self.kind not in KINDS: raise ValueError(f"unknown kind {self.kind}")
        if self.primitive not in ("choice", "score", "noul"):
            raise ValueError(f"unknown primitive {self.primitive}")
        if len(json.dumps(self.state, default=str)) > CONTEXT_TOKENS * 4:
            raise ValueError("state exceeds ~64k token budget; trim evidence")

@dataclass
class DecisionResult:
    kind: str
    primitive: str
    value: object                  # choice:str | score:float 0-1 | noul:bool
    confidence: float              # calibrated 0-1
    model: str = MODEL
    latency_ms: float | None = None
    evidence_refs: list = field(default_factory=list)
    action: str = "suggest"        # suggest | owner_question | blocked
    reason: str = ""

class JevAdapter(Protocol):
    def decide(self, req: DecisionRequest) -> DecisionResult: ...

class HttpJevAdapter:
    """Stub for real route. Constructing payload only; sending requires a
    key supplied via environment by the owner at runtime (never in code/chat)
    and is intentionally not implemented in this design pass.
    Routes: OpenRouter model typesafe/jev-1.16; Cloudflare/Vercel gateways.
    Env names only: OPENROUTER_API_KEY / TYPESAFE_API_KEY.
    """
    def __init__(self, route="openrouter"):
        self.route = route
    def payload(self, req: DecisionRequest) -> dict:
        req.validate()
        return {"model": MODEL, "route": self.route, "kind": req.kind,
                "primitive": req.primitive, "state": req.state,
                "criteria": req.criteria}
    def decide(self, req: DecisionRequest) -> DecisionResult:
        raise NotImplementedError(
            "Jev HTTP adapter is a stub: no key/signup/spending authorized. "
            "Use MockJevAdapter, or wire payload() to an owner-funded route.")

class MockJevAdapter:
    """Deterministic offline stand-in so pipeline/tests run with no key.
    Heuristics mirror intended Jev use; confidence is deliberately modest."""
    model = "mock-jev"
    def decide(self, req: DecisionRequest) -> DecisionResult:
        req.validate(); t0 = time.perf_counter()
        s, c = req.state, req.criteria
        if req.primitive == "choice":
            options = list(c.get("options") or [])
            if not options: raise ValueError("choice needs criteria.options")
            text = json.dumps(s, default=str).lower()
            scored = [(sum(w in text for w in re.split(r"[_\s]+", o.lower()) if len(w) > 3), o)
                      for o in options]
            best = max(scored)
            value, conf = best[1], 0.55 + min(best[0], 4) * 0.09
        elif req.primitive == "score":
            conf_in = float(s.get("confidence", 0.5))
            evidence = 1.0 if s.get("evidence") else 0.0
            corroboration = min(int(s.get("corroborations", 0)), 3) / 3
            value = round(max(0.0, min(1.0, 0.5 * conf_in + 0.3 * evidence + 0.2 * corroboration)), 3)
            conf = 0.6 + 0.3 * evidence
        else:  # noul: yes/no gate on supplied state
            value = bool(s.get("present")) and float(s.get("confidence", 0)) >= LOW_CONFIDENCE
            conf = 0.75 if s.get("present") is not None else 0.5
        return DecisionResult(req.kind, req.primitive, value, round(min(conf, 0.95), 3),
                              self.model, round((time.perf_counter() - t0) * 1000, 2),
                              list(s.get("evidence_refs", [])))

def guard(result: DecisionResult, *, field_name=None, existing_status=None,
          candidates=None) -> DecisionResult:
    """Apply hard rules to any adapter result before pipeline may use it."""
    if existing_status == "owner-confirmed":
        result.action, result.reason = "blocked", "never overwrites owner-confirmed"
        return result
    if field_name in EXACT_FIELDS:
        result.action, result.reason = "owner_question", "exact field: deterministic code + owner confirm"
        return result
    if result.primitive == "choice" and candidates is not None and result.value not in candidates:
        result.action, result.reason = "blocked", "choice not among supplied candidates (invention)"
        return result
    if not 0.0 <= result.confidence <= 1.0:
        result.action, result.reason = "blocked", "confidence out of range"
        return result
    if result.confidence < LOW_CONFIDENCE:
        result.action, result.reason = "owner_question", f"confidence {result.confidence} < {LOW_CONFIDENCE}"
    return result

# --- Intended uses (suggestions only; caller decides, owner confirms) ---
def adjudicate_conflict(adapter, field_name, claims):
    """claims: list of claim dicts for one field. Suggests, never resolves."""
    cands = [c["value"] for c in claims]
    req = DecisionRequest("conflict_adjudication", "choice",
        {"field": field_name, "claims": claims,
         "evidence_refs": [c.get("evidence", "") for c in claims]},
        {"options": [str(v) for v in cands]})
    r = adapter.decide(req)
    # map string choice back to original candidate object
    for v in cands:
        if str(v) == r.value: r.value = v; break
    status = "owner-confirmed" if any(c.get("status") == "owner-confirmed" for c in claims) else None
    return guard(r, field_name=field_name, existing_status=status, candidates=cands)

def claim_trust(adapter, claim, corroborations=0):
    req = DecisionRequest("claim_trust", "score",
        {**claim, "corroborations": corroborations,
         "evidence_refs": [claim.get("evidence", "")]},
        {"rubric": "0=unsupported, 1=owner-confirmable as-is"})
    return guard(adapter.decide(req), field_name=claim.get("field"),
                 existing_status=claim.get("status"))

def classify_layer(adapter, text):
    req = DecisionRequest("layer_classification", "choice", {"text": text},
                          {"options": LAYERS})
    return guard(adapter.decide(req), candidates=LAYERS)

def choose_vertical(adapter, claims_summary):
    req = DecisionRequest("vertical_taxonomy", "choice", claims_summary,
                          {"options": VERTICALS})
    return guard(adapter.decide(req), candidates=VERTICALS)

def prioritize_questions(adapter, questions):
    """Score each owner question; return sorted (question, result) desc."""
    out = []
    for q in questions:
        critical = any(k in q for k in ("phone", "price", "allergen", "hours", "booking"))
        req = DecisionRequest("question_priority", "score",
            {"question": q, "confidence": 0.9 if critical else 0.5,
             "evidence": "critical-field" if critical else ""},
            {"rubric": "0=defer, 1=ask first"})
        out.append((q, guard(adapter.decide(req))))
    return sorted(out, key=lambda x: x[1].value, reverse=True)

def null_gate(adapter, field_name, claim_or_none):
    """Noul: may this field act as inferred, or must it stay null/owner-ask?"""
    req = DecisionRequest("null_gate", "noul",
        {"field": field_name, "present": claim_or_none is not None,
         "confidence": (claim_or_none or {}).get("confidence", 0)})
    return guard(adapter.decide(req), field_name=field_name,
                 existing_status=(claim_or_none or {}).get("status"))

def route_specialist(adapter, intent_text):
    req = DecisionRequest("specialist_routing", "choice", {"intent": intent_text},
                          {"options": SPECIALISTS})
    return guard(adapter.decide(req), candidates=SPECIALISTS)

def card_readiness(adapter, coverage):
    """coverage: {filled, nulls, conflicts} counts -> Score 0-1."""
    total = max(coverage.get("filled", 0) + coverage.get("nulls", 0), 1)
    req = DecisionRequest("card_readiness", "score",
        {"confidence": coverage.get("filled", 0) / total,
         "evidence": f"conflicts={coverage.get('conflicts', 0)}",
         "corroborations": 0 if coverage.get("conflicts") else 2},
        {"rubric": "0=not ready, 1=owner-confirm ready"})
    return guard(adapter.decide(req))

def decisions_for(claims, conflicts, nulls, questions, adapter=None):
    """Pipeline entry: suggestions bundle. Claims are never mutated."""
    adapter = adapter or MockJevAdapter()
    out = {"model": getattr(adapter, "model", MODEL), "suggestions_only": True,
           "conflicts": [], "vertical": None, "readiness": None,
           "question_priority": []}
    by = {}
    for c in claims: by.setdefault(c["field"], []).append(c)
    for conf in conflicts:
        out["conflicts"].append(asdict(adjudicate_conflict(
            adapter, conf["field"], by.get(conf["field"], []))))
    summary = {"schema_types": [c["value"] for c in by.get("identity.schema_type", [])],
               "headings": [str(c["value"]) for c in by.get("brand.headings", [])][:10],
               "description": [c["value"] for c in by.get("identity.description", [])][:2]}
    out["vertical"] = asdict(choose_vertical(adapter, summary))
    out["readiness"] = asdict(card_readiness(adapter,
        {"filled": len(by), "nulls": len(nulls), "conflicts": len(conflicts)}))
    out["question_priority"] = [{"question": q, **asdict(r)}
                                for q, r in prioritize_questions(adapter, questions)]
    return out

if __name__ == "__main__":
    print(json.dumps(decisions_for([], [], [], []), indent=2, default=str))
