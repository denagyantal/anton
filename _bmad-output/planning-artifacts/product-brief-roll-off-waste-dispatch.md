---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments:
  - ideas/shortlisted/roll-off-waste-hauler-dispatch-software.md
  - _bmad-output/planning-artifacts/research/roll-off-waste-dispatch-market-research.md
workflowType: 'product-brief'
lastStep: 5
date: '2026-12-30'
author: Root
---

# Product Brief: Roll-Off Waste Hauler Dispatch Software (RollDispatch)

<!-- Generated autonomously from shortlisted idea (86/105) + market research context -->

---

## Executive Summary

**RollDispatch** is a dispatch-depth platform built for independent roll-off waste haulers running 5–20 trucks doing 18–22 jobs per day. It replaces the Excel + WhatsApp + whiteboard trifecta that defines small-fleet roll-off dispatch with a container-centric operating system: a drag-and-drop daily job board, same-day cascade management, a container history card for every dumpster in rotation, a dead-simple driver app, and auto-generated invoices from delivery confirmations — all at $99–199/month with no annual contract.

The US market has 48,091 registered waste carriers, 2,900+ roll-off container companies, and a record 3,272 new registrations in 2025. 80% of operators run 4 or fewer drivers and are systematically underserved. The competitive landscape has partially closed the raw price gap (Roll-Off Amigo at $99/mo, Dumpster Controls free) but left a **dispatch depth gap** wide open: no affordable tool is purpose-built for the specific operational intensity of same-day roll-off orders, 60–70 containers across multiple landfills, and driver-level accountability without a dispatcher needing to train truck drivers on complex software. CurbWaste ($250–300/driver/month = $15–18K/year for 5 drivers) and ServiceCore ($300–800+/month) remain completely inaccessible for the 7-truck independent shop doing $700K in annual revenue.

RollDispatch wins on **operational specificity**: every data model, every workflow, every screen is built around the vocabulary and chaos of roll-off dispatch — container swaps, overage fees, weight tickets, landfill-specific billing, and the scenario where three same-day orders arrive simultaneously and a dispatcher using a spreadsheet sends the same truck three different updated arrival times. Launch via community LTD ($299–499) through Facebook groups and industry forums; grow to $10K MRR within 12 months targeting 100 small-fleet operators at $99–199/month.

---

## Core Vision

### Problem Statement

Roll-off waste haulers running 5–20 trucks are dispatching 18–22 jobs per day on a system that was not designed for this: an Excel spreadsheet for the job board, a WhatsApp group for driver communication, a physical whiteboard for container locations, and a stack of text messages that someone has to reconcile into invoices every evening for 40 minutes. This is not a technology awareness problem — these operators know the system is fragile. It is a product-market fit problem: the affordable tools that exist ($0–99/month) are too shallow for the operational intensity of a 10-truck roll-off fleet, and the deep tools are enterprise-priced at $5,000+/month.

The core pain has three failure modes:

1. **Same-day cascade failure:** When 2–3 orders arrive simultaneously, changing the driver assignment in one spreadsheet cell does not update the WhatsApp message already sent to the driver, the customer already called with an arrival time, or the billing record for the job. The result — documented verbatim on Reddit — is "the same truck got 3 different updated times for the same customer because I forgot to change something in the spreadsheet." This failure happens multiple times per week at 7+ truck operations.

2. **Container location collapse:** 60–70 dumpsters in rotation across 3 different landfills cannot be tracked by memory at scale. When a customer calls to request a pickup and no one knows which landfill their container is at or whether it's been emptied, the dispatcher's answer is "let me call you back." At 10+ trucks, containers go untracked, pickups get missed, and billing gets lost.

3. **Invoice reconciliation drain:** At the end of every day, a dispatcher spends 40 minutes pulling delivery confirmations from driver texts, correcting the spreadsheet to match what actually happened, noting which containers came back with overage tonnage from which landfill, and manually generating invoices. This is estimated at $3,000–8,000/year in dispatcher time — and still produces billing leakage of $500–2,000/month in unrecovered charges.

### Problem Impact

For a 7-truck roll-off operator doing 18 jobs/day ($700K–$1M annual revenue):

