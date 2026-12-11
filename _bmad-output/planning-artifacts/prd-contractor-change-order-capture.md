---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/contractor-change-order-capture.md
  - _bmad-output/planning-artifacts/product-brief-contractor-change-order-capture.md
workflowType: 'prd'
classification:
  projectType: mobile_app
  domain: construction_trades
  complexity: medium
  projectContext: greenfield
date: '2026-12-10'
author: Root
project_name: 'Contractor Change Order Capture'
---

# Product Requirements Document - Contractor Change Order Capture

**Author:** Root
**Date:** 2026-12-10

## Executive Summary

Solo contractors and small trade crews lose an estimated $500–$4,000 per job on verbal change orders — work they completed but could never prove was agreed to. The root cause is structural: the moment a customer says "while you're here, can you also..." is fleeting. Full FSM platforms (Jobber, ServiceTitan, Housecall Pro) require 5+ navigation steps and 3–8 minutes to create a change order estimate — longer than the consent window itself. 66% of contractors still use paper T&M tags because paper is faster than their app. 77% write off change order work as bad debt at least occasionally. The average disputed amount is $1,200–$4,000 per incident. The industry-wide cost: $177 billion annually in disputed, undocumented, or written-off change orders.

**Contractor Change Order Capture** is a standalone mobile app (iOS + Android) that intercepts the moment of consent: the contractor taps "New Change Order," enters line items via voice or typing, the customer reviews the total and signs with their finger on-screen, a timestamped PDF is emailed to both parties, and an optional Stripe payment link triggers before the contractor leaves the job site. Total flow: under 60 seconds. The entire product is a single workflow — there is no second screen to learn.

**Target users:** Solo HVAC techs, plumbers, electricians, and general contractors who do "while you're here" work 3–10 times per week and are currently losing money on every verbal agreement.

**Revenue model:** $19/month (solo) / $29/month (team, up to 5 users). AppSumo LTD: $59 (solo) / $89 (team). AppSumo launch target: 300–1,000 units at $59 average → $17,700–$59,000 immediate revenue. 12-month MRR target: $9,500–$12,000 (500 active subscribers at $19/month).

**MVP build estimate:** 1–2 weeks to working prototype (line items + signature + PDF + email + Stripe). Validated by multiple indie builders who reached first revenue in 3 weeks from cold outreach.

### What Makes This Special

**60-second consent capture in the actual moment.** The whole app is one workflow: New Change Order → line items → customer signs → done. No customer database to navigate, no job to create, no estimate queue to manage. A contractor who opens the app for the first time completes a real change order in under 5 minutes.

**Offline-first for the environments where change orders actually happen.** Contractors complete change orders in basements, crawlspaces, and rural sites without cell signal. The app creates, signs, and generates PDFs fully offline — syncing email delivery and Stripe links when connectivity returns. This is not a checkbox feature; it is table stakes for the target environment.

**Explicit companion positioning removes the switching cost objection entirely.** The app is not a CRM and does not want to be one. It works alongside Jobber, ServiceTitan, Housecall Pro, or nothing. A contractor using Jobber will not abandon their scheduling and invoicing workflow to adopt a new platform — but they will pay $19/month for the specific tool that solves the specific problem Jobber doesn't cover.

**LTD "pays for itself on the first disputed job" ROI story.** A $59 one-time purchase against the first recovered change order dispute ($400–$2,000 average) is a self-evident purchase. This is the strongest AppSumo ROI pitch in the contractor tools category.

**QuickBooks Online integration as the retention moat.** Once signed change orders flow automatically into QuickBooks as draft invoices with correct line items, churn approaches zero. Contractors using QBO integration report their quarterly taxes take 20 minutes instead of 2 hours. This is not a convenience feature — it is financial workflow embedding that makes the app irreplaceable.

## Project Classification

- **Project Type:** Mobile-first native app (iOS + Android) with companion backend for PDF generation, email delivery, and sync. Companion web dashboard for QBO integration management.
- **Domain:** Construction trades (HVAC, plumbing, electrical, general contracting). Medium complexity — involves legally significant document generation (timestamped signed agreements), payment processing (Stripe), external accounting integration (QBO), and offline-capable mobile workflows.
- **Project Context:** Greenfield — new standalone product with no existing codebase.

