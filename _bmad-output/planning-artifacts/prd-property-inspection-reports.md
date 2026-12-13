---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/property-inspection-reports-app.md
  - _bmad-output/planning-artifacts/market-research-property-inspection-reports.md
  - _bmad-output/planning-artifacts/brief-property-inspection-reports.md
workflowType: prd
lastStep: step-12-complete
project_name: property-inspection-reports
user_name: Root
date: 2026-12-13
classification:
  projectType: saas_mobile
  domain: proptech_landlord_operations
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document: Property Inspection Reports App

**Author:** Root
**Date:** 2026-12-13
**Version:** 1.0

---

## Executive Summary

The Property Inspection Reports App is a mobile-first SaaS for independent landlords and small property management companies that collapses the full property inspection workflow — photo and voice capture to signed PDF report to dispatched maintenance work order — into a single 10-minute operation on a smartphone.

**Target Users:** 14.2 million self-managing independent US landlords (primary), small PM companies (1–100 units), and HappyCo refugees displaced by that platform's pricing shift from free to $74+/month. Primary persona: solo landlord managing 1–25 units who currently uses paper checklists, photo albums, Word-assembled PDFs, and separate text threads for maintenance.

**Problem:** Property inspection workflows have five failure points that existing tools leave unresolved: (1) unorganized photo capture; (2) 30–90 min manual PDF assembly; (3) separate manual work order creation; (4) PDF-attachment tenant delivery with no acknowledgment trail; (5) no connection between inspection findings and completed maintenance. Enterprise platforms (AppFolio, Buildium, Yardi) treat inspection as an afterthought to their accounting core. Dedicated tools (HappyCo, zInspector, SnapInspect) all start at $60–79/month minimum — pricing out the independent landlord entirely.

**Solution Architecture:**
1. Room-by-room mobile inspection flow: photo capture + voice-to-text per item + condition tag → structured data, no typing.
2. One-tap PDF generation: server-side branded report in <60 seconds, available while still at the property.
3. Auto work order creation: items tagged Poor/Damaged surface to a one-tap work order screen, pre-populated from inspection data.
4. Tenant link delivery: shareable web link (no app download) with digital acknowledgment and legal timestamp.

**Market Validation:** One solo builder confirmed $3.2K MRR, 100+ customers in 4 months, zero paid ads, mostly annual plans.

**12-Month Business Target:** 500 paying customers, $10K MRR.

### What Makes This Special

The core insight: every sub-$60 inspection tool requires the inspector to type notes after the fact, from memory or paper. Voice-to-text at capture time means the report is drafted during the walk — not hours later. Combined with auto work orders and app-free tenant delivery, the entire inspection-to-action workflow fits inside a single 10-minute session.

Three differentiation pillars with no replication in <90 days at this price point:
- **Photo + voice → structured PDF without typing:** Only enterprise tools offer voice input; this brings it to $19/month.
- **Auto work order from inspection in one tap:** Only HappyCo ($3K+/year) and SnapInspect ($79+/month) do this. The workflow break between inspection and maintenance tracking is the highest-friction point in the landlord's post-inspection flow.
- **Tenant delivery with no app install:** Every competitor requires tenants to install an app or receive a PDF attachment. A shareable link with digital acknowledgment eliminates tenant friction and creates a legal evidence trail simultaneously.

## Project Classification

- **Project Type:** Mobile-first SaaS (iOS + Android native + web portal for tenant delivery)
- **Domain:** PropTech / Landlord Operations / Property Management
- **Complexity:** Medium — no healthcare/fintech compliance, but offline-first sync + PDF generation pipeline + mobile-native UX + voice transcription create multi-system architectural complexity; legal evidence requirements for tenant acknowledgment add documentation precision needs
- **Project Context:** Greenfield — no legacy system constraints
- **Primary Revenue Model:** $19/month subscription (≤25 units) / $49/month team (≤100 units); $59/$99 LTD AppSumo launch tier

---

## Success Criteria

### User Success

Users succeed when the inspection-to-work-order workflow fits in a single property visit with no post-visit paperwork.

