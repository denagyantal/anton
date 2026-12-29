---
stepsCompleted: ["step-01-init.md", "step-02-discovery.md", "step-02b-vision.md", "step-02c-executive-summary.md", "step-03-success.md", "step-04-journeys.md", "step-05-domain.md", "step-06-innovation.md", "step-07-project-type.md", "step-08-scoping.md", "step-09-functional.md", "step-10-nonfunctional.md", "step-11-polish.md", "step-12-complete.md"]
inputDocuments:
  - ideas/shortlisted/hvac-supply-house-warranty-rebate-credits-reconciliation.md
  - _bmad-output/planning-artifacts/market-research-hvac-warranty-rebate-credits.md
  - _bmad-output/planning-artifacts/brief-hvac-warranty-rebate-credits.md
workflowType: 'prd'
classification:
  projectType: saas_b2b
  domain: fintech_operations
  complexity: medium
  projectContext: greenfield
product_name: CreditsDesk
research_topic: hvac-warranty-rebate-credits
---

# Product Requirements Document — CreditsDesk

**Author:** Root (Automated BMAD Pipeline)
**Date:** 2026-12-29

---

## Executive Summary

HVAC contractors lose $8,000–$25,000 per truck annually in missed supply-house warranty credits — money already owed to them, sitting unreconciled in complex monthly distributor statements from Ferguson, Winsupply, and Johnstone Supply. No dedicated tool exists for this workflow at any price point accessible to the 1–25 truck segment that represents the majority of the market.

**CreditsDesk** is a browser-based reconciliation tool that parses HVAC supply-house statements (PDF or CSV upload) entirely client-side — zero server storage, zero data breach risk — and delivers a 10-minute reconciliation workflow that finds what the supply house owes you and exports it directly to QuickBooks Online. The core loop is intentionally simple: upload a statement, review flagged credits, export a QBO-ready Vendor Credit CSV. No API integrations, no distributor logins, no setup.

The go-to-market is a Lifetime Deal on AppSumo ($79 single location / $129 multi-location), targeting the 15,000–30,000 HVAC shops large enough to have meaningful statement volume but too small to have dedicated AP staff. The only direct competitor (Hopscotch AP Profit Shield, $299/month, launched December 4, 2026) is priced 4× above the LTD threshold and lacks Winsupply support and direct QBO CSV import. The LTD window is open and time-sensitive.

### What Makes This Special

Three compounding differentiators separate CreditsDesk from the nascent competition:

**1. Client-Side Privacy Architecture.** Supply-house statements contain sensitive pricing agreements and vendor relationships. CreditsDesk runs entirely in the browser — no file ever touches a server. This is both a technical moat and the primary marketing hook: "Your statements never leave your browser." It eliminates the #1 objection of privacy-conscious HVAC owners and cannot be easily replicated by server-side competitors without a full re-architecture.

**2. Winsupply Coverage.** Hopscotch explicitly does not support Winsupply, which is aggressively expanding in 2026. CreditsDesk launches with Winsupply as a headline distributor, capturing a growing customer segment that the only existing competitor ignores.

**3. Direct QBO Vendor Credit CSV Import.** Hopscotch generates "AP email drafts." CreditsDesk generates importable Vendor Credit CSVs that QuickBooks Online accepts directly under Expenses → Vendors → Import. This completes the end-to-end workflow — from statement upload to QuickBooks reconciliation — without a single manual re-entry step.

## Project Classification

- **Project Type:** SaaS B2B — browser-based tool serving small-business back-office users
- **Domain:** Financial operations tool for the HVAC trade contractor market
- **Complexity:** Medium — financial data handling, privacy requirements, format-specific parsing engine, QBO export compatibility
- **Project Context:** Greenfield — no existing codebase; first-to-market at LTD pricing in this specific niche
- **Primary Architecture:** Client-side only (no server-side data processing); static hosting; license-key validation for access control

---

## Success Criteria

### User Success

**Primary — Credits Found Per User**
The core value delivered is financial recovery. A successful user finds real money in their first session.
- Target: Average $2,500+ in flagged credits per user in first month of use
- Measurement: Anonymized/aggregated sum of credits flagged per session
- Aha moment: User sees "$3,200 in flagged credits" on the dashboard within 5 minutes of uploading their actual statement

**Secondary — Time-to-First-Value**
If the first statement upload doesn't produce visible credits quickly, users abandon before they see the value.
- Target: < 5 minutes from first PDF/CSV upload to seeing flagged credits on dashboard
- Measurement: Session timing (upload event to dashboard render event)

**Tertiary — Monthly Active Usage**
Habit formation bridges the LTD purchase to subscription upgrade behavior.
- Target: 60%+ of LTD users upload at least one statement per month within 90 days of purchase
- Measurement: Monthly upload count per licensed user

**Quaternary — QBO Export Completion Rate**
The QBO export is the terminal action connecting found credits to actual money recovery. Low export rate means users are finding credits but not capturing them.
- Target: 70%+ of statement sessions result in a QBO CSV export
- Measurement: Export button click event per session

### Business Success

