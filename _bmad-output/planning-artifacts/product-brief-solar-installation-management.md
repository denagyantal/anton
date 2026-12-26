---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments:
  - ideas/shortlisted/solar-installation-company-management.md
  - _bmad-output/planning-artifacts/market-research-solar-installation-management.md
workflowType: product-brief
lastStep: 5
project_name: solar-installation-management
user_name: Root
date: 2026-12-26
---

# Product Brief: Solar Installation Company Management (SolarDesk)

<!-- Autonomously generated from shortlisted idea + market research context -->

---

## Executive Summary

**SolarDesk** is a post-contract solar installation management platform built for small residential solar shops with 1–10 crew. It owns the phase every competing tool ignores: the 100+ days between contract signing and Permission to Operate (PTO).

Small solar installers today run a fragile 4-tool stack — Aurora Solar (design), Google Sheets (project tracking), QuickBooks (invoicing), and phone/text (crew scheduling). This coordination overhead costs 3–4 hours per installation, with zero visibility into permit status, utility queue position, or crew availability. No affordable solar-specific tool solves this.

SolarDesk plugs directly into the gap: "Aurora handles design. SolarDesk handles everything after." It tracks each job through permit submission, AHJ review, crew scheduling, roof installation, final inspection, utility interconnection, and PTO — all in one mobile-first tool designed for a 30-minute onboarding. It enters at $99 LTD (1–3 crew) on AppSumo, targeting the 8,000+ small residential installers who can't justify Aurora's $159/user/mo or Scoop Solar's $2,000+ setup fees.

The 2026 residential solar market contraction (down 18–21%) is a tailwind: surviving small shops need to squeeze efficiency from every job. SolarDesk's ROI story — recover 3–4 hours per install at $50/hr = $150–$200 saved per job — pays back a $99 LTD investment in a single installation.

---

## Core Vision

### Problem Statement

Small residential solar installers (1–10 crew) have no affordable, solar-specific tool to manage the post-contract phase of a job. A residential solar installation spans approximately 100–112 days from contract signing to Permission to Operate (PTO), with the crew physically on the roof for only ~2 of those days. The remaining 100+ days are entirely administrative: permit preparation, AHJ checklist completion, utility interconnection queuing, inspection scheduling, and crew coordination.

No affordable tool covers this phase end-to-end. The result is a 4-tool sprawl (design app + spreadsheet + QuickBooks + text messages) that costs each installer 3–4 hours of coordination overhead per job.

### Problem Impact

**Operational impact:** 3–4 hours wasted per installation in coordination overhead, multiplied across 5–30 jobs/month for a typical small shop. For a 15-job/month shop, that's 45–60 hours/month in avoidable admin.

**Cash flow impact:** Jobs stall invisibly in the permit or interconnection queue. Owners have no visibility into which jobs are delayed and why — final invoicing (and revenue collection) is blocked until PTO is received. The 100-day contract-to-PTO window creates significant working capital pressure.

**Quality and compliance impact:** AHJ permit requirements vary by county. Without a structured checklist, permit rejections (requiring resubmission and adding 2–4 weeks to job timelines) are common. Grid operators report 90%+ of interconnection applications in 2026 contain errors requiring revision — a problem a structured tracker directly prevents.

**Competitive survival impact:** The 2026 market contraction eliminated the weakest operators. Surviving shops must run leaner. Those still using Google Sheets for job tracking are operationally vulnerable as job volumes grow.

### Why Existing Solutions Fall Short

