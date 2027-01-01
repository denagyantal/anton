---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/trucking-owner-operator-tms.md
  - _bmad-output/planning-artifacts/research/market-trucking-owner-operator-tms-research-2026-10-25.md
workflowType: product-brief
lastStep: 6
author: Root
date: 2027-01-01
---

# Product Brief: FleetSimple — GPS + IFTA + Dispatch for Owner-Operators

---

## Executive Summary

**FleetSimple** is the first cancel-anytime, no-hardware-required platform combining GPS tracking, IFTA auto-calculation, load dispatch, and driver settlements for 1-15 truck owner-operators and small US fleets — priced at $49-99/month with zero contracts and zero cancellation fees.

The trucking software market has a documented, acute "middle market gap." Entry-level tools (TruckingOffice, TruckLogics, ITS Dispatch) top out at 5-10 trucks and lack integrated GPS. Enterprise platforms (Samsara, Motive, Verizon Connect) require 3-year contracts, $99-450/vehicle proprietary hardware, and charge early-termination fees equaling the full remaining contract balance — as high as $42,000 for a 50-truck fleet. No product at $49-99/month currently delivers all four capabilities (GPS + IFTA + dispatch + settlements) in a single cancel-anytime tool.

The timing is acute: FMCSA's November 2026 mass ELD revocation (133 devices; replacement deadline January 12, 2027) is driving hundreds of thousands of owner-operators to urgently seek replacement GPS + compliance tools. The cancel-anytime positioning directly attacks the industry's most documented pain point: contract lock-in.

The addressable market is 450,000+ US micro-fleet carriers (under 10 trucks), of which 40-50% have NO GPS tracking and virtually none have an all-in-one GPS + IFTA + dispatch tool without a multi-year commitment. At $59/month average, 500 customers = $29,500 MRR — achievable within 12 months through community marketing in TruckersReport, Reddit, and trucking Facebook groups.

**Score: 82/105 — Tier 1: EXPLORE FURTHER (upgraded to BUILD based on market research validation)**

---

## Core Vision

### Problem Statement

95.5% of US motor carriers operate fewer than 10 trucks. Yet every GPS fleet tracking tool forces these small operators into one of two broken choices:

1. **Enterprise GPS tools with 3-year contracts** (Samsara, Motive, Verizon Connect, Azuga): Require $99-450/vehicle in proprietary hardware, 12-36 month minimum contracts, and early termination fees equal to the full remaining contract balance. Samsara's documented ETFs range from $640 to $42,000+. Motive's Trustpilot score is 1.7/5. Verizon Connect is explicitly "not recommended for fleets under 20 vehicles." Azuga auto-renews for a full new term if the 60-day cancellation window is missed, with 8% fee increases at renewal.

2. **Entry TMS tools without GPS** (TruckingOffice, TruckLogics, Truxello): Provide dispatch, IFTA, and driver settlements but require a *separate* GPS/ELD subscription (another $25-50/truck/month from Motive or Samsara), forcing owner-operators to pay twice and manually connect data between systems.

The practical consequence: A typical 3-truck owner-operator today pays $218-248/month fragmented across Motive ($75-105) + TruckLogics ($79.95) + QuickBooks ($15) + load board ($49). They still spend 15-20 hours per week on manual IFTA mileage tracking across state lines.

The FMCSA's November 2026 mass ELD revocation (133 devices revoked; January 12, 2027 compliance deadline) has made this acute. Hundreds of thousands of owner-operators are urgently replacing ELD and GPS infrastructure.

### Problem Impact

**Operational cost**: Manual IFTA tracking consumes 6-20 hours per quarter for small carriers operating without automated GPS mileage recording. An IFTA audit with GPS-reconstructed mileage resulted in a documented $5,500 fine in a TruckersReport case study. Quarterly IFTA deadlines create panic-buying events four times per year.

**Financial entrapment**: Contract horror stories are a primary social proof driver in owner-operator communities — they are shared widely and generate visceral anger. Examples documented in research:
- Verizon Connect: $39,000+ lock-in for non-working service
- Motive: Remaining multi-year balance charged after cancellation attempt; repeated dropped calls when requesting to cancel
- Samsara: $10,000 auto-renewal charge appearing on a credit card with no prior notification; charges continuing two years after documented cancellation
- Azuga: Cancellation fees exceeding $7,000; auto-renewal if 60-day notice window missed

