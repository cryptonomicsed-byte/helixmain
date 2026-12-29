#!/usr/bin/env python3
"""Dark-web EXPOSURE adapter: design + mock only. No Tor, no scraping.

Context: Oniux (Rust) routes an application's traffic through Tor network
namespaces. That is a transport/isolation tool, not a scraper and not a
data source. This module does not use Oniux, Tor, onion services, or any
network at all. A future real provider, if ever authorized, would be a
licensed clearnet threat-intelligence API queried about the owner's own
assets -- never agent browsing/scraping of dark-web marketplaces/forums.

Purpose (only): owner-authorized brand / domain / business-email breach
and impersonation exposure ALERTS for the business that owns the asset.

Hard rules, enforced in code below:
- Owner authorization required, scoped to named assets, expiring. No
  authorization -> no query, not even the mock.
- Findings are APPENDIX ONLY: never acting CARD facts, never quotable by
  the agent, never merged into claims, never resolve a null/conflict.
  Source rank 1 -- lowest of all (below inferred 5).
- No leaked credential values, ever: counts/categories only. Passwords,
  tokens, secrets, hashes of credentials are dropped, not stored.
- No personal data: third-party emails/phones/SSNs/DOBs/addresses are
  redacted or the finding is dropped. The queried business email itself
  is stored only as a hash + domain.
- Prohibited content is dropped whole, unexamined beyond the category
  label: CSAM, weapons, drugs, stolen-data listings, personal-data dumps,
  malware/exploit sales, violence, trafficking. We never fetch, store,
  summarize, or link such content. No .onion URLs are stored.
- Every surviving finding becomes an owner question with a defensive
  recommended action (rotate, MFA, takedown, verify). Never an
  instruction to access, buy from, or contact a dark-web source.
"""
from __future__ import annotations
import hashlib, re
from dataclasses import dataclass, field
from datetime import date

VERSION = "0.1.0"
SOURCE_KIND = "darkweb_exposure"
SOURCE_RANK = 1  # lowest: schema40 visible30 meta20 social10 inferred5

ASSET_TYPES = {"brand", "domain", "business_email"}
CATEGORIES = {"breach_mention", "credential_leak_mention", "impersonation",
              "lookalike_domain", "brand_mention", "phishing_kit_mention"}
PROHIBITED_CATEGORIES = {"csam", "weapons", "drugs", "stolen_data_sale",
                         "personal_data_dump", "malware_sale",
                         "exploit_sale", "violence", "trafficking",
                         "counterfeit_documents"}
SEVERITIES = {"low", "medium", "high", "critical"}
# Fields a provider may return that we will even look at. Anything else
# (raw_content, snippet, dump, records, ...) is discarded unread.
ALLOWED_FIELDS = {"category", "severity", "first_seen", "last_seen",
                  "mention_count", "record_count_hint", "source_type",
                  "summary"}
FORBIDDEN_FIELD_NAMES = {"password", "passwd", "credential", "credentials",
                         "secret", "token", "api_key", "private_key",
                         "ssn", "dob", "date_of_birth", "address",
                         "phone", "raw_content", "dump", "records",
                         "onion_url", "url", "link"}
_EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
_PHONE_RE = re.compile(r"\+?\d[\d\s().-]{7,}\d")
_ONION_RE = re.compile(r"\b[a-z2-7]{16,56}\.onion\b", re.I)
_SECRET_ASSIGN_RE = re.compile(
    r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key)\s*[:=]\s*\S+")
_LONG_TOKEN_RE = re.compile(r"\b[A-Za-z0-9+/=_-]{32,}\b")
_SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

