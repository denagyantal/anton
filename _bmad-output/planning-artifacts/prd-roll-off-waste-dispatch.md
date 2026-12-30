---
stepsCompleted:
  - step-01-init.md
  - step-02-discovery.md
  - step-02b-vision.md
  - step-02c-executive-summary.md
  - step-03-success.md
  - step-04-journeys.md
  - step-05-domain.md
  - step-06-innovation.md
  - step-07-project-type.md
  - step-08-scoping.md
  - step-09-functional.md
  - step-10-nonfunctional.md
  - step-11-polish.md
  - step-12-complete.md
inputDocuments:
  - ideas/shortlisted/roll-off-waste-hauler-dispatch-software.md
  - _bmad-output/planning-artifacts/research/roll-off-waste-dispatch-market-research.md
  - _bmad-output/planning-artifacts/brief-roll-off-waste-dispatch.md
workflowType: 'prd'
classification:
  projectType: saas_b2b
  domain: field_service_operations
  complexity: medium
  projectContext: greenfield
date: '2026-12-30'
author: Root
---

# Product Requirements Document — RollDispatch

**Author:** Root
**Date:** 2026-12-30
**Status:** Complete
**Source Idea Score:** 86/105 — Tier 1 (Strong Opportunity)

---

## Executive Summary

RollDispatch is a container-centric dispatch operating system for independent roll-off waste haulers running 5–20 trucks doing 18–22 jobs per day. It replaces the Excel + WhatsApp + whiteboard trifecta that defines small-fleet roll-off dispatch with a purpose-built platform: a drag-and-drop daily job board, same-day cascade change management, a container history card for every dumpster in rotation, a dead-simple driver mobile app requiring zero training, and auto-generated invoices from delivery confirmations — priced at $99–199/month flat with no annual contract.

The US market has 48,091 registered waste carriers, 2,900+ roll-off container companies, and 3,272 new registrations in 2025 alone. 80% of operators run 4 or fewer drivers and are systematically underserved. The competitive gap is not about price alone — it is about dispatch depth: no affordable tool ($0–99/month) is built for the specific operational intensity of same-day roll-off orders, 60–70 containers across multiple landfills, and driver-level accountability without requiring truck drivers to learn complex software. CurbWaste ($250–300/driver/month), ServiceCore ($300–800+/month), and McLeod/Trimble ($5,000+/month) are categorically inaccessible for the 7-truck independent shop doing $700K in annual revenue.

### What Makes This Special

RollDispatch's differentiating architecture is **container-centric**: every container is a first-class entity with its own persistent history card — not an attribute of a job record. This is the technical foundation that makes three capabilities possible simultaneously: (1) a dispatcher can answer "where is container #47?" in 5 seconds instead of calling three landfills; (2) days-on-site alerts fire before containers go unbilled; (3) the billing leakage report surfaces the $500–2,000/month in overage fees and missed charges that fall through the cracks of every spreadsheet-based workflow.

The second differentiator is **same-day cascade management** — built specifically for the scenario that breaks every other affordable tool: 3 orders arrive simultaneously, one customer reschedules, one truck hits traffic. In RollDispatch, one edit propagates automatically to the driver's app notification, the job record, the billing preview, and a conflict alert if the change creates a scheduling collision. This is not a feature — it is the product's reason for existing.

The third is a **driver app that works without training**. Dispatchers dispatching 10-truck operations on a Wednesday morning cannot run a training session. The app is a single-screen tap interface: job list → tap job → tap status → take photo → done. QR code on container for quick lookup. Bilingual (English + Spanish) from day one.

### Project Classification

- **Project Type:** B2B SaaS — web + mobile, subscription, multi-tenant
- **Domain:** Field service operations / waste hauling vertical SaaS
- **Complexity:** Medium — no regulated compliance requirements; moderate technical complexity (real-time sync, offline mobile, multi-tenant data isolation)
- **Project Context:** Greenfield — new product targeting a whitespace market segment

---

## Success Criteria

### User Success

**Dispatcher (primary):**
- Dispatcher can find any container's current status and location within 10 seconds
- All job edits propagate to driver app within 30 seconds of change
- End-of-day invoice generation for all completed jobs takes under 10 minutes (down from 40)
- Dispatchers complete onboarding (containers imported, drivers added, first job created) within 60 minutes on Day 1

**Driver (make-or-break user):**
- Drivers make their first status update within 10 minutes of app download, without dispatcher assistance
- 70%+ of enrolled drivers remain active daily after 30 days
- Driver app performs correctly on 2G/3G field connectivity

