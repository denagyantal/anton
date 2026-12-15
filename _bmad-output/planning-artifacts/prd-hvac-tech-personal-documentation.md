---
stepsCompleted: [step-01-init.md, step-02-discovery.md, step-02b-vision.md, step-02c-executive-summary.md, step-03-success.md, step-04-journeys.md, step-05-domain.md, step-06-innovation.md, step-07-project-type.md, step-08-scoping.md, step-09-functional.md, step-10-nonfunctional.md, step-11-polish.md, step-12-complete.md]
inputDocuments: [ideas/shortlisted/hvac-tech-personal-documentation.md, _bmad-output/planning-artifacts/market-research-hvac-tech-personal-documentation.md, _bmad-output/planning-artifacts/product-brief-hvac-tech-personal-documentation.md]
workflowType: prd
idea: hvac-tech-personal-documentation
date: 2026-12-15
author: Root
---

# Product Requirements Document — TechLog: HVAC Technician Personal Equipment Documentation

**Author:** Root
**Date:** 2026-12-15
**Status:** Complete

---

## Executive Summary

TechLog is an offline-first mobile app for individual commercial and industrial HVAC technicians — the first personal equipment documentation tool built for the tech, not the company. The core problem is structural: 150,000–176,000 commercial HVAC technicians in the US manage 50–200+ pieces of equipment across multiple client sites with no purpose-built personal tool. Every competing product is designed for employer purchase and employer data ownership. TechLog inverts this model: the technician pays out of pocket ($9.99–$14.99/mo), owns their data, and carries their entire site knowledge base across employers.

The product delivers a single high-value workflow: walk up to any piece of equipment → scan its barcode or QR code → see the full record (serial number, filter size, photos, VFD settings, service history, IOM manuals) → update it → leave with confidence. This works fully offline in basements and mechanical rooms with no cell signal.

**Market opportunity:**
- TAM: 440,900 US HVAC technicians (BLS 2024); SAM: ~150,000–176,000 commercial/industrial multi-site techs
- Validated demand: direct Reddit thread (r/HVAC, 2026) requesting exactly this product, out-of-pocket purchase intent confirmed
- Direct competition present but weak: Equipment Tracker Pro has 10 App Store reviews as of December 2026
- Revenue target: $10K MRR at 12 months (1,000 paying subscribers, <1% SAM penetration)
- Build timeline: 4–6 weeks MVP using React Native + Expo + Supabase + Gemini Vision

**Decision: BUILD** — Tier 2 lifestyle/small business opportunity with clear path to $10K MRR at 12 months and $25K+ at 18 months.

### What Makes This Special

TechLog occupies a gap no competitor has filled: individual tech ownership of equipment data. The three-part differentiation stack is defensible:

1. **Data portability as a marketing pillar.** "Your data follows you, not your employer." No competitor markets this angle despite it being the primary psychographic driver (documented in the Wintac activation-server shutdown incident — 25 employees locked out of operational history overnight after an acquisition). TechLog makes free, complete data export (CSV/JSON/PDF) a prominent feature and leads with portability in all marketing.

2. **VFD/controller settings as first-class structured fields.** No competing product under $50/month offers structured fields for variable frequency drive parameters, BMS/controller configs, and refrigerant charge data. For commercial and industrial techs, this is the most critical and most underdocumented data type. TechLog is the first affordable tool to give it proper structure.

3. **Community origin authenticity.** The demand for TechLog was first expressed publicly in r/HVAC. The launch story — "I built the app you asked for" — is genuine, not a marketing construct. This gives the product a credibility advantage that cannot be bought and that larger competitors cannot replicate.

## Project Classification

- **Project Type:** Mobile application (iOS + Android, React Native + Expo single codebase)
- **Domain:** Field service technology / skilled trades SaaS
- **Complexity:** Medium — offline-first architecture adds sync complexity; EPA refrigerant documentation requirements add domain-specific structure needs; no healthcare/fintech-level compliance overhead
- **Project Context:** Greenfield — no existing codebase; new product from scratch
- **Build Target:** Solo developer + part-time designer; 4–6 week MVP

---

## Success Criteria

### User Success

TechLog delivers user value when technicians can accomplish these outcomes without friction:

1. **Scan-to-record in under 60 seconds.** Walk up to equipment → scan barcode or QR code → full equipment record opens. This is the core loop. If it takes more than 3 taps or 60 seconds, the product fails at its primary use case.

2. **Database completeness as the stickiness driver.** A tech who has entered fewer than 10 equipment records has not yet experienced TechLog's switching-cost value. Target: 70% of paying users have 25+ equipment records within 30 days of subscribing.

3. **Offline reliability is non-negotiable.** 100% of core read and write operations must function without internet. Zero data loss on sync. This is a hard technical requirement: one data-loss incident in the HVAC community spreads fast and cannot be undone.

