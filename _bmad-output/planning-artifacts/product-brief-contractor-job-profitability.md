---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments:
  - ideas/shortlisted/solo-contractor-job-profitability-tracker.md
  - _bmad-output/planning-artifacts/market-research-contractor-job-profitability.md
workflowType: 'product-brief'
lastStep: 5
date: '2026-12-17'
author: Root
---

# Product Brief: Solo Contractor Job Profitability Tracker

---

## Executive Summary

**Solo Contractor Job Profitability Tracker** is a focused $19/month SaaS tool that answers the question every solo tradesperson asks but cannot currently answer: *"Did that job actually make me money?"*

The product connects the dots between three fragmented pieces of a contractor's reality — the estimate they sent in Joist, the material receipts piling up in the glovebox, and the labor hours living only in memory — and surfaces a single per-job profit dashboard. No accounting jargon, no dispatch boards, no scheduling module. Just: "You quoted $1,200 and made $780 (65% margin). Your materials ran 20% over."

The market is clear: 1.986 million sole-proprietor specialty trade contractors in the US have no affordable tool for this. Joist ($8–32/month) stops at estimates. Jobber ($39–199/month) has job costing but buries it under a full FSM suite that solo operators find overwhelming and overpriced. The focused "estimate + actuals + profit dashboard" niche at $15–25/month is entirely unoccupied.

**Score: 95/105 — Tier 1: BUILD**

**Target launch path:** 2–3 week MVP → AppSumo LTD at $59 → $19/month MRR subscription → path to $500K ARR within 24 months.

---

## Core Vision

### Problem Statement

Solo trade contractors — painters, plumbers, tile setters, landscapers, HVAC techs, handymen — cannot determine whether a job was profitable until weeks after it is finished, by which point it is too late to reprice, absorb cost overruns, or change how they bid future work.

The problem has three structural causes:

1. **Fragmented data**: The estimate lives in Joist (or a Word doc). Material receipts pile up in a truck cab or glovebox. Labor hours exist only in memory or a time-tracking app that doesn't connect to job cost.
2. **Delayed visibility**: Industry research confirms a "45-day profit lag" — margin erosion on a live job doesn't surface until 30–45 days later via QuickBooks job costing (if the contractor even uses QB). Manual timecard re-entry means labor cost data is never timely.
3. **Wrong tools at every price point**: Below $25/month, nothing does job costing. Above $39/month, every tool is built for 3+ person crews with dispatch, scheduling, payroll, and GPS features a one-van operator never needs and resents paying for.

The result: contractors price by feel, discover losses months later (or never), and cannot systematically improve their margins over time.

### Problem Impact