| Outcome | Measurement | Target |
|---------|------------|--------|
| Inspection completion time | From first room entry to sent tenant link | < 15 min for 2BR unit at month 3; < 10 min at month 12 |
| Time-to-first-inspection | Minutes from account creation to completed first inspection (PDF generated) | ≤ 30 minutes |
| PDF generation reliability | % of inspection submissions producing PDF within 60 seconds | ≥ 99.5% |
| Offline save reliability | % of inspections saved without data loss in low-signal conditions | ≥ 99.9% |
| Work order same-day rate | % of inspections with ≥1 flagged item resulting in a work order created same day | ≥ 80% |
| Tenant link delivery rate | % of completed inspections where tenant link sent within 24 hours | ≥ 85% |
| Inspection flow completion | % of users who start an inspection and finish it | ≥ 85% |

The "aha!" moment: inspection complete, tenant link sent, work order created before leaving the parking lot. Zero post-visit admin.

### Business Success

**Month 3 Gate (Product-Market Fit):**
- 100 paying customers acquired without paid advertising
- $1,900 MRR (avg $19/month across all tiers)
- Monthly churn ≤ 8%
- ≥ 80% of paying users completed ≥ 3 inspections
- Trial → paid conversion ≥ 20%
- AppSumo LTD launch initiated or completed
- ≥ 10 G2/Capterra reviews

**Month 6 Gate (Growth Signal):**
- 300 paying customers
- $6,000 MRR
- Annual plan adoption ≥ 40%
- Monthly churn ≤ 5%
- ≥ 50 G2/Capterra reviews
- AppSumo LTD revenue funding feature investments

**Month 12 Gate (Market Position):**
- 500 paying customers
- $10,000 MRR
- Annual plan adoption ≥ 55%
- Monthly churn ≤ 4%
- Google Page 1 for ≥ 2 target keywords ("rental inspection app", "property inspection report app")
- Buildium or AppFolio integration live

### Technical Success

- PDF generation success rate: ≥ 99.5% across all submitted inspections
- Zero data loss events from offline sync failures
- Mobile crash rate: ≤ 0.1% per session at launch; ≤ 0.01% at month 12
- Voice transcription accuracy: ≥ 90% word accuracy under typical field conditions
- Tenant link load time: < 3 seconds on 4G connection

### Measurable Outcomes

**North Star Metric:** Inspection-to-action cycle time — from first photo to tenant link sent AND first work order created. Target: ≤ 10 minutes at month 12, down from 2–3 hour industry average.

| KPI | Month 3 | Month 6 | Month 12 |
|-----|---------|---------|---------|
| Paying customers | 100 | 300 | 500 |
| MRR | $1,900 | $6,000 | $10,000 |
| Avg revenue per customer | $19 | $20 | $20 |
| Annual plan % | 30% | 40% | 55% |
| Monthly churn | ≤ 8% | ≤ 5% | ≤ 4% |
| New trial starts/month | 50 | 100 | 150 |
| Trial → paid conversion | 20% | 25% | 30% |
| AppSumo LTD buyers (cumulative) | 300–600 | — | — |
| G2/Capterra reviews | 10 | 50 | 150 |

---

## Product Scope

### MVP — Minimum Viable Product

The MVP delivers all six inspection workflow steps end-to-end. No single step is optional — removing any breaks the core value proposition and reduces the product to a tool that already exists at a lower quality.