4. **Information retrieval replaces memory and notebooks.** Success is the moment a tech pulls up filter size, VFD settings, or service history without opening a notebook or calling the office. This qualitative outcome is the leading indicator of retention.

**User value moments (qualitative signals that validate the product):**
- "I found the filter size I needed without calling the office"
- "My data survived a company software change"
- "I pulled up service history in front of a client in 10 seconds"
- "I finally have all my VFD settings in one place"

### Business Success

| Milestone | Target | Timeframe |
|-----------|--------|-----------|
| Paying subscribers | 100 | Day 90 (MVP validation gate) |
| App Store rating | ≥ 4.5 stars with ≥ 25 reviews | Day 90 |
| Monthly Recurring Revenue | $10,000 | Month 12 |
| Paying subscribers | 1,000 | Month 12 |
| Monthly churn | < 5% | Month 6 |
| Monthly churn | < 4% | Month 12 |
| App Store installs | 8,000 | Month 12 |
| Free-to-paid conversion | ≥ 15% | Month 3 |
| Free-to-paid conversion | ≥ 20% | Month 6 |
| Solo → Professional upgrade rate | ≥ 25% | Month 6 |
| Annual plan adoption | ≥ 30% | Month 12 |
| LTD launch revenue | $24,500 (500 × $49) | First 90 days |
| B2B team accounts | 50+ | Month 18 |

**Go/no-go gate at Day 90:** If 100 paying subscribers and 4.5+ App Store rating are both achieved, proceed to full Professional tier launch, B2B outreach, and trade forum advertising. If not, diagnose: channel problem (low discoverability) vs. product problem (low conversion after trial).

### Technical Success

1. **Offline write queue:** All create/update/delete operations queue locally and sync to Supabase on reconnection with zero data loss. Conflict resolution strategy defined in schema before launch.
2. **App launch time:** < 2 seconds cold start on a 3-year-old mid-range Android device (benchmark: Samsung Galaxy A32).
3. **AI scan success rate:** ≥ 85% of nameplate scans return a usable model number in standard mechanical room lighting conditions.
4. **Photo sync bandwidth efficiency:** Photos compressed client-side before upload; downloaded on demand (not pre-fetched); no unacceptable data usage on cellular.
5. **Subscription reliability:** Zero billing failures or access revocations due to product bugs at launch.

### Measurable Outcomes

| KPI | Target |
|-----|--------|
| Day-7 retention | ≥ 55% |
| Day-30 retention | ≥ 45% |
| MAU / total subscribers | ≥ 70% |
| Avg equipment records per active user (Month 3) | ≥ 40 |
| Scan feature weekly usage (active users) | ≥ 60% |
| Organic community mentions per month (Month 6) | ≥ 10 |
| r/HVAC launch post engagement | ≥ 50 comments |

---

## Product Scope

### MVP — Minimum Viable Product (Phase 1, Weeks 1–6)

The MVP solves the core problem completely for Persona 1 (Marcus, multi-site journeyman). After using TechLog for one week, a tech should have documented their primary site and experienced the scan-to-record workflow.

**Core capabilities required at launch (without these, the product does not exist):**

| Capability | Description |
|-----------|-------------|
| Site + Equipment Tree | Hierarchical structure: Sites → Equipment. Each record stores make, model, serial number, install date, equipment type, and location notes. Full-text search across all sites. |
| Offline-First Architecture | Full read/write without internet. SQLite local storage + Supabase sync on reconnection. Zero data loss. |
| AI Nameplate Scan | Camera → nameplate → auto-extract model number. Google Gemini Vision API. Free tier: 20 scans/month. |
| Photo Gallery per Unit | Multiple captioned photos per record. Stored locally, sync to Supabase Storage on WiFi. Unlimited on paid tiers. |
| Service Notes Log | Date-stamped text notes per equipment, per visit. Keyword-searchable. |
| Filter/Consumable Tracking | Filter size field, last-replaced date, replacement interval, push notification reminder. |
| Free/Solo Tier Subscription | Stripe-based subscription management. Free tier: 25 equipment limit. Solo: $9.99/mo unlimited. |

**P1 — Ships in first 30 days post-MVP (required for Professional tier and primary differentiation):**

| Capability | Description |
|-----------|-------------|
| VFD/Controller Settings | Structured fields: Hz setpoints, PID settings, speed references, BMS configs, refrigerant type, nominal charge, actual charge, leak rate. Primary differentiator vs. Equipment Tracker Pro. |
| QR Code Generation + Scan | Generate printable QR stickers for unlabeled equipment. Scan on return visit → record opens. |
| Document Attachment | Attach IOM manuals, warranty cards, spec sheets per equipment. View offline. |
| Data Export (CSV + PDF) | Full site report as PDF; entire database as CSV. Data portability differentiator — marketed prominently. |
| Professional Tier Subscription | $14.99/mo: unlimited equipment, unlimited sites, VFD fields, document storage, voice notes, PDF export. |

