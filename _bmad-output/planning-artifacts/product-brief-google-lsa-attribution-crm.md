---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/google-lsa-attribution-crm.md
  - _bmad-output/planning-artifacts/research/market-google-lsa-home-services-crm-research-2026-11-26.md
  - _bmad-output/planning-artifacts/research/market-google-lsa-trades-crm-research-2026-11-22.md
workflowType: product-brief
lastStep: 6
project_name: google-lsa-attribution-crm
date: '2026-12-23'
author: Root
---

# Product Brief: Google LSA Attribution CRM for Home Services

---

## Executive Summary

Home service businesses — HVAC, plumbing, electrical, carpet cleaning, roofing — are collectively spending over $2 billion annually on Google Local Services Ads, the fastest-growing paid channel in their industry. Yet every shop flying this channel is operating blind: Google's dashboard shows leads, not jobs. No affordable CRM closes the loop from an LSA lead to a paid invoice.

The gap is structural. The two dominant SMB platforms (Jobber and HouseCallPro) cover the $29–$299/month tier but offer zero native Google Ads attribution. ServiceTitan does it right, but only inside a $500–$6,500/month enterprise suite that's inaccessible to 80%+ of the market. The only direct competitor — Crewbird, a solo-founder project — proves the concept in carpet cleaning but hasn't touched HVAC, the market ten times larger.

A new urgency arrived in August 2026: Google began migrating all Local Services Ads into Performance Max campaigns, eliminating the standalone LSA dashboard and wiping historical reporting data at migration. Businesses that haven't captured their attribution history independently lose it permanently on migration day.

**The product:** A focused "Local Attribution CRM" for HVAC and plumbing shops — built around a single killer feature no competitor offers at any price under $500/month: a closed-loop ROAS dashboard that shows exactly which Google leads turned into booked jobs and what revenue they generated. The CRM layer (quotes, jobs, invoices, mobile tech app) makes the attribution data sticky and actionable. At $99/month, it costs less than one wasted LSA lead.

**The window:** 18–24 months before HouseCallPro — the most likely incumbent to respond — ships a comparable feature. The PMax migration is creating a time-sensitive acquisition angle right now that no competitor has yet positioned against.

**Target:** Launch in HVAC (median $11,705/month LSA spend, 9.55x closed ROAS — the clearest ROI story available), expand to plumbing and electrical within six months. Capture 2% of the addressable US market (≈47,500 shops) = $1.1M ARR. Capture 5% = $2.8M ARR. Realistic 12-month goal: 1,500 paying customers at $99/month = $1.78M ARR.

---

## Core Vision

### Problem Statement

HVAC and plumbing shop owners spend $1,000–$12,000/month on Google Local Services Ads — now restructured as Performance Max campaigns — and cannot answer one fundamental question: **which of my leads actually made me money?**

The attribution stack is broken at every seam:

1. **Google Ads / Performance Max** → shows ad spend and conversion events (leads)
2. **CRM (Jobber / HouseCallPro / spreadsheet)** → shows booked jobs
3. **Invoicing (QuickBooks / Wave)** → shows completed revenue
4. **Phone system (RingCentral / Google Voice)** → shows call logs

None of these systems talk to each other at the job level. The manual workaround — matching phone numbers from the Google dashboard against CRM records weekly — is a process that virtually no shop does consistently. The result: shops reallocate ad budgets based on gut feel, not data. Bad LSA categories keep burning money; high-ROAS categories get starved.

The crisis intensified in August 2026 when Google began migrating all LSA accounts into Performance Max. The standalone LSA app is gone. Historical reporting data does not transfer at migration — businesses lose every backwards-looking benchmark on day one. Those who haven't been capturing attribution data independently have no history left.

### Problem Impact

**Financial impact on a typical HVAC shop:**

- Median LSA spend: $4,766/month (888-contractor tracked sample, February 2026)
- Average HVAC shop: $11,705/month during peak season
- A 20% reallocation from low-ROAS to high-ROAS categories — achievable with attribution data — recovers $953–$2,341/month in effective budget
- At a 9.55x average closed ROAS, every $1,000 of wasted LSA spend represents $9,550 in foregone revenue

**Operational impact:**

