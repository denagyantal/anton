---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: [ideas/shortlisted/hvac-tech-personal-documentation.md, _bmad-output/planning-artifacts/market-research-hvac-tech-personal-documentation.md]
workflowType: product-brief
lastStep: 6
idea: hvac-tech-personal-documentation
date: 2026-12-14
author: Root
---

# Product Brief: HVAC Technician Personal Equipment Documentation

---

## Executive Summary

**TechLog** is a mobile-first equipment documentation app built exclusively for individual commercial and industrial HVAC technicians — the first personal tool in a market where every competing product is designed for the company, not the tech.

The problem is concrete and persistent: 150,000–176,000 commercial HVAC technicians in the US manage 50–200+ pieces of equipment across multiple client sites with no purpose-built tool. Their current stack is Excel, scattered phone gallery photos, paper binders in the truck, and institutional memory. When they change employers, their knowledge walks out the door — or gets locked in a company FSM they can no longer access.

TechLog solves this with an offline-first mobile app that travels with the technician, not the company. Scan a barcode or QR code → pull up the full record for that piece of equipment: serial number, filter size, photos, VFD/controller settings, service notes, and IOM manuals — all accessible without a cell signal in a basement mechanical room.

The market is real and growing (440,900 US HVAC technicians, 11% projected growth through 2035). Direct competition has emerged (Equipment Tracker Pro at $9.99/mo) but has not achieved market dominance — 10 App Store reviews as of December 2026. The window is open but time-bound.

**Key opportunity metrics:**
- 150,000–176,000 SAM (commercial/industrial multi-site techs)
- $9–15/mo price point validated by two direct competitors
- $10,000 MRR achievable at 1,000 paying subscribers (< 1% penetration)
- 4–6 week MVP build using React Native + Supabase + Gemini Vision
- Primary differentiation: VFD/controller settings fields + data portability — both underserved by current competitors

**Decision: BUILD** — Tier 2 opportunity with clear path to $10K MRR at 12 months and $25K+ MRR at 18 months through B2B expansion.

---

## Core Vision

### Problem Statement

Commercial and industrial HVAC technicians who manage 50–200+ pieces of equipment across multiple client sites have no personal, portable tool for equipment documentation. Every field service management product on the market is bought by the company and owned by the company — the individual tech's knowledge, notes, photos, and site records live in employer systems they lose access to when they change jobs.

The status quo: serial numbers in a pocket notebook, filter sizes memorized or re-looked up on each visit, VFD settings undocumented and stored only in the tech's head, photos buried in an unstructured camera roll with no captions, IOM manuals as random PDFs across multiple devices, and service history living in an employer FSM that belongs to the business — not the person doing the work.

One Reddit thread from March 2026 on r/HVAC crystallizes the demand precisely: a commercial tech asked for "free or very inexpensive software coming out of my own pocket" to track serial numbers, filter sizes, site-specific manuals, photos, VFD settings, and controller configs across 100+ pieces at multiple sites. The qualifier "coming out of my own pocket" is the key signal — this tech is not waiting for employer approval. They want to solve this personally, today, for a price they'd pay themselves.

A separate incident — Wintac's activation servers going offline post-acquisition, stranding an entire 25-person team without access to their operational history — illustrates the company-level version of the same problem: software that holds your data hostage and can disappear without warning.

### Problem Impact

**For the individual technician:**
- Time lost re-discovering information on return visits (filter sizes, belt sizes, VFD parameter settings)
- Professional credibility risk when arriving at a site unprepared
- Knowledge loss when changing employers — years of built-up site familiarity evaporates
- Physical inability to access digital records in basement mechanical rooms and RF-shielded spaces without offline support
- Safety risk from undocumented refrigerant charge data and controller configurations

**For the industry:**
- 110,000+ unfilled HVAC positions mean individual techs carry larger site portfolios than ever before
- EPA Section 608 refrigerant compliance documentation requirements are growing — structured per-unit tracking is becoming a regulatory need
- ServiceTitan's move upmarket leaves the individual-tech segment completely unserved by quality tooling

**Business impact of the gap:**
- At $10/mo per tech, 5% penetration of the 150K-tech SAM = $900K ARR — a meaningful lifestyle business
- Adjacent trades (plumbing, electrical, commercial refrigeration, BAS technicians) represent 300K+ additional addressable technicians with identical documentation needs

### Why Existing Solutions Fall Short

