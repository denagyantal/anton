---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
inputDocuments:
  - ideas/shortlisted/crew-scheduling-job-centric.md
  - _bmad-output/planning-artifacts/research/market-research-crew-scheduling-job-centric.md
  - _bmad-output/planning-artifacts/brief-crew-scheduling-job-centric.md
workflowType: 'prd'
classification:
  projectType: saas_b2b
  domain: field_service_management
  complexity: medium
  projectContext: greenfield
date: '2026-11-29'
author: Root
---

# Product Requirements Document — JobCrew

**Author:** Root
**Date:** 2026-11-29

---

## Executive Summary

JobCrew is a job-centric crew scheduling SaaS for small service businesses (1–20 employees) in the residential cleaning, landscaping, HVAC, and general contracting verticals. It solves a single validated gap: owners dispatching crews to jobs with zero visibility into what that crew will cost in labor before they leave — a gap confirmed by direct Reddit product requests, 5+ weeks of cross-industry monitoring, and the competitive map of a $3.1B market growing at 15.6% CAGR.

The core workflow is: **create job → assign crew → see estimated labor cost → dispatch → track actuals vs. estimate**. Every architectural and product decision flows from this loop. The labor cost estimate is not a finance feature added to a scheduling tool — it is the scheduling action itself.

Target buyer: small service business owner managing 2–10 crew members, currently running scheduling on WhatsApp group chats, Google Sheets, or generic shift tools (Deputy/When I Work) that don't match how their business works. Pricing: $49–$79/month flat-rate crew pricing; $199 LTD launch on AppSumo targeting residential cleaning businesses in Year 1.

**Market context:** U.S. FSM software market $3.1B in 2026 at 15.6% CAGR. The 1–20 employee service business segment is 85–90% under-digitized. ServiceTitan solves the problem perfectly at $245/technician/month ($29K–$60K/year for 10 people), pricing out the entire target segment. No strong FSM competitor has launched on AppSumo in 2024–2026.

### What Makes This Special

**The paradigm shift:** Every scheduling tool under $150/month is built around employees and time slots — a mental model inherited from restaurants and retail. Service businesses work in jobs. A cleaning company doesn't dispatch "Sarah 9–5 Tuesday" — they dispatch "a 2-cleaner crew to the Johnson house for 3 hours." JobCrew is the first tool at this price point that treats the job as the primary scheduling object and surfaces labor cost at the moment it matters: before you send the crew.

**The key insight:** The labor cost estimate is not a finance feature. It belongs in the scheduling workflow — visible when the owner is deciding which crew to send, not buried in a reports tab they open once a month. Jobber ($100M+ ARR) is job-centric but blind to labor cost per job. Deputy/When I Work know who is working, not what it costs. No tool under $150/month closes this gap.

**Differentiation summary:**
- Pre-dispatch labor cost visibility — the only sub-$150/month tool showing estimated crew cost as part of the scheduling action
- Job-first UX paradigm — crew members are assigned *to jobs*, not jobs assigned *to shifts*
- Flat-rate crew pricing — penalizes no one for growing their team
- Residential cleaning focus (Year 1) — purpose-built vertical depth vs. generalist FSM breadth
- 15-minute setup — direct counter-positioning to ServiceTitan and LMN's 30–60 day onboarding
- LTD AppSumo launch — acquisition and social proof vehicle in an uncontested category

## Project Classification

- **Project Type:** SaaS B2B — web app + mobile app (owner web dashboard + crew mobile app)
- **Domain:** Field Service Management (FSM) / small business crew scheduling
- **Complexity:** Medium — no regulated industry compliance; requires real-time mobile time tracking, multi-tenant data isolation, and cross-device sync
- **Project Context:** Greenfield — no existing codebase
- **Primary vertical at launch:** Residential cleaning; designed for expansion to landscaping, HVAC, GC

---

## Success Criteria

### User Success

The fundamental measure of user success is whether owners make better labor cost decisions because of JobCrew. The North Star behavior: **owner views labor estimate before dispatching crew**. If that happens consistently, the product is working. Everything else is downstream.

**Core user success behaviors:**