| Tool | Gap |
|------|-----|
| **Aurora Solar** ($135–259/user/mo) | "Drops you at contract signing." No crew scheduling, permit tracking, or interconnection tracking. Contract Manager is Enterprise-only. Per-seat pricing scales badly for multi-crew shops. |
| **OpenSolar** (free, API add-ons paid) | Zero post-contract field execution layer. No crew scheduling, dispatch, mobile job capture, or closeout. April 2026 pricing shift eroding free-forever value proposition. |
| **Jobber** ($49–299/mo) | Built for high-frequency residential service calls, not 100-day solar installs. No permit tracking, no interconnection tracking, no PV design, no solar-specific milestone workflows. |
| **Scoop Solar** ($119–450+/mo + $2K–50K setup) | Covers the gap, but priced for enterprise. Prohibitive setup complexity for a 1–5 crew shop. No published pricing is a friction point for price-sensitive buyers. |
| **Projul** ($2,388–14,388/yr flat) | Construction PM built by contractors, closest featurewise — but annual commitment at $4,788+ is out of reach for shops doing 5–10 installs/month. |
| **Ontrakt** ($49–149/mo) | Closest affordable alternative, but construction-generic positioning, no dedicated solar AHJ database, no utility interconnection tracker, no solar-specific milestone workflows. |

**The gap in one sentence:** No solar-specific post-contract PM tool exists in the $39–99/mo range that covers permit checklists, crew scheduling, utility interconnection, and mobile photo documentation.

### Proposed Solution

SolarDesk is a **solar-specific post-contract job management platform** that covers the entire contract-to-PTO lifecycle for small residential solar shops:

1. **Contract-to-PTO pipeline** — Visual job board with solar-specific stages: Contract Signed → Permit Preparation → Permit Submitted → Permit Approved → Crew Scheduled → Install Day → Final Inspection → Interconnection Application → PTO Received
2. **AHJ permit checklist database** — Pre-loaded checklists for top 50 US markets, with community-contributed updates. Each checklist maps exactly what's required by each Authority Having Jurisdiction (AHJ), eliminating the per-job research burden.
3. **Crew scheduling calendar** — Drag-drop crew assignment calendar triggered at the "Permit Approved" stage. Crew availability, job location, and estimated install time visible in one view.
4. **Utility interconnection tracker** — The only affordable tool that tracks interconnection application submission, queue position, deficiency notices, and expected approval date. Directly addresses the 90%+ application error rate.
5. **Mobile install photo checklist** — Before/after documentation plus per-panel installation photo capture from mobile. Offline-capable for rooftop environments with poor cell signal.
6. **Aurora/OpenSolar import** — Migration hook that eliminates the switching barrier for the most common buyer profile (Aurora + Google Sheets user).
7. **Invoice generation from completed job** — Auto-generate final invoice from completed milestone data, closing the loop from contract to payment.

Positioning: **"Aurora handles design. SolarDesk handles everything after."** Complementary to Aurora and OpenSolar, not competitive — buyers keep their current design tool and add the post-contract layer.

### Key Differentiators

1. **Solar-specific AHJ database** — No affordable competitor has this. Pre-loaded permit checklists for 50+ US counties, community-contributed updates. Becomes a data moat that grows with the user base.

2. **Utility interconnection tracker** — Literally unique in the affordable tier. The 100-day contract-to-PTO window makes interconnection visibility the highest-value cash-flow feature for small shops.

3. **LTD pricing at $99 (1–3 crew)** — No existing solar-specific PM tool has launched on AppSumo. First-mover advantage in an untapped LTD channel for this vertical.

4. **Complementary positioning** — "Aurora + SolarDesk" is not a displacement story; it's an addition story. Lowers switching cost and broadens the addressable buyer pool to all Aurora/OpenSolar users.

5. **30-minute onboarding** — Designed for owner-operators who won't invest 2 weeks of setup. Productive from first login. Competitive tools (Scoop, Projul) require significant configuration.

6. **Market contraction tailwind** — 2026's 18–21% residential solar contraction left a leaner, more efficiency-motivated installer base. ROI framing (recover 3–4 hours per job) is especially compelling to survivors running tight margins.

---

## Target Users

### Primary Users

**Persona 1: Marcus, the Owner-Operator (1–3 crew)**