**Trust crisis**: Every major GPS fleet tracking brand in the owner-operator segment carries documented BBB complaints and negative community reputation. This creates an enormous trust gap — and an enormous opportunity for a transparent, cancel-anytime alternative.

**ELD revocation forcing event**: FMCSA's November 12, 2026 mass revocation created an urgent replacement cycle. Drivers using revoked ELDs now receive immediate Out of Service orders. Carriers face penalties up to $19,246 per violation. This is the most acute near-term acquisition window in the market's history.

### Why Existing Solutions Fall Short

| Category | Representative Tools | Key Failure Mode |
|----------|---------------------|-----------------|
| Enterprise GPS (contract) | Samsara, Motive, Verizon Connect, Azuga | 3-year contracts; $99-450/vehicle hardware; ETF = full remaining balance; auto-renew traps |
| No-contract GPS (tracking only) | Bouncie ($8/mo), Spytec ($15/mo), Rhino ($20/mo), Matrack ($15/mo) | GPS tracking only — no IFTA, no dispatch, no driver settlements |
| TMS / Dispatch (no GPS) | TruckingOffice ($25/mo), TruckLogics ($80/mo), Truxello ($29/mo) | Dispatch + IFTA + settlements but NO integrated GPS; require separate Motive/Samsara subscription |
| IFTA-only | FleetCollect ($24/mo), ExpressIFTA ($15/filing) | IFTA only; no dispatch, no driver settlements, no fleet map |
| Combined new entrants | TenTrucks ($145/mo for 5 trucks) | All-in-one but 2-3x the target price; still contract-optional |

**The white space is unoccupied**: No product at $49-79/month currently delivers all five in a single no-contract tool:
- Cancel-anytime (no contract, no ETF)
- GPS tracking via phone BYOD (no proprietary hardware)
- IFTA auto-calculation from GPS mileage
- Dispatch / load management
- Driver settlements

### Proposed Solution

**FleetSimple** — GPS tracking + IFTA auto-calculation + dispatch + driver settlements for 1-15 trucks. No contracts. No proprietary hardware. Cancel any day.

**Core product mechanics:**
- **Phone-as-GPS**: The driver installs the FleetSimple mobile app. The app runs GPS tracking in the background, automatically recording state-line crossings and mileage by US state.
- **IFTA auto-generation**: Each quarter, the system calculates fuel-adjusted state mileage from GPS data and generates a ready-to-file IFTA report with full audit trail (timestamped state-crossing events).
- **Dispatch**: Fleet owner assigns loads to drivers via web dashboard. Drivers update status (at shipper, loaded, in transit, delivered) from the mobile app. Real-time map shows all trucks.
- **Driver settlements**: Per-load rate plus fuel surcharge formula, minus deductions, generates a pay statement automatically. Eliminates the weekly Excel pay calculation process.
- **ELD import**: For owner-operators already using Motive or Samsara for HOS logs, import mileage via CSV for IFTA without replacing the existing ELD.

**Positioning statement:**
> "GPS + IFTA + Dispatch. No 3-year contracts. No cancellation fees. Cancel any day. Keep your phone as your GPS."

### Key Differentiators

1. **Contract freedom as a core product feature, not just a marketing claim**: Cancel-anytime is the product's primary architectural constraint — no lock-in mechanics, no auto-renewing fees, no proprietary hardware that creates sunk cost.

2. **BYOD phone GPS eliminates hardware barrier**: Zero upfront hardware cost vs. $99-450/vehicle for Samsara/Motive. No professional installation. No hardware lock-in. The driver's existing smartphone is the GPS device.

3. **The only sub-$100/month all-in-one**: GPS + IFTA + dispatch + settlements in a single product at $49-99/month. No competitor occupies this price point with all four capabilities.

4. **IFTA auto-generation from GPS mileage**: Eliminates the primary administrative burden of small fleet ownership — 6-20 hours of manual quarterly filing — with GPS-backed audit trail documentation.