| Behavior | Definition | Target |
|----------|-----------|--------|
| Labor estimate viewed before dispatch | % of dispatched jobs where owner saw cost estimate before sending crew | >80% by Month 3 |
| Actuals vs. estimates reviewed weekly | % of active users viewing weekly comparison report at least once/week | >60% by Month 2 |
| Jobs created per active user/month | Proxy for primary workflow adoption | 20+ jobs/user/month by Month 3 |
| Crew clock-in rate | % of dispatched jobs where ≥1 crew member clocks in via mobile | >70% by Month 2 |
| Time-to-first-value | Signup to first labor estimate viewed | <15 minutes |

**User success aha moment:** The first time an owner assigns a crew to a job and sees "$147 estimated labor" in the same workflow — not in a separate report, right on the job card. For Maria (cleaning business owner): she adjusts crew composition, swaps one senior cleaner for a junior, saves $28 in estimated labor before dispatch. That action is the product working.

**Churn signal (success maintained):** Monthly churn for users who've created 10+ jobs: <3%/month. Users past the 10-job threshold have internalized the workflow; churn at that point indicates a product failure, not a fit failure.

### Business Success

**Month 3:**
- 300+ AppSumo LTD buyers
- 100+ monthly active users (jobs created weekly)
- 50+ G2/Capterra reviews averaging 4.5+
- PMF signal: 40%+ of users who created 10+ jobs rate "very disappointed if product went away" (Sean Ellis)

**Month 6:**
- 500 LTD buyers
- 75 paying SaaS subscribers at $49–$79/month
- $4,500 MRR
- NPS > 40

**Month 12:**
- 300 paying SaaS subscribers
- $21,000 MRR ($252K ARR)
- Churn below 5%/month
- Landscaping vertical expansion underway
- 150+ G2 reviews, 4.6+ average

**Year 3 target:** 5,000 paying customers at average $70/month = $4.2M ARR

**KPIs by funnel stage:**

*Acquisition:*
- AppSumo LTD buyers: 500 by Month 6
- Organic search trials/month: 150+ by Month 6 (G2/Capterra + SEO)
- Reddit referral trials: 20+ trials/month (tracked via UTM)

*Activation:*
- Completed onboarding (crew entered, 1 job created, 1 labor estimate viewed): >65% of signups
- Time-to-first-job-created: <10 minutes median
- Trials who invite at least one crew member: >50%

*Retention:*
- Month 1 → Month 2: >70%
- Month 2 → Month 3: >80%
- Weekly job creation per user: steady or growing

*Revenue:*
- Trial-to-paid conversion: >25%
- LTD-to-SaaS upgrade rate: >15% over 12 months
- Average Revenue Per User: $65/month

### Technical Success

- Crew mobile app (iOS + Android) works reliably under field conditions: intermittent connectivity, background app states, varied device quality
- Job dispatch-to-clock-in latency: <5 seconds (crew member sees new job on phone within 5 seconds of owner dispatching)
- Labor estimate calculation: instant (<500ms) on job card when crew is assigned or changed
- System uptime: 99.5% — daily scheduling is time-sensitive; owners dispatch Monday morning and need the tool
- Data integrity: zero labor cost calculation errors; estimated vs. actual delta must be arithmetically correct

### Measurable Outcomes

The MVP phase ends when any two of the following are true:

1. **40% PMF signal** — Sean Ellis survey of users with 10+ jobs: 40%+ "very disappointed" if product went away
2. **Retention threshold** — Month 2 retention exceeds 70% among users who completed onboarding
3. **Labor estimate adoption** — 80%+ of dispatched jobs have labor estimate viewed before dispatch
4. **Review velocity** — 50+ G2 or Capterra reviews averaging 4.5+
5. **Revenue signal** — 50+ paying SaaS subscribers post-AppSumo launch

## Product Scope

### MVP — Minimum Viable Product

The MVP enables the complete core loop: **create job → assign crew → see labor estimate → dispatch → track actuals**. Everything that doesn't directly enable this loop is out of scope for MVP.

**Core MVP capabilities:**

1. **Job Management** — Create, edit, delete jobs with client name, address, service type (cleaning-specific: regular clean, deep clean, move-out clean), estimated duration. Recurring jobs (weekly, biweekly) with auto-creation. Job status lifecycle: Scheduled → Dispatched → In Progress → Completed. Job card displays client, date/time, assigned crew, and estimated labor cost (auto-calculated).

