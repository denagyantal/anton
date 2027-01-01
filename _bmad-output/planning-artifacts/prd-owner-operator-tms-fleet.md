---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/trucking-owner-operator-tms.md
  - _bmad-output/planning-artifacts/research/market-trucking-owner-operator-tms-research-2026-10-25.md
  - _bmad-output/planning-artifacts/brief-owner-operator-tms-fleet.md
workflowType: prd
author: Root
date: 2027-01-01
classification:
  projectType: saas_b2b
  domain: transportation_compliance
  complexity: medium-high
  projectContext: greenfield
---

# Product Requirements Document — FleetSimple

**Author:** Root
**Date:** 2027-01-01
**Product:** FleetSimple — GPS + IFTA + Dispatch for Owner-Operators
**Status:** Complete

---

## Executive Summary

FleetSimple is a cancel-anytime SaaS platform for US owner-operators and small fleets (1–15 trucks) that unifies GPS tracking, IFTA auto-calculation, load dispatch, and driver settlements in a single sub-$100/month product — with zero contracts and zero proprietary hardware. The platform's core value proposition is operational simplicity backed by compliance accuracy: GPS mileage recorded in the background auto-generates quarterly IFTA reports with full audit-trail documentation, eliminating the 4–20 hours of manual tracking that currently consumes small fleet owners every quarter.

The addressable market is 450,000+ US micro-fleet carriers (under 10 trucks), of which 40–50% have NO GPS tracking and virtually none have an all-in-one GPS + IFTA + dispatch tool without a multi-year contract commitment. The FMCSA November 2026 mass ELD revocation (133 devices; January 12, 2027 compliance deadline) has created the strongest acquisition window this market has seen: hundreds of thousands of owner-operators are urgently replacing GPS and compliance infrastructure right now.

The competitive white space is structurally unoccupied. Enterprise GPS tools (Samsara, Motive, Verizon Connect, Azuga) require 3-year contracts, $99–450/vehicle proprietary hardware, and charge early-termination fees equal to the full remaining contract balance — Samsara's documented ETFs reach $42,000. Entry TMS tools (TruckingOffice, TruckLogics, Truxello) provide dispatch and IFTA but have no integrated GPS, forcing operators to pay twice. No product at $49–99/month currently delivers GPS + IFTA + dispatch + driver settlements in a single cancel-anytime tool.

The cancel-anytime architectural constraint is both the primary acquisition lever and the long-term retention mechanism: GPS-backed IFTA history accumulates quarterly, creating data stickiness without contractual lock-in. Customers who *can* leave and *don't* become the most powerful word-of-mouth source in the trucking community — a community that is small, trust-deficient, and where a genuinely honest product earns evangelical advocacy that contract-trap competitors can never access.

### What Makes This Special

**The unoccupied price-feature intersection**: No competitor at $49–99/month delivers GPS + IFTA auto-calculation + dispatch + driver settlements in a cancel-anytime, no-hardware-required product. This gap exists because enterprise tools are built for 50+ truck fleets and entry tools are built before GPS became phone-native.

**BYOD phone-as-GPS eliminates the hardware barrier**: Zero upfront hardware cost vs. $99–450/vehicle for Samsara/Motive. No professional installation, no hardware lock-in, no proprietary device to return. The driver's existing smartphone is the GPS device. This changes the unit economics of switching: there is no sunk cost in hardware.

**IFTA auto-generation closes the biggest compliance pain point**: GPS mileage recorded in the background → state-line crossing timestamps accumulated automatically → quarterly IFTA report pre-populated and ready to file in under 30 minutes. For operators currently spending 4–20 hours per quarter on manual reconstruction from spiral notebooks, this is a time liberation event, not just a software feature.

**Trust as a moat in a trust-deficient market**: Every major GPS fleet tracking brand in the owner-operator segment carries documented BBB complaints and negative community reputation. Verizon Connect: $39,000+ lock-in for non-working service. Motive: 1.7/5 Trustpilot. Samsara: $10,000 auto-renewal charges appearing with no notification. A genuinely transparent, cancel-anytime product earns community trust that money cannot buy and incumbents cannot replicate without abandoning their existing contract business model.

**ELD revocation forcing event**: The FMCSA November 2026 mass revocation of 133 ELD devices creates an urgent, time-bounded acquisition window. Drivers using revoked ELDs now receive immediate Out of Service orders. Carriers face penalties up to $19,246 per violation. FleetSimple can position directly as the cancel-anytime replacement that also handles IFTA and dispatch.

## Project Classification