| Solution | Why It Falls Short |
|----------|-------------------|
| **ServiceTitan / Jobber / HCP** | Company-level tools, $199–$500+/month, company owns the data, no individual-tech purchase path |
| **Equipment Tracker Pro** ($9.99/mo) | Closest direct competitor — but only 10 App Store reviews, no VFD/controller settings fields (unconfirmed), no "data portability" marketing angle, free tier capped at 10 AI scans |
| **HVAC Equipment Locator** (Free + $9.99 IAP) | Aging UX, document upload broken (user complaint), no AI nameplate scanning, persistent cloud-sync upsell messaging |
| **Klimat** ($10/mo) | Full FSM tool (scheduling, dispatch, invoicing) — overly complex for a tech who just wants personal equipment records; international-first |
| **Bluon** (Free) | Reference tool only — provides manufacturer specs and manuals but cannot store site-specific records (which unit is on rooftop 3, what filter size was used, what notes the tech made) |
| **Excel / OneNote / Camera Roll** | No structure, not searchable by site/equipment, fails offline in a useful way, no reminders, no barcode scan |
| **XOi Vision** ($500–$800/mo+) | Enterprise only, company-level, requires team adoption — out of reach entirely for individual techs |

**The fundamental gap:** Every tool either serves the company (not the tech) or serves reference needs (not personal records). No product exists that lets an individual HVAC technician build and own a portable personal database of every site and every piece of equipment they service.

### Proposed Solution

**TechLog** — the personal site database for commercial HVAC technicians.

TechLog is an offline-first mobile app (iOS + Android) that travels with the technician. Its core loop is designed for field use:

1. **Arrive at a site** → open TechLog → select the site
2. **Walk to a piece of equipment** → scan its barcode or QR code → equipment record opens instantly
3. **See everything relevant:** serial number, model, install date, last filter change, photos with captions, VFD settings, service notes history, IOM manual
4. **Add a service note** → dictate or type findings and work done → save with timestamp
5. **Leave with confidence** that every piece of equipment is documented and that data is theirs — forever

The app works fully offline. Data syncs to Supabase cloud when the tech gets back on WiFi. If a tech leaves their employer tomorrow, their records come with them. If they want to export everything, one tap generates a CSV or PDF.

**Core value propositions:**
- **Individual ownership** — tech's data, not the company's; persists across employers
- **Offline-first** — full functionality in basements, mechanical rooms, and RF-shielded spaces
- **Scan to record** — zero typing to pull up a unit; built for the field, not the office
- **VFD/controller settings** — structured fields for the high-skill documentation that no cheap tool addresses
- **No company approval needed** — $9.99–$14.99/mo is a personal purchase, below any expense threshold

### Key Differentiators

**1. VFD/Controller Settings as a First-Class Feature**
No competitor under $50/month offers structured fields for variable frequency drive parameters, BMS/controller configurations, and refrigerant charge data. For commercial and industrial techs, this is the most critical and most underdocumented data type. Techs currently store this in their heads or on sticky notes. TechLog will be the first app to give them a proper home for it.

**2. Data Portability as a Marketing Pillar**
"Your data follows you, not your employer." No competitor markets this angle despite it being a top psychographic driver. The Wintac stranding event (activation servers offline → 25 employees locked out of operational history) is a visceral illustration of why this matters. TechLog will make free, complete data export (CSV/JSON/PDF) a prominent feature and market the portability angle directly.

**3. Bluon Integration Opportunity**
Bluon has 35M+ HVAC units, 500K+ models, and 5M parts SKUs in a free reference database. Rather than competing, TechLog can integrate: scan a nameplate → auto-pull the manufacturer specs from Bluon's database → pre-fill the equipment record. This eliminates the biggest data-entry friction in onboarding and leverages Bluon's investment in a data moat TechLog could never build independently.

**4. Pricing Gap Fill**
Equipment Tracker Pro prices at $9.99/mo (Solo) → $39.99/mo (5-seat Team) with no middle tier. TechLog will offer a $14.99/mo "Professional" tier (unlimited equipment, unlimited sites, VFD fields, document storage, voice notes, PDF export) that serves the power-user solo tech who doesn't need a team but needs more than the basic tier.

**5. Community-First Launch**
The demand for this product was first expressed publicly in r/HVAC. TechLog will respond directly to that community — building in public, recruiting beta testers from the original thread, and launching with "I built the app you asked for" authenticity. This positions the product as genuinely community-driven rather than a corporate product that happens to target HVAC techs.

