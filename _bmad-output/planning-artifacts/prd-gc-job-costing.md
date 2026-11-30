---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/gc-job-costing.md
  - _bmad-output/planning-artifacts/research/market-gc-job-costing-research-2026-11-29.md
  - _bmad-output/planning-artifacts/brief-gc-job-costing.md
workflowType: prd
project_name: gc-job-costing
product_name: BuildTrace
user_name: Root
date: 2026-11-30
classification:
  projectType: saas_b2b
  domain: construction_software
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document — BuildTrace

**Author:** Root
**Date:** 2026-11-30
**Product:** BuildTrace — Real-Time Job Costing for Small Residential GCs
**Version:** 1.0

---

## Executive Summary

BuildTrace is a mobile-first, job-costing-first SaaS platform targeting small residential general contractors doing 4–15 homes per year. It answers one question that no affordable tool answers today: *"Am I over or under budget on this job right now?"*

The $49–99/month market segment for real-time job costing in residential construction is structurally unoccupied. Procore and Buildertrend are priced for large commercial contractors ($10K–30K+/year). JobTread — the closest substitute at $99/month flat — raised prices to $199+/user in 2026, displacing its own core audience. QuickBooks' job costing is a structural workaround that leaves 25–35% of costs unassigned and operates only in hindsight. Small GCs are running 4–15 homes/year at 6–8.7% net margins from spreadsheets that "are always wrong by the time we're 60% through a job."

**Target users:** Small residential GCs and custom home builders (4–15 homes/year), construction bookkeepers (influence node), and field supervisors/subcontractors (expense entry).

**Revenue target:** $45K MRR by Month 12 at ~$80 ARPU average (~562 paying customers).

### What Makes This Special

BuildTrace wins by being job-costing-first at a price point that makes sense for small GCs:

1. **Job-costing-first UX** — The dashboard IS the product: live budget-vs-actual by cost category per job, visible from mobile before the morning drive to the site. No construction management overhead.
2. **Change order documentation built in** — Customer sign-off workflow (email link + e-signature) auto-updates the job budget, creating a legally defensible record for every scope change.
3. **Mobile expense entry in <30 seconds** — Photo receipt → category → job → submit. Designed for field workers on spotty site Wi-Fi.
4. **QuickBooks sync that construction bookkeepers trust** — Validated against the top 10 edge cases construction bookkeepers encounter; earns bookkeeper referral as a growth channel.
5. **Flat-rate pricing, no per-user charges** — Transparent tiers ($49/$79/$99/month) with no seat licensing. A 2-person GC and a 10-person GC with 5 field workers pay the same rate.

The founding insight: small GCs don't need better project management software. They need a live financial dashboard per job, with change orders documented in real time and expenses logged from the field — simple enough that an owner-operator uses it every morning without thinking.

## Project Classification

- **Project Type:** SaaS B2B (construction vertical, single-tenant per account)
- **Domain:** Construction software / field service management
- **Complexity:** Medium — QuickBooks Online integration edge cases, construction domain terminology, mobile-offline expense entry, e-signature workflow
- **Project Context:** Greenfield — net new product with no existing codebase
- **Build Estimate:** 8–10 weeks to MVP; primary technical risk is QuickBooks sync edge cases

---

## Success Criteria

### User Success

**North Star Behavior:** A trial user creates one real active job with actual expenses entered within 7 days of signup. Users who achieve this convert to paid at significantly higher rates and churn at significantly lower rates than any other cohort.

| Behavior | Target | Why It Matters |
|---|---|---|
| First real job created with 3+ expenses within 7 days of trial | >40% of trial starters | Strongest predictor of conversion; indicates product delivers core value |
| Mobile app opened ≥3 days/week per active user | >60% of paying users by M2 | Habit formation = retention; job costing only works if used daily |
| At least 1 change order documented per active job | >50% of paying users by M3 | Indicates core workflow adoption, not just passive tracking |
| At least 1 expense entered from mobile per active job per week | >50% of paying users by M2 | Field-first usage confirms the mobile entry flow works |
| QB sync run at least 2×/month per account with QB connected | >80% of QB-connected accounts | Indicates bookkeeper satisfaction with integration |

