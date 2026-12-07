---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/ai-phone-answering-invoicing-solo-contractors.md
  - _bmad-output/planning-artifacts/market-research-ai-solo-contractor-phone-invoicing.md
  - _bmad-output/planning-artifacts/brief-ai-solo-contractor-phone-invoicing.md
workflowType: 'prd'
lastStep: step-12-complete
project_name: ai-solo-contractor-phone-invoicing
author: Root
date: '2026-12-07'
classification:
  projectType: mobile_app
  domain: field_service_smb_saas
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document: RingDesk

**Author:** Root (Automated Pipeline)
**Date:** 2026-12-07
**Version:** 1.0
**Status:** Ready for Architecture

---

## Executive Summary

RingDesk is a mobile-first (iOS + Android) SaaS application that closes the missed-call-to-paid-invoice loop for solo trade contractors — plumbers, HVAC technicians, electricians, and handymen running one-person operations. The product answers every inbound call with a trade-aware AI voice agent, automatically converts each call into a job card, and lets the contractor generate and send a professional invoice via voice in under 90 seconds. It replaces two to three monthly subscriptions (live answering service at $200–400/month + QuickBooks + standalone invoicing) with a single tool at $79/month.

The addressable market is the $5.5B FSM space growing to $14B by 2034, with an estimated $265–427M SAM for solo-operator tools. No existing product at any sub-$149/month price point combines AI call answering with job creation with invoicing with expense tracking. RingDesk occupies unclaimed market space: high AI integration + solo-operator focus + sub-$100/month pricing.

Target business outcome: $10K MRR by month 12–14 via 150 paying subscribers at $67 blended ARPU, preceded by an AppSumo LTD launch at $79 targeting 300–400 units.

### What Makes This Special

**The unclaimed position:** Every existing tool is built for either (a) an operation larger than one person or (b) one piece of the problem. Rosie AI and Dialzara handle calls but create zero connection to billing. Jobber and Housecall Pro handle scheduling and invoicing but require a dispatcher view the solo operator never uses. Clairvo handles AI voice for HVAC/plumbing at $250/seat — structurally unaffordable for solo. No product has looked at the solo trade contractor's day — calls, jobs, parts, invoices — as a single connected workflow.

**Core insight:** The solo contractor's bottleneck is not any single task; it's the hand-off cost between tasks. Every missed call that becomes a lost lead, every job that ends without an invoice sent, every receipt left unlogged — these are transition failures between discrete work moments. RingDesk eliminates every hand-off cost by making each transition automatic.

**Voice-first invoicing as the sticky differentiator:** Existing invoicing apps require form entry. After 10 hours on tools, the contractor speaks the job description rather than typing it. This is not a convenience feature — it is the elimination of the dread moment that causes invoice delays and cash flow gaps.

**Data moat:** Every call recording, job description, customer interaction, and payment history accumulates in RingDesk. By month 6, the contractor's business history lives exclusively in the product — switching cost is not a feature, it earns itself.

## Project Classification

- **Project Type:** Mobile application (iOS + Android) with cloud backend and AI telephony integration
- **Domain:** Field service management / SMB SaaS for solo trade operators
- **Complexity:** Medium — telephony orchestration, real-time push notifications, AI voice/NLP, Stripe payments, OCR for receipts
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

The North Star metric is **calls converted to paid jobs** — every AI-answered call that produces a job card and results in a payment represents the full value loop delivered.

| User Outcome | Metric | Target |
|---|---|---|
| Zero missed leads | AI call answer rate | ≥95% of inbound calls handled without failure |
| Accurate lead capture | Voicemail-to-job card accuracy | ≥90% of calls produce job card with correct name, number, service category |
| Fast invoicing | Invoice creation time | ≤90 seconds from job-complete tap to invoice sent |
| Faster payment collection | SMS payment link click-through | ≥60% of invoices paid via Stripe link within 7 days |
| Week-1 retention | Active after day 7 | ≥80% of trial users still active |
| Habit formation | Month-3 retention | ≥60% of paying customers active at day 90 |

**Defining the "aha" moment:** A contractor sees their first job card created from a call they didn't answer — within 72 hours of onboarding. This single event predicts trial-to-paid conversion more than any other signal.

**Qualitative success signal:** Customer review language that includes "cancelled my answering service" or "paid for itself in week one." This language in AppSumo reviews is the organic growth engine.

### Business Success