---

## Target Users

### Primary Users

**Persona 1: Marcus, the Multi-Site Commercial HVAC Journeyman**

- **Background:** 8 years in the trade, journeyman license, works for a mid-sized commercial HVAC company in the Southeast. Earns $68,000/year. Services 12–15 commercial accounts: office buildings, medical clinics, a shopping mall, and two industrial facilities.
- **Daily reality:** Dispatched to 4–6 service calls per day across different sites. Spends the first 15 minutes of every new-site visit "walking the building" to find units and re-learning the layout. Has a notebook in his truck with serial numbers but it's 3 years old and incomplete. Photos from nameplates are buried in his camera roll with no labels — he has to scroll through 2,000 photos to find the one he needs.
- **The pain:** He just changed employers six months ago. All his notes from 7 years at his previous company are gone — locked in their ServiceTitan account. He had to restart his site knowledge from zero. He now actively looks for a way to own his own records.
- **Current workarounds:** Google Sheets for serial numbers, iPhone camera roll for photos (no captions), paper notepad for VFD settings, memory for filter sizes.
- **What he needs TechLog to do:** Let him build a personal database he owns regardless of where he works. When he walks up to a rooftop unit, he wants to scan it and immediately know the filter size, the last service date, and what the VFD was set to.
- **Willingness to pay:** $9.99–$14.99/mo without question. He pays $12/month for a refrigerant reference app already. This is less than a coffee per week.
- **"Aha!" moment:** First time he scans a barcode on a unit he serviced 6 months ago and his notes, photos, and filter size come up instantly — without opening his notebook or scrolling through photos.

**Persona 2: Diane, the Senior Industrial HVAC Specialist**

- **Background:** 15 years in the trade, EPA 608 universal certification, specializes in industrial HVAC at manufacturing facilities and cold storage. Earns $84,000/year. Manages documentation for 200+ pieces of complex equipment at 4 industrial clients.
- **Daily reality:** Spends 60% of her time at two anchor clients where she services chillers, cooling towers, air handlers, VFDs, and BMS systems. The other 40% is split across two other facilities. Equipment complexity is high: each unit has refrigerant charge data, VFD parameter sets, controller configurations, and compliance documentation requirements.
- **The pain:** EPA Section 608 requires documentation of refrigerant leak rates and charge amounts per unit. She currently keeps this in a binder per facility. It's functional but not searchable, not portable, and not shareable. She's been asked twice by clients to produce service documentation for specific equipment — it took her an hour each time to find the right binder and compile the info.
- **Current workarounds:** Per-facility binders, Excel for refrigerant logs, email to self for important specs.
- **What she needs TechLog to do:** Structured fields for refrigerant data, VFD settings, and controller configs. The ability to search across all equipment by any field. PDF export of a complete site report for client handoffs.
- **Willingness to pay:** $14.99/mo (Professional tier). This is a tool she'd expense as a professional development cost.
- **"Aha!" moment:** When a client asks her for the last 12 months of service history on a specific chiller and she can produce a PDF report in 30 seconds from her phone.

### Secondary Users

**Persona 3: Small HVAC Shop Owner (future B2B tier)**

- **Background:** Runs a 3-person HVAC company. All three techs already use TechLog personally. He wants shared visibility into what his team has documented so he can answer client questions and do better job costing.
- **Role in adoption:** Not the initial target, but the natural B2B expansion path once individual-tech traction is established.
- **What he needs:** Shared equipment records visible to all three techs, supervisor read access, job costing integration.
- **Pricing:** $29–$49/month (Team tier, 3–5 seats) — Year 2 feature.

**Note:** The employer/company is explicitly NOT the target buyer for the initial product. The tech is both the user and the buyer.

### User Journey

**Marcus's Journey with TechLog:**

**Discovery (Month 0)**
Marcus is on r/HVAC during his lunch break and sees a post from the developer: "Built an app based on a thread in this community — here's TechLog for techs who want their own equipment database." He recognizes his own problem in the description. He taps the App Store link.

**Onboarding (Day 1)**
Downloads the free tier. Creates his first site: "Summit Medical Center." Adds the first unit: a Carrier rooftop AHU. Scans the nameplate with his phone camera — the app reads the model number and auto-pulls specs from the Bluon integration. He adds the filter size (20x25x2), takes a photo of the filter cabinet with a caption, and types his first service note. Total time: 4 minutes. He's immediately thinking about all the other sites he needs to add.

