---
format: business-card/0.1
id: dna-www-maracanabarbers-com
version: 1
status: draft
record_hash: sha256:67dddc98a1bb6bd72028017492fd7d21767f1879ba6b4d4f6f1469b2e409b0e9
previous_version: null
previous_hash: null
source_url: https://www.maracanabarbers.com/en/
extracted_at: 2026-12-25T16:34:11.997905+00:00
extractor: dna-extractor/0.8.0
---

# CARD draft — untrusted until owner confirms

## Gather-before-card gate

- gate_passed: True
- pages_crawled: 10
- sitemap_urls_found: 5
- internal_links_discovered: 10
- raw_claims: 319 → merged_claims: 198 (deduped 124)
- coverage: 61.8% of expected CARD fields filled
- conflicts: 0 · critical_nulls: 4
- warning: 4 critical fields null after full gather

## Coverage per CARD layer

| layer | filled | null | conflict | expected |
|---|---|---|---|---|
| identity | 9 | 0 | 0 | 9 |
| brand | 2 | 0 | 0 | 2 |
| voice | 1 | 0 | 0 | 1 |
| visual | 4 | 2 | 0 | 6 |
| sonic | 0 | 1 | 0 | 1 |
| offers | 1 | 1 | 0 | 2 |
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

- score: 80.6/100 (grade B) — completeness 59.3 · evidence 82.9 · conflict 100.0 · freshness 100.0
- critical filled: 5/9 · core coverage: 61.8% · enrichment fields: 11/24
- taxonomy: {'category': 'beauty/barber', 'basis': 'schema', 'score': 246.6, 'runner_up': {'category': 'beauty/salon', 'score': 107.2}, 'margin': 0.565, 'top_scores': [{'category': 'beauty/barber', 'score': 246.6}, {'category': 'beauty/salon', 'score': 107.2}, {'category': 'health/clinic', 'score': 13.4}], 'needs_owner_confirm': False} (conf 0.891)
- draft score = what the scrape proved; owner confirm is the truth gate, quality is the triage signal

## Acting layer (draft claims, owner-confirm required)

- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 0, "images_with_alt_attr": 0, "alt_coverage_pct": null, "aria_labels": 0, "landmarks": 2} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 0, "images_with_alt_attr": 0, "alt_coverage_pct": null, "aria_labels": 0, "landmarks": 1} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 1, "images_with_alt_attr": 1, "alt_coverage_pct": 100.0, "aria_labels": 0, "landmarks": 3} _(conf 0.8, draft, visible rank 30, sources 2, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en", "viewport": true, "images": 1, "images_with_alt_attr": 1, "alt_coverage_pct": 100.0, "aria_labels": 1, "landmarks": 3} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "en-US", "viewport": true, "images": 4, "images_with_alt_attr": 4, "alt_coverage_pct": 100.0, "aria_labels": 15, "landmarks": 2} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "es", "viewport": true, "images": 0, "images_with_alt_attr": 0, "alt_coverage_pct": null, "aria_labels": 0, "landmarks": 2} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "es", "viewport": true, "images": 0, "images_with_alt_attr": 0, "alt_coverage_pct": null, "aria_labels": 0, "landmarks": 1} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **accessibility.signals**: {"html_lang": "es-US", "viewport": true, "images": 4, "images_with_alt_attr": 4, "alt_coverage_pct": 100.0, "aria_labels": 15, "landmarks": 2} _(conf 0.8, draft, visible rank 30, sources 1, evidence: html lang/viewport/img alt/aria/landmark scan)_
- **brand.headings**: {"level": "h1", "text": "BARBER\u00cdA PREMIUM EN KISSIMMEE, FL"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Gran Sorteo de Reyes Magos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Mi perfil de Maracan\u00e1"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "My Maracana profile"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "PREMIUM BARBERSHOP IN KISSIMMEE, FL"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Privacy Policy / Pol\u00edtica de Privacidad"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "SMS Consent / Consentimiento SMS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Terms and Conditions / T\u00e9rminos y Condiciones"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h1", "text": "Three Kings Day Grand Raffle"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h1>)_
- **brand.headings**: {"level": "h2", "text": "Book Appointment"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Built for Every Style"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Casilla del quiosco"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Come See Us"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Consentimiento SMS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Current Promotions"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "C\u00f3mo participar"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "El estilo Maracana"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Gran Sorteo de Reyes Magos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "How to enter"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "La experiencia Maracana"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Marketing SMS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Online Booking"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Para cada estilo"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Pol\u00edtica de Privacidad"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Privacy Policy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Promociones actuales"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Reservar cita"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Reservas en l\u00ednea"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "SMS Consent"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "SMS publicitarios"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Terms and Conditions"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Maracana Experience"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "The Maracana Look"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Three Kings Day Grand Raffle"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "T\u00e9rminos y Condiciones"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Ven a vernos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h2", "text": "Web booking checkbox"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h2>)_
- **brand.headings**: {"level": "h3", "text": "1. N\u00famero de tel\u00e9fono"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "1. Phone Number"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "2. SMS Verification"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "2. Verificaci\u00f3n SMS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "3. Confirm Profile"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "3. Confirmar perfil"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "4. Seleccionar fecha"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "4. Select Date"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "5. Seleccionar hora"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "5. Select Time"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "6. Review Appointment"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "6. Revisar cita"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Agenda inteligente"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Ambiente moderno"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Anal\u00edtica web y medici\u00f3n de publicidad"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Appointment Confirmed"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Appointments and Queue Tickets"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Ayuda"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Barberos expertos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Cambios"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Cancelaci\u00f3n"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Changes"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Choose Date & Time"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Cita confirmada"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Citas y tickets"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Confirm Appointment"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Confirma tu cita"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Consent checkbox text"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Consent"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Consentimiento"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Contact Us"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Contact"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Contacto"} _(conf 0.65, draft, visible rank 30, sources 2, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Cortes de precisi\u00f3n"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Customer Responsibilities"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "C\u00f3mo utilizamos la informaci\u00f3n"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Data Retention"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Descripci\u00f3n del programa SMS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Detalles importantes"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Elige fecha y hora"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Escr\u00edbenos por WhatsApp"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Expert Barbers"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Frecuencia"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Help"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "How We Use Information"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Important details"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "In-store kiosk"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Informaci\u00f3n m\u00f3vil y consentimiento"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Informaci\u00f3n que recopilamos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Information Security"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Information We Collect"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Mensajes SMS"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Message Frequency"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Message and Data Rates"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Message us on WhatsApp"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Mobile Information and Messaging Consent"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Modern Environment"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Online Booking Is Open"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Operadores m\u00f3viles"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Opt-Out"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Pol\u00edtica de Privacidad"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Precision Cuts"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Privacidad"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Privacy Policy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Privacy"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Public appointment booking"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Quiosco en Maracana Barbers"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Reservaci\u00f3n web"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Reservas en l\u00ednea disponibles"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Responsabilidades del cliente"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Retenci\u00f3n de datos"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "SMS Messaging"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "SMS Program Description"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Seguridad de la informaci\u00f3n"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Smart Scheduling"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Supported Carriers"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Sus opciones"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Tarifas"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Terms and Conditions"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Texto de la casilla"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "T\u00e9rminos y Condiciones"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Verifica tu tel\u00e9fono"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Verify Your Phone"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Website analytics and advertising measurement"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.headings**: {"level": "h3", "text": "Your Choices"} _(conf 0.65, draft, visible rank 30, sources 1, evidence: <h3>)_
- **brand.text_sample**: Home Privacy Terms SMS Consent Effective Date: July 13, 2026 These terms apply to the Maracana Barbers website, appointment system, in-store kiosk, and SMS programs. Privacy Policy Terms and Conditions SMS Consent Effective Date: July 13, 2026 These Terms and Conditions apply to the Maracana Barbers website, appointment system, in-store kiosk, and SMS programs. Appointments and queue tickets are subject to availability. Estimated wait times may change depending on service duration, barber availability, customer arrival times, and operational conditions. Customers who voluntarily opt in may rec _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Home Privacy Terms SMS Consent Effective Date: July 13, 2026 Maracana Barbers offers separate, optional SMS consent through online booking and the in-store kiosk. Consent is unchecked by default and is not required to receive service. Privacy Policy Terms and Conditions SMS Consent The web booking form shows an optional checkbox near the customer profile step. It is unchecked by default and customers can continue booking without selecting it. The kiosk shows the same optional checkbox after the customer enters a phone number and before confirming a ticket or check-in. It is unchecked by defaul _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Home Privacy Terms SMS Consent Last updated: December 21, 2026 Maracana Barbers publishes this page for customers using the website, appointment booking system, in-store kiosk, and SMS services. Privacy Policy Terms and Conditions SMS Consent Last updated: December 21, 2026 Maracana Barbers respects your privacy. This Privacy Policy explains how we collect, use, protect, and disclose information when you use our website, appointment booking system, in-store kiosk, and text messaging services. We may collect information that you voluntarily provide, including your name, mobile telephone number, _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Maracana Barbers English Miércoles 6 de enero de 2027 · 3:00 p. m., hora de Orlando En vivo por Kick · Maracana Live $500 en efectivo Dos entradas a SeaWorld Un corte gratis para papá y otro para su hijo Las bases oficiales detallarán la participación automática de los clientes ya registrados y el registro gratuito en la barbería para quienes son nuevos. No se requiere compra. Las inscripciones aún están cerradas. Las bases oficiales se publicarán antes de abrir el registro. _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Maracana Barbers Español Wednesday, January 6, 2027 · 3:00 p.m. Orlando time Live on Kick · Maracana Live $500 in cash Two SeaWorld tickets A free haircut for dad and a free haircut for his son The official rules will explain automatic entry for customers already in the system and free registration at the barbershop for new customers. No purchase necessary. Entries are not open yet. Official rules will be posted before registration opens. _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Maracana Barbers Verifica tu número para acceder a tu perfil de cliente y gestionar tus permisos de mensajes. Teléfono móvil Al pulsar «Enviarme un código», autorizas a Maracana Barbers a enviarte un código de verificación de un solo uso. Pueden aplicarse cargos de mensajes y datos. Política de privacidad · Condiciones del código de verificación Enviarme un código Código de verificación de 6 dígitos Verificar mi número Nombre completo Fecha de nacimiento Correo electrónico (opcional) Acepto recibir SMS publicitarios automatizados de Maracaná Barbers con invitaciones para volver, ofertas y nuev _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: Maracana Barbers Verify your number to access your customer profile and manage your text preferences. Mobile phone When you select “Text me a code”, you agree to receive a one-time verification code from Maracana Barbers. Message and data rates may apply. Privacy policy · Verification code terms Text me a code 6-digit verification code Verify my phone Full name Date of birth Email (optional) I agree to receive automated marketing texts from Maracaná Barbers with invitations to return, offers, and new services. Up to 2 per month. Message and data rates may apply. Reply STOP to unsubscribe or HE _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: ﻿ About Services Promos Gallery Contact EN | ES Book Appointment M Haircuts · Fades · Beards For those who know Wednesday, January 6, 2027 · 3:00 p.m. · Orlando time First prize $500 cash Second prize 2 SeaWorld tickets Third prize A free haircut for dad and a free haircut for his son Live on Kick · Maracana Live View the Three Kings Day raffle Experience premium men's grooming at Maracana Barbers, a modern barbershop in Kissimmee, Florida specializing in men's haircuts, fades, and beard trims. Book Appointment View Services 32 Expert Barbers 8+ Services 100% Premium Quality Discover ↓ ABOUT U _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **brand.text_sample**: ﻿ Nosotros Servicios Promos Galería Contacto EN | ES Reservar cita M Cortes · Fades · Barba Solo para conocedores Miércoles 6 de enero de 2027 · 3:00 p. m. · Hora de Orlando Primer lugar $500 en efectivo Segundo lugar 2 entradas a SeaWorld Tercer lugar Un corte gratis para papá y otro para su hijo En vivo por Kick · Maracana Live Ver sorteo de Reyes Maracana Barbers es una barbería en Kissimmee especializada en cortes para hombre, degradados, arreglo de barba y cuidado masculino. Disfruta una experiencia premium de grooming para caballeros en una barbería moderna en Kissimmee, Florida. Reserva _(conf 0.5, inferred, visible rank 30, sources 1, evidence: visible text sample)_
- **doors.social**: https://www.facebook.com/people/Maracana-barbers/61590324183298/ _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.instagram.com/maracanabarbers/ _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD sameAs)_
- **doors.social**: https://www.tiktok.com/@maranaca.barbers _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD sameAs)_
- **doors.social_profile**: {"platform": "facebook", "handle": "people", "url": "https://www.facebook.com/people/Maracana-barbers/61590324183298/"} _(conf 0.8, draft, social rank 10, sources 2, evidence: profile link metadata only (facebook not scraped))_
- **doors.social_profile**: {"platform": "instagram", "handle": "maracanabarbers", "url": "https://www.instagram.com/maracanabarbers/"} _(conf 0.8, draft, social rank 10, sources 2, evidence: profile link metadata only (instagram not scraped))_
- **doors.social_profile**: {"platform": "tiktok", "handle": "maranaca.barbers", "url": "https://www.tiktok.com/@maranaca.barbers"} _(conf 0.8, draft, social rank 10, sources 2, evidence: profile link metadata only (tiktok not scraped))_
- **doors.website**: https://www.maracanabarbers.com/ _(conf 0.9, draft, meta rank 20, sources 9, evidence: canonical/seed origin)_
- **identity.address**: {"streetAddress": "101 W Cypress St A", "addressLocality": "Kissimmee", "addressRegion": "FL", "postalCode": "34741", "addressCountry": "US"} _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD address)_
- **identity.description**: Barbería premium en Kissimmee, Florida. Cortes, fades, barba y reservas en línea en Maracana Barbers, 101 W Cypress St. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Miércoles 6 de enero de 2027 · 3:00 p. m., hora de Orlando · En vivo por Kick · Maracana Live _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Premium barbershop in Kissimmee, Florida. Haircuts, fades, beard grooming, and online appointments at Maracana Barbers, 101 W Cypress St. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Privacy Policy for Maracana Barbers website, booking, kiosk, and SMS services. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: SMS consent information for Maracana Barbers appointment booking and kiosk check-in. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Terms and Conditions for Maracana Barbers website, appointments, kiosk, and SMS program. _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.description**: Wednesday, January 6, 2027 · 3:00 p.m. Orlando time · Live on Kick · Maracana Live _(conf 0.75, draft, meta rank 20, sources 1, evidence: meta description)_
- **identity.email**: maracana.orlando@gmail.com _(conf 0.7, draft, visible rank 30, sources 2, evidence: visible page text)_
- **identity.hours**: [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "07:00", "closes": "22:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Sunday"], "opens": "06:00", "closes": "23:59"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "06:00", "closes": "23:00"}] _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD openingHours)_
- **identity.language**: en-US _(conf 0.9, draft, meta rank 20, sources 6, evidence: html lang)_
- **identity.language**: es-US _(conf 0.9, draft, meta rank 20, sources 3, evidence: html lang)_
- **identity.language_alternates**: {"hreflang": "en", "url": "https://www.maracanabarbers.com/sorteo-reyes/?lang=en"} _(conf 0.85, draft, meta rank 20, sources 2, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "en-US", "url": "https://www.maracanabarbers.com/en/"} _(conf 0.85, draft, meta rank 20, sources 2, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "es", "url": "https://www.maracanabarbers.com/sorteo-reyes/"} _(conf 0.85, draft, meta rank 20, sources 2, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "es-US", "url": "https://www.maracanabarbers.com/es/"} _(conf 0.85, draft, meta rank 20, sources 2, evidence: link rel=alternate hreflang)_
- **identity.language_alternates**: {"hreflang": "x-default", "url": "https://www.maracanabarbers.com/es/"} _(conf 0.85, draft, meta rank 20, sources 2, evidence: link rel=alternate hreflang)_
- **identity.locale**: en_US _(conf 0.8, draft, meta rank 20, sources 1, evidence: meta og:locale)_
- **identity.locale**: es_US _(conf 0.8, draft, meta rank 20, sources 1, evidence: meta og:locale)_
- **identity.name**: Maracana Barbers _(conf 0.8, draft, meta rank 20, sources 2, evidence: meta og:site_name)_
- **identity.og_description**: Barbería premium en Kissimmee, Florida. Cortes, fades, barba y reservas en línea en Maracana Barbers, 101 W Cypress St. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_description**: Premium barbershop in Kissimmee, Florida. Haircuts, fades, beard grooming, and online appointments at Maracana Barbers, 101 W Cypress St. _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:description)_
- **identity.og_title**: Barbershop in Kissimmee, FL | Maracana Barbers _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_title**: Barbería en Kissimmee, FL | Maracana Barbers _(conf 0.85, draft, meta rank 20, sources 1, evidence: meta og:title)_
- **identity.og_type**: website _(conf 0.8, draft, meta rank 20, sources 2, evidence: meta og:type)_
- **identity.phone**: +14076687332 _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD telephone)_
- **identity.schema_type**: GeoCoordinates _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: HairSalon _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: OpeningHoursSpecification _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.schema_type**: PostalAddress _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD @type)_
- **identity.title**: Barbershop in Kissimmee, FL | Maracana Barbers _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Barbería en Kissimmee, FL | Maracana Barbers _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Gran Sorteo de Reyes Magos | Maracana Barbers _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Mi perfil de Maracaná _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: My Maracana profile _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Privacy Policy / Política de Privacidad | Maracana Barbers _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: SMS Consent / Consentimiento SMS | Maracana Barbers _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Terms and Conditions / Términos y Condiciones | Maracana Barbers _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **identity.title**: Three Kings Day Grand Raffle | Maracana Barbers _(conf 0.7, draft, meta rank 20, sources 1, evidence: <title>)_
- **offers.price_range**: $$ _(conf 0.9, draft, schema rank 40, sources 2, evidence: JSON-LD priceRange)_
- **services.items**: {"service": "booking"} _(conf 0.5, inferred, inferred rank 5, sources 1, evidence: Online Booking)_
- **site.robots**: {"loaded": true, "sitemaps_declared": 1, "disallow_rules": 3, "allow_rules": 1, "crawl_delay": null} _(conf 0.9, draft, meta rank 20, sources 1, evidence: robots.txt rule counts (content not copied))_
- **site.sitemap**: {"docs": ["https://www.maracanabarbers.com/sitemap.xml"], "urls_found": 5, "lastmod_earliest": "2026-07-13", "lastmod_latest": "2026-09-10"} _(conf 0.9, draft, meta rank 20, sources 1, evidence: sitemap documents + lastmod range)_
- **taxonomy.category**: {"category": "beauty/barber", "basis": "schema", "score": 246.6, "runner_up": {"category": "beauty/salon", "score": 107.2}, "margin": 0.565, "top_scores": [{"category": "beauty/barber", "score": 246.6}, {"category": "beauty/salon", "score": 107.2}, {"category": "health/clinic", "score": 13.4}], "needs_owner_confirm": false} _(conf 0.891, inferred, inferred rank 5, sources 1, evidence: HairSalon)_
- **visual.favicon**: {"url": "https://www.maracanabarbers.com/logo/Logo final.png", "rel": "icon", "sizes": null, "type": "image/png"} _(conf 0.8, draft, meta rank 20, sources 5, evidence: link rel=icon sizes=None)_
- **visual.favicon**: {"url": "https://www.maracanabarbers.com/logo/Logo final.png", "rel": "apple-touch-icon", "sizes": null, "type": null} _(conf 0.8, draft, meta rank 20, sources 5, evidence: link rel=apple-touch-icon sizes=None)_
- **visual.icon**: https://www.maracanabarbers.com/logo/Logo final.png _(conf 0.8, draft, meta rank 20, sources 5, evidence: link rel=icon)_
- **visual.image_alt**: {"src": "https://www.maracanabarbers.com/logo/Logo final.png", "alt": "Maracana Barbers"} _(conf 0.7, draft, visible rank 30, sources 5, evidence: img alt attribute)_
- **visual.logo**: https://www.maracanabarbers.com/logo/Logo%20final.png _(conf 0.92, draft, schema rank 40, sources 2, evidence: JSON-LD logo)_
- **visual.logo_candidate**: https://www.maracanabarbers.com/logo/Logo final.png _(conf 0.65, inferred, inferred rank 5, sources 5, evidence: img alt='Maracana Barbers')_
- **visual.og_image**: https://www.maracanabarbers.com/logo/Logo%20final.png _(conf 0.85, draft, meta rank 20, sources 2, evidence: meta og:image)_
- **voice.tone**: {"tones": ["premium"], "markers": {"premium": "BARBER\u00cdA PREMIUM EN KISSIMMEE, FL"}} _(conf 0.55, inferred, inferred rank 5, sources 1, evidence: BARBERÍA PREMIUM EN KISSIMMEE, FL)_