| Objective | Target | Timeline |
|---|---|---|
| MRR | $10,000 | Month 12–14 |
| AppSumo LTD units | 300–400 at $79 | Month 3–4 (launch window) |
| Trial-to-paid conversion | ≥25% | Ongoing |
| Monthly churn | ≤5% | Ongoing |
| NPS | ≥50 | At 90-day cohort survey |
| AppSumo refund rate | <5% | Required for continued listing |
| Infrastructure cost per customer | <$35/month | Required for ≥50% gross margin |

### Technical Success

| Requirement | Target |
|---|---|
| AI call answer rate | ≥95% across HVAC, plumbing, electrical scenarios |
| Job card accuracy | ≥90% correct extraction (name, phone, service type) |
| App availability | ≥99.5% uptime (measured monthly) |
| Call audio quality | Zero dropped or garbled calls in beta testing |
| Push notification delivery | ≥99% delivery within 10 seconds of call completion |
| Stripe payment success rate | ≥98% of initiated payment links reach payment screen |

### Measurable Outcomes

**Gate 1 — Technical validation (Beta, Week 7):**
- AI call answer rate ≥95% across 500+ test calls
- Voicemail-to-job accuracy ≥90%
- Invoice creation ≤90 seconds in user testing with 10 beta contractors
- Zero critical bugs (call drops, failed invoice sends, lost job cards) in 30 days

**Gate 2 — User validation (AppSumo launch, Week 12):**
- 10 beta users with ≥14 days active use; ≥7 would recommend
- ≥3 beta users cancelled a competing service as a result
- Week-1 trial retention ≥70%

**Gate 3 — Business validation (Month 4–5):**
- 50+ paying customers
- MRR ≥$2,500
- AppSumo refund rate <5%
- ≥10 unsolicited positive reviews

---

## Product Scope

### MVP — Minimum Viable Product

Five features. No exceptions. Scope creep on any single feature constitutes project failure.

**1. AI Call Answering**
A trade-aware AI voice agent answers every call the contractor can't. The AI introduces itself in the contractor's name, captures caller name, callback number, and service need in natural language, handles configurable FAQ responses (service area, rates, emergency availability), and closes with a friendly callback confirmation. All calls are recorded and transcribed.

**2. Voicemail-to-Job Card**
Every AI-handled call automatically creates a job card: customer name, callback number, problem description (LLM-extracted), call timestamp, call recording/transcript link. Cards appear in the mobile job queue with push notification. One-tap callback, one-tap schedule, one-tap archive. Repeat caller recognition pre-populates customer history.

**3. Voice-First Invoice Creation**
When a job is marked complete, the contractor speaks the job summary. RingDesk parses the description against the contractor's saved price list, auto-fills line items, generates a branded PDF, and sends a Stripe payment link to the customer via SMS. Invoice delivered in ≤90 seconds. Invoice tracking: Sent / Viewed / Paid / Overdue with 7-day auto-reminder.

**4. Job Expense Tracking**
Each job card has an expense log. Contractor photographs a supply house receipt; OCR extracts the total; amount is logged against the job after manual confirm. Invoice review screen shows job cost vs. invoice total for margin visibility. No accounting sync in MVP.

**5. Customer History Database**
Every call and job automatically builds a customer record: name, phone, address (if provided in call), complete job history, invoice history, lifetime spend. Caller ID matching on inbound calls surfaces history before callback. Search and filter by name, phone, trade type, recency.

### Growth Features (Post-MVP, Phase 2)

| Feature | Rationale for Deferral |
|---|---|
| QuickBooks / Xero export | Contractors use QB for year-end with accountant; not day-to-day need. Customer data must accumulate first. |
| Outbound re-engagement campaigns | Requires 60–90 days of customer history to be meaningful; building on empty database wastes infrastructure. |
| Google LSA lead integration | High-value but requires Google partnership and OAuth flows; Phase 2 complexity. |
| Scheduling / calendar with booking link | On-site booking requires availability windows and travel logic; first confirm call→job loop value. |
| Web dashboard ("office mode") | Mobile-only valid for MVP; web is secondary screen for contractors who want desk use. |

### Vision (Future, Phase 3+)

| Feature | Timing Trigger |
|---|---|
| Crew Mode at $129/month (1 office + ≤3 field) | When MVP reaches 500+ customers; natural upgrade path as solos hire. |
| Trade expansion (pest control, pool, appliance, landscaping) | After HVAC/plumbing/electrical model validated; same feature set, different AI training corpus. |
| Maintenance agreement platform | After re-engagement (Phase 2) proves AI-driven recurring revenue model. |
| Fine-tuned trade-specific AI models | As call volume exceeds 100K calls/month; training corpus creates defensible moat. |

---

## User Journeys

### Journey 1: Marcus — Solo HVAC Tech, Primary Success Path

