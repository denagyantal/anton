---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments:
  - ideas/shortlisted/google-lsa-attribution-crm.md
  - _bmad-output/planning-artifacts/market-research-home-service-google-lsa-crm.md
workflowType: 'product-brief'
lastStep: 5
project_name: home-service-google-lsa-crm
author: Root
date: '2026-12-24'
---

# Product Brief: Home Service CRM with Google LSA Integration

---

## Executive Summary

**LSADesk** is the first CRM built specifically for home service businesses (HVAC, plumbing, pest control, carpet cleaning) with native Google Local Service Ads integration — connecting LSA spend directly to booked jobs and paid invoices, providing the ROAS visibility these businesses have never had.

Home service businesses collectively spend billions on Google LSA, yet no major field service management (FSM) tool offers first-class LSA attribution at SMB price points. Jobber has 100,000+ customers and cannot tell a plumber whether their $3,000/month LSA budget is producing ROI. Housecall Pro cannot even distinguish between a paid LSA booking and a free organic booking. ServiceTitan has the right integration but prices it at $5,000–$15,000/month — exclusively for enterprise shops with 25+ technicians.

The 1–10 truck home service operation spending $1,000–$10,000/month on LSA has zero confident answer to: "Is LSA making us money?" LSADesk answers that question.

Validated by real-world proof: a carpet cleaning company founder built this exact tool for his father's business and approached 3x ROAS (HN, Nov 2026). Google's July 2024 deprecation of manual lead disputes, combined with their August 2026 migration of LSA into Performance Max campaigns, has created acute new pain with no tool addressing it. The market window is now.

**Pricing:** $79/month Core · $149/month Pro · $299/month Agency  
**LTD:** $199 Core · $299 Pro (AppSumo launch)  
**MVP Build Time:** 4–6 weeks  
**Target SOM:** 2,000–5,000 customers in Year 1–2 = $1.4M–$6M ARR  
**Verdict:** BUILD — Tier 1 Strong Opportunity (87/105 evaluation score)

---

## Core Vision

### Problem Statement

Google Local Service Ads is now the dominant paid lead source for home service businesses — HVAC, plumbing, pest control, carpet cleaning, and similar trades. Adoption has tripled from 28% to ~70% among contractors since 2022, with businesses spending an average of $7,768 per period on LSA. Yet no major FSM or CRM platform connects this spend to actual business outcomes.

The core problem is a data gap: Google's LSA platform reports leads and spend in isolation, while CRMs track jobs and revenue in isolation. The wire between them — LSA lead → booked job → invoice amount → paid status — is missing by default. The result is that a plumbing company spending $3,000/month on LSA has zero confident answer to: "Is this working?"

**Two compounding acute problems make this urgent today:**

1. **Google deprecated manual lead disputes in July 2024.** The "Dispute Lead" button is gone. Businesses that previously recovered credits for fraudulent or out-of-area leads now have no manual recourse — only an opaque automated system that returns ~6–7% credits with no visibility into the logic. Lead quality has declined significantly, fraud complaints dominate home services PPC discussion in 2026, and businesses have no feedback loop.

2. **Google is migrating LSA into Performance Max (August 2026).** Standalone LSA tools face platform disruption. Attribution challenges deepen as LSA data flows into PMax's broader reporting structure. Businesses need CRM-level integration to maintain attribution continuity through this shift.

### Problem Impact

The attribution gap has real financial consequences:

- A business spending $3,000/month on LSA with no attribution may be canceling a profitable channel (cost: potentially $200K+ in revenue over 12 months) or continuing to spend on an unprofitable one
- Average cost per booked job via LSA is $168 for home services; without tracking, businesses can't tell which job types drive the best return
- HVAC has 9.55x closed ROAS on LSA — the number is extraordinary, but businesses don't know it without attribution tooling
- The dispute gap alone costs businesses ~$210/month in unrecovered credits on a typical $3,000/month LSA budget
- 15%+ discrepancy is common between ad platform conversion data and CRM closed-won records; businesses making spend decisions on bad data are systematically miscalibrating their marketing

**Emotional impact:** Home service owners are pragmatic, ROI-driven people who have been burned by marketing agencies and expensive tools that "never worked." The inability to answer "is this working?" creates distrust in their biggest lead channel, leading to both under-investment (canceling profitable LSA) and over-investment (continuing unprofitable spend). Both are expensive.

