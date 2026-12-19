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
  - ideas/shortlisted/hvac-service-inspection-app.md
  - _bmad-output/planning-artifacts/market-research-hvac-service-inspection-app.md
  - _bmad-output/planning-artifacts/product-brief-hvac-service-inspection-app.md
workflowType: prd
project_name: hvac-service-inspection-app
user_name: Root
date: 2026-12-19
author: Root
classification:
  projectType: mobile_app
  domain: field_service
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document - HVAC Service Inspection App

**Author:** Root
**Date:** 2026-12-19

---

## Executive Summary

HVAC service technicians at 1–10 person shops lose $280–$420 in upsell revenue per service call because converting inspection findings into follow-up quotes requires 15 minutes of post-visit re-entry that consistently fails to happen. The homeowner has moved on before the quote arrives.

The **HVAC Service Inspection App** is a mobile-first inspection tool that closes the loop from "problem found" to "quote in homeowner's inbox" before the tech leaves the driveway. A tech arrives, selects the system type, taps through a purpose-built HVAC checklist, captures photos, collects a signature, and sends both a branded PDF service report and an auto-generated follow-up quote — all in under 5 minutes, with zero re-entry.

**Target users:** Solo HVAC techs and owner-operators at 1–10 person shops who have rejected enterprise FSM software ($3,500–5,000/month) and mid-market tools ($79–329/month) as overpriced for their operation. Addressable market: 115,000+ small HVAC shops in the US.

**Go-to-market:** $79 lifetime deal (AppSumo launch, Month 3) or $29/month per tech post-AppSumo. Community launch via r/HVAC (220K members), HVAC-Talk forums, and Facebook "HVAC Business Help" (40K+ members).

### What Makes This Special

No affordable tool links inspection line items to follow-up quotes automatically, in HVAC vocabulary, with zero re-entry. Three-part differentiation:

1. **Auto-quote-from-inspection with zero re-entry.** Every "needs-attention" checklist item becomes a draft quote line item from a pre-configured pricing table. The tech reviews and sends in one tap. No office step, no re-entry, no delay.
2. **Purpose-built HVAC vocabulary.** Pre-built checklists for 5 service call types (AC Maintenance, Furnace Maintenance, Heat Pump Service, Mini-Split Inspection, New Install Walkthrough) with HVAC-specific fields: refrigerant type, tonnage, AHU location, coil condition, filter MERV rating, delta-T readings. Techs pick a system type, not a blank form.
3. **Tool-purchase pricing model.** $79 LTD maps to how HVAC tradespeople buy equipment — one-time, durable, dependable — not a subscription rental. This pricing unlocks the buyer who has rejected every monthly SaaS they've encountered.

**Core value proposition:** The first converted upsell pays for the app. After that it's pure margin recovered from work already being done.

## Project Classification

- **Project Type:** Mobile application (iOS + Android native or cross-platform)
- **Domain:** Field service — HVAC residential and light commercial
- **Complexity:** Medium (offline-first requirement adds architectural complexity; domain is not regulated)
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

- Techs complete their first inspection and send their first PDF report within 72 hours of account creation.
- Median inspection completion time ≤ 5 minutes, measured in-app from first checklist item tap to PDF send confirmation. This is the "faster than paper" threshold — if it's slower, the app fails on the first job.
- ≥ 95% of completed inspections produce a sent PDF report (PDF delivery rate).
- Average of ≥ 1.2 auto-generated quotes per inspection, indicating the checklist flow is consistently surfacing follow-up opportunities.
- ≥ 30% of auto-generated quotes are approved by homeowners within 48 hours, as measured across the beta and AppSumo cohorts.

### Business Success

- **Month 3 (AppSumo launch window):** 200 LTD buyers (baseline), 500 (target), 1,000 (stretch).
- **Month 3:** AppSumo refund rate < 10% at the 60-day mark.
- **Month 3:** ≥ 60% of LTD buyers send their first PDF report within 72 hours of signup.
- **Month 12:** $5K MRR from post-AppSumo subscription buyers at $29/tech/month.
- **Month 12:** ≥ 25 reviews on G2 or AppSumo with 4.5+ average rating.
- Net Promoter Score ≥ 40 from optional 30-day post-activation survey.

### Technical Success