- **Role:** Owner and project manager of a 2-crew residential solar shop in the Southeast. Does everything: sales, permitting, crew coordination, customer comms.
- **Revenue:** $600K/year, ~10 jobs/month
- **Current stack:** Aurora Solar (design), Google Sheets (project tracking), QuickBooks (invoicing), phone/text (crew scheduling)
- **Daily reality:** Spends 2–3 hours/day chasing permit status by phone, manually updating spreadsheets, texting his two crew members about tomorrow's schedule, and answering customer "where are we?" calls by opening three apps simultaneously.
- **Pain trigger:** A permit rejection due to a missed AHJ checklist item cost him 3 weeks and a $400 customer credit. He posted in r/SolarInstaller: "What are you guys using to track jobs after contract signing? Aurora is useless for this."
- **Decision criteria:** Under $100/mo or one-time LTD. Solar-specific (he's tried Jobber, hated that it didn't understand permit stages). Must work on mobile (he's on rooftops). Must be productive within an hour.
- **Success vision:** "I open the app in the morning and know exactly which jobs need attention, which permits are pending, and what my crew is doing Friday. No more phone tag."

**Persona 2: Priya, the Office Manager (3–8 crew shop)**

- **Role:** Office manager / project coordinator at a 6-crew residential solar company. The owner runs sales; Priya runs everything after the contract is signed.
- **Revenue:** $1.8M/year, ~25 jobs/month
- **Current stack:** Aurora Solar + a modified Trello board + Google Sheets + QuickBooks + phone
- **Daily reality:** Manages 20–30 open jobs at any moment. Permit status for each job is split across email threads, a whiteboard, and her Trello board. Utility interconnection status is tracked by physically calling the utility every 2 weeks. Customer follow-up calls consume 2+ hours/day.
- **Pain trigger:** A utility interconnection deficiency notice went to spam for 10 days. The job stalled, the customer complained, and the company lost a 5-star review. She needs a system that surfaces these events automatically.
- **Decision criteria:** Needs job status visible at a glance across 20+ concurrent jobs. Needs automated reminders for utility status and permit deadlines. Mobile access for crew. Under $150/mo.
- **Success vision:** "Every job has a clear status, I can see what's blocked and why in 60 seconds, and my crew can update their progress from the roof."

### Secondary Users

**Crew Members (Install Technicians)**
- Use the mobile app exclusively on-site: view their assigned jobs for the day, check the AHJ photo checklist requirements, upload before/after and per-panel photos, mark install milestones complete.
- Needs: simple, offline-capable, photo upload from mobile, no login friction on the roof.
- Not purchase decision-makers; their friction level affects owner adoption and retention.

**Customers (Homeowners)**
- Not direct app users, but are the downstream beneficiaries of job status visibility. Homeowners calling for status updates are a primary pain driver for installers.
- Future feature: customer-facing status portal ("your job is at Permit Submitted — expected install week of [date]"). Not in MVP.

### User Journey

**Marcus's Journey (Primary)**

1. **Discovery:** Posts in r/SolarInstaller frustrated about Aurora dropping at contract signing. Sees a reply recommending SolarDesk with a referral link. Checks the AppSumo listing — $99 LTD, 60-day refund. Buys immediately (low risk).

2. **Onboarding (Day 1):** Imports his three open jobs from Aurora (CSV import). The system pre-fills his contract-signed date and system size. He adds permit submission dates from his spreadsheet. 25 minutes. His three jobs now live in the pipeline view.

3. **First value moment (Day 3):** Permit for Job #2 gets rejected — the AHJ checklist showed he was missing a document he'd forgotten about. He sees it highlighted in red on the pipeline view before he would have caught it. "Oh, that would have been a 2-week delay."

4. **Core usage (Weeks 2–8):** Checks the pipeline view each morning (60 seconds). Drags Job #3 crew card from "Permit Approved" to Tuesday on the crew calendar. Crew member uploads roof photos from the job site — Marcus marks install complete and triggers interconnection application. The utility interconnection tracker shows "Application Submitted — estimated review: 18 business days."

5. **Retention moment (Month 3):** A competitor installer in Marcus's Facebook group asks what he's using. Marcus shares a screenshot of his pipeline view. "This literally changed how I run my business." Two new customers from his referral.

**Priya's Journey (Secondary)**

1. **Discovery:** Her owner sees SolarDesk on AppSumo ($199 LTD Pro), buys it. Priya gets login access.

2. **Migration:** Imports all 23 open jobs from their existing Trello + Google Sheets hybrid. Takes 90 minutes (some manual entry).

3. **First value moment (Week 2):** The interconnection tracker flags a utility deficiency notice she received that would have sat in email for a week. She responds same-day. Job proceeds without stall.

4. **Core usage:** Checks the "Jobs Needing Attention" view each morning. Priya becomes the internal champion — trains the owner to trust the pipeline instead of calling her for status updates.

---

## Success Metrics

### User Success Metrics

**Primary user outcome:** Reduce coordination overhead per installation by at least 50% (from 3–4 hours to under 2 hours per job).

**Leading indicators of user success:**

| Metric | Target | Measurement |
|--------|--------|-------------|
| Jobs created within first week | ≥ 1 job per new user | In-app tracking |
| Pipeline view opened daily | ≥ 5 days/week (active users) | Session tracking |
| Crew calendar used after permit approval | ≥ 70% of jobs reach crew scheduling | Feature funnel |
| Photo checklist completed on mobile | ≥ 1 photo upload per install job | Mobile event tracking |
| AHJ checklist viewed before permit submission | ≥ 60% of jobs | Feature usage |

**User satisfaction and retention:**

| Metric | Target | Timeframe |
|--------|--------|-----------|
| 30-day retention (LTD buyers still active) | ≥ 65% | Month 1 |
| Net Promoter Score | ≥ 50 | Rolling monthly |
| Support tickets per active user | < 0.5/month | Monthly |
| Onboarding completion (first job created) | ≥ 80% of signups | Week 1 |

### Business Objectives

**Launch objective (Months 1–2 — AppSumo LTD):**
- Validate product-market fit with 300–800 LTD buyers
- Generate $30K–80K in one-time launch revenue to fund initial development
- Build an engaged user base for feedback and word-of-mouth

**Growth objective (Months 3–6 — MRR conversion):**
- Convert LTD users who exceed crew/job limits to monthly plans
- Reach $15K–25K MRR ($79–149/mo plans)
- Establish brand presence on G2 and Capterra with ≥ 25 reviews

**Platform objective (Months 7–12 — data moat):**
- AHJ database covering top 100 US markets (funded by $19/mo subscription add-on)
- Utility interconnection partnerships with 2–3 major utilities
- $50K–100K ARR from combined SaaS subscriptions

### Key Performance Indicators

**Acquisition:**
- AppSumo launch: 400–1,000 LTD sales in 60-day window
- Month-over-month new MRR user growth: ≥ 15% (Months 3–12)
- CAC via organic channels (Reddit, Facebook groups): < $30

**Engagement:**
- Weekly active users / total registered: ≥ 45%
- Average jobs tracked per active user per month: ≥ 8
- Mobile app usage share: ≥ 60% of sessions (crew use case validation)

**Revenue:**
- Month 6 MRR: $15,000
- Month 12 MRR: $40,000
- LTD launch revenue: $40,000–$100,000
- Churn rate (MRR): < 4%/month

**Product:**
- Permit rejection rate among SolarDesk users vs. industry baseline: 50% reduction (self-reported survey)
- Average time-to-first-job-created: < 30 minutes
- Aurora/OpenSolar import success rate: ≥ 90%

---

## MVP Scope

### Core Features

The MVP must cover the full contract-to-PTO pipeline for a 1–5 crew residential solar shop. Every feature below is directly tied to a documented pain point in the market research.

**1. Contract-to-PTO Job Pipeline**
- Visual job board with solar-specific stages: Contract Signed → Permit Prep → Permit Submitted → Permit Approved → Crew Scheduled → Install Day → Final Inspection → Interconnection Submitted → PTO Received
- Status timestamps, notes per stage, and stuck-job alerts (jobs not progressing in X days)
- Dashboard view: "Jobs Needing Attention" sorted by days since last update

**2. AHJ Permit Checklist Database**
- Pre-loaded checklists for top 50 US markets (covering ~70% of small installer job volume)
- Each checklist: required documents, submission portal link, typical turnaround time, common rejection reasons
- Checklist completion tracking per job (which items are done, which are pending)
- Community submission form for missing/outdated jurisdictions

**3. Crew Scheduling Calendar**
- Drag-drop calendar view: assign crew members to jobs by day
- Job details visible from calendar: address, system size, install type, permit notes
- Crew member mobile view: "My Jobs This Week" with directions and checklist access
- Simple availability blocking (crew member off, equipment in service)

**4. Utility Interconnection Tracker**
- Per-job interconnection log: application date, utility name, reference number, status (Submitted / Under Review / Deficiency Notice / Approved)
- Deficiency notice flag with notification to owner/PM
- Expected approval date field with days-remaining display
- Pre-built templates for top 10 utility interconnection application formats

**5. Mobile Install Photo Checklist**
- Mobile-first capture: before/after photos, per-panel installation photos
- Offline-capable with background sync when signal returns
- Photo organization per job: pre-install, install-in-progress, post-install, inspection-ready
- IEC 62446 commissioning documentation checklist (optional overlay)

**6. Aurora/OpenSolar Import**
- CSV import from Aurora project export
- Manual entry wizard for OpenSolar (no API — their API access is now paid)
- Field mapping: customer name, address, system size, contract date, design file link

**7. Final Invoice Generation**
- Auto-populate invoice from completed job data: customer info, system size, install date, permit fees paid
- Simple invoice PDF export (no payment processing in MVP)
- QuickBooks-compatible CSV export for accounting hand-off

### Out of Scope for MVP

The following are explicitly deferred to post-MVP to maintain build feasibility within 6–8 weeks:

| Feature | Rationale for Deferral |
|---------|----------------------|
| Customer-facing status portal | Nice-to-have, but owners manage customer comms by phone today — not a blocker for adoption |
| Payment processing / QuickBooks sync | QuickBooks CSV export covers the need; full sync adds 4–6 weeks of complexity |
| Native SLD/permit package generation | Aurora/OpenSolar handle this — out of scope by design |
| AI-powered AHJ checklist suggestions | V2 feature once AHJ database has sufficient coverage and user data |
| Utility interconnection API integrations | Manual tracking covers MVP; API partnerships require utility agreements (6–12 month lead time) |
| Multi-company / franchise management | Enterprise feature — out of scope for 1–10 crew target |
| Team permissions and role-based access | MVP can use simple owner + crew member roles; fine-grained permissions deferred |
| Automated customer SMS/email updates | Deferred — adds compliance complexity (TCPA); manual status comms are acceptable for MVP |
| White-label customer portal | Post-AppSumo, Team plan feature |

### MVP Success Criteria

The MVP is successful when it meets these go/no-go gates before scaling:

1. **Adoption validation:** 300+ active users (at least 1 job tracked in past 30 days) within 90 days of AppSumo launch
2. **Core feature usage:** ≥ 60% of active users have used the AHJ checklist feature at least once
3. **Retention signal:** 30-day LTD buyer retention ≥ 60%
4. **NPS threshold:** NPS ≥ 40 from first 100 active users (survey at day 30)
5. **Revenue gate:** $30,000 in LTD launch revenue (validates price point and demand)
6. **Qualitative signal:** ≥ 10 unprompted user testimonials referencing permit tracking or interconnection tracking as the key value driver

### Future Vision

**Phase 2 (Months 7–12): Data Moat**
- AHJ database expanded to 150+ US jurisdictions (via community contributions + paid $19/mo subscription)
- Utility interconnection tracking for top 20 US utilities with direct API integrations where available
- Automated stuck-job alerts and smart suggested next actions ("Permit has been in review for 14 days — typical approval time for this AHJ is 10 days. Consider calling.")
- Customer-facing status portal (homeowner sees live job stage)

**Phase 3 (Year 2): Platform Expansion**
- Two-way QuickBooks/Xero sync (replace CSV export)
- Material ordering integration: pre-populated equipment lists from Aurora design file + direct supplier ordering (Enphase, SolarEdge dealer pricing)
- Inspection scheduling automation: direct AHJ portal integrations for top 20 markets
- Mobile crew app with full offline capability and GPS check-in at job sites

**Phase 4 (Year 3): Network Effects**
- Installer marketplace: connect small shops with certified subcontractors for overflow capacity
- AHJ checklist API: license database to other solar software vendors
- Lender integrations: direct connection to solar financing platforms for installer-side deal tracking
- Expansion into roofing, HVAC, and other permit-heavy trades (the "Jobber for permit trades" vision)

**Long-term positioning:** SolarDesk becomes the operational backbone for the 8,000+ small residential solar shops in the US, with a data moat (AHJ database + interconnection patterns) that larger competitors cannot replicate quickly. The platform evolves from a job tracker into the intelligence layer that helps small solar shops compete with national installers on operational efficiency.

---

## Go-to-Market

### Launch Strategy

**Phase 1 — Community Seeding (Pre-Launch, 4 weeks)**
- Provide genuine value content in target communities before any product mention:
  - r/SolarInstaller: "AHJ checklist templates for [state]" posts
  - Facebook "Solar Contractors": "Post-contract workflow template (Google Sheets)" — solve the problem for free first
  - NABCEP forums: "PTO timeline calculator" shared freely
- Build an email waitlist of 500+ interested installers before AppSumo launch

**Phase 2 — AppSumo LTD Launch (Weeks 5–10)**
- $99 LTD (Starter: 1–3 crew, 25 active jobs)
- $199 LTD Pro (3–8 crew, unlimited jobs, AHJ database top 100 markets, interconnection tracker)
- Positioning hook: "Aurora handles design. SolarDesk handles everything after."
- Target: Aurora users who've publicly complained; r/SolarInstaller; FB Solar Contractors
- Expected: 400–1,000 sales in 60-day window = $40K–$180K launch revenue

**Phase 3 — MRR Growth (Months 3–6)**
- Monthly plan: $79/mo (up to 5 crew, unlimited jobs)
- Team plan: $149/mo (up to 15 crew, AHJ database updates, priority support)
- Google Ads targeting: "aurora solar alternative," "solar permit tracking software," "solar job management"
- G2/Capterra early review campaign: 25+ reviews before larger competitors notice

### Pricing Summary

| Tier | Price | Crew Limit | Key Features |
|------|-------|------------|--------------|
| LTD Starter | $99 one-time | 1–3 crew | Pipeline, AHJ checklist (top 25 markets), crew calendar, photo app, 25 active jobs |
| LTD Pro | $199 one-time | 3–8 crew | All Starter + AHJ database (top 100 markets), utility interconnection tracker, Aurora import, unlimited jobs |
| Monthly | $79/mo | Up to 5 crew | LTD Pro features + quarterly AHJ updates |
| Team | $149/mo | Up to 15 crew | All Monthly + team permissions, customer portal, API access |

---

## Risks and Mitigations

| Risk | Probability | Mitigation |
|------|-------------|-----------|
| XBuild ($19M Series A) expands into post-contract solar PM | Medium (12–24 mo) | Build and establish brand before they pivot; AHJ database moat is hard to replicate |
| OpenSolar launches paid operations tier | Medium | First-mover advantage; solar-specific depth (AHJ database, interconnection tracker) won't be matched quickly |
| AHJ database maintenance burden becomes unsustainable | High (ongoing) | Community-contributed updates from day 1; $19/mo AHJ subscription funds database maintenance |
| 2026 market contraction dampens buyer urgency | Confirmed | Survivors are more efficiency-motivated; position as cost-saving tool, not growth tool |
| Scoop Solar reduces pricing | Low | Scoop's enterprise architecture and setup complexity can't be simplified quickly |
| Small installer segment churns quickly (tool fatigue) | Medium | LTD pricing removes monthly commitment anxiety; onboarding designed for < 30 min to first value |

---

*Product Brief completed: 2026-12-26*
*Next step: Create PRD (`create-prd`) using this brief as foundation*
