---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/crew-scheduling-job-centric.md
  - _bmad-output/planning-artifacts/research/market-research-crew-scheduling-job-centric.md
workflowType: 'product-brief'
lastStep: 6
date: '2026-11-29'
author: Root
---

# Product Brief: JobCrew — Crew Scheduling Built Around Jobs

---

## Executive Summary

**JobCrew** is the first crew scheduling tool built around jobs — not employee shifts — for small service businesses. It solves a specific, validated gap: when you create a job and assign a crew, you should immediately see what that crew will cost in labor before you dispatch. No tool under $150/month does this today.

The problem was surfaced by a direct Reddit product request ("I've been looking for a scheduling app built around jobs/projects instead of employee shifts, and I'm surprised I'm not finding many options") and has been validated across four industries — residential cleaning, landscaping, HVAC, and general contracting — over five weeks of monitoring. The competitor map confirms the gap: Jobber ($100M+ ARR) is job-centric but blind to labor cost per job; Deputy/When I Work are shift-centric and irrelevant to field dispatch; ServiceTitan solves it but starts at $245/technician/month, pricing out 85%+ of the market.

The opportunity is to build a simple, mobile-first tool where the entire UX flows from a single primary object — the **job** — and where every owner sees "this job will cost $X in labor" before they send the crew. Launch on AppSumo at $199 LTD targeting residential cleaning (Year 1), expand to landscaping (Year 2), then HVAC and GC.

**Market context:** U.S. FSM software market $3.1B in 2026 growing at 15.6% CAGR. The 1–20 employee service business segment is 85–90% under-digitized. No strong FSM competitor has launched on AppSumo in 2024–2026.

---

## Core Vision

### Problem Statement

Small service businesses — cleaning companies, landscaping crews, HVAC shops, general contractors — work in **jobs**, not shifts. A cleaning company dispatches a 3-person crew to a specific house for a specific number of hours. A landscaping company sends a 2-truck crew to a commercial property for half a day. The job is the atomic unit of their business.

But every scheduling tool is built around employees and time slots. When an owner opens Deputy, When I Work, or even Jobber, the first question the software asks is: "Who is working when?" — not "What job needs to get done, and what will it cost to send a crew?"

The result: service business owners are flying blind on labor cost. They quote a client $350 for a cleaning job, dispatch a 3-cleaner crew for 4 hours, and only discover at payroll time that labor cost was $180 — a 51% labor margin. If they'd known before dispatch, they might have adjusted scope, pricing, or crew composition. They didn't know. The tool didn't tell them.

This is the problem: **the scheduling workflow doesn't surface the cost decision at the moment it needs to be made — before you send the crew.**

### Problem Impact

- **Financial:** Labor is 30–50% of a service job's cost. A single miscalculated job can eliminate the margin on 3–5 profitable jobs. At scale (100 jobs/month), unchecked labor creep can destroy a business.
- **Operational:** Owners on WhatsApp + notebooks + Excel (confirmed by a 4-person HVAC shop still running this way in 2026) waste 2–4 hours/week on scheduling coordination that software could automate.
- **Emotional:** "I'm surprised I'm not finding many options" — the buyer already searched. The frustration of the unmet search is itself a sales signal.
- **Scale blocker:** The absence of a job-centric labor visibility tool is what keeps many service businesses from scaling past 2–3 crews, because coordination chaos and margin opacity compound at every new crew added.

### Why Existing Solutions Fall Short

| Tool | Failure Mode |
|------|-------------|
| **Deputy / When I Work / Homebase** | Shift-centric paradigm: know who is working 9–5, not what job costs to run |
| **Jobber** | Job-centric UX but zero labor cost visibility — it knows who is scheduled, not what it costs |
| **Housecall Pro** | No pre-dispatch labor cost preview; mobile app degraded post-PE acquisition |
| **YardBook / ZenMaid / Maidily** | Scheduling and invoicing but no labor cost per job in the scheduling workflow |
| **LMN** | Closest competitor — real job costing — but $297–$648/month and 30–60 day onboarding, priced out of reach for 1–5 crew businesses |
| **ServiceTitan** | Solves the problem perfectly, starts at $245/technician/month ($29K–$60K/year for 10 people) |
| **Workyard** | Tracks labor cost per job *after the fact*, not as a pre-dispatch estimate; construction-centric |
| **Connecteam** | Best flat-rate team pricing, but no job dispatch, no customer records — wrong paradigm entirely |

