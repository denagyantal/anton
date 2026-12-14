---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/craft-brewery-inventory-ttb-compliance.md
  - _bmad-output/planning-artifacts/market-research-craft-brewery-management.md (referenced in brief)
  - _bmad-output/planning-artifacts/product-brief-craft-brewery-management.md
workflowType: 'prd'
date: '2026-12-14'
author: Root
project_name: 'BrewCompliant — Craft Brewery Inventory & TTB Compliance'
classification:
  projectType: saas_b2b
  domain: regulated_manufacturing
  complexity: high
  projectContext: greenfield
---

# Product Requirements Document — BrewCompliant

**Author:** Root
**Date:** 2026-12-14

## Executive Summary

BrewCompliant is a TTB-first brewery management SaaS for the 5,000+ US nano and micro-breweries currently operating on spreadsheets, paper logs, and QuickBooks hacks. Every licensed US brewery must file a Brewer's Report of Operations (Form 5130.9) with the Alcohol and Tobacco Tax and Trade Bureau — a federal legal requirement. No affordable, easy-to-use tool auto-generates this report from daily batch records. The result: owners spend 2–4 hours monthly on manual compliance work and lose an average of $12,000/year to poor inventory tracking.

Ekos, the dominant affordable solution, starts at $289/month ($3,468/year) — prohibitively expensive for nano breweries with $100K–$500K annual revenue. BrewLedger ($49.99/month, launched 2025) is the closest affordable alternative but lacks brand recognition, case studies, and community distribution. BarBrain's confirmed €50K MRR at 1,000+ paying beverage businesses (December 2026) validates the business model and price-point for this sub-vertical.

BrewCompliant targets the **$79/month** sweet spot — 73% less than Ekos, feature-superior to BrewLedger — and launches with a founding-member **$349 lifetime deal** via direct craft-community distribution (state guild events, r/TheBrewery, Brewbound). The TTB compliance automation wedge creates federal-mandate-driven stickiness: once a brewery's batch records live in BrewCompliant, switching means reconstructing months of compliance history.

### What Makes This Special

1. **TTB accuracy guarantee** — No competitor makes an explicit compliance guarantee. First-mover trust moat, validated by compliance professional review of Form 5130.9 logic before launch. Directly eliminates the "am I filing the right numbers?" anxiety that every nano brewery owner experiences monthly.
2. **Sub-30-minute onboarding** — Guided setup creates the first TTB report preview during onboarding itself. Competing tools require weeks of implementation or months of data entry before compliance value materializes.
3. **Offline-first PWA** — Cellar operations occur in refrigerated rooms with poor WiFi. Full batch logging works offline and syncs on reconnection. Only BrewLedger has partial offline support; BrewCompliant matches and extends it with tank-side UX optimized for one-handed cold-room use.
4. **Transparent flat-rate pricing** — $79/month, no add-ons, no production volume gates. Directly contrasts with Ekos's add-on fatigue (+$75/mo keg tracking, +$20/mo lot tracking, +$50/mo QuickBooks).
5. **Recipe costing with live ingredient prices** — Real-time COGS per batch as ingredient costs change. Addresses the $12K/year average inventory loss not via inventory counting alone, but via accurate cost intelligence. No competitor delivers this at the nano/micro tier.
6. **"$349 once vs. $3,468/year Ekos" pitch** — The founding member LTD is immediately compelling to any nano brewery owner. Pricing proposition requires no explanation.

## Project Classification

- **Project Type:** SaaS B2B — multi-tenant web application with offline-first Progressive Web App
- **Domain:** Regulated manufacturing — federal alcohol excise tax compliance (TTB), production tracking, ingredient inventory
- **Complexity:** High — federal regulatory reporting (TTB Form 5130.9), offline-first mobile sync, multi-stage batch state machine, lot-level ingredient traceability, recipe costing with dynamic pricing
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