5. **ELD revocation crisis positioning**: Uniquely positioned to capture the January 2027 urgency wave as hundreds of thousands of owner-operators replace revoked ELD devices and want integrated GPS + IFTA replacement in one cancel-anytime tool.

6. **Community trust as moat**: Owner-operators trust TruckersReport and Reddit far more than vendor marketing. A genuinely cancel-anytime product with transparent pricing earns community advocacy that contract-trap competitors can never access.

---

## Target Users

### Primary Users

**Persona 1: Marcus — Solo Owner-Operator (1 truck)**

- **Background**: Marcus, 42, is an independent owner-operator hauling general freight across 8 eastern states. He owns a 2019 Kenworth T680, pays Motive $35/month for ELD compliance, and tracks IFTA mileage manually in a spiral notebook he keeps in the cab. Every quarter he spends a Saturday reconstructing state-by-state mileage from his logbook — a 4-6 hour process he dreads.
- **Current tools**: Motive (ELD only), Excel (IFTA, pay tracking), paper invoices, QuickBooks Self-Employed ($15/mo)
- **Pain points**: Manual IFTA tracking is time-consuming and error-prone; he can't easily see his monthly profitability by load; he heard about a fellow owner-operator who got a $5,500 IFTA audit fine and it scared him; he's on a month-to-month Motive plan but knows their contracts are a trap
- **Willingness to pay**: $29-49/month for cancel-anytime GPS + IFTA; strong LTD interest at $149
- **Purchase trigger**: IFTA quarter deadline approaching, or news about ELD revocations making him anxious about his current setup
- **Success looks like**: Files quarterly IFTA in under 30 minutes with confidence; sees exactly which loads are profitable before accepting them; knows he can cancel FleetSimple tomorrow with no penalty
- **Aha moment**: First IFTA quarter where the report is auto-generated and ready to file — he just reviews and submits. Saves 5+ hours.

**Persona 2: Sandra — Micro-Fleet Owner (3-5 trucks)**

- **Background**: Sandra, 48, owns 4 refrigerated trucks hauling produce in the Southeast. She employs 4 drivers and uses a part-time dispatcher. She's currently paying Samsara $35/truck/month ($140 total) under a 36-month contract she signed two years ago — she's locked in for another year and has already told her dispatcher "the first thing we do when this contract ends is leave Samsara." She uses TruckLogics ($79.95/month) for dispatch and settlements, which imports mileage from Samsara for IFTA.
- **Current tools**: Samsara (GPS + ELD, $140/mo), TruckLogics (dispatch + IFTA, $79.95/mo), QuickBooks ($30/mo), DAT load board ($49/mo). Total: ~$299/month
- **Pain points**: Paying twice (Samsara + TruckLogics) for overlapping features; Samsara contract lock-in anger; when she added a 5th truck last year Samsara started a new 36-month contract for that truck; driver pay calculations still require her dispatcher to review manually
- **Willingness to pay**: $69-79/month for all 4 trucks if it genuinely replaces Samsara + TruckLogics
- **Purchase trigger**: Samsara contract expiry; any Samsara price increase; new truck purchase that would trigger a new Samsara 36-month term
- **Success looks like**: Single dashboard showing all 4 trucks on a map, load status, and IFTA compliance; driver pay statements generated automatically each week; monthly software bill under $100 with no contract anxiety
- **Aha moment**: First month she cancels Samsara + TruckLogics and pays $69 instead of $220. The savings are the conversion event.

### Secondary Users

**Persona 3: Driver — The App User**

- **Background**: Carlos, 31, is one of Sandra's drivers. He uses the FleetSimple driver app to log pickup confirmations, delivery status, and fuel receipts. He doesn't choose the software — Sandra does — but his experience with the mobile app determines whether it actually gets used.
- **Key needs**: Simple mobile app that doesn't drain the phone battery; easy status updates at pickup/delivery (one tap); no training required; fuel receipt photo capture for IFTA
- **Pain point with current tools**: Motive's driver app has complex HOS logging that Carlos finds confusing; he often calls Sandra to confirm what to log
- **Success**: One-tap status updates; fuel receipt photo = automatic IFTA fuel entry; no driver training required beyond a 5-minute onboarding

