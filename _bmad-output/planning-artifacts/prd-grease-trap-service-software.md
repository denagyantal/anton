---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/grease-trap-service-compliance-software.md
  - _bmad-output/planning-artifacts/market-research-grease-trap-service-software.md
  - _bmad-output/planning-artifacts/brief-grease-trap-service-software.md
workflowType: prd
date: 2026-12-02
author: Root
idea: grease-trap-service-software
classification:
  projectType: saas_b2b
  domain: field_service_management
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document — GrillRun: Grease Trap Service Compliance Software

**Author:** Root
**Date:** 2026-12-02
**Status:** Ready for Architecture

---

## Executive Summary

Grease trap cleaning is a legally mandated, compliance-driven service industry generating $900M–$1.2B annually in the US. The 27,000+ businesses performing this work — overwhelmingly 1–5 truck owner-operators — must produce a formal FOG (Fats, Oils, Grease) compliance manifest for every service performed. Health departments require restaurants to maintain these records 3–5 years and produce them on demand. The current state: paper service tickets, clipboard carbon copies, and manually assembled Word documents. The documentation burden runs 1–2 hours per day for a solo operator doing 7–8 jobs daily.

**GrillRun** is a mobile-first, grease-trap-specific field service tool that generates health-department-ready FOG compliance PDFs with one tap on job completion — priced at $39/month flat for solo operators. No competitor delivers full FOG compliance reports under $99/truck/month. RouteHouse's compliance reports require their $249/truck Pro tier. PumpDocket's Team tier at $230/month.

Launch path: AppSumo LTD at $199 (1–2 trucks) / $349 (3–5 trucks) for rapid acquisition and cash, converting to $39–$79/month subscriptions. Target: 500 LTD customers in 60 days ($70K–$120K net), 15–25% subscription conversion by month 12 ($20K MRR).

**Tech stack:** Next.js 14 + Tailwind, Supabase (Postgres + Auth + Storage), pdf-lib for compliance PDFs, Stripe, Resend. 4-week MVP.

### What Makes This Special

The core differentiator is the **health-department-ready FOG compliance PDF** — the specific regulatory document that restaurants must file, not a generic invoice or trip ticket. GrillRun generates a municipality-formatted manifest (gallons pumped, FOG %, baffle conditions, tech cert number, disposal site, signatures) automatically on job completion and emails it to the restaurant. Pre-built templates for the top 10 US metros at launch. No affordable competitor does this.

Secondary differentiators: $39/month flat pricing (60% below the cheapest compliance-capable competitor); 5-minute onboarding target (CSV import → first PDF in one demo job); **restaurant client portal** (read-only compliance history for restaurant owners — eliminates the 10–20 weekly calls asking for record copies and creates network-effect lock-in); first grease-trap compliance tool on AppSumo.

## Project Classification

- **Project Type:** SaaS B2B — mobile PWA + web, field service management vertical
- **Domain:** Field service management / liquid waste industry (FOG compliance sub-niche)
- **Complexity:** Medium — FOG compliance form formats vary by municipality; offline sync required for field use; restaurant portal adds two-sided access model; Stripe LTD + subscription billing
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

- **Onboarding completion:** >90% of users who attempt self-serve onboarding can generate their first real or demo compliance PDF within 10 minutes of signup, without contacting support
- **Daily active job logging:** >70% of LTD customers log at least 1 job within 14 days of signup (indicates app replacing paper, not supplementing it)
- **Compliance PDF generation rate:** >95% of completed jobs produce an auto-generated PDF with no manual intervention (operator taps "Complete Job"; PDF generated and emailed automatically)
- **Paper replacement signal:** >65% of active users log jobs in Week 4 (indicates sustained replacement of paper workflow, not trial-only usage)
- **Invoice cycle reduction:** Operators report average time from job completion to payment <7 days (vs. 30–60 day baseline from paper-based billing)
- **Restaurant portal activation:** >40% of restaurant contacts added to the system activate their portal accounts within 30 days of first service

**Activation signal:** An operator who has generated ≥20 compliance PDFs via GrillRun AND has at least one restaurant portal activation is "activated." This combination signals both workflow replacement and two-sided engagement — the strongest predictor of long-term retention.

### Business Success