| Metric | Target | Measurement |
|--------|--------|-------------|
| Time-to-first-TTB-report | Under 60 minutes from signup | Product analytics: signup → first TTB report preview |
| TTB filing time reduction | From avg 3 hours → under 30 minutes | 90-day user survey |
| Onboarding completion | >70% complete first full batch log within 7 days without contacting support | Product analytics |
| Inventory ordering error reduction | Self-reported reduction in over-purchasing incidents | Customer interview at 90 days |
| COGS accuracy | Users report batch COGS within 5% of actual cost | Product calculation vs. user verification |
| Mobile adoption | >30% of batch logs submitted from mobile device | Product analytics session data |
| Weekly active usage | >60% of paying users log at least 1 batch per week | Product analytics |

### Business Success

| Metric | 60-Day Target (LTD launch) | 12-Month Target |
|--------|---------------------------|-----------------|
| Founding member LTD sales | 150 sales at $349 = $52,350 | — |
| Paying users (LTD + SaaS) | 150 | 250+ (127 SaaS at $79/mo) |
| MRR (SaaS subscribers only) | — | $10,000+ |
| Monthly churn | — | <5% after Month 3 |
| NPS | >40 from first 20 beta users | >50 from active users post-TTB filing |
| CAC | — | <$150 per paying customer |
| LTV:CAC ratio | — | >4:1 |
| Referral rate | — | >25% of new customers from peer recommendation |
| Public testimonials | 5 from beta | 15+ from recognizable regional breweries by Month 10 |
| Community mentions | — | 3+ unprompted on r/TheBrewery or Brewers Association forums within 60 days of launch |

### Technical Success

| Metric | Target |
|--------|--------|
| API response time (95th percentile) | <500ms under normal load |
| Offline sync reliability | Zero data loss on reconnection from cellar logging sessions |
| Application uptime | 99.9% during business hours |
| TTB report accuracy | 0 known TTB filing errors in first 6 months (monitored via support tickets + beta follow-up) |
| Onboarding support contact rate | <30% of new signups contact support before completing first batch log |

### Measurable Outcomes (Go/No-Go at Month 3)

- **Go:** >50 paying users + NPS >30 → proceed to SaaS pricing conversion and full launch campaign
- **No-Go:** <50 paying users → re-evaluate distribution strategy; survey Brewers Association members before continuing

---

## Product Scope

### MVP — Minimum Viable Product

The MVP solves two federally non-optional, universally painful problems: TTB compliance reporting and ingredient inventory tracking. These are the non-negotiable core. Everything else is deferred.

**Core User Journeys Supported:**
- Owner-operator logs a batch (recipe selection → actual ingredients → production stages → packaging)
- System auto-tracks ingredient inventory deductions and raises reorder alerts
- At period end, owner reviews auto-populated TTB Form 5130.9 and exports for filing
- Assistant brewer logs cellar entries (gravity, dry hop additions, tank moves) from mobile, offline

**Must-Have Capabilities:**
1. Recipe management: create/edit/clone recipes with ingredients, amounts, expected OG/FG; scale to any batch size; CSV import
2. Batch record creation and tracking: link to recipe, log actual ingredients and volumes, track 4 production stages (Brew Day → Fermentation → Conditioning → Packaging), log gravity readings and tank moves
3. Ingredient inventory: auto-deduct from batch logs, manual adjustments for deliveries and write-offs, reorder threshold alerts, basic lot number tracking per receipt
4. TTB Form 5130.9 auto-generation: accumulate production data by TTB production class, auto-populate all form sections (materials used, production volumes, tax-paid removals), taproom pour tracking, export as filled PDF, support monthly/quarterly/semi-monthly filers
5. Offline-first PWA: full batch logging offline, sync on reconnection, one-handed cellar UX, barcode scan for lot numbers
6. Recipe costing: per-ingredient cost tracking, auto COGS per batch, COGS per style over time, target margin calculator
7. TTB compliance professional verification of Form 5130.9 logic before launch (non-negotiable quality gate)
8. Founding member LTD billing at $349 one-time and subscription billing at $79/month

**MVP Success Criteria:**
- 100 paying users within 90 days of founding member launch
- 0 known TTB errors in first 6 months
- <5% monthly churn after Month 3
- NPS >40 from users who have filed at least one TTB report

### Growth Features (Phase 2: Months 7–12 post-launch)