- **Dispatch errors:** 2–4 customer-visible failures per week (wrong arrival time, missed pickup, container sent to wrong address) during peak periods; each incident risks customer churn in a relationship business
- **Container tracking loss:** An untracked container is an unbilled container; operators estimate $500–2,000/month in unrecovered overage fees and missed pickup charges
- **Evening reconciliation:** 40 minutes × 22 workdays = ~15 hours/month of dispatcher time doing what a system should do automatically — $3,000–8,000/year at typical dispatch wages
- **Enterprise alternative inaccessibility:** McLeod/Trimble at $5,000+/month is not an option; CurbWaste at $15,000–18,000/year for 5 drivers is not an option; the operator knows this and considers enterprise software "a joke for a 7-truck shop"

At addressable market scale: 400–900 operators in the 5–20 truck sweet spot × $99–199/month = $475,000–$2,145,000/month in total addressable MRR for a focused segment. With 3,272 new waste carrier registrations in 2025 alone, a growing cohort is hitting the spreadsheet wall right now.

### Why Existing Solutions Fall Short

| Solution | Core Failure |
|----------|-------------|
| **Excel + WhatsApp** (current state) | No cascade propagation; memory-based container tracking; manual invoice reconciliation every night; collapses at 10+ trucks |
| **Roll-Off Amigo** ($99/mo) | Dispatch depth inadequate for 18-22 jobs/day; not built for same-day cascade management; container history is secondary; newer entrant with limited community trust |
| **Dumpster Controls** (free) | Generic dispatch, not roll-off-specific; monetizes via 2.9% payment processing (costs more than SaaS for high-volume operators); sustainability questionable; no same-day cascade management |
| **RouteHouse** ($99–249/mo, annual) | Multi-service focus (roll-off + septic + restrooms); not roll-off-only depth; annual billing creates friction; not built for the solo roll-off dispatcher's daily chaos |
| **Docket** (quote-based, annual) | No published pricing creates friction; annual contract required; Capterra reviews cite mobile app reliability issues; not accessible for 5-truck operations without a sales demo |
| **CurbWaste** (~$250–300/driver/mo) | $15,000–18,000/year for 5 drivers; designed for growth-stage operations, not the independent small fleet; non-transparent pricing |
| **ServiceCore** ($300–800+/mo) | Enterprise complexity; dumpster features reported as "lacking" (Capterra); targets 50+ unit multi-service operators |
| **McLeod / Trimble** ($5,000+/mo) | Categorically inaccessible; general logistics TMS with no roll-off context |

The white space is specific: **container-centric data model + same-day cascade management + roll-off vocabulary + $99–199/month flat + no annual contract**. No tool in this segment occupies this position.

### Proposed Solution

RollDispatch is a web + mobile platform that handles the full roll-off dispatch workflow from job creation to invoice delivery. Its differentiating architecture is **container-centric**: every container is a first-class entity in the data model with its own history card, not just an attribute of a job record.

1. **Daily job board** — drag-and-drop dispatch board organized by truck; color-coded by job status (pending/en-route/dropped/picked-up/at-landfill); shows all 18–22 daily jobs across all drivers in one view; works on iPad for the dispatcher in the office and iPhone for the owner dispatching from the field
2. **Same-day cascade management** — when an order changes (customer calls to swap container size, reschedule, or add a stop), one update propagates automatically to the driver's app notification, the job record, and the billing preview; conflict detection flags when two changes create a truck scheduling conflict
3. **Container history card** — each of the 60–70 containers has a persistent record: container ID, current status (at customer / in transit / at landfill / available), current location (customer address or landfill name), last activity timestamp, days on-site counter, expected return date; dispatcher can find any container in 5 seconds
4. **Driver mobile app** — built for truck drivers who will not read a manual: see today's jobs, tap "Arrived," tap "Dropped" or "Picked Up," take a delivery confirmation photo, done; onboarding in 10 minutes without dispatcher assistance
5. **Customer portal** — customer can place a new order, request a pickup, see container status ("Your 20-yard dumpster is at [your address] — 3 days on site"); reduces inbound "where is my container" calls
6. **Auto-invoice generation** — at day's end: all completed jobs with delivery confirmation photos become draft invoices in one click; pull tonnage from driver notes; flag unresolved containers for dispatcher review; email or text invoice to customer
7. **Landfill tracking** — each container return logs which landfill, weight ticket photo (driver snaps it at scale house), tonnage, and dump fee; auto-calculates margin per load; supports up to 10 landfill accounts per customer