- Shops that cannot attribute LSA leads cannot dispute unbillable leads (spam calls, out-of-area requests) — each missed dispute costs $51–$57 in unbilled lead charges
- Without per-category attribution, shops have no basis for seasonal budget planning or LSA category expansion decisions
- After the PMax migration, shops lose all historical LSA benchmarks permanently — removing the only reference point they had for year-over-year planning

**Emotional impact:**

Owner-operators who can't trace their ad spend to revenue experience chronic anxiety about whether marketing "is working." This drives churn from LSA (losing a high-performing channel), over-spending on adjacent channels without attribution, and distrust of agencies and tools that promise attribution but deliver only estimates.

### Why Existing Solutions Fall Short

| Solution | Gap |
|----------|-----|
| **Jobber** ($29–$399/mo) | Zero LSA integration. Google Calendar sync only. No attribution of any kind. |
| **HouseCallPro** ($59–$299/mo) | Syncs LSA leads into Job Inbox — but explicitly lacks per-channel ROAS attribution. UTM/GCLID parameters not stored. Attribution acknowledged as a gap, not on near-term roadmap. |
| **ServiceTitan** ($500–$6,500+/mo) | Solves it via Marketing Pro add-on. Inaccessible to 80%+ of the market due to price, complexity, and 10-tech implementation requirement. |
| **GetRyze.ai** (~$49–99/mo) | LSA reporting tool, not a CRM. Users still need a separate CRM alongside it. Partial solution only. |
| **LeadTruffle** | UTM injection workaround for Jobber/HouseCallPro users. Requires existing CRM, adds friction, doesn't solve the revenue attribution gap. |
| **Crewbird** (early stage) | Solves the problem in carpet cleaning. Not in HVAC or plumbing. Solo founder, pre-scale, unknown pricing. |

The structural reason incumbents can't just add attribution: Jobber and HouseCallPro would need to integrate with the Google Ads API, build a campaign-level data model alongside their job management data model, and ship a ROAS dashboard — not a quarter of work. ServiceTitan has this capability but prices it into oblivion for the target segment.

### Proposed Solution

**A focused "Local Attribution CRM" for home service trades — HVAC first.**

The product's organizing principle: **every dollar spent on Google advertising should be traceable to a specific job outcome and revenue amount in real time.** The CRM layer exists to make that attribution possible, sticky, and actionable.

**The core loop:**

1. Owner connects their Google Ads account (OAuth2) → all LSA/PMax leads ingest automatically every 10 minutes
2. Each lead appears in the CRM as a contact with full Google lead metadata (name, phone, job type, timestamp, ad category, cost)
3. Tech accepts the job, marks it booked, completes it, invoices it — all in the mobile app with minimal taps
4. The attribution dashboard auto-populates: cost per lead, conversion rate, revenue per lead, ROAS — by campaign, by job type, by month, by season
5. Owner sees "my HVAC installation leads are at 11x ROAS; my tune-up leads are at 2x" and reallocates budget immediately

**What makes it a CRM and not just a reporting tool:**

- Full job management: quotes, scheduling, job notes, invoice, payment collection
- Customer history: equipment records, service agreements, follow-up reminders
- Mobile tech app: technicians update job status, record notes, collect signatures in the field
- QuickBooks Online integration: invoices sync to accounting without re-entry
- LSA dispute management: flag unbillable leads, one-click dispute filing

**The PMax migration pitch (time-sensitive):**

"Your historical LSA data disappears when Google migrates your account to Performance Max. Our CRM has been preserving every lead-to-revenue connection — start before your migration date."

### Key Differentiators

**1. The only SMB CRM with closed-loop Google attribution**
Not lead tracking. Not call tracking. Not "conversion events." Actual closed revenue per Google lead source, at $99/month. No competitor offers this below $500/month.

**2. Performance Max migration continuity**
Historical attribution data persists through the migration regardless of what Google renames the channel. This is a time-sensitive differentiator; no competitor has positioned against the PMax data-loss problem.

**3. HVAC-native design**
Built for how HVAC shops actually work: seasonal ROAS analysis (summer installs vs. winter tune-ups are completely different businesses), equipment type tracking, maintenance agreement follow-up. Not a generic CRM adapted for field service.

