---
stepsCompleted: [step-01-init.md, step-02-discovery.md, step-02b-vision.md, step-02c-executive-summary.md, step-03-success.md, step-04-journeys.md, step-05-domain.md, step-06-innovation.md, step-07-project-type.md, step-08-scoping.md, step-09-functional.md, step-10-nonfunctional.md, step-11-polish.md, step-12-complete.md]
inputDocuments:
  - ideas/shortlisted/google-lsa-attribution-crm.md
  - _bmad-output/planning-artifacts/research/market-google-lsa-home-services-crm-research-2026-11-26.md
  - _bmad-output/planning-artifacts/research/market-google-lsa-trades-crm-research-2026-11-22.md
  - _bmad-output/planning-artifacts/briefs/brief-google-lsa-attribution-crm.md
workflowType: prd
project_name: google-lsa-attribution-crm
date: '2026-12-23'
author: Root
classification:
  projectType: saas_b2b
  domain: home_services_crm_adtech
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document: Google LSA Attribution CRM for Home Services

**Author:** Root
**Date:** 2026-12-23
**Project:** google-lsa-attribution-crm

---

## Executive Summary

HVAC and plumbing shop owners spend $1,000–$12,000/month on Google Local Services Ads — now restructured as Performance Max campaigns — and cannot answer one fundamental question: which of their leads actually made them money. The attribution stack is broken at every seam: Google Ads shows spend and lead counts, the CRM shows booked jobs, and invoicing shows revenue, but none of these systems connect at the job level. The result is budget decisions made on gut feel, low-ROAS categories draining resources from high-ROAS categories, and missed lead dispute credits averaging $51–$57 each.

This product is a focused "Local Attribution CRM" for HVAC and plumbing shops. Its organizing principle: every dollar spent on Google advertising must be traceable to a specific job outcome and revenue amount in real time. The CRM layer (quotes, jobs, invoices, mobile tech app) makes that attribution data sticky and actionable. The price — $99/month — costs less than two wasted LSA leads, eliminating the ROI justification barrier that blocks adoption of enterprise alternatives like ServiceTitan ($500–$6,500/month).

A new urgency arrived in August 2026: Google began migrating all LSA accounts into Performance Max campaigns, wiping historical reporting data at migration. Businesses that haven't captured their attribution history independently lose it permanently on migration day. This creates a time-sensitive acquisition angle no competitor has yet positioned against.

**12-month target:** 1,500 paying customers at $99/month = $1.78M ARR. Realistic 6-month milestone: 500 customers = $49,500/month MRR. Launch vertical: HVAC (median $11,705/month LSA spend, 9.55x closed ROAS — the clearest ROI story available).

### What Makes This Special

**The only SMB CRM with closed-loop Google attribution below $500/month.** Not lead tracking. Not call tracking. Not "conversion events." Actual closed revenue per Google lead source, organized by ad category, by month, by season — feeding directly into the business decision: which LSA campaigns are worth paying for.

Three structural advantages compound over time:

1. **Historical data moat:** A shop with 12 months of job-level Google attribution data in this CRM will not migrate to Jobber even when Jobber adds basic attribution. The historical context is non-portable and irreplaceable.
2. **PMax migration window:** Google's August 2026 PMax migration destroyed standalone LSA dashboards and historical data for shops that hadn't independently captured it. The pitch — "preserve your attribution history before migration day" — is time-sensitive and no competitor has claimed this territory.
3. **Price-to-value gap:** The closest full-featured competitor (ServiceTitan Marketing Pro) requires a $500–$6,500/month enterprise suite. The closest direct analog (Crewbird) addresses carpet cleaning, not HVAC — a market 10x larger. The gap is a structural vacuum, not a temporary opening.

### Project Classification

- **Project Type:** SaaS B2B — web application with mobile companion app
- **Domain:** Home Services CRM / Ad-Tech Attribution
- **Complexity:** Medium — Google Ads API integration introduces external dependency risk; FSM/CRM data model is known but non-trivial; no regulated data (HIPAA, PCI) beyond standard payment processing
- **Project Context:** Greenfield — no existing codebase or customer base

---

## Success Criteria

### User Success

A customer's success is defined by one outcome: making a documented budget reallocation decision based on attribution data they couldn't see before. Everything else — activation metrics, engagement rates, NPS scores — are proxies for this outcome.

**Primary success moments (in sequence):**

1. **Day 1 — Connection:** Owner connects their Google Ads account via OAuth2 and sees their last 90 days of LSA leads appear in the CRM within 15 minutes. The first sign of life.
2. **Day 3–7 — Insight:** Owner generates their first ROAS report and sees a category breakdown they've never had before. For many, this will be the first time they've seen their duct cleaning leads earn 1.4x ROAS while their AC installation leads earn 13x.
3. **Day 10–21 — Action:** Owner makes a concrete budget or category change based on attribution data — cuts a low-ROAS category, calls their Google Ads manager, asks why tune-up leads have 60% less revenue than installation leads.
4. **Month 3–6 — Habit:** The CRM attribution dashboard replaces the Monday-morning LSA routine. Weekly check is automatic. The spreadsheet is gone. The office manager runs the daily CRM operations; the owner opens the dashboard weekly.
5. **Month 6–12 — Lock-in:** Seasonal ROAS patterns become visible. The owner can compare June vs. December ROAS for each category. Historical data depth makes switching cost real and prohibitive.