2. **Crew Management** — Add crew members with name, role, hourly rate. Assign one or more crew members to a job. Pre-dispatch labor cost estimate auto-calculated as sum(crew hourly rates × estimated duration). Weekly crew capacity view (hours scheduled vs. available).

3. **Mobile Dispatch & Time Tracking** — iOS + Android app for crew members. Job arrives on crew member phone when dispatched. 1-tap "Start Job" (clock in), 1-tap "Complete Job" (clock out). Photo capture at job start (proof of arrival). Crew sees client name, address, job type, scheduled time — no financial data.

4. **Actuals vs. Estimates** — After job completion: actual hours (from time clock) vs. estimated hours; actual labor cost vs. estimated labor cost; per-job margin delta on completed job card. Weekly summary: total estimated labor vs. total actual labor across all jobs.

5. **Basic Client Records** — Client name, address, phone, email, job history, notes.

6. **Simple Scheduling View** — Weekly calendar showing all jobs by day; color-coded by crew or status; drag-and-drop rescheduling.

7. **Owner Web App + Crew Mobile App** — Owner: full job creation, crew management, scheduling, reports. Crew: job receipt, time clock, photo capture only.

**Non-negotiables within MVP:** The mobile crew app is not optional — without crew clock-in data, the actuals vs. estimates feature has no data to compare against.

### Growth Features (Post-MVP)

Target: Months 4–8 after MVP launch

- QuickBooks and Xero integration (actuals export, invoice sync)
- Landscaping vertical: route planning, recurring maintenance contracts, seasonal job types, YardBook migration guide
- Payroll export (CSV → ADP/Gusto compatible format)
- Customer SMS notifications (auto-send "your crew is on the way")
- Flat-rate pricebook (for HVAC expansion: pre-built job templates with standard labor hours by job type)
- Multi-location support for businesses with 2+ locations

### Vision (Future)

Target: Year 2+

- AI crew recommendations based on job type and historical actuals (target margin optimization)
- Demand forecasting: capacity availability preview based on current bookings
- Dynamic pricing guidance: labor rate trend analysis vs. current quote pricing
- HVAC vertical: service agreement management, maintenance contracts, dispatch board with technician skill matching
- Multi-vertical expansion: pest control, pool service, pressure washing
- Customer portal: online booking, payment, job history
- Marketplace / referral network: match owners with vetted subcontractors

**Long-term moat:** The job-centric data model — every job with estimated labor, actual labor, margin delta, crew composition — creates a proprietary dataset enabling AI-driven labor cost prediction and quoting optimization. This dataset is structurally impossible for shift-centric tools to replicate.

---

## User Journeys

### Journey 1: Maria — Residential Cleaning Owner (Primary User, Success Path)

Maria runs a 6-cleaner residential cleaning business managing roughly 25 jobs per week. She's been using Google Calendar + a notebook for scheduling. Every Sunday evening she blocks 90 minutes to plan the week manually.

**Opening Scene:** It's Sunday, 7pm. Maria is at her kitchen table with her notebook, trying to remember which cleaners are available next week. She's texted three of them already. One deep-clean job on Thursday is nagging at her — she quoted $280 but can't remember what she told her two most experienced cleaners about their hours.

**Discovery → Signup:** Maria searches "cleaning business scheduling software." She finds a G2 comparison listing JobCrew alongside ZenMaid. The callout "shows labor cost before you dispatch" appears in JobCrew's description. ZenMaid doesn't have this. She clicks through, signs up for the free trial.

**Onboarding (Day 1):** The first screen asks: "What kind of service business?" She selects "Cleaning." The app pre-populates cleaning-specific job types (regular clean, deep clean, move-out clean) and example hourly rates. Within 10 minutes: 6 cleaners entered with hourly rates, 3 recurring clients added, first week's jobs created. She sees labor cost estimates for the first time — one job is immediately flagged: she'd assigned her two most expensive cleaners to a basic 2-hour recurring job. Estimated labor: $74. The job is priced at $89. That's an $15 margin on a job that takes 2 hours of her most expensive people plus 30 minutes of drive time.

**Rising Action (Week 1):** She schedules all jobs through the app. Dispatches via mobile. Crew clocks in and out per job. By end of Week 1, she has her first actuals vs. estimates comparison. She's $23 over on one job — she immediately understands why (a client added an extra bathroom mid-job).