**4. Structural moat that deepens over time**
Historical attribution data is the switching cost. A shop that has 12 months of job-level Google attribution data in this CRM will not migrate to Jobber even when Jobber adds basic attribution. The historical context is non-portable.

**5. Price creates no barrier**
$99/month equals ~two LSA leads. Any shop spending $1,000+/month on Google LSA has an obvious payback calculation. The sales conversation is "how many leads did you get last month?" not "can you afford this?"

---

## Target Users

### Primary Users

**Persona 1 — Marcus, the HVAC owner-operator**

- **Context:** Marcus runs a 4-tech HVAC shop in Phoenix, Arizona. He's been in business 11 years, started as a technician, bought out his employer. Annual revenue: ~$1.4M. He spends $6,000/month on Google Local Services Ads — it's his primary acquisition channel after taking over from Yelp in 2024.
- **Current tools:** Jobber ($149/month), QuickBooks Online ($80/month), a Google spreadsheet his office manager updates weekly with LSA lead counts. He's on the LSA dashboard every Monday morning trying to figure out what happened last week.
- **Core frustration:** "I know Google is working — I'm getting calls. But I can't tell you if it's profitable. My office manager matches phone numbers by hand. We get it right maybe 60% of the time. The other 40%? No idea." After Google migrated his account to Performance Max in September 2026, his old LSA dashboard went away and he has no historical reference anymore.
- **Decision driver:** Marcus makes buying decisions based on ROI conversations with peers in his HVAC Facebook group. He's not a software buyer by disposition — he buys tools that fix a pain. The attribution pain is felt every Monday morning.
- **Success moment:** Marcus opens the app on a Tuesday and sees "September: $44,200 revenue from 38 Google leads. ROAS 8.2x. Best performing category: AC installation (13.4x). Worst: tune-up only leads (1.8x). Budget recommendation: shift $800 from tune-up category to installation category." He texts his office manager: "No more spreadsheet."
- **Churn trigger:** If the Google connection breaks for more than 2 days or the attribution numbers seem off, Marcus will lose confidence and cancel. Trust and reliability are table stakes.

**Persona 2 — Sandra, the plumbing shop owner growing into management**

- **Context:** Sandra owns a 7-tech plumbing company in Atlanta. She founded it 6 years ago, recently hired an office manager so she can step out of daily dispatch. Annual revenue: $2.1M. LSA spend: $4,200/month. She's evaluating whether to increase LSA budget but doesn't know if current spend is profitable.
- **Current tools:** HouseCallPro ($299/month for MAX), QuickBooks Desktop (migrating to QBO), Google Voice for call tracking attempts.
- **Core frustration:** HouseCallPro syncs her LSA leads into Job Inbox, which is great — but it shows her calls and lead count, not revenue per lead. She can't compare LSA to Yelp ($800/month) on the same basis. She's been asking HouseCallPro support about ROAS attribution for 8 months; they keep saying "it's on the roadmap."
- **Decision driver:** Sandra is more sophisticated than Marcus — she understands the concept of ROAS and actively wants attribution data. She's a likely early adopter willing to switch CRMs for a product that solves this specific problem. She's evaluating this product against continuing to wait for HouseCallPro to ship the feature.
- **Success moment:** Sandra can produce a channel comparison report for her accountant: "LSA: 6.1x ROAS. Yelp: 2.3x ROAS." She doubles down on LSA and cancels Yelp, saving $800/month while improving lead quality. The CRM paid for itself in the first decision.

**Persona 3 — Tyler, the carpet cleaning founder proving the concept (validation segment)**

- **Context:** Tyler runs a 3-van carpet cleaning company in Denver. Similar to Crewbird's initial customer segment. Annual revenue: ~$280K. LSA spend: $900/month.
- **Role:** Tyler represents the simpler validation segment — Crewbird territory. He's a secondary acquisition target for early beta, useful for proving product mechanics before HVAC launch. Lower LTV than HVAC but faster to close.

### Secondary Users

**Office managers / dispatchers:** The person who actually works in the CRM day-to-day — logging jobs, sending quotes, dispatching technicians. Sandra's office manager is in HouseCallPro 6 hours a day. They need the tool to be faster and less confusing than their current CRM, not just "have attribution." For this segment, the CRM UX is the product — the attribution dashboard is a bonus they show the owner each Friday.

