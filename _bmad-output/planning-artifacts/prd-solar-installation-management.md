---
stepsCompleted: ["step-01-init.md", "step-02-discovery.md", "step-02b-vision.md", "step-02c-executive-summary.md", "step-03-success.md", "step-04-journeys.md", "step-05-domain.md", "step-06-innovation.md", "step-07-project-type.md", "step-08-scoping.md", "step-09-functional.md", "step-10-nonfunctional.md", "step-11-polish.md", "step-12-complete.md"]
inputDocuments:
  - ideas/shortlisted/solar-installation-company-management.md
  - _bmad-output/planning-artifacts/market-research-solar-installation-management.md
  - _bmad-output/planning-artifacts/product-brief-solar-installation-management.md
workflowType: prd
project_name: solar-installation-management
user_name: Root
date: 2026-12-26
classification:
  projectType: saas_b2b
  domain: field_service_construction
  complexity: medium
  projectContext: greenfield
documentCounts:
  briefCount: 1
  researchCount: 1
  brainstormingCount: 0
  projectDocsCount: 0
---

# Product Requirements Document — SolarDesk

**Author:** Root
**Date:** 2026-12-26

---

## Executive Summary

SolarDesk is a post-contract solar installation management platform targeting small residential solar shops with 1–10 crew. It addresses the critical gap every competing tool ignores: the 100+ days between contract signing and Permission to Operate (PTO).

Small installers currently run a 4-tool stack — Aurora Solar (design), Google Sheets (tracking), QuickBooks (invoicing), and phone/text (crew scheduling). This fragmentation costs 3–4 hours per installation in coordination overhead. No affordable solar-specific tool covers the post-contract phase end-to-end.

SolarDesk covers the complete contract-to-PTO lifecycle: permit preparation with AHJ-specific checklists, crew scheduling triggered at permit approval, mobile photo documentation, utility interconnection tracking, and final invoice generation. Market entry is via AppSumo LTD ($99 Starter, $199 Pro), targeting the 8,000+ small residential installers who cannot justify Aurora's $159/user/month or Scoop Solar's $2,000+ setup fees.

The 2026 residential solar market contraction (down 18–21%) creates a tailwind: surviving shops need operational efficiency gains. SolarDesk's ROI story — recover 3–4 hours per install at $50/hr = $150–$200 saved per job — pays back the $99 LTD in one installation.

### What Makes This Special

**Positioning:** "Aurora handles design. SolarDesk handles everything after."

Three differentiators no affordable competitor replicates:

1. **Solar-specific AHJ database** — Pre-loaded permit checklists for 50+ US counties covering document requirements, submission portals, turnaround times, and common rejection reasons. No affordable competitor has this. The database compounds as a data moat through community contributions.

2. **Utility interconnection tracker** — The only affordable tool tracking interconnection application status, deficiency notices, and expected approval dates. Grid operators report 90%+ of 2026 interconnection applications contain errors — a problem structured tracking directly reduces. This feature directly unblocks final invoicing and cash flow.

3. **Complementary positioning with Aurora/OpenSolar** — Buyers keep their design tool and add the post-contract layer. This is an addition story, not a displacement story, which dramatically lowers switching cost and broadens the addressable buyer pool.

## Project Classification

- **Project Type:** SaaS B2B — mobile + web field service management, solar vertical
- **Domain:** Field service / specialty trades (solar installation)
- **Complexity:** Medium — county-level regulatory variation (AHJ database), multi-stage workflow (9 job stages), offline mobile requirements, multi-role access (owner, PM, crew)
- **Context:** Greenfield new product

---

## Success Criteria

### User Success

Users are successful when coordination overhead per installation drops below 2 hours (from the current 3–4 hour baseline). Specific user success signals:

| Metric | Target | Measurement |
|--------|--------|-------------|
| Jobs created within first week of signup | ≥ 1 job per new account | In-app event |
| Pipeline view opened ≥ 5 days/week | ≥ 45% of active accounts | Session tracking |
| AHJ checklist viewed before permit submission | ≥ 60% of jobs | Feature funnel |
| Crew calendar used after permit approval | ≥ 70% of jobs | Feature funnel |
| Mobile photo upload per install job | ≥ 1 upload per job | Mobile event |
| Onboarding: first job created | ≥ 80% of signups within 7 days | Activation funnel |
| Time-to-first-job-created | < 30 minutes median | Onboarding analytics |

**User satisfaction:**