## Primary picks (multi-value, owner confirms)

- **identity.address**: primary suggested `{'streetAddress': '101 W Cypress St A', 'addressLocality': 'Kissimmee', 'addressRegion': 'FL', 'postalCode': '34741', 'addressCountry': 'US'}` (single-value, 1 candidate(s): {'streetAddress': '101 W Cypress St A', 'addressLocality': 'Kissimmee', 'addressRegion': 'FL', 'postalCode': '34741', 'addressCountry': 'US'} score 51.2)
- **identity.email**: primary suggested `maracana.orlando@gmail.com` (single-value, 1 candidate(s): maracana.orlando@gmail.com score 39.0)
- **identity.phone**: primary suggested `+14076687332` (single-value, 1 candidate(s): +14076687332 score 51.2)

## Nulls (never invented)

- offers.items: null
- policies.allergen: null
- doors.booking: null
- doors.ordering: null

## Conflicts

- none

## Owner questions

1. offers.items not found in public sources — owner to supply or confirm null.
2. policies.allergen not found in public sources — owner to supply or confirm null.
3. doors.booking not found in public sources — owner to supply or confirm null.
4. doors.ordering not found in public sources — owner to supply or confirm null.

## Appendix — provenance (never quoted by agents)

| field | source | fetched_at | extractor | kind/rank | confidence | status |
|---|---|---|---|---|---|---|
| accessibility.signals | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.maracanabarbers.com/perfil/?lang=en | 2026-12-25T16:34:06.750702+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.maracanabarbers.com/sorteo-reyes/ | 2026-12-25T16:34:10.147683+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.maracanabarbers.com/perfil/ | 2026-12-25T16:34:11.272191+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| accessibility.signals | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.8 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sorteo-reyes/ | 2026-12-25T16:34:10.147683+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/perfil/ | 2026-12-25T16:34:11.272191+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/perfil/?lang=en | 2026-12-25T16:34:06.750702+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sorteo-reyes/ | 2026-12-25T16:34:10.147683+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.headings | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.65 | draft |
| brand.text_sample | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/sorteo-reyes/ | 2026-12-25T16:34:10.147683+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/perfil/ | 2026-12-25T16:34:11.272191+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/perfil/?lang=en | 2026-12-25T16:34:06.750702+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| brand.text_sample | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | visible/30 | 0.5 | inferred |
| doors.social | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| doors.social_profile | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.social_profile | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | social/10 | 0.8 | draft |
| doors.website | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.address | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.description | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.maracanabarbers.com/sorteo-reyes/ | 2026-12-25T16:34:10.147683+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.description | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | meta/20 | 0.75 | draft |
| identity.email | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| identity.hours | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.language | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.language | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | meta/20 | 0.9 | draft |
| identity.language_alternates | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.language_alternates | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.locale | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.locale | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.name | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.og_description | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_description | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_title | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| identity.og_type | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| identity.phone | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| identity.schema_type | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.schema_type | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| identity.title | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:03.629487+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/sorteo-reyes/ | 2026-12-25T16:34:10.147683+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/perfil/ | 2026-12-25T16:34:11.272191+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/perfil/?lang=en | 2026-12-25T16:34:06.750702+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/privacy.html | 2026-12-25T16:34:01.435017+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/sms-consent.html | 2026-12-25T16:34:04.550434+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/terms.html | 2026-12-25T16:34:02.598042+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| identity.title | https://www.maracanabarbers.com/sorteo-reyes/?lang=en | 2026-12-25T16:34:05.640518+00:00 | deterministic-html/0.8.0 | meta/20 | 0.7 | draft |
| offers.price_range | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.9 | draft |
| services.items | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:11.990201+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.5 | inferred |
| site.robots | https://www.maracanabarbers.com/robots.txt | 2026-12-25T16:34:11.273809+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| site.sitemap | https://www.maracanabarbers.com/sitemap.xml | 2026-12-25T16:34:11.273809+00:00 | first-scrape-enrichment/0.8.0 | meta/20 | 0.9 | draft |
| taxonomy.category | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:11.990201+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.891 | inferred |
| visual.favicon | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.favicon | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.icon | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.8 | draft |
| visual.image_alt | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | visible/30 | 0.7 | draft |
| visual.logo | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | schema/40 | 0.92 | draft |
| visual.logo_candidate | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | inferred/5 | 0.65 | inferred |
| visual.og_image | https://www.maracanabarbers.com/en/ | 2026-12-25T16:34:00.565627+00:00 | deterministic-html/0.8.0 | meta/20 | 0.85 | draft |
| voice.tone | https://www.maracanabarbers.com/es/ | 2026-12-25T16:34:11.990201+00:00 | semantic-heuristics/0.2.0 | inferred/5 | 0.55 | inferred |

## Crawl sources

- https://www.maracanabarbers.com/en/ (via seed, depth 0, 61 claims)
- https://www.maracanabarbers.com/privacy.html (via sitemap, depth 1, 35 claims)
- https://www.maracanabarbers.com/terms.html (via sitemap, depth 1, 41 claims)
- https://www.maracanabarbers.com/es/ (via sitemap, depth 1, 61 claims)
- https://www.maracanabarbers.com/sms-consent.html (via sitemap, depth 1, 26 claims)
- https://www.maracanabarbers.com/sorteo-reyes/?lang=en (via internal-link, depth 1, 10 claims)
- https://www.maracanabarbers.com/perfil/?lang=en (via internal-link, depth 1, 6 claims)
- https://www.maracanabarbers.com/es/ (via internal-link, depth 2, 61 claims)
- https://www.maracanabarbers.com/sorteo-reyes/ (via internal-link, depth 2, 10 claims)
- https://www.maracanabarbers.com/perfil/ (via internal-link, depth 2, 6 claims)

## Onboarding clock

- total: 15.061s
- gather: 15.026s
- semantic: 0.035s
- merge_fuse_coverage: 0.0s