**Opening scene:** Marcus, 38, suburban Texas HVAC contractor, $140K/year. He's mid-install on a mini-split at 11:30am. His phone buzzes.

**Rising action:** The push notification reads: "New job created — Jennifer R., says AC unit not cooling, called 2:17pm." Marcus didn't answer. He never heard it ring. The job card is already in his queue with Jennifer's number, her description, and a transcript of the AI's conversation. He finishes the install, calls Jennifer at 12:15pm. She books a same-afternoon visit.

**Climax:** Marcus completes Jennifer's job: bad capacitor, $95 service call + $85 labor + $47 parts. He taps "Complete Job" and says into his phone: "Replaced capacitor and contactor on Rheem 3-ton, service call ninety-five, labor eighty-five, parts forty-seven." RingDesk auto-fills the line items from his price list. He reviews the total ($227) and taps Send. Jennifer receives a text with a PDF and a Stripe payment link. She pays in 4 minutes while Marcus drives to his next job.

**Resolution:** Marcus has a database of 47 customers at 90 days. He cancels his answering service. His invoice-to-payment average drops from 45 days to 3 days.

**Capabilities revealed:** AI voice answering, push notification to contractor, voicemail-to-job card creation, voice invoice parsing, price list mapping, SMS invoice delivery, Stripe payment collection.

---

### Journey 2: Sofia — Solo Plumber, Emergency After-Hours Path

**Opening scene:** Sofia, 44, Pacific Northwest licensed plumber, emergency repair specialist. 11:08pm on a Tuesday. Sofia is already on a burst pipe call. Her phone rings three times.

**Rising action:** RingDesk answers. The AI: "Hi, you've reached Sofia's Plumbing. Sofia's on an emergency call right now — tell me what's going on and she'll call you right back." The caller describes a flooding kitchen, gives their address. The AI transcribes and creates the job card: "Leaking dishwasher supply line, flooding kitchen floor, urgent." Push notification reaches Sofia's phone even though she's on the job.

**Climax:** Sofia wraps her current job at 11:52pm. She reviews her queue. The emergency job card is at the top. She calls back. The customer hasn't found anyone else yet. Sofia quotes the emergency rate and books herself for midnight. This is a $900 job that would have gone to voicemail and then a competitor.

**Edge case — repeat caller:** Three months later, the same number calls. The AI recognizes the caller, greets them by name: "Hi, looks like you're calling Sofia's Plumbing — Sofia's on a job, tell me what you need." Sofia's callback screen shows the caller's full service history before she dials.

**Resolution:** Sofia's emergency call capture rate goes from ~50% (hits missed during jobs) to ~100%. She stops losing $600–1,500 jobs to competitors who answer faster.

**Capabilities revealed:** After-hours AI answering, emergency tone recognition in call summary, repeat caller recognition, customer history surfaced on callback, job card priority queue ordering.

---

### Journey 3: Darnell — Solo Electrician, First-Time Setup Path

**Opening scene:** Darnell, 51, master electrician, Atlanta, $180K/year. He currently uses Square for payments, relies on voicemail, and tracks jobs in a Google Sheet. He's not paying for an answering service — he just misses calls.

**Rising action:** Darnell watches a YouTube video from an HVAC contractor who switched from a $280/month answering service to RingDesk. Darnell doesn't pay for answering — but he recognizes the missed-call pain. He goes to the pricing page, sees the 14-day trial, and signs up.

**Onboarding sequence:** RingDesk provisions a local phone number. Darnell sets the AI greeting: "You've reached Darnell's Electric. I'm on a job right now — leave me your name and what you need." He enters his price list: service call $110, panel upgrade $85/hour, outlet install flat rate $125. Setup: 12 minutes.

**Forwarding setup:** Darnell sets his existing business number to forward to his RingDesk number after 3 rings. He doesn't have to publish a new number.

**First value moment (Day 2):** Darnell is on a panel upgrade. Three calls come in while he's in the breaker box. All three create job cards. He reviews them on his lunch break. Two are service calls; one is a commercial inquiry. He calls the commercial inquiry within 2 hours — they're still available. This becomes a $4,200 job.

**Invoice moment (Week 1):** Darnell marks a service call complete and tries voice invoicing for the first time. "Service call, replaced two outlets, one GFCI, ninety minutes labor at eighty-five per hour, one-twenty-seven fifty labor, parts forty dollars." The app parses correctly and fills the line items. He sends. The customer pays via link in 11 minutes.

**Resolution:** Darnell replaces his Google Sheet with RingDesk's job queue. His Square usage drops to zero within 60 days (invoice and payment handled in RingDesk). He never pays for an answering service because he never needed to.