**Persona 4: Trucking CPA / Bookkeeper**

- **Background**: Diane is a CPA who specializes in trucking clients. She has 35 owner-operator and small fleet clients, handles their quarterly IFTA filings, and is the person who recommends software to new clients.
- **Role in decision**: High-influence recommender. When a new owner-operator client asks "what software should I use?", Diane's answer is the likely outcome.
- **Key needs**: Clean IFTA export in standard format (state mileage by quarter); audit trail documentation; driver settlement reports for payroll processing
- **Success**: FleetSimple IFTA report imports directly into her workflow without manual reformatting; she recommends FleetSimple to new clients as the affordable, no-contract default

### User Journey

**Discovery:**
- Marcus discovers FleetSimple on TruckersReport after searching "IFTA software owner operator no contract" — finds a thread where 3 truckers recommend it
- Sandra discovers FleetSimple via a YouTube video titled "Samsara alternatives 2027 — cancel-anytime GPS for small fleets"
- Diane discovers FleetSimple when a client asks her recommendation and she finds FleetSimple on a trucking CPA forum recommendation thread

**Onboarding:**
- Marcus downloads the mobile app, creates an account, enters his truck and routes — GPS starts tracking immediately; no hardware setup
- First IFTA report generation preview is available within 48 hours of driving (system shows state mileage accumulating in real-time)
- 30-day free trial, no credit card required; conversion offer at day 14 with "your first IFTA quarter is in X weeks — ready to auto-file?"

**Core Usage (Marcus):**
- App runs background GPS every drive day; Marcus doesn't think about IFTA
- At quarter end, Marcus opens FleetSimple → IFTA tab → reviews pre-populated state mileage + fuel receipts he uploaded via photo → exports/files
- Time to file: 25-30 minutes (vs. 4-6 hours manually)

**Core Usage (Sandra):**
- Morning: opens web dashboard, sees all 4 trucks on map with load status
- Dispatcher assigns loads; drivers update status from mobile app; Sandra sees ETA updates
- Friday: opens Settlements tab; reviews auto-generated pay statements; approves and exports to payroll

**Aha moment:**
- Marcus: Files first quarterly IFTA in 25 minutes with audit-trail documentation. "I used to spend a Saturday on this."
- Sandra: Reviews monthly software bill — $79 vs $220 (old Samsara + TruckLogics) — with a cleaner dashboard and no contract anxiety.

**Long-term retention:**
- IFTA filing 4x/year creates mandatory re-engagement touchpoints; the product is embedded in compliance workflow
- Each quarter of GPS-backed IFTA history that accumulates in FleetSimple creates data lock-in that makes switching costly — without any contractual lock-in
- Successful owner-operators add trucks over time; fleet growth = natural revenue expansion (per-truck pricing)

---

## Success Metrics

### User Success Metrics

**Primary user outcome — IFTA time savings:**
- **Target**: 80% of active users file quarterly IFTA without manual spreadsheet work (measured by IFTA report exports)
- **Measurement**: Track percentage of users who generate and export IFTA reports from FleetSimple vs. zero IFTA feature usage
- **Baseline**: Current manual process = 4-20 hours/quarter; target = under 45 minutes

**Core engagement — daily GPS tracking:**
- **Target**: 70% of registered trucks log active GPS miles at least 4 days per week
- **Measurement**: Daily GPS tracking sessions per truck in the mobile app
- **Rationale**: GPS usage is the foundation of IFTA accuracy; drop-off here means the IFTA feature becomes unreliable, which causes churn

**Driver app adoption:**
- **Target**: For multi-truck accounts (2+ trucks), 80% of drivers complete at least one load status update per week within 30 days of account creation
- **Measurement**: Load status events in driver app per account per week

**IFTA audit readiness:**
- **Target**: 95% of IFTA reports generated include state-crossing timestamps for audit documentation (the core trust signal)
- **Measurement**: Audit trail completeness score per generated IFTA report

### Business Objectives

**Month 3 (Launch validation):**
- 50 active paying accounts (first revenue validation)
- $0 churn in month 3 (early adopters retained through first IFTA quarter)
- NPS > 40 from early adopter survey (trucking community will only refer if genuinely satisfied)
- TruckersReport + Reddit thread presence (at least 5 organic community mentions)