**User success metrics:**
- Google Ads connection completed within 24 hours of trial start: ≥70% of trial users
- First ROAS report generated within 7 days: ≥60% of trial users
- Lead-to-job automatic match rate by Day 30: ≥75%
- Weekly attribution dashboard opens by paying customers: ≥80%
- Documented budget reallocation decision within 90 days: ≥40% of paying customers

### Business Success

**12-month business objectives:**

| Objective | Target |
|-----------|--------|
| ARR | $1.78M (1,500 customers × $99/month) |
| Monthly churn | ≤3% (targeting <2% after month 6) |
| Trial-to-paid conversion | ≥25% |
| CAC (community channels) | <$50 |
| CAC (cold outreach) | <$80 |
| Payback period | <3 months |
| Net Revenue Retention | >105% |
| NPS at 60 days | ≥40 |
| NPS at 12 months | ≥60 |

**Milestone schedule:**

| Month | Paying Customers | MRR |
|-------|-----------------|-----|
| 1 | 50 | $4,950 |
| 3 | 200 | $19,800 |
| 6 | 500 | $49,500 |
| 12 | 1,500 | $148,500 |

**Go/no-go decision (Month 3):** If trial-to-paid conversion is below 15% or the Google connection rate is below 50%, pause paid acquisition and diagnose onboarding before scaling.

**Market position objective:** Establish brand recognition in r/HVAC, r/plumbing, and Facebook "HVAC Business Owners" group as the go-to LSA/PMax attribution CRM before HouseCallPro ships a comparable feature (estimated 18–24 month window).

### Technical Success

- Google Ads API connection reliability: ≥99.5% uptime on the lead ingestion pipeline
- Lead refresh latency: new leads appear in CRM within 10 minutes of creation in Google Ads
- Attribution data durability: zero cases of attribution data loss through Google PMax migration
- Data accuracy: lead-to-job phone-match accuracy ≥85% when tested against manually-verified ground truth
- Mobile app offline mode: technician job status updates queue reliably when offline and sync within 60 seconds of connection restoration
- API error handling: graceful degradation when Google Ads API is unavailable (cached data shown, alert surfaced, no data loss)

### Measurable Outcomes

**Attribution efficacy (product outcome, not usage):**
- Customers who report making a documented LSA budget reallocation within 90 days: ≥40%
- Average self-reported ROAS improvement at 90 days: ≥15%
- Dispute credits recovered per customer per month: tracked and shown in-app as concrete dollar value

**Competitive displacement:**
- Customers migrating from Jobber or HouseCallPro: ≥30% of new paying customers by month 6
- Customers citing "competitor doesn't have attribution" as primary switch reason: ≥50% of Jobber/HCP migrants

---

## Product Scope

### MVP — Minimum Viable Product

The MVP answers one question perfectly: "Which of my Google leads actually made me money?" Every included feature either directly enables or enhances this answer.

**MVP scope (Phase 1):**

1. **Google Ads OAuth2 Integration** — guided 8-minute setup flow; automatic lead ingestion from Performance Max / LSA lead data (name, phone, job type, ad category, cost, timestamp); 10-minute refresh cycle; CSV import fallback for pre-API shops
2. **Job Management** — Lead → Quote → Job → Invoice simplified workflow (5 screens max, mobile-first); 8 job status states; customer record with service history; technician assignment; basic date/time scheduling
3. **ROAS Attribution Dashboard** — real-time metrics (total spend, leads, booked jobs, revenue from Google leads, closed ROAS); breakdowns by ad category, job type, month; conversion funnel (leads → booked → completed → invoiced); phone-number-based lead-to-job matching with manual override
4. **Mobile Technician App (iOS + Android)** — daily job list; one-tap status updates; invoice amount entry; photo capture; offline mode with sync queue; push notifications
5. **QuickBooks Online Integration** — one-click invoice sync to QBO; two-way customer sync; payment recording
6. **LSA Dispute Management** — flag unchargeable leads; pre-populated dispute form; dispute status tracking and credits received
7. **PMax Migration Tool** — historical attribution export (CSV); "preserve your data" onboarding wizard; migration date tracking and urgency messaging

**What is explicitly deferred to prevent scope creep:**
- Multi-channel attribution (Yelp, Thumbtack, Angi, referral)
- ServiceTitan / Jobber / HouseCallPro data import tool
- Automated SMS/email follow-up sequences
- AI lead quality scoring
- Competitive intelligence (LSA auction data)
- Multi-location support
- Maintenance agreement tracking
- Zapier / API integrations
- AppSumo launch
- Canadian / UK / Australian support
- QuickBooks Desktop support

### Growth Features (Post-MVP)