**Pricing:** $99/month (1–5 trucks, unlimited jobs) / $199/month (6–20 trucks, all features); monthly billing, cancel anytime.
**LTD:** $299 (1–5 trucks, lifetime) / $499 (6–20 trucks); community-only promotion via Facebook groups and industry forums.

### Key Differentiators

1. **Container-centric data model** — the industry's only sub-$200/month tool that treats each container as an independent entity with its own history card. This is not a cosmetic difference: it means a dispatcher can answer "where is container #47?" in 5 seconds instead of calling three landfills.
2. **Same-day cascade management** — built specifically for the scenario that breaks every other affordable tool: 3 orders arrive simultaneously, one customer reschedules, one truck hits traffic. Changes propagate automatically to driver apps and billing; conflict alerts flag scheduling collisions before the driver gets the wrong address.
3. **Roll-off vocabulary and billing model** — the platform speaks "container swap," "overage fee," "weight ticket," "pull fee," "dump fee by landfill" — not generic "job" and "service charge." Billing is built for roll-off's specific P&L: per-load margin = revenue - dump fee - driver time.
4. **Driver app that works without training** — dispatchers cannot train truck drivers on complex software during a busy Wednesday morning. The driver app is a single-screen tap interface: job list → tap job → tap status → take photo → done. QR code on container for quick lookup.
5. **Total cost of ownership advantage over "free" tools** — Dumpster Controls charges 2.9% + 30¢ per transaction. A 10-truck operation processing $80,000/month in services pays ~$2,350/month in payment fees — 23× the cost of RollDispatch's $99–199/month flat fee. This is the "true cost of free" story that resonates with operators who do the math.

---

## Target Users

### Primary Users

**Persona 1: Derek — The Stretched Owner-Dispatcher (7 trucks)**

*Context:* Derek has run a roll-off waste hauling business for 11 years in a mid-size metro. He started with 2 trucks, figured out the hustle, and grew to 7 trucks doing 18–20 jobs per day. He dispatches himself from 7am to 5pm, often from his truck cab or the office kitchen table. He has a part-time office manager who handles invoicing 3 days a week. He currently uses Google Sheets for the job board and WhatsApp for driver communication.

*Current workflow:* Derek opens the Google Sheet every morning, reviews yesterday's pending containers, adds new orders as calls come in, texts drivers individually when jobs change, and spends his lunch break verifying that his spreadsheet matches what actually happened in the field. His office manager spends 40 minutes every evening reconciling delivery texts into an invoice draft spreadsheet that gets sent to QuickBooks once a week.

*Pain points:* (1) Last month, two drivers both drove to the same customer address because Derek changed the job in the spreadsheet but forgot to update the WhatsApp message. The customer called furious. (2) He has 68 containers in circulation and genuinely does not know where 8 of them are right now — he's pretty sure 3 are at the Greenfield landfill and 5 are at customer sites he hasn't billed for pickup yet. (3) He lost $1,400 in unbilled overage tonnage last month because the driver didn't note the weight ticket tonnage in the WhatsApp text.

*What success looks like:* Derek opens RollDispatch at 7am, sees all 7 trucks and 18 jobs on the board, confirms the day's schedule with two taps, and knows the status of all 68 containers. When a customer calls to change their pickup from Thursday to Tuesday, Derek moves the job on the board, the driver gets an updated notification, and the billing record updates automatically. At 5pm, he hits "Generate Invoices" and the day's completed jobs turn into draft invoices for his office manager to review — in 5 minutes, not 40.

**Persona 2: Maria — The Growing Mid-Fleet Dispatcher (12 trucks)**

*Context:* Maria manages dispatch for a family-owned 12-truck roll-off operation. She dispatches from the office, full-time, handling 22–25 jobs per day. The company has been using an older version of Trash Flow for 4 years, but it's Windows desktop-only and the mobile experience is unusable. She dispatches on a desktop, her drivers call her when they need anything, and she's been asking the owner to find better software for 18 months. The owner balked at CurbWaste's pricing after getting a quote.