**HVAC service technicians:** Use only the mobile app. Update job status, record notes, collect payment. They are not buyers and do not engage with attribution features at all. Their needs: simple job list, fast status updates, offline capability (HVAC techs often work in basements and attics with no signal).

**Google Ads agencies serving home services:** A potential partner channel. Agencies managing LSA/PMax campaigns for HVAC/plumbing clients would benefit from recommending a CRM that shows their campaign attribution — it validates their work. Agencies could become a referral channel (10–15% of revenue for referred customers).

### User Journey

**Marcus's journey:**

**Discovery:** Marcus sees a post in the "HVAC Business Owners" Facebook group: "Switched to [product] 3 months ago. First time I could tell my Google ads manager exactly which campaigns to cut. Saved $1,200/month in wasted LSA spend." He clicks through, watches a 4-minute YouTube demo showing a live ROAS dashboard for an HVAC shop. He recognizes his own Monday-morning frustration immediately.

**Evaluation:** Marcus starts a 14-day free trial. The Google Ads OAuth connection takes 8 minutes (guided flow). His last 90 days of LSA leads import automatically. Within the first session, he sees his historical leads mapped against the jobs his office manager already logged in Jobber. The first attribution report is imperfect (60% match rate from manual import) but enough to show the pattern: his duct cleaning leads have a 1.4x ROAS. He's been paying $51/lead for a $71 job ticket on average.

**First value moment (Day 3):** Marcus calls his Google Ads manager and cuts duct cleaning leads. First time in 11 years he's done this based on data, not instinct.

**Conversion decision (Day 10):** Marcus shows the dashboard to his wife/business partner. "This is what I've been trying to build in a spreadsheet for three years." They upgrade to the paid plan.

**Long-term:** Every Monday morning, Marcus opens the attribution dashboard instead of the LSA app. By month 6, he's added seasonal ROAS tracking — now he knows to increase his installation category budget in April (ROAS: 14x) and throttle it in December (ROAS: 3x). He refers two plumbing contacts in the same Facebook group. He has 14 months of job-level Google attribution history. Switching cost is now very high.

**Office manager onboarding parallel track:** Sandra's office manager takes over the CRM within a week. She migrates open jobs from HouseCallPro using the CSV import tool. By week 3, she's the primary operator. Sandra's experience of the product is entirely through the attribution dashboard Sandra opens once a week.

---

## Success Metrics

**The fundamental success signal:** A customer's LSA/PMax spend-to-revenue ROAS improves measurably within 90 days of using the product because they made a budget reallocation decision based on attribution data they couldn't see before. This is the product's reason for existing — it should produce measurable outcomes, not just data.

### Business Objectives

**12-month business objectives:**

| Objective | Target | Signal |
|-----------|--------|--------|
| Revenue | $1.78M ARR | 1,500 customers × $99/month × 12 |
| LTD launch revenue | $79,800 | 200 customers × $399 LTD |
| CAC (community channels) | <$50 | Reddit, Facebook Groups, YouTube |
| CAC (cold outreach) | <$80 | Outreach to LSA-active shops |
| Payback period | <3 months | At $99/month |
| Net Revenue Retention | >105% | Expansion from Solo → Team tier |
| Churn rate | <3%/month | Attribution data lock-in driving retention |

**6-month milestones:**

- Month 1: 50 paying customers ($4,950/month MRR)
- Month 3: 200 paying customers ($19,800/month MRR)
- Month 6: 500 paying customers ($49,500/month MRR)
- Month 12: 1,500 paying customers ($148,500/month MRR)

**Market position objective:**

Establish brand recognition in r/HVAC, r/plumbing, and Facebook "HVAC Business Owners" group as the go-to LSA/PMax attribution CRM before HouseCallPro ships a comparable feature (estimated 18–24 months).

### Key Performance Indicators

**Acquisition KPIs:**

