---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/nemt-dispatch-small-fleet.md
  - _bmad-output/planning-artifacts/product-brief-nemt-dispatch.md
workflowType: prd
classification:
  projectType: saas_b2b
  domain: healthcare
  complexity: high
  projectContext: greenfield
date: '2026-12-28'
author: Root
project_name: TripBridge — NEMT Dispatch for Small Fleets
---

# Product Requirements Document - TripBridge: NEMT Dispatch for Small Fleets

**Author:** Root
**Date:** 2026-12-28

## Executive Summary

The US non-emergency medical transportation (NEMT) software market systematically deceives small operators. Every major platform — NEMT Cloud Dispatch ($149.99/month), Tobi Cloud ($250+), RouteGenie ($250+), Bambi ($345+) — advertises per-vehicle base rates and invoices 20–40% higher after adding broker integration fees, EVS add-ons, billing modules, and per-trip charges. A 5-vehicle operator expecting $245/month routinely pays $400–600, losing $1,900–$4,200/year unexpectedly on a business with 15–25% margins.

Simultaneously, Medicaid billing complexity increased significantly in 2025–2026: new HCPCS coding requirements took effect July 1, 2025, EVV/GPS verification standards tightened, and prior authorization enforcement became stricter. Small operators — owner-operators handling dispatch, billing, and sometimes driving — cannot staff a fragmented tool stack covering dispatch in one platform, billing in another, and eligibility verification in a third.

**TripBridge** is a flat-rate NEMT dispatch platform for 1–5 vehicle operators that bundles dispatch scheduling, Medicaid broker import (MTM + ModivCare), EVS eligibility verification, EVV electronic visit verification, and billing reconciliation into a single $79/month subscription. No per-trip fees. No broker integration add-ons. No implementation charges. No surprises. The monthly invoice is always $79.

**Target users:** 15,000+ small NEMT companies in the US; primary sweet spot is 3–5 vehicle operators who have discovered the hidden-cost problem and are actively seeking to switch. Secondary: 1–3 vehicle operators triggered into first-time software purchases by Medicaid compliance deadlines.

**Go-to-market anchor:** Community-driven acquisition via Facebook "NEMT Business Owners," r/NEMT, and NEMTAC. Marketing anchor: interactive "Real Total Cost Calculator" showing side-by-side monthly spend comparison. AppSumo founding member offer at $149 LTD — first-ever lifetime deal in NEMT software.

**Build timeline:** 6–8 weeks for MVP (dispatch + MTM/ModivCare broker import + EVS/EVV + basic billing reconciliation + driver mobile app).

### What Makes This Special

**Fleet-flat pricing (not per-vehicle):** $79/month for up to 5 vehicles. No competitor offers a fleet-flat all-inclusive tier for the micro-fleet segment. At 3 vehicles TripBridge saves $68/month vs. ZeitRide (the most transparent incumbent); at 5 vehicles, $166/month ($1,992/year).

**Complete Medicaid compliance stack in one platform:** Broker import + EVS + EVV + billing reconciliation in a single tool. No separate billing software. No manual eligibility spreadsheets. No compliance gaps between modules. Connecting these four pieces eliminates the most common sources of claim denials: prior authorization missed too late, HCPCS code mismatches, GPS trips not reconciling to billed trips.

**Verifiable pricing transparency:** The "Real Total Cost Calculator" on the marketing site lets operators enter their current platform and fleet size to see actual monthly cost (with all add-ons) vs. TripBridge $79. Sources are linked to documented pricing pages — not vendor claims.

**First-ever LTD in NEMT software:** $149 founding member lifetime deal — an offer category that does not exist in this market. NEMT operators are acutely price-sensitive and highly active in community forums. 300 LTD buyers become 300 community advocates whose organic posts drive the core acquisition loop.

## Project Classification

- **Project Type:** SaaS B2B — web dashboard (operator + dispatcher) + iOS/Android driver mobile app
- **Domain:** Healthcare (NEMT / Medicaid billing compliance)
- **Complexity:** High — Medicaid regulatory environment with EVS API integrations (Availity/Change Healthcare), EVV GPS compliance, broker manifest import (MTM + ModivCare), Stripe billing, offline-capable mobile app
- **Project Context:** Greenfield — new product built from scratch

## Success Criteria

### User Success