The common failure across all tools under $150/month: they were designed for businesses where the **employee** is the primary scheduling object (restaurants, retail, office). Service businesses need the **job** to be the primary scheduling object.

### Proposed Solution

**JobCrew** — a job-centric crew scheduling tool for service businesses with a single core workflow:

1. **Create a job** — client name, address, service type, estimated hours, crew role requirements
2. **Assign crew** — drag crew members onto the job card; see the crew composition
3. **See the labor cost estimate** — instantly: "This job will cost $147 in labor at current hourly rates"
4. **Dispatch** — crew receives job on mobile, starts time clock on arrival
5. **Track actuals** — when the job closes, see: estimated $147 / actual $163 / margin delta $16

This is the entire core loop. Everything else is secondary.

**The key insight:** the labor cost estimate is not a finance feature. It is a scheduling feature. It needs to be in the scheduling workflow — visible at the moment the owner is deciding which crew to send, not buried in a reports tab they open once a month.

### Key Differentiators

1. **Pre-dispatch labor cost visibility** — the only tool under $150/month that shows estimated crew cost before dispatch, as part of the scheduling action itself
2. **Job-first UX paradigm** — the entire interface is built around jobs as the primary object; crew members are assigned *to jobs*, not the other way around
3. **Flat-rate crew pricing** — unlimited crew members at $49–$79/month vs. per-user pricing that penalizes growing teams
4. **Residential cleaning focus (Year 1)** — purpose-built for the cleaning vertical with recurring job management, cleaner-to-job assignment, and service-type templates; not a generalist FSM trying to serve every trade
5. **15-minute setup** — functional within one session, no implementation consultant required; direct counter-positioning to ServiceTitan and LMN
6. **LTD launch vehicle** — $199 one-time on AppSumo as acquisition and social proof strategy in a category where no strong FSM competitor has launched on AppSumo since 2024

---

## Target Users

### Primary Users

#### Persona 1: Maria — Residential Cleaning Company Owner

**Background:** Maria runs a 6-cleaner residential cleaning business in a mid-size city. She started solo 4 years ago, now has 3 2-person teams and handles roughly 25 jobs per week. She does all her own scheduling, payroll, and client communication. She uses a Google Calendar for scheduling, Venmo for some client payments, and a notebook to track who went where.

**Daily Reality:** Every Sunday evening Maria blocks 90 minutes to plan the week. She texts her 6 cleaners to confirm availability, then manually assigns them to client jobs based on memory and availability. She doesn't know what any given job costs in labor until she runs payroll Friday — by which point it's too late to adjust anything.

**Core Pain:**
- Three times in the past year she's had a profitable-looking month end up break-even because one crew had three overtime days she didn't see coming
- She quoted a 5-hour deep clean at $280, sent two experienced cleaners (her highest-paid), and realized afterward that labor alone was $160 — a 57% labor rate before supplies, gas, or overhead
- She tried Jobber for two months. The scheduling was fine, but it didn't help her understand job margin

**What Success Looks Like for Maria:**
- She opens the app, creates a job for a new deep-clean client, assigns two cleaners, and immediately sees "$140 estimated labor" alongside the $280 quote — instant sanity check
- End of week, she glances at the actuals vs. estimates dashboard and sees that her Monday crew came in 20 minutes over on three jobs — she knows to have a conversation
- She hasn't touched a spreadsheet for scheduling in three months

**Aha Moment:** The first time she assigns a crew and sees the labor estimate in the same workflow — not in a separate report, right there on the job card.

---

#### Persona 2: Derek — Landscaping Crew Operator

**Background:** Derek runs a landscaping business with 2 trucks, 5 crew members, and a mix of weekly maintenance contracts and one-time project work. His peak season is March–October; in winter he does snow removal with the same crew. He's been in business 8 years and graduated from paper to YardBook 2 years ago.

