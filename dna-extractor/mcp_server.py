#!/usr/bin/env python3
"""MCP stdio server for DNA extractor. Stdlib only, newline JSON-RPC 2.0.

Tools (agent-native door; every capability invocable by any MCP client):
- extract:      {url, out_dir?, max_pages?, max_depth?, delay?}
                gather-before-card extraction -> draft CARD dir + summary.
                Robots honored, no bypass, draft = untrusted, null stays null.
- validate:     {dir}  CARD schema/hash-chain/null-rules validation.
- coverage:     {dir}  per-layer coverage + gate from an extracted CARD dir.
- decide_mock:  {dir}  Jev mock decision suggestions (never mutates claims,
                never overwrites owner-confirmed; real Jev needs owner-funded key).
- freshness:    {dir}  living-CARD decay report; stale critical = ask owner.
- context_route:{surface, hour, audience?, open_now?}  context-scan job routing.

Paths are confined to the workspace tree. No key, no spending, no outreach.
Run: python3 mcp_server.py   (speaks MCP over stdin/stdout)
"""
from __future__ import annotations
import json, os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKSPACE = Path(os.environ.get("DNA_WORKSPACE", HERE.parent)).resolve()
sys.path.insert(0, str(HERE))

SERVER = {"name": "nostlink-dna-extractor", "version": "0.7.0"}
PROTOCOL = "2024-11-05"

TOOLS = [
    {"name": "extract",
     "description": "Gather every public source (seed+sitemap+polite internal crawl, "
                    "robots honored), merge claims, detect conflicts, report coverage, "
                    "then emit draft CARD.md/claims.json/coverage.json/clock.json. "
                    "Draft is untrusted until owner confirms; missing fields stay null.",
     "inputSchema": {"type": "object", "required": ["url"], "properties": {
         "url": {"type": "string", "description": "Seed URL (public page)"},
         "out_dir": {"type": "string", "description": "Output dir under workspace "
                     "(default dna-extractor/out/<host>)"},
         "max_pages": {"type": "integer", "default": 12, "minimum": 1, "maximum": 50},
         "max_depth": {"type": "integer", "default": 2, "minimum": 0, "maximum": 4},
         "delay": {"type": "number", "description": "Polite delay seconds "
                   "(default robots crawl-delay or 0.2)"}}}},
    {"name": "validate",
     "description": "Validate a CARD dir: frontmatter schema, record_hash recomputation "
                    "(extractor v1 + owner-confirm hash chain), claim schema/ranks, "
                    "null rules, status consistency, coverage totals.",
     "inputSchema": {"type": "object", "required": ["dir"], "properties": {
         "dir": {"type": "string", "description": "CARD dir under workspace"}}}},
    {"name": "coverage",
     "description": "Per-CARD-layer filled/null/conflict coverage + gather gate "
                    "for an extracted CARD dir.",
     "inputSchema": {"type": "object", "required": ["dir"], "properties": {
         "dir": {"type": "string"}}}},
    {"name": "decide_mock",
     "description": "Jev decision-layer suggestions with deterministic mock adapter: "
                    "vertical taxonomy, CARD readiness, conflict adjudication suggestions, "
                    "owner-question priority. Suggestions only; claims never mutated, "
                    "owner-confirmed never overwritten, exact fields go to owner.",
     "inputSchema": {"type": "object", "required": ["dir"], "properties": {
         "dir": {"type": "string"}}}},
    {"name": "freshness",
     "description": "Living-CARD freshness decay per claim type (hours fast, brand "
                    "slow); stale critical claims gate to ask-owner-before-quoting.",
     "inputSchema": {"type": "object", "required": ["dir"], "properties": {
         "dir": {"type": "string"}}}},
    {"name": "context_route",
     "description": "Context-scan routing: surface (table/receipt/box/door/wristband/"
                    "plaque/product) x hour x audience -> job, doors, minute cap. "
                    "Job changes, SID personality does not.",
     "inputSchema": {"type": "object", "required": ["surface", "hour"], "properties": {
         "surface": {"type": "string"}, "hour": {"type": "integer"},
         "audience": {"type": "string"}, "open_now": {"type": "boolean"}}}},
]


