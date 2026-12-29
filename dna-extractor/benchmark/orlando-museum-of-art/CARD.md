---
format: business-card/0.1
id: dna-omart-org
version: 1
status: draft
record_hash: sha256:af5c67ebb16c88ddeef520d5bfbb40811bd718c8c10305ec56929cc5a4ea3096
previous_version: null
previous_hash: null
source_url: https://omart.org/visit/tickets/
extracted_at: 2026-12-25T16:34:40.917428+00:00
extractor: dna-extractor/0.8.0
---

# CARD draft — untrusted until owner confirms

## Gather-before-card gate

- gate_passed: True
- pages_crawled: 12
- sitemap_urls_found: 206
- internal_links_discovered: 222
- raw_claims: 654 → merged_claims: 254 (deduped 403)
- coverage: 61.8% of expected CARD fields filled
- conflicts: 0 · critical_nulls: 4
- warning: page cap 12 reached with 210 URLs still queued — raise --max-pages to gather more
- warning: 4 critical fields null after full gather

## Coverage per CARD layer

| layer | filled | null | conflict | expected |
|---|---|---|---|---|
| identity | 9 | 0 | 0 | 9 |
| brand | 2 | 0 | 0 | 2 |
| voice | 0 | 1 | 0 | 1 |
| visual | 5 | 1 | 0 | 6 |
| sonic | 0 | 1 | 0 | 1 |
| offers | 0 | 2 | 0 | 2 |
| services | 1 | 0 | 0 | 1 |
| people | 0 | 1 | 0 | 1 |
| policies | 0 | 1 | 0 | 1 |
| competitors | 0 | 1 | 0 | 1 |
| personas | 0 | 1 | 0 | 1 |
| swot | 1 | 0 | 0 | 1 |
| proof | 0 | 1 | 0 | 1 |
| doors | 2 | 3 | 0 | 5 |
| taxonomy | 1 | 0 | 0 | 1 |

## CARD quality score

- score: 80.9/100 (grade B) — completeness 59.3 · evidence 83.9 · conflict 100.0 · freshness 100.0
- critical filled: 5/9 · core coverage: 61.8% · enrichment fields: 12/24
- taxonomy: {'category': 'culture/museum', 'basis': 'schema', 'score': 268.7, 'runner_up': {'category': 'retail/store', 'score': 6.0}, 'margin': 0.978, 'top_scores': [{'category': 'culture/museum', 'score': 268.7}, {'category': 'retail/store', 'score': 6.0}, {'category': 'travel/tours', 'score': 3.5}], 'needs_owner_confirm': False} (conf 0.95)
- draft score = what the scrape proved; owner confirm is the truth gate, quality is the triage signal

## Acting layer (draft claims, owner-confirm required)

- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 22, "images_with_alt_attr": 21, "alt_coverage_pct": 95.5, "aria_labels": 5, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 25, "images_with_alt_attr": 24, "alt_coverage_pct": 96.0, "aria_labels": 4, "landmarks": 5} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 4, "images_with_alt_attr": 3, "alt_coverage_pct": 75.0, "aria_labels": 3, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 5, "images_with_alt_attr": 4, "alt_coverage_pct": 80.0, "aria_labels": 3, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 6, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 5, "images_with_alt_attr": 4, "alt_coverage_pct": 80.0, "aria_labels": 4, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 8, "images_with_alt_attr": 7, "alt_coverage_pct": 87.5, "aria_labels": 3, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 9, "images_with_alt_attr": 8, "alt_coverage_pct": 88.9, "aria_labels": 3, "landmarks": 4} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **brand.headings**: {"level": "h1", "text": "About the Area \u2013 Orlando, FL"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "About the Orlando Museum of Art (OMA)"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "BUILDING OPERATIONS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Contact Us"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "EDUCATION"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Explore the Orlando Museum of Art"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "GENERAL INFORMATION"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Leadership"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "MARKETING"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "MEMBERSHIP"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "MUSEUM STORE"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Orlando Museum of Art FAQ\u2019s"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Our Privacy Policy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Policies & Guidelines"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Press"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Sponsors & Donors"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "TODAY, YOUR DONATION HELPS BUILD THE ART OF COMMUNITY."} _(conf 0.65, draft, visible rank 30, sources 12, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Tickets"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h2", "text": "New Year's Eve Party at the Museum"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Accessibility and Amenities"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Art Night Out"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Art and Collections"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Art at OMA"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Call for Hispanic and Latin American Artists"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Community Involvement and Education"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Contact us"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Discounted Admission* Adults $10, Seniors $10"} _(conf 0.65, draft, visible rank 30, sources 12, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Discover Downtown Orlando"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Explore Loch Haven Park"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Fox 35: \u201cOrlando Museum of Art Offering Free Admission Today\u201d"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "How we use your personal information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Image Rights Reproduction Application"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Image, Logo, and Media Requests"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "In The Press"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Information we may collect from you"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Leadership and Staff"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Legal Basis forProcessing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Links to third-party websites"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Membership"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Museum Policies"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Navigating Downtown Orlando and Loch Haven Park"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "On View Now: Hello, Sophie!: The Artwork of SophieBlackall"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "On view now Floridiana: Material Culture from the Sunshine State"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Opportunities for Free Admission"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Opting out of collection of information by third party advertisers"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Orlando Museum of Art Partners with eSight by Gentex to Make Art More Accessible for Visitors with Vision Loss"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Orlando Weekly: Local artist Njeri Kinuthia takes the People\u2019s Choice award in Orlando Museum of Art\u2019s annual Prize exhibition"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Orlando Weekly: \u201cYanira Collado\u2019s Orlando Museum of Art installation speaks the visual language of the Afro-Caribbean diaspora\u201d"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Our History"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Our Mission"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Partnerships, Sponsorships, and Donations"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Planning Your Visit"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Sharing your personal information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Special Event Ticketing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Still Have Questions?"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Storing your personal information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Stroller Tours"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Art of Community - United Arts Collaborative Campaign"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Wild Path: Connecting the Florida We Don\u2019t See Photographs by Carlton Ward Jr."} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Ticket Pricing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Visit the Orlando Museum of Art"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Visiting the Museum"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Winter Art Camp: Storytelling Through Art!"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Your rights"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h3", "text": "Adult Programs"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Cathryn MattsonExecutive Director & CEO"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Contact Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Coralie Claeysen-GleyzonThe James Cottrell & Joseph Lovett Chief Curator"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Exhibitions"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Facility Rentals"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Family Programs"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Membership"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Project Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Requested Material/Object Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Youth Programs"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.text_sample**: Skip to content Donate Admission HOURS Tuesday – Friday:  10am – 4pm Saturday – Sunday: 12 – 4pm Mondays & Holidays: Closed Visit Plan Your Visit Tickets About the Area Tours Bloomberg Connects Events Event Calendar Access For All At Oma Museums on Us Festival Of Trees Art in Bloom Exhibitions + Collections Current Exhibitions Upcoming Exhibitions Past Exhibitions Permanent Collection Learn Adult Programs Family Programs Youth Programs Teachers Community Access Education Galleries All Programs Facility Rentals Weddings Private and Corporate Events Children’s Birthday Parties Shop Join & Give G _(conf 0.5, inferred, visible rank 30, sources 12, evidence: visible text sample)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2024/11/1_Reproduction_-_Fee_Schedule_2015.pdf", "title": "Download PDF Here >", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2024/11/3_AAMD_Fair_Use_Guidelines.pdf", "title": "Download PDF Here >", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2024/12/19.20_Orlando_Museum_of_Art_Inc_._-_Public_Inspection_Report_.pdf", "title": "FY 2019-2020 FORM 990", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2024/12/20.21_Orlando_Museum_of_Art_.pdf", "title": "FY 2020-2021 FORM 990", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2024/12/Public_Inspection_-_OMOAI_6.30.2021_Form_990_.pdf", "title": "FY 2021-2022 FORM 990", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2025/10/2023.2024-Form-990-to-website.pdf", "title": "FY 2023-2024 FORM 990", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2025/10/Public-disclosure-990.pdf", "title": "FY 2022-2023 FORM 990", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.items**: {"url": "https://omart.org/wp-content/uploads/2026/03/OMAI_6.30.25.-Financial-Statements.pdf", "title": "VIEW AUDIT INFORMATION \u00bb", "kind": "pdf"} _(conf 0.75, draft, visible rank 30, sources 1, evidence: same-site PDF link)_
- **documents.text_sample**: {"url": "https://omart.org/wp-content/uploads/2024/12/Public_Inspection_-_OMOAI_6.30.2021_Form_990_.pdf", "kind": "pdf", "method": "no-text-layer", "pages_hint": 0, "text": ""} _(conf 0.7, draft, visible rank 30, sources 1, evidence: PDF text layer (no-text-layer))_
- **documents.text_sample**: {"url": "https://omart.org/wp-content/uploads/2025/10/2023.2024-Form-990-to-website.pdf", "kind": "pdf", "method": "stdlib-flate-tj", "pages_hint": 43, "text": "\u0000A\u0000f\u0000c\u0000a\u0000i\n \u0000B\u0000c\u0000n\u0000_\u0000p\u0000r\u0000k\u0000c\u0000l\u0000r\u0000\u0003\u0000m\u0000d\u0000\u0003\u0000r\u0000f\u0000c\u0000\u0003\u0000R\u0000p\u0000c\u0000_\u0000q\u0000s\u0000p\u0000w\n \u0000A\u0000f\u0000c\u0000a\u0000i\u0000\u0003\u0000g\u0000d\n \u0000?\u0000b\u0000b\u0000p\u0000c\u0000q\u0000q\n \u0000E\u0000p\u0000m\u0000q\u0000q\u0000\u0003\u0000p\u0000c\u0000a\u0000c\u0000g\u0000n\u0000r\u0000q\u0000\u0003\u0000\"\n \u0000?\u0000k\u0000c\u0000l\u0000b\u0000c\u0000b\n \u0000?\u0000p\u0000c\u0000\u0003\u0000_\u0000j\u0000j\u0000\u0003\u0000q\u0000s\u0000`\u0000m\u0000p\u0000b\u0000g\u0000l\u0000_\u0000r\u0000c\u0000q\u0000\u0003\u0000g\u0000l\u0000a\u0000j\u0000s\u0000b\u0000c\u0000b\u0000=\u0000\u0003\n \u00001\u00001\u00000\u0000.\u0000.\u0000/\u0000\u0003\u0000\u0003\u0000/\u00000\u0000+\u00000\u0000/\u0000+\u00000\u00001\n \u0000M\u0000K\u0000@\u0000\u0003\u0000L\u0000m\u0000,\u0000\u0003\u0000/\u00003\u00002\u00003\u0000+\u0000.\u0000.\u00002\u00005\n \u0000@\u0000c\u0000e\u0000g\u0000l\u0000l\u0000g\u0000l\u0000e\u0000\u0003\u0000m\u0000d\u0000\u0003\u0000A\u0000s\u0000p\u0000p\u0000c\u0000l\u0000r\u0000\u0003\u0000W\u0000c\u0000_\u0000p\n \u0000N\u0000_\u0000g\u0000b\n \u0000S\u0000l\u0000b\u0000c\u0000p\u0000\u0003\u0000q\u0000c\u0000a\u0000r\u0000g\u0000m\u0000l\u0000\u0003\u00003\u0000.\u0000/\u0000&\u0000a\u0000'\u0000*\u0000\u0003\u00003\u00000\u00005\u0000*\u0000\u0003\u0000m\u0000p\u0000\u0003\u00002\u00007\u00002\u00005\u0000&\u0000_\u0000'\u0000&\u0000/\u0000'\u0000\u0003\u0000m\u0000d\u0000\u0003\u0000r\u0000f\u0000c\u0000\u0003\u0000G\u0000l\u0000r\u0000c\u0000p\u0000l\u0000_\u0000j\u0000\u0003\u0000P\u0000c\u0000t\u0000c\u0000l\u0000s\u0000c\u0000\u0003\u0000A\u0000m\u0000b\u0000c\u0000\u0003\u0000&\u0000c\u0000v\u0000a\u0000c\u0000n\u0000r\u0000\u0003\u0000n\u0000p\u0000g\u0000t\u0000_\u0000r\u0000c\u0000\u0003\u0000d\u0000m\u0000s\u0000l\u0000b\u0000_\u0000r\u0000g\u0000m\u0000l\u0000q\u0000'\n \u0000B\u0000m\u0000\u0003\u0000l\u0000m\u0000r\u0000\u0003\u0000c\u0000l\u0000r\u0000c\u0000p\u0000\u0003\u0000q\u0000m\u0000a\u0000g\u0000_\u0000j\u0000\u0003\u0000q\u0000c\u0000a\u0000s\u0000p\u0000g\u0000r\u0000w\u0000\u0003\u0000l\u0000s\u0000k\u0000`\u0000c\u0000p\u0000q\u0000\u0003\u0000m\u0000l\u0000\u0003\u0000r\u0000f\u0000g\u0000q\u0000\u0003\u0000d\u0000m\u0000p\u0000k\u0000\u0003\u0000_\u0000q\u0000\u0003\u0000g\u0000r\u0000\u0003\u0000k\u0000_\u0000w\u0000\u0003\u0000`\u0000c\u0000\u0003\u0000k\u0000_\u0000b\u0000c\u0000\u0003\u0000n\u0000s\u0000`\u0000j\u0000g\u0000a\u0000,\n \u0000M\u0000n\u0000c\u0000l\u0000\u0003\u0000r\u0000m\u0000\u0003\u0000N\u0000s\u0000`\u0000j\u0000g\u0000a\u0000\u0003\n \u0000G\u0000l\u0000q\u0000n\u0000c\u0000a\u0000r\u0000g\u0000m\u0000l\n \u0000E\u0000m\u0000\u0003\u0000r\u0000m\u0000\u0003\u0000u\u0000u\u0000u\u0000,\u0000g\u0000p\u0000q\u0000,\u0000e\u0000m\u0000t\u0000-\u0000D\u0000m\u0000p\u0000k\u00007\u00007\u0000."} _(conf 0.7, draft, visible rank 30, sources 1, evidence: PDF text layer (stdlib-flate-tj))_
- **documents.text_sample**: {"url": "https://omart.org/wp-content/uploads/2025/10/Public-disclosure-990.pdf", "kind": "pdf", "method": "no-text-layer", "pages_hint": 0, "text": ""} _(conf 0.7, draft, visible rank 30, sources 1, evidence: PDF text layer (no-text-layer))_
- **doors.social**: https://twitter.com/OrlandoMuseum _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.facebook.com/OrlandoMuseumofArt _(conf 0.92, draft, schema rank 40, sources 12, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.instagram.com/omartorlando/ _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.linkedin.com/company/orlando-museum-of-art _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD sameAs)_
- **doors.social**: https://instagram.com/OrlandoMuseumOfArt _(conf 0.8, draft, social rank 10, sources 12, evidence: link to instagram)_
- **doors.social**: https://twitter.com/omaorlando _(conf 0.8, draft, social rank 10, sources 12, evidence: link to x)_
- **doors.social_profile**: {"platform": "facebook", "handle": "OrlandoMuseumofArt", "url": "https://www.facebook.com/OrlandoMuseumofArt"} _(conf 0.8, draft, social rank 10, sources 12, evidence: profile link metadata only (facebook not scraped))_
- **doors.social_profile**: {"platform": "instagram", "handle": "OrlandoMuseumOfArt", "url": "https://instagram.com/OrlandoMuseumOfArt"} _(conf 0.8, draft, social rank 10, sources 12, evidence: profile link metadata only (instagram not scraped))_
- **doors.social_profile**: {"platform": "x", "handle": "omaorlando", "url": "https://twitter.com/omaorlando"} _(conf 0.8, draft, social rank 10, sources 12, evidence: profile link metadata only (x not scraped))_
- **doors.website**: https://omart.org/ _(conf 0.9, draft, meta rank 20, sources 12, evidence: canonical/seed origin)_
- **identity.address**: {"streetAddress": "2416 North Mills Avenue", "addressLocality": "Orlando", "addressRegion": "FL", "postalCode": "32803", "addressCountry": "US"} _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD address)_
- **identity.description**: The Orlando Museum of Art is a leading cultural institution in Florida, showcasing compelling exhibitions, public programs, and community outreach to inspire creativity and intellectual curiosity. _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD description)_
- **identity.description**: Access the Press Kit for Orlando Museum of Art. Find media resources, press releases, and key information about exhibitions and events. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Contact Orlando Museum of Art for visitor info, events, memberships, donations, or inquiries. Connect with us and experience the world of visual arts. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Explore the Orlando Museum of Art, where creativity and community come together. Discover world-class exhibits, programs, and visual arts in Florida. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Have questions about the Orlando Museum of Art? Check out our FAQs for info on exhibits, memberships, events, policies, and visitor tips. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Learn about Orlando Museum of Art’s Privacy Policy. See how we protect your data and ensure your experience is safe, secure, and confidential. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Learn more about the downtown Orlando area and Loch Haven Park, where the Orlando Museum of Art is located. Come visit us today. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Learn why the Orlando Museum of Art is a leading museum in Florida and one of the best museums in Orlando for visual art education and creative experiences. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Meet the staff at Orlando Museum of Art. Discover the passionate team dedicated to delivering inspiring art experiences and community engagement. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Need permission for art use? Apply for image rights and reproduction through the Orlando Museum of Art for publications, research, or media. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Plan your visit to Orlando Museum of Art. Purchase tickets online and experience inspiring exhibitions, programs, and events. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Review the Orlando Museum of Art’s policies and guidelines for visitors, art handling, and museum exhibits. Ensure a respectful, enjoyable experience. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: See the Orlando Museum of Art’s sponsors, whose generosity supports our mission of promoting creativity, education, and community engagement. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.email**: events@omart.org _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD contactPoint)_
- **identity.email**: info@omart.org _(conf 0.9, draft, schema rank 40, sources 12, evidence: JSON-LD contactPoint)_
- **identity.email**: membership@omart.org _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD contactPoint)_
- **identity.email**: press@omart.org _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD contactPoint)_
- **identity.email**: cmattson@omart.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: collections@omart.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: education@omart.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: marketing@omart.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: nfo@omart.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: oma@moburst.com _(conf 0.7, draft, visible rank 30, sources 2, evidence: visible page text)_
- **identity.email**: seichelberger@omart.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: sgoycochea@omart.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.hours**: [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "16:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "12:00", "closes": "16:00"}] _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD openingHours)_
- **identity.language**: en-US _(conf 0.9, draft, meta rank 20, sources 12, evidence: html lang)_
- **identity.locale**: en_US _(conf 0.8, draft, meta rank 20, sources 12, evidence: meta og:locale)_
- **identity.name**: Orlando Museum of Art _(conf 0.8, draft, meta rank 20, sources 12, evidence: meta og:site_name)_
- **identity.og_description**: Access the Press Kit for Orlando Museum of Art. Find media resources, press releases, and key information about exhibitions and events. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Contact Orlando Museum of Art for visitor info, events, memberships, donations, or inquiries. Connect with us and experience the world of visual arts. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Explore the Orlando Museum of Art, where creativity and community come together. Discover world-class exhibits, programs, and visual arts in Florida. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Have questions about the Orlando Museum of Art? Check out our FAQs for info on exhibits, memberships, events, policies, and visitor tips. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Learn about Orlando Museum of Art’s Privacy Policy. See how we protect your data and ensure your experience is safe, secure, and confidential. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Learn more about the downtown Orlando area and Loch Haven Park, where the Orlando Museum of Art is located. Come visit us today. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Learn why the Orlando Museum of Art is a leading museum in Florida and one of the best museums in Orlando for visual art education and creative experiences. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Meet the staff at Orlando Museum of Art. Discover the passionate team dedicated to delivering inspiring art experiences and community engagement. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Need permission for art use? Apply for image rights and reproduction through the Orlando Museum of Art for publications, research, or media. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Plan your visit to Orlando Museum of Art. Purchase tickets online and experience inspiring exhibitions, programs, and events. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Review the Orlando Museum of Art’s policies and guidelines for visitors, art handling, and museum exhibits. Ensure a respectful, enjoyable experience. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: See the Orlando Museum of Art’s sponsors, whose generosity supports our mission of promoting creativity, education, and community engagement. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_title**: About the Area - Orlando, FL - Orlando Museum of Art _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Contact Orlando Museum of Art | Contact Us _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Frequently Asked Questions (FAQs) at Orlando Museum of Art _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: History and About the Orlando Museum of Art (OMA) _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Image Rights and Reproduction Application - OMA _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Leadership Staff at The Orlando Museum of Art - OMA _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Orlando Museum of Art (OMA) - Orlando Art Museum _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Orlando Museum of Art Policies and Guidelines - OMA _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Orlando Museum of Art Privacy Policy - OMA _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Orlando Museum of Art Tickets and Pricing - OMA _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Our Sponsors and Donors at the Orland Museum of Art _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Press Kit for the Orlando Museum of Art (OMA) _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_type**: article _(conf 0.8, draft, meta rank 20, sources 11, evidence: meta og:type)_
- **identity.og_type**: website _(conf 0.8, draft, meta rank 20, sources 1, evidence: meta og:type)_
- **identity.phone**: +1-407-896-4231 _(conf 0.92, draft, schema rank 40, sources 12, evidence: JSON-LD telephone)_
- **identity.phone**: +1-407-896-4231 ext. 229 _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD contactPoint)_
- **identity.phone**: +1-407-896-4231 ext. 233 _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD contactPoint)_
- **identity.phone**: 1-800-272-8258 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.schema_type**: ContactPoint _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD @type)_
- **identity.schema_type**: GeoCoordinates _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: Museum _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: OpeningHoursSpecification _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD @type)_
- **identity.schema_type**: Organization _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: Person _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD @type)_
- **identity.schema_type**: PostalAddress _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: WebSite _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD @type)_
- **identity.title**: About the Area - Orlando, FL - Orlando Museum of Art _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Contact Orlando Museum of Art | Contact Us _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Frequently Asked Questions (FAQs) at Orlando Museum of Art _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: History and About the Orlando Museum of Art (OMA) _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Image Rights and Reproduction Application - OMA _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Leadership Staff at The Orlando Museum of Art - OMA _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Orlando Museum of Art (OMA) - Orlando Art Museum _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Orlando Museum of Art Policies and Guidelines - OMA _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Orlando Museum of Art Privacy Policy - OMA _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Orlando Museum of Art Tickets and Pricing - OMA _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Our Sponsors and Donors at the Orland Museum of Art _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Press Kit for the Orlando Museum of Art (OMA) _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **services.items**: {"service": "tours"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: Stroller Tours)_
- **site.robots**: {"loaded": true, "sitemaps_declared": 1, "disallow_rules": 2, "allow_rules": 1, "crawl_delay": null} _(conf 0.9, draft, meta rank 20, sources 1, evidence: robots.txt rule counts (content not copied))_
- **site.sitemap**: {"docs": ["https://omart.org/sitemap_index.xml", "https://omart.org/sitemap_index.xml", "https://omart.org/post-sitemap.xml", "https://omart.org/page-sitemap.xml", "https://omart.org/e-floating-buttons-sitemap.xml"], "urls_found": 206, "lastmod_earliest": "2024-09-12T17:30:29+00:00", "lastmod_latest": "2026-12-23T22:54:51+00:00"} _(conf 0.9, draft, meta rank 20, sources 1, evidence: sitemap documents + lastmod range)_
- **swot.items**: {"quadrant": "strength", "statement": "eum in Florida and one of the best museums in Orlando for visual art education and creative exp"} _(conf 0.55, inferred, inferred rank 5, sources 1, evidence: eum in Florida and one of the best museums in Orlando for visual art education and creative exp)_
- **taxonomy.category**: {"category": "culture/museum", "basis": "schema", "score": 268.7, "runner_up": {"category": "retail/store", "score": 6.0}, "margin": 0.978, "top_scores": [{"category": "culture/museum", "score": 268.7}, {"category": "retail/store", "score": 6.0}, {"category": "travel/tours", "score": 3.5}], "needs_owner_confirm": false} _(conf 0.95, inferred, inferred rank 5, sources 1, evidence: Museum)_
- **visual.favicon**: {"url": "https://omart.org/wp-content/uploads/2025/07/OMA_logo-150x150.jpg", "rel": "icon", "sizes": "32x32", "type": null} _(conf 0.8, draft, meta rank 20, sources 12, evidence: link rel=icon sizes=32x32)_
- **visual.favicon**: {"url": "https://omart.org/wp-content/uploads/2025/07/OMA_logo.jpg", "rel": "icon", "sizes": "192x192", "type": null} _(conf 0.8, draft, meta rank 20, sources 12, evidence: link rel=icon sizes=192x192)_
- **visual.favicon**: {"url": "https://omart.org/wp-content/uploads/2025/07/OMA_logo.jpg", "rel": "apple-touch-icon", "sizes": null, "type": null} _(conf 0.8, draft, meta rank 20, sources 12, evidence: link rel=apple-touch-icon sizes=None)_
- **visual.icon**: https://omart.org/wp-content/uploads/2025/07/OMA_logo-150x150.jpg _(conf 0.8, draft, meta rank 20, sources 12, evidence: link rel=icon)_
- **visual.icon**: https://omart.org/wp-content/uploads/2025/07/OMA_logo.jpg _(conf 0.8, draft, meta rank 20, sources 12, evidence: link rel=icon)_
- **visual.image_alt**: {"src": "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20300%20300'%3E%3C/svg%3E", "alt": "coralie claeysen-gleyzon"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20150%20150'%3E%3C/svg%3E", "alt": "Frame 13"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%2096%2096'%3E%3C/svg%3E", "alt": "Picture of OMA Staff"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20150%20150'%3E%3C/svg%3E", "alt": "Orlando Museum of Art Partners with eSight by Gentex to Make Art More Accessible for Visitors with Vision Loss"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20150%20150'%3E%3C/svg%3E", "alt": "Processed with VSCO with lv01 preset"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20150%20150'%3E%3C/svg%3E", "alt": "screenshot_2024-08-07_at_1.36.36_pm"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%20150%20150'%3E%3C/svg%3E", "alt": "screenshot_2024-08-07_at_1.31.28_pm"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/2025/01/cropped-CCG-portrait-c-Norma-Lopez-Molina-SIX-the-Agency-min-2-300x300.jpg", "alt": "coralie claeysen-gleyzon"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/2025/11/cropped-omart_logo_.footer-96x96.png", "alt": "Picture of OMA Staff"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/nick-cave-page-banner__hero-rdm4p1hrorte7qk3vmh6ac0x6mdajdxvjernxlnmao.jpg", "alt": "nick-cave-page-banner__hero"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/CLOSED_HOLIDAYS-ry90alrxr90b878n4hebd3mbfq7jqkw052uxebtqq0.jpeg", "alt": "CLOSED_HOLIDAYS"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/oma-nye-party-ry4znapq5qlih55753ghkn9qkud47f8n7auowmr3bc.jpg", "alt": "two people holding champagne at a new years eve party"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/slideshow_3-rwsj8ox2cg1h3vmew1x5bnluhwp3pt4nv29w9avclk.jpeg", "alt": "slideshow_3"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/Untitled-November-09-2026-at-14.16.40-5-1-rw9gmpnnecznohv7j2jo2ngp1ugzovgpsf956agr60.jpeg", "alt": "Untitled - November 09, 2026 at 14.16.40-5 (1)"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/0509_CTF018-12203-rthu8ce43imnphvpeej4b7bs371ljc91ffjf8rp1mw.jpg", "alt": "509 - Swamp Panther - LE2 Tier 1"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/SB-78_If-You-Come-to-Earth_Dear-Visitor-from-Outer-Space-rthudm9ig1ukuq7wlolravew311qq76thjbi6nviq0.jpg", "alt": "Dear Visitor from Outer Space"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/Artboard-1-5-rruka7yn9gxmzkatn49bqhyb5ridr0qx184i5imft4.jpeg", "alt": "floridiana retro picture of woman with parrot on shoulder"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/art-night-out-rticdn5w56y30qxdlandsug3h50ke2sxkyng151j0o.jpeg", "alt": "art night out"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/IMG_9930-rt7lgm905v5ssvm3bebrmsbog3epvzjduorjdlqweg.jpg", "alt": "IMG_9930"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/mills_side_exterior-01-2-rdm4uoiwozjbvid6y28l8wshhukkq0bwbbojldakyo.jpg", "alt": "mills_side_exterior-01-2"} _(conf 0.7, draft, visible rank 30, sources 2, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/exterior_13-rdm4uoiwozjbvid6y28l8wshhukkq0bwbbojldakyo.jpg", "alt": "exterior_13"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/exterior_-_angle_-_banner_-_hero-rdm4uoiwozjbvid6y28l8wshhukkq0bwbbojldakyo.jpg", "alt": "Processed with VSCO with lv01 preset"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/staff-page-banner-rdm4uyv4s5xhf7y69ophic6k135m2ogy0quvvev928.jpg", "alt": "staff-page-banner"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/selects-39-rdm4v97cvcbmyxj5lb6drrkmkbqnfclzq6185gfx5s.jpg", "alt": "selects-39"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/Frame-13-rdm4oq78tgg1q3x3zubnxn3f07b7zzayn6rbqvzgws.jpg", "alt": "Frame 13"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/Graphic-rdm4nkucgqvfj9l6pcg2vxj4v8z2laqrti1ymposik.jpg", "alt": "Orlando Museum of Art Partners with eSight by Gentex to Make Art More Accessible for Visitors with Vision Loss"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/exterior_-_angle_-_banner_-_hero-rdm4uoig3olf979t8eylq50ig1ywqyxrgni15z5pi4.jpg", "alt": "Processed with VSCO with lv01 preset"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/screenshot_2024-08-07_at_1.36.36_pm-rdm4uyuo6uzkswusk1fhzkekzajy3n2t62odg0qdlo.jpg", "alt": "screenshot_2024-08-07_at_1.36.36_pm"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/screenshot_2024-08-07_at_1.31.28_pm-rdm4v96wa1dqcmfrvnwe8zsnij4zgb7uvhupq2b1p8.jpg", "alt": "screenshot_2024-08-07_at_1.31.28_pm"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/oma_accessbilitiy1-rdm4svo1lf09s1m94hhhuftmyvnfvc9oogopdfuy0o.jpg", "alt": "oma_accessbilitiy1"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://omart.org/wp-content/uploads/elementor/thumbs/gbc_-_donate_hero-rdm4uoiwozjbvid6y28l8wshhukkq0bwbbojldakyo.jpg", "alt": "gbc_-_donate_hero"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.logo**: https://omart.org/wp-content/uploads/2025/01/oma_logo_2025.svg _(conf 0.92, draft, schema rank 40, sources 1, evidence: JSON-LD logo)_
- **visual.logo_candidate**: https://omart.org/wp-content/uploads/2024/12/2021-bsm_square-logo-jpg.webp _(conf 0.65, inferred, inferred rank 5, sources 1, evidence: img alt='')_
- **visual.logo_candidate**: https://omart.org/wp-content/uploads/2025/01/museums-for-all-logo-with-tagline_black-300x185-1-png.webp _(conf 0.65, inferred, inferred rank 5, sources 1, evidence: img alt='')_
- **visual.logo_candidate**: https://omart.org/wp-content/uploads/2025/01/oma_logo_2025.svg _(conf 0.65, inferred, inferred rank 5, sources 12, evidence: img alt='')_
- **visual.logo_candidate**: https://omart.org/wp-content/uploads/2025/11/cropped-omart_logo_.footer-96x96.png _(conf 0.65, inferred, inferred rank 5, sources 1, evidence: img alt='Picture of OMA Staff')_
- **visual.logo_candidate**: https://omart.org/wp-content/uploads/2025/11/omart_logo_.footer.png _(conf 0.65, inferred, inferred rank 5, sources 12, evidence: img alt='')_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/08/nick-cave-page-banner__hero.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/09/exterior_-_angle_-_banner_-_hero.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/09/exterior_13.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/09/gbc_-_donate_hero.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/09/img_9250.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/09/oma_accessbilitiy1.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/10/mills_side_exterior-01-2.jpg _(conf 0.85, draft, meta rank 20, sources 2, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/10/staff-page-banner.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://omart.org/wp-content/uploads/2024/11/selects-39.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.palette_candidate**: {"color": "#000", "occurrences": 26} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#141827", "occurrences": 10} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#1f2124", "occurrences": 4} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#333", "occurrences": 3} _(conf 0.6, inferred, inferred rank 5, sources 2, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#33373d", "occurrences": 5} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#334aff", "occurrences": 6} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#5d5d5d", "occurrences": 6} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#c02b0a", "occurrences": 6} _(conf 0.6, inferred, inferred rank 5, sources 1, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#c36", "occurrences": 4} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#d5d5d5", "occurrences": 6} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#ddd", "occurrences": 3} _(conf 0.6, inferred, inferred rank 5, sources 9, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#dfdfdf", "occurrences": 4} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#fff", "occurrences": 78} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#ffffff", "occurrences": 7} _(conf 0.6, inferred, inferred rank 5, sources 12, evidence: CSS hex color)_

## Primary picks (multi-value, owner confirms)

- **identity.address**: primary suggested `{'streetAddress': '2416 North Mills Avenue', 'addressLocality': 'Orlando', 'addressRegion': 'FL', 'postalCode': '32803', 'addressCountry': 'US'}` (single-value, 1 candidate(s): {'streetAddress': '2416 North Mills Avenue', 'addressLocality': 'Orlando', 'addressRegion': 'FL', 'postalCode': '32803', 'addressCountry': 'US'} score 51.2)
- **identity.email**: primary suggested `info@omart.org` (suggested-owner-confirms, 12 candidate(s): info@omart.org score 61.0, membership@omart.org score 51.0, events@omart.org score 50.0, press@omart.org score 50.0, oma@moburst.com score 39.0, cmattson@omart.org score 38.0, collections@omart.org score 38.0, education@omart.org score 38.0, marketing@omart.org score 38.0, nfo@omart.org score 38.0, seichelberger@omart.org score 38.0, sgoycochea@omart.org score 38.0)
- **identity.phone**: primary suggested `+1-407-896-4231` (suggested-owner-confirms, 4 candidate(s): +1-407-896-4231 score 61.2, +1-407-896-4231 ext. 229 score 50.0, +1-407-896-4231 ext. 233 score 50.0, 1-800-272-8258 score 38.0)

## Nulls (never invented)

- offers.items: null
- policies.allergen: null
- doors.booking: null
- doors.ordering: null

## Conflicts

- none

## Owner questions

1. Multiple identity.email values (all may be true) — confirm primary; suggested: info@omart.org | alternates: membership@omart.org | events@omart.org | press@omart.org | oma@moburst.com | cmattson@omart.org | collections@omart.org | education@omart.org | marketing@omart.org | nfo@omart.org | seichelberger@omart.org | sgoycochea@omart.org
2. Multiple identity.phone values (all may be true) — confirm primary; suggested: +1-407-896-4231 | alternates: +1-407-896-4231 ext. 229 | +1-407-896-4231 ext. 233 | 1-800-272-8258
3. offers.items not found in public sources — owner to supply or confirm null.
4. policies.allergen not found in public sources — owner to supply or confirm null.
5. doors.booking not found in public sources — owner to supply or confirm null.
6. doors.ordering not found in public sources — owner to supply or confirm null.

## Appendix — provenance (never quoted by agents)

| field | source | fetched_at | extractor | kind/rank | confidence | status |
|---|---|---|---|---|---|---|
| accessibility.signals | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| brand.headings | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/sponsors-donors/ | 2026-12-25T16:34:27.143439+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.text_sample | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| documents.items | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.items | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.75 | draft |
| documents.text_sample | https://omart.org/wp-content/uploads/2024/12/Public_Inspection_-_OMOAI_6.30.2021_Form_990_.pdf | 2026-12-25T16:34:33.764034+00:00 | first-scrape-enrichment/0.8.0 | visible/30 | 0.7 | draft |
| documents.text_sample | https://omart.org/wp-content/uploads/2025/10/2023.2024-Form-990-to-website.pdf | 2026-12-25T16:34:33.764034+00:00 | first-scrape-enrichment/0.8.0 | visible/30 | 0.7 | draft |
| documents.text_sample | https://omart.org/wp-content/uploads/2025/10/Public-disclosure-990.pdf | 2026-12-25T16:34:33.764034+00:00 | first-scrape-enrichment/0.8.0 | visible/30 | 0.7 | draft |
| doors.social | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.website | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.address | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.description | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.description | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://omart.org/about/sponsors-donors/ | 2026-12-25T16:34:27.143439+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.email | https://omart.org/about/sponsors-donors/ | 2026-12-25T16:34:27.143439+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.hours | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.language | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.locale | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.name | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.og_description | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://omart.org/about/sponsors-donors/ | 2026-12-25T16:34:27.143439+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/sponsors-donors/ | 2026-12-25T16:34:27.143439+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_type | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.og_type | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.phone | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.phone | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.phone | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.phone | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.schema_type | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.title | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/privacy_policy/ | 2026-12-25T16:34:23.254306+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/sponsors-donors/ | 2026-12-25T16:34:27.143439+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| services.items | https://omart.org/ | 2026-12-25T16:34:40.902779+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| site.robots | https://omart.org/robots.txt | 2026-12-25T16:34:33.764034+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| site.sitemap | https://omart.org/sitemap_index.xml | 2026-12-25T16:34:33.764034+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| swot.items | https://omart.org/about/ | 2026-12-25T16:34:40.902779+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.55 | inferred |
| taxonomy.category | https://omart.org/ | 2026-12-25T16:34:40.902779+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.95 | inferred |
| visual.favicon | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.image_alt | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.logo | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| visual.logo_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.og_image | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/about/ | 2026-12-25T16:34:25.642736+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/about/faqs/ | 2026-12-25T16:34:21.802206+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/about/policies_guidelines/ | 2026-12-25T16:34:33.747314+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/visit/about-orlando-fl/ | 2026-12-25T16:34:28.542525+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/about/contact_us/ | 2026-12-25T16:34:20.424042+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/about/staff/ | 2026-12-25T16:34:29.971937+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://omart.org/about/press/ | 2026-12-25T16:34:31.258649+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/ | 2026-12-25T16:34:19.155267+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/about/image_rights_reproduction_application/ | 2026-12-25T16:34:32.778551+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://omart.org/visit/tickets/ | 2026-12-25T16:34:18.099598+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |

## Crawl sources

- https://omart.org/visit/tickets/ (via seed, depth 0, 49 claims)
- https://omart.org/ (via sitemap, depth 1, 78 claims)
- https://omart.org/about/contact_us/ (via sitemap, depth 1, 68 claims)
- https://omart.org/about/faqs/ (via sitemap, depth 1, 52 claims)
- https://omart.org/about/privacy_policy/ (via sitemap, depth 1, 51 claims)
- https://omart.org/about/ (via sitemap, depth 1, 55 claims)
- https://omart.org/about/sponsors-donors/ (via sitemap, depth 1, 45 claims)
- https://omart.org/visit/about-orlando-fl/ (via sitemap, depth 1, 46 claims)
- https://omart.org/about/staff/ (via sitemap, depth 1, 49 claims)
- https://omart.org/about/press/ (via sitemap, depth 1, 64 claims)
- https://omart.org/about/image_rights_reproduction_application/ (via sitemap, depth 1, 46 claims)
- https://omart.org/about/policies_guidelines/ (via sitemap, depth 1, 46 claims)

## Onboarding clock

- total: 28.892s
- gather: 28.839s
- semantic: 0.053s
- merge_fuse_coverage: 0.001s