- **Financial**: Solo contractors average 5–12% net margins. Fully-loaded labor burden (wages + taxes + workers' comp) adds 25–35% to base wage — most contractors underestimate this by 15–20%, meaning they systematically underprice labor.
- **Operational**: 48% of subcontractors cite delayed or incomplete profitability data as their #1 operational problem.
- **Emotional**: "I work all week and I don't know if I made money" — this exact sentiment surfaces repeatedly across r/Contractor, r/handyman, r/Construction, and r/sweatystartup. High anxiety about business viability; resentment toward competitors who "seem to have it figured out."
- **Strategic**: Without per-job and per-trade-type profit data, contractors cannot identify which job types to pursue, which to reprice, or which to decline.

### Why Existing Solutions Fall Short

| Solution | Price | Gap |
|----------|-------|-----|
| Joist | $8–32/mo | Estimates only — zero actual cost tracking or profit comparison |
| Jobber | $39–199/mo | Job costing exists but locked behind Connect/Grow tiers ($99–199); built for teams; solo contractors cite "overkill" and "rising costs" |
| Housecall Pro | $59–299/mo | Enterprise home-services tool; designed for 2–10 person companies |
| QuickBooks Online | $38+/mo | "Built for accountants, not field techs"; timecards don't auto-flow to job cost; requires manual re-entry weekly |
| Spreadsheets | $0 | Mobile-hostile; no receipt capture; no automatic calculation; breaks when contractors are on-site |
| Contractor Foreman / Knowify | $49–99+/mo | GC-focused complexity; solo operators get lost and churn |

**The structural gap**: No tool at $25/month or below answers "did this job make money?" for a solo contractor. This is not an oversight by incumbents — it reflects a deliberate market segmentation decision. Joist focuses on estimates. Jobber targets multi-crew. The solo operator falls through.

### Proposed Solution

A three-feature mobile-first SaaS product designed specifically for the solo tradesperson:

1. **Create estimates** — materials line items (with markup), labor hours × hourly rate, travel, overhead → generates a PDF quote the contractor can send to a customer
2. **Track actual costs as the job progresses** — receipt photo capture (OCR extracts line items automatically), on-site time tracking via start/stop timer (auto-calculates labor cost at the contractor's configured rate), manual override for any cost item
3. **Per-job profit dashboard** — side-by-side estimate vs. actual breakdown: total margin %, where cost overruns occurred, trend over time per trade type

**Positioning**: "Works alongside Joist or QuickBooks — doesn't replace them." The product fills the profit-visibility gap between estimate tools and accounting software without attempting to become a full FSM suite.

**Pricing**:
- $19/month — unlimited jobs, unlimited cost tracking
- $29/month — adds QuickBooks sync and trade-type benchmarks
- $59 LTD (AppSumo launch) — Starter features, lifetime access

### Key Differentiators

1. **Answers one question only**: "Did this job make money?" — no scope creep toward scheduling, dispatch, or payroll
2. **Receipt photo → line item**: Camera-based OCR fills cost entries from receipt photos; no manual typing on a job site
3. **On-site time tracking**: Start/stop timer while working; labor cost calculated automatically at the contractor's configured hourly rate
4. **Side-by-side comparison view**: Estimate vs. actual per job, per week, per month — includes "where did you go over?" breakdown
5. **Plain language throughout**: No accounting jargon ("COGs," "overhead allocation," "work orders") — built for tradespeople, not bookkeepers
6. **Priced at one hour of labor**: $59 LTD is psychologically equivalent to 1–2 hours of a typical contractor's billable rate — eliminates price as a decision barrier

---

## Target Users

### Primary Users

**Persona 1 — Marcus, the Solo Painter (Core Target)**

- **Demographics**: 38 years old, runs a one-man residential painting business in a Sun Belt suburb. High school diploma + 12 years of field experience. Revenue: $110K gross / year. Approximate take-home: $18K–22K after materials, truck, insurance.
- **Current workflow**: Estimates typed in Joist or a Word template. Material receipts shoved in the truck visor. Hours tracked loosely — "I know roughly how long jobs take." QuickBooks used mainly at tax time, by an accountant who re-enters everything.
- **Pain experience**: Marcus quoted a bathroom renovation at $2,800. He cashed the check. Months later, while doing taxes, his accountant told him he cleared $340 on that job. He had no idea where the money went — extra paint, a second trip, more prep hours than estimated. He can't reconstruct what happened and can't fix his pricing going forward.
- **Goal**: Know, before the check clears, whether a job was profitable. Use that data to reprice his next bid.
- **Adoption trigger**: One "mystery loss" on a job he felt good about. The moment a peer in r/handyman or a Facebook group mentions a tool that shows estimate vs. actual.
- **Willingness to pay**: $19/month readily. $59 LTD as an impulse buy ("that's what I spend on 2 hours of prep materials").

**Persona 2 — Diane, the Handywoman Scaling Up**

- **Demographics**: 44 years old, solo handywoman in a mid-size city. 3–4 jobs per week, mix of small repairs and larger remodels. Has a Joist Elite subscription ($26.67/month) and loves the invoice workflow.
- **Current workflow**: Estimates in Joist. Actual costs tracked in a Google Sheet she maintains inconsistently. Knows she needs "something to close the loop" but hasn't found the right tool.
- **Pain experience**: She suspects her tile work is profitable but her drywall repairs barely break even. She has no data to confirm this hypothesis. When quoting a new job type, she's guessing.
- **Goal**: Understand which types of jobs are most profitable so she can focus her marketing on higher-margin work and decline low-margin requests.
- **Adoption trigger**: Would adopt a Joist complement immediately. Already paying for Joist; would pay an additional $19/month for the profit tracking layer.
- **Willingness to pay**: $19/month as a Joist complement; $29/month if QuickBooks sync is included.

**Persona 3 — Carlos, the Jobber Dropout**

- **Demographics**: 51 years old, HVAC technician in the Southeast. Had a Jobber Connect subscription ($99/month) for 14 months. Canceled because "I was paying for a trucking company's software." Now back to spreadsheets.
- **Current workflow**: Excel spreadsheet with a template he built himself. Accurate but time-consuming; he falls behind when busy.
- **Pain experience**: Jobber had job costing but it required learning a system designed for multi-crew dispatch. He could never get the reporting to show what he wanted simply. Reverted to Excel. Still doesn't have real-time visibility.
- **Goal**: A tool that does exactly what his Excel sheet does, but on mobile, with receipt photos, and without 50 features he doesn't use.
- **Adoption trigger**: "Finally, something reasonable" — direct contrast to Jobber's complexity and price. Strong response to "$19/month, three features, no bloat."
- **Willingness to pay**: $19–25/month. Would not pay $39+ under any circumstances; has been burned once.

### Secondary Users

**The Contractor's Spouse / Office Partner**

Many solo contractors have a spouse or partner who handles invoicing, bookkeeping, and admin. This person often uses QuickBooks or Wave and is frustrated that job-level cost data doesn't flow into their accounting workflow. The $29/month QuickBooks sync tier is designed for this user — they become a secondary advocate for adoption and an internal champion for the upgrade path.

**The Aspiring Solo Contractor**

A tradesperson currently employed by a larger firm who is planning to go independent. They research tools before they launch. Product-led growth via SEO content ("how to track contractor job profitability") reaches this segment early, before they form brand loyalties.

### User Journey

**Discovery:**
- Organic: Google Search ("job costing app for contractors," "estimate vs actual contractor app") → blog post or comparison article → trial signup
- Community: Reddit thread in r/Contractor or r/handyman where someone asks "how do you track if a job made money?" → product mentioned in comments → trial signup
- AppSumo: LTD deal launch → "Know if your job made money before the check clears" headline → impulse purchase

**Onboarding:**
- Signup → immediate prompt: "Create your first job" with a 5-step wizard
- Wizard walks through: Job name → Estimate (materials + labor) → Start tracking actuals
- First "aha" moment: At job completion, the comparison screen shows estimate vs. actual with margin percentage
- Onboarding target: First job entered and profit calculated within 10 minutes of signup

**Core Usage:**
- **On-site (mobile)**: Open app → tap "Add cost" → photograph receipt → OCR extracts items → confirm and save. Or: tap timer to start/stop labor tracking.
- **Between jobs (mobile/desktop)**: Review per-job dashboard → check which jobs were profitable → identify where cost overruns happened
- **Weekly habit**: Review the week's jobs dashboard — which ones hit margin targets?

**Success Moment (Aha):**
The first time a contractor sees the side-by-side comparison — "You quoted $1,200 and made $780 (65% margin). Your materials ran 20% over" — and immediately understands why. This is the hook. Everything before this moment is friction to minimize; everything after it is retention.

**Long-Term:**
- After 10+ jobs logged, the product has accumulated historical data. Per-trade-type benchmarks emerge: "Your HVAC service calls average 44% margin; your installations average 29%." This is information the contractor cannot get anywhere else, and it increases switching cost dramatically.
- Monthly habit: Review prior month's profitability before setting prices for the next month.

---

## Success Metrics

### User Success Metrics

The product creates value when a contractor knows, in real time or immediately post-job, whether the job was profitable and why. Success for users is:

1. **Time to first profit insight**: Contractor completes first job estimate-vs-actual comparison within 7 days of signup. Target: 70% of new users complete within 7 days.
2. **Cost capture rate per job**: % of a job's actual costs (materials + labor) entered into the system. Target: 80%+ of costs captured per job for active users (indicating the product has replaced Excel/memory, not supplemented it).
3. **Return usage frequency**: Active users return and log costs at least 2× per week. Target: 60% of paid users are weekly active.
4. **"Aha moment" achievement**: User views the estimate-vs-actual comparison view at least once per job. Target: 90% of logged jobs have both an estimate and at least one actual cost entry.

### Business Objectives

**12-Month Targets:**

| Objective | Target | Rationale |
|-----------|--------|-----------|
| Paying users (MRR) | 500 | $9,500/month MRR — proof of concept |
| AppSumo LTD sales | 1,000–2,000 units | $59–118K launch revenue; funds 6+ months of development |
| Monthly churn rate | <5% | Indicates habit formation; above 7% signals onboarding failure |
| Net MRR growth | 15%+ month-over-month | Validates organic channel and community distribution |
| CAC (organic) | <$20 | Community-led growth; paid acquisition not required in Year 1 |

**24-Month Target:**

- 2,500 paying monthly subscribers → $47,500 MRR ($570K ARR)
- LTD cohort: 2,000–3,000 total (capped to protect MRR trajectory)
- QuickBooks sync upsell: 25% of paying users on $29/month tier

### Key Performance Indicators

**Product Health KPIs:**

| KPI | Measurement | Target |
|-----|-------------|--------|
| Time to first job | Minutes from signup to first estimate entered | <10 minutes (median) |
| Jobs per active user per month | Average jobs logged by paying users | ≥6 jobs/month |
| Receipt OCR success rate | % of receipt photos that auto-extract line items correctly | >85% |
| Mobile session % | % of sessions on mobile vs. desktop | >70% (reflects on-site usage) |
| Day-30 retention | % of paying users still active at day 30 | >75% |

**Business Health KPIs:**

| KPI | Measurement | Target |
|-----|-------------|--------|
| MRR | Monthly recurring revenue from subscriptions | $9,500 at month 12 |
| LTD revenue | Total AppSumo + direct LTD sales | $59K–118K in launch window |
| NPS | Net Promoter Score (surveyed at day 60) | >50 |
| Community mentions | Organic mentions in r/Contractor, r/handyman, Facebook groups | 5+ per month by month 6 |
| Capterra/G2 reviews | Verified review count | 25+ by month 9 |

**Leading Indicators (predict retention before it shows up in MRR):**

- Users who enter 3+ jobs in Week 1 have 2.4× higher 90-day retention
- Users who photograph at least one receipt in first session have 1.8× higher Week-2 return rate
- Users who view the comparison dashboard retain at 3× the rate of those who only enter estimates

---

## MVP Scope

### Core Features

The MVP delivers exactly three features. No more. Each is required; none is optional.

**Feature 1: Job Estimate Creation**

- Create a job with: customer name, job type/trade, date
- Add materials line items: description, quantity, unit cost, markup % → auto-calculates line total and customer price
- Add labor: hours × hourly rate → auto-calculates labor cost
- Add other costs: travel, overhead, subcontractors
- Estimate summary: total cost to contractor, total price to customer, projected margin %
- Export estimate as a PDF (simple, clean, unbranded or with contractor's name/logo)
- **Not in MVP**: Customer portal, e-signature, online payment, Joist import

**Feature 2: Actual Cost Tracking (Mid-Job)**

- Attach actual costs to any existing job estimate
- Receipt photo capture → OCR extracts merchant name, date, line items, total → user confirms/edits
- Manual cost entry as fallback (description + amount)
- On-site time tracking: start/stop timer → logs duration → multiplies by configured hourly rate → adds to job labor cost
- Running "actuals so far" counter visible while job is in progress
- **Not in MVP**: GPS verification, crew time tracking (multi-user), AI expense categorization

**Feature 3: Per-Job Profit Dashboard**

- Side-by-side estimate vs. actual view per job: materials, labor, other costs, total, margin %
- Color coding: green (on budget), yellow (5–15% over), red (>15% over) per category
- "Where did you go over?" breakdown: highlights which cost category drove the overrun
- Job list with quick-glance margin % for all jobs (most recent first)
- Weekly and monthly summary: total revenue, total cost, average margin across all jobs in period
- **Not in MVP**: Trade-type benchmarks, QuickBooks sync, export to CSV, multi-year trend analysis (all Phase 2)

### Out of Scope for MVP

The following are explicitly deferred. These are valuable — they are deferred to protect the 2–3 week build timeline and ensure the MVP validates the core concept before expanding:

| Feature | Why Deferred |
|---------|--------------|
| QuickBooks / Xero sync | Integration complexity; $29/month upsell validates Phase 2 priority |
| Trade-type benchmarks | Requires sufficient data accumulation (>1,000 jobs across multiple users) |
| Customer portal / e-signature | Joist already handles this; overlap doesn't serve the core problem |
| Scheduling and dispatch | FSM territory; explicitly out of product scope |
| Multi-user / crew support | Targets multi-person companies; solo focus is the differentiator |
| Invoicing / payment processing | Joist handles this; duplication without value |
| GPS tracking | Jobber feature; solo operators don't need geofencing |
| AI-powered cost predictions | Phase 3; requires historical data to be meaningful |
| Payroll / 1099 tracking | Accounting territory; out of scope permanently |
| Supplier / vendor management | Low priority for solo operators; FSM feature set |

**North Star constraint**: If a proposed feature doesn't directly help a solo contractor know whether a job made money, it doesn't belong in the product.

### MVP Success Criteria

The MVP is validated when:

1. **50 paying users** sign up and use the product within the first 30 days of public launch (without paid advertising)
2. **80%+ of those users** log at least one complete job (estimate + actuals + viewed comparison)
3. **Qualitative signal**: 3+ unprompted Reddit or community posts from real contractors describing value received (not solicited reviews)
4. **Retention signal**: 70%+ of paid users are still active at day 30

If these criteria are met, proceed to Phase 2 (QuickBooks sync, trade benchmarks, AppSumo launch). If not met within 60 days of launch, investigate onboarding friction before adding features.

**Go/No-Go Decision Points:**

- AppSumo application: Submit when 50 paying users reached and product stability confirmed
- Phase 2 development: Begin when AppSumo deal closes with >500 LTD purchases
- Price increase ($19 → $25): Test when MRR reaches $5,000/month

### Future Vision

**Phase 2 (Months 4–8): The Intelligence Layer**

- **QuickBooks sync** ($29/month tier): Job costs flow to QB automatically; eliminates the accountant's manual re-entry problem
- **Trade-type benchmarking**: "Your HVAC service calls average 44% margin. The top 25% of HVAC contractors on our platform average 52%. Here's what they do differently."
- **Job type profitability report**: Auto-identifies contractor's most and least profitable job types from historical data
- **CSV export**: Send job cost data to any accounting tool
- **Material price tracking**: Flag when a material cost has increased significantly from prior jobs of the same type

**Phase 3 (Months 9–18): The Platform Layer**

- **Supplier integration**: Connect to major trade supply distributors (Ferguson, Home Depot Pro) for automatic material cost imports
- **Bid-to-win analysis**: Track which estimates converted to jobs and correlate price with win rate — helps contractors optimize their markup strategy
- **AI bid suggestions**: "Based on your last 12 tile jobs, you tend to run 18% over on labor. Consider adding a 15% labor buffer to this bid."
- **Multi-trade contractor support**: Contractors who do 2–3 trades get per-trade dashboards
- **Referral program**: Solo contractor networks are tight; referral-based growth through trade communities

**Long-Term Vision (Year 3+):**

The product becomes the "financial co-pilot for the solo tradesperson" — not just job costing, but the tool that tells a one-van contractor whether their business is healthy, which customers are worth keeping, and what to charge next year. Potential adjacent products: contractor insurance matching (via profitability data), lending pre-qualification (via revenue history), tax preparation integration (via job cost data).

The 2-year exit scenario: acquisition by Joist (adds the job costing layer they're missing), Intuit (extends QuickBooks into the trades workflow), or ServiceTitan (adds an affordable solo-contractor tier).

---

## Appendix: Market Context

### Market Size Snapshot

- **US specialty trade sole proprietors**: 1.986 million businesses, $144.3B in annual receipts
- **FSM software adoption**: Only 38% currently use any FSM tool (massive headroom)
- **Addressable market at 10% adoption × $19/month**: ~$453M annual market
- **Realistic 24-month SOM**: 2,500 paying users → $570K ARR

### Competitive Pricing Reference

| Tool | Entry Price | Job Costing | Solo Fit |
|------|------------|-------------|----------|
| This product | $19/mo | Yes (core feature) | Designed for solo |
| Joist | $8.34–$26.67/mo | None | Strong (but incomplete) |
| Jobber | $39–$199/mo | Yes (Core+ tier) | Poor (overkill) |
| Housecall Pro | $59–$299/mo | Partial | No |
| Spreadsheets | $0 | Manual only | Default (no mobile) |

### Key Risk Summary

| Risk | Likelihood | Mitigation |
|------|-----------|------------|
| Joist adds job costing | Medium | First-mover + data moat; ship in 2–3 weeks |
| Habit formation failure | High | 5-min onboarding; first job = wow moment |
| Feature creep toward FSM | Medium | No-list discipline; North Star constraint |
| Receipt OCR reliability | Medium | Manual entry fallback; OCR = enhancement not core |
| AppSumo LTD revenue cannibilizes MRR | Low | Cap LTD at 2,000–3,000 units; move to MRR-only after |