def _confine(path_str, default=None):
    p = Path(path_str) if path_str else Path(default)
    if not p.is_absolute():
        p = WORKSPACE / p
    p = p.resolve()
    if WORKSPACE.resolve() not in p.parents and p != WORKSPACE.resolve():
        raise ValueError(f"path escapes workspace: {path_str}")
    return p


def tool_extract(args):
    import dna_extractor
    url = args["url"]
    if not url.startswith(("http://", "https://")):
        raise ValueError("url must be http(s)")
    from urllib.parse import urlparse
    host = re.sub(r"[^a-z0-9.-]+", "-", (urlparse(url).hostname or "site").lower())
    host = host.strip(".-") or "site"  # ".." must not become a path segment
    out = _confine(args.get("out_dir"), HERE / "out" / host)
    summary = dna_extractor.run(
        url, str(out),
        max_pages=max(1, min(int(args.get("max_pages", 12)), 50)),
        max_depth=max(0, min(int(args.get("max_depth", 2)), 4)),
        delay=(None if args.get("delay") is None
               else max(0.0, min(float(args["delay"]), 5.0))))
    return summary


def tool_validate(args):
    import validator
    return validator.validate_dir(str(_confine(args["dir"])))


def tool_coverage(args):
    d = _confine(args["dir"])
    cov_path = d / "coverage.json"
    if cov_path.exists():
        doc = json.loads(cov_path.read_text())
        return {"dir": str(d), "coverage": doc.get("coverage"),
                "gate": doc.get("gate"),
                "pages_crawled": (doc.get("crawl") or {}).get("pages_crawled")}
    import dna_extractor
    claims_doc = json.loads((d / "claims.json").read_text())
    claims = [dna_extractor.Claim(**c) for c in claims_doc["claims"]]
    return {"dir": str(d),
            "coverage": dna_extractor.coverage_report(
                claims, claims_doc.get("conflicts", [])),
            "gate": claims_doc.get("gate")}


def tool_decide_mock(args):
    import jev_decision
    d = _confine(args["dir"])
    claims_doc = json.loads((d / "claims.json").read_text())
    return jev_decision.decisions_for(
        claims_doc["claims"], claims_doc.get("conflicts", []),
        claims_doc.get("nulls", []), claims_doc.get("owner_questions", []))


def tool_freshness(args):
    import living
    d = _confine(args["dir"])
    doc = json.loads((d / "claims.json").read_text())
    rep = living.freshness_report(doc["claims"])
    rep.pop("rows", None)
    return rep


def tool_context_route(args):
    import living
    return living.route_context(args["surface"], int(args["hour"]),
                                args.get("audience", "first_time"),
                                args.get("open_now"))


HANDLERS = {"extract": tool_extract, "validate": tool_validate,
            "coverage": tool_coverage, "decide_mock": tool_decide_mock,
            "freshness": tool_freshness, "context_route": tool_context_route}


def handle(msg):
    """One JSON-RPC message -> response dict or None (notification)."""
    method, mid = msg.get("method"), msg.get("id")
    params = msg.get("params") or {}
    if method == "initialize":
        result = {"protocolVersion": params.get("protocolVersion", PROTOCOL),
                  "capabilities": {"tools": {}},
                  "serverInfo": SERVER}
    elif method in ("notifications/initialized", "notifications/cancelled"):
        return None
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        name, args = params.get("name"), params.get("arguments") or {}
        if name not in HANDLERS:
            return {"jsonrpc": "2.0", "id": mid,
                    "error": {"code": -32602, "message": f"unknown tool {name}"}}
        try:
            payload = HANDLERS[name](args)
            result = {"content": [{"type": "text",
                                   "text": json.dumps(payload, indent=2, default=str)}],
                      "structuredContent": payload, "isError": False}
        except SystemExit as e:  # extractor hard stops (robots, no pages)
            result = {"content": [{"type": "text", "text": str(e)}], "isError": True}
        except Exception as e:
            result = {"content": [{"type": "text",
                                   "text": f"{type(e).__name__}: {e}"}],
                      "isError": True}
    else:
        if mid is None:
            return None
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": f"method not found: {method}"}}
    if mid is None:
        return None
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, default=str) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
