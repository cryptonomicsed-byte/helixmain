"""Security/policy: SSRF guard, robots, path confinement, href filtering."""
import os, sys, unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import dna_extractor as dx
import assets, mcp_server, diff_report


def resolver_to(*ips):
    return lambda host: set(ips)


class TestSsrfGuard(unittest.TestCase):
    def test_schemes_blocked(self):
        for u in ("file:///etc/passwd", "ftp://example.com/x",
                  "gopher://example.com/", "data:text/html,hi"):
            with self.assertRaises(dx.UnsafeUrl):
                dx.assert_public_url(u, resolver=resolver_to("8.8.8.8"))

    def test_userinfo_and_whitespace_blocked(self):
        for u in ("https://user:pass@example.com/", "https://example.com/\nSet-Cookie: x",
                  "https://exa mple.com/"):
            with self.assertRaises(dx.UnsafeUrl):
                dx.assert_public_url(u, resolver=resolver_to("8.8.8.8"))

    def test_private_targets_blocked(self):
        for ip in ("127.0.0.1", "10.0.0.5", "192.168.1.1", "172.16.0.9",
                   "169.254.169.254", "100.64.1.1", "::1", "fd00::1", "0.0.0.0"):
            with self.assertRaises(dx.UnsafeUrl, msg=ip):
                dx.assert_public_url("https://example.com/",
                                     resolver=resolver_to(ip))

    def test_mixed_resolution_blocked(self):
        # One public + one private answer = rebinding shape; refuse all.
        with self.assertRaises(dx.UnsafeUrl):
            dx.assert_public_url("https://example.com/",
                                 resolver=resolver_to("8.8.8.8", "10.0.0.5"))

    def test_public_and_fakeip_allowed(self):
        dx.assert_public_url("https://example.com/", resolver=resolver_to("8.8.8.8"))
        # Fake-IP egress proxies synthesize 198.18/15 for public hosts.
        dx.assert_public_url("https://example.com/",
                             resolver=resolver_to("198.18.182.113"))

    def test_strict_global_env(self):
        with mock.patch.dict(os.environ, {"DNA_STRICT_GLOBAL": "1"}):
            with self.assertRaises(dx.UnsafeUrl):
                dx.assert_public_url("https://example.com/",
                                     resolver=resolver_to("198.18.182.113"))

    def test_literal_ip_host(self):
        with self.assertRaises(dx.UnsafeUrl):
            dx.assert_public_url("http://169.254.169.254/latest/meta-data/")
        dx.assert_public_url("http://8.8.8.8/")

    def test_redirect_hop_revalidated(self):
        h = dx._GuardedRedirect()
        with self.assertRaises(dx.UnsafeUrl):
            h.redirect_request(None, None, 302, "Found", {},
                               "http://127.0.0.1/admin")

    def test_offhost_sitemap_skipped(self):
        class R:
            def sitemaps(self): return ["https://evil.example/sitemap.xml"]
            def allows(self, u): return True
        urls, docs, errors = dx.discover_sitemaps(
            "https://example.com/", R(),
            fetcher=lambda u: (_ for _ in ()).throw(AssertionError("fetched off-host")))
        self.assertEqual(urls, [])
        self.assertTrue(any("off-host" in e["error"] for e in errors))

    def test_gather_clamps_knobs(self):
        # delay/pages/depth clamps keep a hostile caller from parking us.
        seen = {}
        def fake_fetch(url, timeout=15):
            seen["url"] = url
            return url, "text/html", b"<html><title>t</title></html>"
        class R:
            def allows(self, u): return True
            def delay(self): return None
            def sitemaps(self): return []
        with mock.patch.object(dx, "assert_public_url", lambda u, **k: u):
            claims, rep = dx.gather("https://example.com/", max_pages=9999,
                                    max_depth=99, delay=3600,
                                    fetcher=fake_fetch, robots=R())
        self.assertEqual(rep["max_pages"], 50)
        self.assertEqual(rep["max_depth"], 4)
        self.assertLessEqual(rep["polite_delay_seconds"], 5.0)


class TestPathConfinement(unittest.TestCase):
    def test_escape_blocked(self):
        for p in ("../../etc", "/etc/passwd", "~/../../etc"):
            with self.assertRaises(ValueError):
                mcp_server._confine(p)

    def test_inside_workspace_ok(self):
        p = mcp_server._confine("dna-extractor/benchmark/nostlink")
        self.assertTrue(str(p).startswith(str(mcp_server.WORKSPACE)))

    def test_host_dotdot_not_a_path(self):
        # urlparse('https://../').hostname is '..' — must be sanitized
        # before it becomes the default out_dir segment.
        import re
        from urllib.parse import urlparse
        host = re.sub(r"[^a-z0-9.-]+", "-",
                      (urlparse("https://../").hostname or "site").lower())
        self.assertEqual(host.strip(".-") or "site", "site")


class TestHrefFiltering(unittest.TestCase):
    def test_safe_url(self):
        self.assertIsNone(assets.safe_url("javascript:alert(1)"))
        self.assertIsNone(assets.safe_url("data:text/html,<script>"))
        self.assertEqual(assets.safe_url("https://example.com/x"),
                         "https://example.com/x")

    def test_landing_drops_javascript_door(self):
        doc = {"claims": [], "primary_picks": {}, "record_hash": "sha256:x"}
        by = {"doors.ordering": [{"value": "javascript:alert(1)",
                                  "source_rank": 30, "confidence": 0.9,
                                  "sources": []}],
              "identity.name": [{"value": "<b>Shop</b>", "source_rank": 30,
                                 "confidence": 0.9, "sources": []}]}
        html_out = assets.landing_html(doc, by)
        self.assertNotIn("javascript:", html_out)
        self.assertIn("&lt;b&gt;Shop&lt;/b&gt;", html_out)


class TestContentHash(unittest.TestCase):
    def test_stable_across_clock_and_version(self):
        base = [{"field": "identity.phone", "value": "+1", "status": "draft",
                 "source_kind": "visible", "fetched_at": "t1",
                 "extractor_version": "0.3.0"}]
        later = [dict(base[0], fetched_at="t2", extractor_version="0.7.0")]
        self.assertEqual(diff_report.content_hash(base),
                         diff_report.content_hash(later))

    def test_changes_with_value(self):
        a = [{"field": "identity.phone", "value": "+1", "status": "draft",
              "source_kind": "visible"}]
        b = [dict(a[0], value="+2")]
        self.assertNotEqual(diff_report.content_hash(a),
                            diff_report.content_hash(b))


if __name__ == "__main__":
    unittest.main()