*Pain points:* (1) She can't see driver locations in real-time — drivers call in their ETA, she updates the board manually. (2) When a driver calls about an unexpected container swap (customer wants a 20-yard instead of a 10-yard), she has to update the job in Trash Flow, call the customer back, and text the driver — three separate actions that take 8 minutes. (3) The company's billing leakage is estimated at $1,200–1,800/month in unrecovered overage fees from weight tickets that never made it off driver paper notes.

*What success looks like:* Maria dispatches from a browser-based board on her dual monitor, sees all 12 trucks on a live map, and handles container swap requests in a single update that pushes to the driver app automatically. Weight tickets are photographed by drivers at the scale house and auto-attached to the job record for billing.

**Persona 3: Jake — The New Entrant (3 trucks, growing)**

*Context:* Jake launched a roll-off operation 14 months ago with 1 truck and has grown to 3 trucks. He never built the spreadsheet habit — he's been using Roll-Off Amigo's free tier from day one. He's hitting the ceiling: 12–15 jobs per day on a 3-truck fleet, same-day orders coming in faster than the free-tier workflow handles, and he knows he's about to hire a dispatcher (which means he needs a tool she can actually be trained on in a day).

*Pain points:* (1) Roll-Off Amigo's free tier lacks the dispatcher-to-driver coordination he needs as he moves from owner-operator to manager. (2) He has 28 containers out and no good way to show a new dispatcher where everything is. (3) He doesn't want to sign an annual contract with a tool he hasn't validated.

*What success looks like:* Jake upgrades to RollDispatch at $99/month (no contract), hands his new dispatcher a URL and says "here's the job board, here's how the containers are tracked" — and she's operational within 3 hours.

### Secondary Users

**Persona 4: Truck Drivers (direct users of driver app)**

Drivers are not buyers, but they are make-or-break users. If the driver app creates friction — login issues, confusing UI, notifications that don't work — the dispatcher goes back to WhatsApp and the platform loses its value. Driver personas: 25–55 years old, Android or iPhone, comfortable with Google Maps navigation but not with complex apps, often non-native English speakers (Spanish-language driver app is a differentiator above Roll-Off Amigo's pricing tier). Success for drivers means: tap three times to update a job status, take a photo, done — no training session needed.

**Persona 5: Customers (users of customer portal)**

Customers — residential homeowners, general contractors, demo companies — benefit from the customer portal indirectly. The portal reduces inbound "where is my container" calls, lets customers request pickups without calling the office, and shows container status in real time. Customers are not SaaS buyers but their satisfaction is a retention signal for the operator.

### User Journey

**Derek's journey through RollDispatch:**

**Discovery:** Derek posts in the "Roll Off Dumpster Business Owners" Facebook group: "7 trucks, 18 jobs a day, still on Google Sheets — anyone found something at $100-200 a month that actually works?" Three operators reply mentioning RollDispatch; one shares a screenshot of his container board. Derek visits the website. The landing page headline: "Every container. Every driver. One board. No spreadsheet." He signs up for a 30-day free trial, no card required.

**Onboarding (Day 1):** He uploads his container list from a spreadsheet CSV (68 containers; the import wizard takes 12 minutes). He sets up his 7 driver accounts — each driver gets a text with a download link for the app and a one-time login code. No password creation required. He creates his first real job in RollDispatch, assigns it to Driver 3, watches the notification hit the driver's phone. Total onboarding time: 45 minutes.

**First real week:** Three same-day cascades happen during the week — a customer reschedule, a size swap, and a driver calling in sick requiring job redistribution. All three are handled with single drag-and-drop actions on the board. Each change pushes to the driver's app automatically. No WhatsApp messages required.

**Aha moment (Week 2):** An irate customer calls claiming a container Derek's company dropped has been on-site for 12 days with no pickup notice. Derek opens RollDispatch, pulls up the container card: dropped 11 days ago, no pickup request received, days-on-site alert fired at Day 10 (which no one acted on). He can see the delivery confirmation photo and the driver note. He schedules the pickup immediately and waives a day's overage — but more importantly, he now has the container history to have an informed conversation with the customer instead of guessing.