| Period | Target | Key Milestone |
|--------|--------|---------------|
| Month 2 | 300 LTD sales | AppSumo launch; $42K–$72K net |
| Month 3 | 500 LTD sales | $70K–$120K net; 50+ AppSumo/G2 reviews |
| Month 6 | 25 subscription customers | First MRR signal; NPS >45 |
| Month 12 | $20,000 MRR (75–125 subscribers) | Subscription product validated |
| Month 18 | $40,000 MRR | Septic/portable restroom expansion launched |

- **LTD-to-subscription conversion:** 15–25% of LTD customers convert to paid subscription by month 12
- **Monthly gross churn (subscription):** <3% from month 6 onward
- **NPS:** >50 at month 3; >60 at month 12
- **Reviews:** 50 AppSumo/G2/Capterra reviews at month 3; 150 by month 12 at ≥4.5 stars
- **Customer acquisition cost (AppSumo blended):** <$40 per LTD sale; <$60 for subscription

**Go/No-Go at Day 60:** 300+ LTD customers → proceed to subscription launch; 150–299 → audit onboarding and relaunch; <150 → customer interviews before additional investment.

### Technical Success

- Compliance PDF generation: <2 seconds per PDF (measured server-side)
- Mobile job form submit to PDF email delivery: <30 seconds end-to-end
- Offline sync reliability: zero data loss for job completions captured offline (confirmed on reconnect to Supabase)
- Mobile app load time: <3 seconds initial load on 4G connection
- API uptime: 99.5% monthly (excludes planned maintenance)
- Restaurant portal page load: <2 seconds for compliance history list of up to 500 records

### Measurable Outcomes (North Star)

**"Compliance PDFs generated per week"** — tracks active usage of the core differentiating capability and is the strongest predictor of retention and word-of-mouth. Secondary: "Restaurant portal logins per week" (two-sided engagement signal indicating customer-side value delivery).

---

## Product Scope

### MVP — Minimum Viable Product (Phase 1, Weeks 1–8: 4-week build + AppSumo launch)

**Goal:** Prove that one-tap FOG compliance PDF generation + automated delivery replaces the paper workflow and delivers immediate ROI for solo and small-fleet grease trap operators.

