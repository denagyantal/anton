---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/grease-trap-service-compliance-software.md
  - _bmad-output/planning-artifacts/market-research-grease-trap-service-software.md
workflowType: product-brief
lastStep: 6
project_name: grease-trap-service-software
user_name: Root
date: 2026-12-02
web_research_enabled: false
source_verification: false
---

# Product Brief: Grease Trap Service Compliance Software

<!-- Generated autonomously from shortlisted idea + market research — 2026-12-02 -->

---

## Executive Summary

Grease trap cleaning is a legally mandated, compliance-driven service industry generating $900M–$1.2B annually in the US — yet the 27,000+ businesses that perform this work are still running on paper service reports, spreadsheets, and manual PDF generation. Every service requires a FOG (Fats, Oils, Grease) compliance manifest formatted for health department submission. Miss the documentation, and the restaurant customer faces fines and license risk. The service company faces contract loss.

**The product**: A mobile-first, grease-trap-specific field service management tool that generates health-department-ready FOG compliance PDFs with one tap — priced at $39/month flat for solo operators (versus every competitor's $99+ floor) and launched via AppSumo LTD to capture the first-mover advantage before the pricing gap closes.

**Working name**: GrillRun (or similar — final brand TBD)

**Why now**: The market has shifted from "no modern tools" to "10+ competitors, all priced above the solo operator's budget." The window for a compliance-first, solo-operator-priced entrant is 60–90 days before RouteHouse or DispatchNode adjusts pricing.

**Business model**: AppSumo LTD at $199 (1 truck) / $349 (5 trucks) for rapid customer acquisition and cash → subscription $39/month flat (1–2 trucks) / $79/month (3–5 trucks).

**Target**: 500 LTD customers in first 60 days → $100K+ upfront → 15–25% subscription conversion by month 12 → $20K MRR.

---

## Core Vision

### Problem Statement

Grease trap service companies — overwhelmingly 1–5 truck owner-operated businesses — must produce a formal FOG compliance manifest for every service performed. The manifest documents: gallons pumped, FOG percentage, baffle and effluent filter condition, technician certification number, disposal site, and signatures. Health departments require restaurants to maintain these records for 3–5 years and produce them on demand during inspections.

The current state across the industry: paper service tickets, clipboard carbon copies, Excel spreadsheets, and manually assembled Word documents emailed to restaurants. The documentation burden consumes 30–60 minutes per day for a solo operator doing 5–8 jobs daily.

The regulatory forcing function is non-negotiable. FOG ordinances are enforced by municipal utilities and local health departments in every major US city. This creates guaranteed software demand — the question is not *whether* operators will adopt compliance software, but *which tool* they adopt and *when*.

### Problem Impact

**For the service company:**
- 1–2 hours/day on paperwork that could be automated (at $148K/year net income, that's $30–60/day in time cost)
- Compliance gaps accumulate silently: a missed form from 8 months ago surfaces only during a health inspector audit
- Paper records get lost, damaged, or illegible — creating liability exposure for the operator
- Invoicing is manual and slow: 30–60 day payment cycles because invoices are mailed after paper ticket processing

**For the restaurant customer:**
- Called by health inspector with no documentation — fines of $500–$5,000 per violation
- Must manually request copies of service records from their pump-out company
- Cannot verify service frequency or compliance status without calling the operator

**The cascade**: One restaurant failing a health inspection for missing FOG documentation hurts the service company's reputation and may trigger contract termination. Operators who can demonstrate audit-ready digital records win and retain commercial accounts — especially as PE-backed competitors standardize documentation across their portfolios.

### Why Existing Solutions Fall Short

The November 2026 competitive landscape has 10+ named competitors — but none serves the solo operator at an accessible price with full FOG compliance included:

| Gap | Detail |
|-----|--------|
| **Price floor too high** | No purpose-built tool offers full FOG compliance under $99/truck/month. RouteHouse starts at $99/truck Solo but locks compliance reports to the $249/truck Pro tier. PumpDocket's $99 Starter caps at 75 customers with no recurring scheduling and no compliance reports until the $230/month Team tier. |
| **Wrong mental model** | Generic FSM tools (ServiceTitan, Jobber at $49/month) treat grease trap as one of hundreds of service types. The compliance manifest is not a standard invoice — it's a regulatory document with specific field requirements that vary by municipality. Jobber has zero FOG compliance capability. |
| **Complexity overload** | DispatchNode leads with an AI voice agent. ServiceCore requires 6–12 week onboarding with a demo call. These are built for $1M+ revenue operators. Solo operators who try these tools abandon them within 30 days. |
| **No restaurant portal** | Zero competitors offer restaurant owners a self-service portal to download their own compliance records. This absence means service companies field 10–20 calls/week from restaurant owners asking "can you send me my last service report?" — a problem that disappears with a client portal. |
| **No LTD option** | No grease trap service software has ever launched on AppSumo. The solo operator profile (small business, budget-conscious, needs daily compliance tools) is exactly the LTD buyer profile. This channel is wide open. |

### Proposed Solution

**GrillRun** is a mobile-first, grease-trap-specific field service tool that makes compliance documentation as fast as completing a job:

1. Technician opens the job card on their phone in the truck cab
2. Enters service data (gallons pumped, FOG %, baffle condition, photos) via a form built around the standard FOG manifest fields
3. Taps "Complete" — the app generates a health-department-ready PDF and emails it to the restaurant contact automatically
4. Invoice is generated simultaneously and sent for payment
5. Restaurant owner logs into their client portal anytime to download their full compliance history

The compliance PDF is not a generic invoice or trip ticket — it is formatted to match the actual submission format required by local health departments, with pre-built templates for the top 20 US metros.

**Tech stack (4-week MVP):**
- Next.js + Tailwind (web + mobile PWA, no native app required)
- Supabase (Postgres) for all data
- pdf-lib for compliance PDF generation
- Stripe for billing
- Resend/SendGrid for email delivery of compliance docs
- Twilio for SMS reminders (Phase 2)

### Key Differentiators

1. **Health-department-ready PDF, not a trip ticket** — The specific regulatory document that restaurants must file. This is what every operator needs and what no $49–$99 competitor provides. Build templates for LA, NYC, Houston, Chicago, Miami first (covers ~20% of US restaurant density), then expand based on customer demand.

2. **Price at $39/month flat for solo operators** — 60% cheaper than RouteHouse's cheapest tier, while including the compliance reports RouteHouse charges $249/truck to access. The first compliant tool that a solo operator doing $150K–$450K/year can justify without hesitation (under 3% of revenue).

3. **5-minute onboarding** — Import customer list from CSV or iPhone contacts, create first technician, generate first compliance PDF in one demo job. If the product can't be useful in under 10 minutes, solo operators won't adopt it.

4. **Restaurant client portal** — Read-only access for restaurant owners to download their compliance records. Creates network-effect lock-in: when restaurant customers depend on the portal, switching service companies means losing documentation continuity. This is the retention mechanism no competitor has.

5. **AppSumo LTD as first-mover land-grab** — The first grease trap compliance tool on AppSumo gets the entire platform's audience of exactly the right buyer profile. 500 LTD customers = 500 testimonials, G2 reviews, and word-of-mouth referrals before any competitor can respond.

---

## Target Users

### Primary Users

#### Persona 1: Marcus — The Solo Operator

**Background:** Marcus runs a 2-truck grease trap cleaning company in suburban Houston. He and one employee service 70 restaurants on a quarterly rotation — about 7–8 jobs per day on a full day. Marcus is 38, started the business 6 years ago after working for a larger wastewater company. He handles all scheduling, billing, and paperwork himself. His wife helps with invoicing on evenings.

**Current State:** Marcus uses a combination of a paper route sheet printed weekly, a carbon-copy service ticket book, and a Quickbooks Online subscription for invoicing. After every job, he fills out the paper ticket in the cab, photographs the trap with his iPhone, and stuffs the ticket into a folder on the passenger seat. At the end of the week, his wife enters the jobs into a spreadsheet and generates invoices. When a restaurant calls asking for their last 2 years of service records for a health inspection, it takes Marcus 45 minutes to find the tickets, scan them, and email them.

**Pain Points:**
- Spends 1+ hours/day on paperwork that interrupts his route
- Missed a Houston-required manifest field last spring and got a warning letter from the utility
- Payment cycle is 45 days because invoicing is delayed
- Lost a commercial chain account to a competitor that could "provide digital records instantly"

**Technology Attitude:** Has never used field service software. Tried Jobber once and abandoned it in week 2 — "it was built for HVAC, not grease trap." Will try new software if someone shows him it works in under 5 minutes.

**Decision Driver:** "If it keeps me out of trouble with the health department and I spend less time on paperwork, I'll pay for it."

**Success Vision:** Completes 8 jobs/day, each ending with an automatic compliance PDF emailed to the restaurant and an invoice sent for payment. Spends 0 minutes on paperwork each evening.

---

#### Persona 2: Diana — The Small Fleet Operator

**Background:** Diana runs 4 trucks in the Chicago metro market, employs 3 technicians, and does $900K/year in revenue. She has an office manager who handles scheduling and billing. Diana focuses on business development, winning new restaurant chain accounts, and managing technician performance.

**Current State:** Uses generic dispatch software (ServiceM8) that her office manager configured, combined with a Word template for compliance reports. The office manager generates PDFs manually for every job — a 15-minute task per job, consuming 2 hours/day. Diana recently lost a bid for a 12-location restaurant group to a competitor that presented a "digital compliance documentation system."

**Pain Points:**
- Can't scale documentation beyond what her office manager can manually produce
- No centralized view of which restaurants are due for service next month
- Compliance report format in Chicago differs from the outer suburbs they're expanding into — managing two Word templates
- G2 reviews and digital footprint are weaker than RouteHouse-using competitors

**Technology Attitude:** More tech-comfortable than Marcus. Has budget for $200–$300/month but doesn't want to pay RouteHouse's $249/truck Pro tier for 4 trucks ($996/month total) when she doesn't need the full platform.

**Decision Driver:** "I need to win the documentation battle without paying ServiceCore prices."

**Success Vision:** Every compliance PDF is generated automatically. Her office manager's time shifts from document generation to route optimization and customer communication. She can show any prospect a live demo of the client portal in under 2 minutes.

---

### Secondary Users

#### Restaurant Owner / Kitchen Manager (Portal User)

**Role:** Receives automated compliance emails after each service; logs into the client portal to access full service history during health inspections or for internal compliance tracking.

**Value Received:** No longer needs to call the service company to request documentation. Can verify service dates and frequency without chasing anyone. Compliance history is always current and downloadable.

**Influence on Adoption:** A restaurant owner who demands "I need digital compliance records accessible on demand" is the strongest possible pull for their grease trap service company to adopt GrillRun. This is the two-sided dynamic that creates organic demand without direct marketing to service companies.

---

#### Grease Trap Technician (Field User)

**Role:** Receives job assignments via mobile app, completes job cards in the field, records service data and photos.

**Value Received:** Faster job completion (no paper form transcription). Clear job instructions on mobile. Knows exactly what fields to fill in for the compliance report.

**Key Requirement:** Must be usable offline (cellular dead zones exist in basements and commercial kitchens). Job data syncs when connectivity is restored.

---

### User Journey

#### Marcus — Solo Operator Journey

**Discovery:**
Marcus sees a ProductHunt post or AppSumo listing while browsing small business tools on a Sunday evening. The headline: "One-tap FOG compliance reports for grease trap operators." He watches the 2-minute demo video — it shows the Houston municipal compliance format exactly. He buys the LTD immediately at $199 for the "this is exactly my problem" recognition.

**Onboarding (Day 1):**
Imports 70 customer addresses from his iPhone contacts. Creates one technician profile (himself). Configures the Houston FOG template as his default. Runs a demo job for his own shop address — generates a compliance PDF in 90 seconds. Emails it to himself. Opens it on his phone. Sees the Houston utility's required fields correctly populated. Says "this is it."

**Core Usage (Week 1–4):**
Completes first real jobs through the app. Each job takes 3 minutes to log vs. 10 minutes on paper. Compliance PDFs are automatically emailed to the restaurant contact on file. Invoices are generated simultaneously. His wife's evening data-entry session shrinks from 2 hours to 15 minutes (reviewing exceptions, not entering data).

**Aha Moment:**
Restaurant owner texts Marcus: "I got an email with my compliance record — I love this. Much easier than calling you every time the inspector comes." Marcus realizes his customers are noticing, not just him.

**Long-Term:**
GrillRun becomes Marcus's daily operational backbone. He renews into the subscription tier when the LTD support period ends because it's become indispensable. He refers two other operators he knows through NAWT chapter meetings.

---

#### Diana — Small Fleet Operator Journey

**Discovery:**
An existing GrillRun user in her local plumbing association mentions it at a meeting. Diana looks it up. Sees pricing ($79/month for up to 5 trucks vs. $996/month she'd pay RouteHouse Pro). Books a 15-minute demo.

**Onboarding:**
Her office manager handles setup over 2 days. Migrates 150 customers from ServiceM8. Configures Chicago metro and Cook County compliance templates. Tests with 3 technician accounts.

**Core Usage:**
Office manager's compliance report generation drops from 2 hours/day to 15 minutes (reviewing exceptions). Diana demonstrates the restaurant portal to a 6-location prospect — wins the account citing "real-time digital compliance documentation."

**Aha Moment:**
Diana wins her first large account citing documentation quality. The restaurant chain specifies GrillRun as a preferred documentation standard in their vendor contract — now she can use this as a sales tool.

**Long-Term:**
Diana expands to 6 trucks. Becomes a GrillRun case study customer. Refers the platform to her truck subcontractors when they set up their own companies.

---

## Success Metrics

The success metrics for GrillRun align across three horizons: LTD launch validation, subscription market establishment, and long-term platform growth.

### Business Objectives

**Primary Business Objective — LTD Launch (Months 1–3):**
Acquire 500 paying LTD customers on AppSumo within 60 days of launch, generating $80,000–$120,000 in upfront revenue. This provides runway, social proof (500 testimonials), and a G2 review base that positions GrillRun as the market's value leader before legacy competitors can respond.

**Secondary Business Objective — Subscription Market Entry (Months 4–12):**
Convert 15–25% of LTD customers to paid subscription within 12 months (additional seats, priority support, advanced features). Reach $20,000 MRR by month 12. This demonstrates recurring revenue viability and validates the subscription pricing model for Series A conversations.

**Tertiary Business Objective — Market Position (Month 12+):**
Establish GrillRun as the recognized compliance-first option for the solo/small-fleet grease trap segment. Achieve 150+ G2/Capterra reviews at 4.5+ stars. Create the reference case studies needed to compete for multi-truck fleet accounts and eventual PE platform partnerships.

---

### Key Performance Indicators

#### User Acquisition

| KPI | Month 3 Target | Month 12 Target |
|-----|---------------|-----------------|
| LTD customers | 300 | 500 |
| Active monthly users (% of LTD base) | 65% | 75% |
| Subscription customers | 0 | 75–125 |
| Subscription MRR | $0 | $20,000 |

#### Product Health

| KPI | Month 3 Target | Month 12 Target |
|-----|---------------|-----------------|
| Compliance PDFs generated per month | 5,000 | 50,000 |
| Avg jobs logged per active user per month | 20+ | 30+ |
| Avg onboarding time (signup to first compliance PDF) | <10 min | <8 min |
| Mobile app usage rate (% of jobs logged on mobile) | >80% | >85% |
| FOG ordinance templates available | 10 metros | 50 metros |

#### Business Health

| KPI | Month 3 Target | Month 12 Target |
|-----|---------------|-----------------|
| Customer acquisition cost (AppSumo blended) | <$40 | <$60 |
| Monthly churn rate (subscription) | — | <3% |
| NPS score | >50 | >60 |
| G2 / Capterra / AppSumo reviews | 50 | 150 |
| LTD customer referral rate | 10% | 20% |

#### Leading Indicators (Weekly Monitoring)
- Jobs logged per week (indicates active usage)
- Compliance PDFs generated per week (the core value action)
- Restaurant portal logins per week (indicates two-sided engagement)
- Support ticket volume per 100 customers (indicates UX friction)

---

### User Success Metrics

A GrillRun user is succeeding when:

1. **Time-to-first-PDF < 10 minutes** — Can complete onboarding and generate a real (or demo) compliance PDF in under 10 minutes from signup
2. **Daily active job logging** — At least 5 jobs logged per active day (indicates the app is replacing paper, not supplementing it)
3. **Zero manual PDF generation** — No user should need to open Word, Excel, or Adobe to produce a compliance document after their first week
4. **Invoice cycle < 7 days** — Average time from job completion to invoice payment drops from 30–60 days to under 7 days with automated invoice generation + online payment
5. **Restaurant portal activation rate > 40%** — Of all restaurant contacts added, at least 40% activate their portal accounts (indicator of two-sided value delivery)

---

## MVP Scope

### Core Features

The 4-week MVP focuses exclusively on the compliance documentation flow — the highest-urgency pain point and the differentiator no affordable competitor provides.

#### Feature 1: Customer & Property Management
- Add/edit restaurant customers with address, contact info, interceptor details (size in gallons, trap type)
- Service frequency settings (monthly, bi-monthly, quarterly, custom interval)
- Next service due date auto-calculation from last service
- Import from CSV (critical for migration from spreadsheets)

#### Feature 2: Technician & Job Management
- Technician profiles with certification numbers (required for compliance PDF)
- Create scheduled jobs (recurring + one-off)
- Mobile job card — assign job, view customer details, complete service form
- Offline capability — job data stored locally, syncs when connection restored

#### Feature 3: Service Log & Field Data Capture
- Structured service form with all standard FOG manifest fields:
  - Date/time
  - Gallons pumped
  - FOG percentage (floating layer + settled solids)
  - Baffle condition (inlet/outlet: Good/Fair/Poor/Missing)
  - Effluent filter condition
  - Disposal site (pre-populated from technician's hauler license info)
  - Technician certification number (auto-populated from profile)
  - Customer signature (finger sign on mobile or skip for immediate dispatch)
  - Photo capture (before/after trap condition)
- Simple numeric inputs optimized for thumb use while in truck cab

#### Feature 4: FOG Compliance PDF Generation
- Automatic PDF generation on job completion
- Pre-built templates for top 10 US metros at launch (Los Angeles, New York, Houston, Chicago, Miami, Phoenix, San Antonio, Dallas, Philadelphia, San Diego)
- Template fields map directly to each municipality's official FOG manifest format
- Auto-email to restaurant contact on file (with PDF attachment)
- Manual re-send option
- Compliance PDF stored and retrievable from job history

#### Feature 5: Invoice Generation
- Invoice auto-generated on job completion
- Pre-populated with job details (service date, address, technician, job description)
- Configurable line items and pricing per customer
- PDF invoice emailed to restaurant billing contact
- Stripe payment link embedded in invoice email
- Payment status tracking (pending/paid/overdue)

#### Feature 6: Restaurant Client Portal
- Read-only portal for restaurant owners
- Lists all historical compliance PDFs with download links
- Searchable by date and technician
- Invite sent automatically after first job completion
- Mobile-friendly (restaurant staff access on phones during inspector visits)

#### Feature 7: Basic Dashboard
- Today's jobs (assigned technicians + status)
- Jobs due this week
- Recent compliance PDFs generated
- Invoices pending payment
- Upcoming service due dates (next 30 days)

---

### Out of Scope for MVP

The following features are explicitly excluded from the 4-week MVP to prevent scope creep and maintain build momentum:

| Feature | Rationale for Deferral |
|---------|------------------------|
| Route optimization (TSP algorithm) | Routing is valuable but not the compliance differentiator. Add in Phase 2 after validating core adoption. |
| SMS reminders to restaurants | Twilio integration adds complexity. Email reminders (via existing email infrastructure) suffice for MVP. Add SMS in Phase 2. |
| Multi-truck fleet tracking / GPS | Adds native app complexity. PWA + job assignment is sufficient for MVP dispatch. |
| Automated FOG 25% rule enforcement | Useful but not legally required in MVP. Can be a Phase 2 compliance intelligence feature. |
| State-specific template library (all 50 states) | Launch with top 10 metros. Expand based on customer geography requests. |
| In-app payments (alternative to Stripe links) | Stripe payment links are sufficient. Full in-app payment portal is Phase 2. |
| QuickBooks / accounting integrations | Invoices exported as CSV is sufficient. Full sync is Phase 3. |
| Multi-location franchise management | Phase 3 feature for chain restaurant operators. |
| iOS/Android native app | PWA with offline capability is sufficient for MVP. Native app if users demand it after 500+ LTD sales. |
| AI-powered dispatch or voice agent | Adds complexity without differentiation at this price tier. |

---

### MVP Success Criteria

The MVP is validated and ready for subscription launch when:

1. **Adoption**: 300+ LTD customers acquired within 60 days of AppSumo launch
2. **Core usage**: 70%+ of LTD customers log at least 1 job within 14 days of signup
3. **Compliance PDF quality**: <5% of generated PDFs result in a customer support ticket about format errors or missing fields
4. **Onboarding**: 90%+ of users who complete a 15-minute self-serve onboarding can generate their first real compliance PDF without contacting support
5. **Retention signal**: 65%+ of active users log jobs in Week 4 (indicating the product is replacing paper, not supplementing it)
6. **Revenue**: LTD sales cover 6 months of infrastructure + development costs, validating the go-forward subscription launch

**Go/No-Go Decision Point (Day 60):**
- If 300+ LTD customers: proceed to subscription launch and Phase 2 features
- If 150–299 LTD customers: audit onboarding flow, improve template coverage, relaunch
- If <150 LTD customers: conduct customer interviews to identify adoption blockers before additional investment

---

### Future Vision

**Phase 2 (Months 4–12) — Compliance Intelligence + Route Efficiency:**
- Route optimization using open-source TSP (Google Maps Distance Matrix API)
- SMS reminders to restaurants when next service is due
- Automated service overdue alerts to operators
- FOG 25% rule flag (alert when measured FOG percentage approaches threshold requiring more frequent service)
- Expanded FOG template library: top 50 US metros
- User-submitted template library (community contribution model for smaller municipalities)
- Custom compliance templates for municipalities not in the library (paid feature at $99/template)

**Phase 3 (Months 13–24) — Multi-Service Expansion:**
- Septic pumping service type (same routing + compliance pattern, estimated TAM doubles)
- Portable restroom service type (same routing pattern, adds waste manifest compliance)
- Multi-service unified dashboard for operators who run combined fleets
- QuickBooks Online integration (real-time invoice sync)
- Multi-location restaurant group management (franchise compliance dashboard)

**Phase 4 (Months 25–36) — Platform + Ecosystem:**
- Grease trap technician certification tracking and renewal alerts
- Digital manifest submission to municipalities with online FOG portals (eliminates PDF entirely for progressive cities)
- Sensor integration: IoT grease level monitoring → automatic service order creation
- Hauler license and insurance document management
- PE platform license: white-label compliance documentation layer for Liquid Environmental Solutions / Denali portfolio operators
- Marketplace: restaurant owners can search for "certified GrillRun compliance operators near me" — creating the two-sided marketplace dynamic

**Long-Term Vision (Year 3+):**
GrillRun becomes the compliance backbone for the liquid waste field service industry — the system of record for FOG, septic, and portable restroom compliance across the US, with a defensible data network effect: every compliance PDF generated is a data point in the most comprehensive FOG compliance database in existence, valuable for regulatory benchmarking, insurance, and municipal planning.

The PE platform acquisition path: as Liquid Environmental Solutions and Denali Water Solutions continue their rollup, they need a standardized digital compliance layer for their 90+ locations. GrillRun's proven compliance PDF quality, 500+ operator testimonials, and battle-tested templates make it the natural acquisition target — the compliance infrastructure they build on rather than build themselves.

---

## Technical Architecture (MVP Summary)

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| Frontend | Next.js 14 + Tailwind CSS | Full-stack framework; SSR for dashboard; client for mobile PWA |
| Mobile | PWA (Progressive Web App) | No app store review delays; offline capability via service workers |
| Database | Supabase (Postgres) | Managed Postgres, real-time subscriptions, built-in auth, row-level security |
| Auth | Supabase Auth | Handles operator + restaurant portal with role-based access |
| PDF Generation | pdf-lib | Programmatic PDF generation server-side; no headless browser required |
| Email Delivery | Resend | Reliable transactional email with PDF attachments; developer-friendly |
| Payments | Stripe | LTD purchase + subscription billing; Stripe Checkout for restaurant invoice links |
| Hosting | Vercel (frontend) + Supabase Cloud | Zero-ops deployment; scales with usage |
| File Storage | Supabase Storage | Compliance PDF and photo storage with signed URLs for restaurant portal |

**Build timeline**: Week 1–2 (database schema + compliance PDF + job card), Week 3–4 (invoice generation + restaurant portal + dashboard + AppSumo submission)

---

## Go-to-Market Summary

**Launch Channel — AppSumo:**
- LTD pricing: $199 (1–2 trucks, lifetime) / $349 (3–5 trucks, lifetime)
- AppSumo platform fee: ~30% — net $139 / $244 per sale
- Target: 500 sales = ~$70K–$120K net upfront
- Timeline: Submit for review Week 5–6; live on AppSumo Week 7–8

**Secondary Channels:**
- Google Ads: "grease trap service software" + "FOG compliance software" (est. $3–8 CPC, low volume, high intent)
- ProductHunt launch: same week as AppSumo for double discovery
- NAWT chapter outreach: direct email to chapter coordinators with demo link
- Pumper & Cleaner Magazine: editorial contribution on "going digital with FOG compliance" (free PR)

**Subscription Pricing (Post-LTD):**
- Solo tier: $39/month flat (1–2 trucks, unlimited customers, all compliance templates)
- Growth tier: $79/month flat (3–5 trucks, all features, priority support)
- Fleet tier: $149/month (6–10 trucks, custom compliance templates, API access)
- Annual discount: 2 months free (17% discount for annual commitment)

**Competitive Positioning Statement:**
"GrillRun is the only grease trap service software built around the health department compliance report — not the invoice. For operators who need to stay compliant without paying RouteHouse prices."

---

## Risk Summary

| Risk | Level | Mitigation |
|------|-------|-----------|
| Competitive pricing response from RouteHouse | HIGH | Launch within 90 days; LTD lock-in creates switching cost before they react |
| Municipal FOG form variation (50 states) | HIGH | Launch with top 10 metros; expand based on customer geography; charge for custom templates |
| Small TAM for pure-play grease trap | MEDIUM | Architecture supports septic/portable restroom expansion from day one |
| LTD product failure perception | MEDIUM | Publish 5-year compliance template update commitment; show subscription roadmap |
| Solo operator adoption friction | MEDIUM | 5-minute onboarding target; phone/chat support during first 90 days; demo video library |
| PE rollup eliminates small operator TAM | LOW-MEDIUM | PE platforms are acquisition targets; compliance layer is exactly what they need |

---

**Product Brief Completion Date:** 2026-12-02
**Status:** Complete — ready for PRD creation
**Next Step:** `create-prd` workflow using this brief as foundation