**MVP Capabilities:**
1. **Property & Unit Setup** — Add properties with address, unit count, optional cover photo; create named units; select or customize inspection template per property; pre-built library of 3 standard templates (Move-In Standard, Move-Out Standard, Routine Quarterly)
2. **Mobile Inspection Flow (iOS + Android)** — Offline-first local save; room-by-room checklist navigation; per-item: multi-photo capture, voice note with auto-transcription, condition tag (Good / Fair / Poor / Damaged / N/A), optional typed note; pause/resume mid-inspection; inspection metadata (inspector name, date/time, weather, tenant present)
3. **Auto PDF Report Generation** — One-tap trigger; server-side compilation in <60 seconds; branded cover page, summary table, per-room detail pages with photos and notes; signature block; persistent in-app storage
4. **One-Tap Work Order Creation** — Post-inspection summary of Poor/Damaged items; one-tap creates work order pre-populated with inspection photo, voice note transcription, property/unit, auto-priority (Poor = Medium, Damaged = High); vendor notification via email/SMS link; completion proof via vendor photo upload
5. **Tenant Delivery (No App Download)** — Email or SMS shareable link; mobile-optimized web view of full report; tenant can view, add comments, digitally sign/acknowledge; landlord notified on open and signature; link persists indefinitely
6. **Inspection History & Dashboard** — All properties list with last inspection date and open work order count; per-property inspection history with PDF links; work order list with status filters

**MVP Launch Constraints:**
- Single-user accounts only (team access deferred to Month 2)
- 3 generic standard templates (jurisdiction-specific deferred to Month 4+)
- No PM platform integrations (deferred to Month 4–6)
- No comparison reports (deferred to Month 2–3)

### Growth Features (Post-MVP)

**Month 2–3:**
- Move-in vs. move-out comparison report with photo delta visualization
- Multi-user/team access with role-based permissions (unlocks $49/month Team tier fully)
- Scheduled inspection reminders (automated alerts per property/unit)
- Jurisdiction-specific templates (top 10 US states by rental unit count)
- Vendor address book with performance notes

**Month 4–6:**
- Buildium API integration: sync work orders to Buildium maintenance module
- AppFolio integration
- Property owner portal: read-only access for absentee property owners
- E-signature compliance upgrade (DocuSign integration or equivalent)

### Vision (Future)

**Month 6–12:**
- AI-assisted damage description: tap a photo, AI generates natural-language condition description with specific measurements and damage type
- Maintenance cost tracking: link completed work orders to invoice amounts, build per-property maintenance cost history
- Comparison report formatted for small claims court proceedings
- Vendor ratings and performance history

**Year 2–3:**
- Commercial property inspection module (retail, office, light industrial)
- API-first architecture enabling third-party integrations
- Franchise/multi-brand white-label report support
- UK, Canada, Australia expansion (same pain, English-language markets, lower competition)
- AI predictive maintenance from inspection history + vendor cost data

---

## User Journeys

### Journey 1: Sam — Self-Managing Landlord, First Move-In Inspection

**Opening Scene:** Sam owns 4 units (2 houses, 1 duplex) and works full-time. Sam's last move-out dispute was lost because inspection photos were buried in an unlabeled camera roll with no timestamps matching the lease start date. The upcoming move-in is Sam's chance to finally do documentation right.

**Discovery:** Sam sees a Reddit thread in r/Landlord titled "What app do you use for move-in inspections?" — a comment describes completing a full 2BR inspection, sending the tenant a link, and creating two work orders, all before leaving the parking lot. Sam visits the landing page, watches a 3-minute demo video, and starts a free trial without a credit card.

**Onboarding (Day 1):** Sam adds the first property (address, 2 units). The app offers three template choices: Move-In Standard, Move-Out Standard, Routine Quarterly. Sam picks Move-In Standard, customizes 3 checklist items to match a state disclosure requirement, and is ready in 8 minutes.

**First Inspection (Day 3):** Sam opens the app at the unit before the new tenant arrives. Selects the property → starts Move-In Inspection. Room-by-room checklist displays automatically. Sam taps through 7 rooms, photographs anything worth noting, records a voice note at the master bedroom window ("window lock stiff, needs repair"), tags it Poor. One tap creates a work order. Total walk time: 11 minutes.

**Aha Moment:** Sam taps "Generate Report" and sees a formatted PDF preview in 45 seconds — photos organized by room, voice note transcribed, condition summary at top. Sam taps "Send to Tenant" — the tenant gets a link by SMS. Sam texts the handyman the work order link. Back in the car, everything is done.

**Conversion (Day 14):** Sam switches to annual plan. Second property added the same week.