- **Broker import setup completed within 48 hours of signup:** ≥ 80% of new subscribers connect at least one broker (MTM or ModivCare) and import their first manifest within 48 hours. Failure here = churn before activation.
- **Daily manifest import rate:** ≥ 5 days/week per active customer. Measures whether TripBridge replaces manual dispatch workflow rather than coexisting with spreadsheets.
- **Claim pass rate on first submission:** ≥ 95% of billed trips pass clearinghouse validation by Day 60. This is the core product promise — if EVS + EVV + reconciliation works, claims pass cleanly.
- **EVS failures caught before dispatch:** Track as "value delivered" metric (each caught failure = 1 prevented claim denial). Target: operators see ≥ 2 caught failures per month in first 90 days, confirming system is active.
- **Surprise invoice line items:** 0 after Month 1. The pricing promise is binary pass/fail.
- **Support tickets about billing confusion:** < 1 per customer per month by Month 3.
- **Onboarding completion (first manifest imported):** ≥ 80% of new signups complete first import within 48 hours, without contacting support.

### Business Success

| Milestone | Target | Timeframe |
|---|---|---|
| Paying subscribers | ≥ 10 | Month 1 |
| Paying subscribers | ≥ 50 | Month 3 |
| Paying subscribers | ≥ 150 | Month 6 |
| Paying subscribers | ≥ 300 | Month 12 |
| Monthly churn | ≤ 8% | Months 1–3 |
| Monthly churn | ≤ 5% | Month 6 |
| Monthly churn | ≤ 3% | Month 12 |
| MRR | $3,950 | Month 3 |
| MRR | $11,850 | Month 6 |
| MRR | $23,700 | Month 12 |
| AppSumo LTD purchases | ≥ 100 | 60 days post-launch |
| NPS | ≥ 60 | Month 3 from early adopters |
| G2 listing live with ≥ 10 reviews | Complete | Month 6 |
| NEMTAC partner application submitted | 1 | Month 6 |
| CAC | ≤ $200 | Ongoing |

### Technical Success

- **Broker manifest import processing:** ≤ 60 seconds per full-day manifest (up to 50 trips) from upload to trips appearing in dispatch dashboard.
- **EVS check response time:** ≤ 10 seconds per eligibility check via Availity or Change Healthcare API; fallback to manual entry with alert if API unavailable.
- **Driver mobile app GPS check-in:** GPS timestamp recorded within 5 seconds of driver tapping "Start Trip"; queued offline and synced within 30 seconds of connectivity restoration.
- **Billing reconciliation report generation:** End-of-day reconciliation report available within 60 seconds of request for up to 50 completed trips.
- **Uptime:** 99.9% availability for web dashboard and sync services during business hours (6 AM – 10 PM local time, Mon–Sat).
- **Mobile app offline reliability:** 100% of offline-created GPS records sync successfully with zero data loss on connectivity restoration.
- **Stripe billing:** Zero failed subscription charges due to platform bugs (all failures attributable to expired/invalid cards, not platform errors).

### Measurable Outcomes

| Metric | Month 1 | Month 3 | Month 6 | Month 12 |
|---|---|---|---|---|
| Paying subscribers | 10 | 50 | 150 | 300 |
| MRR | $790 | $3,950 | $11,850 | $23,700 |
| Monthly churn | — | ≤ 8% | ≤ 5% | ≤ 3% |
| Claim pass rate | — | ≥ 90% | ≥ 95% | ≥ 97% |
| Broker import setup (48h) | ≥ 70% | ≥ 80% | ≥ 85% | ≥ 90% |
| NPS | — | ≥ 60 | ≥ 65 | ≥ 70 |
| AppSumo LTD sales | — | 100 | — | — |

## Product Scope

### MVP - Minimum Viable Product

The MVP proves that one flat price can deliver the complete Medicaid compliance workflow more reliably than incumbent platforms. Build timeline: 6–8 weeks.

**Core user journeys supported:**
1. Operator imports daily MTM or ModivCare manifest, dispatches trips to drivers, monitors completion
2. Driver opens mobile app, sees assigned trips, checks in and out via GPS for EVV compliance
3. System pre-checks Medicaid eligibility (EVS) for each patient before dispatch, alerts on failures
4. Operator generates end-of-day billing reconciliation report, exports completed trip data to CSV for clearinghouse

**Must-have capabilities:**