**User Success Moment:** A GC opens BuildTrace the morning after first day of data entry and sees that framing is at 78% of budget at 65% of estimated completion. They call their framing sub immediately. They've never caught this in real time before.

### Business Success

| Metric | M3 Target | M6 Target | M12 Target |
|---|---|---|---|
| Paying customers | 50 | 150 | 500 |
| MRR | $3,500 | $11,000 | $45,000 |
| Trial-to-paid conversion | >15% | >20% | >25% |
| Monthly churn | <6% | <4% | <3% |
| Bookkeeper partner accounts active | 5 | 20 | 60 |
| Net Promoter Score | >35 | >45 | >55 |
| QB sync satisfaction ("works well, no cleanup") | >85% | >90% | >93% |

**Critical Revenue Path:** LTD launch (M1–2) generates $7,450–12,450 one-time (validation capital); MRR path targets $45K at $80 ARPU by M12.

### Technical Success

- Expense entry flow completes in ≤3 taps on mobile under spotty 3G conditions
- QB sync pushes job expenses to QBO with zero duplicate transactions and correct job assignments in ≥95% of syncs
- Change order sign-off email link delivered within 60 seconds of creation
- Mobile app functions in offline mode (expense captured locally, synced when connectivity returns)
- Job dashboard loads within 3 seconds for accounts with up to 50 active jobs

### Measurable Outcomes

**Month 3 Gate (proceed to growth phase only when all met simultaneously):**
1. 50 paying customers
2. Monthly churn <6%
3. 5+ construction bookkeepers actively recommending BuildTrace
4. QB sync satisfaction >85%
5. >40% of active users log ≥1 mobile expense per week

---

## Product Scope

### MVP — Minimum Viable Product (Weeks 1–10)

The MVP answers one question perfectly: *"Is this job on budget right now?"*

**Core User Journeys Supported:**
- GC sets up a new job with budget per category and tracks actuals in real time
- Field worker or GC enters an expense from mobile in <30 seconds
- GC creates and gets customer sign-off on a change order
- GC views live dashboard of all active jobs (budget vs. actual by category)
- Bookkeeper connects QB Online and reviews synced job expenses

**Must-Have Capabilities:**
- Job creation with configurable cost categories (residential GC defaults pre-populated)
- Budget entry per category and total contract value
- Mobile expense entry: amount, vendor, date, category, job, photo receipt
- Change order creation with e-signature link (email delivery + typed-name confirmation)
- Live job dashboard: budget vs. actual vs. percentage complete per category, color-coded status (green/yellow/red)
- Summary dashboard: all active jobs at a glance
- Subcontractor tracking: contracted amount, invoices received, payment status per job
- QuickBooks Online OAuth sync: push expenses to QBO tagged with job
- Role-based team access: Admin, Field (expense entry only), Bookkeeper (read-only + QB sync)
- PDF export: per-job cost summary and change order log
- Mobile app (iOS + web-responsive Android) for all roles

### Growth Features (Post-MVP, Months 3–9)

- **Budget forecasting alerts:** Push notification when category trending to overrun — "Framing is 15% over at 60% complete; projected final $12,400 over budget"
- **AI receipt categorization:** Photo of receipt → AI suggests category and amount → user confirms in one tap
- **Job profitability history:** Completed job P&L dashboard — average margin by job type, margin trend over time
- **Bookkeeper multi-client dashboard:** Read-only view across all GC clients in one login
- **Xero integration:** Expand accounting sync beyond QBO
- **In-app e-signature (DocuSign-lite):** Upgrade from email-link signature to native in-app signing

### Vision (Future, Months 9–36)

- Lien waiver tracking (generate, send, track conditional/unconditional per sub per job)
- Sub compliance tracking (COI expiration alerts, W9 collection, license verification)
- Estimating integration (import from Excel/CSV or direct integration with Buildxact, Clear Estimates)
- Industry benchmarking ("Similar custom home builds ran framing 8% over budget")
- Construction lender integration (job cost data as draw request basis)
- NAHB formal partnership

**Out of Scope for MVP (explicitly deferred):**