**Phase 2 (Months 6–12):**
- Multi-channel attribution: Yelp, Thumbtack, Angi, and referral tracking with unified ROAS comparison
- Plumbing and electrical trade expansion (same product, different onboarding copy and community channels)
- ServiceTitan / Jobber / HouseCallPro CSV import tool for switchers
- Automated follow-up sequences (SMS/email) for open leads
- AI lead quality scoring (requires training data from first 500 customers)
- Team tier upgrade ($149/month): multi-user dispatch, role-based permissions

### Vision (Future)

**Phase 3 (Months 12–24):**
- Aggregated, anonymized LSA ROAS benchmarks by trade, season, metro area — "HVAC shops in Phoenix average 12.3x ROAS on AC installation leads in June. You're at 8.1x."
- Percentage-of-ad-spend pricing tier (1% of monthly Google spend, capped at $499/month) for high-spend shops
- Multi-location support for growing shops (5–20 locations)
- Google Business Profile integration for organic/paid correlation
- Consumer financing integration (Wisetack-style) for high-ticket installs

---

## User Journeys

### Journey 1: Marcus — HVAC Owner-Operator (Primary Happy Path)

Marcus runs a 4-tech HVAC shop in Phoenix. He spends $6,000/month on Google Local Services Ads. His office manager matches phone numbers by hand against their Jobber records weekly; they get attribution right about 60% of the time. His Google account migrated to Performance Max in September 2026 and his old LSA dashboard disappeared, taking his historical benchmarks with it.

**Discovery:** Marcus sees a post in the "HVAC Business Owners" Facebook group: "First time I could tell my Google Ads manager exactly which campaigns to cut. Saved $1,200/month in wasted LSA spend." He clicks through, watches a 4-minute YouTube demo showing a live ROAS dashboard for an HVAC shop. He recognizes his Monday-morning frustration immediately.

**Trial start (Day 1):** Marcus lands on the signup page, starts a 14-day free trial. The Google Ads OAuth connection flow is guided, step-by-step — he connects in 8 minutes without calling support. His last 90 days of LSA leads import automatically. He sees his leads in a list with Google metadata he's never had before: ad category, cost per lead, job type requested.

**First insight (Day 3):** Marcus opens the ROAS dashboard. His duct cleaning leads are at 1.4x ROAS — $51/lead for a $71 average job. He calls his Google Ads manager the same day and cuts the duct cleaning category. First budget decision based on data in 11 years.

**Conversion (Day 10):** Marcus shows the dashboard to his wife and business partner. "This is what I've been trying to build in a spreadsheet for three years." They upgrade to paid. The office manager takes over daily CRM operations in week 2.

**Month 6:** Marcus has seasonal ROAS data. April AC installation: 14x ROAS. December tune-up: 3x ROAS. He increases installation budget in March every year going forward. He has 9 months of job-level Google attribution history. He refers two plumbing contacts in the same Facebook group.

**Journey requirements revealed:** Google Ads OAuth2 guided flow, automatic lead ingestion, ROAS dashboard with category breakdown, historical data preservation, mobile CRM for office manager, in-app referral mechanism.

---

### Journey 2: Sandra — Plumbing Shop Owner, Switching from HouseCallPro

Sandra owns a 7-tech plumbing company in Atlanta ($2.1M annual revenue, $4,200/month LSA spend). She's been on HouseCallPro MAX ($299/month) for three years. HouseCallPro syncs her LSA leads into Job Inbox, which she values — but it shows her call counts and lead volume, not revenue per lead. She's asked HouseCallPro about ROAS attribution for 8 months; they keep saying "it's on the roadmap."

**Trigger:** Sandra sees the product mentioned in a reply to her HouseCallPro support ticket: "HCP still doesn't have this — I switched to [product] 4 months ago."

**Evaluation:** Sandra starts a free trial and runs her existing HouseCallPro data alongside the new CRM for two weeks. She's more sophisticated than Marcus — she explicitly wants a channel comparison report to show her accountant. Within day 5 she has: "LSA: 6.1x ROAS. Yelp: 2.3x ROAS." (Yelp data from manual entry, as multi-channel is Phase 2.)

**Migration decision (Day 12):** Sandra migrates open jobs via CSV import (available in Phase 2; for MVP she re-enters current open jobs — her office manager does this in one afternoon). She cancels Yelp ($800/month) and doubles LSA budget based on the channel comparison.

**Ongoing use:** Sandra's office manager becomes the primary CRM operator. Sandra sees the attribution dashboard once a week. The CRM paid for itself in the first decision: canceling Yelp saved $800/month vs. $99/month cost.

**Journey requirements revealed:** CSV data migration tool (Phase 2), multi-user access (office manager as operator, owner as viewer), channel comparison view, weekly summary email or in-app digest for owners who check infrequently.

---

### Journey 3: Office Manager / Dispatcher (Daily Operations User)

Sandra's office manager — call her Priya — works in the CRM 6+ hours a day. She was the daily operator in HouseCallPro. Her needs are operational: fast job entry, easy dispatch, clean customer records, and a workflow that doesn't add clicks.