**Owner (economic buyer):**
- Operators report recovering $500–2,000/month in previously unbilled overage fees and missed charges within first 60 days
- Trial-to-paid conversion ≥ 20% within 30-day free trial window
- Month-2 churn < 8% (product delivers sustained operational value, not just novelty)

**Aha Moments (Validation Signals):**
1. Week 1: First same-day cascade change handled without a WhatsApp message
2. Week 2: First "where is my container" dispute resolved in 5 seconds using container history card
3. Month 2: First billing leakage report run; operator identifies previously uncaptured revenue

### Business Success

| Milestone | Target | Timeframe |
|-----------|--------|-----------|
| Paying accounts | 60 (LTD + MRR) | Month 3 post-launch |
| MRR | $5,000+ | Month 3 |
| NPS | ≥ 40 | Month 3 |
| Monthly churn | < 7% | Month 3 |
| Paying accounts | 150 | Month 6 |
| Verified reviews (G2/Capterra) | 20+ | Month 6 |
| MRR | $12,000+ | Month 6 |
| Paying accounts | 300 | Month 12 |
| MRR | $33,000+ | Month 12 |
| NPS | ≥ 50 | Month 12 |
| Trial-to-paid conversion | ≥ 28% | Month 12 |

**LTD Seed Phase (pre-MRR):**
- LTD revenue target: $15,000–30,000
- LTD buyer cap: 200 accounts
- LTD close date: 90 days post-launch

### Technical Success

- Job board renders with full truck/job state within 3 seconds for accounts with 20 trucks / 50 jobs
- Status update from driver app reflected in dispatcher board within 30 seconds under normal conditions
- Driver app functions in offline mode; updates sync within 60 seconds of reconnection
- Container and job data never lost on write (idempotent status updates)
- 99.5% uptime during business hours (6am–8pm, Mon–Fri) in first 12 months
- Multi-tenant data isolation: no cross-account data leakage under any query path

### Measurable Outcomes (MVP Validation Gates)

The MVP is validated when ALL of the following are true at the 90-day post-launch mark:

1. **Adoption:** 60 paying accounts within 90 days
2. **Core loop:** ≥ 65% of active accounts complete at least one full container lifecycle (dropped → tracked → picked up → invoiced) in their first 2 weeks
3. **Driver retention:** ≥ 70% of enrolled drivers make at least one status update on Day 1; ≥ 60% active daily after 30 days
4. **Cascade usage:** ≥ 50% of active accounts use same-day job change at least once per week
5. **Billing leakage:** ≥ 30% of accounts active 30+ days report recovering previously uncaptured revenue via the billing leakage report
6. **Churn gate:** Month-2 churn < 8%
7. **Qualitative gate:** ≥ 5 unprompted testimonials citing same-day cascade management or container tracking as the deciding factor; ≥ 3 operators citing switch from spreadsheet + WhatsApp

---

## Product Scope

### MVP — Minimum Viable Product

The MVP delivers a complete dispatch-to-invoice workflow that is container-centric and same-day-chaos-ready. Every feature in the MVP is essential to the core value loop; nothing has been included for completeness alone.

**Core Capabilities:**
1. Daily job board with drag-and-drop truck assignment and color-coded job status
2. Container history card — persistent record per container with status flow, location, days-on-site
3. Same-day cascade management — single job edit propagates to driver app + billing preview; conflict detection
4. Driver mobile app (iOS + Android) — tap-to-update status, delivery photo, weight ticket photo, offline mode, bilingual (EN/ES)
5. Customer portal — container status view, pickup request, new order request
6. Auto-invoice generation — end-of-day batch from completed jobs; rental days auto-calculated; overage and dump fees included
7. Landfill management — up to 10 landfill accounts with per-landfill dump fee rates and cost tracking
8. Account and driver management — role-based access (Owner / Dispatcher / Driver); driver onboarding via SMS
9. Reporting — daily dispatch summary, monthly revenue summary, billing leakage report, container utilization
10. Onboarding — container CSV import, customer CSV import, 30-day free trial (no card required), guided checklist

**What Makes MVP Viable:**
The MVP is usable the day a dispatcher imports their container list and adds drivers. The first cascade change, the first container lookup, and the first auto-generated invoice each deliver immediate, concrete value that exceeds what a spreadsheet can do. The product does not need QuickBooks sync or route optimization to demonstrate its core value proposition.