**Month 6 (Community growth):**
- 150 active accounts
- $8,850 MRR (at $59 average)
- First 3 trucking CPA referral partners identified
- App Store rating > 4.2 (critical for organic mobile discovery)

**Month 12 (MRR milestone):**
- 500 active accounts
- $29,500 MRR
- Net Revenue Retention > 90% (compliance stickiness validates the model)
- <$250 CAC from community channels (TruckersReport, Reddit, YouTube)

**Month 18 (Scale validation):**
- 1,000 active accounts
- $59,000 MRR
- Organic referral rate > 30% of new signups (community word-of-mouth as primary acquisition channel)
- Churn rate < 3%/month (compliance tool benchmark)

### Key Performance Indicators

| KPI | Target | Measurement Method | Cadence |
|-----|--------|-------------------|---------|
| Active paying accounts | 500 by month 12 | Subscription dashboard | Monthly |
| MRR | $29,500 by month 12 | Revenue tracking | Monthly |
| Monthly churn rate | < 3% | Cancelled accounts / total accounts | Monthly |
| IFTA report exports (active users) | > 80% export quarterly | Feature usage analytics | Quarterly |
| Daily GPS tracking rate | > 70% of trucks active 4+ days/week | GPS session analytics | Weekly |
| App Store rating | > 4.2 stars | App Store / Google Play | Monthly |
| CAC (community channels) | < $250 | (Marketing spend) / new accounts | Monthly |
| Net Revenue Retention | > 90% | MRR expansion - MRR contraction | Monthly |
| Community mentions (organic) | 20+ per month by month 6 | Brand monitoring (TruckersReport, Reddit) | Monthly |
| IFTA audit trail completeness | > 95% of reports | Automated completeness check | Per report |
| Time-to-first-IFTA-report | < 30 days after signup | Feature activation analytics | Cohort |
| Driver app activation (multi-truck) | > 80% of drivers active within 30 days | Driver app events | Cohort |

**Leading indicator (most predictive of long-term retention):**
> First IFTA report generated within 90 days of account creation → predicts 85%+ 12-month retention.

Customers who use FleetSimple for one complete IFTA quarter become sticky because: (a) they have a quarter of GPS history they don't want to lose, (b) they've saved meaningful time, (c) the next quarter's report is already accumulating automatically.

---

## MVP Scope

### Core Features

**P0 — Must have for launch (the product cannot be sold without these):**

1. **Phone GPS background tracking**
   - iOS + Android mobile app
   - Background GPS runs while driving; no driver interaction required during trips
   - Automatic state-line crossing detection with timestamp and location
   - Battery-optimized (acceptable drain: < 5% per hour of driving)
   - Offline-capable: stores GPS points locally, syncs when connected

2. **IFTA quarterly report auto-generation**
   - Aggregates GPS mileage by US state (all 48 IFTA member states)
   - Calculates IFTA-required metrics: total miles, taxable miles per state, fuel purchased per state
   - Generates downloadable quarterly IFTA summary report (PDF + CSV)
   - Includes audit trail: timestamped state-crossing events for each trip
   - Fuel receipt entry: manual amount entry + optional photo upload
   - ELD mileage CSV import: supports Motive, Samsara, and generic CSV for customers keeping their existing ELD

3. **Real-time fleet map**
   - Web dashboard showing all trucks on a live map with current location
   - Last-known location when truck is offline (GPS polling)
   - Truck status indicator (moving, stopped, at shipper, at consignee)

**P1 — Required for meaningful differentiation vs. GPS-only tools:**

4. **Basic load dispatch**
   - Fleet owner creates a load (origin, destination, customer, load reference, rate per mile)
   - Assign load to driver from web dashboard
   - Driver receives load notification in mobile app
   - Driver updates status: Confirmed → At Shipper → Loaded → In Transit → At Consignee → Delivered
   - Fleet owner sees real-time status updates on web dashboard

5. **Driver mobile app**
   - Load status updates (one-tap at each checkpoint)
   - Fuel receipt photo capture (IFTA fuel entry)
   - Current load details visible in-app
   - GPS runs automatically in background — no driver GPS management required
   - Simple onboarding: download app → enter invite code → done (< 5 minutes)