| Feature | Reason |
|---|---|
| Estimating / takeoffs | Doubles build scope; GCs already estimate in spreadsheets |
| Scheduling / Gantt charts | Buildertrend owns this; don't compete on their strength |
| Client communication portal | Nice-to-have; GCs text/email already |
| Lien waiver tracking | Important but V2 |
| Sub compliance (COI, W9) | V2 |
| Xero / FreshBooks sync | 85%+ of segment uses QBO; Xero is V2 |
| Invoice generation / AR billing | Out of scope for a job costing tool |
| Payroll / time tracking | WorkYard, ClockShark own this |
| AI receipt categorization | V1.5 after entry patterns established |
| Multi-company / franchise accounts | Bookkeeper channel feature; V2 |

---

## User Journeys

### Journey 1: Marcus — The 5-Home/Year Custom Builder (Primary Success Path)

**Marcus** is 44, suburban North Carolina, builds 4–6 custom homes/year at $600K–1.2M per home. His wife handles books in QuickBooks on evenings. He uses Google Sheets for "real" budget tracking, but the Sheet is always 2–3 weeks behind.

**Opening Scene:** Marcus discovers he lost $24,000 on a 2023 build due to untracked framing overruns — found out only at job close. He searches r/ConstructionMNGT and finds BuildTrace recommended in a thread. He clicks a "7-day trial, no credit card" link.

**Rising Action — Onboarding (Days 1–3):**
Marcus creates an account. The onboarding prompts him to: set up categories (pre-populated: Site/Demo, Foundation, Framing, Roofing, Exterior, Plumbing Rough, Electrical Rough, HVAC, Insulation, Drywall, Finish Carpentry, Flooring, Painting, Cabinets & Counters, Plumbing Finish, Electrical Finish, Landscaping, Other), enter estimated budget per category for his current active job, then enter actuals he has. First job live in under 45 minutes. He installs the mobile app and enters two expenses from that day's framing invoice.

**Climax — Aha Moment (Day 2):**
Marcus checks BuildTrace the next morning and sees the bar chart: Framing is at 78% of budget at 65% of estimated completion. He's $3,200 over on framing with 35% of work still to come. He immediately calls his framing sub. He's never caught this in real time before. This is the retention event.

**Resolution — Change Order First Use (Week 1–2):**
A homeowner requests upgraded cabinet hardware — $3,800 upcharge. Marcus opens BuildTrace, creates a change order, adds a note and photo of the hardware spec sheet, and sends the homeowner a sign-off link from his phone. The homeowner e-signs within an hour. The job budget updates automatically. This replaces a verbal agreement that would have been a $3,800 dispute 60 days later.

**New Reality — Day 7 Conversion:**
Marcus has one real job loaded with real data, one change order documented, and mobile expense entry working for his field supervisor. He converts to paid ($79/mo Builder tier) without hesitation. QuickBooks sync sends a week of expenses to QBO; his wife confirms it looks right.

**Long-Term:** Every Monday morning, Marcus opens BuildTrace before he leaves the house. 3 active jobs on the dashboard, each color-coded. It becomes the first decision he makes each week. After 6 months, he has 11 completed jobs' cost history — he would not leave without exporting all of it.

---

### Journey 2: Sarah — The 10-Home/Year Small GC (Power User, Multi-Job Management)

**Sarah** is 38, suburban Atlanta, 10–12 homes/year at $400K–900K per home, 5 employees. She was on JobTread at $99/month for 3 years. JobTread's 2026 price jump raised her bill from $99 to $279 for 4 users. She left, tried Buildertrend (hated the complexity), and is now on a combination of Contractor Foreman + QuickBooks that neither she nor her admin is happy with.

**Opening Scene:** Sarah's external bookkeeper calls to say the QB sync from Contractor Foreman is creating duplicate transactions again. She searches "JobTread alternative 2026" and finds BuildTrace. She signs up for a trial, specifically looking at the QB sync before she commits anything.

**Rising Action — Multi-Job Setup:**
Sarah loads 4 active jobs over the first 3 days. Her estimator's estimates import easily as category budgets. She invites her 2 field supervisors as Field users (expense entry only) and her bookkeeper as a Bookkeeper user (read-only + QB sync). Within 72 hours, the full team is entering expenses from their phones.