- State excise tax report generation (California and Colorado first — highest brewery density)
- QuickBooks Online two-way integration (pull invoice data back for COGS accuracy, not just export)
- Automated ingredient pricing updates via supplier catalog integrations (BSG, MoreBeer)
- Advanced yield analytics: OG/FG efficiency trends, hop utilization by style, fermentation temperature correlation
- Keg fleet tracking: monitor keg locations, deposits owed, overdue returns
- Multi-user role permissions: owner, brewer, cellar operator access levels

### Vision (Phase 3: Year 2+)

- Distribution module: self-distribution route sheets, retailer accounts, delivery confirmations, state distributor reporting
- Sensory evaluation: forced-rank panel logging, quality trend tracking across batches
- Canadian market: SFCR compliance (Canadian federal reporting equivalent to TTB)
- Brewery benchmarking: aggregate anonymized yield and cost metrics; peer comparison
- API integration into craft beer marketplaces (Untappd for Business, BeerMenus) — real-time tap list from packaging records
- Brewery-to-brewery hop/grain spot market using inventory data to match surplus with demand

---

## User Journeys

### Journey 1: Marcus — Nano Brewery Owner Files His First Automated TTB Report

**Opening Scene:** Marcus, 42, runs a 7-barrel nano brewery in Colorado alone with part-time weekend help. It's the last Saturday of the month. He's dreading the next 3–4 hours: opening 11 spreadsheet tabs, re-calculating grain totals by hand, double-checking the numbers from his fermentation room paper log. He's filed late twice in 3 years because he second-guesses his own numbers.

A brewery friend posts on r/TheBrewery: *"Filed my TTB in 20 minutes last month — finally switched from Google Sheets."* Marcus clicks the link to BrewCompliant.

**Rising Action:** Marcus signs up and hits the guided onboarding flow. He enters his brewery name and TTB license number. The system asks him to import his main recipe via a CSV template — he exports his Google Sheet in 5 minutes. He creates his first batch, selecting the recipe and entering the actual ingredients he used that batch day last week. The system deducts from his starting inventory and shows him Stage 1 complete.

He navigates to the TTB report preview. The system has already populated grain quantities used, production volumes by class, and estimated his taproom pour allocation from the firkin he tapped two weeks ago. It's not complete — he has 3 more batches this month — but seeing Form 5130.9 partially filled from one batch entry gives him the "aha!" moment he needed.

**Climax:** At month end, Marcus has logged all 11 batches. He opens the TTB report section. Every line is populated. He reviews the numbers — they match his mental model of the month. He exports the PDF, reviews it one more time, and files. Total time: 22 minutes. No second-guessing.

**Resolution:** Marcus tells two other Colorado brewers at the next guild meeting. His TTB anxiety is gone. He now has real ingredient inventory data and discovers he's been over-ordering Cascade hops by 40 lbs every quarter. He also sees that his IPA costs $4.80/pint to produce — he's been selling it for $6.50 and wondering why margins were thin.

*Journey reveals:* Recipe import, batch creation + stage tracking, ingredient inventory deduction, TTB form auto-population with taproom pour tracking, PDF export, recipe costing COGS display.

---

### Journey 2: Priya — Taproom Microbrewery Ops Manager Escapes Ekos Add-On Fatigue

**Opening Scene:** Priya, 34, is head brewer and de facto operations manager at a 15-barrel taproom brewery in Portland. She's on Ekos Essentials at $289/month. Last month's reconciliation between Ekos and QuickBooks took 1.5 hours because packaging records were "lost" in the integration. Her assistant brewer, Jake, enters data incorrectly 2–3 times per month because the Ekos mobile form is confusing. Keg tracking isn't included — she maintains a separate Google Sheet.

She's on Brewbound and sees an editorial piece: *"BrewCompliant positions itself as the Ekos alternative for sub-500bbl breweries."*

**Rising Action:** Priya signs up for the 14-day trial. She imports her 6 active recipes and creates a batch using BrewCompliant's mobile. The form is clean — stage name, gravity reading, volume, and optional notes. She hands her phone to Jake and watches him fill in the cellar entry without help in under 2 minutes. That's a first.