**Long-term retention:** 3 months in, Derek runs the billing leakage report for the first time. He recovers $2,100 in unbilled overage tonnage across the prior month that his office manager had been missing. The ROI conversation with himself is over. He upgrades from the free trial to the paid plan, adds his office manager as a second user, and refers a competitor who runs a 9-truck fleet.

---

## Success Metrics

### User Success Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Container lookup time | < 10 seconds to find any container's current status | Dispatcher session analytics |
| Same-day change propagation | 100% of job edits reflected in driver app within 30 seconds | System event logging |
| Driver app onboarding | Drivers operational (first status update) within 10 minutes of download | Driver session analytics |
| Evening reconciliation time | < 10 minutes for daily invoice generation (down from 40) | Dispatcher session end-of-day flow time |
| Billing leakage recovery | Operators report recovering $500–2,000/month in previously missed charges | Quarterly check-in survey + invoicing analytics |
| Container tracking coverage | 95%+ of containers with known current status at all times | Container status completeness per account |
| Daily active usage | Dispatcher opens board and updates jobs every business day | Daily active account rate |

### Business Objectives

**Month 3 (post-launch):**
- 60 paying accounts (LTD or MRR)
- Net Promoter Score ≥ 40
- < 7% monthly churn on MRR accounts
- $5,000+ MRR equivalent

**Month 6:**
- 150 paying accounts
- 20+ verified reviews on G2, Capterra, or GetApp
- $12,000+ MRR
- LTD cohort closed; full transition to monthly SaaS

**Month 12:**
- 300 paying accounts (average $110/month = $33,000 MRR)
- NPS ≥ 50
- Established brand presence in "Roll Off Dumpster Business Owners" Facebook group and r/TruckDispatchers
- Phase 2 feature rollout in progress (QuickBooks sync, weight ticket OCR)

**Revenue model:**
- Primary: Monthly SaaS — $99/month (1–5 trucks) / $199/month (6–20 trucks); no annual contract required
- LTD (seed phase only): $299 (1–5 trucks) / $499 (6–20 trucks); community-only promotion; cap at 200 LTD buyers
- Future upsell: Payment processing (optional Stripe integration, revenue share); QuickBooks sync add-on; route optimization module

### Key Performance Indicators

| KPI | 3-Month Target | 12-Month Target |
|-----|---------------|----------------|
| Paying accounts | 60 | 300 |
| Monthly churn rate | < 7% | < 4% |
| MRR (SaaS) | $5,000 | $33,000 |
| LTD revenue (seed only) | $15,000–30,000 | Closed after launch |
| NPS | ≥ 35 | ≥ 50 |
| Verified reviews (G2/Capterra) | 8 | 40 |
| Facebook/Reddit-sourced signups | ≥ 50% of trials | ≥ 40% of trials |
| Trial-to-paid conversion | ≥ 20% | ≥ 28% |
| Container tracking coverage per account | ≥ 90% | ≥ 95% |
| Average daily jobs dispatched per active account | ≥ 10 | ≥ 15 |
| Billing leakage recovery (operator-reported) | ≥ $500/month | ≥ $1,000/month |
| Driver app daily active rate | ≥ 70% of enrolled drivers | ≥ 80% |

---

## MVP Scope

### Core Features

The MVP must deliver a complete dispatch-to-invoice workflow that is **container-centric** and **same-day-chaos-ready**. The driver app must work without training.

**1. Daily Job Board (Dispatcher)**
- Drag-and-drop board organized by truck; each truck's jobs visible in a column
- Job card: container ID, customer name + address, job type (drop / pick-up / swap), time window, status color (pending / en-route / active / complete)
- Unassigned jobs queue: new orders land here; dispatcher drags to truck column
- One-click same-day reschedule: change time or driver; cascades to driver app automatically
- Conflict detection: flags if truck is double-booked within the same time window
- Board loads in full on tablet (dispatcher) and phone (owner in field)

**2. Container History Card**
- Each container has a persistent record: container ID, size, current status, current location (customer address or landfill), last activity, days on-site, expected return date
- Status flow: Available → Dropped → Active (at customer) → Scheduled Pickup → In Transit → At Landfill → Available
- Days-on-site alert: configurable (default: 7 days) — flags containers approaching rental limit
- Container map view: plot all active containers by current location; identify containers with unknown status
- Container search: type container ID or customer name → see entire history of that container's deployments
- Import wizard: upload container CSV from spreadsheet (ID, size, current location) on onboarding