### Growth Features — Phase 2 (Months 3–6 Post-Launch)

| Feature | Business Rationale |
|---------|-------------------|
| Weight ticket OCR | Eliminates last manual data-entry step in billing; reduces evening reconciliation to near-zero |
| QuickBooks Online two-way sync | Removes accountant CSV routine; upsell add-on at $29/month |
| Route optimization | $200–600/month per truck in estimated fuel savings; competitive with RouteHouse feature set |
| Stripe payment processing | Optional; tap-to-pay invoice collection; revenue share model |
| Full Spanish/English dispatcher UI | Extends value to multi-lingual dispatch teams; differentiator vs Roll-Off Amigo |

### Vision — Phase 3 (Months 12–24)

- Multi-landfill margin dashboard — per-load P&L across landfill relationships
- Customer billing portal — online invoice payment for net-30 accounts
- Fleet maintenance log — basic per-truck maintenance tracking within same tool
- Adjacent vertical expansion — junk removal, portable sanitation, septic services (same driver app, same dispatch model)
- CurbWaste / ServiceCore migration tool — frictionless import for operators leaving PE-acquired companies with mandated software
- Enterprise tier (20–50 trucks) — multi-depot dispatch, bulk driver management, advanced reporting; compete directly with Docket and lower-tier CurbWaste

---

## User Journeys

### Journey 1: Derek — Stretched Owner-Dispatcher (7 trucks, happy path)

**Who Derek Is:**
Derek has dispatched his 7-truck roll-off operation for 11 years from his kitchen table and truck cab. He uses Google Sheets for the job board and WhatsApp to communicate with drivers. He dispatches 18–20 jobs per day, often while in his truck. His part-time office manager reconciles invoices for 40 minutes every evening. Last month, two drivers drove to the same customer address because Derek changed the job in the spreadsheet but forgot to update the WhatsApp message.

**Discovery:**
Derek posts in the "Roll Off Dumpster Business Owners" Facebook group: "7 trucks, 18 jobs a day, still on Google Sheets — anyone found something at $100-200 a month that actually works?" Three operators reply mentioning RollDispatch. He visits the site. The headline: "Every container. Every driver. One board. No spreadsheet." He signs up for the 30-day free trial, no card required.

**Onboarding (Day 1):**
Derek uploads his 68-container list as a CSV export from his Google Sheet. The import wizard maps his columns in 3 steps, 12 minutes total. He adds 7 driver accounts — each driver gets an SMS with app download link and a one-time login code. No password creation. Derek creates his first real job in RollDispatch, assigns it to Driver 3, and watches the push notification land on Driver 3's phone while he watches. Total onboarding: 45 minutes.

**First Real Week:**
Three same-day cascade scenarios occur: a customer reschedule, a container size swap, and a driver calling in sick requiring job redistribution. All three are resolved with single drag-and-drop actions on the board. Each change pushes to the driver app automatically. Derek sends zero WhatsApp messages about job changes all week.

**Aha Moment (Week 2):**
An irate customer calls claiming a container Derek's company dropped has been on-site 12 days with no pickup notice. Derek opens RollDispatch, pulls up the container card: dropped 11 days ago, no pickup request received, days-on-site alert fired at Day 10 (no one acted on it). He sees the delivery confirmation photo and the driver note. He schedules the pickup immediately. He now has the container history to have an informed conversation with the customer instead of guessing.

**Long-Term Retention (Month 2):**
Derek runs the billing leakage report for the first time. He identifies $2,100 in unbilled overage tonnage the prior month that his office manager had been missing because weight ticket tonnage never made it off driver texts. The ROI conversation with himself is over. He upgrades from free trial to paid, adds his office manager as Dispatcher, and refers a competitor running 9 trucks.

**Journey Requirements Revealed:**
- Container history card with days-on-site alert
- Same-day cascade propagation (job → driver app → billing)
- Driver onboarding via SMS (no password creation)
- Billing leakage report surfacing unrecovered charges
- Role-based accounts (Owner + Dispatcher)

---

### Journey 2: Maria — Growing Mid-Fleet Dispatcher (12 trucks, power user path)

**Who Maria Is:**
Maria dispatches full-time for a family-owned 12-truck roll-off operation, handling 22–25 jobs per day. She's been using an older Windows-only dispatch tool for 4 years. Its mobile experience is unusable, so drivers call her with ETAs and she updates the board manually. She's been asking the owner to find better software for 18 months. The owner balked at CurbWaste's pricing after getting a quote.