| Metric | Target |
|--------|--------|
| NPS (day 30 survey) | ≥ 50 |
| 30-day retention (LTD buyers still active) | ≥ 65% |
| Support tickets per active account/month | < 0.5 |

### Business Success

| Phase | Metric | Target | Timeframe |
|-------|--------|--------|-----------|
| Launch | LTD sales (AppSumo) | 400–1,000 | 60-day window |
| Launch | LTD revenue | $40K–$100K | Month 1–2 |
| Growth | MRR | $15,000 | Month 6 |
| Growth | MRR | $40,000 | Month 12 |
| Growth | Churn (MRR plans) | < 4%/month | Ongoing |
| Growth | G2/Capterra reviews | ≥ 25 | Month 6 |
| Acquisition | CAC (organic channels) | < $30 | Ongoing |

### Technical Success

- Aurora/OpenSolar CSV import success rate ≥ 90% (no manual correction required)
- Mobile photo sync completes within 60 seconds of connectivity restoration after offline session
- System uptime ≥ 99.5% during US business hours (8 AM–8 PM ET)
- Permit rejection rate among SolarDesk users 50% lower than industry baseline (self-reported survey at 6 months)

### Measurable Outcomes

The MVP is validated and ready to scale when it simultaneously meets:
1. 300+ accounts with ≥ 1 active job in the past 30 days (90 days post-launch)
2. ≥ 60% of active accounts have used the AHJ checklist feature at least once
3. 30-day LTD buyer retention ≥ 60%
4. NPS ≥ 40 from first 100 active accounts (day 30 survey)
5. $30,000 in LTD launch revenue
6. ≥ 10 unprompted user testimonials referencing permit tracking or interconnection tracking as the primary value driver

---

## Product Scope

### MVP — Minimum Viable Product

**MVP philosophy:** Problem-solving MVP. The minimum that makes a small solar installer say "this replaces my spreadsheet and three phone calls a day."

**Core user journeys supported:**
- Owner imports existing jobs → tracks them through the contract-to-PTO pipeline → assigns crew after permit approval → crew documents install on mobile → owner generates final invoice
- PM monitors 20+ concurrent jobs → receives alerts on stalled jobs and interconnection deficiency notices → updates status from web or mobile

**Must-Have Capabilities (Phase 1):**

| Capability | Justification |
|------------|---------------|
| Contract-to-PTO visual job pipeline (9 stages) | Core product — without this, there's no product |
| AHJ permit checklist database (top 50 US markets) | Primary pain differentiator; enables permit rejection reduction |
| Crew scheduling calendar | Directly replaces phone/text scheduling after permit approval |
| Utility interconnection tracker | Only affordable tool with this — highest-value cash flow feature |
| Mobile install photo checklist (offline-capable) | Crew use case; required for install documentation compliance |
| Aurora/OpenSolar import | Removes switching friction for primary buyer profile |
| Final invoice generation (PDF + QB CSV export) | Closes the contract-to-cash loop; required for full workflow |
| Stuck-job alerts and deficiency notice notifications | Surface problems before they become delays |
| Owner + crew member roles (simple RBAC) | Multi-user access required from day 1 |

### Post-MVP Features (Phase 2 — Growth)

- AHJ database expansion to 150+ US jurisdictions ($19/mo subscription add-on)
- Automated stuck-job next-action suggestions (AI-based, requires usage data)
- Customer-facing job status portal (homeowner visibility into job stages)
- Full QuickBooks two-way sync (replace CSV export)
- Team permissions with fine-grained role-based access control
- Automated customer SMS/email status update notifications (TCPA-compliant)

### Vision Features (Phase 3 — Expansion)

- Material ordering integration: equipment lists from Aurora design file → direct supplier ordering
- AHJ portal integrations: direct permit submission for top 20 markets
- Utility interconnection API partnerships (top 10 US utilities)
- Installer marketplace: connect shops with certified subcontractors for overflow capacity
- AHJ checklist API licensed to other solar software vendors
- Expansion into roofing, HVAC, and other permit-heavy trades

### Explicitly Out of Scope for MVP