**Journey Requirements Revealed:** Property setup; template library with customization; mobile room-by-room inspection flow; voice-to-text; condition tagging; auto PDF generation in <60 sec; one-tap work order from flagged items; tenant SMS/email delivery without app install; dashboard showing all properties and open work orders.

---

### Journey 2: Morgan — Small PM Company, Team Inspection Consistency

**Opening Scene:** Morgan manages 60 units across 8 property owners with 2 part-time staff. Inspection reports go out from each team member's personal email with inconsistent formatting. Work orders from inspections get manually entered into Buildium 3–5 days later. A property owner asked for "all maintenance requests opened from inspections this year" and there was no way to pull that data.

**Discovery:** Morgan finds the app while researching HappyCo alternatives after balking at $99 setup + $40/month on top of Buildium's already-escalating fees.

**Onboarding:** Morgan creates the account, adds 3 properties as a test, and upgrades to Team tier ($49/month) to give the two staff members access. Each staff member installs the mobile app and completes a test inspection. Morgan reviews the branded PDF output and approves the template customizations.

**Routine Use:** Each inspection generates a consistent branded PDF automatically. Work orders created same day from flagged items. When a property owner asks for a maintenance summary, Morgan pulls the work order list filtered by property — all data in one place.

**Journey Requirements Revealed:** Multi-user/team access with role-based permissions; branded report header with logo; per-property inspection history accessible to all team members; work order list filterable by property and date range; property owner view-only portal (post-MVP).

---

### Journey 3: Alex — HappyCo Refugee, Replacement Workflow

**Opening Scene:** Alex manages 85 units and built the entire inspection workflow around HappyCo when it was free — custom templates, 3 years of history, tenant delivery workflow. When HappyCo moved to $74+/month minimum, the cost became prohibitive. Alex evaluated zInspector (no voice input, cumbersome mobile nav) and SnapInspect (onboarding time, pricing concern).

**Discovery:** Alex finds the app via a "HappyCo alternative" search result or Reddit thread, sees voice input and auto work orders listed as features, and begins a trial.

**Onboarding:** Alex recreates the team's existing custom inspection templates (Move-In, Move-Out, Routine 90-Day) using the template editor. All 3 field staff install the app and complete their first inspections on Day 1. No lengthy onboarding required.

**Routine Use:** Alex's team uses the same workflow as before — photo capture, structured report, work order creation, tenant link delivery — at $49/month instead of $74+/month.

**Journey Requirements Revealed:** Custom inspection template creation with arbitrary checklist items; template reuse across properties; team onboarding in <1 day; mobile inspection flow matching HappyCo's core workflow pattern.

---

### Journey 4: Tenant — Receiving and Signing an Inspection Report

**Opening Scene:** New tenant (Jordan) receives an SMS from their landlord with a link to the move-in inspection report. Jordan is in the middle of unpacking and opens it on a phone browser.

**Experience:** The link opens immediately (no login, no app install prompt). Jordan sees a clean, photo-organized report by room. The master bedroom section shows photos of the window lock tagged "Poor — needs repair." Jordan adds a comment: "Also noticed the bathroom faucet drips." Jordan taps "Acknowledge" and the report is marked signed with a timestamp. Jordan receives a confirmation email.

**Journey Requirements Revealed:** Tenant web portal loads without authentication or app install; photo/condition display by room; tenant comment/dispute field; digital acknowledgment tap; timestamp-stamped signature event; confirmation delivery to tenant email.

---

### Journey 5: Maintenance Vendor — Receiving and Closing a Work Order

**Opening Scene:** Marco (handyman) receives an SMS: "New work order from [Landlord Name]: 123 Main St Unit 2A — Master bedroom window lock stiff, needs repair. Priority: Medium. Tap to view."

**Experience:** Marco taps the link, sees the inspection photo, the voice note transcription, the property address, and a status selector. Marco taps "Accept" (status updates to In Progress). After completing the repair, Marco taps "Mark Complete", adds a completion photo, and submits. The landlord receives a notification: "Work order #3 marked complete — photo attached."