- Offline-first: full inspection flow (checklist, photos, notes, signature) works with zero connectivity; data syncs without loss when connection is restored.
- App available on iOS 15+ and Android 10+.
- Photo capture and inline preview complete within 3 seconds of shutter trigger.
- PDF generation and email dispatch complete within 10 seconds of tech's send tap.
- PDF report reaches homeowner inbox within 5 minutes of dispatch in ≥ 95% of cases, as measured by transactional email provider delivery logs.

### Measurable Outcomes

| Metric | Target | Measurement Method |
|--------|--------|--------------------|
| Activation rate (first PDF sent within 72h) | ≥ 60% | In-app first-report event |
| Inspection time (median) | ≤ 5 min | App-side timing: checklist start to send tap |
| PDF delivery rate | ≥ 95% | Email send success events |
| Auto-quotes per inspection (avg) | ≥ 1.2 | Quote creation events |
| Quote approval rate (within 48h) | ≥ 30% | Quote status updates |
| Monthly Active Techs at Month 3 | ≥ 70% of paying users | Monthly active event |
| AppSumo refund rate | < 10% | AppSumo partner dashboard |
| MRR at Month 12 | $5K | Subscription revenue |
| NPS at 30 days | ≥ 40 | Optional in-app survey |
| AppSumo/G2 reviews | ≥ 25 at 4.5+ | Review platform aggregation |

---

## Product Scope

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the product must generate real, documented upsell revenue for the tech on its first day of use. Activation is not "account created" or "checklist started" — it is "PDF report sent and quote received by homeowner." If a tech doesn't convert a follow-up quote within the first week, the product has not delivered its core promise.

**MVP team and timeline:** 1–2 developers, 3–5 weeks for the full scope defined below.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo tech service call: arrive → inspect → sign → report → quote → leave (Marcus persona)
- Multi-tech team standardization: shop owner tracks all tech activity from dashboard (Dana persona)

**Must-Have Capabilities:**

1. System type selector (5 types) with auto-loading pre-built HVAC checklists (20–35 items per type)
2. Per-item status capture (Pass / Fail / Needs Attention) with optional text note and inline photo per item
3. HVAC-specific measurement inputs: refrigerant type, system age, tonnage, delta-T, filter MERV rating, coil condition scale
4. Homeowner signature capture on device touchscreen
5. Technician signature capture on device touchscreen
6. Branded PDF service report generation: company logo, tech name, homeowner details, all checklist items with status and photos, both signatures
7. PDF auto-emailed to homeowner before tech leaves the job site
8. Auto-quote generation from "needs-attention" items using pre-configured pricing table (15–25 standard line items)
9. Tech one-tap quote review, edit, and send
10. Homeowner quote approval via email link — no account creation or app download required
11. Tech dashboard: weekly inspection count, PDF reports sent, quotes generated, quotes approved, estimated open quote value
12. Job history: list of all past inspections, searchable by homeowner name or address
13. Company setup: name, logo, tech names, pricing table, email from-name and reply-to
14. Shop owner view (Team tier): dashboard aggregated across all techs, per-tech breakdown
15. Full offline operation: all checklist, photo, note, signature, and queued-send functions work with zero connectivity; auto-sync on reconnection

**Pricing tiers:**
- Solo (LTD: $79 / Monthly: $29): 1 tech, unlimited inspections
- Team (LTD: $149 / Monthly: $59): up to 5 techs, team dashboard and shop owner view

### Post-MVP Features (Phase 2)

- Equipment serial number, model, and warranty tracking per job site unit
- Persistent equipment history: service readings and inspection findings across multiple visits to the same address
- Proactive replacement recommendations based on equipment age and service readings trend
- Zapier webhook for integration with Jobber, Housecall Pro, and QuickBooks
- AI-generated plain-English inspection summary for homeowners (optional $5–10/month add-on)

### Future Vision (Phase 3+)

- Maintenance agreement module: agreement creation, homeowner enrollment, recurring billing reminders, scheduled service reminders (target ARPU doubles at this layer)
- Schedule → Inspect → Invoice in one workflow: full mini-FSM for 1–5 person shops; competes for the bottom 20% of Housecall Pro's customer base
- Multi-trade expansion: plumbing and electrical inspections on the same checklist engine
- Regional HVAC distributor partnerships (Ferguson, Winsupply, Johnstone Supply) for bundled distribution
- Potential acquisition target for Housecall Pro, CompanyCam, or FieldPulse