| Feature | Rationale |
|---------|-----------|
| Customer-facing status portal | Owners manage customer comms by phone today — not an adoption blocker |
| Payment processing / QuickBooks sync | CSV export covers the need; full sync adds 4–6 weeks of complexity |
| Native SLD/permit package generation | Aurora/OpenSolar handle design — out of scope by design |
| AI-powered AHJ checklist suggestions | V2 feature once database has sufficient coverage and usage data |
| Utility interconnection API integrations | Manual tracking covers MVP; utility agreements take 6–12 months |
| Multi-company / franchise management | Enterprise feature — out of scope for 1–10 crew target |
| Automated customer SMS/email | TCPA compliance complexity; deferred to Phase 2 |
| White-label customer portal | Post-AppSumo Team plan feature |

---

## User Journeys

### Journey 1: Marcus — Owner-Operator, Success Path

**Persona:** Marcus runs a 2-crew residential solar shop in the Southeast. Revenue $600K/year, ~10 jobs/month. Current stack: Aurora Solar + Google Sheets + QuickBooks + phone. Spends 2–3 hours/day chasing permit status, manually updating spreadsheets, and texting crew.

**Opening Scene:** Marcus posts in r/SolarInstaller: "What are you guys using to track jobs after contract signing? Aurora is useless for this." A reply links to SolarDesk's AppSumo page. $99 LTD, 60-day refund. He buys immediately — low financial risk.

**Rising Action:** Day 1, Marcus imports his three open jobs from Aurora's CSV export. Field mapping is automatic: customer name, address, system size, contract date. He adds permit submission dates from his spreadsheet. 25 minutes. All three jobs now live in the pipeline view.

Day 3: The AHJ checklist for Job #2's county shows a document he hadn't included in his permit package. He catches it before submitting — avoiding a 2-week rejection cycle he's experienced before.

Weeks 2–8: Marcus checks the pipeline view each morning in 60 seconds. Permit for Job #3 is approved — he drags its crew card to Tuesday on the scheduling calendar. His crew member opens the mobile app on Tuesday, sees the job details and photo checklist requirements, uploads before and during-install photos from the roof. Marcus marks the install complete and logs the interconnection application submission, setting the expected review date at 18 business days.

**Climax:** Six weeks post-install, the interconnection tracker surfaces a deficiency notice on Job #3 that would have sat in his email for a week. He responds same-day. The job proceeds to PTO without stalling.

**Resolution:** Marcus's average coordination time per job drops from 3+ hours to under 90 minutes. He gets ahead of permit issues before they become delays. He sends a screenshot of his pipeline view to a Facebook group for solar contractors: "This literally changed how I run my business."

**Journey Requirements Revealed:** Job pipeline CRUD, Aurora CSV import, AHJ checklist per-job, crew calendar drag-drop, crew mobile view, mobile photo upload, interconnection log + deficiency alert, PTO stage completion.

---

### Journey 2: Marcus — Error Recovery / Offline Edge Case

**Scenario:** Marcus's crew is on a rooftop in a rural area with no cell signal during a critical install documentation window. The job requires complete photo documentation before the utility inspector arrives.

**Opening Scene:** Crew member Tyler opens the SolarDesk mobile app on-site. No signal bars. The app shows "Offline Mode — changes will sync when connected."

**Rising Action:** Tyler works through the mobile photo checklist offline: before-install rooftop condition, panel racking installation, each panel serial number, completed array, disconnect box, and inverter install. All 14 required photos captured and checked off. Tyler marks the "Install Complete" milestone. The app confirms: "Saved locally — will sync automatically."

**Resolution:** Driving back toward town, the app detects connectivity and syncs all 14 photos and the milestone update in 45 seconds. Marcus sees the pipeline update on his dashboard: Job #5 moves to "Final Inspection" stage with all required photos confirmed.

**Journey Requirements Revealed:** Offline photo capture and checklist completion, background sync on reconnection, local storage with conflict resolution, offline milestone marking.

---

### Journey 3: Priya — Office Manager, Multi-Job Oversight

**Persona:** Priya is the office manager at a 6-crew shop with 25 jobs/month. She manages 20–30 open jobs simultaneously. Permit status is split across email threads, a whiteboard, and Trello. Utility interconnection status requires calling the utility every 2 weeks. Customer follow-up calls consume 2+ hours/day.

**Opening Scene:** The owner discovers SolarDesk on AppSumo and buys the $199 LTD Pro plan. Priya gets login access and starts migrating.