### Why Existing Solutions Fall Short

**Jobber (100,000+ customers, ~38% market share):**  
Has a Google LSA integration but records lead source at "Google" channel level only — no LSA vs. organic differentiation. Zero LSA spend visibility, zero ROAS tracking, zero cost-per-job attribution. The world's largest residential home service CRM cannot tell a plumber whether their LSA budget is working.

**Housecall Pro (45,000+ businesses):**  
Since January 2025, paid LSA bookings and free "Reserve with Google" bookings are indistinguishable in the platform. A business may be paying $57/lead when they think they're getting free bookings. No ROAS tracking, no spend data.

**ServiceTitan (8,000 customers, $1.1B revenue):**  
Has the right integration via Marketing Pro add-on — full LSA attribution, call tracking, revenue tie-in. But priced at $5,000–$15,000/month for enterprise shops. Their 8,000 customers represent the top 2.7% of the 295,000-establishment TAM. The 97.3% that needs it most is excluded.

**Standalone LSA tools (LSArespond, LSA Escale, Olly Olly):**  
LSArespond has 2,000+ users at $19/month proving willingness to pay — but it provides automation (autoresponders, missed-call texts) without a CRM or attribution layer. It doesn't connect LSA leads to job revenue. Now facing platform risk from the PMax migration. These tools validated the market but left the core need unsolved.

**Root cause of all gaps:** The major FSMs are building generic job management platforms with LSA as an afterthought. Standalone LSA tools are automation tools, not attribution platforms. Nobody has built a CRM with LSA ROAS tracking as the core value proposition at SMB pricing.

### Proposed Solution

LSADesk is a CRM for home service businesses built around one core capability: connecting Google LSA spend to booked jobs and paid revenue.

The product connects to the Google LSA API directly (and Google Ads API for the PMax migration), pulls every lead into a native CRM, tracks that lead through the job lifecycle, and calculates the number that actually matters to a business owner: **cost per closed job, by job type, by service area**.

A plumbing company using LSADesk sees: "Your emergency drain jobs from LSA cost $89 each to acquire and produce $340 average revenue. Your HVAC tune-up jobs from LSA cost $168 each but produce $1,400 average revenue when they convert to replacements. LSA is driving 71% of your most profitable job type."

That dashboard justifies $79/month instantly — and creates stickiness as attribution history builds. Switching costs rise every month.

The second capability layer — credit monitoring and LSA dispute management — monitors automated credit cycles, surfaces missed credits, and provides structured feedback to Google's Lead Feedback Survey. At $168/booked job × 7% credit recovery rate × $3,000/month spend, this feature recovers more than the subscription cost monthly.

**The product is a CRM, but the buyer's first need is the ROAS dashboard.** The CRM is what they discover after the ROAS hook lands.

### Key Differentiators

**1. Cost-Per-Closed-Job (not cost-per-lead)**  
Every competitor that shows LSA metrics shows cost-per-lead. Home service owners don't think in leads — they think in booked jobs and invoiced revenue. Showing "your HVAC tune-up leads from LSA cost $51 each, your replacement jobs from LSA cost $51 each but generate $1,400 each" is a category-different insight. This requires connecting the LSA API to the CRM job/invoice record — which no current tool does.

**2. First-class LSA API + PMax bridge**  
Being one of the first CRMs to integrate the Google LSA API (not a workaround) is a durable technical advantage. The PMax migration makes this more valuable, not less — as standalone LSA tools face platform risk, LSADesk's CRM integration continues to work through the transition.

**3. SMB-native pricing and UX**  
ServiceTitan has the right integration but prices it into enterprise territory. LSADesk is designed for the 1–10 truck shop: simple setup, mobile-accessible, priced at $79–$149/month, with an LTD tier for one-time buyers.

**4. LSA credit recovery automation**  
Google's removal of manual disputes created an acute new pain. LSADesk's automated credit monitoring and Lead Feedback Survey submission addresses this directly — turning a manual, opaque process into an automated one with visibility into recovery rates.