### Explicitly Out of Scope for MVP

| Feature | Reason Deferred |
|---------|-----------------|
| Scheduling / dispatch | Jobber and HCP already own this; adding doubles build time and blurs product identity |
| Invoicing / payment collection | MVP job is to generate and send the quote — payment collection is Phase 3 |
| Equipment serial number and warranty tracking | High value; deferred to Phase 2 |
| Maintenance agreement module | High value; deferred to Phase 3 |
| Native integrations (Jobber, HCP, QuickBooks) | Zapier webhook in Phase 2; native integrations in Phase 3 |
| Customer portal / homeowner login | Homeowner approves quotes via email link only — no portal in MVP |
| Parts ordering / supplier integration | Phase 3+ |
| GPS / route optimization | Out of scope for this product category |
| Multi-trade support | HVAC-only is the product and the moat |
| Web app | Mobile-first; iOS and Android only in MVP |
| AI-generated summaries | 1-week add-on; deferred to post-launch |

### Risk Mitigation Strategy

| Risk | Severity | Mitigation |
|------|----------|-----------|
| Inspection flow slower than paper | Critical | 90-second prototype test with real HVAC techs pre-launch; 5-minute design constraint enforced at every UX review |
| Scope creep toward FSM | High | MVP scope is fixed; scheduling/invoicing/dispatch are explicitly deferred and tracked |
| DocMyHVAC adds auto-quote | High | Move fast; LTD launch before they pivot; building brand and community moat in parallel |
| Jobber or HCP adds HVAC-specific inspection | Medium | HVAC vocabulary moat + LTD pricing creates switching cost; they cannot go below $79/month |
| AppSumo launch underperforms | Medium | Warm community (beta users, r/HVAC post with real data) before AppSumo application |
| Offline reliability failure | High | Offline-first architecture is a Day 1 requirement; all checklist and photo functions must pass offline QA before launch |

---

## User Journeys

### Journey 1: Marcus — Solo Tech, First Service Call (Primary Success Path)

**Persona:** Marcus, 12-year HVAC veteran, one-man shop. 6–8 service calls/day in summer. Runs everything from his phone. Currently uses paper multi-part forms — photos the form after each job. Informal follow-up quoting by text message; roughly half of homeowners respond. Lost a $650 filter system upsell last week because his follow-up estimate sat on his dashboard for two weeks before he remembered to send it.

**Discovery:** He posts in r/HVAC: "What are you guys using for service reports?" Multiple techs mention the app. He reads the pricing page (transparent, no call required), watches a 90-second demo video. He buys the $79 LTD.

**Onboarding (22 minutes):** Enters company name and logo. Selects "AC Maintenance" as default checklist. Adds prices for 10 common repair line items (capacitor: $240, contactor: $180, coil cleaning: $280, refrigerant charge: $350, thermostat replacement: $195, filter replacement: $45, blower cleaning: $120, drain line clear: $85, UV light install: $395, hard-start kit: $165).

**Job day 1 — Opening scene:** Marcus parks in the driveway of a residential AC maintenance call. Opens the app, starts a new job, enters homeowner Janet's name and address. The AC Maintenance checklist loads — 28 items.

**Rising action:** He works through the checklist in HVAC vocabulary. Refrigerant type (R-410A), system age (9 years), filter MERV rating (8 — he notes "suggest upgrading to MERV 11"). Coil cleanliness — he taps "Needs Attention," taps the camera icon, photographs the evaporator coil without leaving the checklist, adds note: "Evaporator coil significantly fouled — cleaning required." Thermostat calibration — he pulls the reading: 1.5°F off. Taps "Needs Attention," note: "Thermostat reading 1.5°F high — recalibration or replacement recommended." All other items pass.

**Climax:** Checklist complete in 4 minutes 10 seconds. Janet comes outside. Marcus hands her his phone — she signs. He signs. He taps "Send Report." The app generates a branded PDF with the company logo, all 28 items with status, the two inline coil photos, and both signatures. The PDF emails to Janet's address. Marcus sees "Report delivered to Janet.Smith@gmail.com" before he puts his tools away.

