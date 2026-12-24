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
  - ideas/shortlisted/google-lsa-attribution-crm.md
  - _bmad-output/planning-artifacts/market-research-home-service-google-lsa-crm.md
  - _bmad-output/planning-artifacts/brief-home-service-google-lsa-crm.md
workflowType: 'prd'
project_name: home-service-google-lsa-crm
author: Root
date: '2026-12-24'
classification:
  projectType: saas_b2b
  domain: general
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document — LSADesk

**Author:** Root  
**Date:** 2026-12-24  
**Project:** home-service-google-lsa-crm  
**Product Name:** LSADesk

---

## Executive Summary

LSADesk is the first CRM for 1–10 truck home service businesses (HVAC, plumbing, pest control, carpet cleaning) that connects Google Local Service Ads spend directly to paid job revenue. It delivers the ROAS visibility this market has never had — at an SMB price point no existing tool offers.

**The core problem:** Google LSA is the dominant paid lead source for home service businesses, with ~70% adoption among contractors and an average monthly spend of $7,768. No major field service management (FSM) or CRM platform connects this spend to booked jobs and paid revenue. Jobber (100,000+ customers) tracks LSA at the channel level only. Housecall Pro cannot distinguish paid LSA leads from free Reserve-with-Google bookings. ServiceTitan has the right integration, but prices it at $5,000–$15,000/month — accessible to 2.7% of the market. The 1–10 truck operator spending $1,000–$10,000/month on LSA has no confident answer to: "Is LSA making us money?"

Two compounding acute pains deepen the urgency:
1. Google deprecated manual lead dispute in July 2024. Businesses can no longer recover credits for fraudulent leads manually — only an opaque automated system returning ~6–7% credits with no visibility.
2. Google is migrating LSA into Performance Max campaigns (August 2026), disrupting standalone LSA tools and deepening attribution challenges.

**The solution:** LSADesk integrates the Google LSA API (and Google Ads API for PMax continuity), pulls every lead into a native CRM, tracks it through the job lifecycle, and calculates cost-per-closed-job by job type — the number that actually drives home service business decisions. A second capability layer automates credit monitoring and Lead Feedback Survey submission, often recovering more than the monthly subscription cost.

**Real-world proof:** A carpet cleaning company founder built this exact tool for his father's business and approached 3x ROAS (HN, Nov 2026). The gap is validated and unoccupied at SMB pricing.

**Pricing:** $79/month Core · $149/month Pro · $299/month Agency · LTD $199/$299 (AppSumo)  
**MVP build time:** 4–6 weeks  
**Target SOM Year 1–2:** 2,000–5,000 customers = $1.4M–$6M ARR

### What Makes This Special

**Cost-per-closed-job, not cost-per-lead.** Every competitor showing LSA metrics shows cost-per-lead. Home service owners think in booked jobs and paid invoices. Connecting the LSA API to the CRM job/invoice record — which no current tool does at SMB pricing — produces the differentiated insight: "Your HVAC replacement jobs from LSA cost $51 each to acquire but generate $1,400 average revenue. Your tune-up jobs cost $51 each but generate $280." This changes budget allocation decisions immediately.

**First-class Google LSA API integration with PMax bridge.** LSADesk integrates the official Google LSA API (not a workaround) and builds PMax attribution continuity before competitors. As standalone LSA tools face platform risk from the August 2026 migration, LSADesk positions as the attribution platform that works through the transition.

**Automated credit recovery.** Google's removal of manual lead disputes in July 2024 created an acute pain point. LSADesk's automated quality-signal scanning and Lead Feedback Survey submission turns a manual, opaque process into an automated one — typically recovering more than the monthly subscription cost.

**SMB-native pricing.** ServiceTitan has the right capability; LSADesk has the right price. At $79/month with a $199 LTD option, the ROI case requires zero salesmanship.

**Timing advantage.** The LSA-to-PMax migration window (2026–2027) creates urgency and positions LSADesk as infrastructure, not a nice-to-have. Standalone LSA tools (LSArespond: 2,000+ users at $19/month) face platform risk; LSADesk captures their user base as the stable, forward-compatible platform.

## Project Classification

- **Project Type:** SaaS B2B — web-based platform with dashboard, subscription tiers, third-party API integrations, multi-user accounts
- **Domain:** Home Services / SMB Marketing Tech — standard B2B SaaS compliance requirements, no regulated industry constraints
- **Complexity:** Medium — third-party OAuth integrations (Google LSA API, Google Ads API, Jobber), background sync jobs, multi-tenant data model, webhook/polling infrastructure
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