**Month 3 Targets:**
- AppSumo LTD buyers: 500 (revenue ~$44,500)
- Average credits found per user in first session: $2,500+
- AppSumo rating: 4.5+ stars from first 50 reviews
- Distributor formats supported: 4 (Ferguson, Johnstone, Winsupply, Baker)
- NPS (Day 30 survey): 50+

**Month 12 Targets:**
- Total LTD buyers (AppSumo + direct): 1,500
- Monthly recurring subscribers: 300 at $29/month avg = $8,700 MRR
- Total revenue: $135,000+
- Distributor formats supported: 7
- Average credits found per user per year: $5,000+
- Monthly subscriber churn: <5%/month

**Leading Indicator:**
AppSumo "Will Buy" ratings in the first 72 hours of launch — the strongest early predictor of total LTD deal performance on the platform.

### Technical Success

- Parser correctly identifies warranty credits, short-pays, and duplicate RMAs across at least 3 real-world Ferguson and Winsupply statement formats before launch
- QBO CSV export passes QuickBooks Online import validation with zero format errors
- Full demo flow completes in < 60 seconds in a cold browser session
- Zero network requests containing statement data confirmed via browser network inspection
- Statement processing completes in < 3 seconds for a standard 50-line statement on a modern laptop

### Measurable Outcomes

| KPI | Month 3 Target | Month 12 Target |
|-----|---------------|----------------|
| AppSumo LTD buyers | 500 | 1,500 |
| Monthly recurring subscribers | 50 | 300 |
| MRR | $1,450 | $8,700 |
| Total revenue | $44,500 | $135,000 |
| Avg credits flagged per session | $2,500 | $5,000 |
| Time-to-first-value | < 5 min | < 3 min |
| Statement upload → QBO export rate | 65% | 75% |
| AppSumo rating | 4.5+ | 4.7+ |
| Monthly active users (of LTD buyers) | 55% | 65% |
| Distributor formats | 4 | 7 |

---

## Product Scope

### MVP — Minimum Viable Product

The MVP delivers exactly one core loop flawlessly: upload a supply-house statement → see what money you're owed → export it to QuickBooks. Every MVP feature serves this loop.

**Core MVP Capabilities:**
- PDF and CSV statement upload (drag-and-drop or file picker), client-side only
- Distributor format auto-detection: Ferguson, Johnstone Supply, Winsupply at launch
- Credit detection engine: warranty credits, short-pays, duplicate RMAs, price-creep alerts, overdue returns
- Reconciliation dashboard with sortable line-item table, status filters, and summary header
- RMA-to-PO matching via manual mapping table and CSV import of open PO list
- QBO-ready Vendor Credit CSV export (pre-populated from flagged credits)
- Dispute email draft export (pre-formatted email body with claim details)
- Demo mode with pre-loaded sanitized Ferguson statement (no login required)
- License key validation for tool access (AppSumo or Stripe-issued keys)
- Confidence scoring on each flagged item (high/medium/low)

**MVP Validation Gates:**
- Gate 1 (Week 2): Parser passes test suite on 3+ real Ferguson/Winsupply formats; QBO CSV validated; demo loads in < 60s cold
- Gate 2 (Month 2): 100 LTD buyers in 2 weeks of AppSumo launch; ≥4.0 rating; 3+ testimonials with specific dollar amounts
- Gate 3 (Month 3): 500 LTD buyers; 10%+ expressing subscription interest; avg credits flagged $2,000+/user

### Growth Features (Post-MVP)

Planned for Months 4–9 (subscription tier unlock):
- Multi-month trend dashboard: month-over-month credits found, price-creep trends, aging credits by distributor
- Additional distributor formats: Baker Distributing, Carrier Enterprise, Lennox (demand-ranked post-launch)
- ServiceTitan CSV import for RMA-to-job matching (via ServiceTitan export, not API)
- Monthly statement reminder email alerts
- Cross-statement duplicate detection (same RMA across consecutive monthly statements)
- Referral program ("refer an HVAC shop owner, get 1 month free")
- Subscription tier at $29/month unlocking trend dashboard and historical local storage

### Vision (Future)

Months 10–24:
- Electrical distributor statement support (Graybar, Rexel, WESCO, Platt Electric) — "ElecCredits" landing page
- Plumbing distributor formats (Ferguson plumbing, Reece Group, Hajoca) — "PlumbCredits" landing page
- Unified "TradeCredits" platform with per-trade landing pages and shared parser engine
- ACCA/PHCC association bulk license partnerships
- Distributor portal OAuth integrations for automated statement pulls (Phase 3 MVP)
- Manufacturer rebate pipeline tracker (Carrier, Trane, Lennox rebate programs) as adjacent product

**Explicitly Out of Scope for MVP:**
Distributor API/OAuth integrations; multi-user/team accounts; manufacturer warranty claim tracking (WarrantyCatch handles this); mobile app; automated email sending; Baker/Carrier Enterprise formats; electrical/plumbing formats; rebate pipeline tracker; automated cross-month deduplication; historical trend reporting.

---

## User Journeys

