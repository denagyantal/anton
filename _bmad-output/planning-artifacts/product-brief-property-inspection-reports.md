---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/property-inspection-reports-app.md
  - _bmad-output/planning-artifacts/market-research-property-inspection-reports.md
workflowType: product-brief
lastStep: 6
project_name: property-inspection-reports
user_name: Root
date: 2026-12-12
---

# Product Brief: Property Inspection Reports App (Mobile-First)

---

## Executive Summary

The Property Inspection Reports App is a mobile-first SaaS tool that collapses the entire property inspection workflow — from clipboard and camera to signed PDF report to dispatched maintenance work order — into a single 10-minute operation on a landlord's smartphone.

Independent landlords and small property management companies are trapped in a manual, fragmented inspection workflow: photos live in text threads, notes end up in Google Sheets, PDFs get assembled by hand in Word, and maintenance requests are created separately in a different system days later. The enterprise platforms that dominate the market (AppFolio, Yardi, Buildium) bolt inspection on as an afterthought to their accounting-first architecture. The only dedicated inspection tools (HappyCo, zInspector, SnapInspect) all start at $60–$79/month minimum — pricing out the 14.2 million self-managing independent landlords who represent the largest underserved cohort in US rental housing.

The market validation for this product is unusually direct: a solo builder confirmed $3.2K MRR with 100+ customers in 4 months with zero paid ads, mostly on annual plans. The window is open — incumbents are moving upmarket, not down.

**Product Positioning:** "Take a property inspection from clipboard and spreadsheet to photo-on-phone to PDF to work order in under 10 minutes. $19/month for independent landlords. No app download required for tenants."

**Primary Revenue Model:** Monthly/annual subscription ($19/mo for ≤25 units, $49/mo for ≤100 units) + Lifetime Deal launch ($59/$99).

**12-Month Target:** 500 customers, $10K MRR.

---

## Core Vision

### Problem Statement

Property managers and independent landlords are stuck doing inspections the same way they did in 2005: paper checklists, photos scattered across iMessage threads, PDFs assembled manually in Word or Google Docs, and maintenance requests created by hand in a separate system — sometimes days after the inspection itself.

The workflow failure has five distinct breakpoints:

1. **Capture** — Photos taken on a phone never get organized by room or item. Voice notes get lost. Paper notes get transcribed hours later.
2. **Reporting** — Landlords manually stitch photos into a Word doc or PDF template. This takes 30–90 minutes per inspection.
3. **Work order creation** — Flagged items from the inspection have to be manually re-entered into a maintenance system (or spreadsheet, or text message) as separate work orders.
4. **Tenant delivery** — Reports are emailed as PDF attachments. Tenants may or may not receive or sign them. No persistent link, no acknowledgment trail.
5. **Completion tracking** — Maintenance jobs dispatched from an inspection have no connection back to the original report. Completion proof (vendor photos) lives in a separate thread.

This is not an edge case. 80% of individually owned rental properties in the US are self-managed. 58% of Buildium customers still manually create maintenance requests after inspections — even inside a paid PM platform. The market is not unsophisticated; it is simply underserved.

### Problem Impact

**For the landlord:**
- An unstructured inspection creates no legal protection in a security deposit dispute. Without a time-stamped, photo-documented move-in report, the landlord has no standing.
- Manual assembly of inspection reports takes 30–90 minutes per property per inspection cycle. For a landlord with 10 units, that's 10+ hours annually just on inspection paperwork.
- Maintenance items discovered during inspections but never properly tracked lead to deferred repairs that escalate costs.

**At scale:**
- 17.7 million individual US landlords, 48.2 million units under management
- 23 million rental units managed by individuals with no professional PM support
- 61% of independent landlords now use some form of PM software — up from 34% in 2019 — meaning the market is actively adopting digital tools, but the inspection-specific segment has no affordable option

**Financial impact for the landlord:** A single contested security deposit — say, $1,500 for a 1BR unit — is recoverable only if the move-in condition was properly documented. At $19/month ($228/year), this tool pays for itself the first time it prevents a lost deposit dispute.

### Why Existing Solutions Fall Short