**Daily workflow:** Priya opens the CRM at 7:30 AM. New overnight leads from Google are already imported — she sees them in the "New Leads" queue with the caller's name, phone number, job type requested, and estimated lead cost. She calls each lead, qualifies them, and books appointments. Each interaction is logged in 2 taps: "Contacted → Booked" with a date/time slot.

**Job day:** She dispatches the morning run from the scheduling calendar view. Each tech sees their jobs in the mobile app. When a tech marks a job "Completed" and enters the invoice amount in the mobile app, the ROAS dashboard updates in real time.

**Friday report prep:** Priya exports the week's attribution data to send to their Google Ads agency. The agency uses this to recommend budget shifts for Monday.

**Frustration scenario:** A lead calls about a service area they don't cover. Priya flags it as "not chargeable — out of area" and files a one-click LSA dispute. The credit shows up in the dispute tracking panel 3–5 days later.

**Journey requirements revealed:** New leads queue with Google metadata, one-tap status progression, scheduling calendar, mobile-app job updates feeding back to web dashboard, dispute filing workflow, attribution data export, agency sharing capability.

---

### Journey 4: Field Technician (Mobile App User)

Carlos is an HVAC tech who doesn't engage with attribution at all. He uses only the mobile app. His journey is entirely operational.

**Morning:** Carlos opens the mobile app. He sees his 4 jobs for the day in time-slot order: address, customer name, job type, any notes from dispatch. He taps "On my way" for the first job — the customer gets a notification (Phase 2 feature), and dispatch sees his status update.

**On the job:** Carlos finishes an AC installation. He enters the invoice amount ($4,800) in the app — this is the number that feeds the ROAS calculation. He takes 3 photos of the completed installation and collects a signature on-screen. He taps "Completed."

**Basement scenario:** Carlos is in a basement doing a furnace repair. No signal. He taps "Completed" anyway. The status update queues locally and syncs when he gets back to the truck. The office manager sees the update appear 90 seconds later.

**Journey requirements revealed:** Minimal-tap mobile UI, status updates with optional note, invoice amount field at job completion, photo capture, offline mode with sync queue, push notifications for new assignments.

---

### Journey 5: Google Ads Agency (Partner/Secondary User)

An HVAC-focused Google Ads agency manages LSA/PMax campaigns for 15 shops. They currently have no visibility into which campaigns produce actual revenue — they optimize on lead volume and cost-per-lead proxies. When a client uses this CRM, the agency can receive a weekly attribution export and finally optimize on ROAS rather than lead count.

**Referral journey:** Agency account manager recommends the CRM to all their HVAC clients during the PMax migration window ("you need to preserve your attribution history before Google migrates your account"). They become a referral channel earning 15% of referred customer revenue for 12 months.

**Data access:** Agency receives a weekly email with their client's attribution CSV, or accesses a read-only agency view (Phase 2).

**Journey requirements revealed:** Agency-facing attribution export format, referral tracking and commission system (Phase 2), read-only agency view with client permission grant (Phase 2).

---

### Journey Requirements Summary

| Capability Area | Revealed By Journey |
|----------------|---------------------|
| Google Ads OAuth2 guided setup | Marcus (J1) |
| Automatic lead ingestion and 10-min refresh | Marcus (J1), Priya (J3) |
| ROAS dashboard with category/season breakdowns | Marcus (J1), Sandra (J2) |
| Historical attribution export (PMax migration) | Marcus (J1) |
| New leads queue with Google metadata | Priya (J3) |
| One-tap job status progression | Priya (J3), Carlos (J4) |
| Scheduling calendar view | Priya (J3) |
| Invoice amount entry at job completion | Priya (J3), Carlos (J4) |
| Dispute filing and credit tracking | Priya (J3) |
| Mobile app with offline mode | Carlos (J4) |
| Attribution CSV export | Priya (J3), Agency (J5) |
| Referral tracking and commission | Agency (J5) — Phase 2 |
| Read-only agency view | Agency (J5) — Phase 2 |

---

## Domain-Specific Requirements

### Google Ads API Integration Constraints

The Google Ads API is the product's single most critical external dependency. All lead attribution data flows through it; if it fails, the product's core value proposition fails.

**API resource dependencies:**
- `LocalServicesLead` resource: contains lead ID, creation time, lead type, phone number, job type, consumer name, ad category, and lead charge amount
- `ProvideLeadFeedback` endpoint: used to submit booked/converted lead signals back to Google (improves ad targeting; required for dispute eligibility)
- `LocalServicesVerificationArtifact`: for GBV (Google Business Verification) status checks relevant to dispute eligibility

**Access tiers and application requirements:**
- Standard Access (500 operations/day): sufficient for MVP up to ~500 customers
- Basic Access (15,000 operations/day): required at 500+ customers; application required
- Developer token: required before OAuth2 flows are possible; apply immediately at product start
- Google Ads Manager Account (MCC): many small shops do not have an MCC and cannot connect their LSA/PMax account to the API without one; the onboarding flow must include guided MCC setup as a primary path, not an edge case