The auto-quote shows two line items: Coil Cleaning ($280) and Thermostat Replacement ($195) = $475 total. Marcus reviews, looks correct. Taps "Send Quote." Janet's phone buzzes with the quote email.

**Resolution:** Marcus is loading the truck when his phone shows a push notification: "Janet approved Coil Cleaning ($280)." He made $280 he would have missed on paper. He texts Janet to book the follow-up and drives to his next job.

**Journey requirements revealed:** System type selector, HVAC checklist engine with HVAC-specific fields, per-item photo capture inline, text notes per item, homeowner signature capture, tech signature capture, PDF generation with inline photos, PDF auto-email, auto-quote from pricing table, one-tap quote send, homeowner email approval, push notification on approval.

---

### Journey 2: Marcus — Zero-Signal Job Site (Offline Edge Case)

**Opening scene:** Marcus drives to a rural property for a heat pump service call. No cell signal once he turns off the main road. He's 20 minutes from coverage.

**Rising action:** He opens the app. It loads normally — all checklist templates are stored locally. He starts the Heat Pump Service job, works through 32 checklist items. The reversing valve shows signs of failure: he taps "Needs Attention," photographs the valve from two angles, adds: "Reversing valve failing — sticky in cooling mode — replacement required."

Checklist complete. Homeowner signs on the phone. Marcus taps "Send Report." The app shows: "No connection — Report queued. Will send when connection is restored." He taps "Send Quote" for the reversing valve replacement ($420). Same queued message. The app shows an orange queued-send indicator in the status bar.

**Climax:** Marcus drives back to the main road. The moment he hits cell coverage, the app sends both the queued report and the quote automatically. His phone shows two notifications: "Report delivered to homeowner" and "Quote sent." Total elapsed: 11 seconds from first cell bar.

**Resolution:** The homeowner calls Marcus 40 minutes later to approve the reversing valve replacement. Marcus never knew there was a connectivity gap — the app handled it without his intervention and without data loss.

**Journey requirements revealed:** Offline-first local data persistence, offline photo storage, queued send with auto-dispatch on reconnection, offline status indicator, delivery confirmation notifications, no data loss from connectivity gaps.

---

### Journey 3: Dana — Shop Owner, First Week of Team Rollout (Management Path)

**Persona:** Dana owns a 3-tech residential HVAC company ($1.2M revenue). Uses Jobber for scheduling. Field inspections: mix of paper forms and phone notes. She cannot track her upsell conversion rate. One tech sends follow-up quotes same-day; another forgets half the time; the third texts informal estimates.

**Setup:** She buys the Team tier ($149 LTD). Configures company account (22 minutes): company name, logo, pricing table with 18 standard items. Adds three techs — each receives an email invite link. First inspection happens the next morning.

**Rising action — Week 1:** All three techs use the app on real jobs. Adoption varies: Tech 1 (thorough, photos on every flagged item), Tech 2 (completes checklists, skips photos), Tech 3 (uses it on 4 of 6 calls, paper for 2 from force of habit). No manual intervention required from Dana — reports auto-email to homeowners.

**Climax:** Friday afternoon. Dana opens the shop owner dashboard:

- **23 inspections** completed across the team this week
- **23 PDF reports** sent to homeowners
- **$4,100** in auto-generated follow-up quotes
- **$2,600** already approved by homeowners

Per-tech breakdown: Tech 1 (8 inspections, $1,800 quotes generated, 70% approval rate), Tech 2 (9 inspections, $1,400 quotes generated, 55% approval rate), Tech 3 (6 inspections, $900 quotes generated, 40% approval rate).

**Resolution:** Dana screenshots the dashboard and sends to her team: "Look at this. We left $1,500 on the table in unapproved quotes this week. Monday we're going through the protocol together." She uses the per-tech data to coach Tech 3 on follow-up timing. The data exists because the app captured it — not because anyone manually tracked it.

**Journey requirements revealed:** Multi-tech team tier, shop owner dashboard aggregated across all techs, per-tech breakdown (inspections, reports, quotes, approval rate), aggregate weekly stats, job history by tech.

---

### Journey 4: Homeowner — Receiving the Report and Approving the Quote (Recipient Experience)

**Opening scene:** Janet (from Journey 1) is in her kitchen when she hears the HVAC truck pulling away. Her phone buzzes — email from "Marcus's HVAC Service" with subject: "Your AC Inspection Report — 847 Elm Street."