**Climax (Day 7–10):** She adjusts crew composition on a job she's about to dispatch — swaps one senior cleaner for a junior, saves $28 in estimated labor. This is the aha moment. That evening she tells another cleaning business owner at a local networking event: "It's the first app I've seen that tells you what a job is going to cost before you send your crew."

**Resolution (Month 2+):** Sunday planning session is now 30 minutes instead of 90. She has 8 weeks of historical actuals data and uses it to tighten her quoting. She converts to $49/month when trial expires — the app paid for itself in 3 weeks of avoided labor overages.

**Journey Requirements:** Job creation with client records, crew assignment with labor cost preview, dispatch flow, mobile time clock, actuals vs. estimates view, weekly summary, recurring job management.

---

### Journey 2: Derek — Landscaping Crew Operator (Primary User, Edge Case — Project Work)

Derek runs a landscaping business with 2 trucks, 5 crew members, and a mix of weekly maintenance contracts and one-time project work. He currently uses YardBook for invoicing but has no labor cost visibility per job.

**Opening Scene:** Derek is pricing a large spring cleanup job for a commercial property. He needs 2 lead crew members ($22/hr) and 2 assistants ($16/hr) for approximately 2 days (16 hours each). He has no tool to calculate the labor before he quotes the client.

**Problem Encounter:** He opens YardBook. There's nowhere to model a specific crew composition and see what it costs before he sends them out. He guesses based on experience. He quotes $1,200.

**Discovery:** A supplier recommends LMN. Derek looks it up: $297/month. He'd need to convert 10 new clients just to break even on the software. He searches for alternatives.

**Core Usage with JobCrew:** He finds JobCrew, notes the landscaping job types. He creates the spring cleanup job, selects his crew composition: 2 leads + 2 assistants × 16 hours each = $560 estimated labor. On a $1,200 quote that's a 53% labor rate — he adjusts scope and crew, bringing a third assistant instead of a second lead, dropping estimated labor to $496. He now has confidence in his margin before he quotes.

**Edge Case — Mid-Job Scope Change:** Halfway through the job, the client wants additional work (additional mulch beds). Derek creates a scope-change job card, adds 4 hours for 2 crew members, sees the add-on will cost $96 in labor. He charges the client $200 for the add-on. Profitable.

**Journey Requirements:** Project job creation, mixed crew role types with different hourly rates, labor cost modeling before quoting, job scope amendments, actuals vs. estimates for multi-day jobs.

---

### Journey 3: Tony — 4-Person HVAC Shop Owner (Primary User, Skeptic Path)

Tony's 4-technician HVAC shop still runs on WhatsApp group chat, a wall calendar, and Excel. He's tried Housecall Pro and found the scheduling didn't match how he thinks (jobs first, not calendar slots first).

**Opening Scene:** Tony dispatches 2 senior techs to a commercial RTU replacement job. He quoted $1,200 flat rate. He has no quick way to verify what 2-technician 6-hour labor costs against that quote.

**Frustration with Current Tools:** Tony opens Housecall Pro — the main view shows a calendar with time slots. He has to work backwards: pick a time, then assign people, then calculate. That's not how he thinks. He closes it.

**Discovery → Trial:** Tony finds JobCrew via a Reddit thread on r/hvacpeople. Someone mentioned "shows labor cost before dispatch." He tries it.

**Key Workflow Moment:** He creates a "commercial RTU replacement" job. Assigns his two senior techs. The app immediately shows "estimated labor: $480" — 6 hours × $40/hr × 2 techs. On a $1,200 quote, that's a 40% labor rate. He nods — that's right. He dispatches.

**Actuals Review:** Job closes 7 hours later (1 hour over). Actual labor: $560. Margin delta: -$80. Tony adjusts his flat-rate pricing for RTU replacements going forward.

**Journey Requirements:** Job creation without shift-centric paradigm, multi-technician assignment, estimated labor vs. flat-rate quote comparison, actuals tracking for pricing refinement.

---

### Journey 4: Sam — Crew Member (Secondary User, Field Worker)

Sam is one of Maria's cleaners. She receives her jobs on her phone, starts her time clock on arrival, and completes jobs when she leaves.

**Opening Scene:** Sam gets to her Monday morning job site. She opens the JobCrew app. She sees: "Johnson residence — Regular Clean — 9:00 AM."

