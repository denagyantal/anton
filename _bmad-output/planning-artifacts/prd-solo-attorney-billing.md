---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/solo-attorney-billing.md
  - _bmad-output/planning-artifacts/market-research-solo-attorney-billing.md
  - _bmad-output/planning-artifacts/product-brief-solo-attorney-billing.md
workflowType: prd
project_name: SoloCounsel
research_topic: solo-attorney-billing
user_name: Root
date: 2026-12-04
classification:
  projectType: saas_b2b
  domain: legaltech
  complexity: high
  projectContext: greenfield
---

# Product Requirements Document — SoloCounsel

**Author:** Root
**Date:** 2026-12-04

---

## Executive Summary

SoloCounsel is a web-first legal billing and matter management platform for solo attorneys and 2-attorney firms — the 335,000–360,000 US practitioners systematically abandoned by incumbents (Clio, MyCase, PracticePanther) as those platforms raised prices 17–12% in 2025 and shifted product investment toward the 10–50 attorney segment.

The platform solves two compounding problems: (1) billable time leakage — solo attorneys lose an estimated 6.2 hours/week to forgotten entries, equivalent to $22,000–$61,000/year in unrecovered revenue; and (2) IOLTA trust account compliance risk — 1,247 attorneys received bar discipline for trust violations in 2025, the second most common cause, while affordable tools either omit trust accounting or require a separate QuickBooks subscription and manual reconciliation.

SoloCounsel closes this gap at $39/month flat: passive AI time capture from Google Calendar surfaces suggested billable entries at end-of-day for one-click approval, full IOLTA three-way reconciliation with client sub-accounts requires no QuickBooks integration, and total onboarding time targets under 60 minutes. No comparable product under $50/month combines all three capabilities.

**Target users:** Solo practitioners in PI, family law, estate/probate, and criminal defense (primary); virtual assistants and external accountants serving those practices (secondary).

**Go-to-market:** AppSumo LTD ($59–79) + community seeding (ABA SOLOSEZ, r/Lawyertalk) → 500 paying customers / $19.5K MRR within 12 months.

### What Makes This Special

No existing product under $50/month combines passive AI time capture, full IOLTA trust accounting (with sub-accounts and three-way reconciliation), and matter management optimized for solo practitioners. Smokeball has passive AI capture but costs $99–149/month and is Windows-first. Billables AI has AI capture but zero trust accounting. Clio has trust accounting but no AI capture at base tiers and costs $89–149/month. MyCase matches the price at $39/month but has no AI capture and requires an add-on for three-way reconciliation.

The core insight: solo attorneys don't have a time management problem — they have a time *recording* problem. The end-of-day approval workflow ("You had 3 events and 8 emails involving clients today — here are your suggested entries: Approve all?") requires 2–3 minutes of daily review and replaces the Friday-afternoon memory reconstruction that systematically undercharges clients.

The window for category position is 12–18 months before Clio and MyCase add AI capture to base tiers.

## Project Classification

- **Project Type:** SaaS B2B — web application, subscription + LTD pricing
- **Domain:** Legaltech — IOLTA trust accounting, ABA Model Rules compliance, bar discipline risk
- **Complexity:** High — regulated domain (trust account compliance), multi-tenant data isolation, payment processing, OAuth integration, compliance-critical immutable audit logs
- **Context:** Greenfield — new product, no existing codebase

---

## Success Criteria

### User Success

- **Billable recovery:** Users recover ≥3 hours/week of previously unrecorded billable time within 30 days of enabling AI capture, as measured by comparing approved AI suggestion hours against baseline (self-reported pre-SoloCounsel billing rate).
- **Onboarding:** Time from account creation to first invoice sent ≤60 minutes for ≥80% of new users, measured by cohort analytics; target ≤30 minutes at Month 6 as UX matures.
- **AI calibration:** AI time entry suggestion approval rate ≥60% by Day 30 (indicates calendar-to-matter matching accuracy is acceptable); approval rate ≥65% by Month 6.
- **Trust adoption:** ≥70% of new users complete trust account setup (deposit first retainer) within their first 7 days.
- **Daily engagement:** ≥65% of active users review and approve AI time entries ≥3 days/week.
- **Retention:** Day-7 retention ≥80%; Day-30 retention ≥65%.
- **Satisfaction:** NPS ≥40 at Month 3; ≥50 at Month 6; ≥60 at Month 12.
- **Admin burden:** User-reported monthly billing admin time ≤4 hours (down from industry average of 12+ hours).

### Business Success

- **Month 3:** 50 paying customers, $1,950 MRR, ≤5% monthly churn.
- **Month 6:** 500 paying customers, $19,500 MRR, ≤3% monthly churn, AppSumo launch with 200–400 LTD sales.
- **Month 12:** 1,500 customers, $50,000+ MRR, ≤2% monthly churn, NRR ≥110%.
- **Review presence:** 10 verified G2/Capterra reviews at Month 3; 50 at Month 6; 150+ at Month 12 — minimum 4-star average throughout.
- **Path to $10K MRR:** 256 customers at $39/month — achievable via AppSumo launch alone.
- **AppSumo validation:** ≥200 LTD sales in first 30 days of AppSumo listing confirms willingness-to-pay.
- **Competitive displacement:** ≥30% of beta signups self-identify as current Clio or MyCase users evaluating alternatives.

### Technical Success

