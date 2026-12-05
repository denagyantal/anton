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
  - step-11-complete.md
inputDocuments:
  - ideas/shortlisted/venue-entertainment-management.md
  - _bmad-output/planning-artifacts/market-research-venue-entertainment-management.md
workflowType: prd
project_name: venue-entertainment-management
user_name: Root
date: 2026-12-05
classification:
  projectType: saas_b2b
  domain: entertainment_venue_management
  complexity: medium
  projectContext: greenfield
documentCounts:
  briefCount: 1
  researchCount: 1
  brainstormingCount: 0
  projectDocsCount: 0
---

# Product Requirements Document — VenueOS

**Author:** Root
**Date:** 2026-12-05
**Project:** venue-entertainment-management

---

## Executive Summary

VenueOS is a cloud-native, browser-based venue management platform for independent entertainment centers — bowling alleys, axe throwing venues, escape rooms, and mini golf — delivered at $299–499/month. It replaces $80–120K proprietary installs from QubicaAMF, Brunswick, and Steltronic (plus $10–20K/year maintenance) with a single subscription covering lane/court reservations, integrated POS, kiosk tap-to-pay, and online customer booking.

The market catalyst: a July 2026 Hacker News "Show HN" post (2,935 upvotes, 359 comments — #4 all-time) in which a founder replaced a $120,000 bowling alley management system with $1,600 in ESP32 microcontrollers. HN commenters — including venue operators and their technology advisors — explicitly confirmed the business opportunity and the absence of any modern web alternative between $49/month basic booking tools and $80K+ enterprise installs.

**Target users:** Independent bowling center owners (3,300–3,400 US centers, 85% on legacy systems) and new-build multi-activity entertainment venue operators. Primary ICP: owners of 15–30 lane centers with $400–800K annual revenue, paying $10–20K/year in maintenance contracts that renew every 3–5 years.

**5-year revenue target:** 700 venues × $400/mo = $3.4M ARR. Path to $10M ARR: 2,000+ venues across bowling and adjacent entertainment categories.

### What Makes This Special

VenueOS occupies the unoccupied center of the market: bowling-specific operational depth (lane management + integrated POS + kiosk + online booking) at independent operator pricing ($299–499/mo). Every current alternative is either too shallow (AlleyTrak: reservations only, no POS) or too expensive for the independent operator (CenterEdge/ROLLER: $550–800/mo, built for 32+ lane FEC operators).

**Three core differentiators:**

1. **First integrated reservations + POS for independent bowling at $299/mo** — competitors force operators into 2–3 system fragmentation (reservation tool + separate POS + separate booking page). VenueOS unifies all revenue streams on one screen.
2. **Stripe-native, zero payment lock-in** — all payment processing routes through the operator's own Stripe account. No proprietary processors, no transaction fees taken by VenueOS, no payment infrastructure lock-in.
3. **No-hardware, no-contract model** — browser-based, runs on any device, month-to-month. The absence of lock-in is itself a differentiator in a market defined by 5-year contracts and proprietary hardware.

**Core insight:** The $120K → $1,600 hardware gap has been exposed. The industry now needs the software equivalent: 2026 SaaS economics applied to a 1995 installed-system market.

## Project Classification

- **Project Type:** SaaS B2B (web application platform)
- **Domain:** Entertainment venue operations (payment processing, real-time availability management)
- **Complexity:** Medium — payment processing via Stripe, real-time lane state management, multi-role access control; no healthcare/fintech/government regulatory burden
- **Project Context:** Greenfield — no existing codebase; fresh build targeting a market with no modern web alternatives

---

## Success Criteria

### User Success

**Venue operators succeed when:**

- A new venue configures lane layout, POS menu, and Stripe connection and processes its first real transaction within 24 hours of account creation
- Front desk staff reach full operational proficiency (walk-ins, POS, lane management) within 2 hours of training on the platform
- Online booking fills ≥20% of lane reservations within 60 days of deployment — the threshold that makes operators feel the platform is driving business, not just managing it
- VenueOS operates without a P0 incident during peak hours (Friday 6pm–midnight, Saturday noon–midnight) across the first 10 paying venues
- Operators who replace their legacy system report a reduction in operational stress during Saturday night peak hours (qualitative NPS signal)

**Staff users succeed when:**

- A walk-in reservation is created, a lane activated, and shoes checked out in under 60 seconds from a single screen
- A party booking is accepted online, confirmed, and visible in the lane dashboard without staff intervention

**End customers succeed when:**

- A lane is booked, deposit paid, and confirmation received in under 90 seconds on mobile

### Business Success

| Metric | Month 6 | Month 12 | Month 24 |
|--------|---------|---------|---------|
| Paying venues | 15–25 | 50–75 | 150–250 |
| MRR | $5–8K | $15–30K | $50–100K |
| Monthly churn | <5% | <3% | <2% |
| Average revenue per venue/mo | $320 | $350 | $400 |
| New venues/month | 3–5 | 6–10 | 10–20 |
| CAC (blended) | <$3,000 | <$2,500 | <$2,000 |
| LTV:CAC | >3:1 | >4:1 | >5:1 |
| % venues using POS module | >70% | >80% | >85% |
| % venues using online booking | >60% | >75% | >80% |

**Go/No-Go at Month 6:** If <25 venues paying and churn >5%/month, diagnose root cause (product, distribution, or positioning) before scaling sales motion.

### Technical Success

- Platform availability ≥99.9% during Friday/Saturday peak hours, measured monthly
- API response times <500ms for 95th percentile under normal load (single venue, standard operations)
- Lane availability state reflects actual state within <2 seconds of any change (reservation, extension, check-in, hold)
- POS transaction completes end-to-end (Stripe payment capture + receipt) within 5 seconds for 95th percentile
- Zero data loss for POS transactions during any network interruption (offline queue with auto-sync)

### Measurable Outcomes

- **Onboarding completion:** >85% of new venues fully configured and processing live transactions within 7 days of account creation
- **POS adoption gate:** >70% of venues use VenueOS POS as primary POS (not just reservations) by Month 6 — the stickiness inflection point
- **Pricing validation:** Average venue MRR >$290/month sustained for 2 consecutive months by Month 6
- **Retention signal:** <5% monthly churn sustained for 2 consecutive months by Month 8
- **Adjacent market validation:** ≥3 non-bowling venues (axe throwing, escape rooms) operating successfully by Month 9
- **NPS:** >60 by Month 12

---

## Product Scope

### MVP — Minimum Viable Product (Phase 1, 8–10 Weeks)

**MVP Philosophy:** Revenue MVP — the minimum feature set that makes an operator confident enough to cancel their legacy maintenance contract and pay $299–499/month.

**Core User Journeys Supported:**
- Walk-in customer books and activates a lane at the front desk
- Customer books lanes online and pays a deposit
- Staff processes all revenue streams (lane time, shoes, food/beverage, retail) from one POS screen
- Customer uses kiosk to self-serve shoe rental and lane extension
- Operator views daily revenue and lane utilization in one dashboard

**Must-Have Capabilities (MVP):**

| Module | Capabilities |
|--------|-------------|
| Lane Manager | Real-time lane grid (all lanes × time slots), walk-in reservation, advance reservation, lane extension, maintenance holds, day/week view |
| POS | Shoe rental (inventory by size, check-out/check-in), F&B (menu items, modifiers, lane assignment), retail, party deposits, Stripe payment (card, Apple Pay, Google Pay, tap), digital/printed receipts, discounts with audit log |
| Kiosk Mode | Self-service tap-to-pay at lane (time extension, shoe rental, F&B orders, tab close), Stripe Terminal, staff PIN override, optional QR code per lane |
| Online Booking Widget | Embeddable iframe, customer flow (activity → date → lanes → deposit → confirmation), 24-hour reminder emails, operator booking management, waitlist |
| Reporting Dashboard | Daily revenue by category, lane utilization heatmap, busy-period analysis, week-over-week comparison, CSV export |
| Admin & Config | Venue setup (lanes, activity types, hours), pricing rules (per-hour, peak/off-peak), POS menu builder, staff roles (owner/manager/staff), Stripe onboarding |

### Growth Features (Phase 2, Months 10–18)

- Scoring display integration (QubicaAMF API, Brunswick Sync, Steltronic FOCUS-NEX) — removes #1 sales objection
- Party/event package builder (configurable packages, per-person pricing, deposit schedules, coordinator dashboard)
- Gift cards (digital, purchasable via booking widget) and loyalty program (points per dollar, birthday rewards)
- Multi-location support (chain operators: consolidated reporting, cross-location booking, centralized menu management)
- Native mobile app (iOS/Android) for staff operations

### Vision (Phase 3, Months 18–36+)

- Full FEC platform expansion: arcade/redemption management, laser tag, go-kart timing, VR bay management
- AI revenue optimization: demand forecasting, automated peak pricing suggestions, predictive F&B inventory
- Open API and app marketplace (accounting integrations, HR/scheduling, food delivery, photography booking)
- International expansion: UK/Europe (Steltronic monopoly; €200–400/month positioning)

---

## User Journeys

### Journey 1: Mike — The Modernizing Independent (Legacy Replacement)

**Persona:** Mike, 52, second-generation owner of a 20-lane center in suburban Ohio. Running QubicaAMF Conqueror X since 2011. Paid $95K install + $14K/year maintenance = $182K in maintenance alone over 13 years. Uses separate Square terminal at the bar (doesn't integrate with Conqueror). No online booking. Manual league scoring sheets.

**Trigger:** QubicaAMF maintenance renewal notice arrives. Mike Googles "bowling alley management software alternative to QubicaAMF."

**Awareness → Consideration:**
Mike finds VenueOS via a Google comparison article or Bowl Expo 2027 peer referral. He watches a 3-minute product demo. He reads 2–3 case studies from named bowling centers his size. He calls one reference customer. His key question: "Will this actually work on a Saturday night at 7pm with 80 people in the building?"

**Pilot Decision:**
Mike signs up for 30-day free pilot. VenueOS onboarding specialist spends 90 minutes on video call configuring 20 lanes, POS menu (bar + snack bar + shoe rental), and training two front desk staff. Mike runs VenueOS in parallel with Conqueror for 2 weeks, then goes live-only.

**First Value Moment ("aha!"):**
First Saturday night where online bookings fill 40% of lanes before 5pm. Front desk staff handle the 7pm walk-in surge without calling Mike. First month where Mike sees lane-by-lane revenue breakdown — something Conqueror never showed him — in one dashboard.

**Conversion:**
At Day 25, Mike upgrades to paid ($349/mo Pro plan). He cancels the QubicaAMF maintenance contract. Net monthly saving: $817/month ($1,166 maintenance → $349 VenueOS).

**Long-term Stickiness:**
Every month of transaction history, configured POS menus, and booking data increases switching cost. Mike refers two peer operators at Bowl Expo 2028.

**Journey Requirements Revealed:**
- Lane-aware POS (tickets linked to lane booking, full customer account per booking)
- Parallel operation capability (VenueOS and legacy system must not conflict for 2–3 weeks)
- Onboarding specialist workflow (video call config, lane setup, staff training materials)
- Revenue-by-lane reporting (not available in legacy systems — a "wow" moment)
- Saturday night reliability (the existential requirement — platform must not fail during peak)

---

### Journey 2: Sarah — The New Build Operator (Greenfield)

**Persona:** Sarah, 38, former restaurant GM opening a 16-lane entertainment center in Nashville with 6 axe throwing bays and a full-service bar. $800K in construction financing. 3 months before opening. Being pitched by QubicaAMF ($87K install quote for bowling systems alone).

**Awareness:**
Sarah Googles "bowling alley management software" before the QubicaAMF sales call. She finds VenueOS in a comparison article. She needs one platform for bowling + axe throwing — QubicaAMF told her that's a separate system.

**Consideration:**
Sarah requests a demo focused on multi-activity support. She confirms VenueOS handles bowling lanes and axe throwing bays from the same reservation dashboard. Gets pricing: $399/month for unlimited activities.

**Pilot Decision:**
Signs 30-day free trial 4 weeks before opening. Uses onboarding to configure 16 lanes + 6 axe throwing bays, bar POS menu, and train 3 front desk staff. Goes live on opening day.

**First Value Moment:**
Pre-opening online bookings fill 30% of opening weekend before the doors open. Party bookings arrive through the widget without Sarah touching a phone. Zero proprietary hardware purchased.

**Long-term:**
Sarah's center becomes a showcase reference for multi-activity venues. VenueOS uses her as a case study for other new-build operators.

**Journey Requirements Revealed:**
- Multi-activity support (bowling lanes and non-bowling courts/bays from one dashboard)
- Activity-type configuration at setup (lane count, court count, activity labels)
- Online booking widget supports activity-type selection
- Onboarding for new-build operators without legacy parallel-run requirement
- Pre-opening trial period (4 weeks before opening = critical configuration window)

---

### Journey 3: Front Desk Staff — Friday Night Rush

**Persona:** Jamie, 24, part-time front desk staff at a 20-lane bowling center. Working Friday 5pm–close. 15 walk-in groups arrive between 6:30–7:30pm. One POS terminal, one lane management screen.

**Opening Scene:**
Jamie opens VenueOS on the iPad at the front desk at 5pm. The lane grid shows 8 lanes pre-booked (online), 12 available. First walk-in group arrives at 6:15pm.

**Rising Action:**
Jamie creates a walk-in reservation for 4 people: selects 2 lanes, sets end time (1.5 hrs), adds shoe rental (4 pairs, sizes entered), processes payment ($48 lane time + $16 shoes = $64 via tap). Total time: 45 seconds. Lane activates on the display.

**Complication:**
At 7:15pm, a group asks to extend their lane time by 30 minutes. The adjacent lane becomes available. Jamie extends the booking in 2 taps. A different group at lane 8 wants to add food: nachos and 4 beers. Jamie creates an F&B ticket linked to lane 8, processes it, marks it as sent to kitchen.

**Resolution:**
By 8pm, 18 of 20 lanes are occupied. Zero calls to the manager. Zero system errors. Jamie closes the shift with lane utilization data already populated in the reporting dashboard.

**Journey Requirements Revealed:**
- Walk-in reservation creation in <60 seconds (groups, shoes, payment)
- Lane extension without disrupting other bookings
- F&B ticket creation linked to lane booking (not separate POS lookup)
- Mobile-optimized UI for tablet operation under pressure
- Real-time lane grid updates visible across all staff devices simultaneously

---

### Journey 4: Venue Owner — Monthly Reporting Review

**Persona:** Diana, 55, owns a 24-lane bowling center. Reviews business performance weekly on Sunday mornings from her home office laptop.

**Scene:**
Diana logs into VenueOS on her laptop. She navigates to the reporting dashboard.

**What She Sees:**
- This week vs. last week revenue: $14,200 vs. $12,800 (+10.9%)
- Lane utilization heatmap: Saturday 7–9pm at 97% capacity; Tuesday afternoon at 22%
- Revenue by category: lane time (61%), F&B (22%), shoe rental (12%), retail (5%)
- Top 3 lanes by revenue: lanes 1–3 (front section, closest to bar)

**What She Acts On:**
Diana emails the manager to explore Tuesday afternoon specials (the utilization gap). She notes that lane 1–3 premium proximity to the bar is worth charging a $5/hour premium — she adjusts pricing in the admin panel.

**Journey Requirements Revealed:**
- Week-over-week and month-over-month comparison reporting
- Revenue breakdown by category (not just total)
- Lane utilization heatmap by time-of-day and day-of-week
- Pricing rule configuration (per-lane pricing, time-of-day rates) accessible to owner role
- Dashboard accessible from any device without installing software

---

### Journey 5: End Customer — Online Lane Booking

**Persona:** Kevin, 34, wants to book lanes for his daughter's 10th birthday party (8 kids, 2 adults) at the local bowling center. Finds the booking button on the venue's website.

**Flow:**
Kevin clicks "Book Lanes" → selects "Bowling" → picks Saturday April 12 → sees available time slots → selects 2:00pm–4:00pm → picks 2 lanes → enters contact details → pays $60 deposit via Apple Pay → receives confirmation email with booking details and 24-hour reminder.

**Key Moments:**
- Mobile-first flow on his iPhone — no desktop required
- Apple Pay completes in one Face ID tap — no card entry
- Confirmation email arrives within 60 seconds
- 24-hour reminder email arrives automatically

**Journey Requirements Revealed:**
- Mobile-optimized booking flow (<90 seconds end-to-end on mobile)
- Activity type selection at top of booking flow
- Real-time availability display (no overbooking)
- Deposit payment via Stripe (cards, Apple Pay, Google Pay)
- Automated confirmation and reminder emails

### Journey Requirements Summary

| Capability Area | Revealed By Journey |
|-----------------|-------------------|
| Real-time lane state management | Staff (J3), Owner (J4) |
| Walk-in reservation in <60 seconds | Staff (J3) |
| Integrated POS (lane-aware F&B, shoe rental) | Mike (J1), Staff (J3) |
| Multi-activity support | Sarah (J2) |
| Online booking widget (mobile-first) | Customer (J5) |
| Automated booking emails | Customer (J5) |
| Revenue-by-category reporting | Owner (J4), Mike (J1) |
| Lane utilization heatmap | Owner (J4) |
| Per-lane and time-based pricing config | Owner (J4) |
| Onboarding workflow (config + training) | Mike (J1), Sarah (J2) |
| Staff role-based access | Staff (J3), Owner (J4) |
| Stripe-native payment (operator's own account) | All journeys |
| Kiosk self-service tap-to-pay | Mike (J1) — referenced in brief |

---

## SaaS B2B Specific Requirements

### Tenant Model

VenueOS is a **single-tenant-per-account** SaaS with shared infrastructure. Each venue account is isolated at the data layer:

- Each venue account has a unique `venue_id` as the root partition key
- All reservations, POS transactions, users, and configuration are scoped to `venue_id`
- No cross-venue data sharing in Phase 1 (multi-location support deferred to Phase 2)
- Stripe Connect: each venue connects its own Stripe account — VenueOS never holds venue payment credentials or funds
- Data export: venue owners can export all transaction data and reservation history at any time (CSV)
- Data retention: transaction data retained for 7 years to support operator accounting requirements
- Account termination: venue retains right to export all data within 30 days of cancellation

### RBAC Matrix

Three roles in Phase 1 MVP:

| Permission | Owner | Manager | Staff |
|-----------|-------|---------|-------|
| View all lanes and reservations | ✓ | ✓ | ✓ |
| Create/modify walk-in reservations | ✓ | ✓ | ✓ |
| Process POS transactions | ✓ | ✓ | ✓ |
| Issue refunds up to $50 | ✓ | ✓ | ✓ |
| Issue refunds >$50 | ✓ | ✓ | — |
| Apply manual discounts | ✓ | ✓ | Requires PIN |
| View reporting dashboard | ✓ | ✓ | — |
| Export transaction data | ✓ | — | — |
| Configure lanes and pricing | ✓ | — | — |
| Configure POS menu | ✓ | ✓ | — |
| Manage staff accounts | ✓ | — | — |
| Connect/disconnect Stripe | ✓ | — | — |
| Cancel/modify advance reservations | ✓ | ✓ | Same-day only |
| Access kiosk PIN override | ✓ | ✓ | — |

**Staff PIN:** Staff-role users can apply manual discounts only by entering a manager/owner PIN at the POS terminal, creating an audit trail.

### Subscription Tiers

| Tier | Price | Lanes/Courts | Target |
|------|-------|-------------|--------|
| Core | $299/mo | Up to 16 | Small independent (12–16 lanes) |
| Pro | $399/mo | Up to 32 | Mid-size independent (17–32 lanes) |
| Enterprise | $499/mo | Unlimited | Large or multi-activity centers |
| Annual Core | $249/mo (billed annually) | Up to 16 | 12-month commitment |
| Annual Pro | $329/mo (billed annually) | Up to 32 | 12-month commitment |
| Founding Venue LTD | $1,499 one-time | Unlimited | First 100 venues only |

**No transaction fees.** VenueOS charges only the flat monthly subscription. All payment processing fees are between the operator and Stripe directly.

**Trial:** 30-day free trial, no credit card required. Full functionality. Onboarding specialist call included.

**Billing:** Subscription billed monthly or annually via Stripe Billing. Venue owner manages billing in account settings. Downgrade/upgrade/cancel at any time (monthly plans cancel at end of current period).

### Integration List

**Phase 1 MVP (required):**

| Integration | Purpose | Mechanism |
|------------|---------|-----------|
| Stripe Payments | Card, Apple Pay, Google Pay, tap-to-pay at POS | Stripe.js + Payment Intents API (operator's own Stripe account via Connect) |
| Stripe Terminal | Kiosk tap-to-pay hardware | Stripe Terminal SDK |
| Stripe Billing | Subscription management | Stripe Billing API |
| Email (transactional) | Booking confirmation, 24-hour reminder, receipt emails | Resend or Postmark (configurable SMTP or managed service) |

**Phase 2 (post-MVP):**

| Integration | Purpose |
|------------|---------|
| QubicaAMF API | Scoring display integration (read lane status, activate/deactivate lanes) |
| Brunswick Sync | Scoring display integration |
| Steltronic FOCUS-NEX | Scoring display integration |
| QuickBooks / Xero | Accounting export (auto-sync daily revenue categories) |
| SMS notifications | Booking confirmations and reminders via SMS (Twilio) |

### Compliance Requirements

VenueOS is not subject to HIPAA, FINRA, or government procurement requirements. The following baseline requirements apply:

**Payment Security:**
- VenueOS never stores, processes, or transmits raw card numbers — all payment data handled exclusively by Stripe
- PCI-DSS SAQ A compliance achieved through Stripe's scope reduction (Stripe handles all card data)
- Stripe Terminal hardware is PCI PTS certified
- All Stripe API communications over TLS 1.2+

**Data Privacy:**
- Venue customer PII (name, email, phone) stored only for booking management and communication purposes
- No sale or sharing of customer data with third parties
- GDPR-compliant data export and deletion on request (relevant for future EU expansion)
- Cookie consent banner on booking widget (embedded on operator's website)

**General Security:**
- All data encrypted at rest (AES-256) and in transit (TLS 1.2+)
- Password-based authentication with bcrypt hashing
- MFA available (optional) for owner and manager roles in Phase 1; required for owner role in Phase 2
- Audit log for all discount applications, refunds, and pricing changes (immutable, 2-year retention)

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the minimum feature set that enables an operator to cancel their legacy maintenance contract and pay VenueOS $299/month with confidence.

**Validation hypothesis:** A bowling center operator who runs VenueOS as their primary system for 60 days (all POS transactions, all reservations, all online bookings) will not revert to their legacy system if VenueOS has zero P0 incidents during that period.

**MVP Resource Requirements:**
- 1 full-stack engineer (primary)
- 1 part-time designer/frontend
- 1 founder handling sales, onboarding, and support
- 8–10 weeks to initial paying customer

**Non-negotiable MVP constraints:**
- No proprietary hardware required (runs on any browser/tablet)
- Stripe integration must be operator's own account (no VenueOS payment intermediary)
- Month-to-month pricing (no contracts)
- Zero scoring display integration required (positions as "works alongside" existing scoring)

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
1. Walk-in reservation → lane activation → POS checkout (complete in one screen, <60 seconds)
2. Online lane booking → deposit payment → email confirmation (customer-facing, <90 seconds on mobile)
3. F&B and shoe rental POS transaction linked to active lane booking
4. Kiosk self-service tap-to-pay at lane
5. Owner reviews daily/weekly revenue and lane utilization from any device

**Must-Have Capabilities (MVP):**
- Lane management: real-time grid, walk-ins, advance reservations, extensions, maintenance holds
- Integrated POS: lane time + shoe rental + F&B + retail, all linked to lane booking, Stripe payment
- Kiosk mode: tap-to-pay, Stripe Terminal, staff PIN override
- Online booking widget: embeddable iframe, Stripe deposit, automated emails, waitlist
- Reporting: daily revenue by category, lane utilization heatmap, week-over-week, CSV export
- Admin: venue config, pricing rules, POS menu builder, staff accounts, Stripe onboarding

### Post-MVP Features

**Phase 2 (Months 10–18) — Defensibility:**
- Scoring hardware integration (QubicaAMF, Brunswick, Steltronic) — removes #1 sales objection
- Party/event package builder
- Gift cards and loyalty program
- Multi-location support
- MFA mandatory for owner role

**Phase 3 (Months 18–36+) — Platform:**
- Full FEC expansion (arcade, laser tag, go-karts, VR)
- AI revenue optimization and demand forecasting
- Open API and app marketplace
- International expansion (UK/Europe)

### Risk Mitigation Strategy

**Technical Risks:**
- *Real-time lane state at scale:* Use event-sourcing pattern for lane state; Postgres with row-level locking for reservation conflict prevention. Mitigation: load test with 32 lanes and 50 concurrent operations before first paying customer.
- *Stripe Terminal reliability:* Stripe Terminal has offline mode — transactions queue locally and sync when connection restores. Mitigates the "Saturday night POS failure" scenario.
- *Scoring display objection:* Explicitly scoped out of MVP. Prepared answer: "VenueOS manages reservations, POS, and payments. Your scoring displays keep running exactly as they do today."

**Market Risks:**
- *Operator tech aversion:* Mitigated by onboarding specialist call, 30-day free trial, and phone support. Early adopters (HN audience, Bowl Expo tech-forward operators) are the right beachhead — not the median 55-year-old operator.
- *BPAA incumbent relationships:* QubicaAMF and Brunswick have BPAA sponsorships. VenueOS competes on price and modernity, not association politics.

**Resource Risks:**
- *If fewer engineers than planned:* Kiosk module is lowest priority in MVP (most operators have front desk staff for Phase 1). Can ship Core + Pro with lane manager + POS + online booking only. Add kiosk in Month 3.
- *If sales slower than expected:* LTD founding venue offer ($1,499/lifetime) generates immediate cash and committed reference customers. Cap at 100 venues to preserve ARR growth.

---

## Functional Requirements

### Lane & Court Management

- FR1: Staff can view all lanes as a real-time grid showing occupancy status (available, reserved, in-progress, maintenance hold) for any selected date and time range
- FR2: Staff can create a walk-in reservation by specifying group size, lane selection, end time, and collect payment — completing the full flow in under 60 seconds
- FR3: Staff can create an advance reservation for any date up to 14 days ahead, assigning lane(s), time slot, and deposit amount
- FR4: Staff can extend an active lane session in configurable increments (e.g., 30-minute blocks) without disrupting adjacent bookings
- FR5: Staff can place a maintenance hold on any lane with a reason and duration, visible across all dashboard views
- FR6: Staff can manually reassign a reservation from one lane to another, adjusting pricing if applicable
- FR7: Venue owners can configure lane count, lane names, activity types (bowling, axe throwing, mini golf, etc.), and operating hours
- FR8: The system prevents double-booking of the same lane for overlapping time slots
- FR9: The system displays a week view showing all advance reservations across all lanes for planning purposes

### Point-of-Sale

- FR10: Staff can process payments for all revenue streams — lane time, shoe rental, food & beverage, retail merchandise, and party deposits — from a single POS screen linked to a lane booking
- FR11: Staff can manage shoe rental inventory by size (check-out, check-in, track availability by size count)
- FR12: Staff can create F&B tickets with item modifiers, assign them to a lane booking, and mark them as sent to kitchen
- FR13: The system processes card payments (credit, debit, Apple Pay, Google Pay, tap-to-pay) via the operator's own Stripe account
- FR14: The system generates digital receipts (emailed or SMS'd) and optionally prints receipts via connected receipt printer
- FR15: Staff can apply manual discounts (percentage or fixed) to any POS transaction; discounts >$50 require manager PIN and are recorded in the audit log
- FR16: Staff can apply promo codes to POS transactions, with configurable discount rules set by the owner
- FR17: Managers can process refunds up to $50 without approval; refunds >$50 require owner PIN and are logged in the audit trail
- FR18: Venue owners can configure the POS menu (categories, items, prices, modifiers, applicable taxes)

### Kiosk Mode

- FR19: Customers can self-serve via a kiosk interface to add time to their active lane booking
- FR20: Customers can self-serve via a kiosk interface to rent shoes, with size selection
- FR21: Customers can self-serve via a kiosk interface to order F&B items and close their tab with payment
- FR22: The kiosk interface processes tap-to-pay payments via Stripe Terminal hardware
- FR23: Staff can unlock kiosk override mode with a PIN to adjust prices, apply discounts, or process refunds at the kiosk
- FR24: Venue owners can generate a per-lane QR code that opens the kiosk interface on the customer's own mobile device

### Online Booking

- FR25: Venue owners can generate an embeddable booking widget (JavaScript snippet) for placement on their existing website
- FR26: Customers can book lanes through the widget by selecting activity type, date, time slot, lane count, and paying a deposit via Stripe
- FR27: The booking widget displays real-time lane availability, preventing selection of unavailable time slots
- FR28: The system sends automated booking confirmation emails and 24-hour reminder emails to customers
- FR29: Customers can join a waitlist for a fully-booked time slot and receive an automated notification if a slot opens
- FR30: Staff can view, confirm, cancel, and modify all advance reservations from the Lane Manager dashboard
- FR31: Venue owners can configure deposit amounts (flat or percentage of estimated total) per activity type

### Reporting & Analytics

- FR32: Venue owners can view a daily revenue summary broken down by revenue category (lane time, shoe rental, F&B, retail, deposits)
- FR33: Venue owners can view lane utilization as a heatmap by lane and by time slot across a selected date range
- FR34: Venue owners can compare current period revenue to prior equivalent period (this week vs. last week, this month vs. last month)
- FR35: Venue owners can export all transaction data for a selected date range as a CSV file
- FR36: Venue owners can view a revenue-per-lane breakdown showing which lanes generate the most revenue

### Account & Configuration

- FR37: Venue owners can configure per-hour lane pricing with different rates for weekday, weekend, and peak/off-peak time windows
- FR38: Venue owners can create staff accounts and assign roles (owner, manager, staff) with associated permission levels
- FR39: Venue owners can connect their Stripe account via a guided 10-minute onboarding flow
- FR40: Venue owners can view an immutable audit log of all discount applications, refunds, and pricing changes with actor, timestamp, and amount
- FR41: Venue owners can export all venue data (reservations, transactions, customer contacts) for account portability
- FR42: The system supports multi-activity venues by allowing multiple activity types with independent lane counts, pricing, and booking flows on one account

### Customer-Facing Communications

- FR43: The system sends customers automated booking confirmation emails within 60 seconds of booking completion
- FR44: The system sends customers automated 24-hour reminder emails for upcoming reservations
- FR45: Venue owners can customize the sender name and reply-to email address for all outbound customer emails

---

## Non-Functional Requirements

### Performance

- NFR1: The lane availability grid loads and displays current state for all lanes within 2 seconds for venues with up to 32 lanes, measured at 95th percentile under normal operating load
- NFR2: Lane state (reservation, extension, check-in, hold) reflects actual state within 2 seconds of any change across all connected staff devices, measured by end-to-end latency testing
- NFR3: POS transaction completes end-to-end (Stripe payment capture + receipt generation) within 5 seconds for 95th percentile, measured by transaction log timestamps
- NFR4: Online booking widget loads within 3 seconds on a 4G mobile connection (measured as Time to Interactive), and completes a full booking flow in under 90 seconds
- NFR5: API endpoints respond within 500ms for 95th percentile under normal single-venue load, measured by APM monitoring

### Reliability

- NFR6: Platform availability ≥99.9% during Friday 6pm–midnight and Saturday noon–midnight in the operator's timezone, measured monthly by uptime monitoring
- NFR7: POS operates in offline mode (queues transactions locally) during internet outages of up to 30 minutes, with automatic sync and zero data loss on reconnection
- NFR8: The system prevents duplicate lane bookings under concurrent reservation attempts, verified by concurrency load testing at 50 simultaneous requests for the same lane/time slot
- NFR9: Stripe Terminal (kiosk) operates in offline mode per Stripe's Terminal offline payment capability, ensuring kiosk payments are captured even during brief network interruptions

### Security

- NFR10: All data transmitted between client and server uses TLS 1.2 or higher; all data at rest is encrypted using AES-256
- NFR11: VenueOS achieves PCI-DSS SAQ A compliance through Stripe's scope reduction — no card numbers are stored, processed, or transmitted by VenueOS servers
- NFR12: All staff authentication requires a unique username and password; passwords are stored using bcrypt with a minimum cost factor of 12
- NFR13: Staff sessions expire after 8 hours of inactivity; session tokens are invalidated on explicit logout
- NFR14: The audit log for discounts, refunds, and pricing changes is append-only (immutable) and retained for a minimum of 2 years
- NFR15: Venue owner accounts support optional TOTP-based MFA in Phase 1; MFA is enforced for owner accounts in Phase 2

### Scalability

- NFR16: The system supports up to 50 concurrent staff users per venue account without performance degradation below NFR1–NFR5 thresholds, verified by load testing
- NFR17: The system architecture supports horizontal scaling to handle 1,000 venue accounts with standard cloud autoscaling, without code changes
- NFR18: The online booking widget handles up to 500 concurrent booking sessions per venue account (e.g., a marketing campaign or event announcement spike) without availability errors

### Integration

- NFR19: The Stripe Connect integration completes operator onboarding (account link + capability verification) within 10 minutes via guided flow, requiring no Stripe account pre-setup by the operator
- NFR20: The embeddable booking widget loads in an isolated iframe and does not conflict with the host website's CSS or JavaScript, verified against the top 5 website builder platforms (WordPress, Squarespace, Wix, Webflow, plain HTML)
- NFR21: Transaction data exported via CSV is formatted with ISO 8601 timestamps and UTF-8 encoding, importable into QuickBooks, Xero, and standard spreadsheet applications without transformation

---

*PRD completed: 2026-12-05*
*Based on: Product Brief (2026-12-04), Market Research (2026-12-04), Shortlisted Idea score 83–85/105*
*Ready for: Architecture workflow*