**Capabilities revealed:** Call forwarding setup, onboarding price list configuration, AI greeting customization, voicemail-to-job for no-answering-service users, voice invoicing first use, job queue as operations hub.

---

### Journey 4: Contractor Account Setup Path (Admin Journey)

**Opening scene:** A newly signed-up contractor (Marcus, day 1) completes onboarding from their phone in 15 minutes.

**Setup sequence:**
1. Provision local phone number (auto-assigned based on area code)
2. Configure AI greeting: contractor name, business name, greeting message
3. Set FAQ responses: service area (yes/no for specific cities), emergency availability, rate range
4. Build price list: labor rates (standard, emergency), standard service items with prices
5. Enable call forwarding: RingDesk shows the number to forward to; contractor configures forwarding in their existing carrier settings

**Key admin capabilities:** Edit price list, update AI greeting/FAQ at any time, view/export customer database, manage invoice templates (logo, payment terms), set invoice reminder cadence, view call recording library.

**Capabilities revealed:** Account configuration, AI greeting management, FAQ configuration, price list CRUD, call recording access, invoice template settings, notification preferences.

---

### Journey Requirements Summary

| Capability Area | Journeys That Require It |
|---|---|
| AI call answering engine | 1, 2, 3, 4 |
| Voicemail-to-job card creation | 1, 2, 3 |
| Push notifications (real-time) | 1, 2, 3 |
| Job queue / management | 1, 2, 3, 4 |
| Repeat caller recognition | 2 |
| Customer history database | 2, 3 |
| Voice invoice parsing | 1, 3 |
| Price list management | 1, 3, 4 |
| Stripe SMS payment link | 1, 3 |
| Invoice tracking | 1, 3 |
| Receipt OCR / expense logging | 1 (implicit) |
| Account setup / onboarding | 3, 4 |
| Call recording/transcript access | 1, 2, 4 |

---

## Domain-Specific Requirements

### Telephony & Call Compliance

**Call recording consent:** One-party vs. two-party consent varies by state. The AI greeting must include a recording disclosure ("This call may be recorded") in all calls. The contractor is responsible for state-specific compliance; RingDesk must provide the technical mechanism.

**TCPA compliance:** Outbound SMS invoices require that the customer's phone number was provided voluntarily (which it was, via the inbound call). No cold outbound SMS is initiated — all SMS is in response to a customer-initiated contact.

**Number provisioning:** Local phone numbers are provisioned via Vapi.ai / Twilio. The contractor forwards their existing business number to their RingDesk number; RingDesk does not replace their primary business number in MVP.

### Payment Processing

**PCI-DSS compliance:** RingDesk never stores card data. All payment collection is via Stripe-hosted payment links. The app initiates a Stripe payment link (via Stripe API) and sends the URL via SMS. Card entry happens on Stripe's servers, not RingDesk's.

**Stripe Connect vs. standard:** MVP uses standard Stripe integration (contractor creates a Stripe account; RingDesk connects via OAuth). RingDesk does not hold funds. Funds go directly to the contractor's Stripe account.

**Invoice as legal document:** Invoices must include contractor's business name, service date, itemized line items, total, and payment link. These are PDF documents generated server-side.

### Mobile App Store Compliance

**iOS App Store:** No in-app purchase of the subscription itself in MVP (contractor subscribes via web). Apple's 30% fee does not apply if subscription is handled outside the app. Payment collection via Stripe link is a third-party payment link, not an in-app purchase — compliant.

**Android / Play Store:** Same approach as iOS. Subscription and invoice payment both happen outside Google's payment rail.

### Data Privacy

**Customer data:** Contractor owns their customer data. RingDesk stores it on behalf of the contractor. Contractor can export and delete customer records. Privacy policy must clearly state this.

**Call recordings:** Stored in cloud storage with encryption at rest. Accessible to the contractor only (not shared with other contractors or third parties). Retention policy: 2 years by default; contractor can delete.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**1. Trade-aware AI voice at solo-operator price point**
No existing AI call answering product is specifically trained on HVAC, plumbing, and electrical terminology and priced for solo operators. Generic AI receptionists (Rosie, Dialzara) handle caller intake but cannot understand "my Carrier unit is short-cycling" or "my P-trap smells like sewer gas" and cannot surface that context meaningfully in a job card. The innovation is not AI call answering per se — it is AI call answering with trade-domain context, at a price that doesn't require a 10-tech operation to justify.