**Daily Reality:** YardBook handles invoicing and basic scheduling but Derek has no visibility into labor cost per job. For his weekly maintenance clients he knows roughly what each route costs, but for project jobs — landscape installs, cleanups, aerations — he prices by gut feeling and finds out if he was right when he pays crew at the end of the week.

**Core Pain:**
- He took on a large spring cleanup job last year, dispatched his full crew for two days, and discovered he'd made $80 on a $1,200 job after labor
- His YardBook plan doesn't distinguish between his two lead crew members ($22/hr) and three assistants ($16/hr) — he has no way to see what different crew compositions cost on the same job
- LMN was recommended by his supplier but at $297/month he'd need to convert 10 new clients just to break even on the software

**What Success Looks Like for Derek:**
- When creating a job for a new landscape install estimate, he selects his crew composition and sees "2 leads + 2 assistants × 8 hours = $560 estimated labor" before he even sets a price
- He can run his same weekly route with less experienced crew on slower weeks and immediately see the labor savings

---

#### Persona 3: Tony — 4-Person HVAC Shop Owner

**Background:** Tony runs a 4-technician HVAC shop. Currently coordinates everything via WhatsApp group, a wall calendar, and Excel for tracking job costs. He's aware there's better software available but "nothing fits our workflow" — he's tried Housecall Pro and found the scheduling didn't match how he thinks about his day (jobs first, not calendar slots first).

**Core Pain:**
- When he dispatches 2 technicians to a commercial replacement job, he has no tool that immediately shows him what that 2-person crew costs per hour versus the flat-rate price he quoted
- Payroll surprises at month end are chronic — he estimates hours on bids and doesn't track actuals until the final invoice

**What Success Looks Like for Tony:**
- Create a "commercial RTU replacement" job, assign his two senior techs, and see "estimated labor: $480" on a job he quoted at $1,200 — immediate margin confirmation
- Weekly summary showing which jobs came in under/over estimate so he can refine his quoting

---

### Secondary Users

**Crew members (field workers):** Use the mobile app to receive jobs, start/stop time clocks, and document job completion (photos). They are not buyers and don't see financial data — just their schedule and job details. Their UX needs to be dead simple (1-tap job start, 1-tap job complete).

**Bookkeepers / office admins (in slightly larger shops):** May access reports for payroll processing. Need the actuals export and QuickBooks sync. This is a post-MVP consideration but should be designed for from the beginning.

**Prospective buyers (evaluating the product):** A distinct interaction pattern — they will find the tool on AppSumo, G2, or via Reddit. The discovery experience should include a demo with pre-populated sample data (a cleaning company with 3 jobs already in the system) so they can see the labor cost preview before they create an account.

### User Journey

#### Maria's Journey (Primary Acquisition Path)

**Discovery:** Maria searches "cleaning business scheduling software" on Google. Finds a G2 comparison listing JobCrew alongside ZenMaid. The callout "shows labor cost before you dispatch" appears in the JobCrew description — ZenMaid doesn't have this. She clicks through.

**Onboarding (Day 1):** Signs up for free trial. The first screen asks: "What kind of service business?" She selects "Cleaning." The app pre-populates with cleaning-specific job types (regular clean, deep clean, move-out clean) and example hourly rates. Within 10 minutes she has: her 6 cleaners entered with hourly rates, 3 recurring clients added, and her first week's jobs created. She sees the labor cost estimates for the first time — one job is immediately flagged as a low-margin assignment because she'd put her two most expensive cleaners on a basic 2-hour recurring.

**Core Usage (Week 1–4):** Schedules all jobs through the app. Dispatches via mobile. Crew clocks in and out per job. By end of week 1 she has her first actuals vs. estimates comparison. She's $23 over on one job — immediately understands why (a client added an extra bathroom mid-job).

**Aha Moment (Day 7–10):** She adjusts crew composition on a job she was about to dispatch — swaps one senior cleaner for a junior — saves $28 in estimated labor. This is the moment she tells another cleaning business owner at a local networking event.