| Feature | Why Essential |
|---------|--------------|
| Customer & property management (CSV import, interceptor details, service frequency) | Foundation for all scheduling and PDF generation |
| Technician profiles with certification numbers | Required field on every FOG compliance manifest |
| Mobile job card (offline-capable PWA) | Operators are in the field — mobile-first or the product fails |
| Service log with all standard FOG manifest fields | The structured data that feeds PDF generation |
| FOG compliance PDF generation (top 10 US metro templates) | The core differentiator — no competitor delivers this under $99/truck/month |
| Auto-email of compliance PDF to restaurant on job completion | Eliminates the follow-up workflow entirely |
| Invoice generation on job completion with Stripe payment link | Directly accelerates cash cycle from 30–60 days to <7 days |
| Restaurant client portal (read-only compliance history) | Eliminates 10–20 weekly "can you send me my records" calls; creates lock-in |
| Basic operator dashboard (today's jobs, upcoming dues, invoice status) | Required for daily operational awareness |
| AppSumo LTD billing integration | The monetization mechanism for launch |

**Out of scope for MVP (explicit deferrals):**

| Deferred Feature | Rationale |
|---------|-----------|
| Route optimization (TSP) | Routing valuable but not compliance differentiator; Phase 2 |
| SMS reminders to restaurants | Email sufficient for MVP; Twilio adds complexity |
| Multi-truck GPS fleet tracking | PWA + job assignment sufficient; native app complexity unwarranted until 500+ LTDs |
| Automated FOG 25% threshold alerts | Useful compliance intelligence; Phase 2 |
| State template library beyond top 10 metros | Expand based on customer geography requests |
| QuickBooks / Xero integration | CSV export sufficient; full sync is Phase 3 |
| Multi-location restaurant chain management | Phase 3 for chain accounts |
| iOS/Android native app | PWA with offline capability is sufficient; go native only if users demand post-500 LTDs |
| AI dispatch or voice agents | Complexity without differentiation at this price tier |

### Growth Features (Phase 2, Months 4–12)

- Route optimization using Google Maps Distance Matrix API
- SMS appointment reminders to restaurants (Twilio)
- FOG 25% threshold alerts (flag jobs approaching regulatory action threshold)
- Expanded FOG template library: top 50 US metros
- Community-contributed template library for smaller municipalities
- Custom compliance templates (paid add-on: $99/template)
- Automated service overdue alerts to operators
- Septic pumping service type (same routing + manifest pattern; doubles TAM)

### Vision (Phase 3+, Months 13–36)

- Portable restroom service type (combined waste manifest compliance)
- Multi-service unified dashboard for mixed-fleet operators
- QuickBooks Online real-time invoice sync
- Multi-location restaurant chain compliance dashboard
- Grease trap technician certification tracking and renewal alerts
- Digital manifest submission to municipalities with online FOG portals (eliminates PDF entirely for progressive cities)
- IoT sensor integration: grease level monitoring → automatic service order creation
- PE platform white-label license: compliance documentation layer for Liquid Environmental Solutions / Denali portfolio operators
- Marketplace: restaurant owners search for "certified GrillRun compliance operators near me"

---

## User Journeys

### Journey 1: Marcus — Solo Operator (Primary Success Path)

**Opening Scene:** Marcus runs 2 trucks in suburban Houston. He and one employee service 70 restaurants on quarterly rotation — 7–8 jobs per day on a full day. After every job he fills out a paper ticket in the cab, photographs the trap, and stuffs the ticket in a folder. His wife enters jobs into a spreadsheet on evenings and generates invoices. When a restaurant calls for 2 years of records for a health inspector, Marcus spends 45 minutes finding tickets, scanning, emailing.

**Discovery:** Marcus sees a ProductHunt post or AppSumo listing: "One-tap FOG compliance reports for grease trap operators." He watches a 2-minute demo showing the Houston municipal compliance format exactly. He buys the LTD immediately — $199 for the "this is exactly my problem" recognition.

**Onboarding (Day 1):** Imports 70 customer addresses from CSV. Creates one technician profile (himself) with his Texas certification number. Selects the Houston FOG template as his default. Runs a demo job for his own shop — generates a compliance PDF in 90 seconds. Opens it on his phone. Sees the Houston utility's required fields correctly populated.

**Core Usage (Week 1–4):** Each real job takes 3 minutes to log vs. 10 minutes on paper. Compliance PDFs auto-email to the restaurant contact on file. Invoices generate simultaneously. His wife's evening session shrinks from 2 hours to 15 minutes (reviewing exceptions only).

**Aha Moment:** A restaurant owner texts Marcus: "I got an email with my compliance record — love this. Way easier than calling you every time the inspector comes." Marcus realizes his customers are noticing, not just him.

**Long-Term:** Renews to subscription when LTD support period ends. Refers two operators from his NAWT chapter meeting. Wins a 5-location chain account because he can demonstrate "real-time digital compliance documentation."

**Journey Requirements Revealed:** Offline job card, PDF auto-generation, PDF auto-email to restaurant, invoice generation, CSV import, restaurant portal with email invite, mobile-first PWA.

---

### Journey 2: Diana — Small Fleet Operator (Primary Growth Path)

**Opening Scene:** Diana runs 4 trucks in Chicago metro ($900K/year revenue). Her office manager handles scheduling and billing using ServiceM8 + a Word compliance template — 15 minutes per job to generate PDFs manually, consuming 2 hours/day. She recently lost a bid to a competitor that presented a "digital compliance documentation system."

**Discovery:** A GrillRun user in her local plumbing association mentions it at a meeting. Diana looks it up. Sees $79/month for 5 trucks vs. $996/month she'd pay RouteHouse Pro. Books a 15-minute demo.

**Onboarding:** Her office manager migrates 150 customers from ServiceM8 over 2 days. Configures Chicago metro and Cook County compliance templates. Tests 3 technician accounts.

**Core Usage:** Compliance PDF generation drops from 2 hours/day to 15 minutes. Office manager's time shifts to route optimization and customer communication.

**Aha Moment:** Diana demonstrates the restaurant portal to a 6-location prospect during the sales meeting. Wins the account citing "real-time digital compliance documentation." The chain specifies GrillRun as their preferred documentation standard in the vendor contract — now she uses it as a sales tool for every new prospect.

**Long-Term:** Expands to 6 trucks ($79/month → Fleet tier $149/month). Becomes a GrillRun case study customer. Refers the platform to truck subcontractors when they set up their own companies.

**Journey Requirements Revealed:** Multi-technician support, office manager admin role, Chicago + Cook County template variants, customer migration/bulk import, dashboard showing all trucks' job status, subscription tier management.

---

### Journey 3: Restaurant Owner — Portal User (Secondary Actor)

**Opening Scene:** Sofia manages a 3-location taqueria chain. Quarterly FOG cleanouts happen on a schedule she doesn't track — she just knows the inspector will want records. Currently she calls Marcus's company when the health inspector shows up, waits for someone to email her a scan of a paper ticket.

**Discovery:** After Marcus's first job in GrillRun, Sofia receives an automated email: "Your FOG compliance record for [location] is ready — view your full compliance history at [portal link]." She creates an account in 2 minutes.

**Core Usage:** When the health inspector visits, Sofia opens the portal on her phone, downloads the last 3 years of compliance PDFs, hands the inspector her phone. Inspection takes 5 minutes instead of 2 hours of frantic record searching.

**Value to GrillRun:** Sofia recommends GrillRun to two other restaurant group operators. When her current cleaning company considers switching to a competitor, Sofia explicitly asks "do they use GrillRun?" — the portal creates a lock-in dynamic that benefits the service company.

**Journey Requirements Revealed:** Restaurant portal with email invite flow, read-only compliance history (sortable/searchable by date, location, technician), PDF download, mobile-friendly portal, automatic invite on first job completion.

---

### Journey 4: Grease Trap Technician — Field User (Operational Actor)

**Opening Scene:** Darius is Marcus's employee. He works 5 days a week, 8 jobs per day. Currently he fills out paper tickets in the cab after each job, photographs the trap, radios Marcus if anything looks wrong. At the end of the day he drops his tickets folder on Marcus's truck seat.

**Core Usage:** Each morning Darius opens GrillRun on his phone and sees his day's job list (8 jobs, map order, customer details, notes). At each job he opens the job card, reads the interceptor size and service history, completes the service form in 3 minutes using simple numeric inputs (gallons, FOG %, baffle conditions). Takes before/after photos with the in-app camera. Taps "Complete" — PDF sends to the restaurant automatically; Marcus gets the invoice notification.

**Offline Scenario:** Darius completes 3 jobs in a large underground kitchen complex with no cellular signal. The job completions are stored locally. When he drives to his next stop above ground, the 3 completions sync and PDFs are delivered — he never notices the offline episode.

**Journey Requirements Revealed:** Technician mobile account (no admin access), offline job form with local storage, photo capture, simple numeric inputs, automatic sync on reconnect, job list sorted by route order.

---

### Journey 5: Marcus — Error Recovery (Edge Case)

**Scenario:** Marcus completes a job and realizes the restaurant contact email on file is wrong — the PDF went to an old address. He needs to resend the PDF to the correct contact and update the record.

**Recovery Path:** Marcus opens the job in GrillRun, edits the restaurant contact email, taps "Resend compliance PDF." The corrected PDF is delivered within 60 seconds. The job record now shows both the original send attempt and the resend with timestamps.

**Journey Requirements Revealed:** Manual PDF resend, inline customer contact editing, job history with delivery status (sent/failed/resent), audit trail of PDF delivery events.

---

### Journey Requirements Summary

| Capability Area | Journeys Requiring It |
|----------------|----------------------|
| Offline job form + sync | Darius (technician), Marcus (recovery) |
| FOG compliance PDF auto-generation | All journeys |
| PDF auto-email to restaurant | Marcus, Sofia, Diana |
| Restaurant client portal | Sofia, Diana (sales tool) |
| CSV customer import | Marcus onboarding, Diana migration |
| Multi-technician job assignment | Diana, Marcus (employee Darius) |
| Invoice generation on job completion | Marcus, Diana |
| Stripe payment link in invoice | Marcus (cash cycle acceleration) |
| PDF resend + delivery status | Marcus (error recovery) |
| Template selection (by municipality) | Marcus (Houston), Diana (Chicago + Cook County) |
| Dashboard with today's jobs + invoice status | Marcus, Diana, Diana's office manager |

---

## Domain-Specific Requirements

### FOG Compliance & Regulatory

- FOG manifest fields required by standard municipal ordinances: service date/time, facility address, interceptor size (gallons), gallons pumped, FOG percentage (floating layer + settled solids measured separately), baffle condition (inlet and outlet: Good/Fair/Poor/Missing), effluent filter condition, disposal site name and permit number, transporter license number, technician certification number, operator company name and license number, customer signature (or notation of skip/remote).
- PDF output must be formatted to match the specific field layout and labeling used by the target municipality — not a generic template. Health departments reject documents that don't match their expected format.
- Pre-built templates for top 10 US metros at MVP launch: Los Angeles, New York, Houston, Chicago, Miami, Phoenix, San Antonio, Dallas, Philadelphia, San Diego.
- Template field mapping must be maintainable by non-engineers — adding a new municipality template requires only configuring field labels, layout positions, and required/optional status; no code changes.
- Compliance records must be retained permanently (no deletion) and retrievable by both operator and restaurant for the full service history.
- Disposal site records (hauler license, dump station address, permit number) auto-populate from technician profile to avoid manual entry per job.
- FOG percentage field: system accepts both a combined reading and separate floating/settled readings; PDF output format determined by municipality template.

### Technical Constraints (Field Operations)

- Offline capability is non-negotiable: commercial kitchens and basements commonly have no cellular signal. Job forms must be completable offline with local storage, syncing all data (including photos) on connection restore without data loss.
- Photo capture within the app (not requiring a separate camera app) is required for before/after trap documentation. Photos are attached to the job record and optionally embedded in the PDF (municipality-dependent).
- Mobile PWA must be installable to iOS and Android home screens (Add to Home Screen manifest) for perceived native experience without App Store dependency.
- Service history must be searchable and filterable by date range, customer, technician, and compliance PDF delivery status.

### Two-Sided Access Model

- Operators (service company) have full read/write access to their account: customers, jobs, PDFs, invoices, technicians.
- Technicians have mobile-only read access to assigned jobs and write access to job completion forms — no customer management, billing, or other operator data.
- Restaurant portal users have read-only access to their own location's compliance history — no access to any other restaurant's data, no access to operator business data, no access to invoice amounts.
- Row-level security enforced at the database layer (Supabase RLS policies) for all three access levels.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**Two-sided compliance network effect:** No competitor has the restaurant portal. When restaurant owners rely on GrillRun for their compliance history access, they create pull demand: restaurant owners ask their service companies "do you use GrillRun?" and push back on switching to non-GrillRun providers. This inverts the typical B2B SaaS dynamic — the service company's customer becomes an acquisition and retention driver. This network effect compounds over time as GrillRun's restaurant database grows.

**Municipality-formatted PDFs as the wedge:** Generic FSM tools treat the compliance document as a text attachment. GrillRun treats it as a regulatory artifact — structured data rendered into the precise municipal form format. This distinction is invisible to competitors (they see "PDF export") but obvious to users (health inspector accepts GrillRun's output immediately; a ServiceTitan Word export gets rejected). The technical investment in template fidelity creates a moat that is expensive to replicate and invisible to copy.

**LTD-first to community-first pipeline:** No grease trap software has ever appeared on AppSumo. The solo operator profile (small business, budget-constrained, legitimacy-seeking, relies on peer recommendations) maps exactly to AppSumo's buyer base and the NAWT chapter network. 500 LTD customers = 500 testimonials, word-of-mouth to the NAWT chapter network, and G2 reviews — a community flywheel that is essentially unavailable to RouteHouse-style enterprise players.

### Validation Approach

- AppSumo launch validates price point and market demand within 60 days — hard data before subscription investment
- <5% support ticket rate on generated PDFs validates template fidelity
- Restaurant portal activation rate >40% validates two-sided value hypothesis
- Operator referral rate >10% by month 3 validates community flywheel

### Risk Mitigation

- **Municipal form variation risk:** Template system designed for non-engineer configuration; customer-submitted template requests + community contribution model for smaller municipalities; charge $99 for custom template creation
- **LTD-to-subscription conversion risk:** Phase 2 features (route optimization, SMS reminders) designed specifically for subscription upsell to LTD customers; LTD tier includes no ongoing support SLA after 90 days

---

## SaaS B2B Specific Requirements

### Multi-Tenancy Architecture

- Each operator account (company) is a fully isolated tenant: customers, jobs, PDFs, invoices, technicians, and templates are scoped to the operator account
- Restaurant portal users belong to individual restaurant records within an operator account — no cross-tenant data access
- Supabase RLS policies enforce tenant isolation at the database layer without application-level filtering

### Role & Permission Model

| Role | Capabilities |
|------|-------------|
| Operator (Owner) | Full account access: customers, jobs, PDFs, invoices, technicians, billing, templates, portal management |
| Technician | Mobile: view assigned jobs, complete job forms, capture photos; no customer management, no billing |
| Restaurant Portal | Read-only: view and download compliance PDFs for their specific location(s) only |

### Billing & Subscription Management

- AppSumo LTD tiers: $199 (1–2 trucks, lifetime) and $349 (3–5 trucks, lifetime) — integrated via Stripe or AppSumo API
- Subscription tiers: Solo $39/month (1–2 trucks), Growth $79/month (3–5 trucks), Fleet $149/month (6–10 trucks)
- Annual discount: 2 months free (17%) for annual commitment
- Truck count = number of active technician accounts; operator can deactivate technicians to reduce tier
- Stripe Checkout for invoice payment links embedded in customer invoice emails
- Billing portal (Stripe Customer Portal) for subscription self-management

### Integration Requirements

- **Stripe:** LTD purchase, subscription billing, invoice payment links, Customer Portal
- **Resend (or SendGrid):** Transactional email — compliance PDF delivery, invoice delivery, restaurant portal invitations, job completion notifications
- **Supabase Storage:** Compliance PDF files, job photos (signed URLs for secure restaurant portal access)
- **pdf-lib:** Server-side programmatic PDF generation (no headless browser dependency)
- Future (Phase 2): **Twilio** for SMS reminders; **Google Maps Distance Matrix API** for route optimization

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Compliance-first MVP — prove the compliance PDF generation workflow works flawlessly and replaces paper before adding routing, optimization, or reporting features. The differentiator is the compliance document; everything else is table stakes FSM.

**Resource Requirements:** 1–2 developers, 4-week build, AppSumo submission in week 5–6, live week 7–8.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo operator: import customers → assign jobs → complete mobile job form → PDF auto-generated and emailed → invoice sent
- Small fleet operator: same flow with multi-technician job assignment + office manager admin role
- Restaurant portal: receive invite → view compliance history → download PDFs

**Must-Have Capabilities:**

1. Customer & property management with CSV import and interceptor details
2. Technician profiles with certification numbers and disposal site info
3. Scheduled job creation (recurring + one-off) with technician assignment
4. Mobile job card: offline-capable PWA, all standard FOG manifest fields, before/after photo capture
5. FOG compliance PDF generation using municipality-specific templates (10 metro templates at launch)
6. Auto-email compliance PDF to restaurant contact on job completion
7. PDF resend and delivery status tracking
8. Invoice auto-generation on job completion with Stripe payment link
9. Restaurant client portal: email invite, read-only compliance history, PDF download
10. Operator dashboard: today's jobs, upcoming service dues, recent PDFs, invoice payment status
11. Stripe LTD billing integration (AppSumo launch)
12. Supabase Auth with role-based access (Operator / Technician / Restaurant Portal)

### Post-MVP Features

**Phase 2 (Months 4–12):**
- Route optimization (Distance Matrix API — sequence jobs by proximity and account for route efficiency)
- SMS reminders to restaurants for upcoming scheduled service (Twilio)
- FOG 25% threshold alerts and service frequency recommendations
- Expanded template library: top 50 US metros
- Community template submission system
- Custom template creation service ($99/template paid add-on)
- Automated overdue service alerts to operators

**Phase 3 (Months 13–36):**
- Septic pumping service type (same routing + manifest pattern; doubles addressable market)
- Portable restroom service type with waste manifest compliance
- Multi-service unified dashboard for mixed-fleet operators
- QuickBooks Online real-time invoice sync
- Multi-location restaurant group management (franchise chain compliance dashboard)
- Digital manifest submission to municipal online FOG portals
- Grease trap technician certification renewal tracking and alerts

### Risk Mitigation Strategy

**Technical Risks:** Offline sync edge cases (partial uploads, photo sync failures) — mitigate with explicit sync status UI, retry logic, and conflict resolution defaulting to most recent field completion. Municipal template variation — mitigate by launching only the 10 metros where field layout is fully verified, then expanding based on customer-submitted accuracy feedback.

**Market Risks:** RouteHouse pricing response — mitigate by locking in 500 LTD customers at the fixed price before RouteHouse can react (90-day window); LTD pricing creates contractual switching cost. Small TAM — mitigated by Phase 2 septic/portable restroom expansion sharing the same codebase and compliance document infrastructure.

**Resource Risks:** 4-week build requires strict MVP discipline — PDF generation and offline mobile are the two highest-risk items; build and validate these in Week 1–2 before building UI-heavy features.

---

## Functional Requirements

### Customer & Property Management

- FR1: Operators can create, edit, and delete restaurant customer records with name, address, interceptor type, interceptor size (gallons), pump-out frequency, billing contact, and compliance email contact
- FR2: Operators can import customer records in bulk from CSV with field mapping to GrillRun's data model
- FR3: Operators can view each customer's full service history (all past jobs, compliance PDFs, invoices) in a single customer record view
- FR4: The system auto-calculates and displays next service due date per customer based on last service date and configured pump-out frequency
- FR5: Operators can search and filter the customer list by name, address, next service due date, and assigned technician

### Technician & Job Management

- FR6: Operators can create technician profiles with name, certification number, default disposal site (name, permit number), and contact info
- FR7: Operators can create scheduled jobs (one-off and recurring) and assign them to specific technicians
- FR8: Technicians can view their assigned job list for the current day and upcoming days on mobile, sorted by route order
- FR9: Operators can view all technicians' job assignments and completion status from the dashboard
- FR10: Operators can reassign or reschedule jobs before or after they are started

### Mobile Job Card & Field Data Capture

- FR11: Technicians can open and complete a job card on mobile with all standard FOG manifest fields: service date/time, gallons pumped, FOG percentage, baffle conditions (inlet/outlet), effluent filter condition, disposal site, technician certification number, and customer signature or skip notation
- FR12: Technicians can capture before and after photos of the grease trap within the job card using the device camera
- FR13: Technicians can complete job forms offline (no cellular/WiFi connection required); completed jobs sync automatically when connectivity is restored
- FR14: Offline job completions are stored locally without data loss; sync includes all job fields and attached photos
- FR15: Operators can add job-level notes visible to the assigned technician (e.g., "access via rear gate, call ahead")

### FOG Compliance PDF Generation

- FR16: The system generates a municipality-formatted FOG compliance PDF automatically when a technician completes a job card
- FR17: The generated PDF uses the template configured for the customer's municipality, with all required fields populated from job form data and technician profile
- FR18: Operators can select from available municipality templates when creating or editing a customer record
- FR19: Generated PDFs are stored permanently in the operator's account and are never deleted
- FR20: Operators can manually trigger PDF re-generation for a completed job (e.g., if data was corrected after completion)
- FR21: Operators can manually resend a compliance PDF to any email address from the job record

### Email Delivery & Notifications

- FR22: The system automatically emails the compliance PDF to the restaurant's compliance contact email on job completion
- FR23: The system automatically emails the invoice to the restaurant's billing contact email on job completion
- FR24: Each job record displays PDF delivery status (sent, failed, resent) with timestamps
- FR25: Operators receive in-app and/or email notification when an invoice is paid via Stripe payment link
- FR26: Restaurant portal contacts receive an email invitation to create their portal account after their first completed service

### Invoice Generation & Billing

- FR27: The system auto-generates a service invoice on job completion, pre-populated with job date, service address, technician name, job description, and line item pricing
- FR28: Operators can configure per-customer pricing (flat service fee or itemized line items)
- FR29: Invoices include an embedded Stripe payment link for online card payment
- FR30: Operators can view invoice payment status (pending, paid, overdue) across all customers from the dashboard
- FR31: Operators can manually mark invoices as paid (for check or cash payments outside Stripe)

### Restaurant Client Portal

- FR32: Restaurant contacts can create a portal account via invitation link and access their location's compliance history
- FR33: Restaurant portal users can view a list of all historical compliance PDFs for their location, sortable and filterable by date and technician
- FR34: Restaurant portal users can download individual compliance PDFs or export a date-range set as a zip archive
- FR35: The restaurant portal is accessible and fully functional on mobile browsers (for use during on-site health inspector visits)
- FR36: Restaurant portal access is strictly scoped to the invited restaurant's records; no cross-restaurant or operator business data is visible

### Operator Dashboard & Reporting

- FR37: Operators can view today's job list with technician assignment and completion status from the main dashboard
- FR38: Operators can view a list of customers with upcoming service due dates within the next 30 days
- FR39: Operators can view recent compliance PDFs generated with delivery status
- FR40: Operators can view open invoices (unpaid and overdue) with one-click access to send payment reminders
- FR41: Operators can filter and export job history (CSV) by date range, customer, and technician

### Account & Subscription Management

- FR42: Operators can manage their subscription tier and billing information through a Stripe Customer Portal integration
- FR43: Operators can add, edit, and deactivate technician accounts; deactivating a technician below the tier truck limit reduces the billable truck count
- FR44: The system enforces truck count limits per subscription tier (1–2 trucks for Solo; 3–5 for Growth; 6–10 for Fleet; LTD tier limits per purchased plan)
- FR45: Operators can configure their company profile (name, license number, default disposal site) used in all compliance PDFs

---

## Non-Functional Requirements

### Performance

- Compliance PDF generation completes in <2 seconds for a standard 1-page municipal manifest (measured server-side from job completion trigger to PDF stored in Supabase Storage)
- End-to-end job completion to email delivery (PDF + invoice): <30 seconds under normal load
- Mobile job card form renders and is interactive in <3 seconds on a 4G connection (measured as Time to Interactive)
- Operator dashboard initial load: <3 seconds for accounts with up to 500 customers and 10,000 historical jobs
- Restaurant portal compliance history list: <2 seconds for up to 500 service records per location

### Security

- All data encrypted at rest (Supabase default AES-256) and in transit (TLS 1.2+)
- Compliance PDFs stored in Supabase Storage with signed URLs (time-limited, non-guessable) — no public file access
- Row-level security (RLS) policies enforced at the Postgres layer for all three user roles; application-layer filtering is a secondary defense, not the primary
- Stripe handles all payment card data; GrillRun never stores or transmits raw card numbers
- Restaurant portal invitations expire after 72 hours if not activated; expired links produce no information about the account
- Technician accounts cannot access any operator data beyond their assigned jobs (enforced by RLS)
- Supabase Auth provides JWT-based session management; sessions expire after 24 hours of inactivity

### Scalability

- System supports up to 500 concurrent operator accounts at MVP launch without performance degradation
- Supabase infrastructure scales horizontally; no architectural changes required to support 5,000+ operator accounts within 24 months
- PDF generation is stateless and can be run as parallel Supabase Edge Functions; no queue required at MVP scale (500 operators × 10 jobs/day = 5,000 PDFs/day peak)
- Photo storage scales via Supabase Storage with no operator-side storage limits enforced at MVP (revisit at 1,000 operators with high photo volume)

### Reliability & Offline

- API uptime: 99.5% monthly SLA (excluding planned maintenance windows announced 48 hours in advance)
- Offline job completion: zero data loss guaranteed for any job started on mobile. Local storage persists through device reboot; sync retries on connection restore with exponential backoff
- Photo sync failure: if photo upload fails on reconnect, the job completion record is preserved and the photo sync retried; job is never marked lost due to photo sync failure
- PDF generation failures: if PDF generation fails after job completion, the job record is preserved, the failure is logged, and the operator receives an in-app notification with a "Retry PDF generation" action — no silent failures

### Accessibility

- Restaurant client portal: WCAG 2.1 AA compliance for text contrast, keyboard navigation, and screen reader compatibility (restaurant staff may access during inspections on shared devices with accessibility settings enabled)
- Operator dashboard and mobile job card: minimum WCAG 2.1 A compliance (contrast ratios, tap target sizes ≥44px for mobile)
- All PDF compliance documents generated by GrillRun include machine-readable text (not image-scanned) for restaurant portal users who require text accessibility

### Integration Reliability

- Stripe webhooks: payment status updates processed within 30 seconds of Stripe event delivery; failed webhook delivery retried up to 3 times with exponential backoff
- Email delivery (Resend): compliance PDFs and invoices delivered within 60 seconds of job completion under normal conditions; failed deliveries logged in job record delivery status with error code
- Supabase Storage: signed URL expiry set to 7 days for restaurant portal PDF downloads; URLs are refreshed automatically on portal page load — no expired link errors for active portal users

---

*PRD generated autonomously from product brief and market research — 2026-12-02*
*Ready for Architecture step in AutoMVP pipeline*