**Enterprise platforms (AppFolio, Buildium, Yardi):**
Built around accounting ledgers, not inspection workflows. Inspection is a secondary module bolted onto the main platform. AppFolio requires a $279+/month platform subscription before inspection is accessible. Buildium's inspection requires a $99 setup fee plus a $40–95/month add-on through HappyCo — on top of an existing Buildium subscription. These products are designed for professional PM companies with 100+ units, not for the landlord managing 3–10 properties personally.

**HappyCo:**
The best-known dedicated inspection tool — now starting at $74–89/month with a 500-unit minimum and $3,000–$15,000+/year total cost of ownership. HappyCo's shift from free to enterprise pricing created an identifiable "refugee" market of users who know what good inspection software looks like and are actively seeking an affordable replacement.

**zInspector:**
Most directly comparable standalone tool. Starts at $60/month for 100 units (Core tier). No voice input. No auto work order creation from inspection findings. Navigation quirks on iPad/Android. No tenant delivery without a separate tenant app.

**SnapInspect:**
$79–$400+/month. AI-powered work orders, enterprise integrations. Moving further upmarket, not toward independent landlords.

**RentCheck:**
Per-unit pricing ($0.75–$1.25/unit/month), free tier for ≤10 units. Uses a tenant-completion model where the tenant walks the property and self-reports — which works for routine walkthroughs but is not appropriate for move-in/move-out documentation where landlord-conducted inspection is required. No auto work order creation.

**The gap:** No solution at ≤$20/month offers all four workflow steps — mobile photo+voice capture → auto PDF report → auto work order → tenant delivery without app download — as a standalone product for independent landlords.

### Proposed Solution

A mobile-first property inspection app that replaces the entire inspection-to-work-order workflow with a single guided flow:

1. **Select property** — Property and unit pre-configured with address, photos, and custom inspection template.
2. **Walk the property** — Room-by-room checklist. Per item: take photo(s), record voice note (auto-transcribed), tag condition (Good / Fair / Poor / Damaged / N/A).
3. **Generate report** — One tap triggers a branded, structured PDF inspection report. Auto-formatted with all photos, voice notes, condition tags, and inspection metadata. Under 60 seconds.
4. **Create work orders** — Any item tagged Poor/Damaged is highlighted for one-tap work order creation. Work order auto-populated with inspection photo, description, property, unit, and priority level.
5. **Deliver to tenant** — Email or SMS a shareable link. Tenant views the full report on mobile without downloading an app. Tenant can digitally sign and acknowledge.
6. **Track to completion** — Vendor assigned to work order. Status updates (In Progress / Awaiting Parts / Complete). Vendor uploads completion photo directly in-app.

The entire flow from arrival at the property to sent tenant link: under 10 minutes for a typical 2BR unit.

**Technology stack:** React Native (iOS + Android, single codebase) or Flutter. Offline-first design — inspection data saved locally and synced when signal is restored. PDF generation server-side with background queue. Photos stored in AWS S3. No per-unit infrastructure cost.

### Key Differentiators

**1. Photo + voice → structured PDF without typing**
Every other sub-$60 tool requires the inspector to type notes after the fact. Voice-to-text transcription during the walk means zero typing required. The report is drafted by the time the inspection ends.

**2. Auto work order from inspection findings — one tap**
Only HappyCo (at $3,000+/year) and SnapInspect (at $79+/month) offer automated work order creation from inspection items. This is the most time-consuming manual step in the post-inspection workflow. Solving it at $19/month is a step-change improvement.

**3. Tenant delivery with no app download**
Most tools require tenants to install an app to receive or acknowledge inspection reports. A shareable link with digital acknowledgment eliminates tenant friction entirely. The landlord benefits from the acknowledgment trail even if the tenant never opens the link (timestamped delivery = legal evidence).

**4. Purpose-built for independent landlords, not PM companies**
Every other tool in this space is designed for property management companies and then made available to landlords as a secondary use case. This product's onboarding, pricing, feature hierarchy, and support materials are designed for the landlord who self-manages 1–25 units and doesn't want to learn enterprise software.