**P2 — High value, included in launch for differentiation:**

6. **Driver settlements (basic)**
   - Per-load rate (flat rate or rate-per-mile × GPS miles)
   - Fuel surcharge formula (configurable percentage or per-mile rate)
   - Deductions (insurance, escrow, advances)
   - Weekly pay statement PDF generated per driver
   - Eliminates the Excel pay calculation workflow

7. **ELD mileage import (CSV)**
   - Import miles from Motive, Samsara, or generic CSV
   - Maps imported mileage to state breakdown for IFTA
   - Allows customers to keep existing ELD for HOS compliance while using FleetSimple for IFTA + dispatch

### Out of Scope for MVP

**Deferred — explicitly not in v1:**

- **ELD / HOS logging**: FleetSimple is NOT an ELD and does NOT replace HOS compliance. This is explicitly out of scope to avoid FMCSA ELD device registration requirements. Marketing must be clear: FleetSimple tracks GPS and calculates IFTA; HOS compliance requires a certified ELD partner.
- **OBD dongle integration**: Hardware complexity and supply chain management deferred to v2. BYOD phone GPS is the MVP GPS method.
- **DOT compliance dashboard**: Driver qualification files, medical certificates, drug clearinghouse integration — deferred to v2 (compliance module).
- **Load board integration** (DAT, Truckstop.com): API integration with load boards is a v2 feature; MVP loads are entered manually by dispatcher or owner.
- **Fuel card API integration** (Fleetcor, WEX, AtoB, Mudflap): Automatic fuel receipt import from fuel cards deferred to v2; MVP uses manual fuel receipt entry + photo.
- **Route optimization**: AI/ML route recommendations are out of scope for MVP.
- **US-Canada cross-border IFTA**: International fuel tax treaty handling (IFTA for Canadian provinces) is deferred; MVP covers US 48 IFTA states only.
- **Maintenance reminders**: Oil change / inspection reminders by mileage or date deferred to v2.
- **Accounting integration** (QuickBooks, FreshBooks): API integration for automated bookkeeping deferred to v2; MVP exports CSV/PDF.
- **AppSumo LTD**: LTD sales strategy can follow once product is in market; MVP pricing is month-to-month subscription with 30-day free trial.
- **Dashcam integration**: Video + AI safety features are enterprise territory; explicitly out of scope.

### MVP Success Criteria

The MVP is validated and ready to scale when **all three gates pass**:

**Gate 1 — Problem validation (Month 1-2):**
- 20 paying customers (post-free-trial conversion) with zero cancellations in month 1
- At least 10 of 20 customers use the IFTA report feature for at least one quarter filing
- NPS survey of first 20 customers yields score > 35

**Gate 2 — Retention signal (Month 3):**
- Month 3 churn < 5% (i.e., at least 19 of 20 early adopters still paying)
- At least 3 organic community mentions (TruckersReport, Reddit, trucking Facebook groups) from customers who were not incentivized to post
- At least 2 customers who self-describe as "had a bad experience with Samsara/Motive" and converted

**Gate 3 — Growth signal (Month 6):**
- 100 active accounts without paid advertising (community-only acquisition)
- CAC < $300 (total community marketing spend / new paying accounts)
- At least one unsolicited referral chain (Customer A referred Customer B who referred Customer C)

When all three gates pass: expand to paid acquisition, launch LTD founding member offer in trucking communities, and begin v2 feature development (OBD integration, DOT compliance dashboard, fuel card APIs).

### Future Vision

**18-24 months (v2 — Compliance Platform):**
- OBD-II dongle integration: Optional $30-60 one-time hardware for customers wanting vehicle telematics (engine codes, odometer sync, fuel efficiency)
- DOT compliance dashboard: Driver qualification files, medical certificate expiry alerts, drug clearinghouse enrollment tracking
- US-Canada IFTA: Cross-border support for carriers operating into Canadian provinces
- Fuel card API: Automatic fuel receipt import from Fleetcor, WEX, AtoB eliminating manual fuel entry entirely
- Maintenance reminders: Mileage-based and date-based reminders for oil changes, tire rotations, DOT inspections
- Load board integration: DAT or Truckstop.com API to pull posted loads directly into dispatch queue