**Journey Requirements Revealed:** Vendor notification via SMS/email with work order detail link; vendor status update (Accept / In Progress / Complete) without app install; vendor photo upload on completion; landlord notification on status change; no vendor account creation required.

---

### Journey Requirements Summary

| Capability Area | Journeys |
|----------------|---------|
| Property & template management | Sam, Morgan, Alex |
| Mobile offline inspection flow | Sam, Morgan, Alex |
| Voice transcription during capture | Sam, Alex |
| Auto PDF generation in <60 sec | Sam, Morgan, Alex |
| One-tap work order from inspection | Sam, Morgan, Alex |
| Tenant web delivery without app | Sam, Jordan |
| Digital tenant acknowledgment + timestamp | Jordan |
| Vendor SMS/email notification + status update | Marco |
| Vendor completion photo upload | Marco |
| Team multi-user access | Morgan, Alex |
| Work order history filterable by property | Morgan |
| Dashboard: all properties, last inspection, open WOs | Sam, Morgan |

---

## Mobile App Specific Requirements

### Platform Requirements

- **iOS:** minimum iOS 15; iPhone and iPad; App Store distribution
- **Android:** minimum Android 10 (API 29); phone and tablet; Google Play distribution
- **Single codebase:** React Native or Flutter to maintain parity across platforms without 2× development effort
- **Web:** Tenant delivery portal and vendor status update pages — mobile-optimized web (no app required for recipients); landlord web dashboard for desktop access to reports and work orders

### Device Capabilities

- **Camera:** multi-photo capture per checklist item; camera roll import fallback; front/rear camera support
- **Microphone:** voice note recording per item; background noise handling; manual playback before transcription confirm
- **Storage:** local-first data model; all in-progress inspection data stored on device; sync to cloud on reconnect; minimum 2GB app storage footprint for large inspection photo sets
- **Notifications:** push notifications for tenant acknowledgments, work order status changes, PDF generation completion; fallback to SMS for recipients without the app
- **GPS/Location:** optional property address auto-detect on inspection start; not required for core flow

### Offline Architecture

- All inspection data (checklist progress, photos, voice recordings, condition tags) must save locally and persist across app restarts with no network connection
- Sync strategy: optimistic local write, background upload to cloud when connection available; conflict resolution: last-write-wins per inspection item
- Photo compression: compress on-device before upload (target: 300–500KB per photo for PDF inclusion) while retaining original if storage permits
- Offline mode must be transparent to the user — no blocking "you are offline" states during inspection flow

### Technical Architecture Considerations

- **PDF generation:** server-side (Puppeteer or WeasyPrint); queue-based processing; client polls or receives push notification on completion; PDF stored in AWS S3 with signed URL for download
- **Voice transcription:** client-side (on-device Whisper or equivalent) preferred for offline support; server-side fallback for lower-end devices; transcription stored as plain text editable by user before report generation
- **Authentication:** Clerk or Auth0 managed auth; email/password + optional Google OAuth; tenant and vendor links use time-unlimited signed tokens, no auth required
- **Payments:** Stripe — subscriptions (monthly/annual) + one-time LTD purchases
- **Push notifications:** Expo Push Notifications (React Native) or Firebase Cloud Messaging (Flutter)

### Implementation Considerations

- Inspection data must survive app crash mid-inspection (autosave every item action)
- Photo upload queue must be resumable (handle interrupted uploads)
- PDF must include EXIF timestamp metadata from photos, not just generation time, for legal defensibility
- Tenant shareable link must remain accessible indefinitely (no expiry)

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Workflow MVP — the minimum that makes the full inspection-to-work-order-to-tenant-delivery workflow possible without leaving the app. No feature can be removed without breaking the value proposition. The goal is not feature minimalism but workflow completeness — a partial workflow is worse than a paper process because it adds friction without removing the existing manual step.

**Resource Requirements:** 1 solo developer working 20+ hours/week; 4–6 weeks to shippable MVP (AI-assisted development); $50–150/month infrastructure at MVP scale

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:** Sam (self-managing landlord) and Jordan (tenant recipient) in full. Alex (HappyCo refugee) in full. Morgan (small PM) partially — single user only until team feature ships.