**2. Voicemail-to-job as the bridge primitive**
Existing tools stop at the call. RingDesk's innovation is treating every AI-handled call as a job creation event — not a message, not a voicemail, not a lead in a CRM — a job card in the contractor's operational queue. This bridge between telephony and field service management is not built by any AI calling product today.

**3. Voice-first invoicing for trades**
Existing invoicing apps (Joist, Invoice Simple) are form-first. The insight that trade contractors would rather speak a job description than type it has not been acted on in the solo-operator invoicing market. The technical approach (LLM parsing + price list mapping + PDF generation + SMS delivery) is achievable with current technology but requires domain-specific price-list training per contractor.

### Market Context & Competitive Landscape

Three signals confirm the market is ready for this innovation:
1. Bizzen's organic adoption by solo contractors (3 of 35 surveyed) with no marketing — the consolidation story exists, the market just hasn't been served.
2. Clairvo reaching $1M ARR at $250/seat confirms AI voice for home services trades generates real revenue at the enterprise end of the market.
3. Yelp Smart Lead Reply at $30/month signals the mass market is accepting AI call handling — distribution channel (Yelp) is being commoditized, which opens space for a standalone product.

### Validation Approach

**AI voice quality:** Beta test with 10+ contractors before AppSumo launch. Contractors must find the AI voice professional enough to represent their business. If they would be embarrassed to have the AI answer for them, the product fails regardless of features.

**Voice invoicing adoption:** Track % of invoices created via voice vs. form input in beta. Target ≥60% voice adoption among active users by day 30. If <40%, investigate whether voice parsing accuracy or UX friction is the blocker.

**Voicemail-to-job accuracy:** Measure extraction accuracy (name, phone, service category) against 500+ test calls before launch. ≥90% accurate is the gate.

### Risk Mitigation

| Innovation Risk | Mitigation |
|---|---|
| AI voice quality embarrasses contractor | Vapi.ai + ElevenLabs voice testing before beta; contractor can preview and approve voice before going live |
| Voice invoice parsing misclassifies items | Price list fallback: show "unmatched" items for manual categorization; never drop a line item silently |
| Trade terminology gaps | Pre-load HVAC, plumbing, electrical terminology glossaries; allow contractor to add custom terms |
| Competitor launches solo-tier | Focus on data moat (call history, customer database); first to 500 customers wins the community flywheel |

---

## Mobile App Specific Requirements

### Project-Type Overview

RingDesk is a native mobile app (React Native or Flutter) with a cloud backend. The mobile app is the primary — and in MVP, the only — interface. The backend handles telephony orchestration, AI processing, invoice generation, and data storage. The mobile app surfaces the results.

The choice of React Native or Flutter over native (Swift/Kotlin) is justified by:
- Cross-platform from day one (iOS + Android)
- Smaller team requirement (single codebase)
- Adequate performance for the use case (no real-time video, no heavy graphics)
- Rich ecosystem for Stripe, push notifications, camera/OCR

### Technical Architecture Considerations

**Telephony stack:**
- Vapi.ai for telephony orchestration (AI call handling, number provisioning, forwarding)
- ElevenLabs for voice synthesis (contractor-branded voice)
- Deepgram for speech-to-text (call transcription)
- GPT-4o (or Claude Sonnet) for dialogue management and job card extraction

**Backend:**
- Node.js / TypeScript API server
- PostgreSQL for structured data (customers, jobs, invoices, price lists)
- S3-compatible object storage for call recordings, invoice PDFs, receipt photos
- Stripe for payment link generation and webhook handling
- Push notifications via Firebase Cloud Messaging (FCM) / APNs

**AI pipeline (per call):**
1. Vapi.ai receives inbound call
2. ElevenLabs voice plays configured greeting
3. Deepgram transcribes caller speech in real time
4. GPT-4o orchestrates dialogue (FAQ responses, information capture)
5. On call end: LLM extracts structured job card data from transcript
6. Job card written to database → push notification sent to contractor

**Voice invoice pipeline:**
1. Contractor taps "Complete Job" and speaks description
2. Mobile app records audio → sends to Deepgram for transcription
3. Backend LLM maps transcript to price list items
4. Auto-filled line items returned to mobile for review
5. Contractor reviews/adjusts → confirms
6. PDF generated server-side
7. Stripe payment link created
8. SMS sent to customer with PDF + link

### Platform Requirements

| Platform | Minimum Version | Priority |
|---|---|---|
| iOS | 15.0+ | P1 |
| Android | 10+ (API 29+) | P1 |
| iPad / Android tablet | MVP out of scope | Phase 2 |
| Web | MVP out of scope | Phase 2 |

### Device Permissions Required

