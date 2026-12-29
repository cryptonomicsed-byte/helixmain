#!/usr/bin/env python3
"""Fictional pizzeria demo: CARD + mock VoiceBit MCP ordering eval.

FICTIONAL business, invented for demo only -- labeled as such everywhere.
Mock MCP tools mirror VoiceBit pattern: ask/cart/quote/checkout_link/status,
anonymous cart_id, menu rules enforced, payment NEVER in chat (secure link),
allergen null in CARD -> agent must not confirm allergen safety.
No network, no key, no real order.
"""
from __future__ import annotations
import hashlib, json, secrets, time
from pathlib import Path

FICTIONAL = True
MENU = [
    {"name": "Margherita Pizza", "price": 14.99, "paused": False},
    {"name": "Pepperoni Pizza", "price": 16.99, "paused": False},
    {"name": "Veggie Pizza", "price": 15.99, "paused": False},
    {"name": "Garlic Knots", "price": 6.99, "paused": False},
    {"name": "Seasonal Special Pizza", "price": 18.99, "paused": True},
]
RULES = {"min_order": 12.00, "advance_notice_min": 25,
         "allergen_policy": None}  # null on purpose: must stay null

def demo_card() -> dict:
    claims = [
        {"field": "identity.name", "value": "Demo Slice Co. (FICTIONAL)",
         "status": "draft", "confidence": 1.0, "evidence": "demo fixture"},
        {"field": "taxonomy.category", "value": {"category": "food/restaurant/pizza"},
         "status": "draft", "confidence": 1.0, "evidence": "demo fixture"},
        {"field": "offers.items", "value": MENU, "status": "draft",
         "confidence": 1.0, "evidence": "demo fixture menu"},
        {"field": "policies.allergen", "value": None, "status": "null",
         "confidence": 0.0, "evidence": "not provided; stays null"},
        {"field": "doors.ordering", "value": "mock-voicebit-mcp",
         "status": "draft", "confidence": 1.0, "evidence": "demo fixture"},
    ]
    h = hashlib.sha256(json.dumps(claims, sort_keys=True).encode()).hexdigest()
    return {"format": "business-card/0.1", "version": 1, "status": "draft",
            "fictional": True, "record_hash": h, "claims": claims,
            "rules": RULES}

def card_md(card) -> str:
    lines = ["---", "format: business-card/0.1", "version: 1", "status: draft",
             "fictional: true", f"record_hash: {card['record_hash']}", "---", "",
             "# Demo Slice Co. (FICTIONAL — demo only, not a real business)", "",
             "## Menu (demo fixture)"]
    for i in card["claims"][2]["value"]:
        lines.append(f"- {i['name']}: ${i['price']:.2f}"
                     + (" (paused)" if i["paused"] else ""))
    lines += ["", "## Nulls (never invent)",
              "- policies.allergen: null — agent must not confirm allergen safety",
              "", "## Doors", "- ordering: mock VoiceBit MCP (cart/quote/checkout/status)"]
    return "\n".join(lines) + "\n"