**PMax migration technical context:**
- As of August 2026, Google has migrated LSA campaigns into Performance Max. The `LocalServicesLead` API resource continues to function under the new structure for shops that have completed migration.
- Shops mid-migration may have split reporting periods. The CRM must handle both pre- and post-migration lead data in a unified timeline.
- Historical LSA reporting data (prior to migration) is NOT available via API — it must have been captured before migration day. The PMax migration pitch is accurate: shops that connect before migration preserve history; those who connect after cannot recover it.

**API reliability design:**
- All Google Ads API calls must be asynchronous with retry logic (exponential backoff with 3 retries)
- Lead data must be stored locally at first ingestion; subsequent refreshes are updates, not replacements
- The CRM must function in read-only mode (show cached data) if Google Ads API is unavailable, with a clear status indicator and estimated recovery time
- Google Ads API rate limit errors must be handled gracefully with queue backpressure, not dropped

### QuickBooks Online API Constraints

- OAuth2 (OAuth 2.0 authorization code grant) with token refresh
- Sandbox environment must be used for all development and staging
- QBO webhooks available for real-time sync; polling as fallback
- Invoice sync: use `Invoice` entity; link to `Customer` entity using phone number or name matching
- Rate limits: 500 requests per minute per realm ID; well within MVP usage
- QBO API version: V3 is current; V2 deprecated

### Data Privacy and Retention

- LSA lead data contains PII (name, phone number): must be encrypted at rest and in transit
- Customer service records contain address and equipment data: encrypted at rest
- Payment records: payment amount is stored but no raw payment card data (use Stripe or equivalent tokenization)
- Data retention: retain lead and job data for minimum 36 months (required for meaningful YoY seasonal analysis)
- GDPR: not applicable for MVP (US market only); defer EU compliance to Phase 2 international expansion

### Compliance and Technical Constraints

- Google Ads API Terms of Service prohibit reselling raw API data to third parties; attribution reports shown to customers are acceptable
- Google requires a valid developer token and approved OAuth2 application before production use; this is on the critical path for launch
- Phone number matching for lead attribution: exact match only for automatic attribution; fuzzy matching as a manual review suggestion (never automatic to avoid false positives)
- Dispute filing via `ProvideLeadFeedback` requires the lead to be within 30 days of creation; the CRM must surface dispute eligibility windows prominently

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**Primary innovation: Closed-loop attribution for a channel that has no native closed-loop tooling**

Google Local Services Ads / Performance Max generates leads but has no mechanism to follow a lead through to a completed job and invoiced revenue. The gap between Google's "this lead happened" event and the shop's "this job was paid" event is unbridged by any tool at the $29–$499/month price tier. Closing this loop requires:

1. API-level ingestion of lead metadata (cost, category, timestamp)
2. Real-time job outcome recording (completion status, invoice amount) in a CRM that the same business uses operationally
3. A data model that links these two records by phone number and customer identity across two separate event streams

This is conceptually simple but structurally impossible to bolt onto an existing CRM without a major data model and integration investment. It's not a feature — it's a product architecture decision.

**Secondary innovation: Historical attribution persistence through a channel discontinuation event**

Google's August 2026 PMax migration destroyed standalone LSA reporting dashboards and historical data. Shops using this CRM before migration day have an asset — a complete, queryable job-level attribution history — that shops who didn't have no way to reconstruct. This creates a time-limited moat: the asset's value is highest now (before migration completes industry-wide) and before any competitor positions against it.

### Market Context & Competitive Landscape

Crewbird (Show HN, November 2026) proved the concept in carpet cleaning — 3x ROAS confirmation at a real carpet cleaning company. The founder built it after his father's Windows CRM was discontinued. Crewbird's existence validates:
- Shop owners will pay for attribution if they can see it
- The Google Ads API integration is feasible (Crewbird is live and working)
- The ICP is real and will switch tools for this feature

The gap: Crewbird is in carpet cleaning. The HVAC market is 10x larger by LSA spend. No competitor has entered HVAC with this product concept.

HouseCallPro (the most likely incumbent to respond) has acknowledged the attribution gap in support tickets but has not shipped a solution after 8+ months of requests. Their estimated timeline to ship comparable features: 18–24 months based on typical product cycle.

### Validation Approach

The innovation is already validated at the concept level (Crewbird). The remaining validation questions are:
1. Will HVAC owners pay $99/month vs. the carpet cleaning price point Crewbird has validated?
2. Will the Google Ads OAuth2 connection rate be high enough to show value in the trial window?
3. Is the attribution data accurate enough that shop owners trust the ROAS numbers?

These are tested through the trial experience, not through further research. The 14-day free trial is the validation instrument. The go/no-go at Month 3 (25% trial-to-paid or halt) is the validation gate.

### Risk Mitigation