**Climax — Monday Morning Ritual:**
One week in, Sarah runs her Monday morning ritual: opens BuildTrace, scans 5 active jobs on the summary dashboard. One job shows electrical at 110% of budget at only 50% completion — she calls the electrical sub the same morning to renegotiate before it compounds. Her bookkeeper runs QB sync and confirms no duplicates, no unassigned transactions.

**Resolution — Change Order Backlog:**
Sarah runs a change order report on her 4 active jobs. She realizes she's been letting verbal change orders slip through on 2 of them. She spends 20 minutes documenting 3 backlogged change orders with the best evidence she has. Going forward, she creates change orders on-site immediately.

**New Reality:** Sarah pays $99/month for unlimited jobs, unlimited users. She's paying less than she was paying for JobTread at 4 users ($279/mo), with better change order tracking and a QB sync her bookkeeper trusts.

---

### Journey 3: Construction Bookkeeper — The Influence Node (Partner Adoption Path)

**Jennifer** is a QuickBooks ProAdvisor with a construction specialty, managing 14 GC clients from her home office. She hears about BuildTrace from a client (Sarah) who switched from Contractor Foreman. Jennifer asks for a demo of the QB sync behavior specifically.

**Opening Scene:** Jennifer creates a Bookkeeper partner account. She reviews the QB sync documentation — specifically looking for how BuildTrace handles: (1) expenses entered before a QBO Customer/Job exists, (2) duplicate transaction prevention, and (3) what happens when she manually creates a transaction in QBO that also exists in BuildTrace.

**Rising Action — Validation:**
Jennifer runs QBO sync for Sarah's account with her own QBO login (read-only bookkeeper access). She reviews the sync log: 47 transactions synced, 0 errors, 0 duplicates. She tests an edge case by creating a manual transaction in QBO and running sync again — BuildTrace correctly skips it rather than duplicating. She approves.

**Climax — Recommendation:**
Jennifer sends a note to 3 of her other GC clients who've been complaining about spreadsheets and QuickBooks job costing workarounds. She recommends BuildTrace with specific wording: "QB sync is clean, no cleanup work for me. Use the Builder tier at $79/month."

**Resolution — Referral Channel:**
Within 60 days, 3 of Jennifer's GC clients have signed up for BuildTrace paid accounts. Jennifer has become an active referral source. She gets a bookkeeper partner page on BuildTrace's website listing her as a recommended construction bookkeeper.

---

### Journey 4: Field Supervisor — Mobile Expense Entry (High-Frequency Daily Use)

**Carlos** is 34, field supervisor for Marcus's company. He's on job sites 90% of the time, usually on his phone, often on spotty LTE. He has zero interest in learning software.

**Opening Scene:** Marcus tells Carlos he needs to start logging expenses from the field using a new app. Carlos is skeptical — the last app Marcus asked him to use lasted 3 weeks before everyone stopped.

**Rising Action — First Use:**
Carlos downloads the app. The only screen he ever sees is the expense entry screen. He opens the camera, takes a photo of a Home Depot receipt for lumber. He taps the category (Framing), taps the job (Ridgewood Drive), and hits submit. It takes 22 seconds. He shrugs — that's not bad.

**Climax — Offline Entry:**
Two weeks in, Carlos tries to log a supply expense in an area with no signal. The app shows "saved — will sync when online." When he drives back to signal range, the expense syncs automatically. He never loses a receipt again.

**Resolution:** Carlos logs 3–5 expenses per week without being asked. The habit forms because the app doesn't require more than 3 taps. Marcus never has to chase him for receipts.

---

### Journey Requirements Summary

| Journey | Capabilities Revealed |
|---|---|
| Marcus — Primary Success Path | Job setup, budget entry, dashboard (per-job + summary), mobile expense entry, change order creation + sign-off, QB sync, trial-to-paid conversion flow |
| Sarah — Power User | Multi-job management, team invite + roles, bookkeeper QB sync access, change order backlog and reporting, tier upgrade path |
| Jennifer — Bookkeeper Partner | Bookkeeper partner account type, QB sync documentation + edge case handling, sync log, read-only access across client accounts, referral channel mechanics |
| Carlos — Field Supervisor | Mobile-only expense entry, offline capture + sync, photo receipt attachment, 3-tap maximum flow, Field user role (expense entry only) |

