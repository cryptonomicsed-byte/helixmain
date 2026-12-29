# Three-Way: NostLink + VoiceBit + Deepaarogya AI

Date: 2026-12-25
Status: analysis and draft concept only. No outreach, signup, spending, partnership, or integration authorized or done.

## Short answer

A simultaneous three-way partnership is too much as the opening move. A sequenced two-vertical system under one NostLink front door is not.

- VoiceBit first: United States restaurant ordering, nearest revenue, clearest partner path.
- Deepaarogya second, separately: clinic/hospital booking and EMR workflows, beginning only after compliance, geography, and data boundaries are proven.
- Joint three-way pitch only for a venue that genuinely contains both food ordering and clinic/wellness booking: hospital campus, medical-tourism property, wellness resort, senior-living campus, or large hotel with clinic/spa and restaurants.

The architecture can be three-way from day one. The commercial negotiation should not be.

## What each party actually owns

| Party | Proven / claimed core | Best role in system | Does not own |
|---|---|---|---|
| NostLink | Pomelli-style DNA extraction, owner-confirmed hash-chained `CARD.md`, SID specialist identity, QR avatar/chat/phone front door, directory, multi-vertical routing | Identity, discovery, grounding, consent, routing, client-owned portable layer | POS ticket completion, EMR, clinical record, payment merchant-of-record |
| VoiceBit | Restaurant AI phone ordering, direct ordering site, CRM/SMS/loyalty, delivery, 30+ POS integrations, MCP ordering, secure checkout | Food-order completion specialist | Clinic scheduling truth, EMR, general business identity layer |
| Deepaarogya AI | India clinic/hospital EMR/HMS, OPD/IPD, pharmacy/lab/radiology/billing, WhatsApp/web booking, AI voice receptionist, ABDM/NHCX readiness claims, MCP connection support claims | Clinic-booking and EMR specialist | US restaurant POS, US clinical compliance proof, general QR identity layer |

Deepaarogya public pricing checked 2026-12-25: Clinic Lite ₹350/month, Clinic ₹1,200/month, Multispecialty ₹10,000/month, plus 18% GST. AI voice receptionist and NHCX setup are “talk to us,” not published. Its public material claims ABDM-ready M1–M4, NHCX-ready, HIPAA-aligned, WhatsApp/web booking, and MCP support. “HIPAA-aligned” is not proof of HIPAA compliance, a signed BAA, US data residency, US telephony, or US EMR integration.

VoiceBit public position from prior dossier: from $99/month plus call minutes, no commission, month-to-month, restaurant is seller and VoiceBit processor, MCP ordering with anonymous cart and secure checkout. Partner percentages remain unknown until a partner call.

## The clean architecture

One QR does not mean one agent does everything. It means one grounded front door routes to the correct specialist.

```text
Scan QR / tap NFC / open directory / call number
        |
NostLink CARD resolved and hash-verified
        |
SID front-door agent: identity, language, intent, consent, disclosure
        |
        +-- Food intent ------> VoiceBit specialist
        |                       menu truth -> cart -> quote -> secure checkout
        |                       -> POS ticket -> order status -> CRM consent
        |
        +-- Clinic intent ----> Deepaarogya specialist
        |                       department/doctor availability -> booking hold
        |                       -> identity verification inside clinic system
        |                       -> EMR appointment -> reminders
        |
        +-- General intent ---> CARD-only answer
                                hours, location, services, policies,
                                directions, human handoff
```

Rules:

1. CARD contains public and owner-confirmed business facts only: identity, brand DNA, locations, departments, public services, public menu summary, booking/order doors, languages, policies, escalation paths.
2. CARD never contains PHI, patient lists, diagnoses, prescriptions, insurance identifiers, payment cards, or private customer records.
3. VoiceBit remains source of truth for live menu, modifiers, allergens as configured in POS, availability, price, tax, delivery, and order status.
4. Deepaarogya or the clinic EMR remains source of truth for doctor schedules, slots, patient identity, intake, clinical notes, prescriptions, lab, pharmacy, and claims.
5. NostLink routes and explains. Specialists transact.
6. Payment and clinical identity steps happen inside specialist-controlled secure flows, never by collecting secrets or PHI in general chat.
7. Every handoff carries minimum necessary context: venue CARD id/hash, intent, language, anonymous session id, consent state, and a signed return path. It does not carry a transcript dump by default.

## Where the three-way genuinely works

### 1. Hospital or multispecialty campus

One campus CARD and department QRs:

- Reception QR: directions, department finder, appointment booking through Deepaarogya.
- Cafeteria QR: menu, preorder, pickup through VoiceBit-style ordering if POS fit exists.
- Patient-room QR: visitor meal ordering, cafeteria hours, discharge instructions public layer, nurse/human escalation.
- Pharmacy/lab QR: public hours and status door, with identity verification inside the hospital system only.

