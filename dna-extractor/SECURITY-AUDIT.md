# Security / policy audit — 2026-12-25

Scope: `dna_extractor.py` fetch/crawl, `mcp_server.py` path confinement,
`assets.py` landing render, `living.py` passport mock, `jev_decision.py`
stub. No key, spending, outreach, or push. Tests:
`tests/test_security_policy.py` (17 tests; suite 92/92).

## Fixed this pass

1. **SSRF / scheme guard** (`assert_public_url`, new). Before: `fetch()`
   passed any URL to `urlopen` — `file://`, `ftp://`, loopback, RFC1918,
   and cloud-metadata `169.254.169.254` were all reachable from a seed,
   a redirect, or a robots-listed sitemap. Now: http(s) only, no
   userinfo, no whitespace/control chars (also kills CARD frontmatter
   injection via a crafted seed), host must resolve only to public
   addresses — loopback/private/link-local/multicast/reserved/
   unspecified/site-local and CGNAT `100.64/10` (Tailscale; `is_private`
   is False there) denied, mixed public+private answers denied.
   Every redirect hop re-validated (`_GuardedRedirect`, max 5).
   - Fake-IP exception: egress proxies/VPNs synthesize `198.18.0.0/15`
     answers for public hosts (this sandbox does — every host resolves
     there), and strict `is_global` breaks all fetching in that setup.
     `198.18/15` is benchmarking space, not assigned to services, so it
     is allowed by default; `DNA_STRICT_GLOBAL=1` restores strict
     `is_global` for hosted/multi-tenant deployment.
     `DNA_ALLOW_PRIVATE=1` is the operator-only local-dev escape hatch.
   - Residual: DNS-rebinding TOCTOU between check and connect. IP
     pinning would break TLS SNI/vhosts; per-hop re-check is the
     mitigation. Hosted deployment should also egress-filter.
2. **Off-host sitemaps skipped.** `robots.txt` `Sitemap:` lines are
   site-controlled; before, an off-host sitemap URL was fetched as-is
   (SSRF + policy hole). Now same-host only, recorded in
   `sitemap_errors`. Tradeoff: CDN-hosted sitemaps are ignored.
3. **Knob clamps.** `max_pages` 1–50, `max_depth` 0–4, caller `delay`
   0–5s in `gather()` and the MCP tool (a hostile MCP caller could
   previously park the server with `delay=3600` or crawl unbounded).
   Robots crawl-delay now honored up to 30s (was capped at 5s, i.e.
   crawling faster than the site asked).
4. **MCP path confinement.** `_confine()` already resolved symlinks and
   required workspace containment (verified, tested). Fixed: default
   out-dir host segment — `urlparse("https://../").hostname == ".."`
   would have become a path segment; now sanitized to `[a-z0-9.-]`,
   dot-stripped. `DNA_WORKSPACE` env overrides the confinement root
   (installed-package layout has no `~/workspace` parent).
5. **Landing href filtering.** `html.escape` does not stop
   `javascript:`/`data:` URLs from extracted claims. Doors, socials,
   and logo now render only http(s); palette colors must match a hex
   regex before entering CSS.
6. **JSON-LD recursion cap.** `walk_schema` depth-capped at 12; hostile
   nesting previously recursed to `RecursionError`.

## Verified already-sound

- Robots: fetched per host, checked for seed + every crawled URL +
  sitemap docs; disallowed seed hard-stops, no bypass/CAPTCHA/login
  paths skipped, identifiable UA, 2 MB body cap, 200 KB robots cap,
  15s/10s timeouts, TLS verification on (no `CERT_NONE` anywhere).
- Same-host crawl only; off-host redirects skipped except seed
  canonical-host migration, which re-reads the new host's robots.
- No subprocess/eval/exec/pickle/shell in any module. Jev HTTP adapter
  is a stub that raises; env var *names* only, no keys in code.
  Passport HMAC uses an explicit demo key and `mock: true`.
- Owner-confirm/validator are local-file tools (operator trust level);
  MCP is the only agent-facing door and it confines paths.

## Residual / policy choices (documented, not silently changed)

- **Robots unreachable = allowed** (4xx convention). RFC 9309 treats
  5xx as "assume disallowed, retry later"; current code cannot
  distinguish. Acceptable for owner-directed extraction of public
  sites; revisit before any hosted crawler.
- **record_hash churn**: includes `fetched_at`/`extractor_version`, so
  it changes every run even when content is identical (proven in the
  2026-12-25 re-extraction: zero content diff, hash changed).
  `content_hash` (field/value/status/source_kind) is now emitted
  alongside and is the change signal; record_hash semantics left
  untouched to keep validator/owner-confirm chain compatibility.
- Extraction stores published phone/email/address claims — public
  business facts only by design; no PHI/customer/payment data paths
  exist. Draft CARDs are untrusted until owner confirms.