RECOMMENDED_ACTIONS = {
    "breach_mention": "Confirm which systems/accounts are affected; "
                      "force password rotation + MFA there; do not buy "
                      "or download the leaked data.",
    "credential_leak_mention": "Rotate affected business passwords, "
                               "revoke sessions/API keys, enforce MFA; "
                               "values were not collected.",
    "impersonation": "Verify the impersonating presence via the "
                     "platform's own reporting/takedown channel; warn "
                     "customers on owned channels.",
    "lookalike_domain": "Consider defensive registration / registrar or "
                        "UDRP takedown; monitor for phishing use.",
    "brand_mention": "Review context category only; no action unless "
                     "it escalates to impersonation or sale of data.",
    "phishing_kit_mention": "Warn customers on owned channels, check "
                            "DMARC/SPF/DKIM, report via registrar/host.",
}


def _asset_ref(asset_type: str, asset: str) -> dict:
    """Store asset as hash (+ domain for email). No personal data kept."""
    a = asset.strip().lower()
    ref = {"asset_type": asset_type,
           "asset_sha256": hashlib.sha256(a.encode()).hexdigest()[:16]}
    if asset_type == "domain":
        ref["domain"] = a
    elif asset_type == "business_email":
        ref["domain"] = a.rsplit("@", 1)[-1] if "@" in a else None
    elif asset_type == "brand":
        ref["brand"] = asset.strip()
    return ref


@dataclass
class ExposureAuthorization:
    """Owner authorization for exposure checks on the owner's own assets."""
    owner_authorized: bool
    assets: list  # [{"asset_type": ..., "asset": ...}, ...]
    purpose: str = "breach_impersonation_exposure_alerts"
    expires: str = ""  # ISO date; empty = invalid
    authorized_scope_note: str = ""

    def validate(self, asset_type: str, asset: str, today=None) -> list:
        errors = []
        if not self.owner_authorized:
            errors.append("not owner-authorized")
        if asset_type not in ASSET_TYPES:
            errors.append(f"asset_type {asset_type!r} not allowed")
        if self.purpose != "breach_impersonation_exposure_alerts":
            errors.append("purpose must be breach/impersonation alerts only")
        today = today or date.today().isoformat()
        if not self.expires or self.expires < today:
            errors.append("authorization expired or undated")
        scoped = {(a.get("asset_type"), str(a.get("asset", "")).strip().lower())
                  for a in self.assets}
        if (asset_type, asset.strip().lower()) not in scoped:
            errors.append("asset not in authorized scope")
        return errors


def sanitize_summary(text: str):
    """Redact personal/secret material from a provider summary.
    Returns (clean_text, redactions) or (None, reason) to drop."""
    if not isinstance(text, str):
        return None, "summary not text"
    if _ONION_RE.search(text):
        return None, "onion address present -> drop whole finding"
    if _SSN_RE.search(text):
        return None, "SSN-like value present -> drop whole finding"
    redactions = 0
    for rx, label in ((_SECRET_ASSIGN_RE, "[secret-redacted]"),
                      (_EMAIL_RE, "[email-redacted]"),
                      (_PHONE_RE, "[phone-redacted]"),
                      (_LONG_TOKEN_RE, "[token-redacted]")):
        text, n = rx.subn(label, text)
        redactions += n
    return text[:280], redactions


def sanitize_finding(raw: dict, asset_type: str, asset: str):
    """Provider record -> appendix alert, or (None, drop_reason).
    Prohibited categories drop whole, examined no further."""
    if not isinstance(raw, dict):
        return None, "not a record"
    category = raw.get("category")
    if category in PROHIBITED_CATEGORIES:
        return None, f"prohibited category {category!r} dropped unexamined"
    if category not in CATEGORIES:
        return None, f"unknown category {category!r} dropped"
    present_forbidden = FORBIDDEN_FIELD_NAMES & set(raw)
    # Credential/personal fields present: we refuse the record rather
    # than ingest-and-strip values we must never hold.
    hard = present_forbidden - {"url", "link", "onion_url"}
    if hard:
        return None, f"forbidden fields present {sorted(hard)} -> dropped, values unread"
    severity = raw.get("severity", "low")
    if severity not in SEVERITIES:
        severity = "low"
    summary, redactions = sanitize_summary(raw.get("summary", ""))
    if summary is None:
        return None, redactions
    alert = {
        **_asset_ref(asset_type, asset),
        "category": category,
        "severity": severity,
        "first_seen": raw.get("first_seen"),
        "last_seen": raw.get("last_seen"),
        "mention_count": raw.get("mention_count"),
        "record_count_hint": raw.get("record_count_hint"),  # count only
        "source_type": raw.get("source_type", "threat_intel_provider"),
        "summary": summary,
        "redactions": redactions,
        "source_kind": SOURCE_KIND,
        "source_rank": SOURCE_RANK,
        "acting": False,
        "quotable": False,
        "status": "appendix_alert",
        "recommended_action": RECOMMENDED_ACTIONS[category],
    }
    return alert, None