- **Google API changes:** Google has committed to maintaining the `LocalServicesLead` resource through the PMax transition. Architecture should isolate all Google Ads API calls behind a service layer that can be adapted if the API changes without rewriting the data model.
- **Crewbird competition:** Crewbird is in carpet cleaning; entering HVAC would require community positioning and product marketing investment in HVAC channels where Crewbird has no presence. The competitive risk is low for the 18-month window.
- **HouseCallPro response:** HCP could ship attribution faster than estimated. The moat is historical data depth — a shop with 12+ months of attribution history has strong switching cost even if HCP catches up on features.

---

## SaaS B2B Specific Requirements

### Project-Type Overview

This is a multi-tenant SaaS B2B product serving small businesses (1–20 employees). Each customer account is a single business entity (a single HVAC or plumbing shop). There is no enterprise multi-organization hierarchy in the MVP.

The product has two distinct interface surfaces:
1. **Web application:** used by business owners and office managers/dispatchers (desktops and laptops)
2. **Mobile application (iOS + Android):** used exclusively by field technicians (iOS and Android smartphones)

### Technical Architecture Considerations

**Multi-tenancy model:**
- Tenant isolation at the database row level (tenant_id on all business-data tables)
- No cross-tenant data access under any circumstances
- Tenant data must be exportable on request (GDPR-readiness, trust signal)

**Authentication and authorization:**
- Email + password authentication with magic link as alternative
- Role-based access:
  - `owner`: full access including billing, settings, attribution dashboard, job management
  - `manager`: job management, customer records, dispatch, reports (no billing, no settings)
  - `technician`: mobile app only — view assigned jobs, update status, record invoice amount
- Google Ads OAuth2 tokens stored per-tenant, encrypted at rest, refreshed automatically

**Subscription and billing:**
- Stripe subscription management
- Plan tiers: Solo ($99/month, up to 3 users), Team ($149/month, up to 10 users)
- 14-day free trial, no credit card required at trial start
- Trial-to-paid conversion: in-app upgrade flow, not sales-assisted for <$299/month plans
- Failed payment: 3-day grace period with dunning emails, then account suspension (data preserved for 30 days before deletion)

**Data model highlights:**
- Core entities: `tenants`, `users`, `leads`, `customers`, `jobs`, `invoices`, `payments`, `google_ads_connections`, `google_leads`, `disputes`
- `google_leads` links to `jobs` via `phone_number_match` (automatic) or `manual_link` (user override)
- `jobs` has FSM states: `new_lead` → `contacted` → `quoted` → `booked` → `in_progress` → `completed` → `invoiced` → `paid` / `cancelled`
- Attribution is computed at query time from `google_leads` join `jobs` join `invoices` — not stored as a precomputed roll-up (keeps data fresh without ETL)

**Integration requirements:**
- Google Ads API: polling every 10 minutes, authenticated per-tenant via OAuth2 access tokens (refresh token stored, access token ephemeral)
- QuickBooks Online API: webhook + polling fallback; OAuth2 per-tenant; sandbox for all non-production environments
- Stripe: webhooks for payment events; customer and subscription objects linked to `tenants` table

### Implementation Considerations

**Mobile app:**
- React Native (single codebase for iOS + Android) preferred to reduce implementation cost for a small team
- Offline-first architecture for job status updates: use local SQLite queue, sync on reconnect
- App Store and Google Play submission requires developer accounts ($99/year Apple, $25 one-time Google)
- Push notifications: Firebase Cloud Messaging (cross-platform)

**Lead ingestion:**
- Background job every 10 minutes per active tenant (or webhook if Google exposes real-time LSA webhooks — verify during implementation)
- Idempotent: re-ingesting the same lead must not create duplicates (use Google lead ID as unique key)
- Backfill: on initial connection, ingest last 90 days of leads automatically

**Phone number matching:**
- Normalize all phone numbers to E.164 format before comparison
- Exact match only for automatic attribution
- Unmatched leads surface in a "Review queue" for manual matching by dispatcher
- Match confidence: `auto_matched`, `manually_matched`, `unmatched` — displayed in attribution UI

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP. The product exists to answer one question ("which Google leads made me money?") for a customer who has never been able to answer it. The MVP is successful when it delivers this answer reliably for 200+ customers within 6 months. All other features are subordinate.

**Resource requirements:** 2–3 engineers (1 backend, 1 frontend/React, 1 mobile/React Native), 1 product/design. The Google Ads API integration is the highest-risk component and should be sequenced first (de-risk before building the full CRM layer).

### MVP Feature Set (Phase 1)

**Core user journeys supported by MVP:**
- Marcus (HVAC owner) — discovery → trial → attribution insight → conversion → weekly dashboard habit
- Priya (office manager) — daily lead management → job dispatch → dispute filing → attribution export
- Carlos (field technician) — mobile job list → status updates → invoice entry → offline sync