- **Project Type:** SaaS B2B/B2SMB — subscription product sold directly to owner-operators and small fleet owners
- **Domain:** Transportation / Trucking Compliance (IFTA, FMCSA, GPS tracking)
- **Complexity:** Medium-High — regulated domain (IFTA state tax filing, GPS accuracy requirements for audit trail); technically achievable (GPS background tracking, state-line detection, IFTA calculation) but compliance accuracy is business-critical
- **Project Context:** Greenfield — no existing codebase; net-new product
- **Primary Delivery:** Web dashboard (fleet owner) + iOS/Android mobile app (driver)

---

## Success Criteria

### User Success

**Primary user outcome — IFTA time liberation:**
Users file quarterly IFTA without manual spreadsheet reconstruction. Target: 80% of active users generate and export an IFTA report from FleetSimple each quarter. Baseline: current manual process = 4–20 hours; target = under 45 minutes.

**Aha moment (Marcus — solo owner-operator):** First quarterly IFTA filed in under 30 minutes with GPS-backed audit trail. "I used to spend a Saturday on this."

**Aha moment (Sandra — micro-fleet owner):** First monthly software bill after switching — $69 instead of $220 (former Samsara + TruckLogics stack) — with a cleaner dashboard and no contract anxiety.

**Driver app success:** For multi-truck accounts (2+ trucks), 80% of drivers complete at least one load status update per week within 30 days of account creation. Driver app adoption determines IFTA accuracy and dispatch utility for the fleet owner.

**IFTA audit readiness:** 95% of generated IFTA reports include timestamped state-crossing audit documentation. This is the core trust signal — the product must be defensible if audited.

### Business Success

| Milestone | Target | Timeframe |
|-----------|--------|-----------|
| First revenue validation | 50 paying accounts, 0 churn month 1 | Month 3 |
| Community growth | 150 accounts, $8,850 MRR | Month 6 |
| MRR milestone | 500 accounts, $29,500 MRR | Month 12 |
| Scale validation | 1,000 accounts, $59,000 MRR | Month 18 |

**Key leading indicator:** First IFTA report generated within 90 days of signup → predicts 85%+ 12-month retention. Customers completing one IFTA quarter in FleetSimple have GPS history they don't want to lose, have saved meaningful time, and have next quarter auto-accumulating. This is the retention flywheel.

### Technical Success

- GPS accuracy: State-line crossing detection within ±0.25 miles for IFTA compliance
- App battery drain: Background GPS < 5% per hour of driving
- Offline resilience: GPS points stored locally and synced on reconnect; no lost mileage from connectivity gaps
- IFTA calculation accuracy: Report outputs match IFTA state mileage tables within 0.1% for any given quarter
- Uptime: 99.5% for web dashboard; mobile app offline-capable for GPS recording independent of connectivity

### Measurable Outcomes

| KPI | Target | Cadence |
|-----|--------|---------|
| Active paying accounts | 500 by month 12 | Monthly |
| MRR | $29,500 by month 12 | Monthly |
| Monthly churn rate | < 3% | Monthly |
| IFTA report exports (active users) | > 80% export quarterly | Quarterly |
| Daily GPS tracking rate | > 70% of trucks active 4+ days/week | Weekly |
| App Store rating | > 4.2 stars | Monthly |
| CAC (community channels) | < $250 | Monthly |
| Net Revenue Retention | > 90% | Monthly |
| IFTA audit trail completeness | > 95% of reports | Per report |
| Driver app activation (multi-truck) | > 80% of drivers active within 30 days | Cohort |

## Product Scope

### MVP — Minimum Viable Product

The product cannot be sold without:

1. **Phone GPS background tracking** — iOS + Android, battery-optimized (< 5%/hr), offline-capable, automatic state-line crossing detection with timestamps
2. **IFTA quarterly report auto-generation** — 48 IFTA member states, GPS mileage aggregation by state, IFTA summary report (PDF + CSV), timestamped audit trail, manual fuel receipt entry + photo upload, ELD CSV import
3. **Real-time fleet map** — web dashboard showing all trucks live, last-known location when offline, truck status indicator
4. **Basic load dispatch** — create load, assign to driver, driver updates status (confirmed → at shipper → loaded → in transit → at consignee → delivered), fleet owner sees real-time status
5. **Driver mobile app** — load status one-tap updates, fuel receipt photo capture, GPS background tracking, 5-minute invite-code onboarding
6. **Driver settlements (basic)** — per-load rate (flat or rate-per-mile × GPS miles), fuel surcharge formula, deductions, weekly pay statement PDF
7. **ELD mileage import (CSV)** — import miles from Motive, Samsara, or generic CSV for IFTA; allows existing ELD customers to stay on their HOS device