**Long-term (Month 2+):** App becomes the backbone of her Sunday planning session. She's down from 90 minutes to 30 minutes. She has 8 weeks of historical actuals data and uses it to tighten her quoting.

**Conversion Decision:** Trial expires at 14 days. She converts to $49/month because the app paid for itself in 3 weeks of avoided labor overages.

---

## Success Metrics

### User Success Metrics

The fundamental measure of user success for JobCrew is whether owners are making better labor cost decisions because of the product. This translates into specific behaviors:

| Metric | Definition | Target |
|--------|-----------|--------|
| **Labor estimate viewed before dispatch** | % of dispatched jobs where owner viewed the cost estimate before sending crew | >80% by Month 3 |
| **Actuals vs. estimates checked weekly** | % of active users who view the weekly comparison report at least once | >60% by Month 2 |
| **Jobs created per active user/month** | Proxy for primary workflow adoption | 20+ jobs/user/month by Month 3 |
| **Crew clock-in rate** | % of dispatched jobs where at least one crew member clocks in via mobile | >70% by Month 2 |
| **Churn from active users** | Monthly churn for users who've created 10+ jobs | <3%/month |
| **Time-to-first-value** | Time from signup to first labor estimate viewed | <15 minutes |

**The North Star metric:** "Labor estimate viewed before dispatch rate." If owners are consistently seeing the cost estimate before they send the crew, the product is working as designed. Everything else follows.

### Business Objectives

**Month 3:**
- 300+ AppSumo LTD buyers acquired
- 100+ monthly active users (jobs being created weekly)
- 50+ G2/Capterra reviews averaging 4.5+
- Product-market fit signal: at least 40% of active users rate "very disappointed if product went away" (Sean Ellis survey)

**Month 6:**
- 500 LTD buyers
- 75 paying SaaS subscribers at $49–$79/month
- $4,500 MRR
- NPS > 40

**Month 12:**
- 300 paying SaaS subscribers
- $21,000 MRR ($252K ARR)
- Churn below 5%/month
- Expansion to landscaping vertical underway (product-ready)
- 150+ G2 reviews, 4.6+ average

**Year 3 target:**
- 5,000 paying customers at average $70/month = $4.2M ARR
- Presence across cleaning, landscaping, and one additional vertical

### Key Performance Indicators

**Acquisition:**
- AppSumo LTD buyers: 500 by Month 6
- Organic search trials/month: 150+ by Month 6 (from G2/Capterra reviews + SEO)
- Reddit referral trials: tracked via UTM; target 20+ trials/month from community posts

**Activation:**
- Completed onboarding (crew entered, 1 job created, 1 labor estimate viewed): >65% of signups
- Time-to-first-job-created: <10 minutes median
- Trials who invite at least one crew member: >50%

**Retention:**
- Month 1 → Month 2 retention: >70%
- Month 2 → Month 3 retention: >80% (after the first month habit is set)
- Weekly job creation per user: steady or growing (decay signals disengagement)

**Revenue:**
- Trial-to-paid conversion: >25%
- LTD-to-SaaS upgrade rate (for advanced features): >15% over 12 months
- Average Revenue Per User: $65/month (mix of $49 and $79 plans)

**Social proof:**
- AppSumo reviews: 4.5+ from 200+ reviews by Month 6
- G2 reviews: 50+ by Month 6, 150+ by Month 12
- Net Promoter Score: >40 by Month 6

---

## MVP Scope

### Core Features

The MVP must enable the complete core loop: **create job → assign crew → see labor estimate → dispatch → track actuals**. Everything that doesn't directly enable this loop is out of scope for MVP.

**1. Job Management**
- Create job: client name, address, service type (cleaning-specific: regular clean, deep clean, move-out clean), estimated duration (hours + minutes)
- Edit and delete jobs
- Recurring jobs: weekly and biweekly schedule with auto-creation
- Job status: Scheduled → Dispatched → In Progress → Completed
- Job card shows: client, date/time, assigned crew, estimated labor cost (auto-calculated)