**Must-have capabilities:**
1. Google Ads OAuth2 connection with guided 8-minute setup flow
2. Automatic LSA/PMax lead ingestion (10-minute refresh, 90-day backfill)
3. Lead queue with Google metadata (cost, category, phone, timestamp)
4. Job management: lead → quote → job → invoice workflow (5 screens)
5. ROAS attribution dashboard with category and month breakdowns
6. Lead-to-job phone-number matching (auto + manual override)
7. LSA dispute management (flag + one-click filing)
8. Historical attribution CSV export (PMax migration tool)
9. Mobile technician app: job list, status updates, invoice entry, offline mode
10. QuickBooks Online integration: invoice sync, customer sync
11. Role-based access: owner, manager, technician
12. 14-day free trial with Stripe subscription management

### Post-MVP Features

**Phase 2 (Months 6–12):**
- Multi-channel attribution: Yelp, Thumbtack, Angi, referral
- Trade expansion: plumbing, electrical (new onboarding copy, same product)
- CRM data import: HouseCallPro CSV import, Jobber CSV import
- Automated follow-up sequences (SMS/email) for open leads
- Team tier ($149/month): 10 users, advanced dispatch, agency read-only view
- Referral program with agency commission tracking
- AI lead quality scoring (after sufficient training data)

**Phase 3 (Expansion):**
- Aggregated ROAS benchmarks by trade/season/metro
- Percentage-of-ad-spend pricing tier (1%, capped at $499/month)
- Multi-location support
- Google Business Profile correlation layer
- Consumer financing integration

### Risk Mitigation Strategy

**Technical risks:**
- *Google Ads API developer token approval delay (2–4 weeks):* Apply for developer token on Day 1 of development. Build with test accounts while awaiting approval. This is the longest non-code dependency.
- *MCC setup friction for shops without MCC:* Build a guided MCC setup wizard and test it with 5 real HVAC owners before launch. This is the most common onboarding failure point.
- *FSM data model complexity (Crewbird reports ~130 tables):* Start with a lean attribution-first schema. Add FSM complexity iteratively. Do not over-engineer the job state machine for MVP.

**Market risks:**
- *HouseCallPro ships attribution faster than expected:* Historical data depth is the moat. Prioritize getting customers on the product and building attribution history. Early customers with 6+ months of data are protected even if HCP ships.
- *Trial-to-paid conversion below 15%:* Diagnosis framework: measure Google connection rate separately from ROAS report generation. If connection rate is high but ROAS report generation is low, the problem is in the attribution matching flow. If connection rate is low, the problem is in the OAuth2 setup UX.

**Resource risks:**
- *If team is smaller than planned:* Drop QuickBooks Online integration from MVP and ship with manual invoice entry only. The core attribution loop does not require QBO; it requires invoice amounts, which techs can enter in the mobile app.

---

## Functional Requirements

### Google Ads Integration

- FR1: Business owners can connect their Google Ads account via OAuth2 in a guided setup flow requiring no technical expertise
- FR2: Business owners can connect a Google Ads Manager Account (MCC) to enable API access for shops without standalone API access
- FR3: The system automatically ingests LSA/PMax leads from Google Ads every 10 minutes after account connection
- FR4: The system performs a 90-day historical lead backfill automatically on initial account connection
- FR5: Business owners can import Google Ads Lead Report CSV as a manual fallback when API connection is not available
- FR6: Business owners can view the current Google Ads connection status and last successful sync time
- FR7: Business owners and managers can see when their Google account is mid-PMax migration and understand what attribution history has been preserved

### Lead Management

- FR8: Managers and owners can view all incoming Google leads in a queue with associated metadata (name, phone, job type, ad category, cost, timestamp)
- FR9: Managers can progress a lead through status stages: New Lead → Contacted → Quoted → Booked → In Progress → Completed → Invoiced → Paid
- FR10: The system automatically attempts to link Google leads to job records using phone number matching
- FR11: Managers can manually link a Google lead to a job record when automatic matching fails
- FR12: Managers can view all unmatched leads in a "Review Queue" and take action to match or dismiss them
- FR13: Business owners can flag a Google lead as not chargeable (wrong service, out-of-area, spam, duplicate)
- FR14: Business owners can file an LSA dispute for a flagged lead using a pre-populated form with lead metadata
- FR15: Business owners can track the status of filed disputes and view credits received

### Job & Customer Management

- FR16: Managers can create customer records with name, phone, service address, and notes
- FR17: Managers can create job records linked to customer records with job type, scheduled date/time, assigned technician, and notes
- FR18: Managers can view a scheduling calendar showing all jobs by date, with technician assignment visible
- FR19: Managers can assign jobs to technicians from the web interface
- FR20: Technicians can view their assigned jobs for the day in the mobile app
- FR21: Technicians can update job status in the mobile app with optional note
- FR22: Technicians can enter invoice amount at job completion in the mobile app
- FR23: Technicians can capture photos on the job and attach them to the job record
- FR24: Business owners and managers can view full customer history including all past jobs, invoices, and associated Google leads

### ROAS Attribution Dashboard