**5. Timing advantage: LSA-to-PMax migration**  
Google's August 2026 PMax migration is disrupting pure LSA tools. LSADesk launches as the "attribution platform that works with LSA and PMax" — capturing the uncertainty in the market and converting LSArespond's 2,000+ users who need a stable, forward-compatible platform.

---

## Target Users

### Primary Users

#### Persona 1: "The Scaling Operator" — Mike, HVAC Business Owner

**Background:**  
Mike owns a 3-truck HVAC operation in suburban Texas. He's been in business 8 years, started as a technician, and now handles all marketing decisions personally. Revenue is around $850K/year. He handles dispatching via phone or a basic job board in Jobber, tracks his finances in QuickBooks, and recently started spending $2,500/month on Google LSA after his marketing agency convinced him it was "the best channel for HVAC right now."

**Current situation:**  
Mike logs into the Google LSA dashboard occasionally and sees the number of leads and total spend. He can't connect any of this to his Jobber data or QuickBooks. When he tries to evaluate LSA performance, he ends up doing a manual count: "I think 12 of the 40 jobs last month came from LSA... but I'm not sure about these other 5." He's been meaning to build a spreadsheet but hasn't.

**Pain points:**
- Can't answer "is LSA making me money?" with confidence
- Suspects some of his LSA leads are spam or out-of-area but has no way to verify or reclaim credits
- Doesn't know if his tune-up jobs (high volume, low margin) or his replacement jobs (low volume, high margin) are what LSA is actually driving
- Spends 30+ minutes each month manually trying to reconcile LSA spend with job revenue

**What success looks like for Mike:**  
"I can log in on Monday morning and see exactly what LSA cost me last month, what it brought in, and whether the mix of job types makes sense. If I see tune-ups cost $50 each but replacements from the same leads cost $200 each with $1,400 average revenue, that changes my whole LSA strategy."

**Discovery path:**  
Facebook Group ("Google Local Services Ads for Home Service Businesses"), YouTube ("how to track Google LSA ROI"), or a peer recommendation in a local HVAC owners' Slack group.

**Decision trigger:**  
Looks at his LSA spend one month and realizes he's completely guessing. Searches Google, finds a comparison of LSA tracking tools, sees LSADesk's "cost-per-closed-job" framing, signs up for a trial.

**Value moment:**  
Within the first week, connects his Jobber account, LSA API pulls in 3 months of historical leads, and Mike sees for the first time that his replacement jobs are driving 8x ROAS while his tune-up jobs are barely breaking even on LSA. He immediately reallocates budget toward replacement-focused keywords.

---

#### Persona 2: "The Niche Operator" — Dave, Carpet Cleaning Business Owner

**Background:**  
Dave runs a 2-truck carpet cleaning operation in Michigan. His father started the business; Dave took over 4 years ago. He's similar to the Crewbird founder's father — the archetype that validated this whole product thesis. Revenue: ~$180K/year. LSA is his only paid channel; he spends $800–$1,200/month. He uses a mix of Google Calendar, Square, and spreadsheets.

**Current situation:**  
Dave has no CRM. He tracks jobs in a spreadsheet. He checks LSA spend weekly and compares it to bookings manually. He's heard that some people are getting bad leads that Google still charges for but has no idea how to dispute them.