- **New trial starts per week:** ≥25 by month 3; ≥75 by month 6
- **Trial-to-paid conversion rate:** ≥25% (industry benchmark for self-serve B2B SaaS is 15–20%; attribution demonstration within trial should exceed this)
- **CAC by channel:** Track Reddit, Facebook Groups, YouTube, cold outreach, referral separately; optimize toward channels below $50 CAC

**Activation KPIs (the most important leading indicators):**

- **Google Ads connection rate within 24 hours of trial start:** ≥70%
  - If this fails, users cannot see the core value; this is the critical first activation step
- **First ROAS report generated within 7 days:** ≥60%
  - This is the "aha!" moment; users who see this report convert at 3x the rate of those who don't
- **Lead-to-job match rate by Day 30:** ≥75% (measures data quality and attribution accuracy)

**Engagement KPIs:**

- **Weekly attribution dashboard opens (by paying customers):** ≥80%
  - If Marcus isn't checking the dashboard weekly, the product hasn't replaced his Monday-morning LSA routine
- **Google Ads spend tracked per customer:** ≥$1,000/month average
  - Validates that target segment (shops that actually spend on LSA) is being acquired, not tire-kickers
- **Jobs logged per active customer per month:** ≥30
  - Signals the CRM is being used as an operational tool, not just an attribution dashboard

**Retention and expansion KPIs:**

- **Monthly churn rate:** ≤3% (targeting <2% after month 6 as attribution history builds)
- **Upgrade rate (Solo → Team):** ≥15% within 6 months of paying
- **NPS:** ≥40 within 60 days of onboarding; ≥60 by month 12
- **Referral rate:** ≥20% of new customers attributed to peer referral by month 6

**Attribution outcome KPIs (product efficacy, not just usage):**

- **Customers who make a documented budget reallocation within 90 days:** ≥40%
  - Ask in in-app survey: "Have you changed your LSA/Google Ads budget allocation based on data from [product]?"
- **Average ROAS improvement reported by customers at 90 days:** ≥15%
  - Collect via quarterly NPS survey with ROAS tracking question
- **PMax migration concerns cited in trial sign-up reason:** ≥25% by Q1 2027
  - Validates the PMax migration acquisition angle

---

## MVP Scope

### Core Features

**The MVP must answer one question perfectly:** "Which of my Google leads actually made me money?" Every feature included in the MVP must directly enable or enhance this answer.

**Feature 1: Google Ads API Integration (must-have; product lives or dies here)**

