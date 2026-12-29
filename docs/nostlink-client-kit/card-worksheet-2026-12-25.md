# A1 CARD worksheet — 2026-12-25

Source: local `CARD.md` + `card-endpoint-proof/CARD.md` in client-kit.
HQ draft's exact 19 nulls + 3 conflicts are **not in local files** — Card
Steward must export that list from NostLink HQ; this worksheet accounts for
every null/conflict visible locally and pre-stages the HQ list format. No
values invented; nulls stay null until owner answers. Nothing applied/published.

## Locked facts (prefilled, no owner answer needed)

| Field | Value | Tag |
|---|---|---|
| name | NostLink | locked |
| tagline | AI integration for travel businesses | locked |
| public_contact_email | swibe.techgnosis@gmail.com | locked |
| pricing_monthly | Lean 299 / Assistant 500 / Full 1500 | locked |
| setup | Lean 750 / Assistant 1000 / Full 1500 | locked |
| founding_five | half-off setup, lifetime grandfathered | locked |
| autopay_discount_percent | 5 | locked |
| palette | petrol #0B2E35, coral #FF5A3C, amber #FFC24B, paper #F7F3EA | locked |
| socials | x/youtube/instagram/threads/facebook/tiktok @nostlink | locked |
| grounding | unknowns escalate, never invent | locked |

## Explicit local nulls (2)

| Field | Current | Tag | Recommended default |
|---|---|---|---|
| phone | null (Cartesia candidate unverified, do not publish) | stay-null | Keep null until A9 read-only verification proves number identity/status |
| socials.linkedin | null (needs connections) | owner-answer | Keep null until claimed; do not publish placeholder |

## Conflicts (local, flagged not fixed)

1. **Stale website/qr_destination** — both point at
   `https://nostlink.oss-weekly-discovery-20261004.workers.dev` (abandoned,
   302-repointed). Canonical: caller auto=1 URL + https://helixmain.duckdns.org/.
2. **Status conflict** — local CARD "owner-confirmed facts only" vs public
   card page "status draft" (dna_nostlink_v1 v1). One status must win before
   confirmed-card gate / hash chain.
3. **Doors vs nulls** — doors list includes phone/social while phone is null
   and caller Call/Text doors are disabled. Either scope doors to QR+chat
   until phone verified, or annotate phone door as pending.
4. **Pomelli phrases** — seamless/trustworthy/Flexible Plans etc. explicitly
   NOT owner-confirmed; excluded from CARD until owner confirms wording.

## HQ 19 nulls + 3 conflicts — accounting

Not present in any local file checked 2026-12-25. Do not fabricate the list.
Card Steward export required with format: field | current value | source |
tag (locked / owner-answer / stay-null) | recommended default. The 2 local
nulls and conflicts 1–3 above likely overlap the HQ 3 conflicts; reconcile
on export, count must total 19+3 with none dropped.

## Owner questions (≤10, defaults recommended)

1. Approve canonical QR destination + CARD website/qr update? Default: yes.
2. CARD status: owner-confirmed or draft? Default: draft until this worksheet answered, then confirm + hash.
3. Phone: keep null until Cartesia verification? Default: yes.
4. LinkedIn: keep null / claim later? Default: keep null.
5. Doors: QR+chat only until phone verified? Default: yes, annotate phone pending.
6. Pomelli phrases: confirm any, or keep excluded? Default: excluded.
7. Legal entity name for CARD/contracts? Default: stay null until entity formed.
8. Domain: keep parked (DuckDNS interim)? Default: yes, packet A5 first.
9. Booking URL for agent tool? Default: null until confirmed booking page exists.
10. Low-end ladder ($10/$19/$29/$99) into CARD pricing? Default: no, locked tiers only until decided.

## Proposed CARD diff (prepared, NOT applied)

- website: workers.dev → https://helixmain.duckdns.org/
- qr_destination: workers.dev → canonical caller auto=1 URL
- doors: [QR, chat] + phone_pending annotation (pending Q5)
- status: reconcile per Q2, then version bump + hash chain per spec