**5. Price point**
$19/month is 3–4× cheaper than the nearest dedicated inspection tool with comparable workflow coverage. $59 LTD eliminates subscription resistance entirely.

---

## Target Users

### Primary Users

**Persona 1 — Sam the Self-Managing Landlord**

Sam owns 4 rental units — two single-family houses and a duplex inherited from a parent. Sam works full-time as a software project manager and manages the properties personally on evenings and weekends. Sam's portfolio generates roughly $4,200/month in gross rent.

Sam's current inspection workflow: a Google Doc template printed out before each visit, photos taken on iPhone and stored in a labeled photo album, notes transcribed from paper into a Word document afterward, PDF exported and emailed to the tenant, maintenance issues texted to a trusted handyman. This process takes 2–3 hours per unit per year in paperwork time alone.

**Sam's specific problems:**
- Last year, a move-out tenant disputed $800 in damage to hardwood floors. Sam had photos but they were buried in an unlabeled camera roll with no timestamps that corresponded to the lease start date. The claim was unenforceable.
- Sam recently had a maintenance item (slow drain) go unaddressed for 6 weeks because it got lost between the inspection notes and the text thread with the handyman.
- Sam spent 90 minutes assembling the PDF for the last move-in inspection and is not confident the template captures everything required by state law.

**What success looks like for Sam:**
- Walk the property with just an iPhone. By the time I'm back in the car, the tenant has a link to their inspection report and I've created work orders for the two items that need attention. Total time: 20 minutes.
- If a tenant ever disputes damage, I open the app and show them the move-in photos with timestamps and their digital signature on the report.
- Never lose a security deposit dispute because of poor documentation again.

**Price tolerance:** $15–25/month is acceptable. Would strongly prefer a one-time payment ($59–79 LTD) if available.

---

**Persona 2 — Morgan the Growing PM Operator**

Morgan runs a small property management company managing 60 units across 8 property owners. Morgan has two part-time staff and recently moved from Buildium's Essential plan to Buildium's Growth plan after unit count crossed 50. The HappyCo inspection add-on ($99 setup + $40/month) felt expensive on top of Buildium's already-escalating fees, so Morgan's team still uses a paper + PDF process for inspections.

**Morgan's specific problems:**
- Inspection reports go out from each team member's personal email, with inconsistent PDF quality and no branded formatting.
- Work orders created from inspections get entered manually into Buildium by whichever team member gets around to it — often 3–5 days after the inspection.
- One property owner asked Morgan for a "summary of all maintenance requests opened from inspections this year." There's no easy way to pull that data.

**What success looks like for Morgan:**
- Every inspection produces a branded PDF, automatically. No manual formatting.
- Work orders created immediately from flagged items, not days later.
- Property owners can be given a view-only access link to inspection reports for their portfolio.
- Eventually: direct integration with Buildium so work orders sync automatically.

**Price tolerance:** $49/month for team access is reasonable. Would consider $99/month if Buildium integration is included.

---

**Persona 3 — Alex the HappyCo Refugee**