**Core Usage (Months 1–3)**
Over 6 weeks, Marcus builds out 3 of his 12 sites with 60+ equipment records. He upgrades to the Solo tier ($9.99/mo) when he hits the free-tier equipment limit. He starts using TechLog on every service call: scan → check record → update notes → move on. The filter-size reminder fires for two units at Summit Medical Center and saves him an emergency trip to the supply house.

**Success Moment (Month 2)**
His employer calls and says a client is asking about the service history on a specific air handler at a building Marcus services. Marcus pulls up the record in 10 seconds, reads off the last 4 service visits with dates and findings, and emails the PDF export to his supervisor. His supervisor asks how he had all that. "My personal app."

**Long-Term (Month 6+)**
Marcus has 11 of his 12 sites documented, 140+ equipment records. He upgrades to the Professional tier for VFD fields and PDF reports. When his employer changes FSM systems (again), Marcus feels no impact — his personal database is unaffected. When a co-worker mentions they lost all their site notes in a company software migration, Marcus shows them TechLog. Word-of-mouth conversion.

---

## Success Metrics

### User Success Metrics

TechLog succeeds for users when:

1. **Scan-to-record in under 60 seconds** — The core workflow (walk up to equipment → scan → see full record) must work without friction. If it takes more than 3 taps or 60 seconds, we've failed.

2. **Equipment database completeness per user** — A tech who has entered fewer than 10 equipment records has not yet experienced TechLog's value. Target: 70% of paying users have 25+ records within 30 days of subscribing.

3. **Offline reliability** — 100% of core read and write operations must function without internet. Zero data loss on sync. This is a hard technical requirement, not a nice-to-have.

4. **Free-to-paid conversion** — User finds value in free tier → upgrades. Target: 20% free-to-paid conversion within 60 days.

5. **Churn below 5%/month** — Once a tech has 50+ equipment records, switching cost is high. High churn (> 8%) signals the product isn't sticking before the data moat forms. This is the leading indicator that something is wrong with onboarding or core UX.

**User value moments (qualitative signals to watch for in reviews and community feedback):**
- "I found the filter size I needed without calling the office"
- "My data survived a company software change"
- "I pulled up service history in front of a client in 10 seconds"
- "I finally have all my VFD settings in one place"

### Business Objectives

**12-Month Goals (by December 2027):**

| Objective | Target |
|-----------|--------|
| Monthly Recurring Revenue | $10,000 MRR |
| Paying subscribers | 1,000 |
| App Store installs | 8,000 |
| App Store rating | ≥ 4.5 stars |
| Monthly churn | < 5% |

**18-Month Goals (by June 2028):**

| Objective | Target |
|-----------|--------|
| MRR | $25,000 |
| Paying subscribers | 2,500 (solo + early B2B) |
| B2B team accounts | 50+ (small shops using Team tier) |
| Adjacent trade expansion | Beta access for plumbing or commercial refrigeration techs |

**Strategic objectives:**
- Establish TechLog as the default recommendation in r/HVAC and r/ProHVACR when techs ask for documentation tools
- Build a Bluon API partnership that creates a defensive moat around data import
- Position for potential acquisition by ServiceTitan, XOi, or Bluon at $1M+ ARR (3–5× revenue multiple = $3–5M exit)

### Key Performance Indicators

**Acquisition:**
- App Store installs: 2,000 by Month 3 / 8,000 by Month 12
- CAC (blended): < $15 per paying subscriber
- Primary organic channels: App Store search + r/HVAC (target $0 CAC from community)

**Engagement:**
- Day-7 retention: ≥ 55% (benchmark for utility apps)
- Monthly active users / total subscribers: ≥ 70% (techs should use TechLog on every service call)
- Average equipment records per active user: ≥ 40 by Month 3 (proxy for stickiness)
- Scan feature usage: ≥ 60% of active users use barcode/QR scan weekly

**Revenue:**
- Free-to-paid conversion rate: ≥ 15% by Month 3, ≥ 20% by Month 6
- Solo → Professional upgrade rate: ≥ 25% (indicates VFD fields and PDF export create real value)
- Annual plan adoption: ≥ 30% of paying subscribers (reduces churn, improves cash flow)
- LTD launch revenue: $24,500 target (500 × $49 lifetime deal in first 90 days)