---

## Domain-Specific Requirements

BuildTrace operates in construction software — a medium-complexity domain. No healthcare, financial services, or government compliance requirements apply. The domain-specific concerns are:

### QuickBooks Online Integration Requirements

QuickBooks Online sync is the highest-risk component and the primary reason construction bookkeepers trust or distrust a tool. The following behaviors must be explicitly defined and tested:

- **Job Assignment:** Every expense synced to QBO must be tagged with the correct QBO Customer/Job. Expenses with no job assignment in BuildTrace must hold in a pending state rather than sync untagged.
- **Duplicate Prevention:** BuildTrace must maintain a sync ledger of transaction IDs. Re-syncing must check the ledger before creating QBO transactions; transactions already in QBO must never be duplicated.
- **Manual Transaction Coexistence:** Transactions manually entered in QBO by a bookkeeper must not be duplicated or overwritten by BuildTrace sync. BuildTrace's sync is append-only from BuildTrace → QBO.
- **Category/Account Mapping:** BuildTrace cost categories must map to configurable QBO Chart of Accounts items. Default mapping provided; bookkeeper can reconfigure.
- **Sync Log:** Every sync operation logs timestamp, records synced, records skipped, errors, and resolution steps for each error.
- **OAuth Token Refresh:** QBO OAuth tokens expire every 60 days. BuildTrace must handle refresh transparently without breaking sync and must notify account admins 7 days before expiry.

### Construction Domain Terminology

BuildTrace must use contractor language, not accounting language:
- "Cost categories" not "cost codes" or "GL accounts"
- "Framing budget" not "cost code 05100"
- "Change order" not "change request" or "scope variation"
- "Sub invoice" not "accounts payable"
- "Job" or "project" not "engagement" or "matter"

### Change Order Legal Defensibility

The change order sign-off mechanism must be legally defensible in all 50 US states for contract modification purposes:
- MVP: Email delivery of sign-off link + typed name + timestamp constitutes valid contract modification confirmation in all US jurisdictions when combined with the written change order description
- Sign-off records must include: GC company name, job name, change order description, dollar amount, date sent, date signed, IP address of signatory, typed name as attestation
- Change order records must be immutable after sign-off; no editing permitted
- PDF export of signed change order must include all attestation fields

### Mobile Performance in Construction Field Conditions

Construction sites commonly have poor cellular coverage (3G/edge, signal loss, roaming between carriers). Mobile expense entry must:
- Accept expense entry and photo capture with zero connectivity (offline-first queue)
- Sync automatically when connectivity returns without user action
- Never lose a captured expense due to connectivity failure
- Photo compression must keep expense entry responsive on 3G (target <5 seconds for photo upload initiation)

---

## SaaS B2B Specific Requirements

### Multi-Tenancy and Account Isolation

- Each GC company is a fully isolated account; no data shared between accounts
- Bookkeeper partner accounts may be granted read-only access to multiple GC accounts without data commingling
- All data operations (expense entry, dashboard queries, sync) must scope to the authenticated account

### Role-Based Access Control

| Role | Capabilities |
|---|---|
| **Admin** | Full access: job setup, budget entry, expense entry, change orders, team management, QB sync configuration, billing |
| **Field** | Expense entry only: submit expenses with photo, view own submitted expenses; no dashboard, no job setup, no QB sync |
| **Bookkeeper** | Read-only: all job dashboards, all expenses, all change orders, QB sync execution and sync log; no expense entry, no job setup, no billing |

- Roles are per-account; a user may have different roles in different GC accounts (relevant for bookkeeper partners)
- No per-user pricing; unlimited users of all roles per subscription tier

### Subscription and Billing