def owner_questions(alerts: list) -> list:
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    qs = []
    for a in sorted(alerts, key=lambda x: order[x["severity"]]):
        who = a.get("domain") or a.get("brand") or "authorized asset"
        qs.append({
            "field": f"appendix.darkweb_exposure.{a['category']}",
            "question": (f"Exposure alert ({a['severity']}): {a['category']} "
                         f"mentioning {who}. {a['recommended_action']} "
                         f"Confirm you want this action taken?"),
            "severity": a["severity"], "acting": False,
        })
    return qs


class ExposureAdapter:
    """Interface: authorized asset -> raw provider records.
    Real implementation (future, separately authorized): licensed
    clearnet threat-intel API. Never Tor/Oniux scraping."""
    def fetch(self, asset_type, asset): raise NotImplementedError


class MockExposureAdapter(ExposureAdapter):
    """Canned records for tests/demo; never touches network/Tor."""
    def __init__(self, records=None):
        self.records = records or {}  # (asset_type, asset.lower()) -> [raw]

    def fetch(self, asset_type, asset):
        return list(self.records.get((asset_type, asset.strip().lower()), []))


class LiveExposureAdapter(ExposureAdapter):
    def fetch(self, asset_type, asset):
        raise RuntimeError(
            "live dark-web exposure provider not authorized/installed; "
            "no Tor/Oniux scraping path exists in this codebase")


def run_exposure_check(auth: ExposureAuthorization, asset_type: str,
                       asset: str, adapter=None, today=None) -> dict:
    """Authorized mock check -> appendix block. Raises on no auth."""
    errors = auth.validate(asset_type, asset, today=today)
    if errors:
        raise PermissionError("exposure check refused: " + "; ".join(errors))
    adapter = adapter or MockExposureAdapter()
    alerts, dropped = [], []
    for raw in adapter.fetch(asset_type, asset):
        alert, reason = sanitize_finding(raw, asset_type, asset)
        if alert:
            alerts.append(alert)
        else:
            dropped.append(reason)  # reasons only, never the content
    return {
        "appendix": {
            "darkweb_exposure": {
                "acting": False, "quotable": False,
                "source_kind": SOURCE_KIND, "source_rank": SOURCE_RANK,
                "asset": _asset_ref(asset_type, asset),
                "alerts": alerts,
                "dropped_count": len(dropped),
                "dropped_reasons": dropped,
                "note": "Appendix alerts only. Never acting CARD facts, "
                        "never quoted to customers, never resolve "
                        "nulls/conflicts. No credential values or "
                        "personal data collected.",
            }
        },
        "owner_questions": owner_questions(alerts),
    }


def attach_appendix(claims_doc: dict, exposure_result: dict) -> dict:
    """Attach under appendix only. Claims/acting layer untouched, so
    record_hash/content_hash over claims do not change."""
    doc = dict(claims_doc)
    appendix = dict(doc.get("appendix") or {})
    appendix.update(exposure_result["appendix"])
    doc["appendix"] = appendix
    doc["owner_questions"] = list(doc.get("owner_questions") or []) + \
        exposure_result["owner_questions"]
    return doc
