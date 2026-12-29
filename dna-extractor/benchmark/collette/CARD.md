---
format: business-card/0.1
id: dna-www-gocollette-com
version: 1
status: draft
record_hash: sha256:efe883f259628d81fcc4c7c175161d424e5674a18a1691a5828bdaaa2378d904
previous_version: null
previous_hash: null
source_url: https://www.gocollette.com/en-us/travel-campaigns/small-group-explorations
extracted_at: 2026-12-25T16:36:20.096224+00:00
extractor: dna-extractor/0.8.0
---

# CARD draft — untrusted until owner confirms

## Gather-before-card gate

- gate_passed: True
- pages_crawled: 12
- sitemap_urls_found: 500
- internal_links_discovered: 642
- raw_claims: 897 → merged_claims: 329 (deduped 572)
- coverage: 61.8% of expected CARD fields filled
- conflicts: 2 · critical_nulls: 4
- warning: page cap 12 reached with 532 URLs still queued — raise --max-pages to gather more
- warning: 4 critical fields null after full gather
- warning: 2 conflicts need owner answers

## Coverage per CARD layer

| layer | filled | null | conflict | expected |
|---|---|---|---|---|
| identity | 8 | 1 | 1 | 9 |
| brand | 2 | 0 | 0 | 2 |
| voice | 1 | 0 | 0 | 1 |
| visual | 5 | 1 | 1 | 6 |
| sonic | 0 | 1 | 0 | 1 |
| offers | 0 | 2 | 0 | 2 |
| services | 1 | 0 | 0 | 1 |
| people | 0 | 1 | 0 | 1 |
| policies | 0 | 1 | 0 | 1 |
| competitors | 0 | 1 | 0 | 1 |
| personas | 0 | 1 | 0 | 1 |
| swot | 0 | 1 | 0 | 1 |
| proof | 0 | 1 | 0 | 1 |
| doors | 3 | 2 | 0 | 5 |
| taxonomy | 1 | 0 | 0 | 1 |

## CARD quality score

- score: 78.0/100 (grade B) — completeness 59.3 · evidence 83.0 · conflict 82.0 · freshness 100.0
- critical filled: 5/9 · core coverage: 61.8% · enrichment fields: 11/24
- taxonomy: {'category': 'travel/agency', 'basis': 'weighted-evidence', 'score': 56.7, 'runner_up': {'category': 'travel/tours', 'score': 49.9}, 'margin': 0.12, 'top_scores': [{'category': 'travel/agency', 'score': 56.7}, {'category': 'travel/tours', 'score': 49.9}, {'category': 'culture/museum', 'score': 6.0}], 'needs_owner_confirm': True} (conf 0.65)
- draft score = what the scrape proved; owner confirm is the truth gate, quality is the triage signal

## Acting layer (draft claims, owner-confirm required)

- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 48, "images_with_alt_attr": 32, "alt_coverage_pct": 66.7, "aria_labels": 15, "landmarks": 6} _(conf 0.8, draft, visible rank 30, sources 2, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 62, "images_with_alt_attr": 46, "alt_coverage_pct": 74.2, "aria_labels": 15, "landmarks": 6} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-us", "viewport": true, "images": 32, "images_with_alt_attr": 32, "alt_coverage_pct": 100.0, "aria_labels": 20, "landmarks": 5} _(conf 0.8, draft, visible rank 30, sources 3, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-us", "viewport": true, "images": 32, "images_with_alt_attr": 32, "alt_coverage_pct": 100.0, "aria_labels": 22, "landmarks": 5} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-us", "viewport": true, "images": 33, "images_with_alt_attr": 33, "alt_coverage_pct": 100.0, "aria_labels": 25, "landmarks": 5} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-us", "viewport": true, "images": 36, "images_with_alt_attr": 36, "alt_coverage_pct": 100.0, "aria_labels": 25, "landmarks": 5} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-us", "viewport": true, "images": 40, "images_with_alt_attr": 40, "alt_coverage_pct": 100.0, "aria_labels": 15, "landmarks": 2} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **brand.headings**: {"level": "h1", "text": "10 Surprising Facts About Richmond, Virginia"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "10 Things I Love About Jordan"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "About Collette"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "About Us"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Advisors can learn more about Collette\u2019s \u2018Travel Advisor Resource Guide\u2019 during Nov. 6 Virtual Event"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Collette\u2019s new National Parks Brochure is available for order now"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Travel Tuesday \u2013 Collette shares about the trend of solo traveling"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Travelers rave about Collettes Kingdoms of Southeast Asia"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h2", "text": "Categories"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Destination Inspiration"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Eat Drink Travel"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Get Your Free Printed Brochure Mailed Right to Your Door"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Get the Hottest Deals First!"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Helpful Links"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "IMPORTANT RESERVATION INFORMATION"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Privacy Policy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Terms and Conditions"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Global Collette Team"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Travel Planning"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Ways to Travel"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Why Collette"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h2>)_
- **brand.headings**: {"level": "h3", "text": "\"Black Wall Street of America\u201d"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "A city by any other name"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "A president and an architect"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "About Collette:"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Africa"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Airfare"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Antarctica"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Asia"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Australia"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Bob Colucci Executive Vice President & Chief Financial Officer"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "CANCELLATION CHARGES"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Changes to Our Privacy Policy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Christian Leibl-Cote Executive Vice President of Global Sales"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Controls and Choices:"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Cookies"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Culture and Cuisine"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Dan Sullivan Executive Chairman of Collette"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Data Security and Integrity"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "David Cook Senior Vice President, North American Sales"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Denise Sablone Executive Vice President Tour Development and Delivery"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Destination Highlights"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Europe"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Freedom of speech"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Here, there, everywhere a beer"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Holiday and Museum Closures"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Hollywood East?"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "How We Collect Your Information:"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "If these walls could talk (wait, they do!)"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "In the News"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Jaclyn Leibl-Cote President & Chief Executive Officer"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Jeff Roy Executive Vice President and Chief Revenue Officer"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Know Before You Go"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "LAND RATES"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Let the music play"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Let\u2019s do lunch"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Maps and Photos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Media Contact:"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Meet the Collette Leadership Team"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Melissa Lagesse Vice President Corporate Controller"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Middle East"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Motorcoach Washrooms"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Natural Wonder"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "New Tours"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "North America"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "PAYMENTS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Privacy Shield Principles, Data Transfers, Storage and Processing Globally"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Questions/Your Privacy Rights"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Quoth the raven"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "REVISION FEES"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Recourse, Enforcement and Liability"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Seat Rotation"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Sharing your Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "South America"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Stephanie Mirando Senior Vice President of Global Marketing"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "The Type of Information we collect:"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Travelers Needing Special Assistance"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Use of Your Information By Collette, Our Agents, Our Group Leaders, and our Travel Partners"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Victoria Matiouchina Chief Experience Officer"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "View All Destinations"} _(conf 0.65, draft, visible rank 30, sources 3, evidence: <h3>)_
- **brand.text_sample**: Email Signup Don’t miss these bucket-list-worthy experiences when you explore Jordan on a small group tour by Nicole Diebold August 18, 2022 3 minute read Home > Travel Blog > 10 Things I Love About Jordan Share with Friends Loading sharing options... When I was a little girl, the word “Jordan” made me think of basketball, sneakers, and even the New Kids on the Block (yes, I know). But growing up Collette, I also had this deeply ingrained love of travel, and it wasn’t long before the ever-trending destination became the only Jordan that really mattered to me. It has topped my list of places th _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Email Signup In the News Collette shares insights on the rise of solo travel on The Rhode Show Home > News > Travel Tuesday – Collette shares about the trend of solo traveling Share with Friends Loading sharing options... This morning, Denise Sablone, Executive Vice President of Tour Design and Delivery from Collette joined The Rhode Show to talk about one of the fastest growing trends in travel right now – Solo travel – with more people —especially women and travelers over 50 — embracing the freedom to explore the world on their own terms. Collette, headquartered in Rhode Island, is helping l _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Email Signup Press Releases The 19-day journey explores Thailand, Laos, Cambodia, and Vietnam Home > News > Travelers rave about Collettes Kingdoms of Southeast Asia Share with Friends Loading sharing options... Pawtucket, RI (July 10, 2024) – Collette’s “ Kingdoms of Southeast Asia ” small group Explorations tour inspires travelers as they explore an ancient and mysterious world of rural landscapes, bustling cities, and fascinating history in Southeast Asia. “We’ve seen incredible feedback from travelers on our ‘Kingdoms of Southeast Asia’ Explorations tour,” said Jaclyn Leibl-Cote, chief exe _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Email Signup Press Releases The brochure highlights tours to 14 National Parks across the United States Home > News > Collette’s new National Parks Brochure is available for order now Share with Friends Loading sharing options... Pawtucket, RI (April 11, 2024) – Travelers and advisors can order a copy of Collette’s new National Parks Brochure now. The booklet highlights experiences where travelers dive into the history, culture, and natural beauty of America’s backyard while on tour. Yellowstone National Park is featured on several Collette tours, including “America’s Cowboy Country,” “America _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Email Signup Press Releases The interactive event will be lead by Senior Account Manager Laura Scarpino Home > News > Advisors can learn more about Collette’s ‘Travel Advisor Resource Guide’ during Nov. 6 Virtual Event Share with Friends Loading sharing options... Pawtucket, RI (October 31, 2024) – Collette will host a virtual event for travel advisors on Nov. 6, 2024. Starting at 1 p.m. EST, the interactive session will feature a deep dive into the new “ Travel Advisor Resource Guide ,” which has no shortage of tools to help partners elevate their business. Senior Account Manager Laura Scarpi _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Email Signup To receive Collette's latest travel brochures, all you have to do is click on one of the images below and fill out the form—it's that easy (and free!) Before you know it, you'll be holding the whole world in your hands! Are you a Travel Advisor? Order Brochures for your travelers Log In Worldwide Guide Dive into our complete collection of worldwide travel experiences. Find seven continents in a single stunning book. Order Brochures View Download Small Group Explorations Designed just for small groups, these tours help travelers dive deeper. Access places that larger groups can’t r _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Email Signup We’ve got your Southern comfort right here! Dive into some facts about this fascinating city. by Anna Drake November 20, 2023 4 minute read Home > Travel Blog > 10 Surprising Facts About Richmond, Virginia Share with Friends Loading sharing options... Richmond is one of the highlights of our Historical Greenbrier tour , where you can take a guided walk though the famed Jackson Ward neighborhood or take a panoramic tour that explores the city’s place in American history. Whichever option you choose, you’ll be amazed by Richmond’s rich past and vibrant present. But why wait until yo _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: MENU US CA AU NZ 800.340.5158 or call your travel advisor Our Tours Back Our Tours New Tours Back New Tours Learn More Africa Asia Europe Middle East North America South America North America Back North America Learn More Canada Costa Rica United States Europe Back Europe Learn More Albania Austria Belgium Bosnia And Herzegovina Croatia Czech Republic Denmark Finland France Germany Greece Hungary Iceland Ireland Italy Malta Monaco Montenegro Netherlands Northern Ireland Norway Poland Portugal Scotland Slovakia Slovenia Spain Sweden Switzerland Turkiye United Kingdom Australia Back Australia Le _(conf 0.5, inferred, visible rank 30, sources 3, evidence: visible text sample)_
- **brand.text_sample**: �      �=iw�ȑ��+:pf��Tw�-et1ɾq�;o����� $,� �(Y����� �'3Y��,uuuUuU��_�������ށE��/_�� &��B���*���J���KZ�/H���ʪU[9�����CD�Y��
�Ӥ�Iy����\\�!����(�ʈ�jᓘ^ F$��{���B)ʧ�JK,r^(��X�%)#��/�sdkZ�(�
# �(���YN}�ħ
C;�86�P���vB�'%�h�mЁ�7l�1R�v��i�A�;��ĳ��)	@����(+��_�ͣ4�ʧ%N�=���8_S/#���@!=��2P��c��	����|��g:��ADuM3�@3t@��ĿP�����6k�4ԩ	-Br2�%��d� �"�BH����v�|��UǷ	�� ��ĳO�F���+�:N�S}eܞ���������ku4�#X-�2+���̋��$d��'Y���"��� �U� ��C��tUÚ�Y&����,�)M� ��0445ЍP������#�M���"���[�
����gc�hN� ���0��j�ȁ�Z�G�q���l��U[�uϤ;!2��#d���b��4  _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: �      �=ks�6���W`5�+{O���S�I,[��Ufw�������)�%�P$CR~���@R���#��ۭXcyD���F7@����{7�b�y-�A�������&�y����z������z�)�]��c��ף��?�IV��������C��k�߇��1�Y����5D�0�2]���)����bV�GWc�X\�+B����+d !A���l�����`Z�q�� < ���H��Nf@|�r�oYv�~Q�61,C�6ĞnQ����-��-C7��f��/J���3��2`�x�iƣ��#���Q�eaZ�@�o�.�,,��GQ���y��?�W�M��Y����}=0u@>��f�*�3���>r��D�bP���؂ `�S�]�Fo^_)JGPDX�5L0�x@�M!;�ښ����T�n2�!䆯[��/�n`��,�]�G,�s����4��J�E��د���"c� < � < �NY��sq7�6KqO�v/5�$�8��y>_�-�dضGln�i���X��"͝���-��l&_�4�ֿ`�"�-�ԙ�Q�}��j�5}��[�S߇Y�E�+Va�,+��]��/��\��!xϴO _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **doors.ordering**: https://www.gocollette.com/en-us/guided-travel/order-brochures _(conf 0.55, inferred, visible rank 30, sources 7, evidence: link containing 'order')_
- **doors.ordering**: https://www.gocollette.com/en/guided-travel/order-brochures _(conf 0.55, inferred, visible rank 30, sources 3, evidence: link containing 'order')_
- **doors.ordering**: https://www.gocollette.com/guided-travel/order-brochures _(conf 0.55, inferred, visible rank 30, sources 1, evidence: link containing 'order')_
- **doors.social**: https://twitter.com/ColletteTravel _(conf 0.92, draft, schema rank 40, sources 10, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.facebook.com/GoCollette _(conf 0.92, draft, schema rank 40, sources 10, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.instagram.com/gocollette/ _(conf 0.92, draft, schema rank 40, sources 10, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.linkedin.com/company/collette-vacations/ _(conf 0.92, draft, schema rank 40, sources 10, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.youtube.com/GoCollette _(conf 0.92, draft, schema rank 40, sources 10, evidence: JSON-LD sameAs)_
- **doors.social**: https://x.com/ColletteTravel _(conf 0.8, draft, social rank 10, sources 3, evidence: link to x)_
- **doors.social_profile**: {"platform": "facebook", "handle": "GoCollette", "url": "https://www.facebook.com/GoCollette"} _(conf 0.8, draft, social rank 10, sources 10, evidence: profile link metadata only (facebook not scraped))_
- **doors.social_profile**: {"platform": "instagram", "handle": "gocollette", "url": "https://www.instagram.com/gocollette/"} _(conf 0.8, draft, social rank 10, sources 10, evidence: profile link metadata only (instagram not scraped))_
- **doors.social_profile**: {"platform": "linkedin", "handle": "company", "url": "https://linkedin.com/company/collette-vacations/"} _(conf 0.8, draft, social rank 10, sources 7, evidence: profile link metadata only (linkedin not scraped))_
- **doors.social_profile**: {"platform": "linkedin", "handle": "company", "url": "https://www.linkedin.com/company/collette-vacations/"} _(conf 0.8, draft, social rank 10, sources 3, evidence: profile link metadata only (linkedin not scraped))_
- **doors.social_profile**: {"platform": "x", "handle": "ColletteTravel", "url": "https://www.twitter.com/ColletteTravel/"} _(conf 0.8, draft, social rank 10, sources 7, evidence: profile link metadata only (x not scraped))_
- **doors.social_profile**: {"platform": "x", "handle": "ColletteTravel", "url": "https://x.com/ColletteTravel"} _(conf 0.8, draft, social rank 10, sources 3, evidence: profile link metadata only (x not scraped))_
- **doors.social_profile**: {"platform": "youtube", "handle": "GoCollette", "url": "https://www.youtube.com/GoCollette"} _(conf 0.8, draft, social rank 10, sources 3, evidence: profile link metadata only (youtube not scraped))_
- **doors.social_profile**: {"platform": "youtube", "handle": "gocollette", "url": "https://youtube.com/gocollette/"} _(conf 0.8, draft, social rank 10, sources 7, evidence: profile link metadata only (youtube not scraped))_
- **doors.website**: https://www.gocollette.com/ _(conf 0.9, draft, meta rank 20, sources 12, evidence: canonical/seed origin)_
- **identity.address**: {"streetAddress": "180 Middle Street", "addressLocality": "Pawtucket", "postalCode": "02860", "addressCountry": "United States"} _(conf 0.92, draft, schema rank 40, sources 3, evidence: JSON-LD address)_
- **identity.description**: Discover new cultures and iconic destinations with Collette Tours. Book your adventure now and explore the world with us!  _(conf 0.9, draft, schema rank 40, sources 1, evidence: JSON-LD description)_
- **identity.description**: Collette is more than just a travel company. Collette's guided tours offer curated travel packages for unforgettable adventures. Find your perfect tour. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Collette spotlights the surge in solo travel on The Rhode Show, showcasing tours designed for independence, connection, and cultural immersion. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Discover 10 surprising facts about Richmond, Virginia—from its vibrant craft beer scene to its rich history and unique attractions. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Don’t miss these bucket-list-worthy experiences when you explore Jordan on a small group tour _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Explore new cultures and iconic must-sees on feature-rich tours with Collette. Book now for unforgettable travel experiences! _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: The 19-day journey explores Thailand, Laos, Cambodia, and Vietnam _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: The brochure highlights tours to 14 National Parks across the United States _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: The interactive event will be lead by Senior Account Manager Laura Scarpino _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.email**: casefiling@adr.org _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: consumerline@ftc.gov _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: information@ustoa.com _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: privacyinquiries@Collette.com _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: privacyinquiries@GoCollette.com _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.email**: slafrance@collette.com _(conf 0.7, draft, visible rank 30, sources 3, evidence: visible page text)_
- **identity.language**: en-us _(conf 0.9, draft, meta rank 20, sources 10, evidence: html lang)_
- **identity.language_alternates**: {"hreflang": "en", "url": "https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en", "url": "https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en", "url": "https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en", "url": "https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en", "url": "https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en", "url": "https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/news/collettes-new-national-parks-brochure-is-available-for-order-now"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/about-collette/privacy-policy"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/about-collette/our-team"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/about-collette/terms-and-conditions"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/travel-blog/10-surprising-facts-about-richmond-virginia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-au", "url": "https://www.gocollette.com/en-au/travel-blog/10-things-i-love-about-jordan"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/news/collettes-new-national-parks-brochure-is-available-for-order-now"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/about-collette/privacy-policy"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/about-collette/our-team"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/about-collette/terms-and-conditions"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/travel-blog/10-surprising-facts-about-richmond-virginia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-ca", "url": "https://www.gocollette.com/en-ca/travel-blog/10-things-i-love-about-jordan"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/news/collettes-new-national-parks-brochure-is-available-for-order-now"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/about-collette/privacy-policy"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/about-collette/our-team"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/about-collette/terms-and-conditions"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/travel-blog/10-surprising-facts-about-richmond-virginia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-nz", "url": "https://www.gocollette.com/en-nz/travel-blog/10-things-i-love-about-jordan"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en/about-collette/privacy-policy"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en/about-collette/our-team"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-us", "url": "https://www.gocollette.com/en/about-collette/terms-and-conditions"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/about-collette/privacy-policy"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/about-collette/our-team"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/about-collette/terms-and-conditions"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan"} _(conf 0.85, draft, meta rank 20, sources 1, evidence: link rel=alternate hreflang)_
- **identity.locale**: en-us _(conf 0.8, draft, meta rank 20, sources 6, evidence: meta og:locale)_
- **identity.name**: Collette _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD name)_
- **identity.name**: Collette - Privacy Policy _(conf 0.92, draft, schema rank 40, sources 1, evidence: JSON-LD name)_
- **identity.name**: Collette - Terms & Conditions _(conf 0.92, draft, schema rank 40, sources 1, evidence: JSON-LD name)_
- **identity.name**: The Collette Team _(conf 0.92, draft, schema rank 40, sources 1, evidence: JSON-LD name)_
- **identity.name**: GoCollette _(conf 0.8, draft, meta rank 20, sources 6, evidence: meta og:site_name)_
- **identity.og_description**: Collette spotlights the surge in solo travel on The Rhode Show, showcasing tours designed for independence, connection, and cultural immersion. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Discover 10 surprising facts about Richmond, Virginia—from its vibrant craft beer scene to its rich history and unique attractions. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Don’t miss these bucket-list-worthy experiences when you explore Jordan on a small group tour _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: The 19-day journey explores Thailand, Laos, Cambodia, and Vietnam _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: The brochure highlights tours to 14 National Parks across the United States _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: The interactive event will be lead by Senior Account Manager Laura Scarpino _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_title**: 10 Surprising Facts About Richmond, Virginia _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: 10 Things I Love About Jordan _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Advisors can learn more about Collette’s ‘Travel Advisor Resource Guide’ during Nov. 6 Virtual Event _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Collette’s new National Parks Brochure is available for order now _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Travel Tuesday – Collette shares about the trend of solo traveling _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Travelers rave about Collettes Kingdoms of Southeast Asia _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_type**: article _(conf 0.8, draft, meta rank 20, sources 6, evidence: meta og:type)_
- **identity.og_type**: website _(conf 0.8, draft, meta rank 20, sources 3, evidence: meta og:type)_
- **identity.phone**: +18003405158 _(conf 0.9, draft, schema rank 40, sources 10, evidence: JSON-LD contactPoint)_
- **identity.phone**: 1-800-611-3361 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.phone**: 1-800-832-4656 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.phone**: 1-855-212-3102 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.phone**: 401.426.3710 _(conf 0.7, draft, visible rank 30, sources 3, evidence: visible page text)_
- **identity.phone**: 800-927-4357 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.phone**: 855-821-8147 _(conf 0.7, draft, visible rank 30, sources 1, evidence: visible page text)_
- **identity.schema_type**: BlogPosting _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: ContactPoint _(conf 0.9, draft, schema rank 40, sources 3, evidence: JSON-LD @type)_
- **identity.schema_type**: ImageObject _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: Organization _(conf 0.9, draft, schema rank 40, sources 5, evidence: JSON-LD @type)_
- **identity.schema_type**: Person _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: PostalAddress _(conf 0.9, draft, schema rank 40, sources 3, evidence: JSON-LD @type)_
- **identity.schema_type**: SearchAction _(conf 0.9, draft, schema rank 40, sources 3, evidence: JSON-LD @type)_
- **identity.schema_type**: WebSite _(conf 0.9, draft, schema rank 40, sources 3, evidence: JSON-LD @type)_
- **identity.title**: 10 Surprising Facts About Richmond, Virginia _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: 10 Things I Love About Jordan _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Advisors can learn more about Collette’s ‘Travel Advisor Resource Guide’ during Nov. 6 Virtual Event _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Collette - Privacy Policy _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Collette - Terms & Conditions _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Collette: Vacations, Guided Tour Operator, Travel Packages _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Collette’s new National Parks Brochure is available for order now _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: The Collette Team _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Travel Tuesday – Collette shares about the trend of solo traveling _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Travelers rave about Collettes Kingdoms of Southeast Asia _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **services.items**: {"service": "delivery"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: xecutive Vice President Tour Development and Delivery)_
- **services.items**: {"service": "tours"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: New Tours)_
- **site.robots**: {"loaded": true, "sitemaps_declared": 1, "disallow_rules": 34, "allow_rules": 0, "crawl_delay": null} _(conf 0.9, draft, meta rank 20, sources 1, evidence: robots.txt rule counts (content not copied))_
- **site.sitemap**: {"docs": ["https://www.gocollette.com/sitemaps/sitemapindex.xml", "https://www.gocollette.com/sitemap.xml", "https://www.gocollette.com/en-us/sitemap.xml"], "urls_found": 500, "lastmod_earliest": "2018-01-15", "lastmod_latest": "2026-12-22T15:42:54+00:00"} _(conf 0.9, draft, meta rank 20, sources 1, evidence: sitemap documents + lastmod range)_
- **taxonomy.category**: {"category": "travel/agency", "basis": "weighted-evidence", "score": 56.7, "runner_up": {"category": "travel/tours", "score": 49.9}, "margin": 0.12, "top_scores": [{"category": "travel/agency", "score": 56.7}, {"category": "travel/tours", "score": 49.9}, {"category": "culture/museum", "score": 6.0}], "needs_owner_confirm": true} _(conf 0.65, inferred, inferred rank 5, sources 1, evidence: Advisors can learn more about Collette’s ‘Travel Advisor Resource Guide’ during Nov. 6 Virtual Event)_
- **visual.favicon**: {"url": "https://i.gocollette.com/icons/favs/apple-touch-icon.png", "rel": "apple-touch-icon", "sizes": null, "type": null} _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon sizes=None)_
- **visual.favicon**: {"url": "https://i.gocollette.com/icons/favs/apple-touch-icon-120x120.png", "rel": "apple-touch-icon", "sizes": "120x120", "type": null} _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon sizes=120x120)_
- **visual.favicon**: {"url": "https://i.gocollette.com/icons/favs/apple-touch-icon-precomposed.png", "rel": "apple-touch-icon-precomposed", "sizes": null, "type": null} _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon-precomposed sizes=None)_
- **visual.favicon**: {"url": "https://i.gocollette.com/icons/favs/apple-touch-icon-120x120-precomposed.png", "rel": "apple-touch-icon-precomposed", "sizes": "120x120", "type": null} _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon-precomposed sizes=120x120)_
- **visual.favicon**: {"url": "https://i.gocollette.com/icons/favs/collette-fav-icon-2022.png", "rel": "icon", "sizes": null, "type": "image/x-icon"} _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=icon sizes=None)_
- **visual.favicon**: {"url": "https://www.gocollette.com/favicon.ico", "rel": "icon", "sizes": "32x32", "type": "image/x-icon"} _(conf 0.8, draft, meta rank 20, sources 7, evidence: link rel=icon sizes=32x32)_
- **visual.icon**: https://i.gocollette.com/icons/favs/apple-touch-icon-120x120.png _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon)_
- **visual.icon**: https://i.gocollette.com/icons/favs/apple-touch-icon-120x120-precomposed.png _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon-precomposed)_
- **visual.icon**: https://i.gocollette.com/icons/favs/apple-touch-icon-precomposed.png _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon-precomposed)_
- **visual.icon**: https://i.gocollette.com/icons/favs/apple-touch-icon.png _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=apple-touch-icon)_
- **visual.icon**: https://i.gocollette.com/icons/favs/collette-fav-icon-2022.png _(conf 0.8, draft, meta rank 20, sources 3, evidence: link rel=icon)_
- **visual.icon**: https://www.gocollette.com/favicon.ico _(conf 0.8, draft, meta rank 20, sources 7, evidence: link rel=icon)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/collette-logo.svg", "alt": "Collette"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/footer/call.svg", "alt": "CallUs"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/footer/fb.svg", "alt": "Facebook"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/footer/instagram.svg", "alt": "Instagram"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/footer/linkedin.svg", "alt": "LinkedIn"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/footer/pinterest.svg", "alt": "Pinterest"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/footer/twitter.svg", "alt": "Twitter"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/footer/youtube.svg", "alt": "YouTube"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/new-tours-icon4.svg", "alt": "new tours icon4"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/noun-north-america-411977-(1).svg", "alt": "Monochrome globe icon symbolizing travel in North America"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/noun-europe-411974.svg", "alt": "Monochrome globe icon representing European travel"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/noun-africa-411972.svg", "alt": "Monochrome globe icon symbolizing travel in Africa"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/noun-south-america-411978-(1).svg", "alt": "Monochrome globe icon symbolizing travel in South America"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/noun-asia-411971.svg", "alt": "Monochrome globe icon representing travel in Asia"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/noun-antarctica-411969.svg", "alt": "Monochrome globe icon representing travel to Antarctica"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/noun-middle-east-411976-(1).svg", "alt": "Monochrome globe icon symbolizing travel in the Middle East"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/oceania.svg", "alt": "oceania"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/homepage/region-icons/pop_dots-x.svg", "alt": "pop dots x"} _(conf 0.7, draft, visible rank 30, sources 3, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/img/blog-and-news/author-bio-pics/anna-drake.jpg", "alt": "Anna Drake"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/img/blog-and-news/author-bio-pics/nicoled_v2.jpg", "alt": "Nicole Diebold"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://i.gocollette.com/renderings/objects/page-components/header/language-selector-flags/en.svg", "alt": "US-icon"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://images.ctfassets.net/69jewsgul74b/2CAvz1ZTLaUtCF5kniy9ji/5447ac550fb6e933cbf5a33f50a9ec7c/digicert.png", "alt": "DigiCert"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://images.ctfassets.net/69jewsgul74b/3xMB0z0rFtMnSc6G4zJa41/113d8cb16dfe305505f0f6756ac5865d/Collettefooter_logowhite.svg", "alt": "Logo"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://images.ctfassets.net/69jewsgul74b/4qeAdQjPvnmdYLRbqvvzm3/4f2a4c0cd575dbc7adb2250c13a24917/Collette-LOGO.svg", "alt": "Logo"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://images.ctfassets.net/69jewsgul74b/5JXPg2YutXXYIhhAVcEF92/2157687994f39b1b0de5010fd73ac27c/ustoa.jpg", "alt": "USTOA"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://images.ctfassets.net/69jewsgul74b/5RZrphWjwS075RXETBnJ4c/7790da5098b848052e34e7be8ee7889e/paymentcards.png", "alt": "Payment Cards"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://images.ctfassets.net/69jewsgul74b/UT41op0IrIZVCC3cAeZSw/4190edf84933b9a982f9d45c060bde11/BBB_130x50.png", "alt": "BBB"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/4shIJfmAFypbklujrCEbW6/91da9a0c26815e4af761024b76223a7e/new-tours-icon4.svg", "alt": "New Tours"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/1hrRKFWBAUFmYj0JgI1J8d/8bfd6e92412f1387423b71b5b04a9101/noun-north-america-411977-_1_.svg", "alt": "North America"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/385fFxgNe9VOBltxHk4H6M/148df7ec0379a330d7d0f1d0389813c8/noun-europe-411974.svg", "alt": "Europe"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/6VRekkcD6Fsd0Lk9pKyFX5/918052da44b478378a4e49c3ea1eec22/oceania.svg", "alt": "Australia"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/19S2ipQN8oCw7phAVC34B3/db7f52676a0e0c498fd78ae9f8e4f45f/noun-africa-411972.svg", "alt": "Africa"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/5Nn27a304FAOc6rQllIhz7/efdae002b763c7299923fa4547f08a7f/noun-south-america-411978-_1_.svg", "alt": "South America"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/407zin55O8luNmXnByCbgI/b238f431dc841724ce1ec8b1128ceafa/noun-asia-411971.svg", "alt": "Asia"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/f56A2EIXWLwLOgs1IXfeG/d836d67d1cfdc8f6472dc61997ae2a09/noun-antarctica-411969.svg", "alt": "Antarctica"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com//images.ctfassets.net/69jewsgul74b/76BZsNzFvyLI9bohcevesk/21dba49e2088afaca27ee9695f37b11b/pop_dots-x.svg", "alt": "View All Destinations"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fimages.ctfassets.net%2F69jewsgul74b%2F2xBTC5fdXsajnMxRyVZFSr%2Fd7eb6f95b319f0bf7ca92f753659adda%2Ffriends-mt-fuji.jpg&w=3840&q=75", "alt": "Friends at Mt. Fuji"} _(conf 0.7, draft, visible rank 30, sources 7, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fi.gocollette.com%2Fimg%2Fbrochures%2Fbrochures-large%2Fus%2F2027_2028-worldwide_us.jpg&w=3840&q=75", "alt": "Collette Worldwide Guide Brochure Cover"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fi.gocollette.com%2Fimg%2Fbrochures%2Fbrochures-large%2Fus%2F2027_2028-explorations_us.jpg&w=3840&q=75", "alt": "Cover of Collette Explorations Brochure"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fi.gocollette.com%2Fimg%2Fbrochures%2Fbrochures-large%2Fus%2F2026_2027_asia_us.png&w=3840&q=75", "alt": "Cover of Collette Asia Brochure"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fi.gocollette.com%2Fimg%2Fbrochures%2Fbrochures-large%2Fus%2F2026_2027_african-safari_us.png&w=3840&q=75", "alt": "Collette Africa Brochure Cover"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fi.gocollette.com%2Fimg%2Fbrochures%2Fbrochures-large%2Fus%2F2026_2027-the-united-states_us.png&w=3840&q=75", "alt": "UnitedStates-2026-2027"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fi.gocollette.com%2Fimg%2Fbrochures%2Fbrochures-large%2Fus%2F2026_2027-italy_us.png&w=3840&q=75", "alt": "Collette Italy Brochure Cover"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fi.gocollette.com%2Fimg%2Fbrochures%2Fbrochures-large%2Fus%2F2026_2027-uk-ireland_us.png&w=3840&q=75", "alt": "Collette UK & Ireland Brochure Cover"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fcollette.widen.net%2Fcontent%2Fgzuyhx6dk2%2Fpng%2F2026%2520Holiday%2520Gift%2520Guide_US_web.png%3Fcrop%3Dfalse%26position%3Dc%26u%3Dlyeq9n%26w%3D440%26h%3D585&w=3840&q=75", "alt": "Collette 2026 Holiday Gift Guide"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fimages.ctfassets.net%2F69jewsgul74b%2F1xpqNcKdJsHwPaOJwGhIX8%2Ff6902f57a3ad5be50d72fb989d98d1a4%2Fgreenbrierminilaunch_blog-food.jpg&w=3840&q=85", "alt": "GreenbrierMiniLaunch Blog Food"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fimages.ctfassets.net%2F69jewsgul74b%2F7jDOUQ5yfWLyhlZfuRreRS%2Fe1400babe97697d7cba0f50c5d8fe554%2Fgreenbrierminilaunch_blog-beer.jpg&w=3840&q=85", "alt": "GreenbrierMiniLaunch Blog Beer"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.image_alt**: {"src": "https://www.gocollette.com/_next/image?url=https%3A%2F%2Fimages.ctfassets.net%2F69jewsgul74b%2F6NCAZRAeLyWLOT86wqQt8V%2Fe549e4dba22bfb1e8ffbc4be700ae42f%2Fgreenbrierminilaunch_blog-the-virginia-state-capitol.jpg&w=3840&q=85", "alt": "GreenbrierMiniLaunch Blog The Virginia State Capitol"} _(conf 0.7, draft, visible rank 30, sources 1, evidence: img alt attribute)_
- **visual.logo**: https://i.gocollette.com/homepage/collette-logo.svg _(conf 0.92, draft, schema rank 40, sources 3, evidence: JSON-LD logo)_
- **visual.logo**: https://www.gocollette.com/en-us/images/collette-logo.svg _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD logo)_
- **visual.logo_candidate**: https://api.feefo.com/api/logo?template=jtstars.png&nocache=true&since=all&merchantidentifier=collette-group&vendorref=567 _(conf 0.65, inferred, inferred rank 5, sources 3, evidence: img alt='')_
- **visual.logo_candidate**: https://i.gocollette.com/homepage/collette-logo.svg _(conf 0.65, inferred, inferred rank 5, sources 3, evidence: img alt='Collette')_
- **visual.logo_candidate**: https://images.ctfassets.net/69jewsgul74b/3xMB0z0rFtMnSc6G4zJa41/113d8cb16dfe305505f0f6756ac5865d/Collettefooter_logowhite.svg _(conf 0.65, inferred, inferred rank 5, sources 7, evidence: img alt='Logo')_
- **visual.logo_candidate**: https://images.ctfassets.net/69jewsgul74b/4qeAdQjPvnmdYLRbqvvzm3/4f2a4c0cd575dbc7adb2250c13a24917/Collette-LOGO.svg _(conf 0.65, inferred, inferred rank 5, sources 7, evidence: img alt='Logo')_
- **visual.og_image**: https://i.gocollette.com/img/logos/collette-logo-22_400x400.jpg _(conf 0.85, draft, meta rank 20, sources 3, evidence: meta og:image)_
- **visual.og_image**: https://images.ctfassets.net/69jewsgul74b/1XxufZsf52LWsjerES9pAU/f90960db23a3027c807704f503fdc7f1/jordan-coop_blog.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://images.ctfassets.net/69jewsgul74b/41CkhQjemh9SCxsqUtbWPX/1750490ce0e3b70ef62552b2c84280a7/untitled-asset _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://images.ctfassets.net/69jewsgul74b/52L7O2eDoOe3DtRQ4gT8QX/1ef4b431b1eb9c4063811f6d0aa9d906/untitled-asset _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://images.ctfassets.net/69jewsgul74b/7Gfbwg4UWzCtVomkQfgw8v/e3d98f8ff4f60434a68b5f0c1c1fb827/peru-2739451.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://images.ctfassets.net/69jewsgul74b/PbqUhlfSFQGT0P79Lt3yg/4829e44bc9472dc6fe08ea6f25d7bc50/untitled-asset _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.og_image**: https://images.ctfassets.net/69jewsgul74b/jE1dxf2DJLKmDLQGUilbt/3444196336ab978e33bf2e5f7947ea16/greenbrierminilaunch_blog-img-1.jpg _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:image)_
- **visual.palette_candidate**: {"color": "#000", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#003764", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 2, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#013b4a", "occurrences": 11} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#132f3b", "occurrences": 9} _(conf 0.6, inferred, inferred rank 5, sources 10, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#216437", "occurrences": 4} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#2e844b", "occurrences": 6} _(conf 0.6, inferred, inferred rank 5, sources 10, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#388071", "occurrences": 20} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#4c4c4c", "occurrences": 3} _(conf 0.6, inferred, inferred rank 5, sources 6, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#707070", "occurrences": 147} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#82b593", "occurrences": 3} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#999999", "occurrences": 5} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#abceb7", "occurrences": 3} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#bb3237", "occurrences": 4} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#d0d5d8", "occurrences": 3} _(conf 0.6, inferred, inferred rank 5, sources 1, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#dff3f8", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#e2f2f7", "occurrences": 4} _(conf 0.6, inferred, inferred rank 5, sources 8, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#e6e6e6", "occurrences": 3} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#f2f2f2", "occurrences": 2} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#f5f5f5", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 3, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#ff0000", "occurrences": 1} _(conf 0.6, inferred, inferred rank 5, sources 1, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#ffc844", "occurrences": 4} _(conf 0.6, inferred, inferred rank 5, sources 7, evidence: CSS hex color)_
- **visual.palette_candidate**: {"color": "#fff", "occurrences": 12} _(conf 0.6, inferred, inferred rank 5, sources 10, evidence: CSS hex color)_
- **voice.tone**: {"tones": ["premium", "urgent/action"], "markers": {"premium": "ravel company. Collette's guided tours offer curated travel packages for unforgettable adventures", "urgent/action": "new National Parks Brochure is available for order now"}} _(conf 0.55, inferred, inferred rank 5, sources 1, evidence: ravel company. Collette's guided tours offer curated travel packages for unforgettable adventures)_

## Primary picks (multi-value, owner confirms)

- **identity.address**: primary suggested `{'streetAddress': '180 Middle Street', 'addressLocality': 'Pawtucket', 'postalCode': '02860', 'addressCountry': 'United States'}` (single-value, 1 candidate(s): {'streetAddress': '180 Middle Street', 'addressLocality': 'Pawtucket', 'postalCode': '02860', 'addressCountry': 'United States'} score 52.2)
- **identity.email**: primary suggested `slafrance@collette.com` (suggested-owner-confirms, 6 candidate(s): slafrance@collette.com score 40.0, casefiling@adr.org score 38.0, consumerline@ftc.gov score 38.0, information@ustoa.com score 38.0, privacyinquiries@Collette.com score 38.0, privacyinquiries@GoCollette.com score 38.0)
- **identity.phone**: primary suggested `+18003405158` (suggested-owner-confirms, 7 candidate(s): +18003405158 score 59.0, 401.426.3710 score 40.0, 1-800-611-3361 score 38.0, 1-800-832-4656 score 38.0, 1-855-212-3102 score 38.0, 800-927-4357 score 38.0, 855-821-8147 score 38.0)

## Nulls (never invented)

- identity.hours: null
- offers.items: null
- policies.allergen: null
- doors.booking: null

## Conflicts

- identity.name: ['Collette', 'Collette - Privacy Policy', 'Collette - Terms & Conditions', 'The Collette Team', 'GoCollette'] (preferred by rank: Collette; owner confirms)
- visual.logo: ['https://i.gocollette.com/homepage/collette-logo.svg', 'https://www.gocollette.com/en-us/images/collette-logo.svg'] (preferred by rank: https://i.gocollette.com/homepage/collette-logo.svg; owner confirms)

## Owner questions

1. Multiple identity.name values found — which is correct? Collette | Collette - Privacy Policy | Collette - Terms & Conditions | The Collette Team | GoCollette
2. Multiple visual.logo values found — which is correct? https://i.gocollette.com/homepage/collette-logo.svg | https://www.gocollette.com/en-us/images/collette-logo.svg
3. Multiple identity.email values (all may be true) — confirm primary; suggested: slafrance@collette.com | alternates: casefiling@adr.org | consumerline@ftc.gov | information@ustoa.com | privacyinquiries@Collette.com | privacyinquiries@GoCollette.com
4. Multiple identity.phone values (all may be true) — confirm primary; suggested: +18003405158 | alternates: 401.426.3710 | 1-800-611-3361 | 1-800-832-4656 | 1-855-212-3102 | 800-927-4357 | 855-821-8147
5. identity.hours not found in public sources — owner to supply or confirm null.
6. offers.items not found in public sources — owner to supply or confirm null.
7. policies.allergen not found in public sources — owner to supply or confirm null.
8. doors.booking not found in public sources — owner to supply or confirm null.
9. Taxonomy 'travel/agency' is a close call (runner-up {'category': 'travel/tours', 'score': 49.9}) — owner confirm category.

## Appendix — provenance (never quoted by agents)

| field | source | fetched_at | extractor | kind/rank | confidence | status |
|---|---|---|---|---|---|---|
| accessibility.signals | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.text_sample | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us | 2026-12-25T16:35:58.070998+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.gocollette.com/en-us/travel-campaigns/small-group-explorations | 2026-12-25T16:35:53.900743+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| doors.ordering | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.55 | inferred |
| doors.ordering | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.55 | inferred |
| doors.ordering | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.55 | inferred |
| doors.social | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.website | https://www.gocollette.com/en-us/travel-campaigns/small-group-explorations | 2026-12-25T16:35:53.900743+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.address | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.description | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.description | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.email | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.email | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.language | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.locale | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.name | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.name | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.name | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.name | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.name | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.og_description | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_type | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.og_type | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.phone | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.phone | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.phone | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.schema_type | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.title | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:03.601013+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| services.items | https://www.gocollette.com/en/about-collette/our-team | 2026-12-25T16:36:20.061239+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| services.items | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:20.061239+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| site.robots | https://www.gocollette.com/robots.txt | 2026-12-25T16:36:17.242380+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| site.sitemap | https://www.gocollette.com/sitemaps/sitemapindex.xml | 2026-12-25T16:36:17.242380+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| taxonomy.category | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:20.061239+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.65 | inferred |
| visual.favicon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.image_alt | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.logo | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| visual.logo | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| visual.logo_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.logo_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.og_image | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan | 2026-12-25T16:36:17.218565+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia | 2026-12-25T16:36:13.424066+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling | 2026-12-25T16:36:11.953479+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event | 2026-12-25T16:36:10.300246+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.og_image | https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia | 2026-12-25T16:36:15.779196+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:08.534428+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/privacy-policy | 2026-12-25T16:36:01.068441+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en/about-collette/terms-and-conditions | 2026-12-25T16:36:05.940901+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| visual.palette_candidate | https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now | 2026-12-25T16:35:55.163864+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.6 | inferred |
| voice.tone | https://www.gocollette.com/en-us/order-brochures | 2026-12-25T16:36:20.061239+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.55 | inferred |

## Crawl sources

- https://www.gocollette.com/en-us/travel-campaigns/small-group-explorations (via seed, depth 0, 2 claims)
- https://www.gocollette.com/en-us/news/collettes-new-national-parks-brochure-is-available-for-order-now (via sitemap, depth 1, 77 claims)
- https://www.gocollette.com/en-us (via internal-link, depth 2, 2 claims)
- https://www.gocollette.com/en/about-collette/privacy-policy (via internal-link, depth 2, 116 claims)
- https://www.gocollette.com/en/about-collette/our-team (via internal-link, depth 2, 112 claims)
- https://www.gocollette.com/en/about-collette/terms-and-conditions (via internal-link, depth 2, 117 claims)
- https://www.gocollette.com/en-us/order-brochures (via sitemap, depth 1, 67 claims)
- https://www.gocollette.com/en-us/news/advisors-can-learn-more-about-collettes-travel-advisor-resource-guide-during-nov-6-virtual-event (via sitemap, depth 1, 74 claims)
- https://www.gocollette.com/en-us/news/travel-tuesday-collette-shares-about-the-trend-of-solo-traveling (via sitemap, depth 1, 73 claims)
- https://www.gocollette.com/en-us/news/travelers-rave-about-collettes-kingdoms-of-southeast-asia (via sitemap, depth 1, 76 claims)
- https://www.gocollette.com/en-us/travel-blog/10-surprising-facts-about-richmond-virginia (via sitemap, depth 1, 96 claims)
- https://www.gocollette.com/en-us/travel-blog/10-things-i-love-about-jordan (via sitemap, depth 1, 83 claims)

## Onboarding clock

- total: 35.618s
- gather: 35.562s
- semantic: 0.056s
- merge_fuse_coverage: 0.0s