### Growth Features — Phase 2 (Months 2–3 post-launch)

| Feature | Rationale |
|---------|-----------|
| Voice-to-Text Service Notes | Hands-free dictation in tight mechanical rooms. Differentiator vs. all existing tools. |
| Custom Fields per Equipment Type | Boiler-specific, commercial refrigeration case temps. Increases depth for industrial techs. |
| Share Equipment Record | Shareable link or PDF for a specific record. Tech can share with supervisor without requiring them to have TechLog. |
| Bluon API Integration | Scan nameplate → auto-pull manufacturer specs from Bluon's 35M+ unit database → pre-fill record. Eliminates biggest onboarding friction. |

### Vision — Phase 3 (Year 2+)

| Feature | Rationale |
|---------|-----------|
| Team Tier ($29–49/mo, 3–5 seats) | B2B expansion: small HVAC shops where individual adoption creates organic team demand. |
| Supervisor reporting | "What did my techs document this week?" — shared equipment records, read-only supervisor access. |
| Adjacent trades expansion | Commercial plumbing, commercial refrigeration, BAS technicians — same codebase, different field templates. |
| Two-sided platform | Building owners pay for read access to consolidated equipment history built by individual techs. |
| Web portal | Phase 3 supervisor access; not needed for core tech workflow. |