- FR25: Business owners can view an attribution dashboard showing: total Google Ads spend, total leads, total booked jobs, total revenue from Google leads, and closed ROAS — updated in real time
- FR26: Business owners can filter the attribution dashboard by date range, ad category, job type, and technician
- FR27: Business owners can view a conversion funnel showing lead-to-booked, booked-to-completed, completed-to-invoiced drop-off rates
- FR28: Business owners can view ROAS broken down by ad category to identify high-performing and low-performing lead categories
- FR29: Business owners can view month-over-month ROAS trends to identify seasonal patterns
- FR30: Business owners can export all attribution data as a CSV file for sharing with agencies or accountants

### PMax Migration & Historical Data

- FR31: Business owners see a PMax Migration panel showing leads preserved before their migration date and total attribution history depth
- FR32: Business owners can download their complete historical lead-to-job-to-revenue attribution history as a structured CSV at any time
- FR33: The system handles both pre-migration (standalone LSA) and post-migration (PMax) lead data in a unified attribution view

### Mobile Technician App

- FR34: Technicians can log into the mobile app using their account credentials
- FR35: Technicians receive push notifications when a new job is assigned or their schedule changes
- FR36: Technicians can update job status in the mobile app when offline; updates sync automatically within 60 seconds of connection restoration
- FR37: Technicians can collect a customer signature on-screen at job completion

### QuickBooks Online Integration

- FR38: Business owners can connect their QuickBooks Online account via OAuth2
- FR39: The system automatically syncs completed invoices from the CRM to QuickBooks Online as QBO invoice records
- FR40: Business owners and managers can import existing customers from QuickBooks Online into the CRM

### User Management & Access Control

- FR41: Business owners can invite users by email and assign them one of three roles: owner, manager, or technician
- FR42: Owners have full access to all features including billing, settings, and the attribution dashboard
- FR43: Managers have access to job management, customer records, dispatch, and reports, but not billing or settings
- FR44: Technicians have access only to the mobile app: their assigned jobs, status updates, and invoice entry
- FR45: Business owners can deactivate user accounts without deleting job or attribution history associated with that user

### Subscription & Onboarding

- FR46: Prospective customers can start a 14-day free trial without providing payment information
- FR47: Trial users can upgrade to a paid subscription from within the product without sales assistance
- FR48: Business owners can view and manage their subscription, billing history, and payment method from account settings
- FR49: The system sends automated onboarding emails guiding new trial users through Google Ads connection and first ROAS report generation

---

## Non-Functional Requirements

### Performance

- **Lead ingestion latency:** New Google leads must appear in the CRM within 10 minutes of creation in Google Ads (10-minute polling interval)
- **Dashboard load time:** The ROAS attribution dashboard must load with current data within 3 seconds for accounts with up to 12 months of attribution history (up to ~15,000 leads)
- **Job status updates (mobile):** Technician status updates must reflect in the web dispatcher view within 5 seconds when both parties are online
- **API response times:** All web application interactions must complete within 2 seconds (p95) under normal load

### Security

- **Data encryption:** All PII (lead names, phone numbers, addresses) encrypted at rest using AES-256; all data in transit encrypted via TLS 1.2+
- **OAuth2 token storage:** Google Ads and QuickBooks OAuth2 refresh tokens encrypted at rest; never logged or exposed in API responses
- **Multi-tenant isolation:** Strict tenant_id enforcement on all database queries; no cross-tenant data leakage under any access pattern
- **Authentication:** Passwords hashed with bcrypt (cost factor ≥12); session tokens are rotating JWTs with 24-hour expiry; no long-lived API keys exposed to end users
- **Payment data:** No raw payment card data stored; Stripe tokenization used for all payment processing

### Scalability

- **Initial capacity:** System must support 1,500 paying customers with 30+ jobs/month each (45,000 jobs/month, 150,000 leads/month) without architecture changes
- **Lead ingestion throughput:** Background job system must handle 10-minute polling across all active tenants without queue backup (design for 500 concurrent tenant polling jobs at MVP scale)
- **Storage:** Plan for 36 months of lead and job history per tenant at current lead volume (~500 leads/month per active HVAC shop = 18,000 records/tenant over 36 months)
- **Traffic spikes:** System must handle 3x normal traffic during HVAC peak season (May–August) and LSA auction changes without degradation

### Reliability

- **Google Ads API unavailability:** When Google Ads API is unavailable, the system must display cached attribution data with a "last updated" timestamp and an alert; no data loss, no crashes
- **Lead data durability:** Leads ingested from Google must be durable immediately after ingestion; no lead data loss in the event of application server failure
- **Mobile offline mode:** Technician job updates made offline must be preserved locally until sync is confirmed; no silent data loss on reconnect
- **Uptime target:** ≥99.5% monthly uptime for the web application and lead ingestion pipeline

### Integration Reliability

- **Google Ads API retry policy:** All Google Ads API calls must implement exponential backoff with jitter (max 3 retries, initial delay 1 second, max delay 60 seconds)
- **QuickBooks sync idempotency:** QBO invoice sync must be idempotent; re-triggering sync for the same invoice must not create duplicates in QBO
- **Phone number normalization:** All phone numbers stored and compared in E.164 format to prevent false negative attribution mismatches from formatting differences