### Journey 1: Mike — The 10-Truck Independent Owner (Primary Happy Path)

**Opening Scene:** It's the 5th of the month. Mike is at his desk after a full day on the road. His Ferguson statement arrived yesterday — a 12-page PDF with 180 line items. His wife Sarah handles QuickBooks but neither of them has 2 hours to reconcile it properly. Last month they found a credit three days before it expired; the month before that, a $600 warranty credit sat unnoticed until his Ferguson rep mentioned it at a branch visit.

Mike heard about CreditsDesk from a Facebook post in "HVAC Business Owners Network" — someone posted a screenshot showing $3,400 in Ferguson credits they didn't know they had. That screenshot convinced him.

**Rising Action:** Mike goes to creditsdesk.com. No login screen, no account form — just a drag-and-drop zone and "Try the demo" link. He watches the 90-second demo video. The demo shows a sanitized Ferguson statement getting parsed: 3 flagged credits totaling $2,241. He's convinced. He buys the $79 LTD on AppSumo, gets his license key by email, and enters it on the site.

He drags his actual Ferguson statement onto the upload zone. A progress indicator shows "Parsing statement…" for 2 seconds. Then: dashboard.

**Climax:** The dashboard header reads: **"4 credits flagged — $2,870 total"**
- Warranty credit: Part #HK61EA004 — $1,840 (overdue 47 days)
- Price-creep alert: Copper line sets — $312 above baseline
- Short-pay: RMA #FER-2026-1182 — $629 (invoice shows $850, credit shows $221)
- Duplicate RMA: #FER-2026-0891 — appeared on October and November statements

Mike screenshots the dashboard. He texts Sarah: "We left $2,870 on the table. Look at this."

**Resolution:** Sarah uses the QBO export button. CreditsDesk generates a Vendor Credit CSV pre-filled with vendor (Ferguson Supply), date (Nov 30), reference numbers, and amounts. She imports it into QuickBooks in 90 seconds. For the duplicate RMA, she uses the dispute email draft to send a formatted claim to their Ferguson account rep. Total time: 12 minutes. Total money recovered: $2,241 (the duplicate dispute is pending). Mike posts the dashboard screenshot to the HVAC Business Owners Facebook group with the caption: "Found $2,870 in Ferguson credits I didn't know I had. Took 10 minutes."

**Journey Requirements Revealed:** Upload flow with zero friction; dashboard summary header with dollar total; line-item table with credit type classification; QBO CSV export with pre-populated fields; dispute email draft generation; confidence indicators on flagged items; sharable dashboard screenshot-worthy layout.

---

### Journey 2: Karen — The AP Manager at a 25-Truck Regional Shop (Multi-Statement Power User)

**Opening Scene:** Karen manages AP/AR for a 25-truck HVAC and refrigeration company in Phoenix. She reconciles 6–8 supply house accounts monthly: Ferguson, Winsupply, Johnstone, and three regional distributors. Her current process is a master Excel spreadsheet, color-coded by distributor, that she maintains manually. She estimates she's recovering 60% of available credits — meaning she knows she's missing 40%.