**Core Actions:** She taps "Start Job." Her clock starts. She takes a required photo at the door (proof of arrival). She cleans. At 11:15 AM she taps "Complete Job." Done.

**Zero Financial Access:** Sam never sees hourly rates, estimated labor, or any cost data. The app is a job card with a start/stop button and an address.

**Journey Requirements:** Minimal mobile UI — job list, job detail (address + job type), 1-tap start/stop, photo capture, no financial data access, works on low-end Android devices, offline job viewing when connectivity drops.

---

### Journey 5: Maria — Re-engagement After Crew Conflict (Edge Case — Recovery)

Three weeks into using JobCrew, Maria accidentally dispatches the wrong crew to a job (tapped the wrong crew member while rescheduling in a hurry).

**Problem:** Two cleaners show up at the same address at the same time. The third — who was supposed to be there — calls Maria confused.

**Recovery in JobCrew:** Maria opens the app, finds the job, removes the wrong crew member, adds the correct one, re-dispatches. The updated job card appears on the correct crew member's phone within seconds.

**Journey Requirements:** Edit crew assignment on dispatched jobs, re-dispatch notifications to crew members, activity log on job showing who was dispatched and when.

### Journey Requirements Summary

| Capability Area | Revealed by Journey |
|----------------|-------------------|
| Job creation with client records and service types | Maria, Derek, Tony |
| Crew assignment with real-time labor cost preview | Maria, Derek, Tony |
| Recurring job management (weekly, biweekly) | Maria |
| Dispatch flow with mobile push to crew | Maria, Sam, Tony |
| Mobile time clock (start/stop per job) with photo | Sam |
| Actuals vs. estimates per job and weekly summary | Maria, Derek, Tony |
| Edit dispatched jobs and re-dispatch | Maria (edge case) |
| Multi-role crew pricing (leads vs. assistants) | Derek |
| Activity log per job | Maria (edge case) |
| Crew mobile app with zero financial data access | Sam |
| Offline job viewing | Sam |

---

## SaaS B2B Specific Requirements

### Project-Type Overview

JobCrew is a multi-tenant SaaS B2B product with a web app for owners/admins and a mobile app for field crew. Each business account is a tenant with isolated data. Crew members are sub-users within a tenant with restricted access scope.

The B2B nature means:
- The buyer (owner) and the users (crew) have fundamentally different access levels and UX needs
- Pricing is flat-rate per business account, not per-seat — this is a deliberate counter-positioning decision
- Trial and subscription management must be owner-level, not crew-level
- All crew financial data (hourly rates) is never exposed to crew-facing surfaces

### Technical Architecture Considerations

**Multi-tenancy:** Each business account is a fully isolated tenant. Job data, client records, crew member profiles, hourly rates, and actuals are strictly tenant-scoped. Cross-tenant data leakage is a P0 bug.

**Authentication model:**
- Owner: email/password login with optional Google OAuth; web app primary
- Crew member: mobile-only login via invite link or PIN code (no email required — reduces friction for field workers)
- Role-based access: `owner` (full access including financial), `crew` (mobile-only, job and time clock only)

**Real-time requirements:**
- Job dispatch → crew mobile notification: <5 seconds
- Labor cost estimate recalculation when crew assigned/changed: <500ms (synchronous, inline)
- Crew clock-in status visible to owner: <30 seconds (near-real-time, polling or websocket acceptable)

**Offline capability for mobile:**
- Crew must be able to view assigned jobs offline (cached at dispatch)
- Time clock start/stop must work offline and sync when connectivity restored
- Photo capture offline with upload queue

**Data model — core entities:**
- `Tenant` (business account)
- `User` (owner or crew role)
- `Client` (customer record, tenant-scoped)
- `Job` (primary scheduling object: client, service type, estimated duration, crew assignments, status)
- `JobAssignment` (crew member + job + hourly rate snapshot at assignment time)
- `TimeEntry` (clock-in/out per crew member per job)
- `LaborEstimate` (calculated: sum of hourly rates × estimated duration, recalculated on change)
- `LaborActual` (calculated post-completion: sum of TimeEntry durations × hourly rates)