### Growth Features (Post-MVP)

- OBD-II dongle integration: Optional $30–60 one-time hardware for vehicle telematics (engine codes, odometer sync)
- DOT compliance dashboard: Driver qualification files, medical certificate expiry alerts, drug clearinghouse enrollment tracking
- US-Canada IFTA: Cross-border support for Canadian provinces
- Fuel card API: Automatic fuel receipt import from Fleetcor, WEX, AtoB, Mudflap
- Maintenance reminders: Mileage-based and date-based reminders for oil changes, tire rotations, DOT inspections
- Load board integration: DAT or Truckstop.com API to pull posted loads into dispatch queue
- QuickBooks / FreshBooks export: Automated bookkeeping export from settlements and IFTA data

### Vision (Future)

- Route profitability AI: Recommend load acceptance/rejection based on historical profitability by route, customer, fuel cost
- Predictive maintenance: OBD data + mileage patterns predict breakdowns before they happen
- Fleet benchmarking: Anonymous comparison of revenue-per-mile, fuel efficiency vs. peer fleet cohorts
- Financial services layer: Factoring integration, fuel advance, insurance rate optimization from GPS safety data
- Freight marketplace: Direct shipper-carrier matching for owner-operators with verified FleetSimple compliance records
- Scale into 15–50 truck regional carrier segment with multi-user permissions, dispatcher roles, and advanced reporting

---

## User Journeys

### Journey 1: Marcus — Solo Owner-Operator (IFTA Pain Relief)

**Who:** Marcus, 42, solo owner-operator hauling general freight across 8 eastern states. Owns a 2019 Kenworth T680. Pays Motive $35/month for ELD compliance. Tracks IFTA mileage in a spiral notebook in the cab. Spends 4–6 hours every quarter reconstructing state-by-state mileage before the quarterly filing deadline.

**Opening Scene:** It's the third week of September — two weeks before the Q3 IFTA deadline. Marcus is at a truck stop in Kentucky, going through his spiral notebook trying to reconstruct which miles were driven in which states. He's been doing this for an hour. He searches TruckersReport for "IFTA software no contract" and finds a thread where three truckers recommend FleetSimple. He clicks.

**Rising Action:** Marcus creates an account from his phone. No credit card required. He downloads the FleetSimple driver app and enters his invite code. The GPS starts tracking immediately. Over the next week he drives his normal routes — FleetSimple captures every state-line crossing with a timestamp in the background. He doesn't think about IFTA at all.

**Climax:** On October 1st, Marcus opens FleetSimple → IFTA tab. His entire Q4 mileage by state is already populated. He adds his fuel receipts by photographing them from the cab. He reviews the pre-built IFTA report — 25 minutes total. He's never filed in under 2 hours before. He exports and files.

**Resolution:** Marcus converts from free trial to Solo plan ($49/month). He cancels his manual spiral notebook process permanently. When a fellow owner-operator asks about IFTA software, Marcus posts the TruckersReport thread. "I used to spend a Saturday on this. Now it's 25 minutes."

**Journey requirements revealed:** Background GPS, state-line detection, IFTA auto-generation, fuel receipt photo capture, IFTA export (PDF + CSV), trial-to-paid conversion, free trial with no credit card.

---

### Journey 2: Sandra — Micro-Fleet Owner (Samsara Escape)

**Who:** Sandra, 48, owns 4 refrigerated trucks hauling produce in the Southeast. Employs 4 drivers and a part-time dispatcher. Currently paying Samsara $35/truck/month ($140 total) under a 36-month contract entering its final year. Also paying TruckLogics $79.95/month for dispatch + IFTA. Total monthly software: ~$299/month.

**Opening Scene:** Sandra's Samsara contract expires in 6 weeks. She's been dreading the renewal for months — she knows Samsara will auto-renew for another 36 months if she doesn't cancel in writing within the 60-day window. Her dispatcher found FleetSimple via a YouTube video: "Samsara alternatives 2027 — cancel-anytime GPS for small fleets." Sandra schedules a 30-minute product demo.

**Rising Action:** Sandra signs up for Micro plan ($69/month for up to 5 trucks). She invites each driver to the mobile app via text invite codes — all 4 drivers are set up in under 10 minutes. Sandra sends Samsara the written cancellation notice. The transition happens over a single weekend: FleetSimple starts recording GPS from all 4 trucks' phones; Sandra's dispatcher assigns the first loads through the FleetSimple web dashboard.