**24-36 months (v3 — Intelligence Layer):**
- Route profitability AI: Recommend load acceptance/rejection based on historical profitability by route, customer, fuel cost
- Predictive maintenance: OBD data + mileage patterns predict maintenance events before they cause breakdowns
- Fleet benchmarking: Anonymous comparison of revenue-per-mile, fuel efficiency, and IFTA compliance accuracy vs. anonymized peer fleet cohorts
- Partner ecosystem: Trucking CPAs, freight brokers, insurance partners integrated as certified FleetSimple partners with referral mechanics

**3-5 years (Platform Vision):**
- Financial services layer: Factoring integration, fuel advance, insurance rate optimization based on GPS safety data
- Freight marketplace: Direct shipper-carrier matching for owner-operators with verified FleetSimple compliance records
- Scale into 15-50 truck "small regional carrier" segment with dispatcher-role features, multi-user permissions, and advanced reporting
- International expansion: Canadian carriers (provincial IFTA + ELD requirements), UK/EU fleet tracking (different compliance framework)

**The long game:**
FleetSimple's defensible moat is trust in a trust-deficient market. Every quarter of GPS-backed IFTA history that accumulates makes switching costly without creating contractual lock-in. The cancel-anytime positioning that drives initial acquisition becomes the retention mechanism — customers who CAN leave and DON'T become the most powerful word-of-mouth source in the community. The trucking community is small, word-of-mouth is fast, and the bar set by Samsara and Motive is so low that a genuinely honest product earns evangelical advocacy.

---

## Strategic Notes

### Go-to-Market: January 2027 Launch Window

The FMCSA November 2026 mass ELD revocation (133 devices; January 12, 2027 compliance deadline) creates the strongest launch window in this market's history. Positioning: "ELD revoked? Here's a cancel-anytime replacement that also handles IFTA and dispatch."

**Launch sequence:**
1. Pre-launch: Post free IFTA mileage calculator in TruckersReport + r/OwnerOperators (lead gen, no subscription required)
2. Launch: Announce FleetSimple in TruckersReport Owner Operators subforum with founding member offer ($149 one-time for 24 months, limited to first 100 accounts)
3. Community seeding: YouTube video "Best GPS for owner operators 2027 — cancel-anytime alternative to Samsara"
4. CPA outreach: Contact top 20 trucking CPAs via LinkedIn with partnership offer (referral fee + free account for their practice)

### Pricing Architecture

| Tier | Price | Trucks | Key Included Features |
|------|-------|--------|-----------------------|
| Solo | $49/month | 1 truck | Phone GPS + IFTA + basic dispatch + driver app + settlements |
| Micro | $69/month | 2-5 trucks | All above + fleet map + multi-driver settlements |
| Small Fleet | $99/month | 6-15 trucks | All above + compliance alerts + ELD CSV import + priority support |
| Annual prepay | -17% | Any tier | 10 payments = 12 months (2 months free) |
| Founding Member LTD | $149 one-time | 1 truck | All features; 24-month access; limited to first 100 accounts |

### Risk Register

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| GPS mileage IFTA audit challenge | Medium | High | Include timestamped state-crossing audit trail; document GPS mileage methodology; partner with trucking CPA for filing guidance |
| ELD integration API changes (Motive/Samsara) | Medium | Medium | Support CSV import as primary path (no API dependency); official API as v2 premium feature |
| Competitive response (TruckLogics adds GPS) | Low short-term | High long-term | 18-24 month window; community trust moat; move fast on v2 features |
| FMCSA rules phone-GPS as ELD (requiring device registration) | Low | High | Explicitly market as GPS + IFTA, NOT as ELD; HOS compliance explicitly deferred to partner ELD |
| LTD community buyer mismatch (AppSumo vs truckers) | Medium | Low | Sell LTD direct in trucking communities, not AppSumo |

---

*Product Brief completed: 2027-01-01*
*Next steps: Create PRD (create-prd workflow) → Architecture decisions → Epics & Stories → AutoMVP implementation*