**Tech stack recommendation (for AutoMVP):**
- Backend: Node.js / Express or Fastify, PostgreSQL (multi-tenant via tenant_id column strategy)
- Web frontend: React (TypeScript)
- Mobile: React Native (iOS + Android) — shared codebase with owner web where possible
- Authentication: Auth0 or Supabase Auth
- Real-time: Supabase Realtime or Pusher for dispatch notifications
- File storage: S3-compatible for job photos
- Hosting: Railway, Render, or Supabase (fast MVP deployment)

### Tenant Model

- One `Tenant` per business account
- `owner` role: 1 per tenant (the person who signed up and pays)
- `crew` roles: unlimited (flat-rate pricing means no seat limits)
- Tenant isolation: all queries scoped by `tenant_id`; Row Level Security (RLS) in PostgreSQL enforces this at the database layer

### Permission Matrix

| Action | Owner | Crew |
|--------|-------|------|
| Create/edit/delete jobs | ✅ | ❌ |
| View job list | ✅ | ✅ (own jobs only) |
| View client records | ✅ | ❌ |
| View labor cost estimates | ✅ | ❌ |
| View actuals vs. estimates | ✅ | ❌ |
| Dispatch crew | ✅ | ❌ |
| Clock in/out on job | ❌ | ✅ |
| View hourly rates | ✅ | ❌ |
| Manage crew members | ✅ | ❌ |
| Access billing/subscription | ✅ | ❌ |

### Implementation Considerations

**AppSumo LTD integration:** At MVP launch, AppSumo-sourced users get a special onboarding flag (`source: appsumoltd`). Their subscription status is `ltd_active` (never expires). Feature gating between LTD and SaaS tiers must be designed for from day one — LTD buyers get core features; advanced features (e.g., QuickBooks sync, multi-location) require SaaS plan.

**Onboarding UX:** The onboarding sequence is a critical activation point. Steps must be: (1) select business type → (2) add crew members with rates → (3) add first client → (4) create first job → (5) see first labor estimate. Time-to-first-labor-estimate is the primary activation metric. Onboarding must not complete without this.

**Demo mode:** Pre-populated sample data (a cleaning company with 3 jobs already in the system including a dispatched job with live labor estimates) must be available to prospective buyers before account creation. This is an acquisition requirement.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the product must be useful enough that owners pay for it, specifically because the core loop (job → crew → labor estimate → dispatch → actuals) delivers measurable ROI in the first week.

**Resource Requirements:** 1–2 full-stack developers, 1 designer (optional — can launch with functional but minimal UI). Timeline: 6–8 weeks to functional MVP. Mobile app: React Native enables parallel web + mobile development. Launch sequence: web app + mobile app simultaneously (mobile is non-negotiable per the requirements).

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Maria (cleaning owner): full weekly scheduling workflow with labor estimates
- Sam (crew member): job receipt, clock in/out, photo capture
- Tony (HVAC owner): job-centric dispatch with pre-dispatch labor cost check

**Must-Have Capabilities:**
- Multi-tenant account system with owner + crew roles
- Job CRUD with cleaning-specific service types
- Crew member management with hourly rates
- Labor cost estimate (synchronous, inline on job card)
- Job dispatch to crew mobile
- Mobile app: job list, job detail, start/stop clock, photo
- Actuals vs. estimates per job and weekly summary
- Basic client records (name, address, contact)
- Weekly scheduling calendar view
- Recurring jobs (weekly, biweekly)
- AppSumo LTD onboarding flow

### Post-MVP Features

**Phase 2 (Months 4–8 post-launch):**
- QuickBooks / Xero integration
- Payroll export (CSV → ADP/Gusto format)
- Landscaping vertical templates and job types
- Customer SMS notifications at dispatch
- Route view for multi-job days
- Advanced reporting (crew efficiency, job type profitability)

**Phase 3 (Year 2):**
- HVAC vertical: flat-rate pricebook, service agreements
- Multi-location support
- AI crew recommendations (target margin optimization)
- Customer booking portal
- Demand forecasting

### Risk Mitigation Strategy

**Technical Risks:** Mobile app quality is the highest-risk MVP component. Mitigation: launch with a Progressive Web App (PWA) for crew if native app development is behind schedule; commit to native apps by Month 3. PWA is acceptable for MVP; do not block AppSumo launch on App Store/Google Play approval timelines.