## Success Criteria

### User Success

- **Time to first completed change order:** >60% of new signups complete a real change order within 24 hours of install
- **Weekly active usage:** Active paying users complete >3 change orders per week (active = ≥1 CO in trailing 7 days)
- **Offline reliability:** >99.5% of offline-created change orders sync successfully on reconnection — no lost signatures
- **PDF delivery success:** >99% of PDFs delivered to customer email within 2 minutes of creation
- **Dispute resolution signal:** Users report disputed invoices resolved by presenting the signed PDF within 60 days of beta launch (qualitative; target 10+ testimonials with specific dollar amounts)
- **NPS score:** >50 from post-CO survey triggered after the 3rd change order per user

### Business Success

- **Month 1 (Beta):** 20–50 paying users ($19/month or $49 beta LTD); 10 testimonials citing specific dollar amounts recovered
- **Month 3 (AppSumo launch):** 300+ LTD units sold ($17,700+ at $59); >50 AppSumo reviews averaging 4.5+ stars; <0.5% refund rate
- **Month 6:** 200 active monthly subscribers; $3,800 MRR; 50+ QBO-connected accounts; monthly churn <5%
- **Month 12:** 500 active monthly subscribers; $9,500–$12,000 MRR; CAC payback <3 months; monthly churn <3% (QBO-integrated users target <1%)

### Technical Success

- **Change order creation speed:** New change order from app-open to customer-signature-captured completes in <60 seconds on mid-range Android devices
- **Offline sync reliability:** 99.9%+ of offline operations sync without data loss on reconnection
- **PDF generation:** PDFs generated and queued for delivery within 5 seconds of signature capture on-device
- **Stripe payment link:** "Collect Now" link opens Stripe checkout in browser within 2 seconds of tapping
- **Uptime:** 99.9% availability for email delivery, PDF storage, and sync services
- **App crash rate:** <0.1% of user sessions result in a crash

### Measurable Outcomes

| Metric | Month 1 (Beta) | Month 3 (AppSumo) | Month 6 | Month 12 |
|--------|---------------|-------------------|---------|----------|
| Paying Users (total) | 20–50 | 350+ | 600+ | 1,200+ |
| MRR | $380–$950 | $1,500 | $3,800 | $9,500–$12,000 |
| AppSumo Units Sold | — | 300+ | — | — |
| Monthly Churn | — | — | <5% | <3% |
| QBO Connected Accounts | — | 20+ | 50+ | 150+ |
| NPS | — | 40+ | 50+ | 55+ |
| Testimonials ($ recovered) | 10+ | 30+ | 60+ | 150+ |

## Product Scope

### MVP - Minimum Viable Product

The MVP is exactly the 60-second consent capture flow plus the essential delivery and payment mechanics. No scope creep.

**Core capabilities:**

1. **New Change Order Creation** — Single-tap "New Change Order" from home screen; contractor name and company pre-filled from one-time profile; customer name typed per job; line item entry with description, quantity, and unit price; voice-input alternative to typing; running total visible at all times; add/remove line items freely

2. **On-Screen Customer Signature Canvas** — Full-screen signature pad; "By signing, you agree to the work and pricing listed above" statement visible before signing; signature image captured and embedded in PDF; timestamp logged at signing

3. **Automated PDF Generation** — Auto-generated PDF containing: contractor name/company/phone, date/timestamp, customer name, all line items (description, quantity, unit price, subtotal), grand total, embedded signature image, sequential change order number; contractor logo optional; generated fully on-device (no server round-trip required)

4. **Dual Email Delivery** — PDF emailed to customer (email entered during CO creation) and to contractor (from profile); delivery confirmation logged; queued for delivery when offline

5. **Offline Mode** — Full change order creation, signing, and PDF generation with zero connectivity; clear "Offline — will sync when connected" indicator; automatic sync on reconnection; offline-created COs are indistinguishable from online COs in the history list

6. **Stripe "Collect Now" Button** — Optional; appears after signature is captured; opens Stripe-hosted payment link in browser for immediate card collection; does not block or delay the CO completion flow