**Climax:** End of first month: Sandra reviews her software bill. $69 (FleetSimple) vs. $299 (Samsara + TruckLogics). She logs the $230/month savings in her accounting system. She also checks the fleet map — all 4 trucks visible, load status current — and runs her first driver pay statements automatically. Her dispatcher notes the settlements used to take 2 hours manually every Friday; now it's a 10-minute review.

**Resolution:** Sandra is on month-to-month. She knows she can cancel tomorrow. She doesn't want to. She tells two other fleet owners in her produce hauling Facebook group about FleetSimple. Both sign up within a week.

**Journey requirements revealed:** Multi-truck account management, driver invite onboarding, fleet map with multiple trucks, load dispatch with status updates, driver settlements, per-truck pricing, cancellation-anytime mechanics clearly communicated.

---

### Journey 3: Carlos — Driver (App Simplicity)

**Who:** Carlos, 31, one of Sandra's drivers. Uses the FleetSimple driver app to log pickup confirmations, delivery status, and fuel receipts. He doesn't choose the software — Sandra does — but his experience determines whether it actually gets used.

**Opening Scene:** Carlos receives a text from Sandra with a FleetSimple invite link. He clicks, downloads the app, enters the invite code. The app shows him his current load. He sees a simple map and a "Update Status" button. He taps it. His status changes from "In Transit" to "At Consignee." Sandra sees the update on her dashboard in real-time.

**Rising Action:** Carlos drives his regular routes. The GPS runs in the background — he doesn't do anything. At fuel stops he taps the fuel receipt button, photographs the receipt, and that's it. He doesn't need to remember to log anything.

**Climax:** End of week, Carlos gets a notification that his pay statement is ready. He reviews it in the app — he can see the miles driven (GPS-verified), the fuel surcharge, and the net pay before deductions. He's never had this clarity before. His previous experience was waiting for Sandra's dispatcher to email an Excel file every Friday.

**Resolution:** Carlos has a pay statement he can verify. He doesn't call Sandra to ask "how did you calculate that?" The GPS miles are the source of truth for both parties.

**Journey requirements revealed:** Simple driver app (no trucking expertise required), one-tap status updates, background GPS (no driver management needed), fuel receipt photo capture, pay statement visibility in app, 5-minute onboarding.

---

### Journey 4: Trucking CPA (Referral Channel)

**Who:** Diane, CPA specializing in trucking clients. Has 35 owner-operator and small fleet clients. Handles quarterly IFTA filings for many of them. Recommends software when new clients ask.

**Opening Scene:** A new owner-operator client asks Diane: "What software should I use for IFTA?" Diane has recommended TruckLogics and QuickBooks separately before. She recently heard about FleetSimple from a trucking CPA forum thread. She logs in to FleetSimple's trial to evaluate the IFTA export format.

**Rising Action:** Diane reviews the IFTA report export: the state mileage table, the fuel purchase entries by state, and the timestamped GPS audit trail. She exports to CSV and imports into her workflow. It maps cleanly. She notes that the audit trail documentation means she can defend any IFTA filing in an audit without reconstructing data from memory.

**Climax:** Diane recommends FleetSimple to her new client and to two existing clients whose current tools don't have GPS integration. She tells them: "This is the one that actually handles both GPS mileage and IFTA filing in one place, and you can cancel anytime."

**Resolution:** Diane becomes an informal referral source. Three clients sign up in one month. FleetSimple reaches out to offer a CPA partner program (referral fee + free account for her practice). The trucking CPA channel becomes a structured acquisition vector.

**Journey requirements revealed:** Clean IFTA export in standard CSV format, audit trail documentation, pay statement reports for payroll, partner/referral program mechanics.

---

### Journey 5: Fleet Owner (Error Recovery — Driver GPS Dropout)

**Who:** Sandra, 4-truck fleet owner. One of her drivers (Miguel) is driving through rural Montana with spotty cellular coverage. His GPS tracking drops for 3 hours.

**Opening Scene:** Sandra checks her fleet map and sees Miguel's truck has been stationary for 3 hours. She calls — he's driving, just no cell signal. She needs to file IFTA at the end of the month. Will she have accurate mileage for those 3 hours?

**Rising Action:** Sandra checks the FleetSimple GPS trail for Miguel's truck. She can see the last recorded position before the dropout and the first recorded position after signal recovered. The system shows "GPS gap: 3h 12m — offline recording may be incomplete." She reviews the offline-stored GPS points synced when signal returned — the app had stored location every 30 seconds offline.