**3. Job Management**
- New job form: customer name/phone, address, container ID (or "new container"), job type, requested date/time, notes, billing rate
- Customer lookup: returning customer auto-fills address and default billing rate
- Overage fee tracking: flag job for overage tonnage; driver attaches weight ticket photo; tonnage entered at close
- Job status flow: New → Assigned → Driver En Route → Active → Driver Complete → Invoice Ready
- Change log: every edit to a job is timestamped with who made the change

**4. Driver Mobile App (iOS and Android)**
- Driver sees today's job list in order; each job shows address, container ID, job type, notes from dispatcher
- Status taps: "On My Way" → "Arrived" → "Complete" (with photo)
- Delivery photo capture: mandatory at job completion; photo attached to job record automatically
- Weight ticket photo: optional add-on for landfill jobs (driver taps "Add Weight Ticket," takes photo)
- Offline mode: job list loads on device; status updates and photos queue if no signal; sync on reconnect
- Push notifications: new job assigned, job updated, priority alert from dispatcher
- Language: English + Spanish (toggle per driver account)

**5. Customer Portal**
- Simple web link (no app required): customer sees their active containers' current status
- Request pickup: customer submits pickup request → creates job in dispatcher's unassigned queue
- New order request: container size, address, preferred date → queued for dispatcher confirmation
- Delivery confirmation: customer can see photo of dropped container

**6. Invoice Generation**
- End-of-day invoice run: all "Driver Complete" jobs generate draft invoices in one click
- Invoice line items: delivery fee, pick-up fee, rental days (auto-calculated from container drop to pick-up), overage tonnage (from weight ticket + rate table), dump fee (per landfill), extras
- Invoice review screen: dispatcher reviews and edits drafts before sending
- Invoice delivery: email or text to customer; PDF attachment
- Invoice history per customer: view all past invoices, payment status
- Landfill cost tracking: each landfill has a configured dump fee; actual dump fee is deducted from job revenue to show per-load margin

**7. Landfill Management**
- Up to 10 landfill accounts; each with name, address, dump fee per ton, account number
- Weight ticket records: driver photo → dispatcher enters tonnage → dump fee auto-calculated
- Per-landfill reporting: total tonnage, total dump cost, total jobs by landfill (monthly)

**8. Account and Driver Management**
- Account owner + up to 20 driver accounts (6–20 truck tier)
- Role-based access: Dispatcher (full board access, no billing), Driver (app only, own jobs only), Owner (full access including billing and reports)
- Driver onboarding: owner adds driver phone number → driver receives SMS with app download link and login code → no password creation required

**9. Reporting**
- Daily dispatch summary: jobs completed, jobs pending, containers deployed, containers returned
- Monthly revenue summary: total invoiced, collected, outstanding; breakdown by customer
- Billing leakage report: containers active > N days with no pickup invoice; unattached weight tickets; jobs marked complete but not invoiced
- Container utilization: containers active vs. available vs. at landfill; average days on-site per container

**10. Onboarding**
- Container CSV import wizard (Day 1 — load existing inventory)
- Customer CSV import wizard (import customer list from spreadsheet)
- 30-day free trial, no credit card required
- In-app onboarding checklist: add containers → add customers → add drivers → create first job

### Out of Scope for MVP

| Feature | Reason for Deferral | Target Version |
|---------|--------------------|----|
| Route optimization (optimal stop sequence) | Secondary need; dispatcher can manually order jobs; adds algorithmic complexity | v1.1 |
| QuickBooks / Xero two-way sync | CSV export satisfies MVP; full sync is a Phase 2 upsell | v1.1 |
| Weight ticket OCR (auto-entry from photo) | High value but technically complex; manual tonnage entry sufficient for MVP | v1.1 |
| Payment processing (card via app) | Most roll-off billing is net-30 B2B; Stripe invoicing handles payment collection adequately | v1.1 |
| Multi-landfill route optimization | Same as route optimization; deferred | v1.1 |
| Automated customer billing reminders (email sequences) | Out of scope; focus on invoice generation, not collections | v1.2 |
| AppSumo launch | Waste haulers are not AppSumo users; direct community outreach is superior channel | Never |
| Public API | No demand signal yet; deferred until partner integrations validate | v2.0 |
| IoT container sensors (fill level, weight) | Phase 3 future hardware play; not needed for dispatch software MVP | v3.0 |
| Native iOS/Android dispatch board (for dispatcher) | Web app is sufficient for dispatcher; native app for driver is the priority | v1.2 |