**Must-Have Capabilities:**
- Property and unit setup with template selection
- Mobile inspection flow: room-by-room, photo + voice + condition tag, offline-first, pause/resume
- Server-side PDF generation in <60 seconds
- One-tap work order creation from flagged items with vendor SMS/email notification and completion photo
- Tenant shareable link with no-app-install digital acknowledgment
- Inspection history dashboard and work order list

### Post-MVP Features

**Phase 2 (Month 2–3):**
- Multi-user/team access with roles (unlocks $49/month Team tier)
- Move-in vs. move-out comparison report
- Scheduled inspection reminders
- Jurisdiction-specific checklist templates (top 10 US states)
- Buildium API integration

**Phase 3 (Month 4–12):**
- AppFolio integration
- Property owner view-only portal
- E-signature compliance upgrade (DocuSign)
- AI-assisted damage description from photos
- Maintenance cost tracking and per-property cost history

### Risk Mitigation Strategy

**Technical Risks:** Offline sync conflicts and data loss are the highest-severity technical risk — data loss destroys trust permanently. Mitigation: local-first architecture with append-only inspection event log; test offline/reconnect scenarios as a P0 requirement before launch.

**Market Risks:** Landlords expect "just works on the first try" — complex onboarding leads to immediate abandonment. Mitigation: template library means zero configuration required for first inspection; first inspection achievable in <30 minutes from account creation.

**Resource Risks:** Solo developer scope creep risk. Mitigation: defer all features that do not directly break the inspection → PDF → work order → tenant delivery chain. Team access, comparison reports, and integrations are explicitly Phase 2.

---

## Functional Requirements

### Property & Template Management

- FR1: Landlords can create a property with address and unit count
- FR2: Landlords can add named units to a property
- FR3: Landlords can assign an inspection template to a property
- FR4: Landlords can select from a pre-built template library (Move-In Standard, Move-Out Standard, Routine Quarterly)
- FR5: Landlords can add, remove, and reorder checklist items within any template
- FR6: Landlords can upload a business logo for branded report headers
- FR7: Landlords can view all properties with last inspection date and open work order count

### Mobile Inspection Flow

- FR8: Landlords can start an inspection for a specific property and unit from the mobile app
- FR9: The app presents checklist items room-by-room in the order defined by the template
- FR10: Landlords can capture one or more photos per checklist item using the device camera
- FR11: Landlords can record a voice note per checklist item that is automatically transcribed to text
- FR12: Landlords can tag each checklist item with a condition: Good, Fair, Poor, Damaged, or N/A
- FR13: Landlords can add a typed note to any checklist item
- FR14: The app saves all inspection data locally on the device without requiring a network connection
- FR15: Landlords can pause and resume an in-progress inspection without data loss
- FR16: Landlords can record inspection metadata: inspector name, date/time, weather, tenant present (Y/N)
- FR17: The app displays inspection completion percentage as the landlord progresses

### PDF Report Generation

- FR18: Landlords can trigger PDF report generation with a single tap after completing an inspection
- FR19: The system generates a branded PDF report within 60 seconds of submission
- FR20: The generated PDF includes a cover page with property address, inspection date, inspector name, and tenant information
- FR21: The generated PDF includes a summary table of all checklist items and their condition tags
- FR22: The generated PDF includes per-room detail sections with all captured photos and transcribed voice notes
- FR23: The generated PDF includes a signature block for tenant acknowledgment
- FR24: Landlords can download the generated PDF directly from the app
- FR25: Generated PDF reports are stored and accessible within the app indefinitely

### Work Order Management