**Climax:** The offline GPS data fills most of the gap. For the remaining 12-minute gap at state-line crossing, FleetSimple flags the entry as "interpolated from offline data" in the IFTA audit trail, with the offline GPS points cited as evidence.

**Resolution:** Sandra can still file a defensible IFTA report. She understands the offline mode limitation and sets a policy that drivers notify her when entering low-coverage zones. The system handled the edge case gracefully rather than silently losing data.

**Journey requirements revealed:** Offline GPS recording with local storage and sync, GPS gap detection and clear user notification, interpolation transparency in audit trail, fleet owner visibility into data completeness.

### Journey Requirements Summary

| Capability Area | Revealed By Journey |
|----------------|---------------------|
| Background GPS with offline recording | Marcus, Carlos, Sandra (error recovery) |
| State-line crossing detection + IFTA report | Marcus |
| Fuel receipt capture (photo) | Marcus, Carlos |
| IFTA export (PDF + CSV) with audit trail | Marcus, Diane |
| Multi-truck fleet map | Sandra |
| Driver invite onboarding (5-min) | Sandra, Carlos |
| Load dispatch + status updates | Sandra, Carlos |
| Driver pay statements (auto-generated) | Carlos, Sandra |
| Multi-truck account with role separation | Sandra, Carlos |
| GPS gap detection + transparency | Sandra (error recovery) |
| Free trial (no credit card) | Marcus |
| Cancel-anytime mechanics clearly visible | Sandra |
| CPA-compatible IFTA export format | Diane |
| Partner/referral program | Diane |

---

## Domain-Specific Requirements

### IFTA Compliance

The International Fuel Tax Agreement (IFTA) requires licensed carriers to report fuel taxes quarterly across all member jurisdictions (48 US states + 10 Canadian provinces; MVP covers US 48 only). The core requirement is state-by-state mileage accuracy with fuel purchase records by state.

**IFTA filing requirements the product must satisfy:**
- Miles driven per IFTA jurisdiction per quarter, by vehicle
- Fuel purchased per IFTA jurisdiction per quarter, by vehicle
- Total miles driven across all jurisdictions
- Calculation of fuel tax owed per jurisdiction (miles × state MPG rate × state fuel tax rate − fuel purchased)
- Supporting documentation: dated trip records with odometer readings or GPS records acceptable as audit evidence

**IFTA audit defensibility standard:** GPS-recorded mileage is legally accepted as audit documentation when it includes timestamped location records. The product must generate audit-ready documentation — not just totals, but the underlying timestamped GPS records that produced them — so that any IFTA auditor can trace every mile to a GPS event.

**State rate table management:** IFTA fuel tax rates change quarterly per jurisdiction. The product must maintain current rate tables to generate accurate tax due calculations in the IFTA report.

### FMCSA Compliance Boundary

FleetSimple is **NOT an ELD and does NOT provide HOS compliance**. This boundary is a product decision and a regulatory necessity:
- FMCSA-certified ELDs require formal device registration, specific hardware certifications, and defined malfunction reporting protocols
- Marketing FleetSimple as an ELD would expose the product to FMCSA enforcement action
- The product's GPS tracking capability is explicitly positioned as GPS + IFTA tool, not HOS compliance

All user-facing messaging must be clear: FleetSimple tracks GPS for location and IFTA mileage. Hours of Service compliance requires a separate FMCSA-certified ELD. The product supports ELD integration via CSV mileage import for customers keeping their existing ELD.

### GPS Accuracy for IFTA

IFTA state-line crossing accuracy is a compliance requirement:
- State-line crossings must be detected accurately to assign mileage to the correct jurisdiction
- GPS polling frequency minimum: 1 point per 30 seconds while moving (balance of accuracy vs. battery drain)
- State boundary data: use authoritative GIS boundary files (US Census TIGER/Line shapefiles or equivalent) updated annually
- Accuracy target: State-line crossing detection within ±0.25 miles

### Risk Mitigations

| Risk | Mitigation |
|------|-----------|
| GPS mileage challenged in IFTA audit | Include timestamped state-crossing audit trail in all reports; document GPS mileage methodology; partner with trucking CPA for filing guidance |
| FMCSA rules phone-GPS as ELD requiring registration | Explicitly market as GPS + IFTA tool, NOT ELD; HOS compliance deferred to certified ELD partner; monitor FMCSA rulemaking |
| ELD CSV import format changes (Motive/Samsara) | Support generic CSV as primary path (no API dependency); official API as v2 premium; document supported formats |
| IFTA rate table errors | Maintain versioned rate tables with quarterly update process; display data-as-of date on every report |

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**1. BYOD Phone-as-GPS for Compliance-Grade IFTA Filing**
The key novel combination: existing commercial GPS tools either (a) require proprietary hardware or (b) use phone GPS for consumer/personal tracking only. FleetSimple applies phone GPS to a *regulated compliance use case* — IFTA state tax filing — with audit-trail documentation. This reframes the phone not as a tracking device but as a compliance instrument.

