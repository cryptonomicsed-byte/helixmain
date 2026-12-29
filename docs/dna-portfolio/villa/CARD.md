---
format: business-card/0.1
id: dna-www-villacastriota-com
version: 1
status: draft
record_hash: sha256:39f264b0a6cd4be9927bd952092b1066364169f4d4fa445ccb5197b1e361171c
previous_version: null
previous_hash: null
source_url: https://www.villacastriota.com
extracted_at: 2026-12-29T05:03:26.456228+00:00
extractor: dna-extractor/0.8.0
---

# CARD draft — untrusted until owner confirms

## Gather-before-card gate

- gate_passed: True
- pages_crawled: 2
- sitemap_urls_found: 0
- internal_links_discovered: 2
- raw_claims: 94 → merged_claims: 91 (deduped 8)
- coverage: 41.2% of expected CARD fields filled
- conflicts: 0 · critical_nulls: 7
- warning: 7 critical fields null after full gather

## Coverage per CARD layer

| layer | filled | null | conflict | expected |
|---|---|---|---|---|
| identity | 4 | 5 | 0 | 9 |
| brand | 2 | 0 | 0 | 2 |
| voice | 1 | 0 | 0 | 1 |
| visual | 1 | 5 | 0 | 6 |
| sonic | 0 | 1 | 0 | 1 |
| offers | 0 | 2 | 0 | 2 |
| services | 1 | 0 | 0 | 1 |
| people | 0 | 1 | 0 | 1 |
| policies | 0 | 1 | 0 | 1 |
| competitors | 0 | 1 | 0 | 1 |
| personas | 1 | 0 | 0 | 1 |
| swot | 0 | 1 | 0 | 1 |
| proof | 0 | 1 | 0 | 1 |
| doors | 3 | 2 | 0 | 5 |
| taxonomy | 1 | 0 | 0 | 1 |

## CARD quality score

- score: 69.6/100 (grade C) — completeness 33.6 · evidence 76.1 · conflict 100.0 · freshness 100.0
- critical filled: 2/9 · core coverage: 41.2% · enrichment fields: 9/24
- taxonomy: {'category': 'travel/lodging', 'basis': 'weighted-evidence', 'score': 44.5, 'runner_up': {'category': 'food/restaurant', 'score': 34.8}, 'margin': 0.219, 'top_scores': [{'category': 'travel/lodging', 'score': 44.5}, {'category': 'food/restaurant', 'score': 34.8}, {'category': 'health/clinic', 'score': 28.0}], 'needs_owner_confirm': True} (conf 0.65)
- draft score = what the scrape proved; owner confirm is the truth gate, quality is the triage signal

## Acting layer (draft claims, owner-confirm required)

- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 0, "images_with_alt_attr": 0, "alt_coverage_pct": null, "aria_labels": 0, "landmarks": 3} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 18, "images_with_alt_attr": 18, "alt_coverage_pct": 100.0, "aria_labels": 1, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **brand.headings**: {"level": "h1", "text": "A warm Albanian stay in historic Kruj\u00eb."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Privacy Policy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h2", "text": "12. Children's Privacy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "1. Data Controller"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "10. Data Security"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "11. Your Rights"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "12 unique rooms for an unforgettable stay."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "13. Third-Party Websites"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "14. Changes to This Privacy Policy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "15. Contact Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "2. Personal Information We Collect"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "3. How We Use Your Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "4. Legal Basis for Processing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "5. Booking Platforms"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "6. Website Usage Data"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "7. Cookies"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "8. Sharing of Personal Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "9. Data Retention"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "A love story, three decades in the making."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Activities at Villa Castriota"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Gourmet dining with Albanian soul."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Handmade sweets, elegant pastries, and unforgettable moments."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Kruj\u00eb \u2014 The City of Skanderbeg."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Plan your stay at Villa Castriota."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Reserve Your Stay"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Start your day with a homemade feast."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h3", "text": "12 Comfortable Rooms"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Airport Transfer"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Check-in & Check-out"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Customer Support"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Deluxe Triple Room with Castle View"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Double Room with Castle View"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Fine Patisserie"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Gourmet Restaurant"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Guided Tour of Kruj\u00eb"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Handmade Carpets"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "In Historic Kruj\u00eb"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Laundry Service"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Legal Obligations"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Nearby experiences"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Parking"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Reservation Management"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Romantic Room with Balcony"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Traditional Dancing Course"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Triple Room with Castle View"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.text_sample**: Back to Villa Castriota Last Updated: June 2026 Welcome to Villa Castriota. We are committed to protecting your privacy and ensuring that your personal data is handled in a safe and responsible manner. This Privacy Policy explains how we collect, use, store, and protect your personal information when you visit our website, contact us, or make a reservation with us. The data controller responsible for processing your personal data is: Villa Castriota Pazari Vjeter 14 1501 Krujë, Albania Email: villacastriota@gmail.com Website: www.villacastriota.com We may collect personal information that you  _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Villa Castriota Krujë, Albania Our Story Rooms Breakfast Restaurant Patisserie Activities Book Now Family boutique hotel with 12 rooms Welcome to Villa Castriota — a family-run hotel where elegant rooms, refined dining, and handmade patisserie come together in the heart of Krujë. Book Your Stay Discover Dining Why guests love us Intimate, calm, and personal — ideal for couples, families, and cultural travelers. A refined dining experience inspired by Albanian hospitality and seasonal ingredients. Delicate handmade desserts, pastries, and sweet creations prepared with care. Close to the castle, _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **documents.items**: {"url": "https://www.villacastriota.com/drinks-menu-villa-castriota.pdf", "title": "Drinks Menu", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://www.villacastriota.com/menu-villa-castriota.pdf", "title": "Food Menu", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.text_sample**: {"url": "https://www.villacastriota.com/drinks-menu-villa-castriota.pdf", "kind": "pdf", "method": "stdlib-flate-tj", "pages_hint": 3, "text": "13 MENU / MENUJA BEERS / BIRRAT Heineken 300ml 300,00 Lek Paulaner 500ml 350,00 Lek Peja 330ml 250,00 Lek Kor\u00e7a 330ml 250,00 Lek Tirana 500ml 350,00 Lek APERITIFS / APERITIV\u00cbT Crodino 200ml 250,00 Lek Bitterino 200ml 150,00 Lek Campari 0.5ml 250,00 Lek Campari Spritz 700,00 Lek Aperol Spritz 700,00 Lek Limoncello Spritz 700,00 Lek Martini Bianco 0.5ml 250,00 Lek Martini Rosso 0.5ml 250,00 Lek LONG DRINKS / PIJE T\u00cb GJATA Vodka Lemon 5 50,00 Lek Vodka Energy 60 0,00 Lek Gin Tonic 600,00 Lek Gin Lemon 600,00 Lek Bacardi Cola 600,00 Lek Whiskey Cola 600,00 Lek Campari Orange 600,00 Lek DIGESTIFS / DIGJESTIV\u00cb Ramazzotti 0.5ml 3 00,00 Lek Averna 0.5ml 3 00,00 Lek Fernet Branca 0.5ml 3 00,00 Lek Aperol 0.5ml 25 0,00 Lek \n 14 LIQUEURS / LIKERET Limoncello 0.5ml 250,00 Lek Sambuca Molinari 0.5ml 25"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: PDF text layer (stdlib-flate-tj))_
- **documents.text_sample**: {"url": "https://www.villacastriota.com/menu-villa-castriota.pdf", "kind": "pdf", "method": "stdlib-flate-tj", "pages_hint": 13, "text": "1. 07.05.2026 VILLA CASTRIOTA Pazari Vjeter 14, Kruje 1501 \n \n RESTAURANT MENU Villa Castriota - Kruja 1 Mixed Plates Mixed Plate 1 1200 Lek Fresh Tuna with Arugula & Cherry Tomatoes Seared tuna with arugula and cherry tomatoes, finished with olive oil and lemon Black Pepper Gnocchi with Cheese Potato gnocchi in a creamy black pepper cheese sauce Gratinated Scallops Oven - baked scallops with a golden herb crust M ixed Plate 2 1200 Lek Beef Tagliata with Arugula & Parmesan Sliced grilled beef served with arugula and Parmesan P enne Arrabbiata Penne pasta in a spicy tomato sauce Grilled Vegetables Seasonal vegetables grilled and lightly seasoned Bruschetta 1. Bruschetta with Tomatoes, Onion & Cheese - Grilled bread topped with fresh tomatoes, onion, and cheese 350 Lek Salads 2. Village Sala"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: PDF text layer (stdlib-flate-tj))_
- **doors.booking**: https://www.villacastriota.com#booking _(conf 0.55, inferred, visible rank 30, sources 1, evidence: link containing 'book')_
- **doors.booking**: https://www.booking.com/hotel/al/villa-castriota.de.html _(conf 0.45, inferred, visible rank 30, sources 1, evidence: external link containing 'book')_
- **doors.menu**: https://www.villacastriota.com/drinks-menu-villa-castriota.pdf _(conf 0.55, inferred, visible rank 30, sources 1, evidence: link containing 'menu')_
- **doors.menu**: https://www.villacastriota.com/menu-villa-castriota.pdf _(conf 0.55, inferred, visible rank 30, sources 1, evidence: link containing 'menu')_
- **doors.website**: https://www.villacastriota.com/ _(conf 0.9, draft, meta rank 20, sources 2, evidence: canonical/seed origin)_
- **identity.description**: A family-run boutique hotel with 12 elegant rooms, a gourmet restaurant, and fine patisserie in historic Krujë, Albania. Experience warm Albanian hospitality. _(conf 0.75, draft, meta rank 20, sources 2, evidence: meta description)_
- **identity.email**: villacastriota@gmail.com _(conf 0.7, draft, visible rank 30, sources 2, evidence: visible page text)_
- **identity.language**: en _(conf 0.9, draft, meta rank 20, sources 2, evidence: html lang)_
- **identity.og_description**: A family-run boutique hotel with 12 elegant rooms, a gourmet restaurant, and fine patisserie in historic Krujë, Albania. _(conf 0.85, draft, meta rank 20, sources 2, evidence: meta og:description)_
- **identity.og_title**: Villa Castriota | Boutique Hotel in Krujë, Albania _(conf 0.85, draft, meta rank 20, sources 2, evidence: meta og:title)_
- **identity.og_type**: website _(conf 0.8, draft, meta rank 20, sources 2, evidence: meta og:type)_
- **identity.title**: Villa Castriota | Boutique Hotel in Krujë, Albania _(conf 0.7, draft, meta rank 20, sources 2, evidence: <title>)_
- **personas.items**: {"persona": "couples"} _(conf 0.6, inferred, inferred rank 5, sources 1, evidence: love us Intimate, calm, and personal — ideal for couples, families, and cultural travelers. A refined)_
- **services.items**: {"service": "booking"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: 5. Booking Platforms)_
- **services.items**: {"service": "support"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: Customer Support)_
- **site.robots**: {"loaded": false, "sitemaps_declared": 0, "disallow_rules": 0, "allow_rules": 0} _(conf 0.9, draft, meta rank 20, sources 1, evidence: robots.txt rule counts (content not copied))_
- **site.sitemap**: {"docs": [], "urls_found": 0, "lastmod_earliest": null, "lastmod_latest": null} _(conf 0.9, draft, meta rank 20, sources 1, evidence: sitemap documents + lastmod range)_
- **taxonomy.category**: {"category": "travel/lodging", "basis": "weighted-evidence", "score": 44.5, "runner_up": {"category": "food/restaurant", "score": 34.8}, "margin": 0.219, "top_scores": [{"category": "travel/lodging", "score": 44.5}, {"category": "food/restaurant", "score": 34.8}, {"category": "health/clinic", "score": 28.0}], "needs_owner_confirm": true} _(conf 0.65, inferred, inferred rank 5, sources 1, evidence: Villa Castriota | Boutique Hotel in Krujë, Albania)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/breakfast-castle-view.jpg", "alt": "Homemade breakfast served on the balcony with view of Skanderbeg Castle at Villa Castriota"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/destination-sunset-view.jpg", "alt": "Sunset panorama from Villa Castriota terrace with castle and valley view"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/kruje-mountains.jpg", "alt": "Kruj\u00eb town with dramatic mountain backdrop"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/patisserie-1.jpg", "alt": "Lemon meringue tarts"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/patisserie-2.jpg", "alt": "Berry petit g\u00e2teaux"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/patisserie-3.jpg", "alt": "Fresh fruit tarts"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/patisserie-4.jpg", "alt": "Artisan creations"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/restaurant-exterior-evening.jpg", "alt": "Villa Castriota restaurant exterior at evening with outdoor terrace dining and string lights"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/restaurant-villa.jpg", "alt": "Villa Castriota restaurant with elegant table setting and view of the Old Bazaar"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/room-deluxe-triple.jpg", "alt": "Deluxe Triple Room with Castle View"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/room-double-castle-view.jpg", "alt": "Double Room with Castle View"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/room-romantic-balcony.jpg", "alt": "Romantic Room with Balcony"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/room-triple-castle-view.jpg", "alt": "Triple Room with Castle View"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/stemma-logo.jpg", "alt": "Villa Castriota coat of arms"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/story-balcony-tea.jpg", "alt": "Romantic balcony tea setting at Villa Castriota"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/story-castle-breakfast.jpg", "alt": "Breakfast with castle view"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/story-evening-balcony.jpg", "alt": "Evening atmosphere on the balcony"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.villacastriota.com/images/story-family-view.jpg", "alt": "Family enjoying the terrace view"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.logo_candidate**: https://www.villacastriota.com/images/stemma-logo.jpg _(conf 0.65, inferred, inferred rank 5, sources 1, evidence: img alt='Villa Castriota coat of arms')_
- **voice.tone**: {"tones": ["urgent/action", "warm/family"], "markers": {"warm/family": "A warm Albanian stay in historic Kruj\u00eb.", "urgent/action": "s Breakfast Restaurant Patisserie Activities Book Now Family boutique hotel with 12 rooms Welcome"}} _(conf 0.55, inferred, inferred rank 5, sources 1, evidence: A warm Albanian stay in historic Krujë.)_

## Primary picks (multi-value, owner confirms)

- **identity.email**: primary suggested `villacastriota@gmail.com` (single-value, 1 candidate(s): villacastriota@gmail.com score 39.0)

## Nulls (never invented)

- identity.name: null
- identity.phone: null
- identity.address: null
- identity.hours: null
- offers.items: null
- policies.allergen: null
- doors.ordering: null

## Conflicts

- none

## Owner questions

1. identity.name not found in public sources — owner to supply or confirm null.
2. identity.phone not found in public sources — owner to supply or confirm null.
3. identity.address not found in public sources — owner to supply or confirm null.
4. identity.hours not found in public sources — owner to supply or confirm null.
5. offers.items not found in public sources — owner to supply or confirm null.
6. policies.allergen not found in public sources — owner to supply or confirm null.
7. doors.ordering not found in public sources — owner to supply or confirm null.
8. Taxonomy 'travel/lodging' is a close call (runner-up {'category': 'food/restaurant', 'score': 34.8}) — owner confirm category.

## Appendix — provenance (never quoted by agents)

| field | source | fetched_at | extractor | kind/rank | confidence | status |
|---|---|---|---|---|---|---|
| accessibility.signals | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.text_sample | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:17.619741+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| documents.items | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.text_sample | https://www.villacastriota.com/drinks-menu-villa-castriota.pdf | 2026-12-29T05:03:17.624516+00:00 | first-scrape-enrichment/0.8.0 | visible/30 | 0.7 | draft |
| documents.text_sample | https://www.villacastriota.com/menu-villa-castriota.pdf | 2026-12-29T05:03:17.624516+00:00 | first-scrape-enrichment/0.8.0 | visible/30 | 0.7 | draft |
| doors.booking | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.55 | inferred |
| doors.booking | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.45 | inferred |
| doors.menu | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.55 | inferred |
| doors.menu | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.55 | inferred |
| doors.website | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.description | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.email | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.language | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.og_description | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_type | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.title | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| personas.items | https://www.villacastriota.com | 2026-12-29T05:03:26.429543+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.6 | inferred |
| services.items | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:26.429543+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| services.items | https://www.villacastriota.com/privacy-policy | 2026-12-29T05:03:26.429543+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| site.robots | https://www.villacastriota.com/robots.txt | 2026-12-29T05:03:17.624516+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| site.sitemap | https://www.villacastriota.com/sitemap.xml | 2026-12-29T05:03:17.624516+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| taxonomy.category | https://www.villacastriota.com | 2026-12-29T05:03:26.429543+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.65 | inferred |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.logo_candidate | https://www.villacastriota.com | 2026-12-29T05:03:16.504236+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| voice.tone | https://www.villacastriota.com | 2026-12-29T05:03:26.429543+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.55 | inferred |

## Crawl sources

- https://www.villacastriota.com (via seed, depth 0, 61 claims)
- https://www.villacastriota.com/privacy-policy (via internal-link, depth 1, 29 claims)

## Onboarding clock

- total: 13.571s
- gather: 13.551s
- semantic: 0.019s
- merge_fuse_coverage: 0.0s