1. **Trip Scheduling and Dispatch (web dashboard)** — Create, edit, assign trips; driver status board; daily schedule view; manual trip creation for non-broker trips
2. **Medicaid Broker Import — MTM and ModivCare** — 1-click CSV manifest import; API integration where available; auto-populate trip details; duplicate detection; import error log
3. **EVS — Medicaid Eligibility Verification** — Pre-trip eligibility check via Availity or Change Healthcare; triggered at import; alert dashboard for failures; daily refresh; audit log
4. **EVV — Electronic Visit Verification** — Driver mobile app GPS check-in/check-out per trip; automatic GPS timestamp on start and completion; offline mode with sync; EVV data stored per state Medicaid requirements
5. **Driver Mobile App (iOS + Android)** — Daily trip manifest view; turn-by-turn navigation integration; GPS EVV check-in/check-out; offline mode with sync; trip completion confirmation
6. **Basic Billing Reconciliation** — End-of-day reconciliation report (broker assignments vs. completed EVV trips); flagged exceptions; trip revenue report by payer; CSV export for clearinghouse; manual payment marking
7. **Flat-Rate Billing and Account Management** — Stripe subscription at $79/month for up to 5 vehicles; single-line invoice; in-app billing management; vehicle count dashboard

### Growth Features (Post-MVP)

- **EDI clearinghouse direct submission (Phase 2):** Eliminate CSV export; TripBridge submits claims directly through Availity or Change Healthcare
- **Denial management (Phase 2):** Automated denial detection from remittance files; denial categorization by reason code; guided appeals workflow; aging report for unworked denials
- **Growth tier — $129/month for 6–10 vehicles (Phase 2):** Multi-dispatcher support; role-based access (owner + dispatcher roles); enhanced reporting
- **Additional broker integrations (Phase 2):** Veyo, Alivi, Access2Care phased by customer demand
- **Multi-state Medicaid billing (Phase 2):** State-specific EVS APIs and EVV submission requirements

### Vision (Future)

- **Route optimization (Phase 3):** AI-powered route sequencing; estimated 15–20% miles reduction
- **Medicare Advantage track (Phase 3):** Second payer integration as MA NEMT benefits expand
- **NEMTAC accreditation integration (Phase 3):** Software guides new operators through NEMTAC certification checklist; positions TripBridge as compliance infrastructure at the highest-value customer acquisition moment
- **Enterprise tier — $200–400/month for 11–25+ vehicles (Phase 4):** Full billing infrastructure, EDI direct, API access, white-label passenger app
- **Network effects (Phase 4):** Neutral platform through which Medicaid brokers interact with small operators — potential brokerage integration hub

## User Journeys

### Journey 1: Maria — The Switching Operator (3–5 Vehicles)

**Opening Scene:** Maria is a 42-year-old owner-operator in suburban Ohio running 4 Medicaid transport vehicles. Revenue ~$280K/year; owner income ~$75K. She dispatches from home, handles billing herself on evenings, and drives one vehicle on busy days. She has one part-time driver. She signed up for NEMT Cloud Dispatch in 2024, was quoted $149.99/month, but her actual invoice averages $230: a ModivCare integration add-on ($30/month) she didn't realize was optional, and a billing reconciliation module ($50/month) added during a confused onboarding session. She discovered the total last month when comparing invoices for her tax return.

**Rising Action:** Maria posts in the "NEMT Business Owners" Facebook group: *"Anyone else getting hit with hidden fees? I'm paying $80/month more than quoted."* Twelve people reply with similar stories. Someone links TripBridge's real-cost comparison calculator. She opens it, enters fleet size 4 and NEMT Cloud Dispatch as her platform. The calculator shows: NEMT Cloud actual $230/month → TripBridge $79/month. Difference: $151/month, $1,812/year. She screenshots it and sends it to her daughter. She signs up for a free trial without calling anyone.

**Discovery and Activation:** Onboarding guide walks her through connecting ModivCare API in one session and setting up her four vehicles. She follows three steps: authorize broker access, set vehicle IDs, download the driver app on her second driver's phone. By next morning she imports her first ModivCare manifest — 23 trips — in under 2 minutes. The system automatically runs EVS on all 23 patients. Two flag eligibility errors she didn't know about. She calls those two patients before dispatch. First time she's caught eligibility failures before they became denials.

**Climax:** End of her first full billing month. TripBridge invoice: $79. No line items. No ModivCare add-on. No billing module. Just $79. Her claim denial rate dropped from 8% to 2% — 3 of those 4 prevented denials trace directly to EVS alerts she acted on before dispatch.

