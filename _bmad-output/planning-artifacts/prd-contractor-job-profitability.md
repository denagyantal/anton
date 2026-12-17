---
stepsCompleted: [1, 2, 2b, 2c, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
inputDocuments:
  - ideas/shortlisted/solo-contractor-job-profitability-tracker.md
workflowType: 'prd'
lastStep: 12
date: '2026-12-17'
author: Root
classification:
  projectType: saas_b2b
  domain: contractor-tools / smb-finance
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document — Solo Contractor Job Profitability Tracker

**Author:** Root  
**Date:** 2026-12-17  
**Status:** Complete

---

## Executive Summary

Solo trade contractors — painters, plumbers, tile setters, HVAC technicians, landscapers, handymen — cannot determine whether a job was profitable until weeks after completion. The estimate lives in Joist (or a Word doc), material receipts pile up in the truck cab, and labor hours exist only in memory. By the time the check clears, it is too late to reprice, absorb cost overruns, or change how future jobs are bid.

**Solo Contractor Job Profitability Tracker** is a focused $19/month mobile-first SaaS tool that answers the one question these contractors ask but cannot currently answer: *"Did that job actually make me money?"* It connects the three fragmented data sources — estimate, material receipts, and labor hours — and surfaces a per-job profit dashboard with zero accounting jargon.

The addressable market is 1.986 million sole-proprietor specialty trade contractors in the US. No tool at $25/month or below currently answers this question. Joist ($8–32/month) stops at estimates. Jobber ($39–199/month) has job costing but buries it under a full FSM suite that solo operators find overwhelming and overpriced. The focused "estimate + actuals + profit dashboard" niche at $15–25/month is entirely unoccupied.

**Launch path:** 2–3 week MVP → AppSumo LTD at $59 → $19/month MRR subscription → path to $500K ARR within 24 months.

### What Makes This Special

**Single-answer focus:** The product answers one question only — "Did this job make money?" — and resists all scope creep toward scheduling, dispatch, or payroll. This is a deliberate differentiator against every existing tool, which either stops short (Joist) or goes far beyond (Jobber, Housecall Pro).

**Receipt photo → line item:** Camera-based OCR fills cost entries from receipt photos in the field. No manual typing on a job site, no glovebox pile of receipts at month end.

**On-site time tracking:** A start/stop timer calculates labor cost automatically at the contractor's configured hourly rate. No separate time-tracking app. No weekly timecard re-entry.

**Plain language throughout:** No accounting terms ("COGs," "overhead allocation," "work orders"). Built for tradespeople who think in hours and materials, not ledger accounts.

**Priced at one hour of labor:** The $59 LTD is psychologically equivalent to 1–2 hours of a typical contractor's billable rate — eliminates price as a decision barrier.

## Project Classification

- **Project Type:** SaaS B2B/SMB — mobile-first web application with native-quality mobile UX
- **Domain:** Contractor tools / SMB financial visibility
- **Complexity:** Medium — mobile-first with OCR, financial calculations, PDF export, subscription billing, and optional accounting integration
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

1. **Time to first profit insight:** Contractor completes first job estimate-vs-actual comparison within 7 days of signup. Target: 70% of new users complete within 7 days.
2. **Cost capture rate:** 80%+ of a job's actual costs (materials + labor) entered into the system per active user — indicating the product has replaced Excel/memory, not supplemented it.
3. **Return usage frequency:** Active users return and log costs at least 2× per week. Target: 60% of paid users are weekly active.
4. **Aha moment achievement:** 90% of logged jobs have both an estimate and at least one actual cost entry, and the user views the comparison dashboard.
5. **Onboarding completion:** Median time from signup to first job entered (estimate + at least one cost): <10 minutes.

**Leading Indicators (predictive of retention):**
- Users who enter 3+ jobs in Week 1 have 2.4× higher 90-day retention
- Users who photograph at least one receipt in first session have 1.8× higher Week-2 return rate
- Users who view the comparison dashboard retain at 3× the rate of those who only enter estimates

### Business Success

| Metric | 12-Month Target | 24-Month Target |
|--------|----------------|-----------------|
| Paying users (MRR) | 500 | 2,500 |
| MRR | $9,500/month | $47,500/month ($570K ARR) |
| AppSumo LTD sales | 1,000–2,000 units | 2,000–3,000 units (capped) |
| Monthly churn | <5% | <4% |
| Net MRR growth | 15%+ month-over-month | 10%+ month-over-month |
| CAC (organic) | <$20 | <$30 |
| NPS (day 60) | >50 | >60 |
| QB sync upsell rate | — | 25% of paying users on $29/month tier |

**Go/No-Go Decision Points:**
- AppSumo application: Submit when 50 paying users reached and product stability confirmed
- Phase 2 development: Begin when AppSumo deal closes with >500 LTD purchases
- Price increase ($19 → $25): Test when MRR reaches $5,000/month

### Technical Success

- Receipt OCR extracts line items correctly on >85% of receipt photos
- Mobile session percentage: >70% of all sessions (reflects on-site use)
- Day-30 retention: >75% of paying users still active
- API response times: <500ms for all core user actions (dashboard loads, cost saves)
- Uptime: 99.5% monthly (acceptable for non-critical SMB tool)

### Measurable Outcomes

The MVP is validated when:
1. **50 paying users** sign up and use the product within the first 30 days of public launch (no paid advertising)
2. **80%+ of those users** log at least one complete job (estimate + actuals + viewed comparison)
3. **Qualitative signal:** 3+ unprompted Reddit or community posts from real contractors describing value received
4. **Retention signal:** 70%+ of paid users still active at day 30

## Product Scope

### MVP — Minimum Viable Product

**Three features. No more. Each required; none optional.**

1. **Job Estimate Creation** — materials line items with markup, labor hours × rate, travel/overhead, projected margin %, PDF export
2. **Actual Cost Tracking (Mid-Job)** — receipt photo OCR, manual cost entry fallback, start/stop labor timer, running actuals counter
3. **Per-Job Profit Dashboard** — side-by-side estimate vs. actual, color-coded overruns, job list with margin %, weekly/monthly summary

**MVP "Not In Scope" (Explicitly Deferred):**

| Feature | Why Deferred |
|---------|--------------|
| QuickBooks / Xero sync | Integration complexity; $29/month upsell validates Phase 2 |
| Trade-type benchmarks | Requires >1,000 jobs across users to be meaningful |
| Customer portal / e-signature | Joist already handles this |
| Scheduling and dispatch | FSM territory; permanently out of product scope |
| Multi-user / crew support | Targets multi-person companies; solo focus is the differentiator |
| Invoicing / payment processing | Joist handles this |
| GPS tracking | Solo operators don't need geofencing |
| AI-powered cost predictions | Phase 3; requires historical data |
| Payroll / 1099 tracking | Accounting territory; permanently out of scope |

**North Star constraint:** If a proposed feature doesn't directly help a solo contractor know whether a job made money, it doesn't belong in the product.

### Growth Features (Post-MVP)

**Phase 2 (Months 4–8) — The Intelligence Layer:**
- QuickBooks sync ($29/month tier): Job costs flow to QB automatically
- Trade-type benchmarking: "Your HVAC service calls average 44% margin. The top 25% average 52%."
- Job type profitability report: Auto-identifies contractor's most and least profitable job types
- CSV export: Job cost data to any accounting tool
- Material price tracking: Flag when material costs have increased significantly from prior jobs

### Vision (Future)

**Phase 3 (Months 9–18) — The Platform Layer:**
- Supplier integration: Connect to Ferguson, Home Depot Pro for automatic material cost imports
- Bid-to-win analysis: Correlate price with win rate to optimize markup strategy
- AI bid suggestions: "Based on your last 12 tile jobs, you tend to run 18% over on labor. Consider adding a 15% labor buffer."
- Multi-trade contractor support: Per-trade dashboards for contractors doing 2–3 trades
- Referral program: Trade community networks are tight; referral-based growth

**Long-Term Vision (Year 3+):** The product becomes the "financial co-pilot for the solo tradesperson" — not just job costing, but the tool that tells a one-van contractor whether their business is healthy, which customers are worth keeping, and what to charge next year. Exit scenario: acquisition by Joist, Intuit, or ServiceTitan.

---

## User Journeys

### Journey 1 — Marcus, the Solo Painter (Core Happy Path)

Marcus is 38, runs a one-man residential painting business, revenues ~$110K/year. He uses Joist for estimates and shoves material receipts in the truck visor. His accountant does the books at tax time by re-entering everything manually.

**Opening scene:** Marcus wins a bathroom renovation job and quotes $2,800 in Joist. It feels like a good job. He finishes it in 4 days.

**Rising action:** He hears about the app in r/handyman — "finally something that shows you if you made money." He signs up. The onboarding wizard prompts: "Create your first job." He types "Garcia Bathroom Reno" and enters his Joist estimate numbers: $1,200 materials (markup included), 24 labor hours at $65/hour. The dashboard shows projected margin: 42%.

**During the job (days 1–4):** Each time he buys materials at Home Depot, he opens the app and photographs the receipt. OCR extracts: "1× primer $28.50, 2× roller covers $14.99." He taps confirm. At start and end of each day he hits the timer button. Day 2 he runs over — extra prep work he didn't estimate. The actuals counter shows: "Materials: $1,340 (vs $1,200 estimated). Labor: 28 hrs so far."

**Climax:** Job done. He taps "Mark Complete." The comparison screen appears: "You quoted $2,800 and netted $780 (28% margin). Your materials ran 12% over ($140). Your labor ran 17% over (4 extra hours = $260)."

**Resolution:** Marcus now knows exactly where the money went. When he bids the next bathroom renovation, he adds a $300 contingency for prep and materials. Over the next 6 months, his average margin increases from 28% to 41%.

**Journey Requirements Revealed:** Job creation, estimate entry, receipt OCR, labor timer, comparison dashboard, job completion flow.

---

### Journey 2 — Marcus, the Solo Painter (Error Recovery / Edge Case)

Marcus photographs a crumpled receipt from a lumber yard. OCR extracts only the total ($87.40) and misidentifies the merchant. He sees the OCR result on screen, taps "Edit," corrects the merchant name, adds the line items manually (he still has the receipt). He saves. The app confirms the cost was added.

He also forgets to stop the timer at the end of a day. The next morning he opens the app — the timer is still running (12 hours). He taps "Edit time entry" and manually sets the duration to 7 hours. The labor cost is recalculated.

**Journey Requirements Revealed:** OCR error correction, manual cost entry fallback, timer override / manual time entry editing.

---

### Journey 3 — Diane, the Handywoman Scaling Up (Joist Power User)

Diane is 44, 3–4 jobs per week, has Joist Elite. She suspects her tile work is profitable but her drywall repairs barely break even. She has no data to confirm this hypothesis.

**Opening scene:** She signs up after seeing a comparison article: "Joist vs. Joist + Job Profitability Tracker." The article positions the app as the "missing layer" between Joist and QuickBooks.

**Rising action:** She enters her first job: a tile bathroom floor ($1,800 estimate). After the job, she compares. 68% margin — very good. She enters her next drywall repair job ($400). Post-job comparison: 31% margin — barely covers her overhead.

**Climax:** After 6 jobs (3 tile, 3 drywall), the weekly summary shows: "Tile jobs: average 64% margin. Drywall repairs: average 29% margin." She now has data for her hypothesis.

**Resolution:** Diane raises her drywall repair prices by 25% at the next bid. She accepts fewer drywall jobs and markets tile work more aggressively. Within 60 days her take-home increases by $800/month.

**Journey Requirements Revealed:** Job list with per-job margin %, weekly/monthly summary with trade breakdown visible, multiple jobs tracked across time.

---

### Journey 4 — Carlos, the Jobber Dropout (Skeptical Re-Adopter)

Carlos is 51, HVAC technician, canceled Jobber Connect ($99/month) after 14 months. "I was paying for a trucking company's software." He uses an Excel spreadsheet now.

**Opening scene:** A friend in his HVAC trade group shares the app. Carlos is skeptical. He signs up for the 14-day trial without entering a credit card.

**Rising action:** He enters one HVAC service call: 2.5 hours + $43 in parts. He photographs the parts receipt from the supply house. OCR gets it right on the first try. He marks the job complete. The comparison screen shows he made $312 (58% margin) on a $540 invoice.

**Climax:** He tries the weekly summary. His 4 service calls that week averaged 56% margin. His 2 installations averaged 31%. He's been charging the same hourly rate for both for years.

**Resolution:** Carlos becomes a paying subscriber the next day. He sets different labor rates for service calls vs. installations. He never touches his Excel spreadsheet again.

**Journey Requirements Revealed:** Trial / signup flow with no credit card barrier, quick first-job entry (single-screen), immediate comparison result, subscription upgrade flow.

---

### Journey 5 — Admin / Settings Configuration (Supporting Journey)

Before Marcus logs his first job, he goes to Settings and configures:
- His business name and logo (for PDF quotes)
- His default labor rate: $65/hour
- His overhead rate: 15% added to all job estimates
- His default markup on materials: 20%

These defaults pre-fill every new job estimate. He changes his labor rate once (from $65 to $72) after a slow month. All future jobs use the new rate; historical jobs retain the original rate used at time of entry.

**Journey Requirements Revealed:** Account settings (name, logo, labor rate, markup %, overhead %), rate change history preserved for historical jobs.

---

### Journey Requirements Summary

| Journey | Core Capabilities Revealed |
|---------|--------------------------|
| Marcus – Happy Path | Job creation, estimate entry, receipt OCR, labor timer, comparison dashboard |
| Marcus – Error Recovery | OCR correction, manual cost entry, timer override |
| Diane – Scaling Up | Job list with margin %, weekly/monthly summary, multi-job tracking |
| Carlos – Skeptical Adopter | Trial flow, quick entry, subscription upgrade |
| Admin / Settings | Account config, default rates, logo upload, rate history |

---

## Domain-Specific Requirements

This product operates at **medium complexity** in the contractor-tools / SMB-finance domain. No heavy regulated compliance (not HIPAA, not PCI-DSS for MVP since no payment processing), but several domain-specific constraints apply.

### Financial Data Integrity

- Actual costs, labor hours, and margin calculations must be accurate to two decimal places
- When a contractor's labor rate is changed in settings, historical job records must retain the labor rate that was active at the time of entry — rate changes must not retroactively alter completed job financials
- Margin calculations: `Margin % = (Customer Price - Total Cost) / Customer Price × 100`; displayed as percentage rounded to one decimal place
- Material markup: Stored as the contractor's cost; customer price = contractor cost × (1 + markup %) for each line item

### Mobile-First Field Use

- Core cost-capture flows (receipt photo, timer start/stop, manual cost entry) must be operable single-handed on a 6-inch phone screen
- OCR processing must complete within 5 seconds on a standard 4G connection
- The app must handle intermittent connectivity gracefully: cost entries staged locally and synced when connection restores (priority: cost capture must never fail silently on-site)
- No feature should require a keyboard for primary use — all job-site actions accessible via tap-based UI

### Receipt OCR Constraints

- OCR must extract: merchant name, date, total amount (required), plus individual line items (best-effort)
- If line-item extraction fails, the total is captured and the user is prompted to categorize (materials, travel, other)
- OCR results are always presented for user confirmation before saving — no auto-save without user review
- Fallback: manual entry must be always available with no extra taps after an OCR failure

### Subscription and Billing

- Subscription billing via Stripe (or equivalent): $19/month Starter, $29/month Pro
- LTD codes redeemable at signup for lifetime Starter access
- Trial: 14 days free, no credit card required
- Failed payments: 3-day grace period, then read-only mode (can view data, cannot add new jobs)

### Data Ownership and Privacy

- Contractors own their data; export available on request (CSV of all jobs and costs)
- Job data (customer names, job amounts, locations) is contractor-confidential — not shared between accounts, not used for benchmarking without explicit opt-in
- GDPR-aware: account deletion removes all PII within 30 days

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**1. Receipt Photo → Structured Cost Entry (Novel for this price point)**

Receipt OCR for expense capture exists in enterprise tools (Expensify, Concur) but has never been implemented in a focused job-costing tool at $19/month for solo tradespeople. The innovation is not the OCR technology itself — it is the specific workflow: photograph → auto-extract → one-tap confirm → auto-attach to job. This eliminates the primary friction point that causes contractors to abandon cost tracking entirely (manual typing on a job site).

**2. On-Site Labor Cost Calculation (Behavioral innovation)**

Existing tools separate time tracking (Toggl, Harvest) from job costing. The innovation is the closed loop: timer start/stop → automatic labor cost calculation at the contractor's configured rate → auto-attached to the job in progress. No export, no import, no re-entry. The labor cost appears on the profit dashboard without any additional steps.

**3. "Estimate → Actual" as Core UX Metaphor**

No existing tool at this price point uses the estimate-vs-actual comparison as the primary product metaphor. This is the core innovation: the product's main screen is a split view showing "what you planned" and "what happened." This UI/UX framing is both the product differentiator and the retention mechanism — once a contractor sees this view, it becomes the standard they expect.

### Market Context & Competitive Landscape

- **Joist ($8–32/month)**: 1M+ contractors; stops at estimates; no actuals, no comparison
- **Jobber ($39–199/month)**: Has job costing but locked behind Connect/Grow tiers; built for 3+ crews; solo operators cite "overkill"
- **Housecall Pro ($59–299/month)**: Enterprise home-services; designed for 2–10 person companies
- **QuickBooks Online ($38+/month)**: "Built for accountants, not field techs"; timecards don't auto-flow to job cost; requires manual re-entry
- **The gap**: No focused estimate + actuals + comparison tool exists at $25/month or below

### Validation Approach

- **OCR validation**: Test on 100 real contractor receipts (Home Depot, Lowe's, local supply houses) during development. Target: >85% correct total extraction, >70% correct line-item extraction.
- **UX validation**: 5 unmoderated usability sessions with real solo contractors (recruited from r/handyman or Thumbtack) before launch. Success: contractor completes first job in <10 minutes without help.
- **Pricing validation**: AppSumo launch at $59 LTD. If >500 units sell, pricing is validated and Phase 2 is funded.

### Risk Mitigation

| Risk | Likelihood | Mitigation |
|------|-----------|------------|
| OCR reliability below 85% | Medium | Manual entry fallback always available; OCR = enhancement not core |
| Joist adds job costing | Medium | First-mover + data moat; ship in 2–3 weeks; Joist historically slow to add new features |
| Habit formation failure | High | 5-min onboarding; first job = wow moment before any friction |
| Feature creep toward FSM | Medium | No-list discipline; North Star constraint enforced in every sprint review |
| AppSumo LTD revenue cannibilizes MRR | Low | Cap LTD at 2,000–3,000 units; move to MRR-only after 90-day launch window |

---

## SaaS-Specific Requirements

### Project-Type Overview

This is a **SaaS B2B/SMB** product targeting solo tradespeople. Each contractor is their own isolated tenant. There is no team collaboration feature (explicitly deferred). The product is consumed primarily on mobile with occasional desktop access for dashboard review.

### Technical Architecture Considerations

**Multi-Tenancy Model:**
- Each contractor account is a fully isolated tenant
- No data sharing between accounts in MVP
- Row-level tenant isolation (tenant_id on all data tables)
- Phase 2: opt-in benchmarking aggregates anonymized data across tenants

**Authentication:**
- Email + password authentication for MVP
- Magic link / passwordless as Phase 2 option (contractors dislike remembering passwords)
- JWT-based session tokens; 30-day session expiry with silent refresh
- No SSO or OAuth for MVP (contractor persona does not use Google Workspace or Okta)

**Subscription Management:**
- Stripe Billing for subscription lifecycle (trial, active, past-due, canceled, lifetime)
- Webhook handling for payment events
- Lifetime Deal (LTD) redemption via coupon codes at signup
- Three subscription states affect product access:
  - Trial: full access, no credit card, 14 days
  - Active: full access
  - Past-due: read-only access after 3-day grace period (data visible, no new jobs)
  - Lifetime: full Starter access, no recurring charge

**PDF Generation:**
- Server-side PDF generation for job estimates
- Contractor's business name, logo (optional), and contact info on header
- Clean, professional layout suitable for sending to residential homeowners
- Delivery: download link returned to client; no email sending in MVP

**Receipt OCR Pipeline:**
- Client-side: camera capture, image compression before upload
- Server-side: OCR processing via cloud provider (Google Vision or AWS Textract)
- Extracted data returned to client for user confirmation
- OCR processing is async with optimistic UI (show "Processing..." state)
- Fallback: if OCR fails or times out after 10s, present manual entry form

### Mobile-Specific Requirements

- Progressive Web App (PWA) for MVP — reduces app store dependency and launch timeline; wraps to native shell (Capacitor or similar) for Phase 2
- Offline support (priority features): timer start/stop, manual cost entry, job viewing — these sync when connectivity returns
- Camera access via standard browser APIs (getUserMedia) — no native camera integration required for MVP
- Touch targets: minimum 44×44pt for all interactive elements
- Font sizes: minimum 16px body text to prevent iOS auto-zoom on inputs

### Implementation Considerations

- Backend: Node.js/TypeScript or Python/FastAPI — optimize for rapid development
- Database: PostgreSQL with Prisma ORM — relational schema with tenant isolation
- Storage: S3-compatible object storage for receipt images and generated PDFs
- Frontend: React + mobile-first CSS framework (Tailwind) — single codebase, responsive
- Hosting: Vercel/Railway/Render for rapid deployment; no Kubernetes in MVP
- Payments: Stripe Billing + Stripe Checkout for subscription and LTD redemption
- OCR: Google Cloud Vision API (reliable, good receipt support) with AWS Textract as fallback

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue-first MVP — the goal is to get to 50 paying users within 30 days of public launch, with zero paid advertising. The MVP must be complete enough to deliver the core value promise ("know if this job made money") but no more.

**Resource Requirements:** 1 developer (full-stack) + 1 designer (part-time for onboarding flow only). 2–3 week build timeline. No DevOps specialist needed; use managed hosting (Vercel/Railway).

**MVP Philosophy:** The product can be explained in one sentence to a contractor on a job site: "Take a photo of your receipt, hit start when you work, and see your profit when done." If any feature cannot be explained in one sentence to a non-technical tradesperson, it is deferred.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Marcus – Happy Path (job create → track costs → view comparison)
- Marcus – Error Recovery (OCR correction, timer override)
- Admin / Settings Configuration (default rates, logo)

**Must-Have Capabilities:**
1. Account signup, email/password auth, 14-day trial, Stripe subscription
2. Create a job (name, customer, job type, date)
3. Add estimate: materials line items (qty × unit cost × markup), labor (hours × rate), travel, overhead
4. View projected margin on estimate
5. Export estimate as PDF (with contractor name/logo)
6. Add actual costs: receipt photo → OCR → line item confirm
7. Add actual costs: manual entry (description + amount + category)
8. Add actual labor: start/stop timer → auto-calculates cost at configured rate
9. Edit/delete any cost entry after the fact
10. Mark job complete
11. View job comparison: estimate vs. actual side-by-side, margin %, per-category variance
12. Job list: all jobs with quick-glance margin %, status, date
13. Weekly and monthly summary: total revenue, total cost, average margin
14. Settings: business name, logo, default labor rate, default material markup %, overhead rate

### Post-MVP Features

**Phase 2 (Post-MVP):**
- QuickBooks sync ($29/month tier)
- Trade-type benchmarking (requires >1,000 jobs in system)
- Job type profitability report
- CSV export of all job data
- Material price variance alerts
- Magic link / passwordless auth

**Phase 3 (Expansion):**
- Supplier catalog integration (Home Depot Pro, Ferguson)
- Bid-to-win analysis
- AI bid suggestions based on historical overruns
- Multi-trade dashboard
- Referral program

### Risk Mitigation Strategy

**Technical Risks:**
- OCR reliability: Manual fallback always present; ship OCR as enhancement not core. If Google Vision underperforms, swap to AWS Textract without user-visible changes.
- PDF generation: Use battle-tested libraries (puppeteer/react-pdf) over custom HTML rendering.
- Mobile camera: PWA camera API has >95% iOS/Android support; no native build needed for MVP.

**Market Risks:**
- Habit formation: Onboarding wizard targets first "aha moment" (comparison view) within 10 minutes. Activation email sequence if user hasn't logged a cost within 48 hours.
- Joist competitive response: First-mover advantage + data accumulation (historical job data creates switching cost after 10+ jobs). Ship before they notice the gap.

**Resource Risks:**
- If timeline slips: Cut PDF export from MVP (email estimate link instead). Cut OCR (manual entry only). Cut weekly/monthly summary. Keep: job create, estimate, cost tracking, comparison view. These four screens are the irreducible MVP.

---

## Functional Requirements

### Job Management

- FR1: Contractor can create a new job with name, customer name, job type/trade category, and scheduled date
- FR2: Contractor can view a list of all jobs sorted by date (most recent first) with quick-glance status and margin percentage
- FR3: Contractor can mark a job as "in progress" or "complete"
- FR4: Contractor can archive or delete a job
- FR5: Contractor can search and filter their job list by date range, job type, or status

### Estimate Creation

- FR6: Contractor can add materials line items to a job estimate with description, quantity, unit cost, and markup percentage
- FR7: The system automatically calculates total customer price per materials line item (unit cost × quantity × (1 + markup))
- FR8: Contractor can add labor to an estimate as hours × configured hourly rate
- FR9: Contractor can add other cost categories to an estimate: travel, overhead, subcontractor costs
- FR10: The system displays projected margin percentage and total estimated profit on the estimate view
- FR11: Contractor can export a job estimate as a downloadable PDF
- FR12: The exported PDF includes the contractor's business name, logo (if configured), and job details

### Actual Cost Tracking — Materials

- FR13: Contractor can add an actual cost to a job by photographing a receipt with their device camera
- FR14: The system extracts merchant name, date, total amount, and individual line items from the receipt photo via OCR
- FR15: Contractor can review and edit all OCR-extracted fields before confirming and saving
- FR16: Contractor can add an actual cost manually with description, amount, and category (materials, travel, subcontractor, other)
- FR17: Contractor can edit or delete any previously saved actual cost entry
- FR18: The system displays a running "actuals so far" total on any in-progress job

### Actual Cost Tracking — Labor

- FR19: Contractor can start a labor timer on an in-progress job with a single tap
- FR20: The system tracks elapsed time and continues tracking in the background while the app is not in focus
- FR21: Contractor can stop the labor timer, which creates a time entry with duration and auto-calculated labor cost (duration × configured rate)
- FR22: Contractor can manually edit the duration of any time entry after it is saved
- FR23: Contractor can add a manual labor time entry (date, duration, optional note) without using the timer
- FR24: The system calculates labor cost for each time entry using the labor rate active at the time of entry

### Profit Dashboard

- FR25: Contractor can view a per-job profit dashboard showing estimate vs. actual side-by-side for materials, labor, other costs, total cost, revenue, and margin percentage
- FR26: The dashboard highlights which cost category exceeded the estimate and by how much (dollar and percentage variance)
- FR27: The dashboard color-codes cost categories: green (on budget or under), yellow (5–15% over estimate), red (>15% over estimate)
- FR28: Contractor can view a weekly summary of all jobs: total revenue, total actual cost, average margin %, number of jobs completed
- FR29: Contractor can view a monthly summary with the same metrics as the weekly summary
- FR30: Contractor can view a job-type breakdown showing average margin by trade/job type (requires at least 3 jobs of a given type)

### Account & Settings

- FR31: Contractor can configure their default labor rate (dollars per hour), which pre-fills all new job estimates
- FR32: Contractor can configure their default material markup percentage, which pre-fills new estimate line items
- FR33: Contractor can configure their overhead rate (percentage added to all estimates)
- FR34: Contractor can upload their business name and logo, which appears on exported PDFs
- FR35: When a contractor changes their labor rate, all future jobs use the new rate; historical jobs retain the rate active at time of entry

### Authentication & Account

- FR36: Contractor can sign up with email and password and receive a confirmation email
- FR37: New accounts receive a 14-day free trial with full feature access and no credit card required
- FR38: Contractor can subscribe to the $19/month Starter plan via Stripe Checkout
- FR39: Contractor can redeem a Lifetime Deal code at signup to activate permanent Starter access
- FR40: Contractor can reset their password via email
- FR41: Accounts past due on payment enter read-only mode (data visible; creating/editing jobs blocked) after a 3-day grace period
- FR42: Contractor can export all their job and cost data as CSV from account settings
- FR43: Contractor can request account deletion, which removes all PII within 30 days

---

## Non-Functional Requirements

### Performance

- Core UI actions (dashboard load, job list load, cost save confirmation) must complete in <500ms on a stable 4G connection
- Receipt OCR processing (image upload → extracted fields returned to client) must complete in <5 seconds for 95th percentile requests
- PDF generation must complete in <3 seconds for a standard job estimate
- The app must remain responsive during OCR processing — user must not be blocked from other actions while OCR runs

### Security

- All data transmitted over HTTPS/TLS 1.2+
- Passwords hashed with bcrypt (cost factor ≥12) or equivalent
- Receipt images and generated PDFs stored with per-object signed URLs; no public file access
- Each tenant's data is strictly isolated: all API queries scoped by authenticated tenant_id; no cross-tenant data leakage possible
- JWT tokens expire after 30 days; refresh tokens rotated on each use
- Stripe handles all payment card data; no PCI-DSS scope for the application itself

### Reliability

- 99.5% monthly uptime for core features (estimate creation, cost entry, dashboard)
- OCR service failure must not block cost entry — fallback to manual entry must trigger automatically within 10 seconds if OCR API is unavailable
- Offline support for critical on-site actions: timer start/stop and manual cost entry must work without internet connection and sync when connectivity restores
- Data loss on cost save is unacceptable — optimistic UI for cost saves with retry logic; user is notified if a save ultimately fails

### Scalability

- MVP architecture must support 0–1,000 concurrent users without infrastructure changes
- Database schema designed for horizontal sharding by tenant if needed at 10,000+ tenants (future)
- OCR processing via managed cloud API — scales automatically; no self-hosted model needed
- File storage via S3-compatible object store — scales independently of application servers

### Accessibility

- WCAG 2.1 Level A compliance for core flows (job creation, cost entry, dashboard)
- All tap targets meet minimum 44×44pt size
- Color is not the sole indicator for any state (color-coded margin indicators include text labels)
- Font sizes at minimum 16px for body text to prevent mobile browser auto-zoom

---

*PRD Complete. This document defines the capability contract for all downstream work: UX design, architecture, epics, and development. Any feature not listed in Functional Requirements does not exist in the product unless explicitly added via PRD amendment.*