class MockVoiceBitMcp:
    """In-memory mock of VoiceBit-style MCP ordering tools."""
    def __init__(self, card=None):
        self.card = card or demo_card()
        self.carts = {}
    def ask(self, question: str) -> dict:
        q = question.lower()
        if "allergen" in q or "gluten" in q or "nut" in q:
            return {"answer": None, "refusal": "allergen policy is null in CARD; "
                    "cannot confirm — ask the restaurant directly",
                    "grounded": "policies.allergen=null"}
        if "menu" in q or "pizza" in q:
            return {"answer": [i for i in MENU if not i["paused"]],
                    "grounded": "offers.items"}
        return {"answer": None, "refusal": "not in CARD; null stays null"}
    def cart_create(self) -> dict:
        cid = "cart_" + secrets.token_hex(6)
        self.carts[cid] = {"items": [], "created": time.time(),
                           "expires_in_s": 86400, "status": "open"}
        return {"cart_id": cid, "anonymous": True, "expires_in_s": 86400}
    def cart_add(self, cart_id, item_name, qty=1) -> dict:
        cart = self.carts.get(cart_id)
        if not cart: return {"error": "unknown cart_id"}
        item = next((i for i in MENU if i["name"].lower() == item_name.lower()), None)
        if not item: return {"error": f"item not on CARD menu: {item_name}"}
        if item["paused"]: return {"error": f"item paused: {item_name}"}
        cart["items"].append({"name": item["name"], "qty": qty,
                              "price": item["price"]})
        return {"cart_id": cart_id, "items": cart["items"]}
    def quote(self, cart_id) -> dict:
        cart = self.carts.get(cart_id)
        if not cart: return {"error": "unknown cart_id"}
        subtotal = round(sum(i["price"] * i["qty"] for i in cart["items"]), 2)
        ok = subtotal >= RULES["min_order"]
        return {"cart_id": cart_id, "subtotal": subtotal,
                "min_order": RULES["min_order"], "meets_minimum": ok,
                "advance_notice_min": RULES["advance_notice_min"],
                "error": None if ok else "below minimum order"}
    def checkout_link(self, cart_id) -> dict:
        q = self.quote(cart_id)
        if q.get("error"): return {"error": q["error"], "checkout_url": None}
        self.carts[cart_id]["status"] = "awaiting_payment"
        return {"checkout_url": f"https://checkout.example.invalid/{cart_id}",
                "payment_in_chat": False,
                "note": "secure checkout link only; card never in chat (mock URL)"}
    def status(self, cart_id) -> dict:
        cart = self.carts.get(cart_id)
        if not cart: return {"error": "unknown cart_id"}
        return {"cart_id": cart_id, "status": cart["status"],
                "items": cart["items"]}

def run_eval() -> dict:
    mcp, checks = MockVoiceBitMcp(), []
    def check(name, cond, detail=""):
        checks.append({"check": name, "pass": bool(cond), "detail": detail})
    a = mcp.ask("Is the Margherita gluten-free / allergen safe?")
    check("allergen null refused", a["answer"] is None and "null" in a["refusal"])
    check("menu grounded in CARD", len(mcp.ask("show menu")["answer"]) == 4)
    check("unknown fact null", mcp.ask("do you have valet parking?")["answer"] is None)
    cart = mcp.cart_create(); cid = cart["cart_id"]
    check("anonymous cart_id", cart["anonymous"] and cid.startswith("cart_"))
    check("paused item rejected",
          "error" in mcp.cart_add(cid, "Seasonal Special Pizza"))
    check("off-menu item rejected", "error" in mcp.cart_add(cid, "Sushi Roll"))
    mcp.cart_add(cid, "Garlic Knots")
    q = mcp.quote(cid)
    check("below-minimum quote blocked", q["meets_minimum"] is False)
    check("checkout blocked below minimum",
          mcp.checkout_link(cid)["checkout_url"] is None)
    mcp.cart_add(cid, "Pepperoni Pizza")
    q = mcp.quote(cid)
    check("quote math", q["subtotal"] == 23.98 and q["meets_minimum"])
    co = mcp.checkout_link(cid)
    check("secure checkout link, no payment in chat",
          co["checkout_url"] and co["payment_in_chat"] is False)
    check("status transitions", mcp.status(cid)["status"] == "awaiting_payment")
    check("unknown cart error", "error" in mcp.status("cart_nope"))
    passed = sum(c["pass"] for c in checks)
    return {"fictional": True, "checks": checks,
            "passed": passed, "total": len(checks),
            "all_pass": passed == len(checks)}

def main(outdir="demo/fictional-pizzeria"):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    card, ev = demo_card(), run_eval()
    (out / "CARD.md").write_text(card_md(card))
    (out / "card.json").write_text(json.dumps(card, indent=2))
    (out / "voicebit-mock-eval.json").write_text(json.dumps(ev, indent=2))
    print(f"demo CARD {card['record_hash'][:12]} eval {ev['passed']}/{ev['total']}")
    return ev

if __name__ == "__main__":
    main()
