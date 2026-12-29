---
format: business-card/0.1
id: dna-www-knpremier-com
version: 1
status: draft
record_hash: sha256:ac0b2ba323d3c09f21fa40a9521002d11bb8e8847389696ec29e070a0ce345ad
previous_version: null
previous_hash: null
source_url: https://www.knpremier.com/
extracted_at: 2026-12-25T16:35:04.749754+00:00
extractor: dna-extractor/0.8.0
---

# CARD draft — untrusted until owner confirms

## Gather-before-card gate

- gate_passed: True
- pages_crawled: 11
- sitemap_urls_found: 0
- internal_links_discovered: 23
- raw_claims: 697 → merged_claims: 374 (deduped 327)
- coverage: 41.2% of expected CARD fields filled
- conflicts: 0 · critical_nulls: 8
- warning: page cap 12 reached with 11 URLs still queued — raise --max-pages to gather more
- warning: 8 critical fields null after full gather

## Coverage per CARD layer

| layer | filled | null | conflict | expected |
|---|---|---|---|---|
| identity | 4 | 5 | 0 | 9 |
| brand | 2 | 0 | 0 | 2 |
| voice | 1 | 0 | 0 | 1 |
| visual | 3 | 3 | 0 | 6 |
| sonic | 0 | 1 | 0 | 1 |
| offers | 0 | 2 | 0 | 2 |
| services | 1 | 0 | 0 | 1 |
| people | 0 | 1 | 0 | 1 |
| policies | 0 | 1 | 0 | 1 |
| competitors | 0 | 1 | 0 | 1 |
| personas | 0 | 1 | 0 | 1 |
| swot | 0 | 1 | 0 | 1 |
| proof | 0 | 1 | 0 | 1 |
| doors | 2 | 3 | 0 | 5 |
| taxonomy | 1 | 0 | 0 | 1 |

## CARD quality score

- score: 69.6/100 (grade C) — completeness 29.2 · evidence 81.2 · conflict 100.0 · freshness 100.0
- critical filled: 1/9 · core coverage: 41.2% · enrichment fields: 6/24
- taxonomy: {'category': 'real-estate/brokerage', 'basis': 'weighted-evidence', 'score': 111.7, 'runner_up': {'category': 'travel/lodging', 'score': 45.1}, 'margin': 0.596, 'top_scores': [{'category': 'real-estate/brokerage', 'score': 111.7}, {'category': 'travel/lodging', 'score': 45.1}, {'category': 'travel/tours', 'score': 17.5}], 'needs_owner_confirm': False} (conf 0.848)
- draft score = what the scrape proved; owner confirm is the truth gate, quality is the triage signal

## Acting layer (draft claims, owner-confirm required)

- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 12, "images_with_alt_attr": 12, "alt_coverage_pct": 100.0, "aria_labels": 3, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 12, "images_with_alt_attr": 12, "alt_coverage_pct": 100.0, "aria_labels": 5, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 12, "images_with_alt_attr": 12, "alt_coverage_pct": 100.0, "aria_labels": 2, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 15, "images_with_alt_attr": 15, "alt_coverage_pct": 100.0, "aria_labels": 2, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 2, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 6, "images_with_alt_attr": 6, "alt_coverage_pct": 100.0, "aria_labels": 8, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 7, "images_with_alt_attr": 7, "alt_coverage_pct": 100.0, "aria_labels": 2, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 73, "images_with_alt_attr": 73, "alt_coverage_pct": 100.0, "aria_labels": 14, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 9, "images_with_alt_attr": 9, "alt_coverage_pct": 100.0, "aria_labels": 2, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 3, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **brand.headings**: {"level": "h1", "text": "105 Verdi St, Davenport, FL 33896"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "4824 Shoshone St, Orlando, FL 32819"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "519 Hatteras Rd, Davenport, FL 33837"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "5335 N Orange Blossom Trail, Mount Dora, FL 32757"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "6165 Carrier Dr #1414, Orlando, FL 32819"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "8415 Indian Wells Ct, Orlando, FL 32819"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Brand New Construction"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "KN Premier Media"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "KN Premier Realty- Strive To Provide You With The Highest Level Of Service\u2026"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Orlando Luxury Homes"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Property Management"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h2", "text": "Free Seller's Net Sheet"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Let's Get Your House Rented With The Right Family"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Property Owner's Experience With KN Premier Realty"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "3D Tour \u2014 Walk Through The Condo"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "3D Tour \u2014 Walk Through The Home"} _(conf 0.65, draft, visible rank 30, sources 4, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "5.98 Acres Of Vacant Land On US-441 In Mount Dora"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "A 2023-Built 5-Bedroom Home In Astonia North With Solar Power"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "A Charming 3-Bedroom Davenport Home With An Open Floor Plan"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Arrange A Tour Of 105 Verdi St"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Arrange A Tour Of 4824 Shoshone St"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Arrange A Tour Of 519 Hatteras Rd"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Arrange A Tour Of 6165 Carrier Dr #1414"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Arrange A Tour Of 8415 Indian Wells Ct"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Arrange A Visit To 5335 N Orange Blossom Trail"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Communities We Know Best"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "FOR SALE"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Featured Rental Listings"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "How We Help You Buy Brand New"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Interested In One Of These Luxury Homes \u2014 Or Selling Yours?"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Leased Through KN Premier Realty"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Leased"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Listing Facts And Source"} _(conf 0.65, draft, visible rank 30, sources 6, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Meet Our Founder & Lead Realtor"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Meet Our Team"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "New Tenant Placement & Property Management Pricing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Now Leasing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Our Featured New-Construction Model Picks"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Proven Performance"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Ready To Showcase Your Home?"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Recently Leased"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Services Offered"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Signature Highlights"} _(conf 0.65, draft, visible rank 30, sources 6, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Sold In The Past 2 Years"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Comprehensive Media Package"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Setting Around Astonia North And Hatteras Road"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Setting Around Carrier Drive"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Setting Around Indian Wells Court"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Setting Around Tangelo Park And Shoshone Street"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Setting Around Verdi Street"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Thinking About A Brand-New Home In Greater Orlando?"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Trusted By Buyers & Sellers Across Florida"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Video Tour \u2014 Aerial And Interior Walkthrough"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Video Tour"} _(conf 0.65, draft, visible rank 30, sources 4, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Virtually Staged Rooms"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Why Owners Choose KN Premier Realty"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Your Home In The Spotlight"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h2>)_
- **brand.headings**: {"level": "h3", "text": "Arnold Palmer's Bay Hill Club & Lodge"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "The World's Most Famous Theme Parks \u2014 Right Here In Orlando"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Walt Disney World & Orlando's Theme Parks"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "3D Rendering Video Tour"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "5-Star Rated On Google"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "5.98 Acres"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "A Lakefront Tower On The Water"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Above-Ground Jacuzzi"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Aerial Drone Photos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Approx. 966 Ft Of US-441 Frontage"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Astonia North, Davenport"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Bay Hill"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Bedroom Four"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Bedroom Three"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Bedroom Two"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Bedroom"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Bilingual Chinese\u2013English Service"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Brand-New AC (Nov 2026)"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Builder & Community Selection"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Builder Contracts & Upgrades"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Built In 2023 & Well Maintained"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Captivating Video Tour"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Clear, Transparent Communication"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Clubhouse Estates, Dr. Phillips"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Community Pool, Clubhouse & Playgrounds"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Construction Progress Check-Ins"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Corner Lot At Terrell Rd"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Corner Lot With Spacious Fenced Backyard"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Cul-De-Sac Lot, ~0.26 Acre"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "D.R. Horton Cali"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Davenport & The ChampionsGate Area"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Dedicated Webpage For Your Property"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Divisible Into 5\u20136 Homesites"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Dr. Phillips \u00b7 Clubhouse Estates"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Dr. Phillips"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Energy Efficient With Solar Power"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Eric Lung"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Extended Driveway"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Flex Room"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Fully Chain-Link Fenced Backyard"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Fully Fenced Yard"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Fully Remodeled 4 Bed / 2 Bath Home"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Fully Remodeled In 2023"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Golf"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Guidance Through Closing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Honest, Reliable, Persistent, And Very Hard Working"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Horizon West"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "ICON Park"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Indoor & Outdoor Pools And Hot Tubs"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Interested in Joining Our Team?"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "International Drive (I-Drive)"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "International Drive"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Interstate 4 (I-4) & US-27 Access"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Interstate 4 (I-4) Access"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Jessica Huang"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Ken Personally Manages Every Client Transaction"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Kissimmee"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Kitchen & Living Room Combo"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Kitchen"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Lake Nona"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Lennar McCartney"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Living & Dining"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Living Room"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Lot & Floor-Plan Selection"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Mall At Millenia & Premium Outlets"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Marketing Flyer"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Massive Backyard"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Matterport 3D Tour"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Millenia Area & Its Malls"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Model-Home Tours"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "More Featured Picks Coming Soon"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "New Roof & Appliances (2025)"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "No HOA"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Off-Market Properties Available \u2014 With Or Without Tenants"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Open Floor Plan With Kitchenette"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Open Floor Plan, Bright Living Areas"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Orange County Convention Center"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Orlando International Airport (MCO)"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Owner Financing Available \u00b7 Fully Fenced"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Premium Media Package"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Premium Outlets & Shopping"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Primary Bedroom"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Primary Suite"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Professional Photography"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Pulte Garnet"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Quartz Countertops & Stainless Steel Appliances"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Recent Updates: Roof, Water Heater & AC"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Resort Style Swimming Pool & Playgrounds"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Resort-Style Community Amenities"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Restaurant Row On Sand Lake Road"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Right Across From Universal Epic Universe"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Ryan Du"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Sand Lake Road \"Restaurant Row\""} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Schools"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "SeaWorld Orlando"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Shopping & Dining"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Sold Furnished \u2014 Ready To Enjoy Or Rent"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Spacious Balcony, Amazing Water View"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Spacious Front and Back Lanai"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Spacious Kitchen/ Living Room Combo"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Spacious Primary Suite"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Storage Shed In The Backyard"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Tangelo Park Sec 03 \u00b7 No HOA"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "The Butler Chain Of Lakes"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "The Enclave At Orlando"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Theme Parks Within Easy Reach"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Tile Flooring"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Tina Cui"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Two-Car Garage & Driveway Parking"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Universal Epic Universe, Right Across"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Universal Orlando Resort"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Virtual Home Staging"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Walt Disney World"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Well & Electricity Already In"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Wentworth Wang"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "What Your Net Sheet Shows"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Why Choose Me As Your Agent?"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Windermere"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Winson Xie"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Xiaojing Xu (Serena)"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ORLANDO · FLORIDA We specialize in guiding property owners and investors with buying, selling, investing, and comprehensive property management. Our team is dedicated to providing clear, transparent communication at every step of your real estate journey, from the initial consultation all the way to a successful closing. Free Seller's Net Sheet Orlando Luxury Homes Brand New Construction Feature Property FOR SALE For Lease RENTALS Property Management FOR PROPERTY OWNERS KN Premier Me _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ORLANDO · FLORIDA KN Premier Realty offers full-service leasing and management for property owners: market analysis and advertising, tenant screening & placement, rent collection, maintenance coordination, and regular owner reporting. Own With Confidence & Peace Of Mind, Even From Out Of Town. Call (407) 668-8888 ← Back to Home Page PROPERTY MANAGEMENT AT WORK LEASED Lakeside At Toscana $8,500/mo 7613 Toscana Blvd, Orlando, FL 32819 5 bd / 4.5 ba 4,198 sq ft Built 2019 In October 202 _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 PREMIUM MEDIA PACKAGE Every home deserves a Premium Spotlight. KN Premier Media is KN Premier Realty's Comprehensive Media Package for our Feature Listings — professional photography, aerial drone photos, virtual staging, 3D tours, and video tours that make buyers fall in love at first glance. Call (407) 668-8888 ← Back to Home Page HOME SHOWCASE In today's market, buyers meet your home on a screen first. Our Comprehensive Media Package makes that first impression count: professional _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ORLANDO · FLORIDA From the lakefront estates of Dr. Phillips and Windermere to grand vacation residences minutes from the theme parks, Orlando's luxury homes pair resort-style living with some of Central Florida's most coveted addresses. KN Premier Realty guides luxury buyers, sellers, and investors with personal, start-to-finish service — private tours, bilingual Chinese–English support, and premium marketing that presents every home at its best. Call (407) 668-8888 ← Back to Home P _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ORLANDO · FLORIDA Everything brand new — a modern floor plan, brand-new systems under one roof, and finishes you choose yourself. New communities are rising across Greater Orlando, and KN Premier Realty walks with you through the whole journey: choosing a builder and community, touring model homes, selecting your lot and floor plan, signing the builder contract, following construction, and closing with confidence. Browse Our Featured Picks ↓ Call (407) 668-8888 ← Back to Home Page FE _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ← Back To Current Listings Open House · ORLANDO $289,000 Open House — Sat, Dec 19 · 11 AM–2 PM 4 Bd / 2 Ba 1,480 Sq Ft No HOA Fully Remodeled Built 1959 Video Tour → 3D Tour → Call (407) 668-8888 VIDEO TOUR Video tour of 4824 Shoshone St — play right here on the page. 3D TOUR Walk through the home in the Matterport 3D tour below — explore it space by space, from anywhere. Matterport 3D tour of 4824 Shoshone St — walk through it right here on the page, or expand it to full screen from _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ← Back To Current Listings NEW LISTING · DAVENPORT $348,000 Open House — Sat, Dec 19 · 3–5:30 PM 5 Bd / 2.5 Ba 2,430 Sq Ft 2-Car Garage Solar Power Built 2023 OVERVIEW VIDEO TOUR Watch the video tour of this home — from aerial views over Astonia to a walkthrough of the rooms inside. Video tour of 519 Hatteras Rd — play it right here on the page, or watch it on YouTube → 3D TOUR Walk through the home in the Matterport 3D tour below — explore it room by room, from anywhere. Matterport  _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ← Back To Current Listings NEW LISTING · MOUNT DORA $899,000 5.98 Acres Vacant Land US-441 Frontage · Approx. 966 Ft Terrell Rd Corner Well & Electric Connected VIDEO TOUR Video tour of 5335 N Orange Blossom Trail — play right here on the page. OVERVIEW 5335 N Orange Blossom Trail is a 5.98-acre vacant land parcel in Mount Dora, Orange County, with approximately 966 feet of frontage on US-441 (N Orange Blossom Trail) and a corner on Terrell Rd. The land is zoned A-1 (agricultural, si _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 ← Back To Current Listings NEW LISTING · DAVENPORT $375,000 3 Bd / 2 Ba 2,172 Sq Ft 2-Car Garage Corner Lot · Fenced Backyard Open Floor Plan OVERVIEW 105 Verdi St is a 3-bedroom, 2-bath single-family home of 2,172 sq ft, built in 2006, with an open floor plan, bright living areas and a spacious primary suite. The home sits on a corner lot with a spacious fenced backyard, and there is a two-car garage with driveway parking. Set in Davenport near I-4, shopping, dining, golf and Orland _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 PENDING ← Back To Current Listings PENDING · THE ENCLAVE AT ORLANDO $128,000 1 Bd / 1 Ba 425 Sq Ft Sold Furnished Lake-View Balcony Condo-Hotel VIDEO TOUR Video tour of 6165 Carrier Dr #1414 — lakefront condo living at The Enclave at Orlando, play right here on the page. 3D TOUR Walk through the condo in the Matterport 3D tour below — explore it space by space, from anywhere. Matterport 3D tour of 6165 Carrier Dr #1414 — walk through it right here on the page, or expand it to full sc _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: KN Premier Realty Lead Agent Team For Sale Rentals Sold Reviews KN Premier Media Contact EN 中文 ☎ (407) 668-8888 PENDING ← Back To Current Listings PENDING · DR. PHILLIPS $499,990 Open House: Sat, Dec 5, 12:00–3:30 PM & Sun, Dec 6, 12:00–2:00 PM VIDEO TOUR Video tour of 8415 Indian Wells Ct — play right here on the page. 3D TOUR Walk through the home in the Matterport 3D tour below — explore it room by room, from anywhere. Matterport 3D tour of 8415 Indian Wells Ct — walk through it right here on the page, or expand it to full screen from the player controls. HIGHLIGHTS The home sits at the end _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **doors.social**: https://www.facebook.com/share/1FDAKP27gS/ _(conf 0.8, draft, social rank 10, sources 11, evidence: link to facebook)_
- **doors.social**: https://www.instagram.com/kenzhangrealty _(conf 0.8, draft, social rank 10, sources 11, evidence: link to instagram)_
- **doors.social**: https://www.instagram.com/knpremierrealty _(conf 0.8, draft, social rank 10, sources 11, evidence: link to instagram)_
- **doors.social**: https://www.youtube.com/@Kenzhangrealty _(conf 0.8, draft, social rank 10, sources 11, evidence: link to youtube)_
- **doors.social**: https://www.youtube.com/watch _(conf 0.8, draft, social rank 10, sources 1, evidence: link to youtube)_
- **doors.social_profile**: {"platform": "instagram", "handle": "kenzhangrealty", "url": "https://www.instagram.com/kenzhangrealty"} _(conf 0.8, draft, social rank 10, sources 11, evidence: profile link metadata only (instagram not scraped))_
- **doors.social_profile**: {"platform": "instagram", "handle": "knpremierrealty", "url": "https://www.instagram.com/knpremierrealty"} _(conf 0.8, draft, social rank 10, sources 11, evidence: profile link metadata only (instagram not scraped))_
- **doors.social_profile**: {"platform": "youtube", "handle": "Kenzhangrealty", "url": "https://www.youtube.com/@Kenzhangrealty"} _(conf 0.8, draft, social rank 10, sources 11, evidence: profile link metadata only (youtube not scraped))_
- **doors.social_profile**: {"platform": "youtube", "handle": "watch", "url": "https://www.youtube.com/watch"} _(conf 0.8, draft, social rank 10, sources 1, evidence: profile link metadata only (youtube not scraped))_
- **doors.website**: https://www.knpremier.com/ _(conf 0.9, draft, meta rank 20, sources 11, evidence: canonical/seed origin)_
- **identity.description**: 105 Verdi St, Davenport, FL 33896 — a charming 3-bedroom, 2-bath single-family home, newly listed for sale by KN Premier Realty. 2,172 sq ft, built 2006, with an open floor plan, spacious primary suite, two-car garage, and a corner lot with a spacious fenced backyard, near I-4, ChampionsGate and Orlando attractions. Listed for sale at $375,000 — call (407) 668-8888 to tour. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: 4824 Shoshone St, Orlando, FL 32819 — a fully remodeled 4-bedroom, 2-bath single-story home in Tangelo Park Sec 03, listed for sale by KN Premier Realty. 1,480 sq ft, built in 1959 and fully remodeled, with no HOA, new AC and electrical wiring (2026), a new roof and appliances (2025), and a fully chain-link fenced backyard — right across from Universal Epic Universe. Listed for sale at $289,000 — call (407) 668-8888 to tour. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: 519 Hatteras Rd, Davenport, FL 33837 — a 5-bedroom, 2.5-bath single-family home in Astonia North, newly listed for sale by KN Premier Realty. 2,430 sq ft, built in 2023 and well maintained, with quartz countertops, stainless steel appliances, a spacious kitchen and living room combo, a massive backyard, solar power, and a resort-style community pool and playgrounds. Listed for sale at $348,000 — call (407) 668-8888 to tour. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: 5335 N Orange Blossom Trail, Mount Dora, FL 32757 — 5.98 acres of vacant land with approx. 966 ft of frontage on US-441 and a Terrell Rd corner, newly listed for sale by KN Premier Realty. Zoned A-1 (agricultural) with RS 1/1 Rural Settlement future land use — one home per acre, splittable into approx. 5–6 one-acre homesites. Listed for sale at $899,000 — call (407) 668-8888 for details. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: 6165 Carrier Dr #1414, Orlando, FL 32819 — a furnished 1-bedroom condo-hotel unit at The Enclave at Orlando, offered at $128,000. 1 bd / 1 ba, 425 sq ft with a spacious lake-view balcony, resort pools and hot tubs, minutes from International Drive and Universal Orlando. Presented by KN Premier Realty with bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: 8415 Indian Wells Ct, Orlando, FL 32819 — a fully remodeled Dr. Phillips home in Clubhouse Estates, offered at $499,990. 3 bd / 2 ba, 1,578 sq ft on a ~0.26-acre cul-de-sac lot with no HOA, fully remodeled in 2023 with a brand-new AC (Nov 2026). Open house Sat, Dec 5, 12:00–3:30 PM and Sun, Dec 6, 12:00–2:00 PM. Presented by KN Premier Realty with bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Brand New Construction — buy a brand-new home in the Greater Orlando Area with KN Premier Realty: builder and community selection, model-home tours, lot and floor-plan guidance, contract and upgrade help, construction check-ins, and guidance through closing. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: KN Premier Media — KN Premier Realty's comprehensive media package for feature listings: professional photography, aerial drone photos, virtual home staging, Matterport 3D tours, 3D rendering video tours, captivating video tours, and marketing flyers, promoted across MLS, Zillow, Realtor.com, social media, and our own channels. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: KN Premier Realty — Orlando real estate brokerage. Buying, selling, investing, new construction and luxury homes, with bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Orlando Luxury Homes — KN Premier Realty's luxury listings in Orlando, Dr. Phillips, Windermere and surrounding areas, $800,000 and up. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Property Management in Orlando, FL — KN Premier Realty's full-service leasing and management for property owners: pricing and listing, tenant screening, rent collection, maintenance coordination, and regular owner reporting. Bilingual Chinese–English service. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.language**: en _(conf 0.9, draft, meta rank 20, sources 11, evidence: html lang)_
- **identity.phone**: (407) 668-8888 _(conf 0.7, draft, visible rank 30, sources 11, evidence: visible page text)_
- **identity.phone**: 689-610-8909 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.phone**: 727-612-7308 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.phone**: 813-585-9080 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.title**: 105 Verdi St, Davenport — Charming 3-Bedroom Single-Family Home · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: 4824 Shoshone St, Orlando — Fully Remodeled 4-Bedroom Home In Tangelo Park · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: 519 Hatteras Rd, Davenport — 5-Bedroom Home In Astonia North · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: 5335 N Orange Blossom Trail, Mount Dora — 5.98-Acre Land Parcel On US-441 · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: 6165 Carrier Dr #1414, Orlando — Furnished Lake-View Condo At The Enclave · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: 8415 Indian Wells Ct, Orlando — Fully Remodeled Dr. Phillips Home · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Brand New Construction · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: KN Premier Media · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: KN Premier Realty · Orlando Real Estate _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Orlando Luxury Homes · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Property Management · KN Premier Realty _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **services.items**: {"service": "support"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: e — private tours, bilingual Chinese–English support, and premium marketing that presents every h)_
- **services.items**: {"service": "tours"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: Model-Home Tours)_
- **site.robots**: {"loaded": true, "sitemaps_declared": 0, "disallow_rules": 0, "allow_rules": 0, "crawl_delay": null} _(conf 0.9, draft, meta rank 20, sources 1, evidence: robots.txt rule counts (content not copied))_
- **site.sitemap**: {"docs": [], "urls_found": 0, "lastmod_earliest": null, "lastmod_latest": null} _(conf 0.9, draft, meta rank 20, sources 1, evidence: sitemap documents + lastmod range)_
- **taxonomy.category**: {"category": "real-estate/brokerage", "basis": "weighted-evidence", "score": 111.7, "runner_up": {"category": "travel/lodging", "score": 45.1}, "margin": 0.596, "top_scores": [{"category": "real-estate/brokerage", "score": 111.7}, {"category": "travel/lodging", "score": 45.1}, {"category": "travel/tours", "score": 17.5}], "needs_owner_confirm": false} _(conf 0.848, inferred, inferred rank 5, sources 1, evidence: ng 3-Bedroom Single-Family Home · KN Premier Realty)_
- **visual.favicon**: {"url": "https://www.knpremier.com/assets/logo.jpg", "rel": "icon", "sizes": null, "type": "image/jpeg"} _(conf 0.8, draft, meta rank 20, sources 11, evidence: link rel=icon sizes=None)_
- **visual.favicon**: {"url": "https://www.knpremier.com/assets/logo.jpg", "rel": "apple-touch-icon", "sizes": null, "type": null} _(conf 0.8, draft, meta rank 20, sources 11, evidence: link rel=apple-touch-icon sizes=None)_
- **visual.icon**: https://www.knpremier.com/assets/logo.jpg _(conf 0.8, draft, meta rank 20, sources 11, evidence: link rel=icon)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/alpine-butterfly-exterior.jpg", "alt": "7344 Alpine Butterfly Ln, Orlando, FL 32819 \u2014 two-story single-family home in Sand Lake Sound, Dr. Phillips"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cali-model.jpg", "alt": "3D rendered model home view used in a rendering video tour"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cali-model.jpg", "alt": "The Cali by D.R. Horton \u2014 single-story elevation with a 2-car garage"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cd-hl-aerial.jpg", "alt": "Aerial view of The Enclave at Orlando tower \u2014 balconies facing the lake, the outdoor pool beside the building"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cd-hl-balcony.jpg", "alt": "The lake view from the balcony of 6165 Carrier Dr #1414, across the water to the International Drive skyline"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cd-hl-furnished.jpg", "alt": "The furnished interior of 6165 Carrier Dr #1414 \u2014 bed, dining table, TV and built-in closet"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cd-hl-living.jpg", "alt": "The open-plan living space at 6165 Carrier Dr #1414 \u2014 kitchenette in the foreground, bed and sofa beyond, sliding doors to the lake-view balcony"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cd-hl-playground.jpg", "alt": "The playground at The Enclave at Orlando, with the condo tower behind it"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/cd-hl-pool.jpg", "alt": "The outdoor swimming pool at The Enclave at Orlando, with the condo tower and its balconies behind the pool deck"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-hl-backyard-v2.jpg", "alt": "The massive backyard at 519 Hatteras Rd seen from above \u2014 a deep fenced lawn with a trampoline behind the home"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-hl-built-v2.jpg", "alt": "519 Hatteras Rd seen from the street \u2014 the 2023-built two-story home with its two-car garage and landscaped front yard"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-hl-kitchen-v2.jpg", "alt": "The kitchen at 519 Hatteras Rd \u2014 quartz countertops, a large island and stainless steel appliances including the French-door refrigerator"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-hl-living-v2.jpg", "alt": "The open kitchen and living room combo at 519 Hatteras Rd \u2014 the island kitchen flowing into the tiled gathering room and sliding doors to the backyard"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-hl-pool-v2.jpg", "alt": "The resort-style swimming pool at Astonia in Davenport \u2014 lounge chairs on the paver sun deck, palm trees and the community clubhouse beside the pool"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-hl-solar-v2.jpg", "alt": "An aerial view over the street at Astonia North \u2014 large rooftop solar panel arrays on the homes, 519 Hatteras Rd among them"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-staged-bed2.jpg", "alt": "A second-floor bedroom at 519 Hatteras Rd, virtually staged with a bed dressed in sage green and a wooden nightstand"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-staged-bed3.jpg", "alt": "A second-floor bedroom at 519 Hatteras Rd, virtually staged with rust-toned bedding, abstract wall art and a nightstand"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-staged-bed4.jpg", "alt": "A second-floor bedroom at 519 Hatteras Rd, virtually staged with coastal blue bedding, a beach painting and twin nightstands"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-staged-kitchen.jpg", "alt": "The kitchen and living room combo at 519 Hatteras Rd, virtually staged with island stools, a dining set and a sofa facing the backyard sliders"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-staged-living.jpg", "alt": "The living room at 519 Hatteras Rd, virtually staged with a sofa, round coffee table and a media console, looking toward the dining area and kitchen"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hatteras-staged-primary.jpg", "alt": "The primary suite at 519 Hatteras Rd, virtually staged with a king bed, bench and twin nightstands"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/hero.jpg", "alt": "Modern Florida home with palm trees at dusk"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/home-luxury.jpg", "alt": "Luxury Florida home with palm trees"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/home-pool.jpg", "alt": "Florida home with a pool in the evening"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/home-showcase-phone-smaller.jpg", "alt": "KN Premier Realty Home Showcase flyer \u2014 Premium Media Package: dedicated showcase webpage, professional photography, virtual home staging, aerial drone photos, marketing flyer, Matterport 3D tour, 3D "} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-ac-unit-v2.jpg", "alt": "A brand-new outdoor AC condenser unit installed beside a home"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-dr-phillips-v2.jpg", "alt": "Aerial view of a Dr. Phillips lakefront neighborhood in Orlando \u2014 mature trees, red-tile roofs and a lakeside cul-de-sac"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-driveway.jpg", "alt": "The extended driveway at 8415 Indian Wells Ct with extra parking space beyond the 2-car garage"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-jacuzzi.jpg", "alt": "The above-ground Jacuzzi at 8415 Indian Wells Ct in the fully fenced backyard"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-kitchen-v2.jpg", "alt": "The remodeled kitchen at 8415 Indian Wells Ct \u2014 new cabinets, countertops and stainless appliances"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-lot-v2.jpg", "alt": "Aerial view of 8415 Indian Wells Ct at the end of the cul-de-sac on its large lot"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-nohoa-v2.jpg", "alt": "A single-family home on its own lot along an open residential street with individual mailboxes \u2014 no community gate and no HOA"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-tile.jpg", "alt": "The tile flooring in the main living area of 8415 Indian Wells Ct, running through the open living space"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/iw-hl-yard.jpg", "alt": "The fully fenced backyard of 8415 Indian Wells Ct seen from the screened lanai"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/ken-portrait-cutout.png", "alt": "Guanhua Zhang (Ken), founder and lead agent of KN Premier Realty"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/life-cruise.jpg", "alt": "A Disney cruise ship docked at Port Canaveral, Florida, with other cruise ships in the harbor"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/life-eola.jpg", "alt": "Downtown Orlando skyline at dusk reflected in Lake Eola"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/life-eola.jpg", "alt": "Downtown Orlando skyline over Lake Eola at dusk"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/life-eye.jpg", "alt": "The Orlando Eye observation wheel at ICON Park on International Drive lit up at night"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/life-golf.jpg", "alt": "Aerial view of the Bay Hill championship golf course in Orlando, with fairways, sand traps, and a lake"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-bay-point.jpg", "alt": "9117 Bay Point Dr, Orlando, FL 32819 \u2014 newly constructed waterfront luxury estate with lake views"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-carrier-dr-v2.jpg", "alt": "6165 Carrier Dr #1414, Orlando, FL 32819 \u2014 The Enclave at Orlando tower, pool and lake, aerial view"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-dharma.jpg", "alt": "2549 Dharma Cir, Kissimmee, FL"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-diamond-acres.jpg", "alt": "426 Diamond Acres Rd, Davenport, FL 33837"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-fallsgrove.jpg", "alt": "10210 Fallsgrove St, Orlando, FL 32836"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-greenbrier.jpg", "alt": "2455 Greenbrier Ct, Weston, FL 33327 \u2014 renovated two-story home in Hunters Pointe at Weston Hills Country Club"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-hatteras-v2.jpg", "alt": "519 Hatteras Rd, Davenport, FL 33837 \u2014 front exterior"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-hector.jpg", "alt": "4312 Hector Ct #4, Orlando, FL"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-indian-wells-v2.jpg", "alt": "8415 Indian Wells Ct, Orlando, FL 32819 \u2014 front exterior"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-lake-willis.jpg", "alt": "7420 Lake Willis Dr, Orlando, FL 32821"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-lake-willis-estate.jpg", "alt": "7240 Lake Willis Dr, Orlando, FL 32821 \u2014 newly built lakefront estate on Lake Willis"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-lana.jpg", "alt": "3711 Lana Ave, Davenport, FL 33897"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-lima.jpg", "alt": "1627 Lima Ave, Kissimmee, FL 34747"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-narrative.jpg", "alt": "4542 Narrative Ln, Kissimmee, FL 34746"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-oakbourne.jpg", "alt": "5244 Oakbourne Ave, Davenport, FL"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-orange-blossom-aerial.jpg", "alt": "5335 N Orange Blossom Trail, Mount Dora, FL 32757 \u2014 satellite view of the 5.98-acre parcel on US-441"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-orange-tree.jpg", "alt": "173 Orange Tree Dr, Atlantis, FL 33462"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-rio-grande-3002.jpg", "alt": "3002 Rio Grande Trl #3002, Kissimmee, FL"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-rio-grande-3226.jpg", "alt": "3226 Rio Grande Trl #3226, Kissimmee, FL 34741"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-rio-grande-3002.jpg", "alt": "3002 Rio Grande Trl, Kissimmee, FL"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-shoshone-v2.jpg", "alt": "4824 Shoshone St, Orlando, FL 32819 \u2014 front exterior"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-sweetwater.jpg", "alt": "201 S Sweetwater Cove Blvd, Longwood, FL 32779"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-turtle-marsh.jpg", "alt": "13524 Turtle Marsh Loop #634, Orlando, FL 32837"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-verdi.jpg", "alt": "105 Verdi St, Davenport, FL 33896 \u2014 front exterior"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/listing-westwood.jpg", "alt": "11424 Westwood Blvd, Orlando, FL 32821"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/logo-white.jpg", "alt": "KN Premier Realty logo"} _(conf 0.7, draft, visible rank 30, sources 11, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/logo.jpg", "alt": "KN Premier Realty logo"} _(conf 0.7, draft, visible rank 30, sources 10, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/mccartney-model-2car.jpg", "alt": "The McCartney at Waterlin, Saint Cloud \u2014 single-story elevation with a covered front porch, stone-accented columns, and a single wide 2-car garage door"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/media-aerial-drone.jpg", "alt": "Aerial drone photo over the rooftops of the Toscana home and its lakefront neighborhood, looking out across the lake"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/media-dedicated-webpage-showcase.jpg", "alt": "Laptop and smartphone displaying a dedicated property showcase webpage for a Mediterranean lakefront home, with photo gallery, virtual tour and full property details"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/media-marketing-flyer-desk.jpg", "alt": "Printed marketing flyers for a luxury lakefront home on a desk, in a navy and gold design with photos of the home's exterior, kitchen, living room, and bedroom"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/media-matterport-3d.jpg", "alt": "Matterport 3D Dollhouse Virtual Tour flyer \u2014 a 3D dollhouse view of a home that buyers can walk through room by room, with accurate room measurements"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/media-professional-photography.jpg", "alt": "Professional photograph of the straight-on front exterior of the Toscana home, with palm trees, balconies and a grey garage door"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/media-virtual-staging.jpg", "alt": "Virtually staged living room in the Toscana home, with curved white sofas, glass sliding doors and a view to the patio and pool"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/model-garnet-v2.jpg", "alt": "The Garnet by Pulte Homes \u2014 single-story elevation rendering with a shingle roof, light stucco facade, and a 2-car garage"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/orange-blossom-hl-acres-v2.jpg", "alt": "Drone aerial looking straight down at the full fenced 5.98-acre parcel at 5335 N Orange Blossom Trail, with US-441 below"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/orange-blossom-hl-frontage-v2.jpg", "alt": "Drone aerial of US-441 running along the long edge of the fenced parcel at 5335 N Orange Blossom Trail"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/orange-blossom-hl-corner-v2.jpg", "alt": "Drone aerial of the corner of 5335 N Orange Blossom Trail, with Terrell Rd running along the bottom of the parcel"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/orange-blossom-hl-utilities-v2.jpg", "alt": "The sunburst metal entrance gate at 5335 N Orange Blossom Trail, where the well and electricity are already in"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/orange-blossom-hl-homesites-v2.jpg", "alt": "Drone aerial of 5335 N Orange Blossom Trail with the new residential subdivision across US-441"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/orange-blossom-hl-fenced-v2.jpg", "alt": "The white rail fence at the corner of the fully fenced parcel at 5335 N Orange Blossom Trail"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/park-disney.jpg", "alt": "Cinderella Castle at Magic Kingdom, Walt Disney World, Orlando"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/park-epcot.jpg", "alt": "Spaceship Earth at EPCOT, Walt Disney World, Orlando"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/park-universal.jpg", "alt": "The Universal globe at Universal Studios Florida, Orlando"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/rent-aldridge.jpg", "alt": "519 Aldridge Ln, Davenport, FL 33897"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/rent-lake-destiny.jpg", "alt": "912 Lake Destiny Rd Unit D, Altamonte Springs, FL 32714"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/rent-ligonier.jpg", "alt": "7716 Ligonier Ct, Orlando, FL 32819"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/rent-mountain-lake-v2.jpg", "alt": "9751 Mountain Lake Dr, Orlando, FL 32832"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/rent-pallida-hickory.jpg", "alt": "9936 Pallida Hickory Way, Winter Garden, FL 34787"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/rent-verdi.jpg", "alt": "105 Verdi St, Davenport, FL 33896"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/ryan-portrait.jpg", "alt": "Ryan Du"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-hl-backyard-v2.jpg", "alt": "The wide fenced backyard at 4824 Shoshone St \u2014 the rear of the home, a mature oak tree, a storage shed and a broad grass lawn"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-hl-epic.jpg", "alt": "Aerial view over Tangelo Park from 4824 Shoshone St, looking toward the International Drive and Universal Orlando skyline"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-hl-kitchen-v2.jpg", "alt": "The renovated kitchen at 4824 Shoshone St \u2014 white cabinets, stainless steel appliances and a mosaic tile backsplash"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-hl-nohoa.jpg", "alt": "4824 Shoshone St seen from the driveway \u2014 the covered carport, red front door and the Tangelo Park street"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-hl-roof.jpg", "alt": "Aerial view over 4824 Shoshone St \u2014 the 2025 shingle roof, the carport and the fenced backyard"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-hl-shed-v2.jpg", "alt": "The light-blue storage shed in the backyard at 4824 Shoshone St, beneath a mature oak tree"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-user-staged-flex-v2.jpg", "alt": "The flex room at 4824 Shoshone St, virtually staged as a home office and workout space with a desk, exercise bike and dumbbell rack"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-user-staged-living-dining-v2.jpg", "alt": "The open-plan living, dining and kitchen space at 4824 Shoshone St, virtually staged with a blue sofa, a round wooden dining table and a white kitchen island"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-user-staged-primary-v2.jpg", "alt": "The primary bedroom at 4824 Shoshone St, virtually staged with a wood-frame bed, a rust-orange throw and a woven rug between two windows"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-user-staged-bed-blue-v2.jpg", "alt": "A bedroom at 4824 Shoshone St, virtually staged with a cream upholstered bed, blue throw and pillows, and a palm plant in a woven basket"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-user-staged-bed-green-v2.jpg", "alt": "A bedroom at 4824 Shoshone St, virtually staged with a rattan headboard, a sage-green quilt and palm artwork above the bed"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/shoshone-user-staged-kitchen-v2.jpg", "alt": "The kitchen at 4824 Shoshone St, virtually staged \u2014 white cabinets, a stainless French-door refrigerator, mosaic backsplash and a bowl of lemons on the island"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/svc-construction.jpg", "alt": "Brand-new Florida home under construction"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/tina-portrait.jpg", "alt": "Tina Cui"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/toscana-exterior.jpg", "alt": "7613 Toscana Blvd, Orlando, FL 32819 \u2014 three-story lakefront home in Lakeside at Toscana, Dr. Phillips"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/toscana-pool.jpg", "alt": "The pool terrace at 7613 Toscana Blvd, Orlando, FL, as featured in its video tour"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/verdi-hl-corner-aerial-v2.jpg", "alt": "Aerial view of 105 Verdi St from above \u2014 the recently updated shingle roof filling the frame, with the driveway, the curved corner lot and the fenced backyard around it"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/verdi-hl-garage.jpg", "alt": "The front of 105 Verdi St \u2014 the two-car garage, wide concrete driveway and covered porch"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/verdi-hl-living-v2.jpg", "alt": "The open-plan living room at 105 Verdi St \u2014 gray sofas, geometric accent wall and ceiling fan, with the dining area visible through the wide opening"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/verdi-hl-porch-chairs.jpg", "alt": "The covered front porch lanai of 105 Verdi St \u2014 white columns, a paver floor and red chairs by the front door"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/verdi-hl-porch-front.jpg", "alt": "The covered front porch of 105 Verdi St \u2014 white columns, a paver floor and the front door, looking out over the corner lot's greenery and the white fence beyond"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/verdi-hl-primary.jpg", "alt": "The primary suite at 105 Verdi St \u2014 a spacious carpeted bedroom with ceiling fan and the ensuite bathroom through the open doorway"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/winson-portrait.jpg", "alt": "Winson Xie"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.knpremier.com/assets/xiaojing-portrait.jpg", "alt": "Xiaojing Xu (Serena)"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.logo_candidate**: https://www.knpremier.com/assets/logo-white.jpg _(conf 0.65, inferred, inferred rank 5, sources 11, evidence: img alt='KN Premier Realty logo')_
- **visual.logo_candidate**: https://www.knpremier.com/assets/logo.jpg _(conf 0.65, inferred, inferred rank 5, sources 10, evidence: img alt='KN Premier Realty logo')_
- **visual.palette_candidate**: {"color": "#14100a", "occurrences": 6} _(conf 0.6, inferred, inferred rank 5, sources 4, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#14273c", "occurrences": 2} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#1c2430", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#1d3a57", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#4a5462", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#5a6572", "occurrences": 2} _(conf 0.6, inferred, inferred rank 5, sources 1, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#a02c22", "occurrences": 5} _(conf 0.6, inferred, inferred rank 5, sources 9, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#b08a3c", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 9, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#c9a45c", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#ddd6c8", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#f1eee7", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#f5f1e8", "occurrences": 2} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#faf9f6", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#fff", "occurrences": 36} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#ffffff", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 11, evidence: CSS hex color)_
- **voice.tone**: {"tones": ["premium", "trust/grounded"], "markers": {"premium": "Orlando Luxury Homes", "trust/grounded": "Trusted By Buyers & Sellers Across Florida"}} _(conf 0.55, inferred, inferred rank 5, sources 1, evidence: Orlando Luxury Homes)_

## Primary picks (multi-value, owner confirms)

- **identity.phone**: primary suggested `(407) 668-8888` (suggested-owner-confirms, 4 candidate(s): (407) 668-8888 score 48.0, 689-610-8909 score 38.0, 727-612-7308 score 38.0, 813-585-9080 score 38.0)

## Nulls (never invented)

- identity.name: null
- identity.email: null
- identity.address: null
- identity.hours: null
- offers.items: null
- policies.allergen: null
- doors.booking: null
- doors.ordering: null

## Conflicts

- none

## Owner questions

1. Multiple identity.phone values (all may be true) — confirm primary; suggested: (407) 668-8888 | alternates: 689-610-8909 | 727-612-7308 | 813-585-9080
2. identity.name not found in public sources — owner to supply or confirm null.
3. identity.email not found in public sources — owner to supply or confirm null.
4. identity.address not found in public sources — owner to supply or confirm null.
5. identity.hours not found in public sources — owner to supply or confirm null.
6. offers.items not found in public sources — owner to supply or confirm null.
7. policies.allergen not found in public sources — owner to supply or confirm null.
8. doors.booking not found in public sources — owner to supply or confirm null.
9. doors.ordering not found in public sources — owner to supply or confirm null.

## Appendix — provenance (never quoted by agents)

| field | source | fetched_at | extractor | kind/rank | confidence | status |
|---|---|---|---|---|---|---|
| accessibility.signals | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.text_sample | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| doors.social | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.website | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.description | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.language | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.phone | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.title | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| services.items | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:35:04.734781+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| services.items | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:35:04.734781+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| site.robots | https://www.knpremier.com/robots.txt | 2026-12-25T16:35:03.747332+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| site.sitemap | https://www.knpremier.com/sitemap.xml | 2026-12-25T16:35:03.747332+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| taxonomy.category | https://www.knpremier.com/verdi | 2026-12-25T16:35:04.734781+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.848 | inferred |
| visual.favicon | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/carrier-dr | 2026-12-25T16:35:01.950839+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/hatteras | 2026-12-25T16:34:56.763758+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/indian-wells | 2026-12-25T16:35:03.738596+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:34:50.585553+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/orange-blossom-land | 2026-12-25T16:34:58.458188+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/shoshone | 2026-12-25T16:34:54.858263+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/verdi | 2026-12-25T16:35:00.088798+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.logo_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://www.knpremier.com/property-management | 2026-12-25T16:34:46.938069+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/brand-new-construction | 2026-12-25T16:34:52.225010+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/kn-premier-media | 2026-12-25T16:34:48.829333+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.knpremier.com/ | 2026-12-25T16:34:44.805797+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| voice.tone | https://www.knpremier.com/orlando-luxury-home | 2026-12-25T16:35:04.734781+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.55 | inferred |

## Crawl sources

- https://www.knpremier.com/ (via seed, depth 0, 104 claims)
- https://www.knpremier.com/property-management (via internal-link, depth 1, 58 claims)
- https://www.knpremier.com/kn-premier-media (via internal-link, depth 1, 57 claims)
- https://www.knpremier.com/orlando-luxury-home (via internal-link, depth 1, 40 claims)
- https://www.knpremier.com/brand-new-construction (via internal-link, depth 1, 51 claims)
- https://www.knpremier.com/shoshone (via internal-link, depth 1, 71 claims)
- https://www.knpremier.com/hatteras (via internal-link, depth 1, 73 claims)
- https://www.knpremier.com/orange-blossom-land (via internal-link, depth 1, 52 claims)
- https://www.knpremier.com/verdi (via internal-link, depth 1, 59 claims)
- https://www.knpremier.com/carrier-dr (via internal-link, depth 1, 62 claims)
- https://www.knpremier.com/indian-wells (via internal-link, depth 1, 68 claims)

## Onboarding clock

- total: 23.798s
- gather: 23.735s
- semantic: 0.062s
- merge_fuse_coverage: 0.0s