- **Trust accounting integrity:** Zero trust account reconciliation errors across all production accounts per quarter; all trust transactions persisted to immutable append-only log within 500ms of operation.
- **AI suggestion latency:** End-of-day AI prompt delivered within 30 minutes of attorney's configurable cutoff time (default 6:00 PM local time) for ≥99% of active users.
- **System reliability:** 99.9% uptime during business hours (Mon–Fri 7:00 AM–8:00 PM local time for each account's configured timezone), as measured by uptime monitoring.
- **Onboarding flow completion:** Google Calendar OAuth connect-to-first-suggestion cycle completes in ≤5 minutes for ≥95% of users, as measured by funnel analytics.

### Measurable Outcomes

| Metric | Month 3 | Month 6 | Month 12 |
|---|---|---|---|
| Paying customers | 50 | 500 | 1,500 |
| MRR | $1,950 | $19,500 | $50,000+ |
| AI approval rate | ≥50% | ≥60% | ≥65% |
| Avg billable hrs/day per user | 5.0 | 5.5 | 6.0+ |
| Monthly churn | <5% | <3% | <2% |
| G2/Capterra reviews | 10 | 50 | 150+ |
| Onboarding (signup → first invoice) | <60 min | <45 min | <30 min |
| NPS | ≥40 | ≥50 | ≥60 |
| Trust reconciliation adoption | 60% | 80% | 85% |
| Support tickets/account/month | <2 | <1.5 | <1 |

---

## Product Scope

### MVP — Minimum Viable Product (Phase 1, Weeks 1–6)

**MVP Philosophy:** Problem-solving MVP — the product must demonstrate measurable billable recovery via AI capture AND provide compliant IOLTA trust accounting in a single session. Both capabilities must work reliably on Day 1; neither can be deferred.

**Core user journeys supported by MVP:**
- Solo attorney completes full billing week: captures time (AI + manual) → generates invoice → receives payment via Stripe
- Solo attorney manages client trust funds: deposits retainer → tracks expenditures against matter → generates monthly three-way reconciliation → sends to accountant

**Must-have capabilities:**

| Capability | Rationale |
|---|---|
| Matter management (create/edit/close matters with client, billing type, rate) | No time entry or invoice possible without it |
| Manual time entry (matter, duration, description, billable toggle) | Fallback for days when AI suggestions miss entries |
| Google Calendar OAuth + AI time capture (end-of-day suggestions) | Core product differentiator — the reason to choose SoloCounsel over MyCase |
| ABA-format invoice generation (PDF + email delivery) | Required to get paid; can't defer to v2 |
| Stripe payment links on invoices | Shortens payment cycle; no payment = no product value |
| Automated payment reminders (3/7/14-day overdue) | Reduces avg payment cycle from 65 to 30–45 days |
| IOLTA trust account with client sub-accounts | Legally required for any attorney handling retainers |
| Three-way reconciliation (bank × client ledger × trust journal) | Core compliance requirement; trust violations risk bar discipline |
| Low-balance alerts (attorney-configurable threshold) | Prevents overdraft violations; second most common bar discipline cause |
| State-specific IOLTA alerts (CA, TX, NY, FL) | 60%+ of US solo attorneys in these 4 states |
| Immutable trust transaction log (append-only) | Required for bar audit defensibility |
| Client portal — read-only invoice view + Stripe pay button | Reduces payment friction; no login required (token-based link) |
| Billing dashboard (outstanding receivables, trust balances, AI activity) | Required for practice management visibility |
| Practice area templates (PI, family, estate, criminal defense) | Reduces onboarding time; covers 80% of solo attorney practice areas |

### Growth Features (Phase 2, Weeks 7–16 post-launch)

- Outlook / Microsoft 365 calendar and email integration for AI time capture
- AI billing narrative generation (transforms raw calendar description into ABA-compliant time entry language)
- Full 50-state IOLTA low-balance threshold configuration (MVP covers CA, TX, NY, FL only)
- Automated retainer replenishment requests (triggers replenishment invoice when trust balance falls below threshold)
- Matter-level AI productivity insights (billing rate attainment, utilization analytics)
- WhatsApp / SMS time capture integration

### Vision (Phase 3, Year 2+)

- 2-attorney firm tier ($59/month per 2 seats) with role-based access and shared matter dashboard
- State court e-filing integration (CA and TX eCourt systems first)
- Full firm accounting (extends trust accounting to firm P&L — no QuickBooks for the firm at all)
- Matter profitability analysis and revenue forecasting
- International expansion: UK, Canada, Australia (similar bar structures)

---

## User Journeys

### Journey 1: Sarah (PI/Family Law) — Recovering Forgotten Time

**Opening:** Sarah is a 38-year-old solo PI/family law attorney in Texas. It's 5:45 PM on Thursday and she just returned from a client deposition. She has three billable calls today that she hasn't logged. She opens SoloCounsel on her laptop.

**Rising action:** Her end-of-day notification arrived at 6:00 PM: "You had 5 calendar events and 11 emails involving active clients today. Here are your suggested time entries." She sees her 2-hour deposition pre-filled against the matter name, a 45-minute call with another client, and two email threads automatically grouped. The deposition entry shows the correct client and matter — she clicks "Approve." She edits the call duration from 45 to 30 minutes. The email entries she approves as-is.

**Climax:** In 4 minutes, Sarah has logged 3.25 hours she would have reconstructed from memory on Friday — or never billed. She can see the running unbilled total for each matter update in real time.

**Resolution:** On Friday morning she reviews her week's unbilled entries: 24.5 hours across 11 matters. She generates 6 invoices in one pass, sending each with a Stripe payment link. By Monday, 2 clients have paid. Her average payment cycle is now 28 days, down from 67.

**Journey requirements revealed:** End-of-day AI prompt with configurable delivery time, one-click approve/bulk approve, inline edit before approval, matter-linked invoice generation, Stripe payment link on invoice, receivables dashboard.

---

### Journey 2: Marcus (New Solo) — First Week Trust Accounting

**Opening:** Marcus, 31, opened his solo criminal defense practice in Georgia 3 weeks ago. A client just paid a $2,500 retainer check. He needs to deposit it to his IOLTA account and track it properly — his biggest fear is a trust accounting mistake in his first year.

**Rising action:** Marcus opens SoloCounsel's trust account module. He creates the matter, selects "retainer" deposit type, enters $2,500, and assigns it to the client's sub-account. The system confirms: "Trust balance: $2,500 | Client ledger: $2,500 | Journal entry: recorded." He sees the three-way reconciliation view is balanced. He configures a low-balance alert at $500 — the system explains this triggers when funds drop below his threshold before he bills the full retainer.

**Climax:** Two weeks later, he generates his first invoice against the matter ($850). The system asks: "Charge against trust account? This will reduce the trust balance from $2,500 to $1,650." He confirms. The trust ledger updates, the balance alert threshold is still comfortable, and the invoice is marked paid from trust.

**Resolution:** At end of month 1, Marcus runs the monthly reconciliation report and exports it as a PDF. His accountant emails back: "This is exactly what I need — it matches the bank statement perfectly. Keep doing this." Marcus hasn't had a single trust accounting anxiety moment.

**Journey requirements revealed:** Trust sub-account per matter, deposit recording with matter allocation, three-way reconciliation view, low-balance alert configuration, invoice-to-trust-draw workflow, reconciliation report export (PDF + CSV).

---

### Journey 3: Elena (Clio Refugee) — Switching from an Expensive Platform

**Opening:** Elena, 45, runs a solo estate planning and probate practice in California. She's paying $228/month for Clio + Clio Grow. She's been evaluating alternatives for three weeks and found SoloCounsel on AppSumo. Her concern: she has 7 years of Clio data and multiple active estate matters with multiple beneficiary sub-accounts — Clio doesn't support sub-accounts natively.

**Rising action:** Elena downloads a CSV export from Clio and imports her active matters into SoloCounsel in 20 minutes using the CSV import wizard. She sets up her trust account and creates sub-accounts for three separate estate beneficiaries within one matter. SoloCounsel's trust module shows each beneficiary's ledger balance independently and in aggregate — something she's never had in Clio.

**Climax:** She runs her first Google Calendar sync and immediately sees 2.5 hours of suggested entries for the previous day's estate conference calls and document review sessions. She approves 2.0 hours and edits one entry. "This is what I was paying $228/month for and not getting," she thinks.

**Resolution:** By end of month 1, Elena has canceled her Clio and Clio Grow subscriptions ($228/month), is spending $39/month, and has the sub-account trust structure she couldn't get from Clio. She leaves a 5-star Capterra review: "Finally a tool that handles estate matter sub-accounts correctly without costing $200/month."

**Journey requirements revealed:** Matter import via CSV, trust sub-accounts within a single matter, state-specific IOLTA alerts for California, AI time capture on day 1 post-import, comparative invoice history view.

---

### Journey 4: VA/Legal Assistant — Managing Billing on the Attorney's Behalf

**Opening:** Carlos is a virtual assistant for Sarah (Journey 1). Sarah has granted him billing access in SoloCounsel. His role: generate and send invoices, follow up on overdue payments, and upload documents to matters. He does not have access to trust account functions.

**Rising action:** Carlos logs in and sees Sarah's billing dashboard: 6 matters with approved unbilled time ready for invoicing. He reviews each invoice preview — ABA-format, attorney letterhead, itemized time entries — and sends them to clients with Stripe payment links. He sets reminders for the two clients who are historically late payers.

**Climax:** One client's reminder fires at Day 7. Carlos follows up by email directly from the matter view. The client pays via the Stripe link within the hour. Carlos marks it received.

**Resolution:** Sarah reviews what Carlos accomplished in her 15-minute Monday morning check-in. She didn't have to touch billing at all this week.

**Journey requirements revealed:** Role-based access (billing read/write without trust account access), invoice preview before send, payment reminder scheduling, payment receipt marking, matter document upload.

---

### Journey 5: Accountant — Quarterly IOLTA Reconciliation Audit

**Opening:** Diana is the external bookkeeper for 4 solo attorney clients, including Sarah and Marcus. It's the last week of Q4. She needs IOLTA reconciliation reports for all 4 to satisfy their state bar continuing education records and annual trust account certifications.

**Rising action:** Diana logs in with read-only accountant access (no billing, no trust modifications — view and export only). She navigates to each client's trust account reporting view and exports the Q4 reconciliation: bank statement balance, client ledger total, trust journal total, and transaction-by-transaction detail.

**Climax:** Each export is a formatted PDF and CSV that exactly matches what the state bar requires for trust account certification documentation. What used to take Diana 3 hours per client (reconciling Clio exports against QuickBooks) now takes 15 minutes per client.

**Resolution:** Diana emails all 4 reports to her clients within 2 hours. She recommends SoloCounsel to two more solo attorney clients she bookkeeps for who are still on spreadsheets.

**Journey requirements revealed:** Read-only accountant access role (view + export, no edit), trust account reconciliation export (PDF + CSV), date-range filtering, transaction detail view, client ledger audit trail.

---

### Journey Requirements Summary

| Capability Area | Journeys Requiring It |
|---|---|
| AI time capture + end-of-day suggestion workflow | 1, 3 |
| Matter management (create, import, templates) | 1, 2, 3 |
| Manual time entry | All |
| Invoice generation + Stripe payment links | 1, 4 |
| Automated payment reminders | 1, 4 |
| IOLTA trust account with sub-accounts | 2, 3, 5 |
| Three-way reconciliation view + reporting | 2, 5 |
| Low-balance alerts | 2 |
| Trust-to-invoice draw workflow | 2 |
| Client portal (read-only + pay button) | 1, 4 |
| Billing dashboard (receivables, trust balances) | 1, 4, 5 |
| Role-based access (attorney, VA, accountant) | 4, 5 |
| CSV matter import + data migration | 3 |
| State-specific IOLTA alerts | 3 |
| Reconciliation report export (PDF + CSV) | 2, 3, 5 |

---

## Domain-Specific Requirements

### Compliance and Regulatory

**IOLTA Trust Account Rules (ABA Model Rule 1.15 + State Variants):**
- Each attorney's client trust funds must be held in a separate IOLTA account; SoloCounsel must maintain client sub-ledgers that segregate each client's funds within the attorney's IOLTA account.
- Three-way reconciliation (bank statement balance = sum of client sub-ledger balances = trust journal running balance) is required by all 50 state bars and must be verifiable at any point in time.
- Trust transactions must be recorded with client/matter attribution, transaction type (deposit, withdrawal, wire, check), date, and running balance; partial records are a disciplinary violation.
- Funds may not be withdrawn from trust until earned (invoiced); the trust-to-invoice draw workflow must enforce this sequence.
- Client notification of fund receipt is required in some states; SoloCounsel must support email confirmation of retainer deposit to client.

**State-Specific IOLTA Thresholds (MVP: CA, TX, NY, FL):**
- California: Interest on IOLTA account must be remitted to State Bar; alert if account falls below $500 without an open matter balance explaining the shortfall.
- Texas: IOLTA records must be retained for 5 years; export must include full transaction history for audit.
- New York: Monthly reconciliation required; SoloCounsel must enforce monthly reconciliation confirmation or alert.
- Florida: Trust account overdraft must be reported to Florida Bar within 10 days; SoloCounsel must alert attorney immediately on reconciliation error that could indicate overdraft.

**Bar Disciplinary Risk Mitigations:**
- All trust transactions must be recorded in an immutable append-only log; records may never be deleted or modified, only corrected via offsetting entries with attribution.
- Monthly reconciliation export must match state bar submission format requirements for CA, TX, NY, FL.
- Low-balance alert threshold is attorney-configurable and fires before the balance reaches zero.

**Data Privacy:**
- Attorney-client communications and matter details are attorney-client privileged; SoloCounsel must not access, analyze, or expose matter content for any purpose beyond the attorney's authorized use.
- SoloCounsel does not process protected health information (PHI) and is not subject to HIPAA in its MVP scope; personal injury matters may reference medical records but SoloCounsel stores references only, not the records themselves.
- PCI-DSS compliance for Stripe payment processing: SoloCounsel must not store card numbers; all payment data must route through Stripe's PCI-compliant infrastructure with no SoloCounsel server-side storage of card data.

### Technical Constraints

- **Immutable audit log:** Trust transactions written to append-only log in a separate storage layer from the application database; application layer must not expose delete or update operations on trust transaction records.
- **Multi-tenant data isolation:** Each attorney's data (matters, time entries, trust transactions, documents) must be isolated at the database level (row-level security or separate schema); a bug must not expose Attorney A's data to Attorney B.
- **Encryption:** All attorney and client data encrypted at rest (AES-256) and in transit (TLS 1.3 minimum); trust account balances encrypted at rest.
- **Data residency:** MVP data stored in US-only cloud infrastructure (AWS us-east-1 or us-west-2); required for state bar compliance in NY and CA.

### Integration Requirements

- **Google Calendar OAuth 2.0:** Read-only scope for calendar events (`calendar.events.readonly`); attorney grants access during onboarding; SoloCounsel reads event titles, attendees (name matching), duration, and date; does not store raw event content.
- **Stripe Connect:** Payment processing for client invoices; Stripe webhooks update invoice payment status in SoloCounsel; SoloCounsel stores Stripe customer ID and payment intent IDs, never card data.
- **Email delivery (Transactional):** Invoice emails, payment reminders, and reconciliation reports sent via transactional email provider (SendGrid or Resend); attorney's letterhead name and contact info appear as sender.

### Risk Mitigations

| Risk | Mitigation |
|---|---|
| Trust transaction recorded incorrectly | Double-entry transaction model; every debit has a matching credit; reconciliation view shows discrepancy immediately |
| Attorney loses access to trust records | Full trust history exportable at any time (CSV + PDF); no account lock without 30-day data export window |
| Calendar integration returns incorrect client match | AI suggestion requires attorney approval; no entry is recorded without explicit attorney confirmation |
| State bar rule changes invalidate IOLTA logic | State-specific IOLTA rules maintained as configurable parameters, not hard-coded logic; can be updated without deployment |
| PCI-DSS exposure | All payment card data flows through Stripe.js (client-side tokenization); SoloCounsel servers never receive card numbers |

---

## Innovation and Novel Patterns

### Detected Innovation Areas

**1. Passive AI Time Capture for Legal Practice**
No current sub-$50/month legal tool combines passive calendar-based time capture with matter management and trust accounting. The end-of-day approval workflow — surfacing suggested entries rather than requiring real-time logging — directly addresses the structural cause of billable time leakage (the attorney is in court or in conversation; they cannot log time while working). The validation signal: Billables AI charges $47/month as a standalone add-on to legal PM software, confirming attorneys will pay for this capability separately; SoloCounsel bundles it at no additional cost.

**2. IOLTA Trust Accounting at the Solo Price Point**
Trust accounting compliance has historically been a premium feature ($99+/month) or an enterprise add-on. SoloCounsel treats it as a first-class capability at the base tier, using the compliance risk (bar discipline) as the core "must-have" reason to adopt. The innovation is positioning trust accounting compliance as a customer acquisition moat: once an attorney's trust transactions are recorded in SoloCounsel, switching costs are extremely high (bar audit history must be retained for 5+ years).

**3. AppSumo LTD as the Legal Software Acquisition Channel**
No major legal practice management platform has appeared on AppSumo. Solo attorneys are price-sensitive and deal-aware; the AppSumo community overlaps with the solo attorney market (small business operators, freelancers, bootstrapped professionals). First-mover position in the AppSumo legal category represents a low-cost, high-trust acquisition channel that cannot be replicated once a category leader is established.

### Market Context and Competitive Landscape

| Competitor | AI Capture | Trust Accounting | Price | Key Gap vs. SoloCounsel |
|---|---|---|---|---|
| Clio Essentials | Add-on ($149+) | Limited (no sub-accounts) | $89–99/mo | 2.5× the price, AI is an add-on |
| MyCase | None | Add-on (+$39/mo) | $39–78/mo | No AI, trust is add-on |
| PracticePanther | None | Unclear base tier | $49–69/mo | No AI, trust unclear |
| Smokeball | ✅ AutoTime | ✅ | $99–149/mo | 2.5–4× price, Windows-first |
| Billables AI | ✅ | None | $47/mo (add-on) | No trust accounting, not standalone |
| **SoloCounsel** | **✅ Core** | **✅ All tiers** | **$39/mo** | — |

### Validation Approach

- **Beta cohort:** 25 attorneys from ABA SOLOSEZ and r/Lawyertalk recruited for free 60-day access; validation gate: ≥60% approve AI suggestions ≥3 days/week at Day 30.
- **Trust accounting validation gate:** ≥70% of beta users complete trust account setup within Day 7 (confirms they view it as essential, not optional).
- **Willingness-to-pay gate:** ≥20 of 25 beta users confirm they would pay $39/month or convert to AppSumo LTD.
- **AppSumo validation:** 200+ LTD sales in first 30 days confirms solo attorney demand at the price point.

### Risk Mitigation

| Innovation Risk | Mitigation |
|---|---|
| Calendar-to-matter matching accuracy is too low for adoption | Fallback to manual time entry is fully functional; AI is additive, not required; matching improves with matter name vocabulary after first week |
| Attorneys don't trust AI suggestions for billable time | Explicit one-click approval required for every entry; no entry is ever auto-recorded; attorneys control every billable unit |
| AppSumo LTD buyers don't convert to MRR | LTD is capped at 20 active matters; growth past 20 matters requires subscription upgrade (natural upgrade trigger for successful practices) |

---

## SaaS B2B Specific Requirements

### Project-Type Overview

SoloCounsel is a multi-tenant web SaaS application targeted at solo B2B buyers (attorneys are small business operators). Key SaaS characteristics:

- **Single-seat primary:** MVP targets one attorney per account; secondary users (VA, accountant) have role-based access within the attorney's account
- **Subscription + LTD pricing:** Monthly subscription ($39/$79) and lifetime deal ($59/$79 AppSumo) with feature differentiation enforced by plan
- **Self-serve onboarding:** No implementation consultant; attorney must reach first invoice in one session without support
- **State-configurable compliance:** IOLTA rules vary by state; configuration is data-driven, not code-driven

### Technical Architecture Considerations

**Multi-tenancy model:**
- Tenant = attorney account; all data (matters, time entries, invoices, trust transactions, documents) is scoped to tenant ID
- Row-level security (RLS) enforced at database layer for all tenant-scoped tables; application layer never executes cross-tenant queries
- Shared infrastructure with strict data isolation (not siloed per-tenant databases in MVP); single-tenant database schema option available as growth path for enterprise tier

**Authentication and authorization:**
- Primary authentication: email + password with MFA option (TOTP); Google OAuth login supported (integrates with Calendar OAuth consent flow)
- Roles within account: `owner` (attorney — full access), `billing` (VA — time entry, invoices, reminders, no trust), `readonly` (accountant — view + export only, no edit)
- Session management: JWT with 24-hour expiry; refresh token rotation; device trust for 30-day sessions on recognized devices

**Subscription enforcement:**
- Plan limits enforced server-side: `$39 plan` → max 20 active matters; `$79 plan` → unlimited matters; `LTD $59 plan` → 20 matters, no AI capture; `LTD $79 plan` → 20 matters, AI capture included
- Matter count check on matter creation; graceful upgrade prompt when limit reached
- Stripe Billing manages subscription lifecycle (upgrades, downgrades, cancellations, failed payments)

**Google Calendar integration:**
- OAuth 2.0 authorization code flow; `calendar.events.readonly` scope only
- Incremental sync: poll calendar events for the past 48 hours each evening at attorney's configured end-of-day time
- Matter name matching: fuzzy match event titles and attendee names against active matter names and client names; confidence threshold configurable (default: 70%)
- AI suggestion pipeline: calendar events → matter match → suggestion record → end-of-day notification → attorney review → approved time entry

**State-specific IOLTA configuration:**
- IOLTA rules stored in a configuration table: `state`, `notification_threshold`, `retention_years`, `monthly_reconciliation_required`, `overdraft_reporting_days`
- MVP states seeded at launch: CA, TX, NY, FL; additional states added via config updates without code deployments
- Attorney selects their state during account setup; state-specific alerts and report formats activated automatically

### Implementation Considerations

- **Framework preference:** Web-first; responsive design for mobile use in court; no native mobile app in MVP (PWA acceptable for in-court time entry)
- **Invoice PDF generation:** Server-side PDF rendering for ABA-format invoices; attorney letterhead customizable (name, address, bar number, logo)
- **Email delivery:** Transactional email via SendGrid or Resend; attorney email domain optional (default: notifications from SoloCounsel domain with attorney name as display name)
- **Document storage:** Per-matter document storage for MVP (upload, view, download); no document assembly or template generation in MVP
- **Analytics:** Event tracking for activation funnel (Calendar connected → first AI suggestion → first approval → first invoice → first payment); cohort analysis for Day-7 and Day-30 retention

---

## Project Scoping and Phased Development

### MVP Strategy and Philosophy

**MVP Approach:** Problem-solving MVP — the product must demonstrate measurable billable recovery via AI capture AND provide compliant IOLTA trust accounting in a single product. Neither can be deferred because: (1) AI capture without trust accounting misses the second critical pain point and fails to displace Clio for the attorney managing retainers; (2) trust accounting without AI capture is indistinguishable from MyCase at the same price.

**Resource requirements:** 1 full-stack developer + 1 designer (part-time); 4–6 weeks to MVP.

### MVP Feature Set (Phase 1)

**Core user journeys supported:** Complete billing week (AI capture → review → invoice → Stripe payment); complete trust management week (deposit → track → invoice against trust → reconcile).

**Must-have capabilities:**
1. Matter management (create, edit, close; billing types: hourly, flat-fee, contingency; practice area templates)
2. Manual time entry
3. Google Calendar OAuth + AI time capture (end-of-day suggestions, approve/edit/reject)
4. Invoice generation (ABA-format PDF, email delivery, Stripe payment link)
5. Automated payment reminders (3/7/14-day overdue)
6. IOLTA trust account with client sub-accounts
7. Three-way reconciliation view
8. Low-balance alerts + state-specific IOLTA alerts (CA, TX, NY, FL)
9. Immutable trust transaction log
10. Trust-to-invoice draw workflow
11. Client portal (read-only invoice view + Stripe pay button, token-based no-login)
12. Billing dashboard (outstanding receivables, trust balances, AI suggestion activity)
13. Role-based access (owner, billing, readonly)
14. Matter CSV import (for Clio/MyCase refugees)
15. Reconciliation report export (PDF + CSV)
16. Practice area templates (PI, family, estate, criminal defense)

### Post-MVP Features

**Phase 2 (Weeks 7–16 post-launch):**
- Outlook / Microsoft 365 calendar + email integration for AI capture
- AI billing narrative generation
- Full 50-state IOLTA configuration
- Automated retainer replenishment requests
- Matter-level AI productivity insights
- WhatsApp / SMS time capture

**Phase 3 (Year 2+):**
- 2-attorney firm tier with shared matter dashboard and role-based access
- State court e-filing integration (CA, TX first)
- Full firm accounting (extends trust to firm P&L)
- Matter profitability analysis and revenue forecasting
- International expansion (UK, Canada, Australia)

### Risk Mitigation Strategy

**Technical Risks:**
- *Calendar-to-matter matching accuracy:* Mitigated by: (1) explicit attorney approval required for every entry, (2) confidence threshold configurable per attorney, (3) match improves as matter vocabulary accumulates over first 2 weeks of use.
- *IOLTA logic correctness:* Mitigated by: double-entry bookkeeping model, automated reconciliation discrepancy detection, beta testing with 25 attorneys across CA, TX, NY, FL before public launch.

**Market Risks:**
- *CaseTempo or Smokeball launches aggressive solo pricing:* Mitigated by AppSumo LTD lock-in (grandfathered pricing creates switching cost), community presence in ABA SOLOSEZ (relationship-based moat), and 12–18 month first-mover window.
- *Willingness-to-pay not validated:* AppSumo launch serves as the primary market validation event; launch only after 25 beta user gates are met.

**Resource Risks:**
- *Under-resourced build:* MVP scope is explicitly bounded; Outlook integration, court e-filing, and native mobile apps are all deferred to Phase 2+.
- *Smaller team:* Minimum viable team is 1 full-stack developer; designer is part-time; product and QA handled by founder.

---

## Functional Requirements

### Matter Management

- FR1: Attorney can create a matter with client name, matter name, billing type (hourly, flat-fee, contingency), rate, and optional retainer amount.
- FR2: Attorney can apply a practice area template (PI, family law, estate/probate, criminal defense) during matter creation to pre-populate billing type and default fields.
- FR3: Attorney can transition matter status between Active, Inactive, and Closed; closed matters appear in archive and retain all history.
- FR4: Attorney can upload documents to a matter (PDF, DOCX, JPG, PNG; max 25MB per file).
- FR5: Attorney can import matters from a CSV file containing at minimum: client name, matter name, billing type, rate.
- FR6: Attorney can search and filter matters by status, practice area, client name, and date range.

### Time Entry

- FR7: Attorney can manually create a time entry with matter assignment, duration (hours:minutes), description, date, and billable toggle.
- FR8: Attorney can edit or delete any time entry before it appears on an invoice; entries on issued invoices become read-only.
- FR9: Attorney can view all unbilled time entries grouped by matter with running subtotals in billable value.
- FR10: VA (billing role) can create, edit, and delete time entries on behalf of the attorney with the same permissions.

### AI Time Capture

- FR11: Attorney can connect their Google Calendar account via OAuth 2.0 (read-only scope); connection completes in a single browser session.
- FR12: Attorney receives an end-of-day notification at their configurable cutoff time (default 6:00 PM local) containing AI-suggested time entries derived from that day's calendar events matched to active matters.
- FR13: Attorney can approve, edit, or reject each AI-suggested time entry individually; can also bulk-approve all suggestions with one action.
- FR14: Approved AI suggestions are immediately added to the matter's unbilled time entries with no additional steps.
- FR15: Rejected AI suggestions are discarded; attorney can optionally create a manual entry from the same event.
- FR16: Attorney can configure the minimum confidence threshold (1–100%) below which AI suggestions are not surfaced (default: 70%).
- FR17: Attorney can disconnect Google Calendar at any time; disconnection stops future AI suggestions but does not delete historical approved entries.

### Invoice Management

- FR18: Attorney can generate an ABA-format invoice from all unbilled time entries for a matter, with itemized time entries, billing rate, matter reference, and attorney contact info.
- FR19: Attorney can customize invoice header with their name, address, bar number, and optional logo.
- FR20: Attorney can generate a flat-fee invoice for a matter with a fixed amount and optional description.
- FR21: Attorney can preview an invoice as a PDF before sending.
- FR22: Attorney can send an invoice to a client via email directly from SoloCounsel; email includes the PDF attachment and an embedded Stripe payment link.
- FR23: Attorney can manually record an invoice as paid (check, wire, cash) without using Stripe.
- FR24: Attorney can configure automated payment reminders at 3, 7, and 14 days overdue; reminders are sent to the client email on record for the matter.
- FR25: Attorney can view invoice history per matter with status (draft, sent, paid, overdue, void).
- FR26: VA (billing role) can generate, send, and manage invoices on behalf of the attorney.

### IOLTA Trust Accounting

- FR27: Attorney can create an IOLTA trust account linked to their account; each account supports one trust account in MVP.
- FR28: Attorney can create client trust sub-accounts within the IOLTA account, with one sub-account per matter.
- FR29: Attorney can record a trust deposit (retainer, settlement proceeds) with client/matter attribution, amount, source (check, wire, ACH), and date.
- FR30: Attorney can record a trust withdrawal (invoice payment, disbursement) with client/matter attribution, amount, payee, and date; system prevents withdrawals that would overdraw a client's sub-account balance.
- FR31: Attorney can view the three-way reconciliation view at any time showing: bank statement balance (manually entered), sum of client sub-ledger balances, and trust journal running balance; discrepancies are highlighted in red.
- FR32: Attorney can configure a low-balance alert threshold per matter sub-account; alert fires when sub-account balance falls below threshold.
- FR33: Attorney receives automatic state-specific IOLTA compliance alerts based on their selected state (CA, TX, NY, FL in MVP).
- FR34: Attorney can generate a monthly trust reconciliation report (PDF + CSV) covering selected date range, all transactions, beginning and ending balances per sub-account, and three-way reconciliation confirmation.
- FR35: Attorney can record a correction entry (offsetting debit/credit with reason) when a trust entry contains an error; original entries remain in the immutable log.
- FR36: Trust-to-invoice draw: attorney can apply trust funds to pay an issued invoice; system records the trust withdrawal and marks the invoice as paid in one operation.
- FR37: Accountant (readonly role) can view full trust account history and export reconciliation reports without editing any records.

### Client Portal and Payments

- FR38: Client receives a unique token-based link (no account creation required) to view their invoices and outstanding balance for a matter.
- FR39: Client can pay an outstanding invoice via the portal using credit card or ACH through Stripe.
- FR40: Attorney is notified immediately when a client pays via the portal; invoice status updates to "Paid" in SoloCounsel.
- FR41: Client can view invoice history for their matter via the portal (current and past invoices).

### Billing Dashboard and Reporting

- FR42: Attorney can view a dashboard showing: total outstanding receivables by matter, trust account balances by matter, recent AI suggestion activity (suggestions surfaced, approval rate, total hours approved), and upcoming payment reminders.
- FR43: Attorney can view a monthly billing summary report: total hours recorded, total invoiced, total collected, average payment cycle in days.
- FR44: Attorney can filter dashboard and reports by date range, matter, and practice area.

### Account and Access Management

- FR45: Attorney can invite a user (VA or accountant) to their account by email and assign them a role (billing or readonly).
- FR46: Attorney can revoke access for any secondary user at any time; revoked user loses access immediately.
- FR47: Attorney can configure their practice state for state-specific IOLTA rules during onboarding and update it in settings.
- FR48: Attorney can configure their end-of-day AI suggestion delivery time (default 6:00 PM) and timezone.

---

## Non-Functional Requirements

### Performance

- **NFR1 — Page load:** Dashboard, matter list, and invoice list views load in under 2 seconds for 95th percentile under normal load (up to 500 concurrent sessions), as measured by application performance monitoring.
- **NFR2 — Invoice generation:** PDF invoice renders and is available for download or email delivery within 3 seconds of attorney initiating generation, for invoices with up to 100 line items, as measured by server-side instrumentation.
- **NFR3 — AI suggestion delivery:** End-of-day AI suggestion notification delivered to attorney within 30 minutes of their configured cutoff time for ≥99% of active users on any given day, as measured by notification delivery logs.
- **NFR4 — Trust transaction write:** Trust deposit and withdrawal operations complete (database commit + audit log write) within 500ms for 99th percentile, as measured by server-side tracing.
- **NFR5 — Calendar sync:** Google Calendar event fetch and AI suggestion generation for a single day's events completes within 60 seconds, as measured by background job execution logs.

### Security

- **NFR6 — Data encryption at rest:** All attorney data (matters, time entries, invoices, trust transactions, documents) encrypted at rest using AES-256; encryption keys managed via cloud KMS.
- **NFR7 — Data encryption in transit:** All client-server communication over TLS 1.3 minimum; HTTP requests redirect to HTTPS; HSTS header enforced.
- **NFR8 — Multi-tenant isolation:** No API endpoint, background job, or database query may return data belonging to a different tenant; tested via penetration test before beta launch and after each major release.
- **NFR9 — Immutable trust log:** Trust transaction records stored in an append-only log; application layer exposes no delete or update endpoint for trust transactions; direct database access to trust log table restricted to audit-only roles with access logged.
- **NFR10 — Authentication security:** Passwords hashed with bcrypt (cost factor ≥12); brute-force protection via rate limiting (5 failed attempts → 15-minute lockout); MFA via TOTP available for all accounts; mandatory MFA enforced for trust account operations.
- **NFR11 — PCI-DSS scope reduction:** SoloCounsel servers never receive, process, or store payment card numbers; all card data tokenized via Stripe.js on the client before server submission; SoloCounsel maintains SAQ-A PCI-DSS compliance.
- **NFR12 — Session security:** JWT access tokens expire after 24 hours; refresh tokens rotated on use; sessions invalidated on password change; active session list visible to attorney with remote revocation capability.

### Scalability

- **NFR13 — Concurrent users:** System supports 10,000 concurrent authenticated sessions with less than 10% degradation in NFR1 response time targets, achieved through horizontal scaling of stateless application tier.
- **NFR14 — Data volume:** System supports accounts with up to 500 active matters, 10,000 time entries, and 5,000 invoices without performance degradation below NFR1 targets.
- **NFR15 — Storage growth:** Document storage scales to 10GB per account without requiring architectural changes; storage billed as usage grows beyond included allowance.

### Reliability

- **NFR16 — Uptime:** 99.9% uptime during business hours (Mon–Fri 7:00 AM–8:00 PM in each account's configured timezone), as measured by external uptime monitoring; planned maintenance outside business hours with 48-hour advance notice.
- **NFR17 — Trust accounting consistency:** Trust account balance calculations must be ACID-compliant; partial transaction failures must roll back completely; no trust account balance may reflect a partial debit or credit under any failure condition.
- **NFR18 — Data durability:** Account data, trust transactions, and documents backed up daily to geographically separate storage; point-in-time recovery available for the past 30 days; RTO ≤4 hours, RPO ≤24 hours.
- **NFR19 — Email delivery:** Invoice emails, payment reminders, and reconciliation reports delivered with ≥98% success rate as measured by transactional email provider delivery receipts; bounced deliveries flagged for attorney review within 1 hour.

### Integration Reliability

- **NFR20 — Google Calendar resilience:** Calendar sync failures (OAuth token expiry, API quota, network error) are handled gracefully; attorney receives in-app notification of sync failure; previously approved time entries are unaffected; failed sync retried automatically after 1 hour.
- **NFR21 — Stripe payment resilience:** Failed Stripe payment webhook delivery retried automatically per Stripe's webhook retry policy (up to 72 hours); duplicate webhook events handled idempotently; payment status discrepancies between Stripe and SoloCounsel flagged for attorney review within 24 hours.

### Accessibility

- **NFR22 — WCAG 2.1 AA compliance:** Core user flows (matter creation, time entry approval, invoice generation, trust deposit) meet WCAG 2.1 AA standards for color contrast, keyboard navigation, and screen reader compatibility; tested with automated tooling (axe) on each release.
- **NFR23 — Mobile responsiveness:** All pages render usably on mobile viewport (375px minimum width); attorney can approve AI suggestions and create manual time entries from a mobile browser without horizontal scrolling.

---

*PRD for SoloCounsel completed 2026-12-04. Next recommended step: `create-architecture` — technical architecture decisions covering tech stack, data model, API design, trust accounting ledger implementation, multi-tenant isolation strategy, and AI suggestion pipeline.*