The innovation is not the GPS technology itself (mature) but the *compliance architecture built on it*: timestamped state-crossing events, legally defensible audit documentation, and automatic IFTA calculation — all derived from a background app on the driver's existing device.

**2. Cancel-Anytime as a Product Architecture Constraint**
Cancel-anytime is typically a marketing positioning claim. FleetSimple treats it as an architectural constraint: no hardware lock-in (BYOD), no data lock-in (export your data at any time), no billing surprises (month-to-month from day one), no auto-renewal traps. The product is designed such that the physical action of canceling requires zero friction — no phone call, no 60-day notice, no ETF calculation.

This is innovative in the fleet tracking market because every incumbent's business model is built on friction — hardware returns, long contracts, cancellation fees. A cancel-anytime architecture is structurally incompatible with the incumbent's monetization model, meaning incumbents cannot simply copy the positioning without destroying their existing revenue.

### Market Context

The cancel-anytime white space exists because: (1) incumbent fleet tracking platforms were built for 50+ truck enterprise fleets where long contracts and hardware deployment are expected; (2) ELD mandate enforcement (2017–2019) locked owner-operators into 3-year contracts during a compliance deadline rush; (3) no new entrant has successfully combined GPS + IFTA + dispatch at this price point without contracts.

### Validation Approach

The cancel-anytime claim must be validated operationally before launch:
- Billing system must support immediate cancellation with no grace-period charges
- Product must export full GPS history and IFTA data on cancellation request
- No dark patterns: cancel button visible in dashboard without contacting support
- Customer validation: at least 5 early adopters who explicitly say "I signed up *because* I could cancel anytime" in onboarding survey

The BYOD compliance-grade IFTA claim must be validated technically:
- File one complete IFTA quarter using FleetSimple GPS data
- Submit to IFTA jurisdiction for validation (use a real filing)
- Confirm audit trail documentation is accepted
- Engage one trucking CPA to review the audit trail format before launch

---

## SaaS Product Specific Requirements

### Multi-Tenancy Model

Each fleet owner has an isolated account (tenant). Drivers belong to one account. Data (GPS history, loads, settlements) is strictly account-scoped — no cross-account data visibility.

Account hierarchy:
- **Fleet Owner** (account admin): full access to all trucks, loads, GPS data, IFTA reports, settlements, billing
- **Dispatcher** (optional role): access to load creation, assignment, and truck status; no access to settlements or billing
- **Driver** (app-only user): access to their own loads and GPS status; no fleet-wide visibility

### Subscription Model

| Plan | Price | Trucks | Key Features |
|------|-------|--------|--------------|
| Solo | $49/month | 1 truck | GPS + IFTA + basic dispatch + driver app + settlements |
| Micro | $69/month | 2–5 trucks | All above + fleet map + multi-driver settlements |
| Small Fleet | $99/month | 6–15 trucks | All above + ELD CSV import + priority support |
| Annual prepay | -17% (2 months free) | Any tier | 10 payments = 12 months |

Additional trucks beyond tier limit: charged per-truck add-on.

### Onboarding Flow

Target: from signup to first GPS tracking event in under 10 minutes.

1. Fleet owner: Creates account (email + password) → enters fleet name + truck count → invites drivers via SMS/email invite code
2. Driver: Receives invite link → downloads app → enters invite code → grants location permissions → GPS starts immediately
3. No hardware setup. No professional installation. No credit card required for free trial.

Free trial: 30 days, no credit card required. Conversion prompt at Day 14: "Your first IFTA quarter is accumulating — ready to auto-file?"

### Data Portability

Cancel-anytime must be backed by data portability:
- Full GPS history export: CSV with all recorded GPS points (timestamp, lat/lng, state)
- IFTA reports: all generated quarterly reports available for download at any time
- Load history: all loads and driver pay statements exportable
- Available on demand in account settings; no support ticket required

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP — prove that GPS + IFTA auto-generation eliminates the quarterly filing burden for owner-operators, and that the cancel-anytime positioning converts.

**Build timeline estimate:** 8–12 weeks for core MVP (solo developer + one mobile contractor); 12–16 weeks for full P0 + P1 + P2 feature set.

