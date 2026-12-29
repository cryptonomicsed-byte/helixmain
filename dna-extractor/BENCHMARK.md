# DNA extractor benchmark — multi-vertical, public sites

Generated 2026-12-25T16:36:31.614849+00:00 · extractor 0.8.0 · caps 12 pages / depth 2 · robots honored, no bypass, draft CARDs untrusted, null stays null.

| vertical | site | ok | pages | claims (raw→merged) | coverage | taxonomy | quality | enrichment fields | conflicts | critical nulls | seconds | valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| travel | collette | yes | 12 | 897→329 | 61.8% (21/34) | travel/agency | 78.0 B | 11 | 2 | 4 | 35.651 | yes |
| restaurant | marios-pizza-orlando | yes | 12 | 775→456 | 73.5% (25/34) | food/restaurant/pizza | 86.3 A | 13 | 0 | 2 | 18.638 | yes |
| beauty | maracana-barbers | yes | 10 | 319→198 | 61.8% (21/34) | beauty/barber | 80.6 B | 11 | 0 | 4 | 15.067 | yes |
| museum | orlando-museum-of-art | yes | 12 | 654→254 | 61.8% (21/34) | culture/museum | 80.9 B | 12 | 0 | 4 | 28.904 | yes |
| real_estate | kn-premier-realty | yes | 11 | 697→374 | 41.2% (14/34) | real-estate/brokerage | 69.6 C | 6 | 0 | 8 | 23.809 | yes |
| travel_agency_baseline | nostlink | yes | 2 | 52→53 | 44.1% (15/34) | technology/ai-integration | 69.2 C | 8 | 0 | 8 | 9.405 | yes |

## Per-site detail

### travel — collette
- seed: https://www.gocollette.com/en-us/travel-campaigns/small-group-explorations
- final_url: https://www.gocollette.com/en-us/travel-campaigns/small-group-explorations
- sitemap_urls: 500 · links_discovered: 642 · deduped: 572
- critical_nulls: identity.hours, offers.items, policies.allergen, doors.booking
- validation_errors: none
- validation_warnings: none
- CARD: benchmark/collette/CARD.md

### restaurant — marios-pizza-orlando
- seed: https://mariospizzaorlando.com/
- final_url: https://mariospizzaorlando.com/
- sitemap_urls: 55 · links_discovered: 56 · deduped: 325
- critical_nulls: policies.allergen, doors.booking
- validation_errors: none
- validation_warnings: none
- CARD: benchmark/marios-pizza-orlando/CARD.md

### beauty — maracana-barbers
- seed: https://www.maracanabarbers.com/en/
- final_url: https://www.maracanabarbers.com/en/
- sitemap_urls: 5 · links_discovered: 10 · deduped: 124
- critical_nulls: offers.items, policies.allergen, doors.booking, doors.ordering
- validation_errors: none
- validation_warnings: none
- CARD: benchmark/maracana-barbers/CARD.md

### museum — orlando-museum-of-art
- seed: https://omart.org/visit/tickets/
- final_url: https://omart.org/visit/tickets/
- sitemap_urls: 206 · links_discovered: 222 · deduped: 403
- critical_nulls: offers.items, policies.allergen, doors.booking, doors.ordering
- validation_errors: none
- validation_warnings: none
- CARD: benchmark/orlando-museum-of-art/CARD.md

### real_estate — kn-premier-realty
- seed: https://www.knpremier.com/
- final_url: https://www.knpremier.com/
- sitemap_urls: 0 · links_discovered: 23 · deduped: 327
- critical_nulls: identity.name, identity.email, identity.address, identity.hours, offers.items, policies.allergen, doors.booking, doors.ordering
- validation_errors: none
- validation_warnings: none
- CARD: benchmark/kn-premier-realty/CARD.md

### travel_agency_baseline — nostlink
- seed: https://helixmain.duckdns.org/
- final_url: https://helixmain.duckdns.org/
- sitemap_urls: 0 · links_discovered: 2 · deduped: 10
- critical_nulls: identity.name, identity.phone, identity.address, identity.hours, offers.items, policies.allergen, doors.booking, doors.ordering
- validation_errors: none
- validation_warnings: none
- CARD: benchmark/nostlink/CARD.md

## Aggregate (successful sites only)

- sites ok: 6/6
- coverage range: 41.2–73.5%
- seconds range: 9.405–35.651s
- taxonomy accuracy: 6/6
- quality range: 69.2–86.3
- total conflicts surfaced: 2
- all CARDs validate: True

Limits: no JS rendering (JS-heavy sites under-extract), no OCR/PDF in crawl (same-site PDF text layer only, capped), semantic layer is evidence-weighted deterministic heuristics evidence-or-null, price/allergen truth owner/POS-gated. Coverage is fields filled of 34 expected, not correctness — owner confirm is the truth gate.
