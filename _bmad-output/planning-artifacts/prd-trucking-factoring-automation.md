---
stepsCompleted: [1, 2, 2b, 2c, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
inputDocuments:
  - ideas/shortlisted/trucking-owner-operator-factoring-automation.md
  - _bmad-output/planning-artifacts/market-research-trucking-factoring-automation.md
  - _bmad-output/planning-artifacts/brief-trucking-factoring-automation.md
workflowType: 'prd'
date: '2026-12-31'
author: Root
classification:
  projectType: mobile_saas
  domain: fintech_trucking
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document — FactorFast

**Author:** Root
**Date:** 2026-12-31
**Status:** Complete

---

## Executive Summary

FactorFast is a mobile-first factoring automation tool for US trucking owner-operators. It eliminates the highest-friction daily administrative task in owner-operator trucking: assembling and submitting factoring packets (Rate Confirmation + Bill of Lading + Proof of Delivery) to get paid after each delivered load.

Today, 762,000+ single-truck operators and 200,000+ micro-fleet carriers spend 20–45 minutes per load on manual data re-entry into their factoring company's portal, assembling three-document packets, and submitting before daily funding cutoffs. The industry's 12–18% invoice discrepancy rate means 1–3 rejections per operator per month, each causing a 1–2 day funding delay — directly blocking the ability to book the next load. No standalone, factoring-first tool solves this at a price accessible to solo operators.

FactorFast occupies that gap: photograph three documents → AI extracts all fields → validates the packet for consistency errors → 1-tap submit to any of the top 8 factoring companies. Photo to funded, in under 60 seconds. The core MVP targets RTS Financial, OTR Solutions, and Apex Capital via direct API integration, with smart portal automation as fallback.

**Market opportunity:** 240,000–340,000 regularly factoring US owner-operators with no clean factoring automation tool at $29/mo. Year-1 SOM of 500–2,000 users = $174K–$1.18M ARR. The $25.4B global freight factoring market grows at 7.4% CAGR through 2033.

**Pricing:** $29/mo (Solo: 1 truck) / $49/mo (Fleet: up to 5 trucks). LTD: $99/$149 marketed directly in trucking communities.

### What Makes This Special

FactorFast is the only factoring-first tool at an accessible price point with multi-factor portability and pre-submission packet validation. Three distinct differentiators create defensible value:

1. **Multi-factor portability**: Connects to any of the top 8 factoring companies. Factor-company apps are intentionally locked to a single factor — this portability is structurally impossible for them to replicate.

2. **Pre-submission error prevention**: Validates packet consistency before submission, targeting the 12–18% discrepancy rate that generates rejection delays. Competitors do not validate before submission — errors surface only after the factor reviews and rejects.

3. **Factoring-first UX**: The app opens to "submit your load." First-time setup is 5 minutes. Full TMS platforms (Freightline, Fleetchart, MorPro) treat factoring as a secondary feature; FactorFast treats it as the entire product.

## Project Classification

- **Project Type:** Mobile SaaS (iOS + Android, React Native or Flutter)
- **Domain:** Fintech / Trucking Operations
- **Complexity:** Medium — financial credential handling, third-party API integrations, document AI extraction, compliance around financial data
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

The primary user success signal is an owner-operator who submits 3+ loads in their first week and receives funding within 24 hours on all three. That operator will not churn.

| Metric | Target | Measurement |
|--------|--------|-------------|
| Submission time per load | <3 minutes (from 20–45 min baseline) | App timer: first document capture to submission confirmation |
| Rejection rate | <2% of submitted loads rejected (from 12–18% industry baseline) | Factor API rejection callbacks vs. total submissions |
| Same-day cutoff miss rate | <1% of loads miss same-day funding cutoff | Submission timestamp vs. factor cutoff time by timezone |
| 7-day retention after first submission | >75% | Users who submit ≥1 load in Week 2 / users who submitted in Week 1 |
| NPS from active users | >60 | In-app survey at Day 30 |
| AI extraction accuracy | >90% field-level accuracy on real documents | Manual audit of 100 randomly sampled submissions |

### Business Success

**Month 3 (Beta → Launch):**
- 50 paying users (mix of LTD and monthly subscriptions)
- ≥2 factoring companies with live direct API integration
- Zero funding delays caused by FactorFast submission errors (trust metric)
- Median time from account creation to first successful submission: <15 minutes

**Month 8 (Growth):**
- 200 paying users; $7,000–$10,000 MRR
- LTD launch complete: 200–500 purchases at $99/$149
- TruckersReport.com forum thread with 50+ organic endorsement replies
- ≥1 factoring company officially recommending FactorFast to new carriers

**Month 18 (Scale):**
- 500+ paying users; $15,000–$25,000 MRR
- Word-of-mouth as dominant acquisition channel (>60% of new signups from referrals)
- IFTA upsell at $10/mo generating secondary MRR
- Clear path to $50K MRR via fleet pricing expansion

### Technical Success

- AI field extraction achieves >90% accuracy across the top 3 broker document formats (CH Robinson, Echo, Coyote)
- Factoring packet submitted to factor API within 10 seconds of user tapping Submit
- Zero duplicate submissions to factoring companies under any failure scenario
- Factor credentials stored encrypted at rest; no credentials appear in logs or error messages
- 99.5% uptime for submission pipeline during peak hours (8 AM – 3 PM Eastern weekdays)

### Measurable Outcomes

The MVP is validated and ready for growth investment when ALL of the following are true:
1. 50 paying users with ≥20 submitting 3+ loads per week for 30 consecutive days
2. <2% rejection rate on loads submitted through FactorFast
3. >70% of users who submit a first load are still active at Day 30
4. $1,500+ MRR or $15,000+ in LTD revenue

---

## Product Scope

### MVP — Minimum Viable Product

The MVP delivers the complete factoring packet workflow end-to-end. No feature is optional if it's part of the core submission flow; partial delivery creates a worse experience than the status quo.

**Core capabilities:**
1. **AI Document Capture and Extraction** — Photo or PDF upload for Rate Confirmation, BOL, and POD; AI extracts all load fields with confidence scoring; manual correction UI for uncertain extractions
2. **Pre-Submission Packet Validation** — Cross-document consistency checks (trip number, rate amount, delivery address, signature presence); clear error presentation before submission
3. **Factoring Company Integrations** — Direct API submission to RTS Financial, OTR Solutions, Apex Capital; portal automation fallback for factors without public APIs; encrypted credential storage
4. **Load Dashboard and AR Tracking** — Load list with status, funding amount, expected funding date, total pending AR; rejection detail view
5. **Account Setup and Factor Connection** — MC/DOT number capture, factor account connection wizard, truck profile, 5-minute onboarding target

**Pricing tiers in MVP:**
- Solo Monthly: $29/mo (1 truck, unlimited loads)
- Fleet Monthly: $49/mo (up to 5 trucks, centralized AR dashboard)
- Solo LTD: $99 one-time
- Fleet LTD: $149 one-time

### Growth Features (Post-MVP, Phase 2)

- IFTA fuel tax automation ($10/mo add-on): pulls mileage from load records → generates quarterly IFTA report
- Driver mobile app: drivers capture and submit documents directly from their phone on the receiver's dock
- Factor fee analytics: 90-day factoring fee comparison vs. platform averages
- Expanded factor integrations: Thunder Funding, TBS Factoring, eCapital, Bobtail (factors 4–8)
- QuickBooks / accounting integration for fleet owners

### Vision (Phase 3+)

- Fleet tier expansion (up to 25 trucks) with centralized AR dashboard
- Dispatch service tier / white-label for agencies managing 10–50 owner-operators
- Factor partnership program: formalized agreements with RTS, OTR, Apex to recommend FactorFast to new carriers
- Profitability per lane: load revenue minus fuel, factoring fees, and operating costs
- Embedded financial products using load history (fuel advances, maintenance financing)

**Explicitly deferred from MVP (scope boundary):**
- IFTA fuel tax automation
- Load profitability calculator
- Dispatch board / load booking
- Multi-driver submission from driver's own phone
- QuickBooks / accounting integration
- Factor fee comparison dashboard
- Fuel optimization / route suggestions
- Non-US carrier support

---

## User Journeys

### Journey 1 — Marcus, Solo Owner-Operator (Primary ICP, Success Path)

Marcus, 42, runs a single dry van under his own MC authority. He grosses $190,000–$220,000 per year, factors 100% of his 3–4 weekly loads through RTS Financial, and spends 30–40 minutes per delivery submitting his factoring packet from a truck stop. Last month he got two rejections: one for a trip number discrepancy (grabbed the wrong rate-con version), one for a missing consignee signature on the POD. Each cost him a day of funding.

**Opening:** Marcus posts on TruckersReport: "anyone know a faster way to do factoring submissions?" A reply mentions FactorFast with a referral link. He checks: does it support RTS Financial? It does. He watches the 90-second demo. Price is $99 LTD. He recognizes $99 vs. $348/year and signs up.

**Setup:** FactorFast asks for his RTS Financial login and his MC number. Under 5 minutes. He's prompted to submit his first load.

**Aha Moment:** Marcus photographs his rate-con, BOL, and POD. The app shows extracted fields in a review screen — he scans it in 10 seconds, everything looks right. He taps Submit. Total time: 2 minutes and 14 seconds. He closes his phone and books his next load.

**Day 14:** Marcus has submitted 8 loads without a rejection. FactorFast caught one mismatch (rate-con vs. BOL trip number) before submission — he corrected it and submitted clean. He posts on TruckersReport endorsing the tool.

**Journey requirements revealed:** Camera capture, PDF upload, AI extraction with review screen, pre-submission validation with field-level correction, direct RTS Financial API submission, submission confirmation, load status dashboard.

---

### Journey 2 — Marcus, Error Recovery Path

Three weeks in, Marcus tries to submit a load from a small broker whose rate-con is a hand-annotated fax scan. The AI extraction flags 3 fields with low confidence: consignee zip code, agreed rate, and trip number.

**Opening:** Marcus sees a yellow "review required" screen showing three fields with confidence warnings. The extracted rate reads "$1,850" but should be "$1,950" — a common OCR error on degraded documents.

**Action:** Marcus taps each flagged field and types corrections directly on the review screen. No re-photographing needed. He taps Submit. The corrected packet reaches RTS Financial cleanly.

**Resolution:** Marcus is funded the same day. He recognizes this workflow as still faster than the old manual entry process, even on a bad document.

**Journey requirements revealed:** Confidence scoring per field, in-line field editing without re-capture, manual override for all extracted fields, clear visual distinction between high-confidence and flagged fields.

---

### Journey 3 — Diane, Micro-Fleet Owner (Secondary ICP)

Diane, 51, owns 3 dry vans and factors through OTR Solutions. Each driver texts her photos of their documents and she does all three submissions daily — 90 minutes of admin every delivery day. She needs multi-driver visibility: who submitted, who's funded, what's pending.

**Opening:** Diane discovers FactorFast via a Facebook trucking group post. She needs it to work for 3 trucks and show her a combined AR view. She signs up for the Fleet tier ($49/mo).

**Setup:** Diane adds 3 truck profiles and links her OTR Solutions credentials. She adds her two drivers' MC numbers.

**Daily Use:** Each morning Diane opens FactorFast to a Fleet dashboard showing: Driver 1's Tuesday load — submitted, pending funding; Driver 2's Monday load — funded $2,100; Driver 3's load — draft (documents not yet uploaded). She sees $4,350 total funded this week and $2,200 pending.

**Pain Resolved:** Diane's 90-minute daily admin block drops to 10 minutes. The dashboard replaces her mental tracking of which driver's load is in what state.

**Journey requirements revealed:** Fleet account with multiple trucks, centralized AR dashboard showing all trucks, truck-level load status visibility, multi-driver submission workflow (each truck's loads tracked independently).

---

### Journey 4 — New User Onboarding (Activation Path)

A new FMCSA registrant, Carlos, just got his MC authority and signed up for his first factoring arrangement with Apex Capital. He downloads FactorFast from the App Store after seeing a YouTube demo.

**Opening:** Carlos lands in a clean onboarding flow. FactorFast asks: (1) Which factoring company do you use? He selects Apex Capital from a list. (2) Enter your Apex login credentials. (3) Enter your MC number. Done — 4 minutes.

**First Load:** Carlos photographs his first ever rate-con. The AI extraction shows all fields — he doesn't know what a "trip number" is yet, but FactorFast shows him the extracted value with a tooltip explaining what it is. He completes his first submission with zero errors.

**Activation moment:** Carlos gets a push notification: "Your load to Chicago has been received by Apex Capital. Expected funding: tomorrow by 3 PM."

**Journey requirements revealed:** Factor selection from a list during onboarding, tooltip/contextual help on extracted fields, push notification for submission confirmation and funding status updates, educational onboarding for first-time users.

---

### Journey Requirements Summary

| Capability | Required By |
|-----------|-------------|
| Camera capture for 3 document types | Marcus J1, J2, Carlos J4 |
| PDF upload support | All journeys |
| AI field extraction with confidence scoring | Marcus J1, J2, Carlos J4 |
| In-line field correction without re-capture | Marcus J2, Carlos J4 |
| Cross-document consistency validation | Marcus J1 (trip number catch) |
| Pre-submission error flagging with explanation | Marcus J1, J2 |
| Direct factor API submission (RTS, OTR, Apex) | Marcus J1/J2, Diane J3, Carlos J4 |
| Submission confirmation with factor reference | Marcus J1, Carlos J4 |
| Push notifications (submission + funding) | Carlos J4 |
| Load status dashboard (Solo) | Marcus J1 |
| Fleet AR dashboard (multi-truck) | Diane J3 |
| Multi-truck account management | Diane J3 |
| Factor account connection wizard | All journeys |
| Contextual help / tooltips on fields | Carlos J4 |
| Rejection detail view | Marcus J2 (error awareness) |

---

## Domain-Specific Requirements

### Financial Credential Handling

FactorFast stores factoring company login credentials on behalf of users to enable automated submission. This is the highest-risk surface area.

- Factor credentials must be stored encrypted at rest using AES-256; never stored in plaintext in any database, log, or error message
- Credentials must be transmitted only over TLS 1.2+ connections
- Credential access must be scoped to the authenticated user only — no cross-account visibility
- Password entry fields must mask input; no autocomplete or clipboard logging
- If a factor's API session token expires, the system must refresh it transparently without prompting the user to re-enter credentials mid-submission
- Users must be able to revoke stored credentials and re-enter them at any time

### Financial Data Compliance

- Load financial data (rates, AR balances) is sensitive commercial information; treat it with the same access controls as credential data
- PII collected (name, MC number, DOT number, truck VIN) must comply with CCPA for California-resident users
- Data retention policy: load records retained for 7 years minimum to match commercial trucking audit requirements; users cannot permanently delete submission records (can archive)
- FMCSA-regulated entities (carriers with active MC authority) expect document records to be available during audits; the app's load history must be exportable in PDF or CSV format

### Factor API Integration Compliance

- RTS Financial, OTR Solutions, and Apex Capital all require carrier authorization before API access; FactorFast must implement the carrier-authorization handshake for each factor before launch
- Factor API rate limits must be respected; submission queue must implement exponential backoff on rate-limit errors, never retrying at a frequency that risks account suspension
- Factor API terms of service prohibit storing factor-side invoice data beyond what's needed for status display; compliance check required before each new factor integration

### Trucking Document Standards

- Rate Confirmations, Bills of Lading, and Proofs of Delivery follow industry-standard field layouts from major brokers (CH Robinson, Echo, Coyote, XPO, TQL); extraction models must be trained or validated on documents from at least the top 5 brokers by US market share before launch
- POD delivery signature: FMCSA requires a consignee signature for a valid delivery confirmation; the validation engine must reject packets where the POD signature field is absent or illegible
- Handwritten annotations are common on BOLs (weight changes, partial deliveries); the extraction engine must handle partially handwritten documents without full failure

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**1. Pre-submission packet validation** — No existing tool validates cross-document consistency before the factoring company sees the submission. The industry's 12–18% discrepancy rate is treated as a cost of doing business. FactorFast's validation engine — matching trip numbers, rate amounts, delivery addresses, and POD signatures across three documents before submission — is a genuinely novel capability at this price point.

**2. Multi-factor portability via abstraction layer** — Building a unified submission interface that maps to the distinct data models of 8+ factoring companies (each with different field names, formats, and authentication schemes) requires a normalization layer that no existing consumer product has implemented. This is the technical moat.

**3. Photo-to-submit in <60 seconds** — The measurable, demoable promise is differentiating because it's verifiable on the first use. It reframes the product as a time-saving habit, not a software tool.

### Market Context

The closest technical analog is Plaid (financial account aggregation) — FactorFast is "Plaid for factoring companies," normalizing access to a fragmented set of financial intermediaries. Unlike Plaid, the target user is non-technical and mobile-primary; the abstraction must be invisible to users.

Datatruck (AI document platform, $12M Series A, January 2026) targets 5–50 truck fleets with an enterprise-tier TMS. Their AI document extraction is the same underlying technology but positioned at a different segment and price point. FactorFast can reference Datatruck's publicly disclosed extraction accuracy benchmarks as a credibility floor.

### Validation Approach

- **MVP validation of AI extraction accuracy**: Manual audit of 100 submissions at Month 1; target >90% field-level accuracy. If below 85%, delay growth investment and prioritize extraction model improvements.
- **Validation of multi-factor integration**: Live end-to-end submissions tested against each factor's sandbox environment before launch; if no sandbox is available, controlled live submission with beta users on a designated test load.
- **Validation of time savings**: In-app timer from first document capture to submission confirmation. Report average submission time to users on their monthly summary.

### Risk Mitigation

- **Factor API access revoked**: If a factor revokes API access, fall back to portal automation within 24 hours; no user disruption. Maintain active relationships with factor developer programs.
- **AI extraction fails on novel document format**: Every extraction result is presented in a review screen before submission — users catch extraction failures; the system never submits without user review.
- **OCR accuracy on degraded documents**: Confidence scoring + flagging for uncertain fields is the user-facing mitigation; on the backend, ensemble models (vision LLM + traditional OCR) reduce failure rates on physically degraded documents.

---

## Mobile SaaS Specific Requirements

### Project-Type Overview

FactorFast is a mobile-first SaaS product targeted at a non-technical user base (truck drivers, small fleet owners) who complete the core workflow on their phone in a truck cab or at a truck stop. The mobile experience is not a companion to a web app — it is the primary product. Web access is a Phase 2 convenience feature for fleet owners (Diane's use case), not an MVP requirement.

### Platform Requirements

- **iOS**: iOS 15+ (covers 97%+ of active iPhones as of 2026)
- **Android**: Android 11+ (covers 85%+ of active Android devices as of 2026)
- **Device permissions required**: Camera (document capture), push notifications (submission + funding status), internet access, local storage (draft documents)
- **Offline behavior**: Users in rural areas may have poor connectivity; the app must support offline document capture and draft saving, with submission queued automatically when connectivity is restored
- **Single-handed operation**: Core capture and submission flow must be operable with one hand while standing at a truck cab; no gestures requiring two hands in the critical submission flow

### Authentication Model

- Email + password authentication for account creation
- Biometric authentication (Face ID / fingerprint) for returning users to minimize login friction
- Session tokens with 30-day expiry; transparent refresh without re-login
- Password reset via email verification
- No SSO/OAuth for MVP (target users are non-technical; Google/Apple sign-in adds friction on first use)

### Data Architecture Considerations

- Load data, document images, and submission history stored server-side (not device-only); users expect their history to survive a phone upgrade
- Document images stored encrypted at rest in cloud object storage; never stored in device photo library unless user explicitly exports
- Factor credentials stored in a separate encrypted vault, not in the same database as load data

### Tenant Model

- Solo tier: single-user, single-truck account
- Fleet tier: single owner account with up to 5 truck sub-profiles; all trucks share the same factor connections
- No multi-user login for Fleet MVP (the owner manages all submissions); driver submission from driver's own phone is Phase 2

### Push Notification Requirements

- Submission confirmation (immediate, on submission)
- Factor funding notification (when factor marks load as funded)
- Rejection notification with reason (when factor rejects submission)
- Cutoff warning (if a submitted load is not yet confirmed and the factor's daily cutoff is within 60 minutes)

### App Store Considerations

- Both App Store and Google Play require in-app purchase compliance for subscription billing; use RevenueCat or native StoreKit / Billing Library for subscription management
- LTD (one-time purchase) can be delivered via in-app purchase or web-only checkout to avoid App Store commission on LTD revenue; web checkout for LTD is preferred

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the minimum that proves willingness to pay and delivers measurable time savings on real loads. The product must handle the full submission workflow end-to-end for at least 3 factoring companies before it can claim its core value proposition. A partial workflow (capture + validate, but no direct submission) is not a viable product.

**MVP Team:** 1 mobile developer (React Native or Flutter), 1 backend developer (API integrations + document AI), 1 designer (UX/UI for mobile), 1 founder/PM. Total: 3–4 people. Timeline: 8–12 weeks to beta.

**Critical path:** Factor API integration agreements with RTS Financial and OTR Solutions must be initiated in Week 1; these involve carrier authorization processes that take 2–4 weeks. AI extraction model validation on real trucking documents must begin in parallel with UI development.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo owner-operator captures and submits a factoring packet (Marcus J1)
- User with a degraded document corrects AI extraction and submits (Marcus J2)
- Fleet owner monitors 3 trucks' load statuses (Diane J3 — partial: dashboard only, no driver submission)
- New user completes onboarding and submits first load (Carlos J4)

**Must-Have Capabilities:**
- Camera capture + PDF upload for all 3 document types
- AI field extraction with confidence scoring and manual correction UI
- Cross-document validation with pre-submission error flagging
- Direct API submission to RTS Financial, OTR Solutions, Apex Capital
- Portal automation fallback (at least 2 additional factors before launch)
- Load status dashboard with AR tracking
- Fleet dashboard (up to 5 trucks) with combined AR view
- Push notifications (submission + funding + rejection)
- Encrypted credential storage
- 5-minute onboarding flow
- Load history exportable as PDF/CSV

### Post-MVP Features

**Phase 2 (Month 4–8):**
- IFTA fuel tax automation ($10/mo add-on)
- Driver mobile app (driver submits from their own phone; owner sees results)
- Factor fee analytics (90-day comparison)
- Expanded factor integrations (Thunder Funding, TBS, eCapital, Bobtail)
- Web dashboard for fleet owners

**Phase 3 (Month 9–18):**
- Fleet tier expansion (up to 25 trucks)
- Dispatch service tier
- Factor partnership program
- Load profitability per lane
- Embedded financial products (fuel advance based on load history)

### Risk Mitigation Strategy

**Technical Risks:**
- *Factor API access denied or delayed*: Mitigation — build portal automation fallback in parallel; never block MVP launch on a single API deal
- *AI extraction accuracy below 85%*: Mitigation — the review screen is a mandatory step, not optional; low-accuracy extractions still require user confirmation before submission
- *App Store rejection for credential storage*: Mitigation — use industry-standard encrypted credential vault libraries (Keychain on iOS, Keystore on Android); document the credential flow for App Store review

**Market Risks:**
- *Owner-operators don't trust third-party credential storage*: Mitigation — prominent "how we protect your credentials" explainer during factor connection setup; offer "session-only" mode where credentials are not stored (user re-enters each session) as an opt-in fallback
- *Freightline adds factoring-first features*: Mitigation — move fast on factor API integrations; Freightline is TMS-first by identity and culture; a TMS-first pivot takes 6–12 months

**Resource Risks:**
- *API integration with factor takes longer than expected*: Mitigation — launch with 1 direct API integration + portal automation for 3 others; communicate 1-factor minimum threshold to beta users upfront
- *Small team, large scope*: Mitigation — hire a part-time mobile contractor for UI polish post-beta; keep MVP scope strictly bounded to the 5 core capabilities listed above

---

## Functional Requirements

### Document Capture

- FR1: User can capture a Rate Confirmation via device camera
- FR2: User can capture a Bill of Lading via device camera
- FR3: User can capture a Proof of Delivery via device camera
- FR4: User can upload a PDF version of the Rate Confirmation, BOL, or POD from their device
- FR5: User can link multiple documents (rate-con, BOL, POD) to a single load entry
- FR6: User can capture multi-page documents by photographing each page and having the system combine them into a single document
- FR7: User can retake a document photo before submitting it for extraction

### AI Field Extraction

- FR8: System can extract trip number from a photographed or uploaded Rate Confirmation
- FR9: System can extract shipper name and address from a Rate Confirmation
- FR10: System can extract consignee name and address from a Rate Confirmation
- FR11: System can extract pickup date and delivery date from a Rate Confirmation
- FR12: System can extract agreed rate and total miles from a Rate Confirmation
- FR13: System can extract broker name and broker MC number from a Rate Confirmation
- FR14: System can detect the presence or absence of a delivery signature on a Proof of Delivery
- FR15: System can display a per-field confidence score, visually distinguishing high-confidence from uncertain extractions
- FR16: User can correct any extracted field value directly on the review screen without re-photographing the document
- FR17: System can present all extracted fields for user review before initiating any validation or submission

### Pre-Submission Packet Validation

- FR18: System can compare the trip number extracted from the Rate Confirmation against the trip number on the BOL and flag a mismatch
- FR19: System can compare the agreed rate on the Rate Confirmation against the rate on the BOL (if present) and flag a discrepancy
- FR20: System can compare the delivery address on the Rate Confirmation against the delivery location on the POD and flag a mismatch
- FR21: System can flag a submission attempt when the POD does not contain a detectable delivery signature
- FR22: System can display each validation failure as a specific, human-readable explanation (e.g., "Trip number on rate-con (12345) does not match BOL (12346)")
- FR23: User can correct a flagged field discrepancy via inline editing and resubmit for validation without re-photographing any document

### Factoring Company Submission

- FR24: User can connect their factoring company account using their existing portal credentials
- FR25: System can submit a validated factoring packet directly to RTS Financial via API
- FR26: System can submit a validated factoring packet directly to OTR Solutions via API
- FR27: System can submit a validated factoring packet directly to Apex Capital via API
- FR28: System can submit a validated factoring packet to a supported factoring company via portal automation when no direct API is available
- FR29: System can receive and display a submission confirmation reference number from the factoring company
- FR30: System can receive and display a rejection notification from the factoring company, including the stated rejection reason
- FR31: System can queue a submission for retry when the factoring company's system is temporarily unavailable, without data loss

### Load Management

- FR32: User can view all loads in a dashboard showing status (draft, submitted, pending review, funded, rejected)
- FR33: User can view the funding amount and expected funding date for each submitted load
- FR34: User can view total pending AR and total funded amount for the current month
- FR35: User can view the full rejection reason detail for any rejected load
- FR36: User can search load history by date range, load status, or broker name
- FR37: User can export load history (all loads or a filtered set) as PDF or CSV
- FR38: User can manually create a load entry without uploading documents (for dispatch tracking purposes)

### Account and Factor Configuration

- FR39: User can create an account with their email, password, MC number, and DOT number
- FR40: User can connect to a factoring company account via a guided setup wizard that explains what credentials are needed
- FR41: User can connect to multiple factoring companies and select which factor to submit each load to
- FR42: User can configure a truck profile including truck number and VIN
- FR43: User can update stored factor credentials at any time
- FR44: User can revoke FactorFast's access to a connected factoring company account
- FR45: User can enable biometric authentication (Face ID / fingerprint) as the login method

### Fleet Management

- FR46: Fleet account owner can add up to 5 truck profiles under their account
- FR47: Fleet account owner can view an aggregate AR dashboard showing load statuses across all trucks
- FR48: Fleet account owner can filter the fleet AR dashboard by truck or by load status
- FR49: Fleet account owner can assign a submitted load to a specific truck profile

### Notifications

- FR50: System sends a push notification to the user when a submitted load is confirmed received by the factoring company
- FR51: System sends a push notification when a load transitions to funded status
- FR52: System sends a push notification when a load is rejected, including the rejection reason in the notification body
- FR53: System sends a push notification when a submitted load is approaching the factor's daily funding cutoff and has not yet been confirmed

---

## Non-Functional Requirements

### Performance

- Document AI extraction must complete within 10 seconds for a standard 3-document packet (rate-con + BOL + POD) on a 4G connection
- Factoring company submission must complete (confirmation received) within 30 seconds of the user tapping Submit on a 4G connection
- App primary dashboard (load list) must render within 2 seconds of opening on a 3-year-old mid-range Android device
- Submission queue must process a queued submission within 60 seconds of connectivity restoration after offline capture

### Security

- Factor credentials stored using AES-256 encryption at rest using the platform-native secure vault (iOS Keychain, Android Keystore)
- All data transmitted over TLS 1.2+ with certificate pinning for factor API endpoints
- Factor credentials must never appear in application logs, error reports, or crash reports
- Session tokens expire after 30 days of inactivity; refresh tokens expire after 90 days
- Load document images stored encrypted in cloud object storage; presigned URLs used for image access with 1-hour expiry
- SOC 2 Type I compliance target by Month 12; implement audit logging for all credential access and submission events from Day 1

### Reliability

- Submission pipeline (from user tapping Submit to factor API call) must maintain 99.5% uptime during peak hours: Monday–Friday, 8 AM – 3 PM Eastern
- Under no failure scenario (app crash, network timeout, factor API error) can a load be submitted twice to the same factoring company for the same trip number — idempotency is required at the submission layer
- Document data captured offline must be stored durably on-device and survive an app restart; data must not be lost until the user explicitly discards the draft
- All submission state changes must be persisted server-side within 5 seconds of occurrence to prevent data loss on device failure

### Scalability

- Backend infrastructure must support 1,000 concurrent active users at MVP launch with <10% performance degradation vs. single-user baseline
- AI extraction service must maintain <10 second P95 extraction time under 500 concurrent extraction requests
- Architecture must support horizontal scaling to 10,000 concurrent users without code changes (stateless services, cloud-managed queues)

### Integration

- Factor API integrations must handle authentication token expiry and refresh transparently, without surfacing errors to the user
- Portal automation fallback must detect and adapt to common UI changes in factor portals within 72 hours of a portal update (monitoring required)
- When a factoring company's API is unavailable, the system must gracefully fall back to portal automation and notify the user of the fallback mode
- Factor API request failures must be retried with exponential backoff (max 3 retries over 60 seconds) before surfacing an error to the user

### Accessibility

- Core submission flow must meet WCAG 2.1 AA standards for color contrast, touch target size (44×44 dp minimum), and screen reader compatibility
- All form fields must have appropriate labels for VoiceOver (iOS) and TalkBack (Android)
- Error messages must be descriptive and not rely solely on color to convey state

---

*This PRD defines the complete capability contract for FactorFast. All design, architecture, and development work traces back to the requirements above. Update this document as new information emerges during architecture and design phases.*