- FR26: After inspection, the app surfaces all items tagged Poor or Damaged in a consolidated work order creation screen
- FR27: Landlords can create a work order from an inspection item with a single tap
- FR28: Work orders are pre-populated with the inspection photo, voice note transcription, property/unit, and auto-assigned priority (Poor = Medium, Damaged = High)
- FR29: Landlords can assign a work order to a vendor from an address book
- FR30: Landlords can set a due date on a work order
- FR31: The system notifies assigned vendors by email or SMS with work order details and a web link
- FR32: Vendors can update work order status (Accept / In Progress / Awaiting Parts / Complete) via web link without installing an app
- FR33: Vendors can upload a completion photo when marking a work order complete
- FR34: Landlords receive a notification when a vendor updates work order status or uploads a completion photo
- FR35: Landlords can view all open and closed work orders with status and completion photos

### Tenant Delivery & Acknowledgment

- FR36: Landlords can send an inspection report to a tenant via email or SMS as a shareable web link
- FR37: Tenants can view the full inspection report in a mobile browser without installing an app or creating an account
- FR38: Tenants can view all inspection photos organized by room
- FR39: Tenants can add comments or flag items for dispute on the web view
- FR40: Tenants can digitally acknowledge receipt of the inspection report with a single tap
- FR41: The acknowledgment is recorded with a timestamp and tenant IP address
- FR42: Landlords receive a notification when a tenant opens the report link and when the tenant signs
- FR43: The shareable tenant link remains accessible without expiration

### Inspection History & Dashboard

- FR44: Landlords can view a list of all past inspections per property and unit with PDF links
- FR45: Landlords can filter the work order list by property, date range, and status
- FR46: The dashboard displays each property's last inspection date and count of open work orders

---

## Non-Functional Requirements

### Performance

- PDF generation: system produces PDF within 60 seconds for 95th percentile of submissions under normal load, as measured by server-side generation time logging
- Tenant link load time: report web view loads in < 3 seconds on a 4G mobile connection (measured via Lighthouse mobile simulation)
- App launch time: app reaches first interactive screen in < 3 seconds on a device that is 3 years old or newer
- Offline save latency: each inspection item action (photo, voice, tag) persists to local storage within 500ms of user action, as measured by autosave confirmation

### Reliability

- Offline data integrity: zero inspection data loss events from network interruption, app crash, or device restart, as enforced by append-only local event log with idempotent server sync
- PDF generation success rate: ≥ 99.5% of submitted inspections produce a successfully generated PDF, measured over 30-day rolling window
- App crash rate: ≤ 0.1% per session at launch (session = one app open to close), measured by crash analytics SDK
- Tenant link availability: shareable report links available 99.9% of the time measured by uptime monitoring; links must not expire

### Security

- All inspection data, photos, and PDFs encrypted in transit (TLS 1.2+) and at rest (AES-256 on S3 and database)
- Tenant and vendor action links use signed tokens with no expiry but no authentication required (read-only actions do not expose other tenant data)
- Vendor and tenant web pages scoped to single work order or inspection — no cross-property data accessible via link
- User authentication via managed provider (Clerk or Auth0) — no custom credential storage
- Photo EXIF metadata preserved in generated PDFs for legal timestamp integrity

### Scalability

- Infrastructure supports 10× current paying customer count with no manual intervention (target: handles 5,000 customers at month 12 with ≤10% performance degradation vs. month 3 baseline)
- PDF generation queue scales horizontally: additional workers provisioned automatically under load; queue depth does not exceed 60-second wait at 10× normal throughput
- Photo storage: S3-based with no practical upper bound; cost scales linearly with usage

### Accessibility

- Tenant web report view meets WCAG 2.1 AA for color contrast and text sizing (tenant audience is broad public, not inspectors)
- Mobile app supports iOS and Android system-level accessibility features (VoiceOver, TalkBack) for core navigation — not required for inspection flow itself at MVP

### Integration

- Stripe: subscription lifecycle events (created, upgraded, canceled, payment failed) handled via webhook with idempotent processing; LTD one-time purchase supported via Stripe payment links
- Voice transcription: on-device Whisper (or equivalent) for offline support; server-side transcription API fallback for older devices; transcription accuracy ≥ 90% word accuracy measured against ground truth test set under typical field noise conditions
- Push notifications: delivery rate ≥ 95% for critical events (PDF ready, tenant acknowledged, work order status changed) within 30 seconds of trigger, measured by notification provider analytics