She sets up reorder alerts on her hop inventory. She runs the TTB report for the current partial month — it's accurately accumulating data from the 3 batches they've entered so far.

**Climax:** End of her first full month on BrewCompliant. She runs the TTB report, reviews, exports. Runs the COGS per batch report — their seasonal saison costs $3.20/pint to produce vs. their core lager at $2.70/pint. That's data she's never had cleanly before. The QuickBooks export matches without manual reconciliation.

She cancels Ekos. Net savings: $210/month.

**Resolution:** Priya becomes a BrewCompliant advocate at the Oregon Brewers Guild annual conference. She describes it as "Ekos without the BS pricing" to 3 other brewers. All 3 sign up within a week.

*Journey reveals:* Recipe management, multi-user batch logging, mobile cellar entry UX (simplified form, guided), reorder alerts, TTB report generation, COGS per style report, QuickBooks export, subscription billing + Ekos migration path.

---

### Journey 3: Jake — Assistant Brewer Logs Cellar Entries From the Cold Room

**Opening Scene:** Jake, 24, works part-time at Priya's brewery. His job includes daily gravity readings on 4 fermenters, dry hop additions, and packaging runs. Currently he writes on a clipboard and Priya transcribes later. The WiFi in the fermentation room barely works — it's kept at 38°F and the router is on the other side of a thick concrete wall.

**Rising Action:** Priya gives Jake his BrewCompliant login. She shows him the cellar log screen — one form, batch name, stage, gravity, volume, notes, photo (optional). He installs the PWA on his iPhone.

The next morning he walks into the fermentation room, pulls up the app. He's offline — no bars showing. He logs his 4 gravity readings anyway, including a dry hop addition on the IPA fermenter. He scans the QR code on the hop bag to auto-fill the lot number.

**Climax:** Jake walks back to the warm taproom. The app syncs automatically. Priya sees his entries in the batch timeline from her laptop. No clipboard. No transcription. No re-entry errors.

**Resolution:** Jake's cellar entries now flow directly into the batch record and TTB calculation. His dry hop addition lot number is captured for recall traceability. When a hop supplier issues a recall 3 months later, Priya can identify in 2 minutes which batches used that lot number.

*Journey reveals:* Multi-user access (read/write to cellar entries, not full app), offline-first PWA, automatic sync on reconnection, QR/barcode scan for lot tracking, lot recall traceability query.

---

### Journey 4: Marcus — Ingredient Recall Response

**Opening Scene:** Marcus gets an email from his malt supplier: a lot of Pilsner malt is under voluntary recall for potential Salmonella contamination. He used malt from that supplier in the last 60 days. He needs to know which batches may be affected.

**Rising Action:** Marcus opens BrewCompliant and navigates to Ingredient Lots. He enters the lot number from the supplier email. The system shows him 3 batches that used grain from that lot — including one that was packaged into crowlers 3 weeks ago.

**Climax:** He can identify the crowler batch immediately. He pulls that batch from taproom sale. The other 2 batches are still in fermentation and have not been packaged. He contacts the supplier with batch dates and volumes for their recall documentation.

**Resolution:** Marcus avoided a potential health liability. The lot tracking feature he almost ignored during setup just prevented a serious incident. He posts about it on r/TheBrewery.

*Journey reveals:* Lot number tracking on ingredient receipts, lot-to-batch traceability query, batch recall identification by ingredient lot.

---

### Journey Requirements Summary

| Journey | Capabilities Revealed |
|---------|----------------------|
| Marcus → TTB filing | Recipe import (CSV), batch creation, production stage tracking, inventory deduction, TTB form auto-population, taproom pour tracking, PDF export, COGS display |
| Priya → Ekos migration | Multi-user logging, simplified mobile form, reorder alerts, COGS per style report, QuickBooks export, subscription + migration UX |
| Jake → Cellar logging | Offline-first PWA, automatic sync, QR/barcode scan, lot number capture on cellar entries, restricted user role (cellar only) |
| Marcus → Recall response | Ingredient lot number on receipts, lot-to-batch traceability query, batch identification by lot number |

---

## Domain-Specific Requirements