Users achieve success when they can confidently answer "Is my Google LSA budget making me money?" and have at least one credit recovery event validated within their first billing cycle.

**Activation milestones (leading indicators of retention):**
- 70%+ of trial users connect their Google LSA account within 48 hours of signup
- 55%+ of trial users who connect LSA also connect a CRM (Jobber sync) or manually enter a first job within 7 days
- 40%+ of trial users generate and view the ROAS dashboard before trial expiry (14 days)
- 60%+ of trial users who reach the ROAS dashboard convert to paid within 30 days of first view

**Retention indicators (habitual use):**
- Weekly ROAS dashboard views per active paid customer ≥2 (indicates Monday-morning habit)
- 50%+ of LSA leads entering the CRM are marked booked/complete/invoiced within 30 days (attribution loop closed)
- 70%+ of customers with ≥10 LSA leads/month have ≥1 automatic credit submission within first billing cycle (self-funding validation)

**Customer-stated success (NPS driver):**  
"I know what my LSA budget is producing" and "I caught at least one lead I was wrongly charged for."

### Business Success

| Metric | 90-Day Target | 12-Month Target | 24-Month Target |
|--------|--------------|-----------------|-----------------|
| Paid customers | 250 | 2,000+ | 5,000+ |
| MRR | $20K | $200K | $600K+ |
| AppSumo LTD revenue | $100K+ (launch 30 days) | — | — |
| Monthly churn rate | <5% | <3% | <2.5% |
| NPS | ≥40 | ≥50 | ≥55 |
| Trial-to-paid conversion | 20%+ | 25%+ | 25%+ |
| Pro/Agency tier mix | 15% | 20% | 25% |

**Strategic milestones:**
- Jobber OAuth integration driving ≥40% of new signups by Month 6
- ≥1 published customer case study with quantified ROAS improvement by Month 3
- AppSumo community of ≥1,000 LTD buyers generating organic referrals in trade forums and Facebook groups

### Technical Success

- LSA lead sync latency ≤5 minutes from Google API event to LSADesk job record
- Dashboard data load ≤3 seconds for 12 months of historical data
- Google API sync failure rate ≤0.1% per 30-day period
- System uptime ≥99.5% monthly (excluding scheduled maintenance)
- Jobber job/invoice sync updates within 15 minutes of change in source system

### Measurable Outcomes

**MVP success gate (90 days post-launch, all 5 required to continue scaling):**
1. 250 paying customers at $79+/month
2. ≥60% of active customers use ROAS dashboard ≥1x/week
3. NPS ≥45 from customers with >60 days usage
4. ≥1 customer case study with quantified ROI decision (e.g., "cut tune-up LSA spend, ROAS went from 4x to 9x")
5. AppSumo LTD launch generates ≥$100K within 30 days

**Decision trigger:** If <3 of 5 success criteria met at 90 days → run customer interviews, iterate on onboarding and dashboard clarity before Phase 2 investment.

---

## Product Scope

### MVP — Minimum Viable Product (Phase 1)

**MVP philosophy:** Problem-solving MVP. The product exists when a home service owner can answer "Is my LSA making me money?" with data, within one week of signup, without technical expertise. Every MVP feature serves this single outcome.

**Core user journeys supported by MVP:**
- LSA-connected business views cost-per-closed-job for the first time
- Business owner receives alert for invalid LSA lead and submits feedback in one click
- Business owner compares LSA vs. referral job value side by side

**Must-have capabilities:**

| Feature | Why MVP-critical |
|---------|-----------------|
| Google LSA API OAuth connection | Gateway to all data; without it, product doesn't exist |
| Historical LSA lead import (12 months) | Instant ROAS context on signup; prevents cold-start friction |
| Real-time LSA lead sync (≤5 min) | Operational relevance; stale data kills trust |
| Job record with status lifecycle | Required for attribution loop (lead → paid job) |
| Manual invoice amount entry | Closes the revenue side of ROAS calculation |
| ROAS dashboard (spend/revenue/ROAS/CPB/CPJ) | Core value proposition; this is what users pay for |
| Job type breakdown on ROAS dashboard | The differentiated insight competitors don't provide |
| Lead source tagging (LSA, referral, repeat, form) | Required for comparative ROAS analysis |
| Jobber OAuth sync (lead → job → invoice match) | Removes manual entry for Jobber's 100K+ customer base |
| Credit quality scanning (out-of-area, short calls, dupes) | Addresses acute July 2024 pain; often self-funds subscription |
| One-click Lead Feedback Survey submission | The recovery action; makes credit monitoring actionable |
| Credit recovery dashboard | Tracks self-funding story; reinforces retention |
| Basic customer profile (name, phone, email, address, job history) | Minimum CRM for data model and customer context |
| Team member invite with role permissions | Required for multi-tech shops; any shop has at least owner + 1 tech |
| Core/Pro/Agency subscription tiers + LTD redemption | Revenue model |
| Mobile-responsive web UI | Owners check dashboards on phones, not desktops |