**Resolution:** Maria posts in the same Facebook group: *"Switched 6 weeks ago. Invoice was $79. No surprises. Claim pass rate is way up. Here's the calculator link again."* The post gets 34 reactions and 18 comments asking for more details. TripBridge's CAC for Maria's referrals: $0.

---

### Journey 2: James — The First-Time Buyer (1–3 Vehicles)

**Opening Scene:** James is a 35-year-old in rural Tennessee who just received Medicaid certification for his 2-vehicle NEMT operation. Revenue ~$95K/year; takes home ~$45K. He drives one vehicle himself; has one driver. Dispatch is managed by phone + Google Sheets. He has never used NEMT software — MTM just sent him a notification that digital trip confirmation will be required starting next quarter.

**Rising Action:** James posts in r/NEMT: *"Just got certified, need simple NEMT software for 2 vehicles, what do you recommend?"* He gets three replies in an hour. TripBridge gets mentioned as "flat $79, no tricks." He checks the site, sees the pricing page ($79/month, no asterisks), watches a 3-minute onboarding demo. No enterprise pricing, no "request a quote," no sales call required. He signs up.

**Activation:** Connects MTM in one session. His driver downloads the app the next morning. By Day 3 the system is processing trips from MTM manifest automatically. His driver is using GPS check-in and check-out. James didn't have to explain anything; the app's daily trip view is self-explanatory.

**Aha Moment:** First week — his driver's GPS trips automatically match the MTM manifest. No manual entry. No denied claims from missed prior auth. First week: zero EVS failures (all patients currently eligible). James's reaction: *"This is exactly what I needed."*

**Long-term:** James grows to 4 vehicles over 18 months. Still on TripBridge at $79/month (still under the 5-vehicle limit). Refers two operators from his church who also recently got certified.

---

### Journey 3: Keisha — The Part-Time Dispatcher

**Opening Scene:** Keisha is a 28-year-old hired by Maria (Journey 1) part-time as her operation grows to 5 vehicles. She's not technically sophisticated — her previous job was scheduling at a home health agency. She works 20 hours/week managing the daily manifest and monitoring driver status. Maria gave her a 20-minute walkthrough and said "you'll figure it out."

**Rising Action:** Keisha's first solo dispatch day. She logs into the web dashboard. The morning manifest is already imported (MTM sync ran automatically at 6 AM). She sees 31 trips across 5 drivers. Three patient rows show orange EVS warning badges. She clicks one — the note says "eligibility expires in 3 days, verify before next trip." She screenshots it and texts Maria. Maria says call the patient's Medicaid number.

**Climax:** Keisha assigns all 31 trips to drivers in 12 minutes using the drag-and-drop schedule view. She monitors the status board through the day — she can see which driver is en route, arrived, or completed for each trip. One driver checks in at a pickup 20 minutes late. She calls him — he got confused about the pickup address. She updates the trip address in the system while on the phone with him.

**Resolution:** End of day, Keisha generates the reconciliation report. All 29 completed trips match their broker assignments. 2 trips show exceptions (1 patient cancelled, 1 no-show). She marks them in the system and exports the day's completed trips to CSV. Total active dispatch time: under 45 minutes of her 8-hour shift. The other 7+ hours she spent on other tasks Maria needed. Zero training manual needed.

---

### Journey 4: Maria — Claim Denial Recovery (Edge Case)

**Opening Scene:** Month 4. Maria receives a remittance from ModivCare showing 3 trips from two weeks ago were denied. Denial reason: "GPS coordinates not within acceptable range of pickup address." She needs to understand what happened and either resubmit or document the dispute.

**Investigation:** Maria opens TripBridge billing reconciliation and filters to the denied trip dates. She can see the GPS check-in coordinates recorded by the driver's EVV alongside the broker-assigned pickup address. For 2 of the 3 trips, the GPS shows the driver started the trip 0.3 miles from the pickup — the patient was waiting outside, so the driver picked them up at the curb on the main road instead of the driveway. For the third trip, the GPS logged correctly but the reconciliation report shows it was submitted with the wrong HCPCS code (the system auto-mapped a ModivCare trip type that wasn't in TripBridge's latest code mapping).

**Climax:** Maria exports the GPS EVV records for the first two trips as documentation for a ModivCare dispute — the trips were legitimately completed, the GPS variance is within normal tolerance. For the third trip, she identifies it as a TripBridge code mapping issue, contacts support, and gets the mapping corrected. She resubmits the trip through the CSV export with the corrected code.