**Pain points:**
- Zero connection between LSA spend and revenue
- Paying for leads that are out-of-area or clearly spam with no recourse
- Considers his spreadsheet setup "functional but terrible"
- Sees bigger competitors using tools he can't afford (ServiceTitan) or tools that don't connect to LSA (Jobber at $119/mo doesn't feel worth it without attribution)

**What success looks like for Dave:**  
"I want something simple. Connect my LSA, see what it costs per booking, see if the numbers make sense. And if I'm getting billed for leads that are garbage, I want that caught automatically."

**Value moment:**  
Signs up for the Core tier at $79/month (or $199 LTD on AppSumo). Within one day, LSA leads are flowing into the CRM automatically. Dave can mark a job as booked, complete, and paid — and immediately sees his real cost-per-booked-carpet-cleaning-job for the first time. Discovers 3 of his last 15 LSA leads were from out-of-state area codes; LSADesk flags these and submits Lead Feedback automatically.

---

### Secondary Users

#### Persona 3: "The Growth-Mode Shop" — Jennifer, Plumbing Operations Manager

**Background:**  
Jennifer manages operations for a 10-truck plumbing company in the mid-Atlantic. The owner, Tom, hired her specifically to bring systems to what had been a chaotic operation. The company uses ServiceTitan but only the base tier — Tom looked at Marketing Pro ($400+/month add-on) and decided it wasn't worth it. Jennifer spends several hours each month trying to manually reconcile the Google LSA dashboard with ServiceTitan's job list.

**Pain points:**
- Has the technical aptitude to use a more advanced tool but is blocked by ServiceTitan's enterprise pricing for attribution
- Needs to report to Tom monthly on "LSA ROI by service area" and currently does it manually in a spreadsheet
- Suspects they're over-investing in LSA in two service areas and under-investing in one — but can't prove it without attribution by area

**Value for LSADesk:**  
Jennifer represents the integration opportunity — she might use LSADesk as an attribution layer that syncs with ServiceTitan, rather than as a full CRM replacement. The Agency tier ($299/month) or a ServiceTitan connector integration would serve her.

---

#### Persona 4: "The Marketing Agency Account Manager" — Sarah, Local Services Agency

**Background:**  
Sarah manages LSA accounts for 8–12 home service businesses at a regional digital marketing agency. She needs LSA reporting dashboards she can share with clients, multi-account management, and evidence of ROI to justify her agency's retainer.

**Value for LSADesk:**  
The Agency tier ($299/month) with multi-location rollup and client reporting addresses Sarah's needs. She's also a multiplier — if she adopts LSADesk for client management, she might bring 10+ businesses onto the platform.

---

### User Journey

#### Primary Journey: Mike (Scaling Operator)

**Discovery:**  
Sees a Facebook post in "Google Local Services Ads for Home Service Businesses" group: "Finally know if your LSA budget is actually working." Clicks through to LSADesk landing page.

**Landing page experience:**  
Headline: "Finally know if your Google LSA budget is actually working." Hero visual: a dashboard showing "LSA Cost Per Closed Job by Job Type." Mike immediately recognizes this as the view he's been trying to build in a spreadsheet for 2 years.

**Trial / Signup:**  
Signs up for a 14-day free trial. Connects his Google LSA account via OAuth (3-click flow). Connects his Jobber account via OAuth. LSADesk pulls in 90 days of historical LSA leads automatically.

**First-week aha moment:**  
LSADesk shows Mike a job type breakdown for the first time. His HVAC replacement jobs have an 11x ROAS; his tune-up seasonal specials have a 1.8x ROAS. He immediately pauses the tune-up campaign and reallocates to replacement-focused keywords. This is the moment he decides to pay.

**Core usage pattern:**  
Checks the ROAS dashboard every Monday (5 minutes). Marks jobs as booked/complete/paid directly in LSADesk (or via Jobber sync). Reviews the weekly credit recovery report to see if any fraudulent leads were automatically flagged.

**Long-term retention:**  
Attribution history is sticky. After 6 months, Mike has seasonal ROAS data, service area breakdowns, and technician-level close rates from LSA leads. This data is irreplaceable. Switching costs are extremely high.

**Referral:**  
Mike mentions LSADesk in his local HVAC owners' group and to 2 peers he knows are frustrated with Jobber's lack of attribution. Each referral comes in with high conversion intent because they've seen the ROAS dashboard framing from a trusted peer.

---

## Success Metrics

### User Success Metrics

**Primary user success indicator: "ROAS dashboard used within first 7 days"**  
The core value proposition is delivering ROAS visibility. If a user connects their LSA account and CRM, sees their cost-per-closed-job data, and returns within 7 days to check it again — they have experienced the product's core value. This is the leading indicator of retention.

Targets:
- 70%+ of trial users connect their Google LSA account within 48 hours of signup
- 55%+ of trial users who connect LSA also connect their CRM (Jobber, HCP, or manual job entry) within 7 days
- 40%+ of trial users generate and view their ROAS dashboard before trial expires

**Secondary success indicators:**
- Weekly active usage rate: 60%+ of paid customers check the dashboard at least once per week
- Job-closing loop completion: 50%+ of LSA leads that enter the CRM are marked as booked/complete/invoiced within 30 days (indicates users are completing the attribution loop, not just connecting the accounts)
- Credit recovery event: 70%+ of customers who have flaggable leads (out-of-area, unanswered, clearly fraudulent) have at least one automatic credit submission within their first billing cycle — this is the moment they realize the subscription is "paying for itself"

**Customer-stated success:**
When surveyed, users should be able to say: "I know what my LSA budget is producing" and "I caught at least one lead I was wrongly charged for." These are the two specific outcomes the product delivers.

### Business Objectives

**12-Month Business Objectives:**

| Objective | Target | Why It Matters |
|-----------|--------|----------------|
| Monthly Recurring Revenue | $200K MRR ($2.4M ARR) | Proves product-market fit in the home services LSA niche |
| Paid Customers | 2,000+ | Proves we can scale beyond early adopters |
| AppSumo LTD Revenue | $200K+ in LTD launch | Funds content creation, pays for initial infrastructure, validates AppSumo audience appetite |
| Churn Rate | <3% monthly | Indicates attribution history stickiness is working as expected |
| NPS | 50+ | Home service owners with an ROI story will refer others; NPS >50 enables viral word-of-mouth in tight-knit trade communities |

**24-Month Business Objectives:**

| Objective | Target |
|-----------|--------|
| MRR | $600K+ ($7.2M ARR) |
| Paid Customers | 5,000+ |
| Expansion Revenue | 20%+ of revenue from Pro/Agency tier upgrades |
| Integration Partners | Live Jobber + Housecall Pro integrations driving 40%+ of new signups |

**Strategic Objectives:**

- **Build before the FSMs notice:** The window is 12–18 months before Jobber or Housecall Pro close the gap. Volume and attribution data history build a moat that makes switching away from LSADesk painful — the goal is to make that moat deep before incumbent FSMs respond.
- **Own the LSA-to-PMax transition narrative:** Be the platform that helps home service businesses survive Google's migration from standalone LSA to PMax. This creates urgency and frames LSADesk as infrastructure, not a nice-to-have.
- **AppSumo community as an acquisition channel:** An AppSumo launch with 1,000+ LTD buyers creates a vocal community of power users who drive organic discovery in trade forums and Facebook groups.

### Key Performance Indicators

**Acquisition:**
- Monthly new trial signups: 500 → 1,500 by month 12
- Trial-to-paid conversion rate: 25%+
- CAC: <$150 (targeting <1.5x monthly ARPU)
- Primary channel: Facebook Group organic + paid, SEO long-tail LSA keywords

**Activation:**
- LSA account connected within 48h: 70%+
- CRM data connected or first job manually entered within 7 days: 55%+
- ROAS dashboard viewed before trial end: 40%+

**Retention:**
- Month 1 retention: 85%+
- Month 6 retention: 65%+
- Month 12 retention: 55%+
- Expansion to Pro tier within 6 months: 20% of Core customers

**Revenue:**
- ARPU (blended): $95/month (mix of Core, Pro, Agency, and LTD customers)
- MRR at Month 6: $75K
- MRR at Month 12: $200K
- LTD revenue from AppSumo launch: $150K–$250K

**Product health:**
- Weekly ROAS dashboard views per active customer: 2+ (indicates habitual weekly use)
- Credit recovery events per customer per month: ≥1 for customers with >10 LSA leads/month
- Jobber/HCP sync connection rate among eligible customers: 60%+

---

## MVP Scope

### Core Features

The MVP must answer one question: "Is my Google LSA budget making me money?" Every feature in the MVP exists to enable that answer. The CRM is the frame; the ROAS dashboard is the hook.

**Feature 1: Google LSA API Integration**
- OAuth connection to Google LSA account (3 clicks, no technical knowledge required)
- Automatic pull of all LSA leads: lead name, phone, job category, lead status, charge amount, timestamp
- Real-time sync: new leads appear in LSADesk within minutes
- Historical pull: import up to 12 months of historical LSA leads on first connection
- Support for single-location accounts in MVP (multi-location = Phase 2)
- Google Ads API connection for PMax migration support (critical differentiator)

**Feature 2: Job Tracking and Invoice Linkage**
- Each LSA lead creates a job record in LSADesk automatically
- Job record fields: lead source (LSA, referral, repeat), job type (category from LSA), status (lead / booked / complete / invoiced / paid), job value (invoice amount entered manually or synced)
- Simple mobile-accessible job status update: "Mark as booked," "Mark as complete," "Enter invoice amount," "Mark as paid"
- Jobber OAuth sync (MVP): pull job and invoice data from Jobber accounts — leads matched by phone number; updates job status and invoice amounts automatically
- Housecall Pro sync (Phase 2 based on demand signals)

**Feature 3: ROAS Dashboard**
- Summary view: Total LSA spend this month, Total revenue from LSA jobs marked paid, ROAS (revenue ÷ spend), Cost per booked job, Cost per closed (paid) job
- Job type breakdown: ROAS by job category (HVAC tune-up, HVAC replacement, drain cleaning, etc.) — this is the differentiated insight no other tool provides
- 30/60/90-day trend view: ROAS over time
- Compare mode: LSA vs. referral vs. repeat customer — which source drives highest average job value?
- Mobile-first layout: owners check this on their phone, not a desktop

**Feature 4: Lead Source Tagging**
- Every job in the CRM is tagged with a lead source: LSA, referral (manual), repeat customer, website form
- Required for the compare mode in the ROAS dashboard
- Simple intake form for non-LSA jobs: quick manual entry of lead source when creating a job directly

**Feature 5: Credit Monitoring and Lead Feedback**
- Automatic scanning of LSA lead charges against lead quality signals: out-of-area phone prefix, unanswered calls, calls under 15 seconds (spam signal), duplicate leads within 30 days
- Alert system: "2 leads this week flagged as potentially invalid" notification via email/SMS
- One-click Lead Feedback Survey submission to Google from LSADesk interface
- Credit recovery tracking: dashboard showing "credits requested this month / credits received this month / estimated recovery value"
- This feature addresses the acute July 2024 pain point (manual dispute deprecation) directly

**Feature 6: Basic Customer Records**
- Customer profile: name, phone, email, service address, job history within LSADesk
- Note-taking per job and per customer
- Follow-up reminder: "Call back [customer] in 30 days for filter replacement"
- This is minimal CRM functionality — enough for the ROAS data model to work and to give owners a customer history view, not to compete with full FSMs

### Out of Scope for MVP

The following are explicitly deferred to Phase 2 or later. Including them in MVP would delay launch and dilute focus.

| Feature | Rationale for Deferral |
|---------|----------------------|
| Multi-location rollup | Adds significant data model complexity; primary persona (1–5 trucks) is single-location |
| Housecall Pro sync | Jobber has larger SMB market share; validate integration pattern with Jobber first |
| ServiceTitan integration | Enterprise segment; not MVP target customer |
| LSA review management | Distinct problem from attribution; can be a Phase 2 premium feature |
| Invoicing / payment processing | Competing with Square/QuickBooks creates friction in sales; job value entry (manual) is sufficient for ROAS tracking |
| Dispatch / scheduling | Out of scope entirely; this is a CRM + attribution tool, not an FSM |
| AI-powered lead scoring | Phase 2; requires attribution data history to train on |
| White-label for agencies | Agency tier (Phase 2) can include this as a premium add-on |
| Native mobile app | Mobile-responsive web app is sufficient for MVP; native iOS/Android app = Phase 2 |
| QuickBooks sync | Desirable but adds OAuth + accounting data complexity; manual invoice entry in MVP is acceptable |
| Google review management | Adjacent problem; not in core LSA attribution loop |

### MVP Success Criteria

The MVP is successful and warranting continued investment when:

1. **250 paying customers within 90 days of launch** — proves the market will pay for this specific solution at $79/month pricing
2. **60%+ of active customers use the ROAS dashboard at least once per week** — proves the core value proposition is sticky and habitual
3. **NPS ≥ 45 from customers with >60 days of usage** — proves the tool is delivering on its promise
4. **At least one clear case study:** a customer who can quantify a business decision made based on LSADesk ROAS data (e.g., "I cut tune-up LSA spend by 40% and replaced it with replacement-job targeting; my LSA ROAS went from 4x to 9x") — proves the tool creates measurable ROI
5. **AppSumo LTD launch generates ≥$100K in revenue within 30 days** — validates AppSumo as a channel and creates a funded user base for community and referrals

**Decision to scale beyond MVP:**  
If all 5 success criteria are met at 90 days, invest in: Housecall Pro sync, multi-location support, AI lead scoring, and native mobile app. Begin outbound sales to agencies.

If fewer than 3 criteria are met: run customer interviews, identify friction in the activation flow, and iterate on onboarding and ROAS dashboard clarity before investing in Phase 2 features.

### Future Vision

**Phase 2 (Months 4–9): Deepening the Data Layer**

- Housecall Pro OAuth sync
- Multi-location ROAS rollup for 2–5 location operators
- AI-powered lead scoring: flag high-value leads in real time for priority callback
- Seasonal ROAS analysis: "Your AC tune-up ROAS in June is 3x higher than in December — increase LSA budget in May and reduce in November"
- Technician attribution: track close rate and average job value per technician on LSA leads

**Phase 3 (Months 10–18): Platform Expansion**

- LSA-to-PMax full attribution bridge: as Google completes PMax migration, LSADesk tracks attribution across both LSA and PMax campaigns seamlessly
- Agency tier with white-label dashboard and client reporting
- ServiceTitan + FieldEdge integrations for enterprise-curious customers
- Outbound referral program: home service business owners refer peers, earn account credits
- AppSumo Pro launch (following successful Core LTD launch)

**Long-Term Vision (Year 2–3):**

LSADesk becomes the attribution and performance intelligence layer for the home service industry — not just for Google LSA, but for all paid and organic channels (LSA, PMax, Google Search, Yelp, Angi, Thumbtack, referrals, repeat customers). The product evolves from a CRM with LSA integration into an operating intelligence platform: "every lead source, every job type, every service area — which combination makes you the most money?"

The sticky data model (attribution history is valuable and irreplaceable) enables the business to evolve from tool → platform → intelligence layer. As home service businesses grow from 3 trucks to 10 trucks, LSADesk grows with them, adding dispatch intelligence, revenue forecasting, and marketing optimization that makes the product stickier at every scale.

The 295,000-establishment TAM for HVAC, plumbing, pest control, and carpet cleaning is the beachhead. The long-term platform play is the full $600B+ home services industry — every trade that depends on paid digital lead channels and needs to know which spend is working.

---

## Competitive Positioning Summary

| Dimension | LSADesk | Jobber | Housecall Pro | ServiceTitan | LSArespond |
|-----------|---------|--------|---------------|--------------|------------|
| LSA integration depth | Full API + ROAS | Channel tag only | Can't distinguish paid/free | Full (enterprise add-on) | Partial (no CRM) |
| Cost-per-closed-job | ✅ Core feature | ❌ | ❌ | ✅ (Marketing Pro) | ❌ |
| Credit monitoring | ✅ Automated | ❌ | ❌ | Partial | Partial |
| SMB pricing | $79/month | $39–$199/month | $49–$249/month | $5K–$15K/month | $19/month |
| PMax migration support | ✅ | ❌ | ❌ | Partial | At risk |
| AppSumo LTD | ✅ Planned | ❌ | ❌ | ❌ | ❌ |
| Target company size | 1–10 trucks | 1–50+ trucks | 1–50+ trucks | 25+ trucks | 1–10 trucks |

**Positioning statement:**  
LSADesk is the only CRM for 1–10 truck home service businesses that connects Google LSA spend directly to paid job revenue — giving owners the ROAS visibility they've never had, at a price point that makes sense.

---

## Risk Summary

| Risk | Likelihood | Mitigation |
|------|-----------|------------|
| Google restricts LSA API | Medium | Build PMax bridge in parallel; diversify to include organic and phone attribution |
| Jobber adds ROAS tracking | Low (12–24 mo) | Build moat via LTD community + data history stickiness before that happens |
| ServiceTitan targets SMB LSA | Very Low | VC pressure pushes them upmarket; monitoring their product announcements sufficient |
| LSA-to-PMax fully deprecates LSA | Low | PMax migration makes LSADesk more valuable, not less — it's an expansion, not a shutdown |
| AppSumo audience doesn't convert | Low | LSArespond's 2,000+ users at $19/month proves paid demand; value prop is quantifiable |

---

*Product Brief prepared: 2026-12-24*  
*Workflow: create-product-brief (Steps 1–5 complete)*  
*Next step: create-prd — build detailed Product Requirements Document from this brief*