### MVP Success Criteria

The MVP is validated and ready to invest in Phase 2 features when:

1. **Adoption:** 60 paying accounts within 90 days of launch (LTD + MRR combined)
2. **Core loop completion:** ≥ 65% of active accounts complete a full container lifecycle (deployed → tracked → picked up → invoiced) in their first 2 weeks
3. **Driver app retention:** ≥ 70% of enrolled drivers make at least one status update on the first day of use; ≥ 60% active daily after 30 days
4. **Dispatch cascade usage:** ≥ 50% of active accounts use the same-day job change feature at least once per week (indicates they're running real dispatch through RollDispatch, not just logging completed jobs)
5. **Billing leakage reported:** ≥ 30% of operators who have been active for 30+ days report recovering previously uncaptured revenue via the billing leakage report
6. **Churn gate:** Month-2 churn < 8% (early signal product delivers sustained operational value)
7. **Qualitative gate:** ≥ 5 unprompted testimonials citing same-day cascade management or container tracking as the deciding factor; at least 3 operators explicitly citing switching from spreadsheet + WhatsApp

The go/no-go decision for Phase 2 (QuickBooks sync, weight ticket OCR, route optimization) should be made at the 90-day post-launch mark.

### Future Vision

If RollDispatch achieves product-market fit in the 5–20 truck segment, the 12–36 month roadmap builds toward becoming the full back-office operating system for independent roll-off waste haulers:

**v1.1 (months 3–6 post-launch):**
- Weight ticket OCR — driver photographs landfill weight ticket; tonnage auto-extracted and entered; eliminate the last manual data entry step in the billing workflow
- QuickBooks Online sync — two-way; jobs and invoices sync automatically; eliminate the accountant CSV routine
- Route optimization — suggest optimal order of stops to minimize fuel cost given truck location and job addresses; estimated $200–600/month per truck in fuel savings
- Payment processing — Stripe integration for customer card payments; tap-to-pay invoice collection at the site

**v1.2 (months 6–12):**
- Bilingual everything — full Spanish/English toggle for dispatcher interface (not just driver app); critical for multi-lingual operations teams
- Multi-landfill margin dashboard — per-load P&L across all landfills; show which landfill relationships are most profitable; flag loads where dump fee exceeds billable rate
- Customer billing portal — customer logs in, views invoices, pays online; reduces collections friction for net-30 accounts
- Fleet maintenance log — basic: track maintenance events per truck, mileage reminders, oil change tracking; keeps dispatch and fleet in one tool

**v2.0 (months 12–24):**
- Adjacent vertical expansion — apply the same dispatch-depth model to junk removal, portable sanitation, or septic services; same operational chaos, same price gap, same driver app model
- CurbWaste / ServiceCore migration tool — frictionless import of customer list, container inventory, and job history from enterprise tools; targets operators leaving PE-acquired companies with mandated software
- API + integrations marketplace — Dumpster.com / 1-800-JUNK referral networks; landfill weight ticket systems; waste management regulatory reporting
- Enterprise tier (20–50 trucks) — bulk driver management, multi-depot dispatch, advanced reporting; compete directly with Docket and lower-tier CurbWaste

**Long-term positioning:**
RollDispatch is positioned to become the **Jobber of roll-off waste hauling** — a vertical-specific tool that starts as a pure dispatch replacement and grows into the full operational back office for independent operators. The container history moat deepens over time: 2–3 years of container deployment history, customer billing records, and landfill cost data creates a switching cost that makes RollDispatch genuinely difficult to leave. The adjacent expansion play (junk removal, portable sanitation) multiplies the addressable market by 5–10x using the same codebase and driver app architecture.

---

*Brief generated autonomously on 2026-12-30 from shortlisted idea (score: 86/105) and market research report. Ready for PRD creation.*