7. **Change Order History** — Chronological list of all COs (date, customer name, total, status); tap to view/re-send PDF; status: Signed / Sent / Collected

8. **User Profile & Settings** — Contractor name, company name, logo upload; account email for PDF copies; Stripe account connection (optional); sequential CO number counter

### Growth Features (Post-MVP)

- **QuickBooks Online integration** — One-click push of signed change order to QBO as draft invoice with correct line items, customer, and amount; QBO connection requires team-tier subscription; QBO sync status dashboard
- **Multi-user team accounts** — Up to 5 techs per account; each tech sees own CO history; owner sees all; company name and logo on all team PDFs; manage team member access
- **Photo evidence attachment** — GPS-tagged, timestamped photos attached to a change order at time of creation; embedded in PDF alongside line items
- **Change order templates** — Save reusable line item sets (e.g., "HVAC diagnostic fee $150", "capacitor replacement $45 + 2hr labor $280"); tap to load a template and edit before presenting to customer
- **SHA-256 PDF integrity verification** — Tamper-evident certificate embedded in each PDF for dispute-proof documentation (following ScopeProof's model)
- **Customer portal** — Web view where customers can retrieve their signed documents by entering their email address

### Vision (Future)

- **Jobber integration** — Sync signed change orders to Jobber as completed jobs/invoices; eliminate double-entry for contractors using Jobber as primary FSM
- **Deposit collection flow** — Request partial upfront payment at time of signature (e.g., "50% now, 50% on completion")
- **Voice-to-change-order AI** — Contractor speaks the line items ("two hours labor at seventy-five per hour, one capacitor at forty-five dollars"), AI transcribes and formats; customer sees the formatted total on screen
- **Dispute pattern detection** — Flags repeat-dispute customers in CO history ("This customer has 2 previous disputes on record")
- **Auto-pricing suggestions** — "Similar HVAC capacitor replacements in your area average $425" based on anonymized aggregate data
- **Referral mechanic** — "Your next change order is free — share with another contractor" post-completion prompt

## User Journeys

### Journey 1: Marcus the Solo HVAC Tech — The Moment That Keeps Getting Away

**Opening Scene:** Marcus, 34, runs a one-person HVAC business earning $140K gross/year doing 18 service calls per week. He already uses Jobber for scheduling and Square for payments. Three to five times per week, while servicing a primary unit, he notices additional work: a capacitor due for replacement, a secondary unit that needs cleaning, ducts that need sealing. He quotes the customer verbally, does the work, and plans to add it to the invoice later. By the time he bills — that evening or the next day — the customer "doesn't remember" the capacitor being $45, or "didn't realize it would add $150 in labor." Marcus backs down. This month alone, he's absorbed approximately $2,200 in disputed verbal add-ons.

**Rising Action:** Marcus sees a post on r/sweatystartup: "Built a change order signing app, $49 from cold DM, 3 weeks." He downloads the app, creates a profile in 2 minutes (name, company, phone, logo). Standing in his garage, he creates a test change order — "Capacitor replacement, 1 unit, $45" and "Service labor, 2hrs, $75/hr" — and signs it himself to see what the customer sees. A PDF lands in his email 90 seconds later with his logo, the line items, the total, and his own signature and timestamp. He enters his credit card for $19/month.

**Climax:** The following Tuesday, a customer says "while you're here, can you also check the upstairs unit?" Marcus quotes $95 for the inspection plus any parts. Before confirming he'll do the work, he opens the app — 3 seconds — adds the line items, and hands the customer the phone. The customer reviews the $95 total on screen and signs with their finger. The PDF goes to both of their emails before Marcus walks upstairs. He completes the work, finds nothing beyond the inspection, and taps "Collect Now" — the customer pays $95 on Stripe before Marcus leaves.

**Resolution:** Six weeks later, a customer calls to dispute a $380 capacitor replacement add-on from a job three weeks prior. Marcus emails them the PDF — timestamped 10:47 AM on the day of the job, with the customer's printed name, the line items ($45 part + 2.5hr labor at $134/hr), and their finger signature. The customer goes quiet and pays. Marcus screenshots the exchange and posts to r/Contractor: "This app just paid for itself 20x." The post gets 847 upvotes. He refers two friends in his HVAC association that week.

### Journey 2: Diane the Small Plumbing Crew Owner — Standardizing the Awkward Conversation

**Opening Scene:** Diane, 42, owns a 3-tech residential plumbing company. Her two younger field techs are good plumbers but uncomfortable asking customers to pay for verbal add-ons. When something unexpected comes up — a corroded valve that needs replacement, a fixture upgrade that wasn't in scope — the techs often absorb the cost or undercharge rather than have the conversation. Diane estimates she loses $3,000–$5,000 per month across the team to undocumented add-ons. She can't fix it by telling the techs to "be more assertive" — the discomfort is real and the confrontation risk is real.

**Rising Action:** Diane tries the app for a week herself, then sets up team accounts for both techs. She shares a 5-minute video she recorded showing the full flow: tap new CO, add line items, hand the customer the phone. "The app does the asking — not you. The screen shows the price. They sign or they don't." Her older tech, Paulo, tries it skeptically on his next job. The customer signs without asking a single question.

**Climax:** Paulo has the app open on his phone on every job. For the second week running, the team collectively captures $4,100 in add-on work that would have previously been absorbed or forgotten. Diane checks the CO history from her admin view: 23 change orders across 3 techs in 14 days, $8,900 total. She connects QuickBooks Online under her team plan. Her bookkeeper emails her unprompted: "What is this ChangeOrder app? All the add-on work is showing up in QuickBooks already. I love it."

**Resolution:** Diane upgrades to the annual team plan after month 2. Monthly churn is zero — the QBO integration is now part of her billing workflow. She posts a 5-star AppSumo review: "My techs went from eating costs to capturing everything. Paid for itself on day one."

### Journey 3: Tony the Remodeling GC — Change Order Creep on a 6-Week Project

**Opening Scene:** Tony, 51, runs a 5-person residential remodeling company doing $1.2M/year. He has persistent change order problems on longer kitchen and bathroom remodels — scope creeps week by week. Customers ask for cabinet upgrades, different tile, an extra outlet, a relocated drain. Tony documents these informally via text message. At final invoicing, customers claim they never agreed to the total. The disputes are expensive and damage the relationship. He uses Buildertrend for scheduling but finds the change order flow too cumbersome for small on-site additions.

**Rising Action:** Tony starts using the app mid-project on a $45,000 kitchen remodel. Every customer-requested scope addition — no matter how small — gets a change order. The customer sees the running total. Each item is documented before work begins.

**Climax:** At final billing, the total is $51,200 — $6,200 above the original contract in accumulated change orders. The customer has signed 11 separate change orders over 6 weeks, each with a specific description and their own signature. When the final invoice arrives, the customer asks to review the breakdown. Tony sends them the CO PDF collection. The customer pays the full amount within 5 days.

**Resolution:** Tony realizes the app is most valuable on longer projects where scope creep accumulates. He's not Segment A's core user, but he's a natural expansion customer when photo evidence and templates arrive in V2.

### Journey 4: The Customer — 15 Seconds That Feel Professional, Not Confrontational

**Opening Scene:** A homeowner named Rachel has had contractors try to collect on verbal add-ons before — sometimes legitimately, sometimes not. She's become instinctively skeptical of "extra charges" that weren't discussed upfront. When her plumber, Paulo, hands her his phone after fixing a leaking valve and asks her to review the add-on for a corroded fitting replacement, she's ready to push back.

**Rising Action:** The screen shows: Paulo Plumbing — Change Order #14. Date: December 10, 2026. Line items: "Corroded gate valve replacement, 1 unit, $65" and "Additional labor, 0.5hr, $45". Total: $110.00. "By signing, you agree to the work and pricing listed above." There is a "Decline" link in the corner. The screen is clean, professional, and shows exactly what Paulo described verbally. Rachel signs with her finger.

**Resolution:** Rachel receives an email within 90 seconds: "Change Order #14 — Paulo Plumbing — $110.00 — Signed December 10, 2026 — PDF attached." She forwards it to her property management file. When she pays the invoice that evening, she pays the full amount without a second thought. Paulo's professional documentation made the interaction feel routine rather than confrontational.

### Journey Requirements Summary

| Journey | Capabilities Required |
|---------|----------------------|
| Marcus (solo, volume user) | Fast CO creation, voice input, offline mode, Stripe collect, CO history, PDF dispute evidence |
| Diane (crew owner) | Multi-user team accounts, admin history view, QBO integration, team PDF branding |
| Tony (remodeling GC) | Sequential CO numbering, CO history by project (future), running total across COs |
| Rachel (customer) | Professional PDF delivery, branded screen experience, Decline option, email receipt |
| All journeys | <60 second flow, on-device PDF generation, dual email delivery, timestamped signatures |

## Mobile App Specific Requirements

### Platform Requirements

- **iOS:** Minimum iOS 15 (covers 97%+ of active iPhones as of 2026); Native Swift or React Native with native modules for signature canvas and offline storage
- **Android:** Minimum Android 10 (API level 29); covers 95%+ of active Android devices
- **Offline-first architecture:** SQLite local database as primary store; all CRUD operations local-first; sync engine handles PDF queuing and email delivery when connectivity returns
- **App size:** <30MB download; contractor devices often have limited storage

### Device Features Required

- **Signature canvas:** Smooth 60fps touch input with palm rejection; works with both finger and stylus; no input lag at slow or fast signing speeds
- **Camera** (V2 growth feature): Photo evidence attachment to CO; GPS metadata embedded in EXIF
- **Notifications:** Push notifications for email delivery confirmation, Stripe payment received, offline sync completion
- **Background sync:** Complete queued email deliveries and sync operations when app moves to background or is relaunched

### Technical Architecture Considerations

- **On-device PDF generation:** PDFs must generate without server round-trip; enables true offline operation; use PDFKit (iOS) or iText/Apache PDFBox (Android); generated PDF is binary-identical whether online or offline
- **Backend services** (minimal): Email delivery service (SendGrid/AWS SES); PDF secure storage (S3 with pre-signed URLs); authentication (JWT); QBO OAuth relay; Stripe webhook handler
- **Sync protocol:** Optimistic local writes; server-side deduplication via change order UUID; conflict resolution: last-write-wins for edits; never-delete for completed/signed COs
- **Data model:** Contractor (profile, settings, Stripe account) → Change Orders (line items, customer info, signature PNG, PDF path, timestamps, sync status)

### Implementation Considerations

- **Authentication:** Email + password with optional biometric unlock (Face ID / fingerprint) for repeat-open speed; no social login required for MVP
- **State management:** Local-first; UI reflects local state immediately; sync status surfaced non-intrusively (small sync indicator, not blocking modals)
- **Signature storage:** Signature images stored as PNG on-device and uploaded to secure S3 on sync; embedded in PDF at generation time; never transmitted raw to email
- **PDF template:** Single professional template; contractor logo, company name, phone in header; line items in table format; grand total in bold; signature block with printed name and date; sequential CO number in upper right; "Change Order" watermark text at reduced opacity

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue-proving MVP — the goal is to sign 20 paying users who use the app to capture 3+ real change orders each and produce 10 testimonials with specific dollar amounts recovered. This validates the core proposition (customers sign, PDFs prevent disputes, real money is recovered) before AppSumo application.

**Resource Requirements:** 1 developer (React Native with Node.js backend), 1–2 weeks to working prototype on iOS first, Android parallel or week 3. Designer optional for MVP — the UI is a single flow, not a design challenge.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo contractor creating a change order on-site (online and offline)
- Customer signing on the contractor's phone
- Both parties receiving the PDF by email
- Contractor optionally collecting immediate payment via Stripe

**Must-Have Capabilities:**
- New Change Order creation (line items, customer name, voice input)
- On-screen signature capture
- On-device PDF generation with contractor branding
- Dual email delivery (customer + contractor)
- Offline mode with auto-sync
- Stripe "Collect Now" button (optional in flow)
- Change order history with PDF access
- User profile and settings

### Post-MVP Features

**Phase 2 (Month 2–4, pre-AppSumo and post-launch):**
- QuickBooks Online integration (critical for AppSumo launch credibility and long-term retention)
- Multi-user team accounts up to 5 users
- Change order templates (saved line item sets)
- Photo evidence attachment with GPS metadata
- SHA-256 PDF integrity certificate

**Phase 3 (Month 6–12):**
- Customer portal (email-based PDF retrieval)
- Deposit collection flow (partial payment at signing)
- Jobber integration (sync COs to Jobber as completed jobs)
- Referral mechanic post-completion

### Risk Mitigation Strategy

**Technical Risks:** Offline-first PDF generation is the most complex piece — mitigated by using established PDF libraries (PDFKit, iText) with known behavior and testing on low-end Android devices from day one. Stripe "Collect Now" uses hosted checkout rather than native payment UI, eliminating PCI scope for MVP.

**Market Risks:** QuoteIQ has 4,100+ reviews at $29.99/month — the defensive play is positioning ("not a CRM, just change orders, works with Jobber"). A contractor already using Jobber will not replace it; they will pay $19/month for the specific 60-second flow Jobber doesn't have. DonePacket is early-stage and Android-only; first-mover on iOS at the $19 price point is achievable.

**Resource Risks:** MVP scope is intentionally narrow — 1 developer can ship the core flow in 2 weeks. If build takes 3–4 weeks, the AppSumo launch target moves right but the market opportunity remains. QBO integration is the only complex external dependency; it can be added in week 3–4 without blocking initial beta user recruitment.

## Functional Requirements

### Change Order Creation

- FR1: Contractor can create a new change order with a single tap from the home screen
- FR2: Contractor can enter customer name as free-form text without requiring a customer record or lookup
- FR3: Contractor can add line items with description, quantity, and unit price
- FR4: Contractor can dictate line items using device voice input as an alternative to typing
- FR5: Contractor can see a running total update in real time as line items are added or edited
- FR6: Contractor can remove or edit any line item before presenting to the customer
- FR7: Contractor can apply a saved template to pre-populate common line items (Phase 2)
- FR8: Contractor can add timestamped GPS-tagged photo evidence to a change order (Phase 2)

### Customer Signature Capture

- FR9: Customer can review the full change order summary (line items and total) on the contractor's device before signing
- FR10: Customer can sign with a finger on a full-screen signature canvas on the contractor's device
- FR11: System captures and embeds the signature image with a timestamp at the moment of signing
- FR12: Customer can decline to sign without creating a signed record
- FR13: System displays the consent statement "By signing, you agree to the work and pricing listed above" immediately above the signature canvas

### PDF Generation & Delivery

- FR14: System generates a branded PDF containing contractor name/company/logo, customer name, date, line items, grand total, signature image, timestamp, and change order number
- FR15: System generates the PDF entirely on-device within 5 seconds of signature capture, without requiring internet connectivity
- FR16: System emails the PDF to the customer's provided email address within 2 minutes of creation (or on reconnection if offline)
- FR17: System sends a copy of the PDF to the contractor's registered email address
- FR18: System logs delivery confirmation status for each email recipient
- FR19: Contractor can re-send a PDF from change order history if the original delivery failed

### Offline Mode

- FR20: Contractor can create, sign, and generate a PDF for a change order with zero internet connectivity
- FR21: System queues email delivery and Stripe payment links for execution when connectivity is restored
- FR22: System displays a persistent offline indicator when device has no connectivity
- FR23: System syncs all queued operations automatically when connectivity is restored without contractor intervention
- FR24: Offline-created change orders are indistinguishable from online-created ones in history and PDF output

### Payment Collection

- FR25: Contractor can initiate an optional Stripe payment link immediately after signature capture
- FR26: System opens the Stripe-hosted payment page in the device browser with the correct amount pre-populated
- FR27: Contractor can skip the payment step without affecting the signed CO record
- FR28: System records Stripe payment confirmation status in change order history when payment is completed (Phase 1 via webhook; full Stripe integration)

### Change Order History

- FR29: Contractor can view a chronological list of all change orders with date, customer name, total amount, and status
- FR30: Contractor can filter or search change order history by customer name, date range, or status
- FR31: Contractor can tap any historical change order to view the full PDF
- FR32: Contractor can re-send the PDF from any historical change order to any email address
- FR33: Change order status reflects: Draft / Signed / Sent / Collected

### User Profile & Account

- FR34: Contractor can configure company name, personal name, phone number, and logo displayed on all PDFs
- FR35: Contractor can connect a Stripe account to enable the "Collect Now" payment feature
- FR36: Contractor can connect a QuickBooks Online account (Phase 2 — team tier)
- FR37: System assigns sequential change order numbers automatically and displays them on PDFs
- FR38: Contractor can view account subscription status, billing date, and upgrade/downgrade options

### Team Management (Phase 2)

- FR39: Account owner can invite up to 4 additional team members (team plan)
- FR40: Each team member creates change orders under the team's company branding
- FR41: Account owner can view all change orders created by all team members in a unified history
- FR42: Account owner can deactivate a team member's access without deleting their CO history

### QuickBooks Online Integration (Phase 2)

- FR43: Contractor can connect QuickBooks Online via OAuth from the app settings
- FR44: System automatically creates a draft QBO invoice from each signed change order with correct line items, customer, and amount
- FR45: Contractor can view QBO sync status (synced / pending / failed) for each change order
- FR46: Contractor can manually trigger a QBO resync for any failed change order

## Non-Functional Requirements

### Performance

- Core flow completion (app-open to signature-captured) achieves <60 seconds on mid-range Android (Snapdragon 665 or equivalent)
- PDF generation completes in <5 seconds on-device for change orders with up to 20 line items
- Home screen and change order history load in <2 seconds from app-open on 4G or Wi-Fi
- Signature canvas renders input at 60fps with no perceptible input lag on devices from 2021 and later
- App launch-to-"New Change Order" tap-ready takes <3 seconds (cold start) on supported devices

### Security

- Signature images and PDFs stored with AES-256 encryption at rest on-device and in cloud storage
- All API traffic transmitted over TLS 1.3; certificate pinning on mobile clients
- PDFs stored in S3 with pre-signed URLs (time-limited access); never publicly accessible via direct URL
- Stripe payment processing handled entirely via Stripe-hosted checkout — app never touches raw card data; PCI scope: SAQ A
- Authentication tokens stored in device Keychain (iOS) / Keystore (Android); not in app-readable storage
- SHA-256 PDF integrity verification embedded in Phase 2: tamper-evident certificate allows parties to verify no post-signing modification

### Reliability

- Email delivery SLA: 99%+ of PDFs delivered within 2 minutes when online; queued deliveries complete within 5 minutes of reconnection for offline-created COs
- Offline sync: 99.9%+ of offline operations complete without data loss on reconnection
- Backend uptime target: 99.9% (email relay, PDF storage, QBO sync)
- Signed change order records are never deleted or modified post-signature; append-only storage model for completed COs

### Scalability

- Backend architecture supports 10,000+ simultaneous active contractors without performance degradation
- PDF generation is on-device — scales to unlimited concurrent users without backend capacity constraints
- Email delivery service (SendGrid/SES) scales automatically; no capacity planning required at MVP scale
- Database architecture supports multi-tenant isolation for team accounts without shared schema leakage

### Integration

- **Stripe:** Hosted checkout integration via Stripe Payment Links; Stripe webhook for payment confirmation; Stripe Connect for multi-contractor account management
- **QuickBooks Online (Phase 2):** OAuth 2.0 integration with QBO API v3; map CO line items to QBO invoice line items; handle QBO API rate limits gracefully with retry logic
- **Email delivery:** SendGrid or AWS SES; handle delivery failures with retry (3 attempts, exponential backoff) and permanent failure alerting to contractor dashboard
- **Future Jobber integration (Phase 3):** Jobber OAuth API for syncing signed COs as completed job records

### Accessibility

- Text sizes respect device system font size settings (Dynamic Type on iOS, Text Scaling on Android)
- Signature canvas supports both left-handed and right-handed signing without UI adjustment
- Color contrast meets WCAG AA minimum (4.5:1) for all primary text and UI elements
- Core flow is operable with single-hand thumb navigation on a 5-inch screen (the typical job-site posture)