**Market Risks:** Jobber could add pre-dispatch labor cost preview in 12–24 months. Mitigation: move fast on AppSumo + G2 reviews to build community and social proof before incumbents respond. Jobber would need to rework core UX (a significant investment), not just add a field.

**Resource Risks:** If 1 developer, reduce MVP to web-only with PWA for crew mobile (acceptable degradation). Do not reduce the labor estimate feature — it is the product's reason to exist.

---

## Functional Requirements

### Job Management

- FR1: Owner can create a job with client, service type, estimated duration, and scheduled date/time
- FR2: Owner can assign one or more crew members to a job
- FR3: Owner can view the estimated labor cost for a job immediately upon crew assignment, with the cost updating in real time when crew composition changes
- FR4: Owner can dispatch a job to assigned crew members, triggering notification to crew mobile apps
- FR5: Owner can edit a job's client, service type, duration, crew assignment, or schedule at any time including after dispatch
- FR6: Owner can view a job's status (Scheduled, Dispatched, In Progress, Completed, Cancelled)
- FR7: Owner can delete a job (soft-delete, retained in actuals history)
- FR8: Owner can create a recurring job (weekly or biweekly) with auto-generation of future job instances
- FR9: Owner can view a weekly calendar showing all jobs organized by day
- FR10: Owner can reschedule a job by drag-and-drop in the weekly calendar view
- FR11: Owner can view a completed job's actual labor cost compared to estimated labor cost, including the margin delta

### Crew Management

- FR12: Owner can add a crew member with name, contact information, role, and hourly rate
- FR13: Owner can edit a crew member's hourly rate (future jobs recalculate estimates; completed job actuals retain the rate at time of dispatch)
- FR14: Owner can view a crew member's weekly hours scheduled vs. estimated available hours
- FR15: Owner can deactivate a crew member without deleting their historical job records
- FR16: Crew member can log into the mobile app via invite link or PIN

### Mobile Dispatch & Time Tracking

- FR17: Crew member can view their assigned jobs for the current and upcoming week on the mobile app
- FR18: Crew member can view job details (client address, service type, scheduled time) on the mobile app
- FR19: Crew member can clock into a job (start time recorded) with a single tap
- FR20: Crew member can capture a photo at job start (required before clock-in completes)
- FR21: Crew member can clock out of a job (end time recorded) with a single tap
- FR22: Crew member can view assigned job details when offline (cached at dispatch)
- FR23: Crew member clock-in and clock-out actions sync to owner's web dashboard within 30 seconds

### Actuals & Reporting

- FR24: Owner can view the actual vs. estimated labor cost for any completed job
- FR25: Owner can view a weekly summary of total estimated labor vs. total actual labor across all completed jobs
- FR26: Owner can filter the weekly summary by crew member or job type
- FR27: Owner can view an activity log per job showing crew dispatch, clock-in, and clock-out events with timestamps

### Client Records

- FR28: Owner can create a client record with name, address, phone, and email
- FR29: Owner can view a client's complete job history
- FR30: Owner can add notes to a client record
- FR31: Owner can search and filter clients by name or address

### Account & Onboarding

- FR32: Owner can register a new business account and complete onboarding (business type selection, crew setup, first client, first job) in a single session
- FR33: Owner can invite crew members to the mobile app via SMS or email link
- FR34: Owner can view a pre-populated demo with sample data before creating an account
- FR35: Owner can manage subscription and billing settings
- FR36: System enforces role-based access — crew members cannot access job financial data, client records, or owner settings

### Notifications

- FR37: Crew member receives a push notification when a job is dispatched to them
- FR38: Crew member receives a push notification when a dispatched job's details change (time, address)
- FR39: Owner can see which crew members have acknowledged a dispatched job

---

## Non-Functional Requirements

### Performance

- Labor cost estimate calculation renders within 500ms of crew assignment change — this is an inline scheduling action, not a background calculation
- Job dispatch → crew push notification delivery: <5 seconds under normal network conditions
- Weekly calendar view loads within 2 seconds for accounts with up to 500 jobs
- Mobile app: job list loads and is interactive within 3 seconds on a mid-range Android device (2021 or newer)
- System supports 500 concurrent active users at MVP launch with <10% performance degradation

### Security