**Resource Requirements:** 1 full-stack engineer (web + backend), 1 mobile engineer (iOS/Android), 1 PM/founder. Design can be lean initially.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Marcus journey (solo owner-operator → IFTA auto-generation)
- Sandra journey (multi-truck fleet → dispatch + GPS map)
- Carlos journey (driver → simple app with GPS + status updates)

**Must-Have Capabilities:**
- Background GPS (iOS + Android) with offline recording and state-line detection
- IFTA quarterly report (48 US states, PDF + CSV export, audit trail)
- Fleet map with real-time truck positions
- Load dispatch (create, assign, status updates)
- Driver mobile app (GPS + load status + fuel receipt photo)
- Driver settlements (per-load, fuel surcharge, deductions, pay statement PDF)
- ELD mileage CSV import (Motive, Samsara, generic)
- Account management (fleet owner + dispatcher + driver roles)
- Cancel-anytime billing with data export on cancellation

### Post-MVP Features

**Phase 2 (Growth — months 4–12):**
- OBD-II dongle integration
- DOT compliance dashboard (DQ files, medical cert tracking)
- Fuel card API integration (Fleetcor, WEX, AtoB)
- Load board integration (DAT or Truckstop.com)
- Maintenance reminders (mileage + date based)
- QuickBooks/FreshBooks CSV export
- Partner/referral program for trucking CPAs

**Phase 3 (Expansion — year 2+):**
- US-Canada IFTA (provincial compliance)
- Route profitability AI
- Fleet benchmarking (anonymized peer comparison)
- Financial services layer (factoring, fuel advance)
- 15–50 truck regional carrier tier with dispatcher workflow features

### Risk Mitigation Strategy

**Technical Risks:**
- Background GPS battery drain: mitigate by using low-power GPS mode (adaptive polling based on speed), tested against iOS and Android background execution restrictions
- State-line accuracy at highway speed: mitigate by testing against 200+ known highway state crossings, using high-resolution GIS boundary data, adjusting polling frequency near known state borders

**Market Risks:**
- Owner-operator distrust of new entrants: mitigate by free trial (no credit card), cancel-anytime, community-first launch in TruckersReport and Reddit before paid acquisition
- ELD revocation window closes before launch: mitigate by targeting January 12, 2027 compliance deadline; soft-launch in December 2026 to capture urgency window

**Resource Risks:**
- If team is smaller than planned: cut Phase 2 features entirely; Phase 1 MVP is the only launch gate
- Minimum viable: phone GPS + IFTA auto-generation alone justifies the $49/month price for Marcus persona; dispatch and settlements are differentiators, not table stakes

---

## Functional Requirements

### GPS Tracking & Location

- FR1: Fleet owner can view all trucks' real-time locations on a live map from the web dashboard
- FR2: Fleet owner can view a truck's last-known location when it is offline or not tracking
- FR3: Driver app records GPS background location while the driver is on a trip without requiring driver interaction
- FR4: Driver app stores GPS points locally when offline and syncs to the server when connectivity resumes
- FR5: System detects and records the timestamp and location of each US state-line crossing for each truck
- FR6: Fleet owner can view the GPS trail history for any truck for any date range
- FR7: System alerts the fleet owner when a truck's GPS tracking drops for more than 30 minutes during a scheduled trip

### IFTA Compliance & Reporting

- FR8: Fleet owner can view accumulated GPS mileage by US state for any truck for any date range
- FR9: System generates a quarterly IFTA report for any truck showing miles per state, fuel per state, and tax due calculation
- FR10: Fleet owner can export the IFTA report as PDF and as CSV
- FR11: IFTA report includes a timestamped audit trail of all state-crossing GPS events underlying the mileage totals
- FR12: Fleet owner can enter fuel purchase records (date, gallons, state, amount) manually
- FR13: Driver can photograph a fuel receipt to capture a fuel purchase record from the mobile app
- FR14: Fleet owner can import ELD mileage records via CSV (supports Motive, Samsara, and generic column-mapped format)
- FR15: System maintains current IFTA state fuel tax rate tables and applies them in report calculations
- FR16: Fleet owner can download all IFTA reports and underlying GPS data at any time, including after cancellation

### Load Dispatch & Operations

- FR17: Fleet owner can create a load with origin, destination, customer name, load reference number, and rate
- FR18: Fleet owner (or dispatcher) can assign a load to a driver and truck
- FR19: Driver receives a push notification when a load is assigned to them
- FR20: Driver can update load status (Confirmed / At Shipper / Loaded / In Transit / At Consignee / Delivered) with a single tap from the mobile app
- FR21: Fleet owner can view real-time load status for all active loads from the web dashboard
- FR22: Fleet owner can view the complete load history with GPS-verified miles per load