| Tier | Price | Active Jobs | Features |
|---|---|---|---|
| **Starter** | $49/mo | 3 | Core job costing, change orders, mobile entry, reports |
| **Builder** | $79/mo | 10 | All Starter + QB sync, sub tracking, PDF exports |
| **Team** | $99/mo | Unlimited | All Builder + bookkeeper partner access, priority support |

- Subscription managed via Stripe
- Trial: 7 days, no credit card required, all Team features unlocked during trial
- LTD tiers: $149 (3-job limit), $249 (unlimited jobs) — launch tool only
- Job count limit enforced at job creation; existing jobs never disabled when limit reached

### Onboarding Requirements

- Account creation to first job live: target <45 minutes
- Pre-populated cost category templates for: Custom Home Builder, Kitchen/Bath Remodeler, General Contractor (Residential)
- In-app onboarding checklist: (1) Create first job, (2) Enter first expense, (3) Invite team member, (4) Connect QuickBooks
- 10-minute demo video embedded in onboarding flow (not gated behind email)
- No required onboarding call; self-service by design

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP — minimum viable set of capabilities that answers the core daily question ("Am I over or under budget right now?") and delivers the first retention event (seeing a real overrun in real time). Not a revenue MVP, not a platform MVP.

**Build Sequence (Weeks 1–10):**

| Phase | Weeks | Deliverables |
|---|---|---|
| Foundation | 1–2 | Auth, job CRUD, cost category setup, budget entry, basic dashboard |
| Expense Entry | 3–4 | Mobile expense entry, photo upload, offline queue, job categorization, actuals dashboard |
| Change Orders | 5–6 | Change order creation, e-sign (email link + typed name), budget auto-update, change order log |
| QuickBooks Sync | 7–8 | QBO OAuth, expense push, duplicate prevention, bookkeeper review mode, sync log |
| Sub Tracking + Reporting | 9–10 | Sub tracking, PDF reports, polish, role-based access, beta launch preparation |

**Primary Build Risk:** QuickBooks sync. Plan 2 extra weeks (weeks 7–8) specifically for edge case testing with real construction bookkeepers. Do not proceed to beta launch until at least 3 bookkeepers have validated the sync.

**Secondary Build Risk:** Change order e-signature. Use typed-name + timestamp (email link confirmation) for MVP; this is legally defensible in all 50 states without DocuSign.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:** Marcus's primary success path and Carlos's field expense entry journey are the minimum bar. Sarah's multi-job management is included. Jennifer's bookkeeper validation path is included.

**Must-Have Capabilities:**
- Job setup (name, client, dates, categories, budget per category, contract value)
- Expense entry (mobile + web, photo, category, job, vendor, date, offline support)
- Change order management (create, e-sign link, approve/reject status, budget auto-update, log)
- Live job dashboard (budget vs. actual per category, color-coded status, % complete)
- Summary dashboard (all active jobs, color-coded, sort by status)
- Subcontractor tracking (contracted amount, invoice tracking, payment status)
- QuickBooks Online sync (OAuth, push expenses, duplicate prevention, sync log, category mapping)
- Role-based team access (Admin, Field, Bookkeeper)
- PDF export (cost summary, change order log)
- Mobile app (iOS native + web-responsive for Android/web)

### Post-MVP Phases

**Phase 2 — Growth (Months 3–9):**
- Budget forecasting alerts (push notifications for category overrun projections)
- AI receipt categorization (reduce entry time from 30 seconds to 10 seconds)
- Bookkeeper multi-client dashboard (manage multiple GC accounts in one login)
- Job profitability history (completed job P&L and margin trends)
- Xero integration
- In-app e-signature upgrade (replace email-link with native signing)

**Phase 3 — Expansion (Months 9–36):**
- Lien waiver tracking
- Sub compliance tracking (COI, W9, license)
- Estimating integration (import from Excel, Buildxact, Clear Estimates)
- Industry benchmarking (aggregated anonymized job cost data)
- Construction lender integration (draw request documentation)

### Risk Mitigation Strategy