**Retention:**
- Monthly churn: < 5% at Month 6, < 4% at Month 12
- Net Revenue Retention: ≥ 100% (upgrades offset churn)

**Community:**
- r/HVAC launch post: ≥ 50 comments
- Organic forum mentions per month: ≥ 10 by Month 6
- App Store review response rate: 100% (builds trust with trades community)

---

## MVP Scope

### Core Features

The MVP must solve the core problem completely for the primary user: a tech can walk up to any piece of equipment at any site they service and immediately pull up everything they need to know, then add or update information without being online.

**P0 — Must ship at launch (without these, the product doesn't exist):**

| Feature | Description |
|---------|-------------|
| **Site + Equipment Tree** | Hierarchical structure: Sites → Equipment. Each equipment record stores make, model, serial number, install date, equipment type (AHU, RTU, chiller, VFD, etc.), and location notes. Search across all sites or filter by site. |
| **Offline-First Architecture** | Full read/write capability without internet. SQLite local storage + Supabase cloud sync on reconnection. Zero data loss on sync. This is the technical foundation everything else sits on. |
| **AI Nameplate Scan** | Phone camera → scan equipment nameplate → auto-extract model number and populate the record. Use Google Gemini Vision API or OpenAI GPT-4o Vision. Cost: ~$0.001–0.003 per scan. Included at a generous limit in free tier (20 scans/month). |
| **Photo Gallery per Unit** | Multiple captioned photos per equipment record. Photos stored locally, sync to Supabase Storage on WiFi. Unlimited on paid tiers. Required for filter cabinet labels, wiring diagrams, control board photos, VFD screen settings. |
| **Service Notes Log** | Date-stamped, text notes per equipment, per visit. Searchable by keyword. Required to replace the pocket notebook and Excel notes. |
| **Filter/Consumable Tracking** | Filter size field, last-replaced date, replacement interval, reminder notification. Required for the most common use case in the original Reddit thread. |

**P1 — Ships in first 30 days post-launch (required for Professional tier and differentiation):**

| Feature | Description |
|---------|-------------|
| **VFD/Controller Settings Fields** | Structured form fields for variable frequency drive parameters (Hz setpoints, PID settings, speed references), BMS/controller configurations, and refrigerant charge data (refrigerant type, nominal charge, actual charge, leak rate). This is the primary differentiator vs Equipment Tracker Pro. |
| **QR Code Generation + Scan** | Generate printable QR codes for equipment records. Tech prints QR stickers, applies to unlabeled equipment, and scans on return visits. Walk up → scan → record opens. |
| **Document Attachment** | Attach IOM manuals, warranty cards, spec sheets, and submittal documents to equipment records. View offline. Required for the "manuals in the truck" replacement use case. Storage via Supabase. |
| **Data Export (CSV + PDF)** | Export full site report or individual equipment records as PDF. Export entire database as CSV. This is the data portability differentiator — market it prominently. |

**P2 — Ships in first 60–90 days (engagement and expansion features):**

| Feature | Description |
|---------|-------------|
| **Voice-to-Text Service Notes** | Dictate service notes hands-free. Required for tight mechanical rooms where typing is impractical. Differentiator vs all existing tools. |
| **Custom Fields** | Allow techs to add custom fields per equipment type (e.g., boiler-specific fields, commercial refrigeration case temps). Increases depth of use for industrial techs. |
| **Share Equipment Record** | Generate a shareable link or PDF for a specific equipment record. Allows tech to share with a co-worker or supervisor without requiring them to have TechLog. |

### Out of Scope for MVP

The following features will NOT be in the MVP. They are deferred explicitly to prevent scope creep and to maintain a 4–6 week build timeline.

| Feature | Why Deferred |
|---------|--------------|
| **Job scheduling / dispatch** | This is Klimat's territory and makes TechLog an FSM — which creates the wrong positioning. TechLog is a personal equipment database, not a business management tool. |
| **Invoicing / payments** | Same as above — adds employer-side complexity that conflicts with the individual-tech value proposition. |
| **Team accounts / multi-user** | B2B tier is a Year 2 initiative. Building team infrastructure in MVP adds 4–6 weeks of complexity for a use case that is not the launch target. |
| **Customer-facing portal** | The employer or building owner does not interact with TechLog in the MVP. This is a future B2B feature. |
| **Parts ordering integration** | Bluon's PartsConnect covers this territory. Pursue integration, not competition. |
| **Diagnostic tools / calculations** | MeasureQuick owns this lane. TechLog is a documentation app, not a diagnostics tool. |
| **Desktop web app** | Mobile-first. Techs are in the field. Web portal is a Phase 3 feature for supervisors. |
| **Multi-language support** | US market first. International expansion is Year 2+. |

### MVP Success Criteria

TechLog's MVP is considered successful and ready to scale when:

1. **100 paying subscribers within 90 days of launch** — this validates that individual HVAC techs will convert from free to paid and that the core workflow creates enough value to justify a monthly charge.

2. **App Store rating ≥ 4.5 stars with ≥ 25 reviews** — trades community trust is built on peer reviews. A sub-4.0 rating within the first 90 days signals a product problem, not a marketing problem.

3. **Day-30 retention ≥ 45%** — if fewer than half of users who installed the app are still using it at Day 30, the core loop is broken.

4. **Offline works as advertised** — zero user complaints about data loss on sync in the first 30 days. This is a hard requirement: one data-loss incident in a small community spreads fast.

5. **At least 3 organic community mentions** in r/HVAC, r/ProHVACR, or HVAC-Talk.com that the team did not initiate — this signals authentic word-of-mouth beginning.

**Go/no-go decision point at Day 90:** If 100 paying subscribers and 4.5+ App Store rating are achieved, proceed to full Professional tier launch, B2B outreach, and trade forum advertising. If not, diagnose: is it a channel problem (low discoverability) or a product problem (low conversion after trial)?

### Future Vision

**Year 1 (Months 6–12): Professional Tier and Community Dominance**
- VFD fields and PDF reports driving Professional tier upgrades
- Bluon API integration live — scan nameplate → auto-fill from Bluon database — becomes a headline feature
- Voice-to-text notes shipped
- TechLog is the default recommendation on r/HVAC when techs ask for documentation tools

**Year 2: B2B Expansion**
- Team tier ($29–49/mo) for small HVAC shops (1–5 techs) where individual tech adoption creates organic B2B demand
- Shared equipment records visible to all techs on a team account
- Supervisor reporting: "What did my techs document this week?"
- Target: 50 team accounts at $39/mo average = $2K additional MRR

**Year 2–3: Adjacent Trades Expansion**
The documentation need is identical for:
- **Commercial plumbing and piping maintenance techs** — pump serial numbers, valve locations, maintenance logs
- **Commercial refrigeration technicians** (grocery stores, cold storage) — EPA leak rate compliance is an even stronger regulatory driver than HVAC
- **Building automation systems (BAS) technicians** — complex controller configurations with no personal tool
- **Commercial kitchen equipment service technicians**

Each vertical is a TechLog clone with industry-specific equipment types and custom fields. Same codebase, different field templates, different App Store listing, different community channels.

**Long-term vision (3–5 years):**
TechLog becomes the professional field tech's personal knowledge base — the equivalent of a CRM for sales reps, but for field service technicians. At $1M+ ARR with a database of equipment records and tech relationships, TechLog is an attractive acquisition target for ServiceTitan ($199+/user FSM wanting downmarket penetration), XOi (enterprise equipment documentation wanting individual-tech adoption), or Bluon (building a full-service tech platform from their reference-data foundation).

**Two-sided platform opportunity (Year 3+):**
Individual techs build personal databases → building owners pay for read access to consolidated equipment history for their facilities → creates a B2B2C revenue stream on top of the existing B2C tech subscriptions. The tech's labor builds the data asset; the building owner pays for access to it.

---

## Competitive Positioning Summary

| | TechLog | Equipment Tracker Pro | HVAC Equipment Locator | Klimat |
|--|--------|----------------------|----------------------|--------|
| **Target user** | Individual HVAC tech | HVAC techs, facility mgrs, homeowners | HVAC technicians | Small HVAC teams |
| **Price** | $9.99–$14.99/mo | $9.99/mo | Free + $9.99 IAP | $10/mo |
| **VFD/Controller fields** | ✅ (differentiator) | ❓ Unknown | ❌ | ❌ |
| **Data portability** | ✅ (marketing pillar) | ❌ | Partial | ❌ |
| **Offline-first** | ✅ | ✅ | ✅ | ✅ |
| **AI nameplate scan** | ✅ | ✅ | ❌ | ❌ |
| **Bluon integration** | ✅ (target) | ❌ | ❌ | ❌ |
| **Community origin** | ✅ (r/HVAC) | ❌ | ❌ | ❌ |
| **Market traction** | New | 10 reviews | Established, aging | Early stage |

**Positioning statement:** TechLog is the only HVAC tech equipment app built around your data, not your company's — with VFD/controller settings, offline-first reliability, and guaranteed data portability across employers.

---

## Go-to-Market Strategy

### Launch Sequence

**Pre-launch (60 days):**
- Build in public on r/HVAC: "Building an app based on thread 1jcmia4 — what would make it perfect?" Post weekly build updates.
- Recruit 20 beta testers from r/HVAC and r/ProHVACR (commercial multi-site techs specifically)
- iOS TestFlight + Android Open Testing for beta
- Collect 5–10 written testimonials with specific equipment documentation scenarios

**Launch (Day 0):**
- App Store submission with optimized keywords: "HVAC equipment tracker", "HVAC tech app", "equipment serial number tracker", "HVAC service log"
- Screenshots designed around the core workflow: scan nameplate → equipment record opens → see filter size, service history, VFD settings
- LTD pricing: $49 lifetime Professional tier for first 90 days / first 500 customers
- r/HVAC launch post: "I built the app you asked for in [link to thread 1jcmia4]" — authentic community response, not advertising

**Post-launch (Months 1–6):**
- HVAC-Talk.com Tools & Software forum post
- Outreach to 3–5 HVAC YouTube channels for equipment documentation segment feature (Eric Mele, HVAC School)
- LinkedIn HVAC Technician communities
- RSES member newsletter

### Pricing at Launch

| Tier | Monthly | Annual | LTD (90-day launch offer) |
|------|---------|--------|--------------------------|
| **Free** | $0 | — | — |
| **Solo** | $9.99 | $79.99 | — |
| **Professional** | $14.99 | $119.99 | $49 one-time |

**Free tier limits:** 20 AI nameplate scans/month, up to 25 equipment records total. Enough to experience the value; not enough for a commercial tech's real portfolio.

---

## Technical Architecture Direction

**Recommended stack (proven by Equipment Tracker Pro and Klimat):**
- **Frontend:** React Native with Expo — single codebase for iOS and Android
- **Backend:** Supabase — Postgres database, file storage, authentication, real-time sync
- **Local storage:** SQLite via Expo SQLite — offline-first foundation
- **AI nameplate scan:** Google Gemini Vision API or OpenAI GPT-4o Vision (~$0.001–0.003/scan)
- **QR generation:** react-native-qrcode-svg (open source)
- **PDF export:** react-native-html-to-pdf or server-side Puppeteer

**Build timeline:** 4–6 weeks to MVP (Solo tier features only)
**Team size:** 1 developer + 1 part-time designer

**Critical technical requirements (non-negotiable):**
1. Offline write operations must queue and sync reliably — no data loss
2. AI scan must work in low-light mechanical rooms (image enhancement preprocessing)
3. Photo sync must be bandwidth-efficient (compress before upload, download on demand)
4. App must launch in < 2 seconds on a 3-year-old mid-range Android device

---

## Risk Register

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| Equipment Tracker Pro gains significant traction before launch | High | High | Launch within 90 days. Win on VFD fields + community origin + data portability |
| Low ARPU requires volume | Very High | Medium | Accept $12/mo ARPU model; design for 2,000+ subscribers. Volume marketing via App Store |
| Employer data ownership disputes | Medium | Medium | ToS: tech's service notes are their personal records; client equipment data should live in employer FSM |
| Offline sync causes data loss | Low | Very High | Extensive offline testing protocol; conflict resolution strategy in schema design |
| App Store algorithm changes | Medium | Medium | Diversify channels (forums, YouTube, B2B outreach) early |
| Bluon adds personal equipment database | Medium | High | Move fast; Bluon's model is free-with-parts-commission — subscription revenue conflicts with their model |
| Market ceiling too low | Very High | Low | This is a lifestyle/small business play targeting $500K–$1M ARR. That's the design. |

---

*Product Brief completed: 2026-12-14*
*Based on market research conducted: 2026-12-14*
*Next step: Create PRD (Product Requirements Document) using this brief as foundation*