**Rising Action:** Priya imports 23 open jobs from their Trello + Google Sheets hybrid. Some require manual entry (fields Trello doesn't track). Migration takes 90 minutes. All 23 jobs now appear in the pipeline view with their last-known stage.

Week 2: The interconnection tracker flags a utility deficiency notice on Job #17. The notice had been sent to Priya's email but was buried. SolarDesk's alert surfaces it on her dashboard. She responds same-day. Job #17 proceeds without a 10-day stall.

**Climax:** The owner stops calling Priya four times a day asking for status updates. He opens the pipeline view himself. Priya becomes the internal champion: "He can see exactly where every job is without calling me. That alone saved us."

**Resolution:** Priya's customer follow-up calls drop from 2 hours/day to 45 minutes. Jobs stalling in interconnection queues are caught days earlier. The shop's average contract-to-PTO cycle drops by 11 days over 3 months.

**Journey Requirements Revealed:** Multi-job pipeline overview, "Jobs Needing Attention" sorted dashboard, interconnection deficiency notification, in-app alert system, bulk job import, concurrent job management for 20+ jobs.

---

### Journey 4: Tyler — Crew Member, Mobile-First

**Persona:** Tyler is a solar install technician on Marcus's 2-crew team. He uses the mobile app exclusively on-site: viewing his schedule, checking the AHJ-required photo checklist, uploading photos, and marking milestones.

**Opening Scene:** Monday morning. Tyler opens SolarDesk mobile. His "My Jobs This Week" view shows two jobs: Tuesday in Forsyth County, Thursday in Cherokee County. Each shows the address, system size, and install type.

**Rising Action:** Tuesday on the job site, Tyler taps Job #4 and opens the AHJ photo checklist. It lists 12 required photos plus the specific panel documentation requirement for Forsyth County. He works through the list top to bottom: pre-install rooftop, trenching, racking, panels 1 through 8, inverter, disconnect, completed system. Each photo is tapped to upload immediately.

**Resolution:** Tyler marks "Install Complete" at 3:47 PM. The job automatically advances to "Final Inspection" in Marcus's pipeline view. No text messages, no call. Marcus sees it happen in real time.

**Journey Requirements Revealed:** Crew mobile schedule view (this week), job details from mobile, AHJ checklist from mobile, photo capture per checklist item, milestone marking from mobile, real-time pipeline update on milestone completion.

---

### Journey 5: Account Owner — Initial Setup and Team Onboarding

**Scenario:** A new $199 LTD Pro buyer sets up their account and invites their team.

**Opening Scene:** Account owner receives AppSumo redemption email, creates account, lands on onboarding screen: "Add your first job or invite your team."

**Rising Action:** Owner adds two crew members by email. Each receives an invite with login instructions and the crew mobile app download link. Owner sets the account company name and default timezone. The onboarding checklist shows 3/5 steps complete: "Add your first job" and "Import from Aurora" remain.

Owner imports 2 open jobs from Aurora CSV. Import completes in 2 minutes with field mapping confirmation screen. Two jobs appear in the pipeline at "Contract Signed" stage. Owner drags Job #1 to "Permit Prep" stage and loads the AHJ checklist for the customer's county.

**Resolution:** Setup complete in under 30 minutes. All three user accounts active. Crew can see their assigned jobs. Owner has visibility into both open jobs with permit checklist guidance loaded.

**Journey Requirements Revealed:** Account creation and configuration, team member invitation, role assignment (owner vs. crew), Aurora import wizard, pipeline initialization from import, AHJ checklist selection on job creation.

---

### Journey Requirements Summary

| Capability | Journeys That Require It |
|------------|--------------------------|
| Job pipeline with 9 solar stages | 1, 2, 3, 4, 5 (all journeys) |
| "Jobs Needing Attention" dashboard | 3 (Priya — multi-job overview) |
| AHJ permit checklist per job | 1, 4 (Marcus, Tyler) |
| Crew scheduling calendar | 1 (Marcus assigns crew post-permit) |
| Crew mobile "My Jobs" view | 4 (Tyler) |
| Offline photo capture + sync | 2 (error recovery), 4 (Tyler) |
| Interconnection deficiency notification | 1 (Marcus catches deficiency), 3 (Priya) |
| Aurora/OpenSolar CSV import | 1, 3, 5 (all onboarding journeys) |
| Multi-job concurrent management | 3 (Priya — 20+ jobs) |
| Team invitation and role assignment | 5 (account setup) |
| Milestone marking from mobile | 4 (Tyler) |
| Final invoice generation | 1 (Marcus closes the loop) |

---

## Domain-Specific Requirements

Solar installation is a medium-complexity domain with county-level regulatory variation and standardized documentation requirements that directly shape product behavior.

### Regulatory & Compliance Considerations

**Authority Having Jurisdiction (AHJ) Variance:**
- Permit requirements vary at the county/municipality level across all 50 US states. Requirements include specific documents, submission portal URLs, turnaround time estimates, and common rejection reasons.
- SolarDesk's AHJ database must track these requirements without claiming to be a legal authority — data is a convenience reference, not a compliance guarantee. Database entries must include last-updated timestamps and community contribution provenance.
- Disclaimer language required: "Checklist reflects community-contributed data. Verify current requirements with your local AHJ before submission."

**IEC 62446 / NEC Commissioning Documentation:**
- Residential solar installations follow NEC Article 690 and IEC 62446 for commissioning documentation. The photo checklist should offer an optional IEC 62446 overlay, but is not required to enforce it.
- No legal liability for documentation completeness — SolarDesk is a workflow tool, not a licensed engineering system.

**Utility Interconnection:**
- Interconnection rules vary by state utility commission (FERC jurisdiction for most states, state PUCs for some). SolarDesk tracks application status manually — it does not interpret tariff rules or guarantee approval eligibility.
- Application templates for top 10 utilities are convenience documents only. Users are responsible for verifying current utility forms.

### Technical Constraints

**Multi-tenant data isolation:**
- Each installer account's jobs, checklists, crew data, and photos must be fully isolated. No cross-account data visibility under any circumstances.
- Shared data (AHJ checklist database, utility templates) is read-only for user accounts and managed by platform administrators.

**Mobile offline requirements:**
- Crew members operate in construction environments with unreliable cellular coverage. Photo capture and checklist completion must work fully offline with local device storage.
- Sync strategy: last-write-wins per job milestone; photo uploads are append-only (no conflicts possible).

**Photo storage:**
- Residential solar installs generate 10–20 photos per job. At $199 Pro with unlimited jobs, storage scaling is a cost consideration. Photos compressed on device before upload (max 2MB per photo at 1080p equivalent).

### Integration Requirements

**Aurora Solar CSV export:** Aurora's project export format includes customer name, address, system size (kW), contract date, and design file reference. Import must map these fields reliably without requiring manual correction.

**OpenSolar:** No public API (API access is now paid). Manual entry wizard is the integration approach for MVP. Field mapping mirrors Aurora fields where possible for consistency.

**QuickBooks:** QuickBooks CSV export format (IIF or standard CSV) accepted by QuickBooks Desktop and Online must be the invoice export target. Full sync deferred to Phase 2.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**Primary innovation: AHJ permit checklist as a data moat.**

No existing affordable solar PM tool has built a structured, county-level AHJ database. The innovation is not technical novelty — it's data aggregation in a fragmented regulatory environment that competitors have avoided due to maintenance complexity.

The community contribution model (users submit updates, admins verify and publish) creates compounding value: the database improves with scale, creating a retention moat that grows with the user base. This mirrors the Waze model for road data: users generate data as a side effect of using the product, and the aggregated dataset becomes the product's core competitive advantage.

**Secondary innovation: Utility interconnection tracking in the affordable tier.**

No B2B solar tool under $500/month provides structured interconnection application status tracking. The 90%+ deficiency rate on 2026 interconnection applications represents a problem every small installer faces. SolarDesk's interconnection tracker is the first affordable tool to surface this visibility gap.

### Market Context

The 2026 residential solar contraction (18–21% volume decline) has paradoxically increased the value of operational efficiency tools — surviving shops are running leaner with fewer jobs, making each job's admin overhead more impactful. XBuild ($19M Series A) is expanding into post-contract PM for roofing/solar, but their AI-first approach and enterprise sales motion means they will not be affordable for the 1–5 crew segment within 12–18 months.

### Validation Approach

AHJ database value is validated when:
- ≥ 60% of active accounts access the AHJ checklist before permit submission (success metric)
- Self-reported permit rejection rate drops vs. user baseline in 6-month survey

Interconnection tracker value is validated when:
- Deficiency notice alerts are acted upon within 24 hours in ≥ 75% of flagged cases
- Users cite interconnection tracking in ≥ 10 unprompted testimonials (launch success gate)

### Risk Mitigation

**AHJ database maintenance burden:** Mitigated by community contribution from day 1 (users self-report outdated checklists) and $19/month database subscription in Phase 2 that funds a dedicated AHJ data curator.

**XBuild competitive move:** First-mover advantage in LTD channel; AHJ database is 12–18 months of data work to replicate. Brand establishment before XBuild reaches this price point is the primary moat.

---

## SaaS B2B Specific Requirements

### Project-Type Overview

SolarDesk is a vertical SaaS B2B product targeting small business owner-operators (1–10 crew solar installers). Key platform characteristics:

- **Multi-tenant:** Each installer account is a separate tenant with fully isolated data
- **Dual interface:** Web application for owners/PMs (desktop-first, feature-rich); mobile application for crew members (task-focused, offline-capable)
- **User roles:** 2 roles in MVP (owner/PM and crew); expanded RBAC in Phase 2
- **Account model:** Account = installer company; multiple users per account; billing at account level
- **Data model:** Hierarchical — Account → Jobs → Stages → Checklists/Photos/Notes

### Technical Architecture Considerations

**Authentication:** Email/password with account-level JWT session management. Future: SSO via Google Workspace (crew members often use Google accounts for email). MFA optional in MVP, enforced for accounts with ≥ 5 users in Phase 2.

**Multi-tenancy:** Row-level tenant isolation in a shared database. All queries scoped by `account_id`. No cross-tenant data access under any design path.

**Mobile architecture:** React Native (iOS + Android single codebase) with SQLite local storage for offline capability. Photo assets stored in device-local storage during offline sessions; uploaded to cloud object storage (S3/equivalent) on sync. Web application: React SPA with REST API backend.

**File storage:** Job photos stored in cloud object storage (S3-compatible) with tenant-prefixed keys. URLs are pre-signed for access control — no public URLs. Photo retention: indefinitely for active accounts, 90-day grace period after account cancellation.

**API design:** RESTful JSON API serving both the web and mobile clients. API versioning from day 1 (v1 prefix). Rate limiting: 100 requests/minute per account for standard operations; 10 requests/minute for file upload endpoints.

### Subscription & Billing Model

| Tier | Price | Crew Limit | Active Jobs |
|------|-------|------------|-------------|
| LTD Starter | $99 one-time | 1–3 crew | 25 active jobs |
| LTD Pro | $199 one-time | 3–8 crew | Unlimited |
| Monthly | $79/month | Up to 5 crew | Unlimited |
| Team | $149/month | Up to 15 crew | Unlimited + API access |

LTD accounts receive perpetual access to features available at time of purchase. Monthly plans receive feature updates as they ship. Upgrade from LTD to monthly available (credit toward first 3 months).

Billing infrastructure: Stripe for monthly subscriptions. AppSumo redemption codes for LTD (Paddle or AppSumo's native code redemption).

### Tenant Onboarding

New account onboarding checklist (shown in-app, gamified with completion percentage):
1. Add company name and timezone
2. Invite first crew member (or skip for solo accounts)
3. Import first job (Aurora CSV or manual entry)
4. Load AHJ checklist for first job
5. Add crew assignment to first job

Accounts completing ≥ 4/5 steps have significantly higher 30-day retention — onboarding completion is a leading retention indicator.

### Implementation Considerations

**Offline sync conflict resolution:** Jobs can only be advanced by one user at a time (stage transitions are sequential). Photos are append-only. The only potential conflict is a milestone being marked complete offline while another user updates the same job online. Resolution: last-write-wins for stage transitions; both versions are recorded in the job history log.

**AHJ database shared layer:** The AHJ checklist database is a shared read-only resource across all tenants. Per-job AHJ checklist instances are copies (not references) so users can customize them without affecting the shared source.

**Photo storage cost controls:** Compress photos on-device before upload (max 2MB per photo at 1080p equivalent). Soft storage limit per account: 10GB (Starter), unlimited (Pro/Monthly). Alert at 80% of limit.

---

## Functional Requirements

### Job Pipeline Management

- **FR1:** Owner/PM can create a new job with customer name, address, system size (kW), contract date, and assigned crew.
- **FR2:** Owner/PM can view all active jobs in a visual pipeline board organized by 9 solar-specific stages: Contract Signed → Permit Prep → Permit Submitted → Permit Approved → Crew Scheduled → Install Day → Final Inspection → Interconnection Submitted → PTO Received.
- **FR3:** Owner/PM can manually advance a job from one pipeline stage to the next, recording a timestamp for each transition.
- **FR4:** Owner/PM can move a job back to a previous stage when rework is required (e.g., permit rejection).
- **FR5:** System identifies and surfaces jobs that have not advanced in a configurable number of days (default: 7 days) in a "Jobs Needing Attention" dashboard view, sorted by days since last update.
- **FR6:** Owner/PM can add timestamped, plain-text notes to any job at any pipeline stage.
- **FR7:** Owner/PM can search active jobs by customer name or address and filter the pipeline view by stage or crew member.
- **FR8:** Owner/PM can view the complete history of stage transitions, notes, and timestamps for any job in a job activity log.
- **FR9:** Owner/PM can mark a job as closed/archived (PTO received) and access archived jobs in a separate view.

### AHJ Permit Checklist Management

- **FR10:** Owner/PM can search the AHJ database by state and county/city to retrieve a permit checklist for a specific jurisdiction.
- **FR11:** Owner/PM can load an AHJ checklist onto a specific job, creating a per-job checklist instance with all required items, submission portal link, typical turnaround time, and common rejection reasons.
- **FR12:** Owner/PM can mark individual checklist items as complete or pending within a job's loaded checklist.
- **FR13:** System highlights incomplete AHJ checklist items when a job is advanced to "Permit Submitted" stage, requiring explicit confirmation that the checklist review was completed.
- **FR14:** Owner/PM can override or add custom checklist items to a job's loaded checklist without affecting the shared AHJ database source.
- **FR15:** Any authenticated user can submit a new or updated AHJ checklist entry via a community contribution form; submitted entries are queued for admin review.
- **FR16:** Owner/PM can view whether the loaded AHJ checklist was last updated within the past 90 days (staleness indicator).

### Crew Scheduling

- **FR17:** Owner/PM can assign one or more crew members to a job on a specific date via a drag-drop calendar interface.
- **FR18:** Owner/PM can view all crew assignments across all active jobs in a weekly calendar view, with job address and system size visible on each assignment card.
- **FR19:** Owner/PM can block a crew member's availability for specific dates (e.g., time off, equipment unavailable).
- **FR20:** Crew member can view their assigned jobs for the current and upcoming week in their mobile app, including job address, system size, install type, and driving directions link.
- **FR21:** System automatically advances a job to "Crew Scheduled" stage when a crew assignment is added after the "Permit Approved" stage.

### Utility Interconnection Tracking

- **FR22:** Owner/PM can log a utility interconnection application for a job, recording utility name, reference number, submission date, and expected review date.
- **FR23:** Owner/PM can update the interconnection status to one of four states: Submitted, Under Review, Deficiency Notice, Approved.
- **FR24:** When interconnection status is set to "Deficiency Notice," the system immediately creates an alert visible on the owner/PM's dashboard and sends an in-app notification.
- **FR25:** Owner/PM can record a deficiency notice response date and updated expected approval date when resolving a deficiency.
- **FR26:** Owner/PM can access pre-built interconnection application form templates for the top 10 US utilities, available for download as fillable PDFs.
- **FR27:** System automatically advances a job to "PTO Received" stage when the owner/PM sets interconnection status to "Approved" and confirms PTO.

### Mobile Install Documentation

- **FR28:** Crew member can capture photos from their mobile device's camera or photo library and upload them to a job, organized by phase: Pre-Install, In Progress, Post-Install, and Inspection Ready.
- **FR29:** Crew member can capture photos and complete checklist items while offline, with all data stored locally on the device.
- **FR30:** System automatically uploads locally-stored offline photos and checklist updates when the device regains internet connectivity, completing sync within 60 seconds.
- **FR31:** Crew member can mark individual photo checklist items as complete, with the item visually indicating the photo has been captured and attached.
- **FR32:** Crew member can mark a job milestone (e.g., "Install Complete") as complete from the mobile app, triggering a pipeline stage update visible to the owner/PM in real time.
- **FR33:** Owner/PM can review all photos submitted by crew for a job, organized by phase, from the web interface.

### Data Import & Integration

- **FR34:** Owner/PM can import jobs from an Aurora Solar CSV export with automatic field mapping for customer name, address, system size (kW), and contract date, with a preview and confirmation step before import.
- **FR35:** Owner/PM can create a new job using a guided manual entry wizard that includes the same fields as the Aurora import (compatible with OpenSolar export formats).
- **FR36:** Owner/PM can generate a final invoice PDF auto-populated from a completed job's data: customer name, address, system size, install date, permit fees paid, and subtotals.
- **FR37:** Owner/PM can export a completed job's billing data as a QuickBooks-compatible CSV for accounting hand-off.

### User & Account Management

- **FR38:** Account owner can invite team members by email and assign them an owner/PM role or a crew member role.
- **FR39:** Account owner can view the full roster of team members, their roles, and their active job assignments.
- **FR40:** Account owner can deactivate a team member's account, reassigning their active jobs to another team member.
- **FR41:** Crew member can log in with their own credentials and access only their assigned jobs, their own mobile schedule, and the AHJ checklists for their assigned jobs.
- **FR42:** Account owner can configure the company name, timezone, and notification preferences for the account.

### Notifications & Alerts

- **FR43:** Owner/PM receives an in-app notification when a job has not advanced in the configured stuck-job threshold (default: 7 days).
- **FR44:** Owner/PM receives an in-app notification when a utility interconnection deficiency notice is flagged on any job.
- **FR45:** Crew member receives an in-app mobile notification when a new job is assigned to them in the scheduling calendar.
- **FR46:** Owner/PM can configure the stuck-job alert threshold globally (applies to all jobs) or override it per job.

### Dashboard & Reporting

- **FR47:** Owner/PM can view a summary dashboard showing count of active jobs by pipeline stage and count of jobs flagged as needing attention.
- **FR48:** Owner/PM can view the average days per stage across completed jobs to identify workflow bottlenecks.
- **FR49:** Owner/PM can export a job list report (all active and completed jobs with key dates: contract date, permit submitted, permit approved, install date, PTO date) to CSV.

---

## Non-Functional Requirements

### Performance

- Pipeline dashboard loads all active jobs (up to 200 concurrent jobs per account) in under 2 seconds at the 95th percentile under normal load.
- Job detail page (including activity log and checklist) loads in under 1.5 seconds at the 95th percentile.
- Mobile photo upload completes within 30 seconds per photo (at 2MB max size) on a 4G LTE connection.
- Offline sync on reconnection completes within 60 seconds for sessions involving up to 25 photos and 10 checklist updates.
- Aurora CSV import completes within 15 seconds for files containing up to 100 jobs.

### Security

- All data transmitted between client and server uses TLS 1.2 or higher.
- All job data, photos, and customer information encrypted at rest using AES-256.
- Pre-signed URLs for photo access expire within 1 hour; direct access to object storage is blocked.
- Authentication tokens expire after 7 days of inactivity; crew member sessions expire after 30 days on mobile with "remember me."
- All API endpoints enforce account-scoped authorization; requests cannot access data belonging to other accounts regardless of authentication state.
- Passwords stored using bcrypt with ≥ 12 rounds.
- Account owner can audit the last 90 days of login activity for all team members.

### Reliability

- System uptime ≥ 99.5% during US business hours (8 AM–8 PM ET Monday–Friday), measured monthly.
- Mobile app offline mode must function for ≥ 72 hours without connectivity before sync is required.
- Photo data written to local device storage is preserved through app restarts and device reboots until successfully synced.
- Job stage transitions are atomic — a stage change either fully completes with a recorded timestamp or does not occur.

### Scalability

- System supports up to 10,000 active accounts with no performance degradation vs. single-account benchmarks.
- Database queries are designed to support up to 100,000 total active jobs across all tenants.
- File storage architecture supports horizontal scaling without code changes (S3-compatible object storage with CDN).
- API designed for stateless horizontal scaling (no server-side session state).

### Mobile

- Mobile app supports iOS 15+ and Android 10+ (covering ≥ 95% of field service device inventory).
- Mobile app functions in offline mode for core crew workflows: viewing assigned jobs, completing photo checklists, capturing and storing photos, marking milestones.
- Mobile app UI designed for one-handed operation on 6-inch screens; all primary crew actions reachable within 2 taps.
- Photos captured from mobile are compressed to ≤ 2MB per image before upload without user intervention.

### Integration

- Aurora Solar CSV import handles all field variants present in Aurora's project export format as of 2026 Q1.
- QuickBooks CSV export produces valid IIF format compatible with QuickBooks Desktop 2024+ and QuickBooks Online.
- API (Team plan) uses REST with OpenAPI 3.0 specification published at `/api/v1/docs`.
- Webhook support (Team plan) for job stage changes and deficiency notice events, with ≥ 99% delivery rate and retry logic for failed deliveries.

---

*PRD completed: 2026-12-26*
*Next steps: Architecture design, epics and stories breakdown, sprint planning*