### Driver Settlements

- FR23: Fleet owner can configure a pay rate for each driver (per-mile rate or flat per-load rate)
- FR24: Fleet owner can configure a fuel surcharge formula per driver (percentage of load rate or per-mile amount)
- FR25: Fleet owner can record deductions against a driver's earnings (insurance, escrow, advances)
- FR26: System calculates driver pay for each completed load automatically using GPS miles and the configured pay formula
- FR27: System generates a weekly driver pay statement PDF showing all loads, gross pay, fuel surcharge, deductions, and net pay
- FR28: Driver can view their current and past pay statements from the mobile app

### Account & User Management

- FR29: Fleet owner can invite drivers by sending an SMS or email invite link that opens the driver app onboarding flow
- FR30: Fleet owner can create a dispatcher role with access to load management but not billing or settlements
- FR31: Fleet owner can deactivate a driver account when a driver leaves the fleet
- FR32: Fleet owner can add trucks (up to plan limit) and assign them to drivers
- FR33: Fleet owner can view account billing status, current plan, and invoice history from account settings
- FR34: Fleet owner can cancel the subscription immediately from account settings without contacting support
- FR35: Fleet owner can export all account data (GPS history, IFTA reports, load history, pay statements) before or after cancellation

### Onboarding & Trial

- FR36: New users can start a 30-day free trial without providing a credit card
- FR37: Driver can complete app onboarding in under 5 minutes using an invite code, including granting location permissions
- FR38: Fleet owner receives an in-app prompt at Day 14 of trial summarizing IFTA mileage accumulated and time remaining in trial
- FR39: Fleet owner can view a demo dataset in the dashboard before adding real trucks, to evaluate the product before committing data

---

## Non-Functional Requirements

### Performance

- Web dashboard: page loads under 2 seconds; map updates within 5 seconds of GPS event receipt
- IFTA report generation: completes within 30 seconds for any single vehicle for a full quarter of GPS data
- Driver app: status update round-trip (tap → fleet owner dashboard update) under 10 seconds on 4G LTE
- Background GPS polling: minimum 1 point per 30 seconds while vehicle is moving; adaptive polling (reduce to 1 point/5 minutes when stationary for > 10 minutes)

### Reliability & Offline Resilience

- Web dashboard uptime: 99.5% monthly (< 3.6 hours downtime/month)
- GPS recording: unaffected by server downtime — driver app stores locally, syncs when online; no GPS data loss from connectivity gaps up to 72 hours
- IFTA report generation: idempotent — re-running generation for the same period produces identical output

### Security & Data Privacy

- All GPS location data encrypted at rest (AES-256) and in transit (TLS 1.3)
- Fleet owner and driver data strictly account-scoped; no cross-account data access
- Driver location data retained for 3 years (IFTA audit statute of limitations) then purged, unless owner extends
- No sale of driver or fleet GPS data to third parties; no data broker agreements
- Session authentication: JWT with 24-hour expiry; refresh token rotation on mobile app
- Password minimum 12 characters; bcrypt hashing

### Mobile App Technical

- iOS: supports iOS 15+
- Android: supports Android 9+
- Background location: complies with iOS and Android background execution guidelines; app must pass App Store review for background GPS category
- Battery drain target: < 5% per hour of driving in background GPS mode
- Offline capability: GPS recording, load status updates queued, fuel receipt photos queued; all synced on reconnect
- App update: critical GPS accuracy updates deployed within 72 hours of discovery

### Scalability

- Initial capacity: 1,000 concurrent active GPS-reporting devices
- Growth target: architecture supports 10x growth (10,000 devices) with horizontal scaling, no re-architecture required
- IFTA report generation: queue-based, handles 100 concurrent report generation requests without degradation

### Integration

- ELD CSV import: supports Motive export format, Samsara export format, and generic CSV with column mapping UI
- IFTA report PDF: generated on-demand server-side, standards-compliant PDF/A format for archival
- IFTA state rate data: sourced from IFTA Inc. official publications; updated each quarter
- State boundary GIS data: US Census Bureau TIGER/Line shapefiles; updated annually

---

*PRD complete: 2027-01-01*
*Input documents: trucking-owner-operator-tms shortlisted idea, market research 2026-10-25, product brief 2027-01-01*
*Next steps: Architecture decisions → Epics & Stories → AutoMVP implementation*