**Out of scope for MVP (explicit deferrals):**

| Feature | Reason deferred |
|---------|----------------|
| Housecall Pro sync | Validate integration pattern with Jobber first; HCP = Phase 2 |
| Multi-location rollup | Adds data model complexity; primary persona is single-location |
| AI-powered lead scoring | Requires attribution history to train; Phase 2 |
| Invoicing / payment processing | Competing with Square/QB creates friction; manual entry sufficient |
| Dispatch / scheduling | Out of scope entirely — CRM + attribution, not FSM |
| LSA review management | Distinct problem; Phase 2 premium feature |
| Native iOS/Android app | Mobile-responsive web sufficient; native = Phase 2 |
| QuickBooks sync | Adds OAuth + accounting complexity; manual invoice entry acceptable |
| White-label for agencies | Agency tier works without white-label for MVP |
| ServiceTitan integration | Enterprise segment; not MVP target |

### Growth Features — Phase 2 (Months 4–9)

- Housecall Pro OAuth sync (lead/job/invoice matching, same pattern as Jobber)
- Multi-location ROAS rollup for 2–5 location operators
- AI-powered lead scoring: flag high-value leads for priority callback in real time
- Seasonal ROAS analysis: "Your AC tune-up ROAS in June is 3x higher than in December"
- Technician attribution: track close rate and average job value per technician on LSA leads
- Native iOS and Android apps for field technicians
- QuickBooks sync for invoice amount auto-population
- AppSumo Pro LTD tier launch (following successful Core launch)

### Vision — Phase 3 (Months 10–18)

- LSA-to-PMax full attribution bridge: unified attribution across LSA, PMax, and Google Search campaigns
- Agency white-label dashboard and client reporting portal
- ServiceTitan and FieldEdge integrations for enterprise-curious customers
- Outbound referral program: credits for peer referrals
- Attribution expansion: Yelp, Angi, Thumbtack as tracked lead sources alongside Google
- Revenue forecasting: predict monthly LSA-driven revenue based on seasonal patterns
- Operating intelligence layer: "every lead source, every job type, every service area — which combination makes the most money"

---

## User Journeys

### Journey 1: Mike — The Scaling Operator (Primary Success Path)

Mike owns a 3-truck HVAC operation in suburban Texas, $850K/year revenue. He spends $2,500/month on LSA. He's been meaning to track it properly for 8 months. One Monday he looks at his LSA dashboard and realizes he's spent $7,500 this quarter with zero confidence in whether it's working.

**Discovery:** Sees a Facebook post in "Google Local Services Ads for Home Service Businesses" — "Finally know if your LSA budget is actually working." Clicks through.

**Landing and signup:** The headline mirrors his exact frustration. He recognizes the ROAS dashboard screenshot — it's the view he tried to build in a spreadsheet. Signs up for a 14-day free trial.

**Onboarding (Day 1):** Prompted to connect Google LSA. Three-click OAuth flow — he's done in 90 seconds. Prompted to connect Jobber. Two-click OAuth. LSADesk pulls 90 days of historical LSA leads automatically and matches 68 of them to existing Jobber jobs by phone number.

**First aha moment (Day 2):** Mike opens the ROAS dashboard. For the first time in 3 years he sees: HVAC replacement jobs from LSA — 11x ROAS, 23 jobs. HVAC tune-up seasonal specials from LSA — 1.8x ROAS, 41 jobs. His most-promoted job type is dragging his entire LSA ROAS down. He pauses the tune-up campaign that afternoon.

**Ongoing use:** Checks the dashboard every Monday (5 minutes). Marks jobs as paid directly in LSADesk when Jobber doesn't have invoice amounts yet. Reviews the weekly credit recovery email — $340 recovered this month in credits from 2 flagged leads.