**2. Crew Management**
- Add crew members: name, role, hourly rate
- Assign one or more crew members to a job
- Pre-dispatch labor cost estimate: auto-calculated as sum(crew member hourly rates × estimated job duration)
- Simple crew capacity view: weekly hours scheduled vs. estimated available

**3. Mobile Dispatch and Time Tracking**
- Mobile app (iOS + Android) for crew members
- Job arrives on crew member's phone when dispatched
- 1-tap "Start Job" (clock in), 1-tap "Complete Job" (clock out)
- Photo capture at job start (proof of arrival)
- Crew member sees: client name, address, job type, scheduled time

**4. Actuals vs. Estimates**
- After job completion: actual hours worked (from time clock) vs. estimated hours
- Actual labor cost vs. estimated labor cost
- Per-job margin delta displayed on completed job card
- Weekly summary: total estimated labor vs. total actual labor across all jobs

**5. Basic Client Records**
- Client name, address, phone, email
- Job history per client
- Notes field per client

**6. Simple Scheduling View**
- Weekly calendar view showing all jobs by day
- Color-coded by crew or by job status
- Drag-and-drop rescheduling

**7. Owner Web App + Crew Mobile App**
- Owner web app: full job creation, crew management, scheduling, reports
- Crew mobile app: job receipt, time clock, photo capture — no access to financial data

**Tech stack recommendation:** React (web), React Native (mobile), Node.js/PostgreSQL backend. Progressive Web App acceptable for MVP to accelerate launch; native apps for iOS/Android by Month 3.

### Out of Scope for MVP

The following are explicitly deferred to post-MVP:

| Feature | Why Deferred |
|---------|-------------|
| **Invoicing / billing** | Owners can use existing tools (QuickBooks, Square); adding invoicing adds 4–6 weeks and shifts the product to generalist FSM territory |
| **QuickBooks / accounting integration** | Important but not blocking core value; Month 4–5 |
| **Customer notification / SMS** | Nice-to-have; crew dispatch is the owner's current flow |
| **Route optimization** | Multi-stop route planning is a Phase 2 feature for landscaping expansion |
| **Payroll export** | Phase 2; actuals export to CSV covers the gap for MVP |
| **Customer self-service booking portal** | Customer-facing feature; the product is owner/crew-facing in MVP |
| **Multi-location support** | Phase 2 for businesses with 2+ locations |
| **Landscaping / HVAC vertical templates** | Phase 2; cleaning is Year 1 vertical |
| **AI scheduling suggestions** | Phase 3 |
| **Subcontractor management** | Out of scope for cleaning/landscaping target |

**Non-negotiables that are NOT out of scope:** The mobile crew app is not optional — if crew members can't receive jobs and clock in on their phones, the actuals vs. estimates feature has no data. Mobile is in MVP.

### MVP Success Criteria

The MVP phase ends when any two of the following are true:

1. **40% PMF signal:** In a Sean Ellis survey of users who've created 10+ jobs, 40%+ say they'd be "very disappointed" if the product went away
2. **Retention threshold:** Month 2 retention exceeds 70% among users who completed onboarding
3. **Labor estimate adoption:** 80%+ of dispatched jobs have the labor estimate viewed before dispatch
4. **Review velocity:** 50+ G2 or Capterra reviews averaging 4.5+
5. **Revenue signal:** 50+ paying SaaS subscribers (post-AppSumo launch)

When MVP success criteria are met, expand scope to landscaping vertical and QuickBooks integration.

### Future Vision

**Phase 2 (Months 6–12): Depth + Second Vertical**
- QuickBooks and Xero integration (actuals export, invoice sync)
- Landscaping vertical: route planning, recurring maintenance contracts, seasonal job types, YardBook migration guide
- Payroll export (CSV → ADP/Gusto compatible format)
- Customer SMS notifications (auto-send "your crew is on the way")
- Flat-rate pricebook (for HVAC expansion: pre-built job templates with standard labor hours by job type)