- OAuth2 connection flow — guided, 8-minute setup targeting non-technical owner
- Automatic lead ingest from Google Ads Performance Max with LSA lead data (name, phone, job type, ad category, cost, timestamp)
- Lead refresh every 10 minutes (Crewbird's standard; establishes parity)
- Fallback: CSV import of Google Ads Lead Report for shops whose accounts aren't yet on Performance Max
- Coverage: LocalServicesLead API resource + ProvideLeadFeedback endpoint under the new PMax structure
- Google Ads Manager Account (MCC) onboarding guide for shops that need MCC setup to enable API access

**Feature 2: Job Management (the attribution connector)**

- Lead → Quote → Job → Invoice simplified workflow (5 screens max, mobile-first)
- Job status: New Lead / Contacted / Booked / In Progress / Completed / Invoiced / Paid / Cancelled
- Job value: invoice amount captured at completion (required for ROAS calculation)
- Customer record: name, phone, address, service address, notes
- Technician assignment: assign jobs to techs; tech sees their job list in mobile app
- Basic scheduling: date/time slot on job; calendar view for dispatcher

**Feature 3: ROAS Attribution Dashboard (the core value proposition)**

- Real-time metrics: total Google spend (from Google Ads), total leads, total booked jobs, total revenue from Google leads, closed ROAS
- Breakdowns: by ad category/campaign, by job type, by month, by technician
- Conversion funnel: leads → booked → completed → invoiced (shows drop-off at each stage)
- Lead-to-job matching: automatic phone number match; manual override UI for unmatched leads
- PMax migration panel: "Leads captured since [date] — your attribution history is preserved"
- Export: CSV export of all attribution data (for shops that want to bring data to agencies)

**Feature 4: Mobile Technician App (iOS + Android)**

- Job list for the day (filtered to assigned technician)
- Status updates: one-tap status changes with optional note
- Invoice amount entry at job completion (triggers ROAS update)
- Photo capture on job (optional, stored with job record)
- Offline mode: status updates queue and sync when connection restored (critical for attic/basement HVAC work)
- Push notifications: new job assigned, schedule change

**Feature 5: QuickBooks Online Integration**

- One-click sync: completed invoices push to QBO as invoices under the right customer
- Two-way customer sync: existing QBO customers importable into the CRM
- Payment recording: payments recorded in app reflected in QBO
- Scope: QBO only for MVP (QuickBooks Desktop and other accounting tools: post-MVP)

**Feature 6: LSA Dispute Management**

- Flag lead as "not chargeable": wrong service, out-of-area, spam call, duplicate
- One-click dispute filing: pre-populated dispute form for Google using lead metadata
- Dispute tracking: status of filed disputes, credits received, success rate
- Impact: each recovered dispute averages $51–$57 in credited LSA spend — obvious ROI

**Feature 7: Historical Attribution Export / PMax Migration Tool**

- Export button: download full lead-to-job-to-revenue attribution history as CSV
- Framing in UI: "Your data is yours — download your complete Google attribution history anytime"
- PMax migration onboarding: "Connect before your migration date to preserve your attribution history" — wizard that explains the data loss risk and urgency

### Out of Scope for MVP

The following are explicitly deferred to prevent scope creep. Each represents genuine future value but would add weeks to MVP delivery without contributing to the core attribution proof-of-concept.

| Feature | Rationale for Deferral |
|---------|----------------------|
| Multi-channel attribution (Yelp, Thumbtack, Angi, referral) | Google/LSA is the universal pain point; multi-channel is a later expansion |
| ServiceTitan / Jobber / HouseCallPro data import tool | Useful for switchers but not for new-to-CRM customers; reduces initial scope |
| Automated SMS/email follow-up sequences | Customer communication automation is a full product feature; not core to attribution |
| AI lead quality scoring | Compelling feature; requires training data; defer to month 6 |
| Competitive intelligence (LSA auction data) | Nice to have; Google Ads API data availability unclear; not core to MVP |
| Multi-location support | <5% of target segment has multiple locations; defer to growth tier |
| Maintenance agreement tracking | Valuable for HVAC retention; not part of attribution core loop |
| Zapier / API integrations | Extensibility is v2; focus on direct integrations that matter most |
| AppSumo launch | Secondary channel; pursue direct community channels first |
| Canadian / UK / Australian support | Phase 2 international expansion; US market is sufficient for MVP |

### MVP Success Criteria

The MVP is successful when it answers "yes" to all three validation questions:

**1. Does the core attribution loop work reliably?**
- 70%+ of trial users successfully connect Google Ads on day one
- 60%+ of trial users generate their first ROAS report within 7 days
- Lead-to-job automatic match rate ≥75% across the customer base
- Zero cases of attribution data loss through Google PMax migration

**2. Does the attribution data drive real business decisions?**
- 40%+ of 90-day customers report changing their LSA budget allocation based on product data
- Average NPS ≥40 at 60-day mark
- Qualitative: at least 5 documented case studies where a customer made a measurable ROI decision using the product (target: "saved $X/month by cutting low-ROAS category")

**3. Is the business model viable?**
- 25%+ trial-to-paid conversion rate
- Monthly churn ≤3%
- CAC < 3-month LTV at all primary acquisition channels
- 200+ paying customers within 6 months of launch

**Go/no-go decision point (Month 3):** If trial-to-paid conversion is below 15% or the Google connection rate is below 50%, pause paid acquisition and diagnose onboarding before scaling.

### Future Vision

**Phase 2 (Months 6–12): Multi-channel attribution and plumbing/electrical expansion**

The natural moat-deepener: once customers trust their Google attribution data, they want the same clarity for every channel. Add Yelp, Thumbtack, Angi, and referral tracking with unified ROAS comparison. This creates the "attribution specialist" position that is structurally impossible for HouseCallPro to replicate quickly because it requires partnership integrations across competitors.

Expand verticals: plumbing and electrical are identical attribution problems with identical buyer profiles. Same product, different onboarding copy and community channels. Doubles addressable market with <10% product changes.

**Phase 3 (Months 12–24): Intelligence layer and acquisition target positioning**

With 2,000+ customers and 24+ months of attribution data across trades, job types, and geographies, the product owns a unique dataset: **aggregated, anonymized LSA ROAS benchmarks by trade, by season, by metro area.** This dataset is a defensible competitive moat no competitor can replicate without the same customer base.

Product expansion: "HVAC shops in Phoenix average 12.3x ROAS on AC installation leads in June. You're at 8.1x. Here's what the top performers do differently." Benchmark intelligence as a premium tier feature.

Pricing expansion: Introduce % of ad spend pricing option for larger accounts (e.g., 1% of monthly Google spend, capped at $499/month) alongside flat-rate tiers. At $6,000/month Google spend, 1% = $60/month — below the flat $99 rate — incentivizing high-spend shops to convert.

**Phase 4 (Years 2–3): Platform and acquisition**

Multi-location attribution for growing shops (5–20 locations). Google Business Profile integration for organic local ranking correlation with paid attribution. Consumer financing integration (Wisetack-style) for HVAC installs averaging $5,000–$15,000.

The 2,000-customer milestone with strong NPS and retention makes the product an attractive acquisition target for HouseCallPro, Workiz, or a private-equity-backed trades software roll-up — an M&A category that has been highly active since 2022. The product's value at acquisition is primarily its attribution data depth and the customer trust established before incumbents responded.

**The long-term vision:**

Every dollar a home service business spends on any marketing channel should be traceable to a specific job, a specific invoice, and a specific revenue amount — in real time, without a spreadsheet, without an agency, without ServiceTitan pricing. This product makes that vision true for the 85,000+ US shops in the $29–$299/month tier who have been invisible to both Google and their own CRM.

---

## Technical Considerations

*Included as context for the subsequent PRD and architecture phases.*

**Google Ads API — primary technical dependency:**

- The Google Ads API's `LocalServicesLead` resource and `ProvideLeadFeedback` endpoint are the data source for all LSA/PMax lead attribution
- Requires OAuth2 with Google Ads scope; shops without a Google Ads Manager Account (MCC) will need MCC setup — this is the primary onboarding friction point and must be a guided flow
- API access tier: Standard Access (500 operations/day) is sufficient for MVP; apply for Basic Access at 500 customers
- Performance Max API is well-documented; the product must be built on Google Ads API (not any LSA-specific endpoint), which will remain stable through the PMax transition

**Recommended tech stack (for architecture phase):**

- Backend: Node.js or Python; PostgreSQL for job/attribution data
- Frontend: React (web dashboard for owner/office manager) + React Native or Flutter (mobile tech app)
- Google Ads API: official `google-ads-api` client library
- QuickBooks integration: Intuit QuickBooks Online API (OAuth2)
- Real-time lead ingest: webhook or polling (10-minute intervals)
- Deployment: AWS or GCP; prefer managed services to minimize ops burden for a small team

**Data model insight from Crewbird:** Crewbird's PostgreSQL implementation reportedly uses ~130 tables and ~200 migrations — suggesting that a full FSM/CRM data model is significantly more complex than it appears. The MVP should prioritize a lean, attribution-first schema and defer full FSM complexity to later phases.

---

## Competitive Positioning Summary

**Primary position:** "The first CRM that tells HVAC and plumbing shops which Google leads — LSA or Performance Max — actually make them money. At $99/month, not $500."

**Secondary position (PMax migration window):** "Your historical LSA data disappears when Google migrates your account. Our CRM preserves every lead-to-revenue connection — start before your migration date."

**Against Jobber:** "Jobber manages your jobs. We tell you which Google ads are worth paying for."

**Against HouseCallPro:** "HouseCallPro syncs your LSA leads. We show you which ones made you money."

**Against ServiceTitan:** "ServiceTitan has attribution — in a $500/month enterprise product. We have the same feature at $99/month for shops that don't need 50 other features they won't use."

**Against Crewbird:** "Crewbird built this for carpet cleaning. We built it for HVAC and plumbing — the trades spending 10x more on Google ads."

---

*Product Brief completed: 2026-12-23*
*Next step: Create PRD (create-prd workflow) using this brief as foundation*