- All user data encrypted at rest (AES-256) and in transit (TLS 1.2+)
- Hourly rate data (financial) accessible only to `owner` role; enforced at API layer and database layer (RLS)
- Multi-tenant data isolation: all database queries scoped by `tenant_id`; cross-tenant data access is a P0 bug with zero tolerance
- Mobile app PIN codes hashed, never stored in plaintext
- Photo uploads (job proof of arrival) stored with tenant-scoped access; not publicly accessible by URL
- Password reset flows use time-limited tokens (1-hour expiry)
- Session tokens expire after 30 days of inactivity; crew mobile sessions may be longer-lived (90 days) to reduce friction for field workers

### Reliability

- System uptime: 99.5% — owners schedule Monday mornings; unplanned downtime during peak scheduling hours (7–9 AM local time) is high-impact
- Mobile app time clock: clock-in/out actions stored locally and queued for sync if offline; no data loss on connectivity drop
- Database: daily automated backups with point-in-time recovery capability; 24-hour RPO maximum
- Failed push notifications retried up to 3 times with exponential backoff; delivery failure logged and owner dashboard shows unacknowledged dispatches

### Scalability

- Multi-tenant architecture designed to support 10,000 business accounts without architectural changes
- Tenant data partitioning strategy chosen at MVP to avoid re-architecture at growth stage
- Mobile app: React Native codebase enables iOS + Android from single codebase; no platform-specific divergence at MVP
- Background job queue (for recurring job generation, notification delivery, actuals calculation) horizontally scalable

### Integration

- AppSumo webhook integration: account creation triggered by AppSumo purchase event; `source: appsumoltd` flag set on tenant; subscription state = `ltd_active`
- Push notification: Firebase Cloud Messaging (FCM) for Android; Apple Push Notification Service (APNs) for iOS
- Photo storage: S3-compatible object storage (AWS S3 or Supabase Storage); photos linked to job records by reference, not embedded
- Future QuickBooks/Xero integration designed for at schema level (job records include fields to store external invoice IDs; not implemented at MVP)

---

## Go-to-Market Context

*Included in PRD for downstream planning alignment — not a standard PRD section but informs feature prioritization.*

**Launch vehicle:** AppSumo ($199 LTD — 3 crew seats; $299 LTD — unlimited crew)

**Target vertical at launch:** Residential cleaning (1–10 cleaners)

**Acquisition channels:**
1. AppSumo organic discovery
2. Reddit: r/smallbusiness, r/housekeeping, r/cleaningbusiness — genuine participation
3. Facebook Groups: "Cleaning Business Owners" (50K+ members)
4. G2 / Capterra review pages (long-term organic SEO)
5. YouTube: free demo access for cleaning business content creators

**Review goal:** 50 G2 reviews and 50 Capterra reviews within 6 months — primary driver of organic discovery

**MRR transition:** AppSumo LTD buyers grandfathered for life on core features. SaaS pricing ($49/$79/$129/month) for new signups starting Month 3.

**Taglines:**
- "Know what the job costs before you send the crew."
- "The only scheduling app built around jobs, not shifts."

**Primary positioning:** Against Jobber for cleaning businesses — "Jobber shows you *who* is working. JobCrew shows you *what it costs* — before you dispatch."

---

## Competitive Risk Summary

| Risk | Probability | Impact | Mitigation |
|------|-----------|--------|-----------|
| Jobber adds pre-dispatch labor cost preview | Medium (12–24 months) | High | Move fast; build community and reviews before incumbents respond; Jobber would need core UX rework |
| MVP scope creep (invoicing, integrations) | High | Medium | Strict MVP scope gates; defer everything not in the core loop |
| AppSumo LTD buyers don't convert to SaaS | Medium | Low | LTD goal is reviews and word-of-mouth, not primary revenue; gate advanced features to SaaS |
| Mobile app quality delays launch | Medium | High | Launch with PWA; native app by Month 3; don't block AppSumo launch on app store approval |
| Cleaning business churn (high business failure rate) | Medium | Medium | Target businesses 2+ years old; they have the scheduling problem LTV is worth investing in |
| Workyard or CrewTracks pivots to cleaning | Low | Low | Construction-centric brands poorly positioned to pivot; different language, features, pricing |

---

*PRD completed: 2026-11-29. Based on Product Brief completed 2026-11-29, market research dated 2026-11-28, and shortlisted idea first identified 2026-11-25.*