This is the strongest joint venue because food and care already coexist. It is also the highest compliance burden. Patient meal orders tied to a room, diet order, allergy, diagnosis, or treatment plan become health-context data and must stay inside the hospital/EMR boundary, not NostLink.

### 2. Medical tourism and travel

NostLink travel is the bridge:

- Clinic CARD in India: doctor/department public profiles, languages, travel logistics, appointment request through Deepaarogya.
- Hotel/recovery CARD: room service and partner restaurant ordering through VoiceBit-style completion where geography/POS fit.
- Patient companion CARD: itinerary, translator, local food, pharmacy directions, human coordinator.
- Directory: clinic, hotel, restaurant, transport, translator as linked CARDs, each owner-confirmed.

This fits NostLink's travel-first niche better than trying to sell a US clinic EMR replacement. It also avoids pretending Deepaarogya is already a US HIPAA product.

### 3. Wellness resort, spa, senior living

- Spa/clinic booking, classes, consultations.
- Restaurant, juice bar, room-service ordering.
- Retreat schedule, practitioner bios, dietary preferences only with explicit consent and specialist storage.
- Multilingual guest front door.

Lower clinical risk than hospital care if services are wellness rather than diagnosis/treatment. Still requires careful health-claim and privacy boundaries.

### 4. India expansion bundle

Deepaarogya already understands Indian clinic workflows, ABDM/NHCX, WhatsApp, rupee pricing, and Indian languages. NostLink adds:

- QR avatar front door in reception and department signage.
- DNA extraction from clinic website/brochures into owner-confirmed CARD.
- Directory discovery for clinics, pharmacies, labs, hotels, restaurants.
- VoiceBit pattern only if VoiceBit supports India POS/telephony/delivery economics, which is unknown. Do not assume VoiceBit's US restaurant stack transfers to India.

For India, the likely pair is NostLink + Deepaarogya, with a local food-ordering specialist if needed. VoiceBit may be pattern/reference rather than operating partner there.

### 5. US clinic plus cafe, later

A US dental/medical/wellness campus with cafe could use:

- NostLink CARD/QR/directory.
- VoiceBit for cafe ordering.
- A US-compliant scheduling/EMR specialist for appointments.

Deepaarogya enters the US only after BAA, security, data residency, telephony, EHR integration, state privacy, call recording, and support questions are answered in writing. Affinity Dental remains prototype-only and no PHI goes into NostLink/OpenBot.

## Overlap and conflict

### QR voice receptionist overlap

All three can claim a QR/voice front door:

- NostLink: QR avatar auto-call, CARD grounding, directory.
- VoiceBit: phone/web/MCP ordering agent.
- Deepaarogya: QR/WhatsApp/phone clinic receptionist.

Without a field-of-use split, each partner can see NostLink as a competitor or later copy the front door. Contract must define:

- NostLink owns CARD identity, DNA extraction, QR dispatcher, directory listing, cross-vertical routing.
- VoiceBit owns restaurant order completion inside its field.
- Deepaarogya owns clinic EMR/booking completion inside its field.
- No partner may use pilot data, CARDs, QR placements, or lead lists to bypass the others.
- QR codes never die on termination; routing can be repointed by venue/NostLink.
- Data export, deletion, no-training, and change-of-control exit rights.

### Vertical split is clean, buyer split is not

Food buyer: owner/operator, GM, F&B director.
Clinic buyer: doctor-owner, hospital administrator, operations head, compliance.
Joint buyer exists only at campus/property level. Selling three parties to a single restaurant or single clinic adds meetings, contracts, support ambiguity, and revenue-share fights for no customer benefit.

### Geography split

- VoiceBit strength: US restaurants, US POS, US phone/delivery.
- Deepaarogya strength: India clinics/hospitals, ABDM/NHCX, WhatsApp, rupee pricing.
- NostLink strength: portable CARD/directory layer across both.

A global three-way logo slide is easy. A single operating territory where all three are strongest is not yet proven.

## Compliance and data boundaries

Non-negotiable:

- PHI never enters NostLink CARD, OpenBot HQ, general agent memory, directory, analytics, or training data.
- NostLink receives only booking state tokens where possible: requested, held, confirmed, cancelled, completed, no-show. No diagnosis, reason-for-visit detail, prescription, lab result, insurance ID, or clinical note.
- Even appointment metadata can be sensitive. Minimize, encrypt, short-retain, role-limit, audit.
- Voice recording consent and retention must follow the venue jurisdiction and specialist policy.
- AI disclosure at start of avatar/voice interaction.
- Emergency language routes immediately to human/emergency instructions; agent never triages beyond approved script.
- Medical advice, diagnosis, prescription, and treatment recommendation stay outside NostLink front door unless a properly governed clinical product and licensed workflow explicitly own it.
- US health use requires written HIPAA/BAA/security review before any patient data touches any party acting for a covered entity.
- India health use requires review of DPDP, ABDM consent, NHCX, telemedicine, data localization, and hospital policy before launch.