She found CreditsDesk through HVAC-Talk.com after someone posted a comparison with Hopscotch. What caught her eye: Winsupply support (Hopscotch doesn't have it) and direct QBO CSV import (Hopscotch only does "email drafts," which still require manual QuickBooks entry).

**Rising Action:** Karen uploads her Winsupply statement first — that's always the most painful one because Winsupply's CSV format is inconsistent month to month. CreditsDesk auto-detects the format and parses it successfully. She uploads her Ferguson and Johnstone statements in sequence. Each parses in under 3 seconds.

She imports her open PO list as a CSV to populate the RMA-to-PO matching table. The system matches 14 of 17 RMAs automatically. Three remain unmatched — she manually enters the PO numbers from memory.

**Climax:** Across 3 statements, the dashboard shows $6,340 in flagged credits: $3,100 Ferguson, $1,980 Winsupply, $1,260 Johnstone. The Winsupply credits are ones she's been missing for months — no Ferguson-equivalent has this supplier in her tool (until now).

**Resolution:** Karen exports three separate QBO Vendor Credit CSVs (one per distributor) and imports them in a single QuickBooks session. Her Friday reconciliation task goes from 6–8 hours to 90 minutes. She flags two items as "disputed" rather than exporting them — a Johnstone credit she needs to verify before claiming. Those stay in dashboard view with "disputed" status for follow-up.

**Journey Requirements Revealed:** Multi-statement session within single browser session; distributor-scoped dashboard views; CSV import for PO list bulk matching; per-line "flag as disputed" action with status retention; multi-distributor QBO export (separate files or combined); session persistence within browser tab.

---

### Journey 3: Dave — The 2-Truck Owner-Operator (Latent Discovery Path)

**Opening Scene:** Dave is 55, runs a solo HVAC operation in rural Ohio with one part-time employee. He buys $65,000/year at Winsupply and hasn't heard of warranty credit reconciliation software. He does his own QuickBooks. His statement processing is: glance at the balance, pay the invoice, move on.

Dave sees a post in a Facebook group from Mike (the 10-truck owner from Journey 1) showing the $2,870 dashboard screenshot. He thinks "that can't be real." He clicks the link.

**Rising Action:** Dave lands on creditsdesk.com and immediately tries the demo — no login, no form. The demo runs with a pre-loaded statement. He sees $2,241 in credits flagged on a sanitized Ferguson statement. He thinks: "What if that's real on my Winsupply statement?"

He doesn't buy yet. He uploads his actual Winsupply statement to the demo (which accepts real files in addition to the pre-loaded sample). Credits are flagged immediately: $1,100 in warranty credits he's been ignoring and $280 in price-creep on refrigerant fittings.

**Climax:** Dave sees $1,380 he didn't know he had. The tool cost $79. He buys immediately.

**Resolution:** Dave has found $1,380 in his first 15 minutes. Over the next 6 months, he processes his Winsupply statement every month. His total annual recovery reaches $8,500 — more than 10× the LTD cost. He tells every HVAC contact he has about CreditsDesk.

**Journey Requirements Revealed:** Demo mode that accepts real file uploads (not just pre-loaded sample); zero-friction entry with no login requirement; immediate ROI demonstration on user's own data; compelling enough first-impression to convert a "this can't be real" skeptic.

---

### Journey 4: Karen's Friday Edge Case — Disputed Item Resolution (Error Path)

**Opening Scene:** Karen uploads a Johnstone statement where CreditsDesk flags a warranty credit for $1,850. The confidence indicator shows "medium" — the RMA number on the credit entry doesn't match any format in Johnstone's standard pattern. Karen suspects this might be a manual credit from a Johnstone rep rather than a standard warranty claim.

**Journey:** Karen clicks the credit line to expand details. She sees the raw parsed text that generated the flag — it's a manager override credit with an unusual prefix. She flags the item as "disputed" to remove it from the QBO export. She uses the "copy dispute text" button to get a pre-filled message, then manually edits it to ask Johnstone's branch manager to confirm the credit type before she claims it.

**Resolution:** Karen processes the remaining $3,100 in confirmed credits via QBO export. The disputed item sits in her "disputed" queue. The following week, the Johnstone manager confirms it's a valid credit with a corrected RMA number. Karen updates the status to "resolved" and adds it to that month's export.

**Journey Requirements Revealed:** Line-item confidence scoring with explanation; "disputed" status flag per item with queue view; dispute email pre-population with editable text; ability to process partial statement (export confirmed items, hold disputed items); status transitions (flagged → disputed → resolved); disputed queue persistent within session.

---

### Journey Requirements Summary

| Capability Area | Revealed By Journey |
|----------------|---------------------|
| Zero-friction upload (drag-and-drop, no login) | Mike (J1), Dave (J3) |
| Multi-distributor format support (Ferguson, Winsupply, Johnstone) | Mike (J1), Karen (J2) |
| Dashboard summary with dollar totals | Mike (J1), Karen (J2) |
| Line-item table with type classification and sortability | Mike (J1), Karen (J2) |
| QBO Vendor Credit CSV export (pre-populated) | Mike (J1), Karen (J2) |
| Dispute email draft generation | Mike (J1), Karen edge case (J4) |
| Demo mode with real file acceptance | Dave (J3) |
| RMA-to-PO matching via CSV import | Karen (J2) |
| Per-item confidence scoring | Karen edge case (J4) |
| Disputed item queue with status transitions | Karen edge case (J4) |
| License key validation | Mike (J1) |
| Multi-statement session | Karen (J2) |

---

## Domain-Specific Requirements

CreditsDesk operates at the intersection of financial data handling and B2B SaaS for a privacy-sensitive trade contractor market. Domain complexity is **medium** — no HIPAA/PCI-DSS regulatory burden, but significant privacy expectations and data format variability.

### Privacy & Data Handling

HVAC contractors treat supply-house statements as sensitive business documents — they contain negotiated pricing, vendor rebate terms, and competitive purchasing data that they would not share with any cloud service. Privacy expectations in this market are high and have been reinforced by negative experiences with cloud software breaches in adjacent industries.

**Requirements:**
- All statement processing must occur in the browser via client-side JavaScript (PDF.js or equivalent for PDF parsing; native CSV parsing)
- Zero network requests may contain statement file content or parsed line-item data
- No server-side storage of statement content, parsed results, or individual credit line items
- License key validation is the only server-side call and must contain only the license key hash — no user data
- Privacy architecture must be verifiable by technically sophisticated users (browser DevTools Network tab must show zero data-containing requests during parsing)
- Marketing must accurately represent client-side architecture: "Your statements never leave your browser" is a binding promise, not a marketing claim

### Financial Data Accuracy

Errors in flagged credits create two failure modes: false positives (user claims a credit that isn't real, creating a dispute with their supply house) and false negatives (missed credits that remain unclaimed). False positives are more damaging to user trust.

**Requirements:**
- Confidence scoring on every flagged item (high/medium/low) based on signal strength and format match quality
- Confidence algorithm must be transparent: users must be able to see which signals drove the confidence score
- Disputed status is available on any line item regardless of confidence level — user judgment overrides algorithmic classification
- Parsing engine must gracefully handle format variations within a distributor's statement history (e.g., Winsupply CSV format changes)
- When a line item cannot be classified with confidence, it must surface as "unclassified — manual review" rather than being silently dropped

### Format Compatibility & Versioning

Supply-house statement formats change without notice. A format update can break the parser and prevent users from processing their statements until a fix ships.

**Requirements:**
- Parser architecture must support format version detection (detect which version of a distributor's format is being processed)
- Manual column mapping UI for unrecognized formats — users can define column mappings for edge cases without waiting for a parser update
- Format compatibility reports: when a statement is uploaded and auto-detection fails, the error message must guide the user to either use manual mapping or submit the format for addition to the next parser update
- Parser versioning: each distributor format has a version number trackable in the codebase

### QuickBooks Online Compatibility

The QBO Vendor Credit CSV import format is the terminal action connecting found credits to actual money recovery. Any deviation from QBO's expected format breaks the entire workflow value proposition.

**Requirements:**
- QBO export format must match the exact column structure accepted by QuickBooks Online Expenses → Vendors → Import
- Required columns: Vendor, Date, Ref No, Account, Description, Amount
- Date format must match QBO's expected format (MM/DD/YYYY)
- Amount must be positive (vendor credits are entered as positive amounts in QBO's import format)
- Export file naming convention: `creditsdesk-export-{distributor}-{YYYY-MM-DD}.csv`
- Export validation: before download, validate that all required QBO fields are populated and no line items have null amounts

---

## Innovation & Novel Patterns

### Detected Innovation Areas

CreditsDesk occupies a novel intersection: applying client-side PDF/CSV parsing to a B2B financial reconciliation workflow that has never had dedicated tooling. The innovation is not in a single technology but in the combination:

**1. Browser-Native Financial Document Processing**
Running a document parsing and reconciliation engine entirely in the browser — with zero server involvement for data processing — is unusual for B2B financial tools. Most competitors assume server-side processing is necessary for document parsing at scale. CreditsDesk proves this assumption wrong, using PDF.js and browser-native CSV parsing to deliver full parsing capability in a static web app. This is not merely an architectural choice; it is the product's primary trust signal.

**2. Format Pattern Library as a Competitive Moat**
Each supported distributor format represents engineering investment in reverse-engineering statement layouts, testing against real-world statement variations, and building parser rules. The more distributor formats CreditsDesk supports, the more valuable it becomes and the harder it is to displace — a classic data/knowledge network effect that doesn't require a large user base to accumulate.

**3. First-to-LTD in a Forming Category**
The AppSumo LTD positioning at the moment a category is first forming is a recognized innovation in B2B SaaS distribution. Hopscotch has validated the problem exists (by building a $299/month solution to it). CreditsDesk is first to validate it at a price point that removes the "is this worth it this month?" decision. This is a distribution innovation with long-lasting brand effects in a niche market.

### Market Context

Hopscotch AP Profit Shield (hopscotchbuilt.com/scanner/) launched December 4, 2026 — 25 days ago at time of this PRD. Their HN Show HN post received 2 points, confirming the category is nascent and not yet viral. This is the optimal window: the problem is proven (a funded team built a $299/month solution), but the mass-market LTD product that makes it accessible to every 2–25 truck shop does not yet exist.

### Validation Approach

The primary innovation risk is parser accuracy: if the parser produces enough false positives, users will distrust the tool entirely and churn before the LTD pays for itself.

**Validation Protocol:**
- Collect 10–15 real statement samples (Ferguson, Winsupply, Johnstone) from beta users before AppSumo launch
- Test parser against all samples; target 95%+ precision (flagged items are real credits) even at the cost of recall (some real credits may be missed initially)
- Ship with explicit "medium/low confidence" labels to set accuracy expectations
- Include "report a parsing error" feedback mechanism in the tool — user feedback on false positives is the primary mechanism for iterating the parser

---

## SaaS B2B Specific Requirements

### Product Overview

CreditsDesk is a single-purpose B2B SaaS tool serving the back-office function of HVAC trade contractor businesses. It is used by owners, office managers, and AP staff — not field technicians. The primary deployment context is a desktop or laptop browser during scheduled back-office time (Friday afternoons, monthly reconciliation sessions).

The product is intentionally narrow: it does one thing (supply-house statement reconciliation) better than any alternative. Scope discipline is a product design principle, not just an MVP constraint.

### Technical Architecture

**Client-Side Architecture (Critical Constraint):**
- All statement parsing runs in-browser via JavaScript
- No statement data is transmitted over the network
- Static hosting (Netlify, Vercel, or equivalent) is sufficient — no server-side compute required for core functionality
- License key validation is the only server-side dependency — a simple serverless function validates key format and returns valid/invalid

**Browser Compatibility:**
- Target: Chrome 110+, Firefox 110+, Safari 16+, Edge 110+ (covers 95%+ of desktop business users)
- No mobile browser support required for MVP (office managers use desktop/laptop for AP tasks)
- JavaScript must be enabled (this is not negotiable for client-side parsing — user is informed at load)

**PDF Parsing:**
- Use PDF.js (Mozilla's open-source PDF parsing library) for browser-native PDF text extraction
- Text extraction must handle multi-column layouts common in distributor statements
- Table detection via positional analysis of text nodes (not OCR — distributor PDFs are text-based, not scanned images)

**CSV Parsing:**
- Use Papa Parse or equivalent for browser-native CSV parsing
- Support semicolon and comma delimiters (Winsupply uses semicolon-delimited CSVs)
- Encoding: UTF-8 with BOM support (Windows-generated CSVs from distributor portals often include BOM)

**Local Storage:**
- PO mapping table persists to browser localStorage between sessions
- Disputed item status persists to browser localStorage within session
- No statement content is persisted to localStorage — only user-defined mappings and status flags

### Multi-Tenancy & Access Control

CreditsDesk is a single-user tool at MVP. Multi-location support is delivery scope, not technical multi-tenancy.

**License Key Model:**
- AppSumo-issued license keys activate the tool for a single user
- Multi-location LTD tier ($129) uses the same license key across multiple browser sessions (no per-session restriction)
- License key validation: client sends key hash to serverless validator; receives `{valid: true, tier: "single|multi"}` response
- License keys do not expire for LTD purchasers
- Monthly subscribers receive time-limited keys regenerated via Stripe webhook on renewal

**Access Control:**
- No user accounts, passwords, or session management required
- License key is entered once and stored in browser localStorage
- "Remove license key" option clears localStorage for account transfer scenarios

### Integration Requirements

**QuickBooks Online:**
- QBO Vendor Credit CSV import is the primary integration surface
- Format compatibility must be maintained against QBO's current import specification
- No QBO API integration required or planned for MVP — file-based export is intentional

**AppSumo:**
- AppSumo partner dashboard provides license key issuance and tracking
- No server-side AppSumo API integration required; license key validation is standalone

**Stripe (for direct site sales):**
- Stripe Checkout handles payment on the direct-sale landing page
- Post-payment webhook triggers license key generation and delivery by email
- Stripe integration is out of scope for MVP AppSumo launch (AppSumo handles payment)

### Permission Matrix

| User Type | Upload Statement | View Dashboard | Export QBO CSV | Edit PO Mapping | License Management |
|-----------|-----------------|----------------|----------------|-----------------|-------------------|
| Demo (no key) | ✅ (demo only) | ✅ (demo only) | ❌ | ❌ | ❌ |
| LTD — Single Location | ✅ | ✅ | ✅ | ✅ | View only |
| LTD — Multi-Location | ✅ | ✅ | ✅ | ✅ | View only |
| Monthly — Solo | ✅ | ✅ | ✅ | ✅ | View only |
| Monthly — Multi | ✅ | ✅ | ✅ | ✅ | View only |

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP — the product ships when it reliably solves the core problem (find missed supply-house credits and export them to QuickBooks) for the most common distributor formats. No feature is included unless it serves this core loop.

**Resource Requirements:** 1 developer, 2–4 weeks, with beta statement samples collected from 5–10 HVAC contacts in Week 1.

**MVP Philosophy Principle:** Build for the user who has never heard of CreditsDesk and is uploading their first statement. Every step of that journey must be frictionless, fast, and produce a visible dollar amount. Everything else can wait.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Mike's happy path: upload → parse → see credits → export to QBO (Journey 1)
- Dave's discovery path: demo → try real file → see credits → buy (Journey 3)
- Karen's multi-statement session: upload multiple → export per distributor (Journey 2, partial)

**Must-Have Capabilities:**
- PDF and CSV upload (drag-and-drop + file picker), client-side only
- Auto-detection: Ferguson (PDF + CSV), Johnstone (PDF), Winsupply (CSV)
- Manual column mapping UI for unrecognized formats
- Credit detection: warranty credits, short-pays, duplicate RMAs, price-creep alerts, overdue returns
- Confidence scoring per item (high/medium/low) with explanation tooltip
- Reconciliation dashboard: summary header, sortable line-item table, status filters
- RMA-to-PO matching: manual table + CSV import of open PO list
- QBO Vendor Credit CSV export (pre-populated, selective)
- Dispute email draft copy-to-clipboard
- Demo mode: pre-loaded sanitized Ferguson statement + accepts real file upload
- License key entry and localStorage persistence
- Serverless license key validation endpoint

### Post-MVP Features

**Phase 2 (Months 4–9) — Subscription Growth Features:**
- Multi-month trend dashboard (month-over-month credit recovery analysis)
- Baker Distributing, Carrier Enterprise, Lennox format support
- Cross-statement duplicate detection (same RMA on consecutive months)
- Statement reminder email notifications
- ServiceTitan open PO CSV import mapping
- Referral program mechanics
- $29/month subscription tier with Stripe integration

**Phase 3 (Months 10–24) — Trade Vertical Expansion:**
- Electrical distributor formats (Graybar, Rexel, WESCO)
- "ElecCredits" and "PlumbCredits" landing pages with shared parser engine
- Distributor portal OAuth for automated statement pulls
- ACCA/PHCC association licensing
- Manufacturer rebate pipeline tracker (adjacent product)

### Risk Mitigation Strategy

**Technical Risks:**
- *Parser accuracy on format variations:* Mitigate by collecting 10–15 real statement samples before launch; build column-mapping UI as a parser failure fallback; ship with confidence scoring to manage expectations
- *QBO format compatibility:* Mitigate by testing export file against an actual QBO sandbox account before launch; document the QBO import path step-by-step in onboarding
- *PDF.js limitations on complex layouts:* Mitigate by testing against real statements early; fall back to manual column mapping for edge-case layouts

**Market Risks:**
- *Hopscotch launches AppSumo LTD before CreditsDesk:* Winsupply coverage and QBO CSV import remain valid differentiators even if Hopscotch goes LTD; execute pricing strategy in parallel regardless
- *AppSumo launch underperforms (<100 buyers in 2 weeks):* Diagnose landing page copy, demo quality, ROI calculator messaging before pivoting product; break-even is 7 customers, so any traction is ROI-positive

**Resource Risks:**
- *Single developer bandwidth:* Scope MVP ruthlessly; Baker/Carrier Enterprise formats deferred to post-launch based on user demand signals; Stripe integration deferred to Phase 2

---

## Functional Requirements

### Document Upload & Format Handling

- FR1: Users can upload a supply-house statement as a PDF or CSV file via drag-and-drop or file picker
- FR2: Users can upload a statement without creating an account or entering a license key (demo mode)
- FR3: The system can automatically detect the distributor format (Ferguson, Johnstone, Winsupply) from an uploaded file
- FR4: Users can manually specify column mappings when the system cannot auto-detect the distributor format
- FR5: Users can receive a clear error message with guidance when a statement format is unrecognized
- FR6: The system can process a standard 50-line statement within 3 seconds in the browser
- FR7: The system can parse multiple statements in a single session without page reload

### Credit Detection & Analysis

- FR8: The system can identify warranty credit line items in a parsed statement
- FR9: The system can identify short-pay discrepancies (invoice amount vs. credit amount)
- FR10: The system can detect duplicate RMA numbers within a single statement or across multiple statements uploaded in the same session
- FR11: The system can flag price-creep on a SKU (unit price exceeds historical baseline from prior uploads by more than 3%)
- FR12: The system can flag overdue warranty credits (pending more than 30 days based on statement date)
- FR13: The system can assign a confidence score (high/medium/low) to each flagged item
- FR14: Users can view the specific signals that produced each confidence score

### Reconciliation Dashboard

- FR15: Users can view a summary header showing total flagged items and total dollar amount for the current session
- FR16: Users can view all flagged items in a sortable line-item table
- FR17: Users can sort the line-item table by credit type, amount, age, and confidence level
- FR18: Users can filter the line-item table by status (all, needs action, disputed, resolved)
- FR19: Users can expand any line item to view the raw parsed text that generated the flag
- FR20: Users can view a per-statement confidence score reflecting overall parse success rate

### RMA-to-PO Matching

- FR21: Users can manually enter RMA-to-PO number mappings in a persistent mapping table
- FR22: Users can import an open PO list as a CSV to bulk-populate the RMA-to-PO mapping table
- FR23: The system can automatically match RMA numbers from the statement against the user's mapping table
- FR24: Users can view the match status of each RMA (matched / unmatched / disputed)
- FR25: Users can receive an alert for RMA numbers on a statement with no corresponding PO in the mapping table

### Export & Dispute Management

- FR26: Users can export a QuickBooks Online-compatible Vendor Credit CSV from flagged credits
- FR27: Users can selectively deselect line items before export (exclude disputed or uncertain credits)
- FR28: Users can export separate QBO CSV files per distributor when multiple statements are processed in one session
- FR29: Users can generate a pre-formatted dispute email body for any flagged item
- FR30: Users can copy the dispute email body to clipboard with a single click
- FR31: Users can flag any line item as "disputed" to remove it from the QBO export queue
- FR32: Users can transition a flagged item through status states: flagged → disputed → resolved
- FR33: Users can export only "confirmed" items while holding "disputed" items for follow-up

### Demo Mode

- FR34: Users can access a full demo with a pre-loaded sanitized Ferguson statement without entering a license key
- FR35: Users can upload their own real statement file during the demo session (not restricted to pre-loaded sample)
- FR36: The demo mode presents the same dashboard and export interface as the licensed version
- FR37: The demo mode disables QBO CSV export (download blocked until license key entered)
- FR38: Users can see a "Get CreditsDesk — $79 LTD" CTA prominently after the demo finds credits

### Access Control & Licensing

- FR39: Users can enter a license key to unlock full tool access including QBO export
- FR40: The system can validate a license key against a serverless validation endpoint
- FR41: The system can persist a validated license key in browser localStorage for returning sessions
- FR42: Users can remove a stored license key from browser localStorage
- FR43: The system can distinguish between single-location and multi-location license tiers
- FR44: Monthly subscription license keys can expire and prompt users to re-enter a renewed key

---

## Non-Functional Requirements

### Performance

Statement parsing is the core user interaction. Slow parsing breaks the product's key promise of "10-minute reconciliation."

- Statement processing time: < 3 seconds for a standard 50-line distributor statement on hardware from 2020 or newer
- Dashboard render time: < 500ms after parsing completes
- Demo load time: < 60 seconds cold browser session (first visit, no cache)
- File upload acceptance: statements up to 10MB supported without degradation (covers the largest realistic distributor PDFs)
- Price-creep detection: comparison against stored baselines must complete within parsing time budget (< 3s total)

### Security

CreditsDesk's core security requirement is a marketing promise that must be technically enforced: statement data never leaves the browser.

- Zero network requests containing statement content, parsed line items, or extracted financial data — verified by network inspection at any point during parsing and viewing
- License key transmitted as a one-way hash only; original key is never sent to any server
- localStorage content (PO mapping, license key) must not contain raw statement data
- Content Security Policy (CSP) header configured to block any unexpected external data destinations
- No third-party analytics scripts may receive page-event data tied to statement content (e.g., no event tracking on specific credit amounts)
- Dependency audit before launch: all third-party JS libraries (PDF.js, Papa Parse, etc.) must be version-pinned and integrity-checked via Subresource Integrity (SRI) attributes

### Reliability

- Uptime target: 99.5% monthly (static hosting + serverless validator — achievable on Netlify/Vercel without custom SLA)
- Parser must handle malformed or partially corrupt statement files gracefully — return a parse error with guidance, never crash the browser tab
- License validation endpoint must respond within 2 seconds; timeout handled gracefully (tool remains in demo mode, user is prompted to retry)
- localStorage quota exceeded: handled gracefully with notification to user (clear mapping table option presented)

### Accessibility

CreditsDesk serves a business back-office user base. Full WCAG 2.1 AA compliance is not required for MVP, but baseline accessibility is required to avoid excluding users with common assistive needs.

- All interactive elements (buttons, file upload, table headers, sort controls) must be keyboard-navigable
- Color is never the sole indicator of status — confidence scores and item status must have text labels alongside color coding
- File upload drop zone must be operable without a mouse (keyboard-triggered file picker fallback)
- Minimum font size 14px for all table content (AP/AR users are often in the 40–60 age range; small text is an adoption barrier)

### Integration Compatibility

- QBO Vendor Credit CSV export format must remain compatible with QuickBooks Online's import specification (tested against QBO sandbox before each release that touches export logic)
- AppSumo license key format must be validated to the exact format AppSumo issues (regex validation before server-side call)
- Papa Parse and PDF.js versions must be pinned and tested before upgrades (parser correctness depends on parsing library behavior)

---

## Competitive Positioning Summary

| Capability | CreditsDesk MVP | Hopscotch AP Profit Shield | Manual/Excel |
|-----------|----------------|--------------------------|-------------|
| Supply-house statement parsing | ✅ | ✅ | ❌ |
| Ferguson support | ✅ | ✅ | — |
| **Winsupply support** | **✅** | **❌** | — |
| Johnstone support | ✅ | ✅ | — |
| Client-side only (no server upload) | ✅ | ✅ | ✅ |
| **QBO CSV direct import** | **✅** | **❌** (email drafts only) | ❌ |
| Price-creep detection | ✅ | ✅ | ❌ |
| Duplicate RMA detection | ✅ | ✅ | ❌ |
| **LTD pricing** | **$79–$129** | **None** | Free |
| Monthly cost | $19–$39 | $299 | $0 (time cost only) |
| AppSumo launch | ✅ (planned) | ❌ | — |

---

## Go-to-Market Summary

**Launch Sequence:**
1. Week 1–2: Beta statement collection (5–10 HVAC contacts); parser accuracy validation
2. Week 3–4: MVP build complete; demo video recorded; landing page live
3. Month 2: AppSumo submission + trade community soft launch (r/HVAC, HVAC-Talk, Facebook groups)
4. Month 2–3: AppSumo deal live; target 500 LTD buyers; collect testimonials with real dollar amounts

**Pricing:**
| Tier | Price | Includes |
|------|-------|---------|
| LTD — Single Location | $79 (AppSumo) | Unlimited statements, 1 company, all current formats |
| LTD — Multi-Location | $129 (AppSumo) | Up to 3 locations, all current formats |
| Monthly — Solo | $19/month | Same as LTD Single + email alerts |
| Monthly — Multi | $39/month | Up to 3 locations + trend dashboard |
| Direct Site LTD | $89 / $139 | AppSumo discount positioning |

**Break-even:** 7 LTD customers. Any AppSumo traction is ROI-positive from day 1.

---

*PRD created: 2026-12-29*
*Author: Root (Automated BMAD Pipeline)*
*Source brief: _bmad-output/planning-artifacts/brief-hvac-warranty-rebate-credits.md*
*Next step: Architecture → Epics & Stories → Sprint Planning → Dev Implementation*