**Resolution:** Two of three denials reversed. One required a corrected resubmission. The GPS EVV audit trail is what made the dispute winnable — without timestamped coordinates she would have had no documentation. Maria files a support ticket flagging the HCPCS code mapping error; TripBridge pushes a fix within 48 hours that corrects the mapping for all customers.

---

### Journey Requirements Summary

| Journey | Capabilities Required |
|---|---|
| Maria switching | Broker import (ModivCare API), EVS batch check, reconciliation report, billing transparency, single-line invoice |
| James first-time | MTM import, driver app onboarding, EVV GPS matching, simple dispatch view |
| Keisha dispatcher | Daily manifest view, EVS alert badges, drag-and-drop trip assignment, driver status board, end-of-day export |
| Maria denial recovery | EVV GPS audit log, trip-level reconciliation detail, exception flagging, CSV export with HCPCS codes, support feedback loop |

## Domain-Specific Requirements

### Compliance and Regulatory

**Medicaid Billing Compliance (HCPCS Coding):**
- All trips must be categorized with correct HCPCS codes as of July 1, 2025 standards (A0100–A0999 range, specifically A0130 non-emergency wheelchair, A0160 non-emergency mileage, A0170 transport specialty)
- TripBridge maintains a code mapping table updated within 30 days of any CMS or state Medicaid bulletin that modifies NEMT HCPCS codes
- Code mapping errors that cause claim denials must be correctable and re-exportable without data re-entry

**EVS — Eligibility Verification System:**
- Medicaid eligibility verified via Availity Real-Time Eligibility API or Change Healthcare Eligibility 270/271 transaction before each trip is dispatched
- EVS check must be re-triggered if more than 24 hours elapsed between original check and trip date
- Eligibility check results retained in audit log for minimum 24 months (Medicaid audit standard)
- EVS failure alerts generated within 60 seconds of import completion

**EVV — Electronic Visit Verification:**
- GPS timestamps (latitude, longitude, timestamp) recorded at trip start and trip completion per 21st Century Cures Act EVV requirements
- EVV data stored in format compatible with state Medicaid EVV aggregator submission (initially: Ohio, Tennessee, Texas as primary target states)
- Trip deviation alert if driver GPS track deviates > 0.5 miles from shortest-path route for more than 10 minutes
- Offline EVV: GPS records queued locally on device; timestamped at moment of capture (not at sync); synced with original capture timestamp preserved

**Prior Authorization:**
- Broker manifest import includes prior authorization (PA) number per trip where provided by MTM or ModivCare
- PA number passed through to billing reconciliation export
- System alerts if a trip in the manifest has no PA number and the broker configuration marks PA as required

**Medicaid Audit Documentation:**
- Complete audit trail per trip: EVS check timestamp + result, driver GPS EVV start + end, broker manifest match, billing export record
- Audit trail retained minimum 24 months
- Audit log exportable as PDF or CSV per trip or per date range

### Technical Constraints

**Data Security:**
- All PHI (patient names, addresses, Medicaid IDs, trip records) encrypted at rest (AES-256) and in transit (TLS 1.3)
- PHI access logs maintained; operator-level access only (no cross-operator data access)
- Driver mobile app stores only current-day trip data locally; no historical PHI retained on device beyond 48 hours
- Stripe handles all payment card data; TripBridge stores no raw card numbers

**API Integration Reliability:**
- EVS API availability monitored via health check every 5 minutes
- If EVS API unavailable, manual eligibility override available with mandatory "unverified — manual check required" flag on affected trips
- Broker CSV import accepted as fallback if broker API unavailable
- All API credentials (broker, EVS clearinghouse) stored in encrypted secrets management; never in application code or logs

**State Medicaid Variability:**
- MVP targets Ohio, Tennessee, Texas — three states with highest concentration of initial target customers
- EVV format requirements documented per state; state-specific export templates
- State-specific EVV requirements beyond these three states handled via Phase 2 multi-state module

### Integration Requirements

| Integration | Type | Requirement |
|---|---|---|
| MTM (Medical Transportation Management) | CSV import + API where available | Daily manifest import; PA number passthrough |
| ModivCare | CSV import + documented API | Daily manifest import; API-based integration preferred |
| Availity | REST API (270/271 eligibility) | Real-time EVS check per trip |
| Change Healthcare | REST API (fallback EVS) | Redundant EVS clearinghouse |
| Stripe | SDK | Subscription billing, $79/month flat |
| Google Maps / Apple Maps | SDK | Driver navigation deep-link in mobile app |