| Permission | Purpose | Required |
|---|---|---|
| Microphone | Voice invoice recording | Required |
| Camera | Receipt photo for OCR | Required |
| Push notifications | New job card alerts | Required |
| Contacts | Optional: map caller to contact | Optional (Phase 2) |
| Background app refresh | Push notification delivery | Required (iOS) |

### Offline Behavior

**MVP offline scope (minimal):** RingDesk requires connectivity for all AI-dependent features (call answering, voice invoicing). Offline behavior:
- Job cards cached locally; contractor can review existing jobs without connectivity
- Invoice drafts saved locally if submission fails; auto-submitted when connectivity restores
- Push notifications delivered by APNs/FCM regardless of app state

### Implementation Considerations

**State management:** Job queue state must be real-time synchronized. When a new job card is created by the backend (from an AI call), the mobile app must update the job queue within 10 seconds without requiring the user to manually refresh. Use WebSocket or push notification + optimistic update pattern.

**Onboarding optimization:** Onboarding must be completable in under 15 minutes on a phone without a laptop. All setup (phone number provisioning, AI greeting, price list, forwarding instructions) must work within the mobile app.

**Call forwarding UX:** RingDesk cannot programmatically set call forwarding on the contractor's carrier. The app must provide clear, carrier-specific instructions (AT&T, Verizon, T-Mobile) for how to set conditional call forwarding. This is a known friction point; a future premium tier could use a carrier integration to automate this.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the product must generate real payments (from real customers to real contractors) during the beta period. This is not a prototype or wireframe test; it is a live service with real telephony, real invoices, and real Stripe transactions. The 10 beta contractors are running their actual businesses on it.

**Resource Requirements:** 1–2 mobile engineers (React Native/Flutter), 1 backend engineer (Node.js), 1 AI/integrations engineer (Vapi.ai, Deepgram, LLM), part-time PM/founder. No dedicated design resource in MVP — use proven mobile UI patterns.

**Build timeline:** 6–8 weeks to beta (10 contractors), 10–12 weeks to AppSumo launch.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo contractor misses a call → AI answers → job card created → contractor calls back → job booked
- Solo contractor completes job → speaks invoice → invoice sent → customer pays via SMS link
- Repeat customer calls → AI recognizes number → contractor sees history before callback
- Contractor photographs supply house receipt → expense logged against job

**Must-Have Capabilities:**
1. AI call answering with trade-aware dialogue
2. Automated job card creation from every call
3. Real-time push notification on job card creation
4. Voice-to-invoice pipeline with price list mapping
5. Stripe SMS payment link generation and delivery
6. Receipt photo OCR and expense logging
7. Customer history database (auto-built, no manual entry)
8. Call recording storage and access
9. Onboarding: number provisioning, greeting config, price list setup
10. Invoice status tracking (Sent / Viewed / Paid / Overdue) with auto-reminder

**Explicit MVP exclusions (enforced hard):**
- No web dashboard
- No scheduling / calendar
- No QuickBooks sync
- No multi-user / crew mode
- No outbound campaigns
- No Android tablet / iPad
- No Google LSA integration

### Post-MVP Features

**Phase 2 (Months 4–9): Deepen the loop**
- QuickBooks / Xero export (year-end tax reporting; request from beta users will confirm timing)
- Outbound re-engagement AI calls/texts (requires 90 days of customer history to be useful)
- Scheduling / availability calendar with customer-facing booking link
- Google LSA lead card creation (auto-job-card from Google Local Services leads)
- Web dashboard for contractors who want a larger screen at home

**Phase 3 (Months 9–18): Expand the audience**
- Crew Mode at $129/month: 1 office + ≤3 field techs, job assignment, dispatch view
- Trade vertical expansion: pest control, pool service, appliance repair, landscaping (same feature set, new AI training corpus)
- Fine-tuned trade-specific AI models using accumulated call data
- Maintenance agreement platform (AI-driven annual service reminder and renewal)

### Risk Mitigation Strategy

**Technical Risks:**
- *AI voice quality fails contractor acceptance test:* Mitigation — test 3+ voice synthesis providers (ElevenLabs, PlayHT, Resemble) before committing. Contractor approval of their AI voice before going live is a hard requirement.
- *LLM hallucinations in job card extraction:* Mitigation — structured output format with confidence scoring; low-confidence extractions flagged for contractor review rather than auto-filed.
- *Call transcription accuracy in noisy environments (job site, truck):* Mitigation — test Deepgram vs. AssemblyAI vs. Whisper on trade-site audio conditions; select highest accuracy for background noise.