**Switch Decision:**
The owner finally agrees to try a new tool after a billing reconciliation error costs them a $3,200 customer dispute. Maria finds RollDispatch via a Capterra search. She signs up for the free trial and runs a parallel week — dispatching on RollDispatch while keeping the old tool as backup.

**Power Usage (Week 2):**
Maria dispatches from a browser-based dual-monitor setup. She handles a container swap request (customer wants 20-yard instead of 10-yard) in a single update: changes container ID on the job, driver gets the updated job in the app, customer is auto-notified via portal update. This previously took 8 minutes; it takes 90 seconds.

**Billing Workflow:**
At 5:15pm, Maria clicks "Generate Draft Invoices." 23 completed jobs produce 23 draft invoices. 2 have missing weight ticket tonnage (driver didn't enter at landfill). Maria flags those for follow-up, emails the remaining 21 invoices to customers. Total time: 11 minutes. Previously: 45 minutes.

**Journey Requirements Revealed:**
- Container swap as a single job edit with cascade
- Weight ticket status indicator in invoice generation (missing = flagged)
- Batch invoice generation with per-invoice review
- Dispatcher-level account access (without Owner billing access)

---

### Journey 3: Jake — New Entrant Owner-Operator (3 trucks, growth path)

**Who Jake Is:**
Jake launched a roll-off operation 14 months ago and has grown to 3 trucks. He's been using Roll-Off Amigo's free tier from day one. He's hitting the ceiling: 12–15 jobs per day, same-day orders coming faster than the free-tier workflow handles, and he's about to hire his first dispatcher.

**Onboarding Challenge:**
Jake doesn't have a container CSV — he's been tracking 28 containers in his head and on a whiteboard. He manually enters his container list during onboarding: 28 entries in 20 minutes. He creates his dispatcher account, then sets up the trial for his new hire, Sarah, to log in on Day 1.

**First Day with Dispatcher:**
Jake sends Sarah the RollDispatch URL and says "Here's the job board, here's how the containers are tracked." By 11am, Sarah is independently handling incoming orders, moving jobs on the board, and texting drivers with auto-generated job details from the app — not from Jake's phone. Jake takes his first full lunch in 14 months.

**No Annual Contract:**
At the end of the free trial, Jake upgrades to the $99/month plan (1–5 truck tier). No contract, cancel anytime. He'd have balked at an annual commitment on a tool he hadn't validated with a dispatcher yet.

**Journey Requirements Revealed:**
- Manual container entry (not just CSV import)
- Multi-user accounts from Day 1 (Owner + Dispatcher)
- Monthly billing, no annual lock-in
- Trial experience that shows value before payment

---

### Journey 4: Truck Driver (Dave) — Make-or-Break User

**Who Dave Is:**
Dave has driven roll-off trucks for 8 years. He's comfortable with Google Maps but skeptical of new apps that require training. He uses an Android phone. He speaks primarily Spanish at home.

**App Onboarding:**
Derek sends Dave the SMS with the app link and login code. Dave downloads the app, enters the code, sees his 4 jobs for today listed in order with addresses and container IDs. He taps the first job. He taps "On My Way." He arrives, taps "Arrived." He drops the container, taps "Dropped," takes a photo. 4 taps, 1 photo. That's the whole workflow.

**Language Toggle:**
Dave switches the app to Spanish in Settings. Everything — job descriptions, status labels, notifications — switches to Spanish. He never switches back.

**Journey Requirements Revealed:**
- Driver app: minimal tap interface (no reading required)
- Mandatory delivery photo at job completion
- Language toggle per driver account (English/Spanish)
- Push notification for new job assignment (not just SMS)

---

### Journey 5: Customer (Homeowner) — Indirect Value Path

**Who She Is:**
Sandra is a homeowner managing a home renovation. She rented a 10-yard dumpster from Derek's company. She's called the office twice this week to ask where her container is and when pickup will happen.

**Customer Portal:**
Sandra receives a text from Derek's company with a link to track her container. She opens it: "Your 10-yard dumpster — Dropped: Dec 22 — 8 days on site — Pickup: Requested Dec 29." She sees the delivery photo. She submits a pickup request for Monday through the portal. No phone call needed.

**Journey Requirements Revealed:**
- Customer portal accessible via SMS link (no account creation)
- Container status visible including drop date and days on site
- Pickup request submission from portal feeds dispatcher queue

---

### Journey Requirements Summary

| Capability | Journeys | Priority |
|-----------|----------|----------|
| Container history card with status flow | 1, 2, 4 | MVP Critical |
| Same-day cascade (job edit → driver app → billing) | 1, 2 | MVP Critical |
| Driver app: tap-based, photo, bilingual | 4 | MVP Critical |
| Auto-invoice generation with leakage detection | 1, 2 | MVP Critical |
| Container CSV + manual import | 1, 3 | MVP Required |
| Role-based accounts (Owner/Dispatcher/Driver) | 1, 2, 3 | MVP Required |
| Customer portal: status view + pickup request | 5 | MVP Required |
| Days-on-site alert | 1 | MVP Required |
| Billing leakage report | 1 | MVP Required |
| Monthly billing, no annual contract | 3 | MVP Required |
| Weight ticket photo + tonnage entry | 2 | MVP Required |

---

## Domain-Specific Requirements

RollDispatch operates in the field service operations domain with medium complexity — no regulated industry compliance requirements (HIPAA, PCI financial data, HIPAA) but several domain-specific constraints that shape the architecture.

### Operational Constraints

**Multi-Landfill Billing:**
Roll-off operations use multiple landfill sites, each with its own dump fee schedule. The system must support per-landfill cost tracking where the same container type may have different disposal costs at different facilities. Per-load margin = billable rate - dump fee - driver time. This calculation must be accurate at the job level, not just at the monthly aggregate.

**Container Identity and Continuity:**
Unlike general job-dispatch tools, containers in roll-off have persistent identities across jobs. A single container may be deployed, returned, re-deployed, and tracked across dozens of customer engagements over its lifecycle. The data model must support continuous container history that survives across job records.

**Offline Field Operations:**
Drivers operate in areas with intermittent connectivity (industrial zones, rural landfill routes). The driver app must function fully offline for status updates and photo capture, with reliable sync on reconnection. Offline behavior must be predictable: no silent failures, no duplicate status submissions.

**Billing Timing and Rental Days:**
Roll-off billing is time-based for the container rental period (days on-site) plus event-based for delivery, pick-up, and overage tonnage. The system must auto-calculate rental days from container drop timestamp to pick-up timestamp, applying the customer's configured daily rate.

### Integration Requirements

**Accounting Export:**
Most operators use QuickBooks Desktop or QuickBooks Online. MVP delivers CSV export in QuickBooks-compatible format. Full sync is deferred to v1.1 but export format must be designed for forward-compatibility.

**SMS Delivery:**
Driver onboarding, customer portal links, and invoice delivery all depend on SMS. Must use a reliable SMS provider (Twilio or equivalent) with delivery receipts. No dependency on email for driver-facing communications.

**Push Notifications:**
Driver job assignments and updates must arrive via push notification (not SMS) for real-time operability. Must handle both iOS and Android push notification infrastructure.

### Risk Mitigations

**Driver App Adoption Failure:**
If drivers don't use the app, the entire platform loses value and reverts to WhatsApp. Mitigation: app onboarding in under 10 minutes via SMS link with no password creation; bilingual from day one; single-screen interaction model; QR code scan for quick container lookup.

**Data Import Barrier:**
Operators with no existing digital records (whiteboard-only) will resist lengthy onboarding. Mitigation: manual container entry as a fallback alongside CSV import; guided onboarding checklist with clear progress; first value deliverable (the board with live containers) achievable within 60 minutes.

---

## SaaS B2B — Specific Requirements

### Multi-Tenancy Model

Each operator account is a fully isolated tenant. Containers, jobs, customers, drivers, invoices, and landfill records are scoped entirely to the account. No shared data, no cross-account visibility. Tenant isolation is enforced at the database query level, not just at the application layer.

**Account Hierarchy:**
```
Account (Operator)
  ├── Owner (1 per account) — full access including billing
  ├── Dispatchers (1–5) — job board, containers, invoices; no account billing
  └── Drivers (1–20) — mobile app only; own jobs only
```

### Permission Matrix

| Feature | Owner | Dispatcher | Driver |
|---------|-------|------------|--------|
| View/edit job board | ✓ | ✓ | Own jobs only |
| Manage containers | ✓ | ✓ | View only |
| Generate invoices | ✓ | ✓ | — |
| Manage drivers | ✓ | — | — |
| View billing/subscription | ✓ | — | — |
| View reports | ✓ | ✓ | — |
| Driver app | — | — | ✓ |
| Customer portal | Customer link only | Customer link only | — |

### Subscription and Billing

- **Starter Plan:** $99/month — 1–5 trucks (up to 5 driver accounts); unlimited jobs; all core features
- **Growth Plan:** $199/month — 6–20 trucks (up to 20 driver accounts); all features
- **LTD (Seed Phase Only):** $299 (Starter lifetime) / $499 (Growth lifetime); limited to 200 buyers
- **Free Trial:** 30 days, no credit card required; full feature access; converts to paid or expires
- **Billing:** Monthly, cancel anytime; no annual contract required

### Technical Architecture Considerations

**Dispatcher Web App:**
- Browser-based React SPA; must function on Chrome, Firefox, Safari (desktop + tablet)
- Drag-and-drop job board requires real-time updates (WebSocket or polling at ≤30s interval)
- Responsive for iPad (dispatcher in field) and 1080p monitor (dispatcher in office)

**Driver Mobile App:**
- React Native or Flutter to maintain single codebase for iOS + Android
- Local SQLite or similar for offline job list and photo capture
- Background sync on reconnection (not foreground-only)
- Push notification via APNs (iOS) and FCM (Android)

**Customer Portal:**
- Server-rendered or static web page accessible via unique token link (no account required)
- Mobile-first responsive design
- Read-only for container status; write-only for pickup/order requests

**Data Model Core Entities:**
- `Container` — persistent entity with lifecycle history
- `Job` — event entity linking Container + Customer + Driver + Truck
- `Account` — tenant root
- `Driver` — user entity linked to Account, app-only access
- `Customer` — contact + address + billing rate defaults
- `Landfill` — cost configuration per Account
- `Invoice` — generated from completed Jobs; line-item aware

### Implementation Considerations

- Zero-downtime deployments required (dispatchers active 6am–7pm; updates must not interrupt active dispatch sessions)
- Container history queries must be paginated; accounts with 2+ years history may have thousands of events per container
- Photo storage: delivery confirmation and weight ticket photos must be durable (S3 or equivalent); linked to job records permanently
- Invoice PDFs generated server-side and stored for retrieval; not regenerated on each request

---

## Project Scoping and Phased Development

### MVP Strategy and Philosophy

**MVP Approach:** Problem-solving MVP — the product is valuable the first week because it eliminates the specific failure modes operators experience daily (cascade errors, container tracking gaps, 40-minute invoice reconciliation). Value is not deferred to a critical mass; a single dispatcher gains value immediately.

**Resource Requirements:** 1–2 full-stack engineers + 1 mobile engineer (or React Native generalist) + 1 PM/designer. MVP deliverable in 5–7 weeks.

**Validation Hypothesis:** Independent roll-off operators will pay $99–199/month and refer colleagues if the platform eliminates at least one of the three core failure modes (cascade errors, container tracking, invoice reconciliation) within the first week of real use.

### MVP Feature Set — Phase 1

**Core User Journeys Supported:**
- Derek's same-day cascade management (all 3 cascade scenarios)
- Container history lookup and days-on-site alerting
- Driver app: Day 1 onboarding and daily status updates
- End-of-day invoice generation from completed jobs
- Billing leakage report (containers active without pickup invoice)

**Must-Have Capabilities:**
All 10 feature groups defined in the Product Scope MVP section. No MVP features are deferrable without breaking the core value loop.

### Post-MVP Features

**Phase 2 (Months 3–6):**
- Weight ticket OCR (high value; deferred due to ML complexity)
- QuickBooks Online two-way sync (CSV export bridges the gap for MVP)
- Route optimization (adds value but dispatchers can manually sequence)
- Stripe payment processing with tap-to-pay

**Phase 3 (Months 6–24):**
- Full Spanish/English dispatcher interface (driver app EN/ES covers Phase 1)
- Multi-landfill margin dashboard
- Customer billing portal with online payment
- Adjacent vertical expansion (junk removal, portable sanitation)
- Enterprise tier (20–50 trucks)

### Risk Mitigation Strategy

**Technical Risk — Offline Sync Complexity:**
Real-time sync between driver app (offline-capable) and dispatcher board is the highest technical risk. Mitigation: use optimistic writes with server reconciliation; define clear conflict resolution rules (server wins on job status conflicts); test with simulated network failure during development.

**Market Risk — Driver App Resistance:**
If drivers won't use the app, the platform fails regardless of dispatcher-side quality. Mitigation: app UX tested with actual truck drivers (not PMs) before launch; bilingual from day one; onboarding requires zero reading (icons + colors only); QR code on physical container as fallback lookup.

**Resource Risk — Scope Creep:**
5–7 week build requires strict scope discipline. The features deferred to Phase 2 (QuickBooks sync, OCR, route optimization) are frequently requested but not on the critical path to validating the core value proposition. Mitigation: document deferred features explicitly in a Phase 2 backlog; acknowledge requests in community engagement but commit only to the MVP scope.

---

## Functional Requirements

### Dispatch Board Management

- **FR1:** Dispatcher can view all trucks and their assigned jobs for the current day in a single consolidated board view
- **FR2:** Dispatcher can drag and drop jobs between trucks to reassign on the board
- **FR3:** Dispatcher can view an unassigned jobs queue where new orders land pending assignment
- **FR4:** System automatically flags a scheduling conflict when two jobs overlap within the same truck's time window
- **FR5:** Dispatcher can apply a same-day job change (time, driver, container size, address) with automatic propagation to driver app and billing preview
- **FR6:** Dispatcher can view board on a tablet or phone in a usable layout (responsive view for field dispatching)
- **FR7:** Dispatcher can filter the board by job status (pending, en-route, active, complete) or by individual truck

### Container Management

- **FR8:** System maintains a persistent history card for each container including container ID, size, current status, current location, last activity timestamp, days on-site, and expected return date
- **FR9:** Dispatcher can search for any container by container ID or customer name and retrieve full deployment history
- **FR10:** System tracks container status through the full lifecycle: Available → Dropped → Active → Scheduled Pickup → In Transit → At Landfill → Available
- **FR11:** System generates a days-on-site alert when a container exceeds a configurable rental duration threshold (default: 7 days)
- **FR12:** Dispatcher can view a container map showing all active containers plotted by current location
- **FR13:** Account owner can import an existing container inventory from a CSV file during onboarding
- **FR14:** Dispatcher can manually add a container record individually (no CSV required)

### Job and Order Management

- **FR15:** Dispatcher can create a new job specifying customer, container ID (or new container), job type (drop/pick-up/swap), date/time window, notes, and billing rate
- **FR16:** System auto-fills customer address and default billing rate when a returning customer is selected
- **FR17:** Dispatcher can mark a job for overage tonnage, attach a weight ticket photo, and enter tonnage at job close
- **FR18:** System records a full change log for every job edit with timestamp and user identity
- **FR19:** Dispatcher can view the complete status flow of any job from creation through invoicing

### Driver Mobile App

- **FR20:** Driver can view their assigned jobs for the day in prioritized order showing address, container ID, job type, and dispatcher notes
- **FR21:** Driver can update job status with single taps: "On My Way" → "Arrived" → "Complete"
- **FR22:** Driver must capture a delivery confirmation photo at job completion before marking complete
- **FR23:** Driver can capture and attach a weight ticket photo at landfill jobs
- **FR24:** Driver app functions in offline mode: job list loads on device; status updates and photos queue when no signal and sync automatically on reconnection
- **FR25:** Driver receives push notifications for newly assigned jobs and dispatcher-triggered job updates
- **FR26:** Driver can toggle the app interface language between English and Spanish per driver account

### Customer Portal

- **FR27:** Customer can view the current status and location of their active containers via a unique link (no account creation required)
- **FR28:** Customer can submit a container pickup request through the portal, which creates a job in the dispatcher's unassigned queue
- **FR29:** Customer can submit a new container order through the portal, which queues for dispatcher confirmation
- **FR30:** Customer can view the delivery confirmation photo associated with their dropped container

### Invoicing and Billing

- **FR31:** Dispatcher can generate draft invoices for all completed jobs in a single end-of-day batch action
- **FR32:** System auto-calculates invoice line items: delivery fee, pick-up fee, rental days (from drop timestamp to pick-up timestamp), overage tonnage (from driver entry × configured rate), dump fee (from landfill configuration)
- **FR33:** Dispatcher can review and edit individual draft invoices before sending
- **FR34:** Dispatcher can send finalized invoices to customers by email or SMS as PDF attachments
- **FR35:** Dispatcher can view full invoice history per customer including payment status
- **FR36:** System identifies and surfaces billing leakage: containers active beyond rental period with no pick-up invoice, completed jobs with missing weight ticket tonnage, jobs marked complete but not yet invoiced

### Landfill Management

- **FR37:** Account owner can configure up to 10 landfill accounts per tenant, each with name, address, dump fee per ton, and account number
- **FR38:** System auto-calculates dump fee for each job return based on driver-entered tonnage and the destination landfill's configured rate
- **FR39:** Dispatcher can view monthly per-landfill reporting: total tonnage, total dump cost, number of jobs returned to each landfill

### Account and User Management

- **FR40:** Account owner can create driver accounts by entering a phone number; driver receives an SMS with app download link and one-time login code requiring no password creation
- **FR41:** System enforces role-based access: Owner has full access including subscription billing; Dispatcher has full job/container/invoice access but not billing; Driver has mobile app access to own assigned jobs only
- **FR42:** Account owner can manage subscription plan and billing details

### Reporting and Analytics

- **FR43:** Dispatcher can view a daily dispatch summary showing jobs completed, jobs pending, containers deployed, and containers returned
- **FR44:** Account owner can view a monthly revenue summary with total invoiced, total collected, total outstanding, and breakdown by customer
- **FR45:** Account owner can run a billing leakage report identifying unrecovered revenue opportunities
- **FR46:** Account owner can view container utilization metrics: containers active vs. available vs. at landfill, and average days on-site per container

### Onboarding and Account Setup

- **FR47:** Account owner can register and begin a 30-day free trial without providing payment information
- **FR48:** Account owner can import an existing customer list from a CSV file
- **FR49:** System provides a guided onboarding checklist: add containers → add customers → add drivers → create first job, with completion state tracked per step
- **FR50:** System confirms driver app connectivity during onboarding by showing driver's first status update on the dispatcher board in real time

---

## Non-Functional Requirements

### Performance

- **NFR1:** Dispatcher job board renders with complete state (all trucks, all jobs, all container statuses) within 3 seconds for accounts with up to 20 trucks and 50 active jobs
- **NFR2:** Job status changes propagate from driver app to dispatcher board within 30 seconds under normal network conditions
- **NFR3:** Container lookup by ID or customer name returns results within 5 seconds across all container history (no limit on historical records)
- **NFR4:** End-of-day invoice batch generation for 25 jobs completes within 15 seconds
- **NFR5:** Driver app functions on 2G/3G field connectivity; photo uploads queue and complete on reconnection without user intervention

### Reliability

- **NFR6:** System achieves 99.5% uptime during business hours (6:00am–8:00pm local time, Monday–Saturday)
- **NFR7:** Job status updates from driver app are idempotent; no duplicate status records created on retry after network failure
- **NFR8:** Container and job data is never silently lost; failed writes surface an error to the user; successful writes are durable before acknowledgment
- **NFR9:** Driver app offline queue persists app restarts; a driver who loses connection, closes the app, and reopens retains all queued status updates

### Security

- **NFR10:** All data transmitted between client (web app, mobile app) and server uses TLS 1.2 or higher; no plaintext transmission of any user or operational data
- **NFR11:** All stored data (job records, container history, customer records, photos, invoices) is encrypted at rest
- **NFR12:** Multi-tenant data isolation is enforced at the database query level: no account can access data belonging to another account under any authenticated or unauthenticated request path
- **NFR13:** Role-based access control is enforced server-side; client-side permission hiding does not substitute for server-side enforcement
- **NFR14:** Driver one-time login codes expire after 24 hours and after first use; they cannot be reused for account takeover

### Scalability

- **NFR15:** System supports 500 concurrent active tenant accounts in the first 12 months without architectural changes
- **NFR16:** System supports 100 simultaneous dispatcher sessions (web app) without degradation of board rendering performance
- **NFR17:** Container and job history is retained indefinitely per account; no data archival or deletion policy that would remove operational records without owner action
- **NFR18:** Photo storage scales to handle 500 accounts × 25 jobs/day × 365 days/year ≈ 4.5M photos/year; storage architecture must handle this growth curve without manual intervention

### Integration

- **NFR19:** Invoice export produces CSV files in a format importable by QuickBooks Desktop and QuickBooks Online without field remapping
- **NFR20:** SMS delivery (driver onboarding codes, invoice delivery, customer portal links) achieves ≥ 98% delivery rate within 60 seconds via a tier-1 SMS provider
- **NFR21:** Push notifications (iOS APNs, Android FCM) for driver job assignments achieve ≥ 95% delivery rate within 30 seconds under normal conditions
- **NFR22:** Customer portal links function without any app installation or account creation on any modern mobile browser (iOS Safari, Android Chrome)

---

*PRD generated autonomously on 2026-12-30 from Product Brief (score: 86/105), Market Research, and Shortlisted Idea. All sections complete. Ready for Architecture workflow.*