**Rising action:** She opens the email. Company logo at the top. Her address, today's date, Marcus's name. The report lists all 28 items in readable format: green checks for items that passed, two orange flags (Dirty Evaporator Coil, Thermostat Calibration Off). The photos are inline — she can see the coil fouling Marcus photographed. Both her signature and Marcus's are at the bottom. The report looks professional enough to file with her home warranty paperwork.

A second email arrives from "Marcus's HVAC Service" with subject: "Follow-Up Recommendation — 847 Elm Street." Two line items listed clearly: Coil Cleaning ($280) and Thermostat Replacement ($195). One prominent button: **Approve Coil Cleaning ($280)**.

**Climax:** Janet recognizes the coil from the photo. The finding is documented, visual, and credible. She clicks "Approve Coil Cleaning." A confirmation page loads: "Approval received — Marcus will follow up to schedule." No login. No password. One click.

**Resolution:** Marcus gets a push notification: "Janet approved Coil Cleaning ($280)." Janet has a professional PDF inspection record in her email and a written record that she approved the work. The homeowner experience is as professional as a dealership service report.

**Journey requirements revealed:** Professionally formatted PDF readable on mobile email clients, inline photo display in PDF, branded email from-name matching company setup, single-click quote approval link (no login), clean approval confirmation page, approval notification to tech.

---

### Journey Requirements Summary

| Capability Area | Journeys |
|----------------|---------|
| System type selector + HVAC checklist engine | J1, J2 |
| HVAC-specific measurement fields | J1, J2 |
| Per-item photo capture inline in checklist flow | J1, J2, J4 |
| Per-item text notes | J1, J2 |
| Homeowner + tech signature capture | J1, J2, J4 |
| Branded PDF generation with inline photos | J1, J2, J4 |
| PDF email delivery to homeowner | J1, J2, J4 |
| Auto-quote from "needs-attention" items | J1, J2, J4 |
| One-tap quote send | J1, J2 |
| Homeowner email approval link (no login) | J1, J4 |
| Tech push notification on quote approval | J1, J2, J4 |
| Offline operation + auto-sync | J2 |
| Queued send with delivery confirmation | J2 |
| Tech weekly dashboard | J1, J3 |
| Shop owner aggregate + per-tech dashboard | J3 |
| Job history list | J1, J3 |

---

## Mobile App Specific Requirements

### Platform Requirements

- **iOS:** iOS 15+ required (covers 97%+ of active iPhones as of 2026)
- **Android:** Android 10+ (API level 29+) required
- **Form factors:** Phone-primary (iPhone SE through iPhone Pro Max; equivalent Android range). Tablet layout acceptable if achievable with no extra effort; not a launch requirement.
- **Orientation:** Portrait-primary for checklist flow; landscape acceptable but not enforced.
- **Connectivity model:** Offline-first. Device is assumed to have no connection; connectivity is a bonus, not a dependency.

### Device Capabilities Required

| Capability | Use Case | Required |
|-----------|----------|---------|
| Camera (rear) | Photo attachment per checklist item | Yes — no workaround |
| Touchscreen | Homeowner and tech signature capture | Yes — no workaround |
| Local storage | Offline job data, photo queue, checklist templates | Yes |
| Background task / work manager | Auto-sync queued sends on reconnection | Yes |
| Push notifications | Quote approval alerts for tech | Yes |
| Email (server-side SMTP) | PDF report and quote delivery — handled by backend, not device | Yes |

### Offline Mode Specification

All five checklist templates and the pricing table must be pre-cached at first login and remain available indefinitely without connectivity.

**Local write-first sequence for every job action:**
1. Tech action (item status, note, photo, signature) → written to local store immediately
2. UI confirms the action to the tech synchronously from local state
3. Data queued for background server sync independently

**Offline photo handling:**
- Photos compressed to ≤ 1MB on device before local storage
- Multiple photos per checklist item supported
- Original aspect ratio preserved

**PDF generation:** Server-side only (not on-device). When offline, the completed job data is queued; PDF generation and email dispatch occur automatically when the backend receives the synced data after reconnection.

**Sync conflict resolution:** Last-write wins for the same job session. Single tech per job is the assumed invariant; multi-device editing of the same job is not supported in MVP.