**Explicitly out of scope for MVP and Growth:**
- Job scheduling, dispatch, invoicing (makes TechLog an FSM — wrong positioning)
- Multi-language support (US market first)
- Desktop web app for technicians (mobile-first; techs are in the field)
- Parts ordering integration (Bluon's PartsConnect covers this)
- Diagnostic calculations (MeasureQuick owns this lane)
- Customer-facing portal (B2B Year 2)

---

## User Journeys

### Journey 1: Marcus — First Site Documentation (Primary Success Path)

**Who:** Marcus, 8-year journeyman, works for a mid-sized commercial HVAC company. Services 12–15 commercial accounts. Lost 7 years of site notes when he changed employers six months ago — his previous company's ServiceTitan account was locked when he left.

**Opening Scene:** Marcus is on r/HVAC during his lunch break and sees a post: "I built the app you asked for in [link to thread]." He recognizes his own problem in the description. He's paid $12/month for a refrigerant reference app for two years; $9.99 for his own equipment database is an easy yes. He downloads TechLog.

**Rising Action:** He creates his first site: "Summit Medical Center." Adds the first unit: a Carrier rooftop AHU. He scans the nameplate with his phone camera — TechLog reads the model number and auto-fills the record. He adds the filter size (20x25x2), takes a photo of the filter cabinet with a caption ("current filter installed 2026-11-01"), and types a service note. Total time: 4 minutes. He immediately starts thinking about the other 11 sites he needs to add.

Over six weeks, Marcus builds out 3 of his 12 sites with 60+ equipment records. He upgrades to Solo ($9.99/mo) when he hits the free-tier limit. He starts using TechLog on every service call: scan → check record → update notes → move on.

**Climax:** His employer calls: a client needs service history on a specific air handler Marcus services. Marcus pulls up the record in 10 seconds, reads off the last 4 visits with dates and findings, and emails the PDF export to his supervisor. His supervisor asks how he had all that. "My personal app."

**Resolution:** Marcus has 11 sites documented, 140+ equipment records. When his employer migrates FSM systems (again), Marcus is unaffected — his personal database travels with him. He shows a co-worker who just lost all their notes in the same migration. Word-of-mouth starts.

**Journey Requirements Revealed:**
- Site creation and equipment tree management
- Barcode/QR scan to record lookup
- Offline read/write
- Filter size field + photo gallery with captions
- Service notes log with dates
- PDF export of site/equipment records
- Subscription upgrade flow (free → paid)

---

### Journey 2: Diane — Complex Industrial Documentation (Power User Path)

**Who:** Diane, 15-year industrial HVAC specialist, EPA 608 universal. Manages 200+ pieces of equipment at 4 industrial clients: chillers, cooling towers, air handlers, VFDs, and BMS systems. Her clients have requested service documentation twice; it took her an hour each time to compile from paper binders.

**Opening Scene:** Diane hears about TechLog from a colleague at an RSES meeting. She's skeptical — she's tried three "HVAC apps" that turned out to be homeowner tools. She downloads the free tier to test.

**Rising Action:** She creates one of her anchor clients as a site. She adds a 150-ton Carrier chiller. She's impressed that VFD fields exist — she enters the drive parameters (60Hz max, 45Hz operating, PID loop tuning values). She adds the refrigerant charge data: 220 lbs R-134a, nominal, last measured December 2025, 3% annual leak rate. This is information she previously tracked in a binder. She uploads the submittal document from her phone's storage. The whole record is in one place, accessible offline.

**Climax:** A client asks for refrigerant leak rate documentation on a specific chiller for an EPA audit. Diane opens TechLog, finds the unit, hits "Export PDF." A complete one-page report with the unit's make/model/serial, all refrigerant entries with dates, and her technician certification number is on her screen in 30 seconds. She emails it from her phone. The client is impressed.

**Resolution:** Diane upgrades to Professional tier ($14.99/mo) the same day. She now has all 200+ units across 4 industrial clients in TechLog. She uses the custom field (once available) for her BAS controller configs. When a junior tech joins her team, she shares the site records directly from TechLog. She becomes a vocal advocate in r/ProHVACR.

**Journey Requirements Revealed:**
- VFD/controller parameter fields (structured, not freeform)
- Refrigerant charge data fields (type, nominal, actual, leak rate, date)
- Document attachment per equipment (manuals, submittal docs)
- PDF export of single equipment record with all fields
- Professional tier with unlimited equipment and VFD features

---

### Journey 3: Marcus — Return Visit to Unfamiliar Site (Retrieval Path)

**Who:** Same Marcus, 3 months into using TechLog. He's dispatched to a site he hasn't been to in 8 months — before TechLog. He has records from his previous 2 visits, but these are 8-month-old notes.

**Opening Scene:** Marcus parks outside a small office building he barely remembers. No cell signal in the parking garage connected to the building. He opens TechLog. His records for this site load instantly — offline. He sees he was here twice, the third unit had a belt issue, and the second-floor AHU filter was 16x20x2 not 16x20x1 as the cabinet label shows (he had corrected it in his notes).

**Rising Action:** He goes straight to the second-floor AHU. Scans the QR sticker he applied on his last visit. The record opens: his previous notes, the corrected filter size, the last service date. He completes the work and adds a new service note while standing next to the unit, dictating it.

**Resolution:** The visit that would have taken 30 minutes of re-discovery takes 15. Marcus bills for 2 hours instead of 2.5. The building manager, who watches Marcus work, asks what app he's using.

**Journey Requirements Revealed:**
- Full offline access to all equipment records (not just recently viewed)
- QR sticker generation and application workflow
- Service notes history per unit displayed on record open
- Voice-to-text note input (P2 feature, but identified by this journey)

---

### Journey 4: Shop Owner Carlos — Team Adoption (Future B2B Path)

**Who:** Carlos, owner of a 3-person HVAC company. All three of his techs already use TechLog personally. He wants shared visibility so he can answer client questions without calling his techs.

**Opening Scene (Year 2 scenario):** Carlos logs into TechLog's web portal with a "Team Manager" account linked to his three techs' individual accounts (which they already paid for and own).

**Rising Action:** A client calls asking about a rooftop unit that one of his techs serviced last month. Carlos opens TechLog web, finds the site, finds the unit, sees his tech's service note and the photo. He answers the client's question from his office in 90 seconds.

**Resolution:** Carlos pays $29/mo for the Team tier. His three techs keep their individual accounts and their personal data ownership. They see shared client equipment records. Carlos can run a report on what all three techs have documented each week.

**Journey Requirements Revealed (Phase 3):**
- Team account linking to individual tech accounts
- Supervisor read access to shared records
- Web portal (supervisor-only, not needed by field techs)
- Weekly activity summary report

---

### Journey Requirements Summary

| Capability Area | Journeys That Reveal It |
|----------------|------------------------|
| Offline read/write for all records | 1, 2, 3 |
| Scan (barcode + QR) to record lookup | 1, 3 |
| Equipment record with structured fields | 1, 2 |
| VFD/controller/refrigerant structured fields | 2 |
| Photo gallery with captions | 1, 2 |
| Service notes log | 1, 2, 3 |
| Filter tracking + reminder | 1 |
| Document attachment | 2 |
| PDF export per record and per site | 2, 3 |
| QR sticker generation | 3 |
| Voice-to-text notes | 3 |
| Subscription management (free/solo/professional) | 1, 2 |
| Team account + supervisor access | 4 (Phase 3) |

---

## Domain-Specific Requirements

### Regulatory Context

TechLog operates in a medium-complexity regulatory domain:

**EPA Section 608 (Refrigerant Compliance):**
- Commercial HVAC systems using regulated refrigerants (R-22, R-410A, R-134a, etc.) require documentation of leak rate and refrigerant charge per unit under EPA Section 608
- Technicians servicing appliances with ≥50 lbs of regulated refrigerant must maintain leak inspection records
- TechLog's refrigerant charge fields (type, nominal charge, actual charge, leak rate, measurement date) directly address this compliance need
- The app does not generate EPA-required reports but provides the structured data needed to populate them
- Note: TechLog is not certified compliance software — it is a personal documentation tool that supports compliance documentation

**EPA Section 608 Technician Certification:**
- Techs must hold valid 608 certification to service regulated appliances
- TechLog will optionally store a tech's certification number on their profile (used in PDF exports) but does not validate or track certification status

**Data Ownership and Employer Policy:**
- Equipment serial numbers, model numbers, and physical locations are factual data about physical assets — not employer trade secrets
- The tech's personal service notes, photos, and observations are their own intellectual work product
- TechLog's Terms of Service must clearly articulate that client equipment data stored in TechLog is used at the technician's discretion; we recommend techs review their employment agreements
- Building owners' identifying information (addresses, contacts) stored in TechLog requires standard data privacy protections (CCPA for US)

### Data Privacy Requirements

- All user data encrypted at rest in Supabase (AES-256) and in transit (TLS 1.3)
- Photos and documents stored in Supabase Storage with per-user access controls — no cross-user data leakage
- CCPA compliance required for California users: data deletion on request within 30 days
- No sale of user data to third parties — this is a core positioning requirement (data portability angle)
- Password reset, account deletion, and full data export must be self-service (no support ticket required)

### Technical Constraints from Domain

- **Offline in hostile RF environments:** Mechanical rooms and basements frequently have zero cell signal and poor WiFi. All core functionality must work in airplane mode. Sync failures must queue silently and retry — no user-visible error that disrupts the work session.
- **Low-light scanning:** Equipment nameplates in mechanical rooms are often in low light, partially obscured, dirty, or damaged. AI scan must attempt image enhancement before sending to Vision API. Manual entry fallback must be frictionless.
- **Large document storage:** IOM manuals are 2–50 MB PDFs. Upload must handle large files gracefully (chunked upload, background operation). Offline viewing requires local storage with LRU cache eviction policy.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

TechLog does not introduce novel technology. Its innovation is structural: a market positioning shift that unlocks an underserved user segment with existing technology.

**The Individual-Ownership Model in a Company-Ownership Market:**
Every field service tool today assumes the employer is the buyer and data owner. TechLog inverts this. The individual tech is both user and buyer. Their data persists across employers. This is not a technical innovation — it is a go-to-market innovation that creates genuine differentiation in a crowded-looking but actually vacant market.

**Offline-First as a Marketing Claim, Not Just an Architecture Decision:**
Competitor apps claim offline support but lack convincing marketing around it. TechLog will make offline reliability a headline feature with specific proof: "Works in basements with zero signal. Tested in real mechanical rooms." For HVAC techs who have been burned by apps that "work offline except for X," explicit proof matters.

### Market Context

The closest analog to TechLog's market positioning is what happened to expense reporting software when Expensify launched for individual employees (not corporate IT buyers). The enterprise expense management market existed, but Expensify captured the individual-employee use case that IT buyers ignored. TechLog is making the same bet on HVAC documentation.

### Validation Approach

The demand signal is high-confidence (direct Reddit thread with explicit "coming out of my own pocket" intent), but price point and conversion path require validation:
- **LTD pricing validation:** Launch with $49 lifetime offer for first 500 customers. If 500 LTD converts in 90 days, the product has real demand at a price individuals will pay without employer approval.
- **VFD field value validation:** Monitor Solo → Professional upgrade rate. If < 25% of Solo tier users upgrade, VFD fields may not be valued enough to justify Professional tier — investigate whether the tier needs repricing or the feature set needs expansion.

### Risk Mitigation

- **Equipment Tracker Pro gains traction before launch:** Launch within 90 days. Win on VFD fields, community origin, and data portability — none of which Equipment Tracker Pro can quickly replicate.
- **Bluon adds personal equipment database:** Bluon's revenue model (free app, margin on parts) conflicts with subscription revenue. They are unlikely to build a competing subscription product. Move fast to establish the Bluon integration advantage before they react.

---

## Mobile App Specific Requirements

### Platform Requirements

- **iOS:** iOS 15.0 minimum (covers >97% of active iPhones as of 2026)
- **Android:** Android 10 (API level 29) minimum (covers >90% of active Android devices)
- **Framework:** React Native with Expo SDK 51+ — single codebase, both platforms
- **Distribution:** Apple App Store + Google Play Store; no enterprise MDM distribution required

### Offline Architecture

- **Local storage:** Expo SQLite (react-native-sqlite) for all equipment records, service notes, and metadata
- **File storage:** React Native File System (expo-file-system) for locally cached photos and documents
- **Sync engine:** Supabase Realtime + custom offline queue; all mutations go to local SQLite first, then sync queue; on reconnection, process queue in order; last-writer-wins conflict resolution (acceptable for single-user personal data)
- **Sync indicator:** Persistent badge showing unsynced changes count; no intrusive modals
- **Offline degradation:** App fully functional offline; only restricted operations (subscription verification, Bluon API lookup, AI nameplate scan) require connectivity — all show clear "requires internet" messaging

### Device Permissions

| Permission | When Requested | Justification |
|-----------|---------------|---------------|
| Camera | First scan attempt | Nameplate scan + photo gallery |
| Photo Library (read) | First photo import | Import existing photos from camera roll |
| Photo Library (write) | First PDF export | Save PDF to photo library option |
| Notifications | First filter reminder setup | Maintenance reminders |
| Microphone | First voice note attempt (P1) | Voice-to-text service notes |

**Permission philosophy:** Request permissions at the moment they are needed with a clear explanation. Never request on app launch. Never request permissions that aren't used.

### Performance Requirements

- **Cold start:** < 2 seconds on Samsung Galaxy A32 (3-year-old mid-range Android benchmark)
- **Equipment list load:** < 500ms for first 100 records from local SQLite
- **Photo open:** < 1 second for cached photos; skeleton loader for downloading photos
- **Scan initiation:** Camera opens in < 1 second; AI scan response within 3 seconds
- **Sync background:** Background sync must not degrade foreground UI performance

### App Store Optimization

- **iOS keywords:** "HVAC equipment tracker", "HVAC tech app", "equipment serial number tracker", "HVAC service log", "field service documentation"
- **Android keywords (Play Store):** Same primary keywords + "HVAC maintenance log", "equipment barcode scanner"
- **Screenshots:** Designed around core workflow — scan nameplate → record opens → see filter size + VFD settings + service notes. Not marketing copy screenshots.
- **Category:** Productivity (iOS) / Business (Android)
- **Rating solicitation:** In-app review prompt triggered after 3rd successful scan (not on launch, not on upgrade prompt)

### Technical Architecture

- **Frontend:** React Native + Expo (TypeScript)
- **Backend:** Supabase (PostgreSQL, Supabase Auth, Supabase Storage, Row Level Security)
- **Local DB:** Expo SQLite
- **AI Scan:** Google Gemini Vision API (primary); OpenAI GPT-4o Vision (fallback)
- **QR Generation:** react-native-qrcode-svg
- **PDF Export:** react-native-html-to-pdf (client-side); Supabase Edge Function (server-side for complex reports)
- **Subscriptions:** RevenueCat (abstracts App Store + Google Play subscription management)
- **Analytics:** PostHog (self-hosted or cloud; privacy-preserving event tracking)
- **Push Notifications:** Expo Push Notifications (filter reminders)

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP. The minimum that makes TechLog useful is the moment a tech can walk up to a piece of equipment, scan it, and have their notes come up — faster than opening a notebook. Everything else is valuable but not necessary for the core value demonstration.

**Resource Requirements:** 1 full-stack React Native developer (primary), 1 part-time designer (UI/UX, 50% time), 1 PM/founder (product + marketing). Timeline: 4–6 weeks to Solo tier feature set.

### MVP Feature Set (Phase 1) — Weeks 1–6

**Core User Journeys Supported:** Marcus's first site documentation (Journey 1), basic return visit retrieval (Journey 3, partial — QR stickers not in MVP).

**Must-Have Capabilities:**
1. User account creation + authentication (Supabase Auth, email/password)
2. Site creation and management (name, address, notes)
3. Equipment record creation within a site (make, model, serial, install date, type, location notes)
4. AI nameplate scan → auto-populate model number
5. Barcode scan → retrieve existing equipment record
6. Photo gallery per equipment record (capture + caption; local storage + sync)
7. Service notes log per equipment (date-stamped, text, keyword searchable)
8. Filter tracking (size, last replaced, interval, reminder)
9. Full offline read/write for all above features
10. Free tier (25 equipment limit) + Solo tier ($9.99/mo, RevenueCat)
11. Basic data export (CSV of all equipment records)

### Post-MVP Features

**Phase 2 (Weeks 7–12 after launch):**
- VFD/controller parameter fields (Professional tier feature, primary differentiator)
- QR code sticker generation and printing
- Document attachment per equipment (PDF/image)
- PDF export (single record + full site report)
- Professional tier subscription ($14.99/mo, RevenueCat)
- Annual pricing options ($79.99 Solo / $119.99 Professional)

**Phase 3 (Months 3–6 after launch):**
- Voice-to-text service notes
- Custom fields per equipment type
- Sharable equipment record links
- Bluon API integration (auto-fill from manufacturer database)

**Phase 4 — B2B Expansion (Year 2):**
- Team accounts (3–5 seats, $29–49/mo)
- Supervisor read access
- Weekly activity reports
- Web portal (read-only supervisor access)

### Risk Mitigation Strategy

**Technical Risks:**
- *Offline sync data loss:* Mitigation: Extensive offline testing protocol pre-launch; test sync against poor connectivity simulation (network throttling, mid-upload disconnects). Never delete local data before server confirms write.
- *AI scan failure rate:* Mitigation: Image preprocessing (brightness/contrast normalization) before API call; always offer manual entry fallback; never block on scan.
- *App Store rejection:* Mitigation: Review Apple guidelines before submitting subscription flow; use RevenueCat's compliant paywall templates.

**Market Risks:**
- *Equipment Tracker Pro response:* Mitigation: Launch within 90 days; establish community presence before competitors can pivot.
- *Low individual ARPU:* Accept $12/mo blended ARPU; design for 2,000+ subscribers at 12-month goal.

**Resource Risks:**
- *Single developer:* Mitigation: Expo managed workflow reduces native code surface; Supabase eliminates backend infrastructure work; RevenueCat eliminates billing infrastructure; scope is 1 mobile app, not a platform.
- *Minimum viable launch:* If timeline slips, ship without QR sticker generation and without document attachment; barcode scan + AI scan + photo gallery + service notes is enough for Day 1 value.

---

## Functional Requirements

### Equipment & Site Management

- FR1: Technician can create a named Site with address, notes, and optional photo
- FR2: Technician can add equipment to a Site with make, model, serial number, install date, equipment type (AHU/RTU/chiller/VFD/cooling tower/boiler/pump/other), and location notes
- FR3: Technician can view a hierarchical list of all Sites and all Equipment within each Site
- FR4: Technician can search across all equipment records by keyword (make, model, serial, notes)
- FR5: Technician can filter equipment by Site or by equipment type
- FR6: Technician can edit any field on an existing equipment record
- FR7: Technician can archive or delete equipment records and Sites
- FR8: Technician can duplicate an equipment record as a starting point for similar units

### Barcode & QR Scan

- FR9: Technician can scan an equipment barcode (1D/2D) to retrieve that equipment's record
- FR10: Technician can scan a TechLog-generated QR sticker to retrieve that equipment's record
- FR11: Technician can initiate a scan that attempts to match a barcode against existing serial numbers in the database, with a "no match found" state that prompts to create a new record
- FR12: Technician can generate a printable QR code label for any equipment record (PDF format for home printing)

### AI Nameplate Scan

- FR13: Technician can point their phone camera at an equipment nameplate to auto-extract the model number and optionally the serial number
- FR14: Technician can review and confirm or override the AI-extracted data before saving to the record
- FR15: System limits AI nameplate scans per month based on subscription tier (free: 20/mo; paid: unlimited)

### Photo & Document Management

- FR16: Technician can add one or more photos to an equipment record, each with an optional text caption
- FR17: Technician can view all photos for a unit in a scrollable gallery within the equipment record
- FR18: Technician can delete individual photos from an equipment record
- FR19: Technician can attach PDF or image files (IOM manuals, warranty cards, spec sheets) to an equipment record
- FR20: Technician can open attached documents offline (cached locally after first download)

### Service Notes

- FR21: Technician can add a date-stamped service note to any equipment record
- FR22: Technician can view the full chronological service history for any piece of equipment
- FR23: Technician can search service notes across all equipment by keyword
- FR24: Technician can delete or edit a service note (with edit history preserved)

### Filter & Consumable Tracking

- FR25: Technician can record filter size, last replaced date, and replacement interval for any equipment
- FR26: System sends a push notification to the technician when a filter replacement is overdue (based on interval + last replaced date)
- FR27: Technician can dismiss or snooze a filter reminder
- FR28: Technician can view a list of all equipment with filter reminders due in the next 30 days across all Sites

### VFD & Controller Settings (Professional Tier)

- FR29: Technician can record VFD parameters for a piece of equipment: maximum Hz, operating Hz, minimum Hz, PID setpoint, PID gain (P), PID integral (I), PID derivative (D), and free-form notes
- FR30: Technician can record BMS/controller configuration data: controller model, firmware version, setpoints, and free-form configuration notes
- FR31: Technician can record refrigerant data per equipment: refrigerant type (dropdown: R-22, R-410A, R-134a, R-32, R-407C, R-454B, other), nominal charge (lbs), actual charge measured (lbs), measurement date, annual leak rate (%), and technician 608 cert number
- FR32: Technician can view VFD, controller, and refrigerant data on the equipment record with a dedicated "Settings" tab
- FR33: Technician can maintain a history of VFD/controller changes with dates and optional notes

### Data Export & Portability

- FR34: Technician can export all equipment data as a CSV file (all sites, all records, all fields including notes)
- FR35: Technician can export a single Site as a formatted PDF report including all equipment, service notes, photos, and VFD/refrigerant data
- FR36: Technician can export a single equipment record as a formatted PDF including full service history, photos, and all structured fields
- FR37: Technician can share an exported PDF via any iOS/Android share target (email, AirDrop, cloud storage, messaging)
- FR38: Technician can delete their entire account and all associated data (CCPA self-service, processes within 30 days)

### User Account & Subscription

- FR39: New user can register with email and password; existing user can sign in
- FR40: User can reset their password via email link
- FR41: User can view their current subscription tier and usage (equipment count, scan count)
- FR42: User can upgrade from Free to Solo or from Solo to Professional within the app
- FR43: User can view, cancel, or modify their subscription from within the app (RevenueCat managed)
- FR44: System enforces Free tier limits (25 equipment records, 20 AI scans/month) and prompts upgrade at the limit

### Offline & Sync

- FR45: All equipment records, service notes, and cached photos are accessible without internet connection
- FR46: All create, update, and delete operations made offline are queued and synced to Supabase when connectivity resumes
- FR47: System displays an unobtrusive indicator showing count of unsynced changes
- FR48: Sync conflicts (same record edited on two devices offline) are resolved by last-write-wins, with both versions preserved in an audit log

---

## Non-Functional Requirements

### Performance

- App cold start time: < 2 seconds on a Samsung Galaxy A32 (Android 12, 4GB RAM)
- Equipment list scroll: 60fps for lists up to 500 items
- Equipment record load from local SQLite: < 300ms
- AI nameplate scan end-to-end (camera capture → result displayed): < 4 seconds on 4G LTE
- Background sync must not cause > 10% degradation in foreground UI responsiveness

### Reliability

- Offline queue durability: Unsynced operations must survive app termination and device restart; stored in SQLite, not in-memory
- Zero data loss tolerance: Under no circumstances does a confirmed local write fail to eventually reach Supabase (barring account deletion); retry with exponential backoff
- Uptime target (Supabase + app): 99.5% monthly; scheduled maintenance during US off-peak hours (2–5 AM ET)
- Push notification delivery: Filter reminder notifications must deliver within 2 hours of scheduled time; use Expo's reliable delivery queue

### Security

- All data encrypted at rest in Supabase (AES-256); in transit via TLS 1.3
- Supabase Row Level Security (RLS) enforces that users can only read/write their own records — enforced at the database layer, not application layer
- Authentication tokens stored in device Secure Enclave (iOS Keychain / Android Keystore) via Expo SecureStore; never in AsyncStorage
- API keys (Gemini Vision, Supabase service key) stored server-side in Supabase Edge Functions — never embedded in the mobile app binary
- Photo and document URLs are signed (Supabase Storage signed URLs with TTL) — not public by default

### Scalability

- Initial architecture supports 10,000 active users without infrastructure changes
- Supabase free tier handles MVP; upgrade to Pro at 500+ active users
- Photo storage: Supabase Storage scales horizontally; per-user storage quota tracked and enforced by subscription tier
- Database: Supabase PostgreSQL with connection pooling; RLS policies ensure query isolation

### Accessibility

- iOS Dynamic Type support: all text scales correctly from smallest to largest system font setting
- Sufficient color contrast: all text meets WCAG AA (4.5:1 for normal text, 3:1 for large text)
- VoiceOver (iOS) and TalkBack (Android) compatibility for core navigation flows
- Touch targets: minimum 44×44pt (iOS HIG minimum) for all interactive elements
- Note: TechLog's primary users work in physically demanding environments; large touch targets and high contrast are user experience requirements, not just accessibility checkboxes

### Integration

- **Supabase:** Primary backend; authentication, database, file storage, edge functions — all managed via Supabase SDK
- **RevenueCat:** Subscription management across App Store and Google Play; handles entitlement validation, receipt validation, and subscription state sync
- **Google Gemini Vision API:** Nameplate scan AI; fallback to OpenAI GPT-4o Vision if Gemini unavailable
- **Expo Push Notifications:** Filter reminders; uses Expo's managed push infrastructure
- **Bluon API (Phase 2):** Equipment manufacturer data lookup; integration requires Bluon partnership agreement
- **PostHog:** Product analytics; privacy-preserving event tracking; self-hosted option available

---

*PRD Created: 2026-12-15*
*Based on Product Brief: 2026-12-14*
*Based on Market Research: 2026-12-14*
*Next Step: Architecture — create technical architecture decisions using this PRD as foundation*