## Revenue model

Do not split one small subscription three ways. Each party sells its own layer; referral/wholesale economics sit underneath.

Example structure, not a quote:

| Layer | Buyer pays | Owner of revenue |
|---|---|---|
| NostLink CARD/QR/avatar/directory/managed footprint | Setup + $299/$500/$1,500 monthly tier or scoped campus fee | NostLink |
| VoiceBit ordering | VoiceBit plan/minutes/wholesale terms | VoiceBit, with NostLink partner share if contracted |
| Deepaarogya EMR/booking | Deepaarogya plan/setup, rupee or negotiated export pricing | Deepaarogya, with NostLink partner share if contracted |
| Joint campus integration | One-time integration/pilot fee split by work performed | Party performing work |
| Directory/lead value | Lead registration and rev share only where attribution is provable | Originating party |

Rules:

- Client owns CARD, QR placements, domain/number where feasible, customer/patient relationships, and export rights.
- No bundle quote until VoiceBit wholesale and Deepaarogya export/partner pricing are written.
- Rev share defined on collected net revenue, term, churn, refunds, taxes, payment fees, and attribution window.
- Support owner named per failure type before pilot: QR/CARD, food order, clinic booking, payment, EMR, telephony.

## Sequence

### Phase 1: VoiceBit partner proof

- Central Florida restaurant pilot.
- NostLink QR/CARD/avatar front door.
- VoiceBit ordering completion.
- Prove scan-to-order, missed-call recovery, repeat order, owner reporting.
- Negotiate field-of-use, lead registration, data export, QR survival.

### Phase 2: Deepaarogya separate vertical discovery

- No US patient-data pilot.
- Evaluate India clinic QR/CARD demo with public/fictional data.
- Verify partner program, MCP/API access, sandbox, languages, ABDM/NHCX scope, security, data residency, support, export pricing.
- Build fictional clinic CARD -> appointment specialist mock with PHI boundary tests.

### Phase 3: One joint venue

Only after both bilateral paths work:

- Hospital campus, medical-tourism property, wellness resort, or senior-living campus.
- One venue, one QR system, two specialist doors.
- 30–60 day pilot, explicit kill criteria, support matrix, compliance sign-off.
- Success metric is completed orders/bookings and staff time saved, not scans or demos.

## Risks and unknowns

1. Deepaarogya partner terms, API/MCP access, sandbox, white-label, export pricing unknown.
2. Deepaarogya US HIPAA/BAA, SOC 2, data residency, telephony, EHR integration unknown.
3. VoiceBit India availability, POS, telephony, delivery, rupee economics unknown.
4. Both partners may prefer owning QR/front door and resist NostLink routing layer.
5. Three-party support can become finger-pointing without a named incident owner.
6. Health data leakage through transcripts, analytics, CRM, or “helpful” summaries is the largest trust risk.
7. Rupee clinic pricing is far below NostLink US tiers; India bundle economics need local packaging, not direct tier transplant.
8. Medical tourism adds travel-seller, refund, malpractice, cross-border payment, and continuity-of-care questions.
9. VoiceBit and Deepaarogya have no proven reason to cooperate with each other absent a shared venue.
10. Simultaneous negotiation gives each partner veto/delay power before NostLink has pilot proof.

## Draft concept, unsent

Subject: One QR front door, two specialist completion layers

Concept:

NostLink provides the portable business identity layer: DNA extraction from a venue's existing website/assets, owner-confirmed CARD, QR avatar/chat front door, and directory discovery.

VoiceBit completes food ordering: live menu, cart, secure checkout, POS ticket, delivery/pickup, CRM consent.

Deepaarogya completes clinic booking and EMR workflow: doctor/department availability, appointment, reminders, and hospital systems inside its compliance boundary.

The joint pilot is not every restaurant or every clinic. It is one campus where food and care already coexist: hospital, medical-tourism property, wellness resort, or senior-living campus. One QR system routes guests/patients to the right specialist, while each specialist remains source of truth for its transaction and sensitive data never enters the CARD layer.

Proposed first step is bilateral proof before a three-party pilot: NostLink + VoiceBit in Central Florida restaurants, NostLink + Deepaarogya with a fictional/public-data clinic demo, then one joint campus only if both routes prove out.

## Verdict

Too much if pitched as a simultaneous three-way marriage.

Exactly right if built as one NostLink routing layer with specialist completion partners sequenced by vertical:

1. VoiceBit for food revenue now.
2. Deepaarogya for clinic/India/medical-tourism optionality next.
3. Joint campus pilot only where the venue truly needs both.

That keeps NostLink as the other half both need, without letting either specialist swallow the CARD, QR, directory, or client relationship.
