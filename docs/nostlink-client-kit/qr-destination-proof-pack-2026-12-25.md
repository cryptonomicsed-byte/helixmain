# A2 QR destination proof pack — 2026-12-25

Probed read-only 2026-12-25 ~08:10 EST (13:10 UTC crawl). Nothing submitted,
published, deployed, or changed. Browser text fetch does not expose raw status
codes, so "rendered" below means the page content returned; prior finish-all
spot-verification (2026-12-25 01:22 EST) recorded HTTP 200 / Worker 302.

## Canonical destination

`https://caller.helixmain.duckdns.org/?npub=npub1c3pm7warxh556ljg8lxvylj3gn3lgeransv3w8vk6vwkmp5lcchqczgar9&name=NostLink&auto=1`

## Probe results

| Target | Result |
|---|---|
| Canonical caller (auto=1) | Rendered "NostLink · AI voice agent", Live call, Tap to call, CARD-only grounding copy, QR image `https://caller.helixmain.duckdns.org/qr/nostlink-caller.png`, Talk/Chat live, Call/Text honestly "No phone/SMS number confirmed", Use-my-agent "Not published on this CARD" |
| Worker `https://nostlink.oss-weekly-discovery-20261004.workers.dev` | Rendered identical caller content + same caller QR image — consistent with 302 repoint to canonical (status code not exposed by text fetch; 302 recorded in finish-all verification) |
| Voice health `https://voice.helixmain.duckdns.org/health` | `{"status":"ok","card_id":"dna_nostlink_v1","backend":"deepseek","qr_backend":"gemini_live","qr_backend_configured":true,"qr_model":"gemini-3.8-live"}` |
| Landing `https://helixmain.duckdns.org/` | Rendered NostLink landing, tiers $299/$500/$1,500, contact swibe.techgnosis@gmail.com, QR image `https://helixmain.duckdns.org/qr/nostlink-caller.png`, "QR target verified live" |
| Card `https://helixmain.duckdns.org/card.html` | Rendered public card, card_id dna_nostlink_v1 version 1 **status draft**, plans, contact, website https://helixmain.duckdns.org/, grounding policy |
| Directory `https://dashboard.iadooh.duckdns.org/directory/` | Rendered public read-only, 0 listed. Submit link not present in text extraction this probe; rendered submit link/form verified earlier 2026-12-25 05:55–07:21 EST |

## Local QR files (decode not available: no cv2/zbarimg in this environment)

| File | Bytes | SHA256 (first 16) |
|---|---:|---|
| social-assets/nostlink-qr.png | 813 | 6cb1000a94ab4da4 |
| brand-kit/qr-card-1080x1350.png | 44,822 | ee50dd1ec4b8e5ab |
| agent-voice-caller-qr.png | 1,011 | bea1124282d54154 |

QR payload decode was verified in finish-all (canonical auto=1, hashes
unchanged at Talking Avatar verification). Re-decode locally once a decoder
is available; do not claim fresh decode from this pack.

## Conflicts / stale values found

- Local CARD.md website + qr_destination still point at abandoned workers.dev
  URL, not canonical caller / helixmain landing. Worker redirects, so scans
  still land correctly, but CARD values are stale.
- Public card page says status **draft** while local CARD.md says
  owner-confirmed facts. Reconcile before confirmed-card gate.
- Caller Call/Text/Use-my-agent doors honestly disabled (phone null, no MCP
  endpoint published) — correct fail-closed behavior, not a defect.

## Owner ask (one line)

Approve canonical caller URL above as the official QR destination, and approve
updating CARD website/qr_destination from workers.dev to canonical caller +
https://helixmain.duckdns.org/ (diff prepared in CARD worksheet, not applied).