**Technical Risks:**
- *QB sync complexity* — Mitigation: hire/consult a QB ProAdvisor construction specialist during development for edge case testing; allocate 2 full weeks for QB sync only; define all 10 known edge cases before development starts
- *Mobile offline sync conflicts* — Mitigation: offline queue uses optimistic writes with server reconciliation; timestamp-based conflict resolution; never discard captured expenses
- *Change order legal validity* — Mitigation: legal review of email-link + typed-name confirmation validity in key states (NC, GA, TX, FL, CO — top residential GC states); document attestation fields that satisfy evidentiary standards

**Market Risks:**
- *JobTread rolls back price or adds small-team tier* — Mitigation: change order depth and mobile UX are independent differentiators; "built for small GCs" positioning is durable beyond price comparison
- *New AI-native entrant* — Mitigation: build construction community trust and bookkeeper network first; distribution moat is more defensible than product features at this scale

**Resource Risks:**
- *Smaller team than planned* — Minimum viable team: 1 full-stack engineer (mobile-capable) + 1 part-time construction domain advisor; defer QB sync to week 9–10 if needed, launch with CSV export as interim accounting bridge

---

## Functional Requirements

### Job Management

- FR1: Admins can create a job with name, client name, start date, estimated completion date, and total contract value
- FR2: Admins can configure cost categories per job, selecting from pre-populated residential GC defaults or adding custom categories
- FR3: Admins can set an estimated budget amount per cost category for each job
- FR4: Admins can edit job details and budget amounts at any time before job completion
- FR5: Admins can mark a job as complete, archived, or active
- FR6: Admins can view a list of all jobs filtered by status (active, complete, archived)

### Expense & Cost Tracking

- FR7: Admins and Field users can create an expense entry with amount, vendor/payee, date, cost category, and job assignment
- FR8: Admins and Field users can attach a photo of a receipt to any expense entry via mobile camera capture
- FR9: The mobile app captures and queues expense entries when offline and syncs automatically when connectivity is restored without data loss
- FR10: Admins can edit or delete expense entries they own; Admins can edit or delete any expense in their account
- FR11: Field users can view only their own submitted expenses; Admins can view all expenses across all jobs

### Change Order Management

- FR12: Admins can create a change order with description, affected cost category, dollar amount, and optional photo attachments
- FR13: The system sends an e-sign request to a customer-specified email address with a unique sign-off link
- FR14: The sign-off link enables the customer to review the change order details and confirm with their typed name and timestamp
- FR15: Upon customer sign-off, the change order status updates to Approved and the affected cost category's estimated budget updates automatically
- FR16: Admins can manually set change order status to Rejected with a note
- FR17: The system maintains an immutable change order log per job showing all change orders with status, amounts, timestamps, and sign-off attestation data
- FR18: Signed change orders cannot be edited; Admins can void a signed change order and create a replacement

### Dashboard & Reporting

- FR19: All users (per their role) can view a per-job dashboard showing budget vs. actual vs. budget-remaining per cost category as a bar chart
- FR20: The per-job dashboard displays a color-coded status indicator: green (<5% over budget), yellow (5–15% over), red (>15% over)
- FR21: The per-job dashboard displays contract value, total estimated cost, total actual cost, and current estimated margin
- FR22: Admins and Bookkeepers can view a summary dashboard of all active jobs with color-coded status, sortable by job name, status, and start date
- FR23: Admins can export a per-job cost summary report as PDF showing budget vs. actual by category
- FR24: Admins can export a change order log report as PDF for a specific job showing all change orders with sign-off attestation data

### Subcontractor Tracking

- FR25: Admins can add a subcontractor to a job with company name, contact, and contracted amount per scope
- FR26: Admins can record invoices received from a subcontractor with invoice amount, date, and payment status (Expected, Received, Approved, Paid)
- FR27: Admins can view a subcontractor summary per job showing contracted amount, total invoiced, total paid, and outstanding balance
- FR28: Invoice tracking does not process payments; it records payment status as a tracking mechanism only

### QuickBooks Online Sync