### Risk Mitigations

| Risk | Probability | Mitigation |
|---|---|---|
| Medicaid billing rules change (1–2× per year) | High | Budget ongoing compliance engineering; subscribe to NEMTAC bulletins and CMS updates; treat compliance updates as product releases with ≤ 30-day SLA |
| EVS API outage (Availity/Change Healthcare) | Medium | Manual eligibility override with mandatory flag; dual-clearinghouse fallback in Phase 2; operator alert on API downtime |
| HCPCS code mapping error causes denials | Medium | Support feedback loop triggers mapping review within 48 hours; bulk resubmission capability via corrected CSV export |
| AppSumo audience skeptical of compliance-critical LTD | Medium | Position as "founding member" with explicit Medicaid compliance SLA; limit initial batch to 200 deals; offer refund if compliance update missed within 30 days |
| GPS EVV rejected by state aggregator | Low | Test EVV format against state aggregator spec before GA launch in each target state; maintain format documentation |

## SaaS B2B Platform Requirements

### Multi-Tenant Architecture

- Each operator account is a fully isolated tenant: separate trip data, driver records, billing records, and EVS audit logs
- No cross-tenant data access at any layer (application, database, API)
- Operator account supports multiple users (operator + dispatcher in Phase 2; MVP: single operator login with driver app access)
- Driver accounts scoped to parent operator account; drivers see only their assigned trips

### Subscription and Billing

- Stripe-managed subscription at $79/month; charge on signup date anniversary
- Vehicle count enforced at 5 vehicles maximum per Starter tier; operator alerted when approaching limit
- Trial period: 14 days, credit card required, auto-converts to paid at Day 15
- In-app subscription management: upgrade, downgrade, cancel; cancellation effective end of billing period
- Invoice format: single line item — "TripBridge — up to 5 vehicles — $79.00" — no additional line items permitted
- Failed payment retry: 3 attempts over 7 days; account access suspended (read-only) after 3 failed retries; full access restored immediately on payment success

### Onboarding

- Self-serve onboarding: no implementation consultant, no sales call required
- Onboarding guide written for owner-operator; assumes no prior NEMT software experience
- Key onboarding steps: (1) add vehicles, (2) connect first broker (MTM or ModivCare), (3) invite driver to mobile app, (4) run first manifest import
- Completion target: operator completes all 4 steps within 48 hours of signup
- In-app progress indicator shows onboarding completion percentage

### Technical Architecture Considerations

- Web dashboard: React SPA with server-side rendering for initial load; hosted on CDN for fast load globally (operator base is US-only but geographically distributed)
- Driver mobile app: React Native or Flutter for iOS + Android parity; offline-first architecture with local SQLite queue for EVV records
- Backend API: Node.js or Python; PostgreSQL for relational trip and billing data; Redis for session management and EVS check caching
- EVS results cached per patient per day (Medicaid eligibility does not change intraday); re-queried if cached result > 24 hours old
- Broker import processing: async job queue (Bull/Redis or equivalent); manifest processed in background, operator notified on completion
- All API endpoints authenticated via JWT; session tokens expire after 8 hours of inactivity; MFA via TOTP available for operator accounts in Phase 2

## Project Scoping and Phased Development

### MVP Strategy

**MVP Approach:** Problem-solving MVP. Prove that one flat price delivers the complete Medicaid compliance workflow more reliably than incumbent platforms. The MVP's only job is to get a 3–5 vehicle operator through one full billing cycle with zero billing surprises and a measurably lower claim denial rate.

**Resource Requirements:** 1–2 full-stack engineers + 1 mobile developer (or 2 engineers with mobile capability); 6–8 weeks; no dedicated devops (use managed cloud), no dedicated QA (manual testing + integration tests for EVS and billing reconciliation paths).

**MVP Go/No-Go Criteria (at Month 3):**
- 50 paying subscribers
- ≥ 90% claim pass rate
- Zero invoice disputes
If achieved, proceed to Phase 2.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:** Operator dispatch workflow (import → EVS → assign → monitor), driver EVV workflow (mobile check-in/check-out), billing reconciliation (match completed trips to broker assignments → export CSV).

**Must-Have Capabilities:**
- Trip scheduling and dispatch web dashboard
- MTM and ModivCare broker manifest import (CSV + API where available)
- EVS eligibility check per trip via Availity
- EVV GPS check-in/check-out via driver mobile app (iOS + Android)
- Driver mobile app with offline mode
- End-of-day billing reconciliation report and CSV export
- Stripe flat-rate $79/month subscription