**Offline status UX:**
- Persistent indicator in app header when offline
- Queued-send status visible on completed jobs (e.g., "Report queued — will send when connected")
- Delivery confirmation shown when queued items successfully send after reconnection

### Technical Architecture Considerations

- **Local data store:** SQLite (or equivalent) for job data, checklist templates, pricing table, and queue state; must survive app termination and device restart
- **Backend:** REST API; standard JWT authentication; no real-time WebSocket needed except push notification gateway
- **Push notifications:** FCM (Android) + APNs (iOS); single notification type for quote approval events
- **PDF engine:** Server-side templating; include company logo, HVAC checklist layout with status icons, inline photos, signature images, company footer
- **Email delivery:** Transactional email provider (SendGrid, Postmark, or Resend) with dedicated sending domain; SPF + DKIM configured; "from" name set to company name from account setup
- **Photo storage:** Server-side object storage (S3-compatible) for PDF generation and future job history retrieval
- **Authentication:** Email + password with optional magic link; no OAuth requirement for MVP

---

## Functional Requirements

### Checklist & Job Management

- **FR1:** Techs can start a new job by entering a homeowner name and service address.
- **FR2:** Techs can select from 5 pre-built HVAC system types (AC Maintenance, Furnace Maintenance, Heat Pump Service, Mini-Split Inspection, New Install Walkthrough), each loading a corresponding pre-built checklist of 20–35 HVAC-vocabulary items.
- **FR3:** Techs can mark each checklist item as Pass, Fail, or Needs Attention with a single tap.
- **FR4:** Techs can add a free-text note to any checklist item.
- **FR5:** Techs can capture and attach one or more photos to any checklist item using the device camera without navigating away from the checklist flow.
- **FR6:** Techs can enter HVAC-specific measurement values on applicable checklist items: refrigerant type (dropdown), system age in years (numeric), system tonnage (numeric), delta-T reading in °F (numeric), filter MERV rating (numeric), and coil condition on a 1–5 scale.
- **FR7:** Techs can review a summary of all checklist responses, notes, and photos before finalizing the job.
- **FR8:** Techs can save a job in progress and resume it on the same device.
- **FR9:** Techs can view their complete job history as a searchable list by homeowner name or address.

### Signature & Report Generation

- **FR10:** Techs can capture a homeowner signature directly on the device touchscreen within the job flow.
- **FR11:** Techs can capture their own technician signature directly on the device touchscreen.
- **FR12:** The app generates a branded PDF service report containing: company name and logo, tech name, homeowner name and address, inspection date, system type, all checklist items with their status (pass/fail/needs-attention), tech notes, inline photos, and both signatures.
- **FR13:** Techs can send the PDF report to the homeowner's email address in one tap from the job completion screen.
- **FR14:** When offline at time of send, the app queues the PDF email and dispatches it automatically within 60 seconds of connectivity being restored.
- **FR15:** Techs receive in-app confirmation (and delivery notification after offline queue flush) when the PDF email is successfully delivered.

### Auto-Quote Generation & Homeowner Approval

- **FR16:** Every checklist item marked "Needs Attention" automatically generates a corresponding draft quote line item.
- **FR17:** Draft quote line items are pre-populated with descriptions and prices from the tech's pre-configured pricing table.
- **FR18:** Techs can edit the price, description, and quantity of any auto-generated quote line item before sending.
- **FR19:** Techs can add or remove line items from the auto-generated draft quote before sending.
- **FR20:** Techs can send the quote to the homeowner's email address in one tap from the quote review screen.
- **FR21:** When offline at time of quote send, the app queues the quote email and dispatches it automatically within 60 seconds of connectivity being restored.
- **FR22:** Homeowners can approve a quote by clicking a link in the quote email — no account creation, app download, or login required.
- **FR23:** The homeowner quote approval link expires 30 days after the quote is sent; expired links display a clear expiration message.
- **FR24:** Techs receive a push notification when a homeowner approves a quote.
- **FR25:** Approved quotes are marked as accepted in the tech's job history with approval timestamp.

### Tech Dashboard & Analytics