Alex manages 85 units for a mid-size residential PM company. The team built their entire inspection workflow around HappyCo when it was free — custom templates, 3 years of inspection history, tenant-facing delivery workflow. When HappyCo moved to $74+/month per 500-unit block minimum (and their portfolio doesn't hit 500 units), the cost became prohibitive.

Alex knows exactly what good inspection software looks like and is actively evaluating alternatives. Alex found zInspector frustrating (no voice input, cumbersome mobile nav) and is looking at SnapInspect but concerned about onboarding time and pricing.

**What success looks like for Alex:**
- Import or recreate the team's existing custom inspection templates quickly.
- Same-day deployment for 3 field staff — no lengthy onboarding.
- Match HappyCo's core workflow: photo capture, structured report, work order creation, tenant link.
- Price under $50/month.

**Price tolerance:** $49/month for team (up to 100 units). Highly motivated to switch — switching cost is low because they're already off HappyCo.

### Secondary Users

**Tenants (Recipients, Not Operators)**

Tenants receive a shareable link to their inspection report via email or SMS. They do not download an app. Their interaction is:
- View the full inspection report on mobile (photos, condition tags, notes)
- Optionally add their own comments or flag disagreements
- Digitally sign to acknowledge receipt

Tenant experience requirements: load in under 3 seconds on a 4G connection, work on any browser without login, present a clean/professional layout the landlord would want a tenant to see.

**Maintenance Vendors**

Vendors assigned to work orders created from inspections. Their interaction is:
- Receive a notification with work order details (description, photo, property address, priority)
- Update status (Accepted / In Progress / Complete)
- Upload completion photo

Vendor interaction is minimal by design — the landlord dispatches, the vendor closes. No vendor app required; SMS/email-based notification with a link to a simple status update page is sufficient for MVP.

### User Journey

**Sam's First Inspection Journey:**

**Discovery:**
Sam reads a Reddit thread in r/Landlord titled "What app do you use for move-in inspections?" — sees the product mentioned with a comment from another landlord describing a 10-minute inspection process and no security deposit disputes in 18 months. Visits the website, reads the "How it works" page with a 3-minute video demo. Starts a free trial without entering a credit card.

**Onboarding (Day 1):**
Adds first property (address, unit count). App prompts to pick an inspection template from a library (Move-In Standard, Move-Out Standard, Routine 90-Day). Sam customizes 3 items in the standard template to match state-specific disclosure requirements. First property is ready in under 8 minutes.

**First Inspection (Day 3):**
Sam walks a 2BR unit before a new tenant moves in. Opens app → selects property → starts Move-In Inspection. Room-by-room checklist displays automatically. Sam taps through rooms, photographs anything worth documenting, records a voice note on the master bedroom window ("window lock stiff, needs repair"). Tags item as Poor, one-tap creates a work order. Completes 2BR unit in 11 minutes.

**Aha Moment:**
Sam taps "Generate Report" and sees a formatted PDF preview in 45 seconds. Photos organized by room. Voice note transcribed. Condition summary at top. Sam taps "Send to Tenant" — tenant gets a link via email within seconds. Sam texts the handyman with the work order link.

**Conversion (Day 14):**
Sam switches to annual plan ("pay for 10 months, get 12"). Adds a second property.

**Long-term Routine:**
Inspection reports live in the app for all properties. Before any tenant move-out, Sam pulls up the move-in report to compare conditions. Maintenance vendor gets status notifications from the app. Sam references completed work orders when preparing annual property expense records.

---

## Success Metrics

### User Success Metrics

**Core Outcome Metrics (measuring real value creation for users):**

| Metric | Definition | Target |
|--------|------------|--------|
| Time-to-first-inspection | Minutes from account creation to completed first inspection (including PDF generated) | ≤30 minutes |
| Inspection completion time | Average minutes to complete a standard 2BR inspection in-app | ≤15 minutes |
| Work order conversion rate | % of inspections with ≥1 flagged item that result in a work order created same day | ≥80% |
| Tenant link delivery rate | % of completed inspections where tenant link is sent within 24 hours | ≥85% |
| PDF generation reliability | % of inspection submissions that produce a successfully generated PDF within 60 seconds | ≥99.5% |
| Offline save reliability | % of inspections saved without data loss in low-signal conditions | ≥99.9% |

**Engagement Metrics (indicating the tool is embedded in workflow):**

| Metric | Definition | Target |
|--------|------------|--------|
| Monthly active rate | % of customers who complete ≥1 inspection in a given month | ≥60% |
| Annual plan adoption | % of active customers on annual plans (vs. monthly) | ≥50% |
| Properties per customer | Average number of active properties per paying customer | ≥2.5 at 6 months |
| Return inspection rate | % of properties with ≥2 inspections recorded (indicating routine use, not just move-in) | ≥40% at 12 months |

**Leading Indicators (early signals of retention):**

- Template customization within first week (customers who customize templates churn at half the rate)
- Second property added within 30 days (indicator of portfolio management use case)
- Work order created within first 3 inspections (indicates workflow adoption, not just report generation)

### Business Objectives

**Month 3:**
- 100 paying customers
- $1,900 MRR (avg $19/month across all tiers)
- AppSumo LTD launch initiated or completed
- ≥10 G2/Capterra reviews published
- Monthly churn ≤8% (early days with less template lock-in)

**Month 6:**
- 300 paying customers
- $6,000 MRR
- ≥50 G2/Capterra reviews
- AppSumo LTD revenue used to fund 1–2 additional feature investments
- Monthly churn ≤5%
- Annual plan adoption ≥40%

**Month 12:**
- 500 paying customers
- $10,000 MRR
- Buildium or AppFolio integration live (targeting mid-market PM companies)
- Google Page 1 for ≥2 target keywords ("rental inspection app", "property inspection report app")
- Monthly churn ≤4%
- Annual plan adoption ≥55%

**18-Month Ambition:**
- 800 customers, $22,000 MRR
- PM company channel established (25+ customers on $49–99/month tiers)
- SEO generating ≥30 organic trials/month

### Key Performance Indicators

**Revenue KPIs:**

| KPI | Month 3 | Month 6 | Month 12 |
|-----|---------|---------|---------|
| MRR | $1,900 | $6,000 | $10,000 |
| Paying customers | 100 | 300 | 500 |
| Average revenue per customer | $19 | $20 | $20 |
| Annual plan % | 30% | 40% | 55% |
| Monthly churn | ≤8% | ≤5% | ≤4% |

**Acquisition KPIs:**

| KPI | Month 3 | Month 6 | Month 12 |
|-----|---------|---------|---------|
| New trial starts/month | 50 | 100 | 150 |
| Trial-to-paid conversion | 20% | 25% | 30% |
| AppSumo LTD buyers (cumulative) | 300–600 | — | — |
| G2/Capterra review count | 10 | 50 | 150 |
| Google ranking "rental inspection app" | — | Top 20 | Page 1 |

**Product Quality KPIs:**

| KPI | Target |
|-----|--------|
| PDF generation success rate | ≥99.5% |
| App crash rate (mobile) | ≤0.1% per session |
| Offline sync reliability | ≥99.9% |
| Support ticket rate | ≤5% of MAU/month |
| NPS (at 90-day mark) | ≥50 |

**Channel KPIs:**

| Channel | Month 3 | Month 6 | Month 12 |
|---------|---------|---------|---------|
| Reddit/organic community | 50 customers | 100 customers | 150 customers |
| AppSumo LTD | 300–600 LTD buyers | — | — |
| SEO/organic search | 5 MRR customers | 20 | 50 |
| BiggerPockets/referral | 10 customers | 30 | 60 |

---

## MVP Scope

### Core Features

The MVP delivers the complete inspection-to-work-order-to-tenant workflow end-to-end. No feature in the MVP is optional — removing any one of the six steps breaks the workflow and eliminates the core value proposition.

**Feature 1: Property & Unit Setup**
- Add properties with address, unit count, and optional cover photo
- Create units within each property (Unit A, Unit 1A, 101, etc.)
- Select or customize inspection template per property (Move-In, Move-Out, Routine)
- Pre-built template library: 3 standard templates to start (Move-In Standard, Move-Out Standard, Routine Quarterly)
- Custom item addition: add/remove/reorder checklist items within any template

**Feature 2: Mobile Inspection Flow (iOS + Android)**
- Offline-first: all inspection data saved locally, synced when connection restored
- Room-by-room checklist navigation (rooms pulled from template, customizable)
- Per item: tap to open → photo capture (unlimited photos per item) → voice note (auto-transcribed) → condition tag (Good / Fair / Poor / Damaged / N/A) → optional typed note
- Progress bar showing inspection completion %
- Ability to pause and resume mid-inspection
- Inspection metadata: inspector name, date/time, weather, tenant present (Y/N)

**Feature 3: Auto PDF Report Generation**
- One-tap "Generate Report" triggers server-side PDF compilation
- PDF structure: cover page (property address, inspection date, inspector, tenant info), summary table (all items + condition tags), detailed pages per room (photos + notes per item), signature block
- Branded header/footer (business name, logo upload optional)
- PDF available for download and sharing within 60 seconds
- Reports stored in-app, accessible indefinitely

**Feature 4: One-Tap Work Order Creation**
- After inspection, all items tagged Poor/Damaged are highlighted in a "Create Work Orders" summary screen
- Per item: one tap creates a work order pre-populated with inspection photo, description (from voice note transcription), property/unit, and auto-assigned priority (Poor = Medium, Damaged = High)
- Work order fields: title, description, assigned vendor (from vendor address book), priority, due date
- Work order status tracking: Open → In Progress → Awaiting Parts → Complete
- Vendor notification: email/SMS with work order details and a link to update status
- Completion proof: vendor uploads photo when marking complete

**Feature 5: Tenant Delivery (No App Download)**
- Send inspection report via email or SMS as a shareable link (not PDF attachment)
- Link opens a mobile-optimized web view of the full inspection report
- Tenant can: view all photos/notes by room, add comments/disputes (optional), digitally sign/acknowledge
- Landlord gets notification when tenant opens link and when tenant signs
- Shareable link remains accessible indefinitely (not expiring)

**Feature 6: Inspection History & Dashboard**
- Dashboard: list of all properties, last inspection date per property, open work orders count per property
- Inspection history per property/unit: all past inspections with PDF links
- Work order list: all open/closed work orders with status and completion photos
- Basic filters: by property, by date range, by inspection type, by work order status

### Out of Scope for MVP

The following features are explicitly deferred to post-MVP to keep the initial build achievable in 4–6 weeks and focused on the core workflow:

**Move-in vs. Move-out Comparison Report**
Side-by-side visual comparison of same unit at two inspection dates, showing delta (item condition changes, new damage). This is the most compelling feature for security deposit disputes but requires at least two inspections of the same unit to exist, so it has zero value for first-time users. Deferred to Month 2–3 post-launch.

**Tenant-Facing App**
Tenants receive a link, not an app. Tenant app download is a known adoption killer. Deferred indefinitely unless data shows meaningful tenant demand for a persistent app experience.

**PM Platform Integrations (Buildium, AppFolio, Yardi)**
API integrations with PM platforms unlock the mid-market PM company segment but require partner relationships and substantial development effort. Deferred to Month 4–6 based on customer demand signals.

**Vendor Ratings & Reviews**
Vendor address book in MVP, but no peer-review system for vendors. Deferred to Month 3+.

**Scheduled Inspection Reminders**
Automated reminders ("Unit 2A is due for a routine inspection in 30 days"). Useful but not part of the core workflow. Deferred to Month 2.

**Multi-User / Team Access**
Multiple inspectors under one account with role-based permissions. The $49/month tier (targeting small PM companies) requires this feature, but MVP can launch with single-user access and add team features in Month 2. This caps initial TAM to independent landlords but allows faster initial launch.

**E-Signature Compliance Features**
Legal-grade e-signature integration (DocuSign, etc.) with audit trail and certificate. The MVP's tenant digital acknowledgment (web link + tap) is sufficient for most jurisdictions. Full e-signature compliance deferred to Month 3+.

**Jurisdiction-Specific Checklist Requirements**
State-by-state inspection disclosure requirements vary (California, New York, and Washington have specific statutory requirements). Pre-built jurisdiction templates for all 50 states deferred to Month 4+. MVP ships with 3 generic standard templates.

### MVP Success Criteria

The MVP is validated and ready for investment in Phase 2 (AppSumo launch, SEO, feature expansion) when:

**Customer Validation Gate (Month 2–3):**
- 50 paying customers acquired without paid advertising
- Monthly churn ≤10% (users are keeping the product after initial use)
- ≥80% of paying users have completed ≥3 inspections (not just one trial inspection)
- Average app store rating ≥4.0 (iOS + Android)

**Product Quality Gate:**
- PDF generation success rate ≥99.5% across 500+ generated PDFs
- Zero data loss incidents from offline sync failures
- Inspection flow completion rate ≥85% (users who start an inspection finish it)
- Support ticket rate ≤8% of MAU/month

**Revenue Gate:**
- $1,500 MRR achieved before AppSumo launch
- ≥20% trial-to-paid conversion rate on free trial

**Decision Trigger for Scaling:**
If all three gates pass by Month 3, proceed to AppSumo LTD launch and begin Buildium/AppFolio integration development. If customer gate passes but product gate fails, invest in reliability before scaling. If revenue gate fails, re-evaluate pricing and onboarding before scaling.

### Future Vision

**Month 2–3 (Immediate Post-MVP):**
- Move-in vs. move-out comparison report with photo delta visualization
- Scheduled inspection reminders (automated alerts per property/unit)
- Multi-user/team access ($49/month tier unlocked)
- Jurisdiction-specific inspection templates (top 10 US states by rental unit count)

**Month 4–6 (Channel Expansion):**
- Buildium API integration: sync work orders created in the app to Buildium maintenance module
- AppFolio integration (same)
- Property owner portal: read-only access for property owners to view inspection reports for their portfolio (targeting PM companies who manage for absentee owners)
- E-signature compliance upgrade (DocuSign integration or equivalent)

**Month 6–12 (Defensible Moat Building):**
- AI-assisted damage description: tap a photo, AI generates a natural-language condition description ("hardwood floor in SE corner shows approximately 4-inch gouge consistent with furniture drag")
- Maintenance cost tracking: link completed work orders to actual invoice amounts, build per-property maintenance cost history
- Vendor ratings and performance history
- Comparison report for security deposit mediation: formatted specifically for use in small claims court proceedings

**Year 2–3 (Platform Expansion):**
- API-first architecture to enable third-party integrations
- Commercial property inspection module (retail, office, light industrial — same workflow, different templates)
- Franchise/multi-brand support: PM companies operating under a franchise brand can white-label reports
- UK, Canada, Australia expansion: same landlord pain points, English-language markets, lower competition in affordable inspection tier
- AI predictive maintenance: inspection history + vendor cost data → maintenance cost predictions per property for the next 12 months

**Long-Term Vision (3–5 Years):**
The Property Inspection Reports App becomes the operational layer for independent landlords — the system of record for property condition, maintenance history, and vendor relationships. Where AppFolio and Buildium own the financial layer (rent collection, accounting), this product owns the physical layer (what condition is the property in, what work has been done, what does the documentation show). The two layers integrate rather than compete.

At scale, the inspection history database (thousands of landlords, millions of inspections, photos, and work orders) becomes a proprietary data asset with applications in predictive maintenance modeling, insurance risk scoring, and regulatory compliance documentation.

---

## Competitive Positioning

### Primary Positioning Statement

**For** independent landlords and small property management companies who self-manage 1–100 rental units, **the Property Inspection Reports App** is a mobile-first inspection tool **that** converts photo + voice input into a professional PDF report, automatically creates maintenance work orders, and delivers a shareable link to the tenant — all without leaving the app. **Unlike** HappyCo ($74+/month, 500-unit minimum), zInspector ($60+/month, form-based), or Buildium's inspection add-on ($99 setup + $40–95/month on top of an existing subscription), **our product** delivers the complete inspection-to-work-order workflow at $19/month with no minimum unit count and no platform lock-in.

### Positioning by Competitor

| Competitor Segment | Our Message |
|-------------------|-------------|
| HappyCo refugees | "Same inspection workflow. 1/4 the price. No 500-unit minimum." |
| Buildium users frustrated with inspection | "What Buildium's inspection should have been, without the add-on fee." |
| Landlords on paper/spreadsheets | "Your first inspection is your strongest legal protection. Do it right in 10 minutes." |
| zInspector users | "Voice input. Auto work orders. 1/3 the price. Same inspections." |
| AppFolio/Yardi users | "Take the inspection off the platform. Do it on your phone." |

### Pricing Ladder

| Tier | Price | Units | Users | Key Features |
|------|-------|-------|-------|-------------|
| Solo | $19/month ($190/year) | ≤25 | 1 | Full workflow: capture, PDF, work orders, tenant delivery |
| Team | $49/month ($490/year) | ≤100 | Up to 5 | + Multi-user, branded reports, vendor management |
| Company | $99/month ($990/year) | ≤500 | Up to 15 | + PM integrations, property owner portal, priority support |
| LTD — Solo | $59 one-time | ≤25 | 1 | AppSumo launch tier — lifetime Solo features |
| LTD — Team | $99 one-time | ≤100 | Up to 5 | AppSumo launch tier — lifetime Team features |

---

## Go-to-Market Strategy

### Launch Sequence

**Pre-Launch (Weeks 1–6): Build + Private Beta**
- Build MVP with 10–20 beta users from r/Landlord and r/PropertyManagement (recruited through authentic community participation, not spam)
- Collect testimonials, identify friction points, fix critical issues
- Prepare landing page with 5-minute video demo showing full 2BR inspection walkthrough
- Prepare "HappyCo alternative" landing page targeting organic search + Reddit

**Soft Launch (Weeks 6–10): Community-Led**
- Reddit launch posts in r/Landlord (600K), r/PropertyManagement (120K), r/realestateinvesting
- Format: authentic problem-focused posts ("After losing a security deposit dispute last year, I built this...") not product pitches
- BiggerPockets forum posts in property management software category
- Target: 50–100 paying customers, minimum 10 G2/Capterra reviews

**AppSumo Launch (Month 3–4): LTD Revenue + Reviews**
- Apply to AppSumo 6 weeks before target launch date
- Price: $59 Solo LTD / $99 Team LTD
- Goal: 300–600 LTD buyers, $18,000–$60,000 gross LTD revenue (minus AppSumo 30% revenue share = $12,000–$42,000 net)
- Side effect: 50+ reviews from AppSumo buyers across G2/Capterra/AppSumo platform

**SEO + Content (Month 2 onward, compounding):**
- 10 target keywords: "rental inspection app", "property inspection report app", "move-in checklist app", "HappyCo alternative", "zInspector alternative", "property inspection software for landlords", "rental property inspection PDF", etc.
- 2–3 YouTube demo videos (5-minute full inspection walkthrough)
- Monthly blog posts targeting long-tail keywords

**Channel Expansion (Month 6+):**
- BiggerPockets newsletter sponsorship (50K landlord subscribers)
- Facebook Group engagement: "Small Landlords", "Accidental Landlords" groups
- Buildium/AppFolio integration enables mid-market PM company channel

---

## Technical Constraints & Assumptions

### Must-Have Technical Requirements (Non-Negotiable for Launch)

1. **iOS + Android from day 1** — Field inspection requires both platforms. Single-platform launch loses 40–50% of addressable market immediately.
2. **Offline-first** — Inspection data must survive poor signal (basements, rural properties, concrete multifamily buildings). Data loss = trust destruction = churn.
3. **PDF generation in <60 seconds** — Users are standing at the property waiting for the report. Longer than 60 seconds breaks the "done by the time you're back in the car" promise.
4. **Tenant link works on any browser** — No login, no app install. If the tenant link requires any action beyond clicking, the differentiation is lost.

### Recommended Stack

- **Mobile:** React Native (single codebase, iOS + Android, strong community, good offline libraries) or Flutter (similar trade-offs; either acceptable)
- **Backend:** Node.js or Python (FastAPI) on AWS/GCP
- **Database:** PostgreSQL for structured data (properties, units, work orders), S3 for photos and generated PDFs
- **PDF Generation:** Puppeteer or WeasyPrint (server-side, no per-document cost)
- **Offline sync:** WatermelonDB (React Native) or Hive (Flutter) with backend conflict resolution
- **Authentication:** Clerk or Auth0 for managed auth (not custom)
- **Push notifications:** Expo Push (React Native) or Firebase Cloud Messaging
- **Payments:** Stripe (subscriptions + LTD one-time payments)

### Build Feasibility

Based on validated builder's report (MVP built in 3 weeks, production-ready in 4 months), and accounting for AI-assisted development tools:
- MVP (6 core features, iOS + Android): 4–6 weeks for a solo developer working 20+ hours/week
- Estimated infrastructure cost at MVP scale: $50–150/month (AWS S3 + RDS + serverless compute)
- AI coding tools (Claude Code, Cursor, etc.) reduce development time by an estimated 40–60% for this category of app

---

**Product Brief Completion Date:** 2026-12-12
**Status:** Complete — Ready for PRD
**Next Step:** Create PRD (`create-prd`) using this brief as the foundation for detailed user stories, acceptance criteria, and feature specifications.