### Compliance & Regulatory (TTB)

The Alcohol and Tobacco Tax and Trade Bureau (TTB) requires every licensed US brewery to file a Brewer's Report of Operations (Form 5130.9) on a monthly, quarterly, or semi-monthly schedule. This is a federal legal requirement with penalties for non-filing or inaccuracy.

**Required compliance capabilities:**
- Form 5130.9 auto-population from batch records must cover all required sections: materials used (grain, hops, adjuncts by weight), production volumes by TTB production class (malt beverages, low-alcohol, etc.), tax-paid removals (taproom sales by volume, keg sales), and on-hand quantities at period start and end
- Taproom pour tracking: on-premise consumption must be tracked separately per TTB requirements; system must accept firkin/keg tap logs as period-end taproom removal entries
- Production class taxonomy must match TTB definitions exactly — not user-defined labels
- Filing frequency support: system must correctly accumulate and present data for monthly, semi-monthly, and quarterly filers without configuration errors
- TTB compliance professional review and sign-off on Form 5130.9 calculation logic is a mandatory quality gate before launch — no exceptions
- Audit trail: all batch records, inventory adjustments, and TTB report generations must be immutably logged with timestamps and user attribution; records must be exportable for TTB audit response

**Lot tracking for food-safety compliance:**
- FDA requires lot-level traceability for beverage manufacturers; every ingredient receipt must capture supplier name, lot number, receipt date, and quantity
- System must support reverse lot lookup: given a lot number, identify all batches that used ingredients from that lot
- Lot data must be exportable for supplier recall documentation

### Technical Constraints (Data & Security)

- Brewery license numbers and TTB filing data are sensitive business records; must be encrypted at rest and in transit
- Multi-user access with role-based permissions: owner (full access), brewer (batch create/edit, inventory view), cellar operator (batch stage entries only, no financial data, no TTB access)
- Offline data integrity: batch entries made offline must be queued with timestamps reflecting when the entry was made (not when it synced); sync conflicts must be resolved deterministically (last-write-wins with audit log)
- Data export: all batch records, inventory history, and TTB reports must be exportable in CSV and PDF formats at any time; users must be able to export all data on account cancellation within 30 days

### Integration Requirements

- QuickBooks Online export (Phase 1): export batch COGS and ingredient expense data as categorized transactions; must not require QuickBooks subscription to use BrewCompliant
- PDF generation: Form 5130.9 PDF export must render fields in correct TTB form positions (not just a data table); brewery owners print and submit or upload to TTB's Permits Online portal
- CSV import for recipe migration from Google Sheets / Excel; template provided, validation on upload with clear error messages

---

## SaaS B2B Specific Requirements

### Multi-Tenancy

- Each brewery is a separate tenant with fully isolated data; no cross-tenant data access
- Single brewery per account for MVP (multi-location brewery support deferred to Vision phase)
- Account owner can invite unlimited users (founding member and subscription plans both include unlimited seats)

### Authentication & Authorization