**Market Risks:**
- *Bizzen launches a solo tier before RingDesk:* Mitigation — AppSumo launch by week 12 establishes brand presence; focus on community flywheel (trade Facebook groups) where Bizzen has no presence.
- *Rosie AI adds invoicing:* Mitigation — data moat (call history + customer database) makes switching cost real by month 3; first-mover on trade-specific AI voice.

**Resource Risks:**
- *AI/telephony cost exceeds projections:* Mitigation — cost model per customer: Vapi.ai ~$0.05/min × estimated 150 min/month = $7.50/customer; ElevenLabs ~$2/month; storage ~$1/month; total ~$12–15/customer. At $79/month subscription, gross margin ~83% — buffer exists.
- *Build takes longer than 8 weeks:* Mitigation — use Vapi.ai's pre-built call orchestration (not custom telephony stack); use Stripe's pre-built payment link API; focus custom build on the mobile app UX and LLM integration only.

---

## Functional Requirements

### Call Answering & Lead Capture

- FR1: Contractor can configure an AI call answering agent with custom greeting text, business name, and callback message
- FR2: Contractor can configure up to 10 FAQ responses (service area, rates, emergency hours) that the AI delivers during calls
- FR3: The AI agent answers all inbound calls to the contractor's RingDesk number within 3 rings when the contractor does not answer
- FR4: The AI agent captures caller name, callback number, and service description in natural language during the call
- FR5: Every AI-handled call is recorded with full audio and transcription stored in the contractor's account
- FR6: The AI agent delivers a closing message confirming the contractor will call back
- FR7: Contractor can preview and approve the AI voice and greeting before activating

### Job Card Management

- FR8: Every AI-handled call automatically creates a job card with extracted customer name, callback number, service description, call timestamp, and transcript link
- FR9: Contractor receives a push notification within 10 seconds of a new job card being created
- FR10: Contractor can view all job cards in a sortable queue (by time, status, trade type)
- FR11: Contractor can update job card status (New → Scheduled → In Progress → Complete → Archived)
- FR12: Contractor can add notes to any job card at any time
- FR13: Contractor can tap-to-call a customer directly from a job card
- FR14: Contractor can archive or delete a job card
- FR15: When an inbound call matches an existing customer's phone number, the job card automatically links to that customer's history

### Voice Invoice Creation

- FR16: Contractor can initiate invoice creation by tapping "Create Invoice" on a completed job card and speaking a description
- FR17: The app transcribes spoken job description and maps service items and labor to the contractor's price list
- FR18: Contractor can review and edit all auto-filled invoice line items before sending
- FR19: Contractor can manually add line items to any invoice
- FR20: The app generates a branded PDF invoice including contractor business name, job description, itemized line items, total, and payment link
- FR21: Contractor can send the invoice to the customer via SMS with an embedded Stripe payment link
- FR22: Contractor can optionally send the invoice via email (alternative to SMS)
- FR23: Invoice status updates automatically (Sent → Viewed → Paid) based on Stripe webhook events
- FR24: Contractor receives a push notification when a customer views or pays an invoice
- FR25: Invoices with unpaid status automatically send a reminder SMS to the customer after 7 days (configurable)

### Price List Management

- FR26: Contractor can create and name a personal price list with service items, labor rates, and flat-rate prices
- FR27: Contractor can define a standard labor rate and an emergency/after-hours labor rate
- FR28: Contractor can edit, deactivate, or delete any price list item
- FR29: Price list items are suggested automatically during voice invoice creation based on match with spoken description

### Expense Tracking

- FR30: Contractor can log an expense against any job card by photographing a receipt
- FR31: The app extracts the total amount from the receipt photo via OCR and presents it for contractor confirmation before saving
- FR32: Contractor can manually enter or edit the extracted expense amount
- FR33: Each job card shows total expenses logged vs. invoice total, displaying job margin
- FR34: Contractor can view all expenses logged against a job in the job card detail view

### Customer History Database

- FR35: Every caller whose number has been seen before is recognized and their history surfaced before the contractor makes a callback
- FR36: Contractor can view a customer profile showing: contact info, all past job cards, all past invoices, total lifetime spend, and notes
- FR37: Contractor can search the customer database by name, phone number, or service type
- FR38: Contractor can manually add or edit customer contact information
- FR39: Contractor can add free-form notes to a customer profile

### Account & Onboarding

- FR40: New contractor accounts are provisioned with a local phone number based on their area code during onboarding
- FR41: Onboarding provides carrier-specific instructions for setting up conditional call forwarding to the RingDesk number
- FR42: Contractor can upload their business logo for use on invoice PDFs
- FR43: Contractor can connect their Stripe account via OAuth during onboarding or at any time in settings
- FR44: Contractor can view their call recording library with search by date and customer name
- FR45: Contractor can export customer data in CSV format