### Post-MVP Features

**Phase 2 (Months 4–9):**
- EDI clearinghouse direct submission (eliminate CSV export step)
- Denial management module (automated denial detection, categorization, appeals workflow)
- Growth tier ($129/month, 6–10 vehicles, multi-dispatcher, role-based access)
- Additional broker integrations: Veyo, Alivi, Access2Care (by customer demand)
- Multi-state EVV format support beyond OH/TN/TX

**Phase 3 (Months 10–18):**
- Route optimization (AI-powered trip sequencing)
- Medicare Advantage payer integration
- NEMTAC accreditation integration (compliance checklist for new operators)
- Multi-state Medicaid billing expansion

**Phase 4 (Year 2+):**
- Enterprise tier ($200–400/month, 11–25 vehicles, API access, white-label passenger app)
- Platform-level brokerage integration hub

### Risk Mitigation Strategy

**Technical Risks:** EVS API integrations are the highest-risk element. Mitigation: build Availity integration first (better documentation); implement manual override with flag before API integration is complete so the rest of the product can be tested; add Change Healthcare as fallback in Phase 2.

**Market Risks:** ZeitRide could introduce a fleet-flat tier. Mitigation: LTD community advocates create switching friction; complete billing stack (EVS + EVV + reconciliation) differentiates beyond pricing; first-mover brand in community forums is durable.

**Resource Risks:** If timeline slips, MVP can ship with MTM/ModivCare import + EVS as minimum viable compliance story; EVV and billing reconciliation can ship with less polish in Week 1 (they are essential but have more margin for iteration than broker import).

## Functional Requirements

### Trip Scheduling and Dispatch

- FR1: Operators can create trips manually with patient name, pickup address, dropoff address, appointment time, driver assignment, and trip type
- FR2: Operators can view all trips for the current day grouped by driver in a schedule board view
- FR3: Operators can reassign a trip to a different driver at any time before trip completion
- FR4: Operators can update trip details (address, time, notes) for any trip not yet completed
- FR5: Operators can filter the dispatch view by driver, date, trip status, and broker source
- FR6: Operators can see real-time driver location and current trip status (unassigned, en route to pickup, at pickup, en route to dropoff, completed) on the dispatch board
- FR7: Operators can manually mark a trip as cancelled or no-show with a required reason code

### Medicaid Broker Import

- FR8: Operators can import a daily trip manifest from MTM via CSV file upload
- FR9: Operators can import a daily trip manifest from ModivCare via CSV file upload or authenticated API connection
- FR10: The system auto-populates trip details (patient, addresses, appointment time, broker trip ID, PA number) from imported broker manifest rows
- FR11: The system detects and prevents duplicate trips when the same manifest is imported twice
- FR12: Operators can view an import error log showing rows that failed to map, with the specific mapping failure reason
- FR13: Operators can manually correct individual import errors and retry the failed row without re-importing the full manifest

### Eligibility Verification (EVS)

- FR14: The system automatically initiates a Medicaid eligibility check (via Availity) for each patient in a newly imported manifest
- FR15: Operators can view eligibility status per patient (verified, failed, pending, manual override) on the dispatch board with a visual status indicator
- FR16: Operators receive an alert for each patient who fails eligibility verification, including the failure reason returned by the clearinghouse
- FR17: Operators can mark a failed EVS patient as "manually verified" with a required note, overriding the alert for dispatch purposes
- FR18: The system automatically re-checks eligibility for any patient whose last EVS check is more than 24 hours old
- FR19: Operators can view the full EVS audit log per patient — timestamp, check result, clearinghouse response code — for the previous 24 months

### Electronic Visit Verification (EVV)

- FR20: Drivers can record a GPS-timestamped trip start event (check-in) for each assigned trip via the mobile app
- FR21: Drivers can record a GPS-timestamped trip completion event (check-out) for each assigned trip via the mobile app
- FR22: The mobile app queues EVV records locally when the device has no connectivity and syncs them automatically when connectivity is restored, preserving the original capture timestamp
- FR23: Operators can view GPS check-in and check-out coordinates and timestamps for any completed trip
- FR24: The system flags a trip as a potential EVV deviation if check-in GPS coordinates are more than 0.5 miles from the broker-assigned pickup address

### Driver Mobile App