- Email + password authentication with email verification on signup
- Password reset via email link
- Role-based access control with 3 roles: Owner, Brewer, Cellar Operator (see Domain Requirements for role definitions)
- Session management: 30-day persistent sessions on mobile (cellar operators don't re-authenticate every shift); 24-hour sessions on desktop
- No SSO or OAuth required for MVP

### Billing & Subscription

- Two billing models: one-time LTD ($349, founding member cohort only, capped at 200 customers) and monthly SaaS ($79/month)
- Stripe for payment processing; PCI-DSS handled via Stripe Elements (no card data touches BrewCompliant servers)
- LTD customers have full access to all MVP features in perpetuity; Growth features (Phase 2) available to SaaS subscribers, offered to LTD holders as optional paid add-ons
- 14-day free trial for SaaS; no credit card required to start trial

### Onboarding Flow

- Guided 4-step onboarding: (1) brewery profile + TTB license number, (2) import first recipe (or use starter template), (3) create first batch, (4) preview TTB report section populated from that batch
- Guided onboarding must be completable in under 60 minutes without documentation or support contact
- Skip-able but tracked: users who skip onboarding steps are flagged for in-app nudges at next login

### Data Retention & Export

- Breweries are legally required to retain TTB records for 3 years; BrewCompliant must retain all batch and TTB report data for the life of the account plus 3 years after cancellation
- Full account data export available at any time (CSV + PDF package) and within 30 days of cancellation request

---

## Functional Requirements

### Recipe Management

- FR1: Brewers can create recipes with a name, style, batch size, and ingredient list (grain, hops, yeast, adjuncts, water additions) with quantity, unit, and expected contribution notes
- FR2: Brewers can set expected OG, FG, IBU, ABV, and SRM targets on each recipe
- FR3: Brewers can scale any recipe to a target batch size with auto-recalculated ingredient quantities
- FR4: Brewers can clone an existing recipe to create a new version without altering the original
- FR5: Brewers can view version history of a recipe; recipes used in completed batches cannot be edited directly (clone-only)
- FR6: Owners can import recipes via CSV using a provided template with validation and clear error messages on upload

### Batch Record Management

- FR7: Brewers can create a batch by selecting a recipe, entering brew date, batch number, and actual target volume
- FR8: Brewers can log actual ingredients used at brew day (vs. recipe expected), including quantity variances
- FR9: Brewers can record each production stage (Brew Day, Fermentation, Conditioning, Packaging) with date, actual volumes, and gravity readings
- FR10: Brewers can add free-form cellar notes to any stage (observations, process changes, issues)
- FR11: Cellar operators can submit stage log entries (gravity readings, dry hop additions, tank moves, packaging) from a simplified mobile form without access to financial data or TTB reports
- FR12: Brewers can mark a batch as complete when packaging stage is finalized; completed batches are immutable except for correction notes
- FR13: Brewers can view the full batch timeline showing all stage entries chronologically with submitting user and timestamp

### Ingredient Inventory

- FR14: The system automatically deducts ingredient quantities from inventory when a batch brew day is logged
- FR15: Owners can add inventory receipts with supplier name, lot number, receipt date, quantity, unit, and purchase price per unit
- FR16: Owners can log manual inventory adjustments (write-offs, spoilage, physical count corrections) with a reason field
- FR17: Owners can set minimum stock threshold per ingredient; system sends in-app and email alert when stock falls below threshold
- FR18: Owners can query which batches used ingredients from a specific lot number (reverse lot lookup for recall response)
- FR19: Owners can view current stock level, average cost, and recent lot history for any ingredient

### TTB Compliance Reporting

- FR20: The system accumulates TTB-required production data from batch records continuously by filing period (monthly/quarterly/semi-monthly configurable per brewery)
- FR21: Owners can configure their TTB filing frequency (monthly, quarterly, semi-monthly) and production class(es)
- FR22: Owners can log taproom pour events (firkin tap, keg tap) with volume consumed on-premise for each period
- FR23: The system auto-populates all sections of TTB Form 5130.9 from accumulated batch and taproom data: materials used by type and weight, production volumes by class, tax-paid removals (taproom + packaged), and on-hand quantities
- FR24: Owners can review the auto-populated TTB report before export, with a line-by-line breakdown showing which batches contributed to each figure
- FR25: Owners can export the completed TTB Form 5130.9 as a filled PDF and as a structured CSV data export
- FR26: The system retains a permanent immutable record of every TTB report generated, including the batch data snapshot used to generate it, the timestamp, and the submitting user

### Offline-First Mobile (PWA)

- FR27: All batch stage logging functions (gravity readings, dry hop additions, tank moves, packaging entries) operate fully offline without network connectivity
- FR28: Offline entries are queued with the device-local timestamp at time of entry and sync automatically when network connectivity is restored
- FR29: Owners and brewers can install BrewCompliant as a PWA on iOS and Android home screens
- FR30: Owners can scan ingredient lot number barcodes using the device camera to populate lot number fields without manual entry

### Recipe Costing

- FR31: Owners can set a purchase price per unit for each ingredient; price updates on new receipts do not retroactively change historical batch costs
- FR32: The system calculates actual COGS per batch based on actual ingredients used × most recent purchase price at time of batch logging
- FR33: Owners can view COGS per batch and COGS per barrel for any batch or date range
- FR34: Owners can view COGS per style over time as a trend (chart + table) showing cost efficiency changes across batches of the same recipe
- FR35: Owners can enter a target sale price per pint and see the required COGS ceiling to hit a target gross margin

### Account & User Management

- FR36: Owners can invite team members by email and assign roles (Owner, Brewer, Cellar Operator)
- FR37: Owners can revoke team member access at any time; revoked users cannot log in and their session tokens are invalidated within 15 minutes
- FR38: Owners can configure brewery profile: name, TTB permit number, production class(es), filing frequency, timezone
- FR39: Owners can export all brewery data (batch records, inventory history, TTB reports, recipes) as a CSV + PDF package within 30 days of account cancellation request

### Billing & Subscription

- FR40: Owners can purchase a founding member LTD at $349 via Stripe checkout
- FR41: Owners can subscribe to the $79/month plan via Stripe checkout; credit card is required; first 14 days are free
- FR42: Owners can view current billing status, next renewal date, and cancel subscription from the account settings page
- FR43: Owners receive email notification 7 days before renewal and immediately upon successful or failed payment processing

---

## Non-Functional Requirements

### Performance

- The system shall return all pages and API responses within 500ms for the 95th percentile under normal load (up to 500 concurrent users)
- Batch log form submission shall complete (including inventory deduction calculation) within 2 seconds for the 99th percentile
- TTB report generation shall complete within 10 seconds for a brewery with up to 500 batch records in the period
- Offline-to-online sync shall complete within 30 seconds of network reconnection for a queue of up to 50 pending entries

### Reliability & Data Integrity

- The system shall maintain 99.9% uptime during business hours (6am–10pm local time Monday–Saturday) as measured by uptime monitoring with 1-minute check intervals
- Offline sync shall guarantee zero data loss: entries queued offline must appear in the system within 60 seconds of reconnection; any sync conflict must be logged and surfaced to the owner within the batch timeline
- All TTB report data and batch records shall be backed up with point-in-time recovery capability with a maximum recovery point objective (RPO) of 1 hour
- Batch records used in a generated TTB report are immutable; the system shall reject any attempt to modify batch data that has been included in a finalized TTB report

### Security

- All data shall be encrypted at rest (AES-256) and in transit (TLS 1.2+)
- Brewery data is fully tenant-isolated; no API endpoint shall return data belonging to a different tenant under any circumstances
- User passwords shall be hashed using bcrypt with a minimum cost factor of 12; plaintext passwords shall never be stored or logged
- Payment processing shall be handled exclusively via Stripe Elements; no cardholder data shall transit BrewCompliant servers (PCI-DSS SAQ A compliance)
- TTB permit numbers and filing data shall be treated as sensitive business records; access is restricted to Owner role users only
- Session tokens shall expire after 30 days (mobile) and 24 hours (web); revoked user sessions shall be invalidated within 15 minutes of revocation
- All user actions on batch records, inventory, and TTB reports shall be logged in an append-only audit trail with user ID, action, timestamp, and affected record ID

### Scalability

- The system architecture shall support horizontal scaling to 10,000 concurrent users without application-layer changes
- The database schema shall support up to 10,000 tenant accounts without per-tenant schema modifications
- Offline sync queue shall handle up to 500 queued entries per device session without data loss or performance degradation

### Accessibility

- All web application interfaces shall meet WCAG 2.1 Level AA standards
- Mobile PWA shall support iOS VoiceOver and Android TalkBack for all core batch logging workflows
- Color contrast ratios shall meet WCAG 2.1 AA minimums (4.5:1 for normal text, 3:1 for large text) throughout the application

### Integration

- QuickBooks Online export (MVP): generated CSV files shall conform to the QBO transaction import format, importable without manual field mapping
- TTB PDF export: Form 5130.9 PDF shall use the official TTB form layout with field positions matching the current TTB Brewer's Report of Operations form version; rendering shall be validated against the current TTB form template before launch and after any TTB form version updates
- CSV recipe import: system shall validate uploaded CSV against the documented template schema and return structured error messages identifying row number and field name for each validation failure