**Month 6:** LSADesk has 6 months of seasonal ROAS data. Mike sees AC season ROAS is 4x higher than shoulder season. He plans to increase LSA budget in April for the first time with data backing. He mentions LSADesk in his local HVAC Facebook group.

**Journey requirements revealed:** LSA OAuth connection, historical lead import, Jobber sync with phone matching, job type ROAS breakdown, weekly credit recovery email, seasonal trend charts, mobile dashboard, manual job status updates.

---

### Journey 2: Dave — The Niche Operator (Primary Edge Case / Non-Jobber User)

Dave runs a 2-truck carpet cleaning operation in Michigan. No CRM — Google Calendar, Square, spreadsheets. LSA is his only paid channel; $900/month spend. He hears about LSADesk from a Facebook ad.

**Discovery:** Facebook ad in "Small Business Owners" group. Clicks through skeptically — has been burned by tools that "never worked."

**Signup:** Signs up. Tries to connect Jobber — doesn't use it. Skips. Connects Google LSA. Historical import pulls 45 leads from the last 90 days.

**Manual job entry:** LSADesk shows 45 leads as "unbooked." Dave works through them: 28 became actual bookings, 17 he never heard back from. He marks each. For the 28 bookings, he enters invoice amounts from memory / Square. This takes 25 minutes but he now has a ROAS baseline.