- FR29: Admins can connect a QBO account via OAuth and configure category-to-QBO-account mapping
- FR30: The system syncs BuildTrace expenses to QBO as transactions tagged with the matching QBO Customer/Job
- FR31: The system prevents duplicate transactions by maintaining a sync ledger; re-syncing never creates duplicate QBO entries
- FR32: Expenses with no job assignment are held in a pending sync queue; they are not synced until a job is assigned
- FR33: Bookkeepers can view a sync log showing timestamp, records synced, records skipped, and any errors with resolution guidance
- FR34: Bookkeepers can manually trigger a sync at any time; the system auto-syncs on a configurable schedule (daily minimum)
- FR35: The system notifies account Admins 7 days before QBO OAuth token expiry and handles token refresh transparently

### Team Management

- FR36: Admins can invite team members by email and assign a role (Admin, Field, Bookkeeper)
- FR37: Admins can revoke team member access at any time
- FR38: Bookkeeper users can be granted read-only access to multiple GC accounts without data commingling between those accounts
- FR39: The system enforces role-based access: Field users access only expense entry and their own expense history; Bookkeeper users access all read-only data and QB sync; Admins have full access

### Subscription & Onboarding

- FR40: Unauthenticated visitors can start a 7-day free trial with all Team tier features, no credit card required
- FR41: The system enforces active job limits per subscription tier (3 for Starter, 10 for Builder, unlimited for Team) at job creation; existing jobs are never disabled
- FR42: The onboarding flow presents an interactive checklist: Create first job, Enter first expense, Invite a team member, Connect QuickBooks
- FR43: Admins can upgrade or downgrade their subscription tier at any time; downgrade takes effect at next billing cycle

---

## Non-Functional Requirements

### Performance

- The per-job dashboard loads within 3 seconds for jobs with up to 1,000 expense entries, as measured by browser load timing on a 10Mbps connection
- The summary dashboard loads within 3 seconds for accounts with up to 50 active jobs
- Mobile expense entry completes from camera capture to "submitted" confirmation within 5 seconds on a 3G connection (photo compressed client-side before upload)
- QuickBooks sync completes within 60 seconds for batches up to 500 transactions

### Security

- All data transmitted between client and server uses TLS 1.2 or higher
- All data at rest (expenses, change orders, job budgets, QB credentials) is encrypted using AES-256
- QBO OAuth tokens stored encrypted at rest; never exposed in API responses or logs
- Change order sign-off attestation records (typed name, timestamp, IP address) are write-once; the data store prevents modification after creation
- Session tokens expire after 24 hours of inactivity; users must re-authenticate
- Password requirements: minimum 8 characters with at least 1 uppercase, 1 number, 1 special character; bcrypt hashing with cost factor ≥12

### Reliability

- System maintains 99.5% uptime during US business hours (8am–8pm ET, Monday–Saturday) as measured by uptime monitoring
- Mobile offline queue retains captured expenses for up to 7 days without connectivity before surfacing a data-loss warning to the user
- QB sync failures surface actionable error messages within the sync log within 30 seconds of failure; failures never silently drop transactions
- Job cost data (expenses, change orders, budgets) is backed up with point-in-time recovery capability with ≤1-hour RPO

### Scalability

- System supports up to 500 concurrent authenticated users at MVP launch with <10% degradation in dashboard load time
- Architecture supports horizontal scaling to 5,000 concurrent users without code changes (stateless API, horizontally scalable data layer)
- Storage design supports accounts with up to 10,000 expenses and 500 jobs without query performance degradation

### Integration

- QuickBooks Online API integration must handle the following documented edge cases before GA launch: (1) duplicate transaction prevention on re-sync, (2) manual QBO transactions not overwritten, (3) expenses with no job assignment not synced until job assigned, (4) OAuth token expiry and refresh, (5) QBO Customer/Job not found (hold in error queue), (6) QBO API rate limit backoff and retry, (7) multi-currency accounts (hold for bookkeeper review), (8) QBO sandbox vs. production environment switching for testing
- Mobile app photo upload degrades gracefully on connections as slow as 2G: photo is queued locally and syncs when connection quality improves; the user receives confirmation that photo is captured even before upload completes

---

*PRD completed: 2026-11-30*
*Author: Root (automated)*
*Input documents: gc-job-costing.md (shortlisted idea), market-gc-job-costing-research-2026-11-29.md (market research), brief-gc-job-costing.md (product brief)*
*Next step: Architecture — BuildTrace technical architecture decisions*