### Payments

- FR46: Stripe payment link is generated and embedded in every invoice SMS automatically
- FR47: Contractor receives notification within 60 seconds of a customer completing payment
- FR48: Payment history is recorded against the customer profile and job card

---

## Non-Functional Requirements

### Performance

- **Call answer latency:** AI agent must answer inbound calls within 3 rings (≤15 seconds). First AI audio response must play within 2 seconds of call connect.
- **Push notification delivery:** Job card creation push notification delivered within 10 seconds of call completion in 99% of cases.
- **Invoice creation pipeline:** From voice recording submission to invoice-ready-to-send ≤30 seconds (exclusive of contractor review time).
- **App UI responsiveness:** All tap interactions produce visible feedback within 200ms. Job queue loads within 2 seconds on LTE connection.
- **PDF generation:** Invoice PDF generated and ready for SMS delivery within 15 seconds of contractor tapping "Send."

### Security

- **Payment data:** RingDesk never stores card numbers, CVVs, or bank account data. All payment collection via Stripe-hosted links. Stripe handles PCI-DSS compliance.
- **Call recordings:** Stored encrypted at rest (AES-256) in cloud object storage. Accessible only to the account owner contractor. Transmission encrypted (TLS 1.2+).
- **Customer data:** Encrypted at rest in database. No cross-contractor data exposure. Soft-delete model (data retained for 30 days after deletion before hard removal).
- **Authentication:** JWT-based session tokens with 30-day expiry. Biometric login (Face ID / fingerprint) supported on mobile. No SMS-based 2FA in MVP (password + biometric is sufficient for target user base).
- **API:** All API endpoints authenticated. Rate limiting applied to prevent abuse (max 100 req/min per contractor account).

### Reliability

- **Uptime:** Backend API and telephony infrastructure target ≥99.5% monthly uptime (≤3.6 hours downtime/month). AI call answering is the critical path — telephony failures directly cost contractors revenue.
- **Call recording durability:** Call recordings stored in object storage with ≥99.999999999% (11 nines) object durability via S3-compatible service. Recordings are the contractor's business record.
- **Invoice delivery:** If SMS delivery fails, app surfaces error to contractor immediately and provides fallback (email or retry). Invoice data is never lost on delivery failure — it remains in draft state.
- **Data backup:** Database backed up daily with 30-day retention. Point-in-time recovery to within 1 hour.

### Scalability

- **Initial target:** Support 500 concurrent contractor accounts in MVP. Each account generates an average of 150 AI-handled calls/month.
- **Call volume:** Architecture must support 75,000 AI-handled calls/month at 500 accounts without degradation.
- **Growth planning:** At 1,000 accounts (Year 1 goal), call volume doubles to 150,000/month. Backend and telephony infrastructure must scale horizontally without code changes.
- **Storage growth:** Assume 15 MB per call recording × 150 calls/month × 500 accounts = ~1.1 TB/month storage growth. Object storage must scale without operational overhead.

### Integration

- **Stripe:** Stripe Connect for contractor onboarding; Stripe payment links for invoice collection; Stripe webhooks for payment status updates. Must handle Stripe API version changes without breaking payment flow.
- **Vapi.ai / Twilio:** Telephony provider must support conditional call forwarding from contractor's existing number. Webhook integration for call completion events. Provider redundancy: if Vapi.ai has an outage, fallback to Twilio direct within 30 minutes.
- **Deepgram / Whisper:** Speech-to-text for call transcription and voice invoice recording. Provider must support async transcription for call recordings and real-time transcription for voice invoice input.
- **ElevenLabs:** Voice synthesis for AI agent. Must support custom voice cloning (Phase 2) and multiple voice options in MVP. API latency must support real-time call response (<500ms synthesis latency for mid-call responses).

---

## Document History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | Root (Automated Pipeline) | Full PRD created from product brief (2026-12-07) + market research (2026-12-07) + shortlisted idea (2026-10-26, score 82/105) |

**Input sources:**
- Product Brief: `_bmad-output/planning-artifacts/brief-ai-solo-contractor-phone-invoicing.md`
- Market Research: `_bmad-output/planning-artifacts/market-research-ai-solo-contractor-phone-invoicing.md`
- Shortlisted Idea: `ideas/shortlisted/ai-phone-answering-invoicing-solo-contractors.md`

**Next step:** Architecture creation (`create-architecture` workflow) using this PRD as the foundation.