**Credit monitoring alert (Day 3):** Email from LSADesk — "3 leads this week flagged as potentially invalid." One is from a 207 area code (Maine — Dave doesn't serve Maine). Two had call durations under 10 seconds. Dave clicks "Submit Feedback to Google" for all three. No form to fill out, no portal to navigate.

**Value moment:** LSADesk shows Dave his real carpet cleaning ROAS: 4.1x. He's been unsure if LSA was worth it. Now he knows it is. He upgrades from free trial to Core tier.

**Month 2:** Dave has stopped using Square for new bookings — he enters them directly in LSADesk because that's where his ROAS lives. The CRM has become his de facto job record.

**Journey requirements revealed:** Manual job status update, manual invoice entry, credit quality scanning, one-click Lead Feedback Survey, skip-integrations-and-start-manual flow, mobile-responsive job entry, graduated onboarding for non-Jobber users.

---

### Journey 3: Jennifer — The Operations Manager (Secondary / Reporting User)

Jennifer manages operations for a 10-truck plumbing company. She uses ServiceTitan but not Marketing Pro. She spends several hours per month manually reconciling Google LSA spend against ServiceTitan job records for her owner, Tom. Tom asked her to find a way to automate this.

**Discovery:** Finds LSADesk via a Google search: "LSA ROAS tracking alternative ServiceTitan Marketing Pro." LSADesk's "cost per closed plumbing job" landing page content matches exactly what Tom asked for.

**Evaluation:** Jennifer evaluates whether LSADesk can work alongside ServiceTitan rather than replacing it. Sees that LSADesk supports manual job entry and doesn't require a CRM replacement. Signs up for Pro tier (needs job type breakdowns and service area reporting).

**Setup:** Connects Google LSA. Enters historical job data for the last 60 days manually — a 45-minute project. Bookmarks the ROAS dashboard.

**Monthly reporting workflow:** Jennifer now sends Tom a screenshot of the LSADesk ROAS dashboard on the 1st of each month. The 3-hour spreadsheet exercise is gone. She notes that two service areas — Prince George's County and Anne Arundel County — have consistently different ROAS profiles. Tom reallocates $600/month to Anne Arundel.

**Journey requirements revealed:** Pro tier subscription, job type + service area breakdown on ROAS dashboard, manual job entry for non-integrated FSM users, PDF-exportable dashboard (Phase 2), team member invites so Tom can view the dashboard directly.

---

### Journey 4: Sarah — The Agency Account Manager (Secondary / Multi-Client User)

Sarah manages LSA accounts for 9 home service businesses at a regional digital marketing agency. She needs performance reporting she can share with clients and evidence of ROI to justify her $1,500/month retainer per client.

**Discovery:** One of her clients shows her LSADesk — the client signed up independently. Sarah realizes this solves her monthly reporting problem across all 9 accounts.

**Agency tier signup:** Subscribes to Agency tier ($299/month). Connects 7 of her clients' Google LSA accounts (clients share OAuth access). Creates a client-facing summary report.

**Monthly workflow:** Each month, Sarah exports ROAS summaries for each client. When a client's cost-per-closed-job rises above threshold, she gets an alert and adjusts the LSA profile before the client notices.

**Referral behavior:** Sarah recommends LSADesk to 3 other agency contacts. Each brings 8–12 clients to the platform.

**Journey requirements revealed:** Agency tier with multi-account management, per-client LSA connection, consolidated dashboard view across clients (Phase 2 white-label; MVP = per-client switching), team member seats, alert thresholds on cost-per-lead/job metrics.

---

### Journey 5: Expired OAuth / Reconnection (Error Recovery Path)

Mike (from Journey 1) logs in after 90 days. His Google LSA OAuth token has expired. LSADesk shows a banner: "LSA connection requires re-authorization — leads may be missing." Mike clicks "Reconnect" in the banner, re-authorizes in 2 clicks. LSADesk backfills the 12 leads from the gap period automatically.

**Journey requirements revealed:** OAuth token expiry detection, re-authorization prompt, gap-period backfill on reconnection, no data loss during disconnection windows.

### Journey Requirements Summary

| Capability Area | Journeys Requiring It |
|----------------|-----------------------|
| Google LSA OAuth connection + historical import | 1, 2, 3, 4 |
| Jobber sync with phone-number matching | 1 |
| Manual job status update + invoice entry | 2, 3 |
| Job type + service area ROAS breakdown | 1, 3, 4 |
| Credit quality scanning + one-click feedback | 2 |
| Mobile-responsive dashboard | 1, 2 |
| Multi-account management | 4 |
| OAuth re-authorization + gap backfill | 5 |
| Team member seats + role permissions | 3 |
| Alert thresholds on cost metrics | 4 |

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**1. Cost-per-closed-job as a first-class metric**  
Every existing LSA tool reports cost-per-lead. Home service owners don't think in leads — they think in booked jobs and paid invoices. Computing cost-per-closed-job requires bridging two previously disconnected data sources: Google LSA billing data and CRM job/invoice records. LSADesk is the first product to do this at SMB pricing. This metric reframes the entire value conversation: not "how much did my leads cost?" but "how much did my revenue cost?"

**2. Google LSA API + PMax bridge as competitive moat**  
The August 2026 Google migration of LSA into Performance Max campaigns is disrupting the existing standalone LSA tools. LSADesk launches with both the Google LSA API and Google Ads API integrations, maintaining attribution continuity through the migration. Competitors face a rebuild; LSADesk positions as "the attribution platform that works through the transition."

**3. Automated credit recovery pipeline**  
Google's July 2024 deprecation of manual lead disputes left businesses with no recourse except Google's opaque automated system. LSADesk's quality-signal scanner + Lead Feedback Survey automation creates a first-of-its-kind "credit recovery pipeline" — a background process that monitors, flags, and submits feedback without manual intervention. At $168/booked job × 7% recovery rate × $3,000/month spend, this feature recovers ~$210/month — often covering the subscription cost.

### Market Context & Competitive Landscape

- LSArespond (2,000+ users, $19/month): validated willingness to pay for LSA tools; automation only, no CRM, no attribution, PMax-vulnerable
- ServiceTitan Marketing Pro (full integration): right product, wrong price ($5K–$15K/month), serves top 2.7% of market
- Jobber (100,000+ customers): LSA channel tag only, zero attribution depth
- Housecall Pro (45,000+ businesses): can't distinguish paid LSA from free bookings since January 2025
- Probook ($40M a16z): enterprise-focused AI OS for home services — not competing at SMB LSA attribution level

Window: 12–18 months before Jobber or Housecall Pro close the attribution gap at SMB pricing.

### Validation Approach

- Proof exists: HN Nov 2026 thread shows founder built this exact product for carpet cleaning company and confirmed 3x ROAS
- LSArespond's 2,000+ users prove willingness to pay for LSA tooling at any price point
- AppSumo LTD launch de-risks acquisition: one-time buyers validate demand before scaling MRR
- 14-day free trial with LSA connection as activation gate: users who connect LSA and see ROAS data are high-intent converts

### Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| Google restricts LSA API access | Build PMax bridge in parallel; diversify to include organic and phone attribution |
| Jobber adds ROAS tracking (12–24 month horizon) | LTD community + attribution history stickiness as moat; accelerate before this |
| LSA-to-PMax fully deprecates LSA | PMax integration makes LSADesk more valuable, not less |
| Google changes credit submission mechanisms | Monitor API changes; maintain manual backup path in UI |

---

## SaaS B2B Specific Requirements

### Multi-Tenancy Model

Each registered business account is an isolated tenant. Cross-tenant data access is architecturally prohibited. LSA lead data, job records, customer profiles, and billing data are scoped to the owning tenant. Agency accounts hold multiple sub-accounts (business clients) under one billing entity; sub-accounts remain data-isolated from each other.

### Role-Based Access Control (RBAC)

| Role | Permissions |
|------|------------|
| Owner | Full access: settings, billing, integrations, all data, user management |
| Admin | Full data access + user management; no billing changes |
| Technician | View assigned jobs, update job status, add notes; no ROAS dashboard, no billing |

MVP ships with Owner and Technician roles. Admin role added in Phase 2.

### Subscription Tiers

| Tier | Price | Inclusions |
|------|-------|-----------|
| Core | $79/month | Google LSA integration, ROAS dashboard, job tracking, credit monitoring, 1 Jobber sync, up to 3 seats |
| Pro | $149/month | Core + job type + service area breakdown, alert thresholds, up to 10 seats |
| Agency | $299/month | Pro + multi-account management (up to 15 client LSA accounts), consolidated view |
| Core LTD | $199 one-time | Core tier features, permanent access, 2 seats |
| Pro LTD | $299 one-time | Pro tier features, permanent access, 5 seats |

LTD codes are redeemable in account settings. LTD accounts receive all feature updates within their tier permanently; new tiers or future Agency-equivalent features may require upgrade.

### Integration List

**MVP integrations:**
- Google LSA API (OAuth 2.0, read-only: leads, charges, account status)
- Google Ads API (OAuth 2.0, read-only: campaign performance, PMax data)
- Jobber API (OAuth 2.0: jobs, invoices, customers — read + limited webhook subscribe)

**Phase 2 integrations:**
- Housecall Pro API (OAuth 2.0: jobs, invoices)
- Stripe (payment processing for subscriptions)
- QuickBooks API (invoice sync)

**Phase 3 integrations:**
- ServiceTitan API (enterprise-tier)
- Yelp Ads API (lead source tracking)
- Angi/HomeAdvisor API (lead source tracking)

### Compliance Requirements

- GDPR: Data processing agreement (DPA) available on request; EU customer data stored in EU region; right-to-erasure honored within 30 days
- CCPA: California customers can request data export and deletion
- Google API Terms of Service: LSA and Ads API data usage restricted to attribution and reporting within LSADesk; no resale or sharing of raw API data
- SOC 2 Type II: target Phase 2 (required by enterprise/agency customers); security controls in place from day one

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP. The product is viable when a first-time user can connect their Google LSA account, view their cost-per-closed-job ROAS, and receive a credit recovery alert — without technical knowledge, within one week of signup.

**Resource Requirements:** 1–2 full-stack engineers, 1 product/design resource. 4–6 week build timeline. Priority stack: web application with responsive mobile layout, Google OAuth integration, background sync jobs.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- LSA-connected business views cost-per-closed-job for the first time (Journey 1, 2)
- Business receives and acts on credit recovery alert (Journey 2)
- Operations manager pulls monthly ROAS report (Journey 3)

**Must-Have Capabilities:**
- Google LSA OAuth + historical import + real-time sync
- Google Ads OAuth for PMax data
- Job record with status lifecycle (lead → booked → complete → invoiced → paid)
- Manual invoice amount entry
- Jobber OAuth sync with phone-number-based job matching
- ROAS dashboard: spend, revenue, ROAS, cost-per-booked-job, cost-per-closed-job
- Job type breakdown on ROAS dashboard
- 30/60/90-day trend view
- Lead source tagging (LSA auto, referral/repeat/form manual)
- Credit quality scanning (out-of-area, short calls, duplicates)
- One-click Lead Feedback Survey submission to Google
- Credit recovery tracking dashboard
- Basic customer profiles with job history and notes
- Follow-up reminder system
- Team member invite with Owner/Technician roles
- Core/Pro/Agency subscriptions + LTD redemption
- Mobile-responsive web UI
- Weekly summary email (spend, ROAS, leads, credit recovery)
- OAuth re-authorization detection and gap backfill

### Post-MVP Features

**Phase 2 (Months 4–9):**
- Housecall Pro OAuth sync
- Multi-location ROAS rollup (2–5 locations)
- AI-powered lead scoring: priority callback flag for high-value leads
- Seasonal ROAS analysis
- Technician attribution (close rate and job value per tech)
- Native iOS and Android apps
- QuickBooks invoice sync
- Admin RBAC role
- AppSumo Pro LTD tier launch

**Phase 3 (Months 10–18):**
- LSA-to-PMax full attribution bridge
- Agency white-label client reporting portal
- ServiceTitan and FieldEdge integrations
- Outbound referral program with account credits
- Yelp, Angi, Thumbtack as tracked lead sources
- Revenue forecasting by season and service area

### Risk Mitigation Strategy

**Technical Risks:** Google API rate limits and schema changes are the highest technical risk. Mitigation: build idempotent sync jobs, cache API responses, implement exponential backoff, subscribe to Google API changelog. Fallback: manual CSV import if API access is interrupted.

**Market Risks:** Jobber adds ROAS tracking before LSADesk reaches critical mass. Mitigation: LTD launch creates sticky community before Jobber can respond; attribution history compounds moat monthly.

**Resource Risks:** Single engineer build. Mitigation: scope MVP strictly to the 6 core features listed; defer all Phase 2 features explicitly; use existing OAuth libraries and avoid custom authentication infrastructure.

---

## Functional Requirements

### Google LSA & Ads Integration

- FR1: Business owners can connect their Google LSA account via OAuth 2.0 in ≤3 steps, without technical knowledge
- FR2: System imports all historical LSA leads up to 12 months automatically on first connection
- FR3: New LSA leads appear in LSADesk within 5 minutes of creation in Google LSA platform
- FR4: System imports per-lead data: lead name, phone number, job category, lead status (booked/not booked/charged/not charged), charge amount, call timestamp, call duration
- FR5: Business owners can connect their Google Ads account via OAuth 2.0 to enable PMax campaign attribution data
- FR6: System imports LSA billing data: total spend per period, cost per lead, budget allocation
- FR7: Business owners can disconnect and reconnect their Google LSA account; historical data persists through disconnection
- FR8: On reconnection after OAuth expiry, system backfills leads from the disconnection gap period automatically
- FR9: System detects expired OAuth tokens and prompts business owners to re-authorize before next sync cycle

### Job & Revenue Tracking

- FR10: Each imported LSA lead automatically creates a job record in LSADesk with lead source tagged as "LSA"
- FR11: Business owners can update job status across the lifecycle: lead → booked → complete → invoiced → paid
- FR12: Business owners can enter invoice amounts manually on job records
- FR13: Business owners can assign a job type/category to each job record (HVAC tune-up, HVAC replacement, drain cleaning, pest control, etc.)
- FR14: Business owners with Jobber accounts can connect via OAuth 2.0 to sync job and invoice data
- FR15: Jobber sync automatically matches imported LSA leads to Jobber jobs by phone number
- FR16: Jobber sync updates job status and invoice amounts in LSADesk within 15 minutes of changes in Jobber
- FR17: Business owners can manually create job records for non-LSA leads (referral, repeat customer, website form)

### ROAS Dashboard & Analytics

- FR18: Business owners can view a monthly ROAS summary dashboard showing: total LSA spend, total revenue from LSA-sourced paid jobs, ROAS (revenue ÷ spend), cost per booked job, cost per closed (paid) job
- FR19: Business owners can view ROAS broken down by job type/category on the same dashboard
- FR20: Business owners can view 30/60/90-day ROAS trend charts
- FR21: Business owners can compare ROAS and average job value across lead sources: LSA vs. referral vs. repeat customer
- FR22: Business owners can view LSA lead volume, booking rate, and paid conversion rate per job category
- FR23: Dashboard renders correctly and is usable on mobile viewports (iOS Safari, Android Chrome)
- FR24: Business owners can filter ROAS data by date range (custom start/end date picker)

### Lead Source Tagging

- FR25: Every LSA-imported job record is automatically tagged with lead source "LSA"
- FR26: Business owners can tag manually-created job records with lead source: referral, repeat customer, or website form
- FR27: Business owners can update the lead source tag on existing job records
- FR28: Dashboard filters and comparisons respond to lead source tags on all jobs (not just LSA)

### Credit Monitoring & Lead Feedback

- FR29: System scans imported LSA leads against quality signals: out-of-area phone prefix (using NPA lookup), call duration under 15 seconds, unanswered call status, duplicate leads from same number within 30 days
- FR30: Business owners receive email and/or SMS alert within 24 hours when leads are flagged as potentially invalid
- FR31: Business owners can submit Google's Lead Feedback Survey for a flagged lead with one click from LSADesk, without navigating to the Google LSA portal
- FR32: Business owners can view a credit recovery dashboard: credits requested this period, credits received, estimated recovery value, historical recovery rate
- FR33: Business owners can manually flag a lead as invalid (outside system-detected signals) and submit feedback

### Customer Records & CRM

- FR34: Each unique customer phone number generates a customer profile: name, phone, email, service address, first contact date
- FR35: Customer profiles display complete job history within LSADesk (all jobs, all lead sources)
- FR36: Business owners can add, edit, and delete notes on job records and customer profiles
- FR37: Business owners can set follow-up reminders on customer profiles with custom date, note, and notification method (email/SMS)
- FR38: Business owners can search customers by name, phone number, job type, or status
- FR39: Business owners can filter the job list by status, lead source, job type, date range, and assigned technician

### Account & Subscription Management

- FR40: Business owners can register with email/password or Google OAuth single sign-on
- FR41: Business owners can subscribe to Core ($79/mo), Pro ($149/mo), or Agency ($299/mo) tiers with credit card
- FR42: Business owners can redeem LTD codes to activate permanent Core or Pro tier access
- FR43: Business owners can invite team members by email and assign Owner or Technician role
- FR44: Business owners can view an account dashboard: total LSA leads imported, jobs tracked, integrations connected, current subscription tier

### Notifications & Alerts

- FR45: Business owners receive a weekly email summary: LSA spend, ROAS, new leads, jobs marked paid, credit recovery this week
- FR46: Pro and Agency tier business owners can configure alert thresholds: notify when cost-per-lead exceeds a defined dollar amount
- FR47: Business owners can configure notification preferences: email only, SMS only, or both (for credit alerts and weekly summaries)

---

## Non-Functional Requirements

### Performance

- The ROAS dashboard loads complete data for up to 12 months of historical records within 3 seconds for 95th percentile of users, measured under normal load (≤1,000 concurrent active sessions)
- New LSA lead records appear in LSADesk within 5 minutes of creation in the Google LSA platform, measured end-to-end from API event to database insert
- Jobber sync job/invoice updates propagate to LSADesk within 15 minutes of change in Jobber, measured end-to-end
- Mobile web pages (dashboard, job list) load within 2 seconds on a 4G connection (≥20 Mbps), measured against Lighthouse performance score ≥80
- Job status update (booked, paid, etc.) persists and reflects in the UI within 500ms for 95th percentile

### Security

- All OAuth 2.0 tokens (Google LSA, Google Ads, Jobber) stored encrypted at rest using AES-256
- All client-server and server-API communications use HTTPS/TLS 1.2 or higher
- Google LSA and Google Ads OAuth scopes are limited to read-only: leads, billing, and campaign performance data; write access is not requested
- Google Lead Feedback Survey submissions use a dedicated API scope; no other write operations permitted on the Google LSA account
- PII fields (phone numbers, service addresses, customer names) are excluded from application logs and error reports
- Multi-factor authentication (TOTP or email code) is available for all account tiers
- Business data is tenant-isolated at the database layer: no cross-tenant queries are possible through the application layer

### Scalability

- Multi-tenant database schema supports up to 10,000 active business accounts with dashboard query performance remaining within the 3-second SLA at that scale, as validated by load testing before launch
- Background sync jobs (LSA lead import, credit scanning, Jobber sync) are horizontally scalable: adding worker capacity reduces queue depth linearly
- System handles Google LSA API rate limits gracefully using exponential backoff with jitter; ≤0.1% of sync cycles fail per 30-day period under normal quota

### Integration Reliability

- Google API failures (rate limit, outage, schema change) trigger automatic retry with exponential backoff; after 3 consecutive failures, business owner receives an email alert with the nature of the issue
- Jobber OAuth token refresh is handled automatically; re-authentication is prompted to business owners only when automated refresh fails
- LSA lead data imported during a sync cycle is idempotent: re-running the same sync cycle does not create duplicate lead records
- System maintains a sync audit log per integration per tenant: timestamp, records processed, errors, and retry count; retained for 90 days

### Reliability

- System maintains ≥99.5% uptime monthly, excluding pre-announced maintenance windows
- Scheduled maintenance windows are announced ≥24 hours in advance via in-app banner and email
- LSA lead and job data persists through sync outages; no records are lost during downtime periods
- Database backups run daily; point-in-time recovery is available for the most recent 30 days