- **FR26:** Techs can view a weekly summary showing: total inspections completed, PDF reports sent, quotes generated, quotes approved, and estimated total open quote value.
- **FR27:** Techs can view their full job history as a list with job date, address, job status (in-progress, report sent, quote open, quote approved), and quote value per job.
- **FR28:** Shop owners (Team tier) can view an aggregate dashboard showing the weekly summary across all techs in their account.
- **FR29:** Shop owners (Team tier) can view a per-tech breakdown of inspections completed, reports sent, quotes generated, quotes approved, and quote approval rate for the current week and rolling 30 days.

### Company & Account Setup

- **FR30:** Admins can configure company name, logo (image upload), and primary contact email.
- **FR31:** Admins can configure a pricing table with up to 25 line items, each with a description and unit price.
- **FR32:** Admins can configure the email "from" name and reply-to email address used in all outbound report and quote emails.
- **FR33:** Admins can add technician accounts (up to tier limit) by entering name and email; invited techs receive an email invite link to complete account setup.
- **FR34:** New accounts can complete company setup (name, logo, 10+ pricing items, tech added) in under 30 minutes from account creation.

### Offline & Data Reliability

- **FR35:** Techs can complete the full checklist flow — including item status, notes, and photo capture — with zero cellular or Wi-Fi connectivity.
- **FR36:** Techs can capture homeowner and tech signatures with zero connectivity.
- **FR37:** All job data (checklist responses, notes, photos, signatures) written during an offline session is preserved through app termination, force-quit, and device restart without data loss.
- **FR38:** The app syncs completed job data, photos, and queued emails to the server automatically when connectivity is restored, without requiring any tech action.

---

## Non-Functional Requirements

### Performance

- App cold start to home screen: < 3 seconds on a mid-range device (iPhone SE generation 3 or Android device with 3GB RAM and Snapdragon 665 or equivalent), under normal operating conditions.
- Checklist load after system type selection: < 1 second for all 5 checklist types as measured on-device with templates pre-cached.
- Photo capture to inline preview in checklist: < 3 seconds from camera shutter release to photo displayed within the checklist item.
- PDF generation to email dispatch confirmation: < 10 seconds from tech's "Send Report" tap to in-app delivery confirmation, measured under normal network conditions (LTE or Wi-Fi).
- Homeowner email delivery: PDF report reaches homeowner inbox (not spam folder) within 5 minutes of dispatch in ≥ 95% of cases, as measured by transactional email provider delivery event logs.

### Offline Reliability

- All 5 checklist templates and the pricing table must be pre-cached within 24 hours of initial app login and remain available on-device without any connectivity indefinitely.
- Local job data (checklist responses, notes, photos, signatures) must survive app termination, device restart, and OS updates without data loss, as ensured by write-to-local-first architecture.
- Queued emails (PDF reports and quotes) must be retained through device restart and must dispatch within 60 seconds of cellular or Wi-Fi connectivity being restored.
- The app must clearly indicate offline status (persistent indicator) and queued-send status (per-job status label) at all times.

### Security

- All data transmitted between the mobile app and the backend is encrypted in transit using TLS 1.2 or higher.
- Authentication tokens (JWT) are stored using platform-standard secure storage (iOS Keychain, Android Keystore); tokens expire after 30 days of inactivity.
- Homeowner email addresses and job data are stored only in the app's backend and are not shared with or sold to third parties.
- Homeowner quote approval links are single-use; once a quote is approved, the same link cannot be used to re-approve or modify the quote. Links expire 30 days after quote send.
- Company data (pricing table, job history, homeowner contact data) is isolated per tenant; a tech from Company A cannot access data from Company B.

### Email Deliverability

- Outbound report and quote emails are sent from a dedicated sending domain (not a shared SaaS domain) with SPF and DKIM records configured for each customer's "from" domain or sub-domain.
- Transactional email delivery rate (inbox placement, not spam): ≥ 99% of sends as measured by provider delivery logs.
- Email "from" name is set to the company name configured in account setup (e.g., "Marcus's HVAC Service"), not a generic SaaS platform name.

### Scalability

- The backend must support 500 concurrent active users (techs completing inspections and syncing data) without performance degradation below the response time targets above.
- Photo storage and PDF storage must support 10,000 jobs/month at MVP launch volume without architectural changes.
- The system must handle 10x user growth (5,000 concurrent users) through horizontal scaling of the API layer without code changes.

---

*PRD created: 2026-12-19*
*Status: Complete — ready for Architecture*
*Next step: Run architecture workflow using this PRD as foundation*