**Phase 3 (Months 12–24): Intelligence Layer**
- AI crew recommendations: "Based on job type and historical actuals, we recommend crew composition X to hit your target margin"
- Demand forecasting: "You have 12% capacity available next week based on current bookings"
- Dynamic pricing guidance: "Your average labor rate on deep cleans has increased 8% — your quoted price may be below market"
- HVAC vertical: service agreement management, maintenance contracts, dispatch board with technician skill matching

**Phase 4 (Years 2–3): Platform**
- Multi-vertical expansion: pest control, pool service, pressure washing
- Multi-location support (franchise and multi-site operators)
- Customer portal: online booking, payment, job history
- Marketplace / referral network: match owners with vetted subcontractors
- Potential acquisition target: Jobber, ServiceTitan, or PE-backed roll-up at $5–$15M ARR

**Long-term moat:** The job-centric data model — where every job has estimated labor, actual labor, margin delta, and crew composition — creates a proprietary dataset that enables AI-driven labor cost prediction, quoting optimization, and crew efficiency benchmarking. This dataset is impossible for shift-centric tools to replicate without a fundamental architecture rethink. It is the unfair advantage that compounds with every job created.

---

## Competitive Positioning Summary

**Tagline options:**
- "Know what the job costs before you send the crew."
- "Job scheduling with the labor cost built in."
- "The only scheduling app built around jobs, not shifts."

**Primary positioning:** Against Jobber for cleaning businesses. Jobber is the benchmark that buyers know. The campaign is: "Jobber shows you *who* is working. JobCrew shows you *what it costs* — before you dispatch."

**Secondary positioning:** Against spreadsheets and WhatsApp. For businesses that have never tried software, the positioning is simpler: "Replace your notebook and group chat with a tool that shows you if each job is profitable before the crew leaves."

**AppSumo positioning:** "The crew scheduling app that shows your labor cost before dispatch — finally. $199 one-time, unlimited crew members, built for cleaning businesses." No existing FSM tool on AppSumo owns this angle. The category is uncontested.

---

## Go-to-Market Summary

**Launch vehicle:** AppSumo ($199 LTD, 3 crew seats; $299 LTD, unlimited crew)

**Target vertical at launch:** Residential cleaning businesses (1–10 cleaners)

**Acquisition channels:**
1. AppSumo organic discovery (category browse, search for "scheduling")
2. Reddit: r/smallbusiness, r/housekeeping, r/cleaningbusiness — genuine participation + product mention when relevant
3. Facebook Groups: "Cleaning Business Owners" (50K+ members) and similar
4. G2 / Capterra review pages (long-term organic SEO)
5. YouTube: free demo access for cleaning business content creators in exchange for genuine reviews

**Review goal:** 50 G2 reviews and 50 Capterra reviews within 6 months. These drive organic discovery from "cleaning business software" and "crew scheduling software" searches.

**MRR transition:** AppSumo LTD buyers grandfathered for life on core features. SaaS pricing ($49/$79/$129/month) for new signups starting Month 3. LTD acts as social proof engine and customer acquisition, not primary revenue.

---

## Risk Summary

| Risk | Probability | Impact | Mitigation |
|------|-----------|--------|-----------|
| Jobber adds pre-dispatch labor cost preview | Medium (12–24 months) | High | Move fast; build community and reviews before incumbents respond; Jobber would need to rework core UX, not just add a field |
| MVP scope creep (invoicing, integrations) | High | Medium | Strict MVP scope gates; defer everything not in the core loop |
| AppSumo LTD buyers don't convert to SaaS | Medium | Low | LTD goal is reviews and word-of-mouth, not primary revenue; design LTD to include core but gate advanced features |
| Mobile app quality delays launch | Medium | High | Launch with responsive PWA; native app by Month 3; don't block AppSumo launch on native app approval |
| Cleaning business churn (high business failure rate) | Medium | Medium | Target businesses 2+ years old; they have the scheduling problem LTV is worth investing in |
| Workyard or CrewTracks pivots to cleaning | Low | Low | Construction-centric brands are poorly positioned to pivot; cleaning vertical requires different language, features, pricing |

---

*Product Brief completed: 2026-11-29. Based on market research dated 2026-11-28 and shortlisted idea first identified 2026-11-25.*