- FR25: Drivers can view their assigned trip manifest for the current day, sorted by appointment time
- FR26: Drivers can tap a trip to open navigation to the pickup address via Google Maps or Apple Maps
- FR27: Drivers can record trip start (check-in) and trip completion (check-out) with a single tap per event from the trip detail screen
- FR28: Drivers can add a text note to any trip (for no-show, patient refused, address change)
- FR29: Drivers receive a push notification when a new trip is assigned to them

### Billing Reconciliation and Reporting

- FR30: Operators can generate an end-of-day reconciliation report showing all broker-assigned trips for the day, their completion status, and any mismatches (completed without broker assignment, broker trip without EVV completion)
- FR31: Operators can export completed trip data as a CSV file formatted for clearinghouse submission, including trip details, EVV timestamps, and HCPCS codes
- FR32: Operators can view a trip revenue report grouped by payer (MTM, ModivCare, private pay) for any selected date range
- FR33: Operators can mark individual trips as paid and record payment amount and payment date
- FR34: Operators can view the reconciliation exception list — trips that require manual review — with the specific exception type for each

### Account and Subscription Management

- FR35: Operators can add, edit, and remove vehicle records (up to 5 on Starter tier)
- FR36: Operators can view their current vehicle count relative to the plan limit from the account dashboard
- FR37: Operators can view their billing history showing each month's invoice with the single $79.00 line item
- FR38: Operators can update payment method, cancel subscription, or initiate plan upgrade from the in-app billing screen
- FR39: Operators can invite driver accounts via email or phone number; drivers receive an app download link and are scoped to the operator's account

## Non-Functional Requirements

### Performance

- Web dashboard initial load: < 3 seconds on a 10 Mbps connection for the daily dispatch view with up to 50 trips
- Broker manifest import processing: completed (EVS checks triggered, trips visible in dispatch view) within 60 seconds for a 50-trip manifest
- EVS check response time: individual check returns result within 10 seconds under normal API conditions; batch of 50 checks completes within 90 seconds
- End-of-day reconciliation report: generated within 60 seconds for up to 50 trips
- Driver mobile app: trip manifest screen loads within 2 seconds on a 4G connection; check-in/check-out action records locally within 1 second regardless of connectivity

### Security

- All PHI encrypted at rest using AES-256; all data in transit protected via TLS 1.3
- Operator and driver authentication via email/password with bcrypt password hashing; session tokens expire after 8 hours of inactivity
- Driver mobile app stores maximum 48 hours of historical trip data locally; no long-term PHI retention on device
- API rate limiting: 100 requests/minute per operator account to prevent API abuse
- All API credentials for broker and EVS integrations stored in encrypted secrets management (not in environment variables or application code)
- Stripe handles all payment card data; TripBridge is not in scope for PCI-DSS Level 1 by design

### Reliability

- Web dashboard uptime: ≥ 99.9% during business hours (6 AM – 10 PM local time, Mon–Sat)
- EVV sync: 100% of offline EVV records synced with zero data loss upon connectivity restoration
- Broker import: failed imports trigger an operator alert within 60 seconds; partial imports never silently create incomplete manifests
- Stripe subscription processing: 100% of subscription charge attempts processed without platform-level errors (payment failures due to card issues are not counted)
- EVS API fallback: manual override mode activates within 5 minutes of EVS API unavailability detection; operator notified immediately

### Scalability

- Initial infrastructure supports 500 concurrent operator sessions without performance degradation
- Broker import job queue handles 50 simultaneous manifest imports without timeout
- Database schema and query design support 10× growth (to 3,000+ operators) without schema changes

### Accessibility

- Web dashboard meets WCAG 2.1 AA for core operator workflows (dispatch board, EVS alert review, reconciliation report)
- Driver mobile app: minimum tap target size 44×44 points; support for iOS and Android system font size settings
- Color-coded status indicators (EVS badges, trip status) include non-color visual differentiation (icons or text labels) for color-blind users

### Integration

- MTM CSV import: supports current MTM manifest format (column mapping maintained; tested against latest MTM export spec)
- ModivCare import: supports current ModivCare CSV format and ModivCare API v2 where available
- Availity EVS: 270/271 transaction format compliant with HIPAA 5010 standard
- Google Maps / Apple Maps: deep-link navigation URL format for iOS and Android; fallback to web Maps URL if native app not installed
- Stripe: Stripe SDK with webhook handling for subscription lifecycle events (created, updated, payment failed, cancelled)
