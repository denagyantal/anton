---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/warehouse-inventory-lookup.md
  - _bmad-output/planning-artifacts/market-research-warehouse-inventory-lookup.md
workflowType: 'product-brief'
lastStep: 6
project_name: 'warehouse-inventory-lookup'
product_name: 'ScanSpeed'
user_name: 'Root'
date: '2026-12-05'
author: Root
---

# Product Brief: ScanSpeed — Fast Inventory Lookup Layer for Small Warehouses & Distributors

---

## Executive Summary

ScanSpeed is a **non-replacement inventory lookup overlay** for small warehouses and local distributors (plumbing supply houses, HVAC parts distributors, electrical wholesalers) trapped on legacy WMS/ERP systems that take 30-45 seconds to return a single inventory query.

The core value proposition is deceptively simple: a barcode-scan UI that queries the existing ERP in real time, returning results in under 2 seconds. No data migration. No IT project. Set up in one afternoon.

The pain is severe and architecturally permanent. Epicor Eclipse — the category leader for HVAC, electrical, and plumbing distribution with 1,100+ company installations — is structurally incapable of fast barcode-first lookup without a full database redesign. The same applies to Prophet 21 and Infor CloudSuite Distribution. These systems were built for 1990s batch processing; 50-200 daily inventory queries from dock workers and counter staff create $37K+/year in measurable waste per location (dock idle time, detention fees, missed counter sales).

The business opportunity: 15,000-20,000 US distributor locations with this exact problem, an unoccupied $149-249/location/month price band, and a GTM channel (HARDI, ASA, NAED associations) that provides direct access to warm decision-makers. The business reaches break-even at 51 paying locations ($10,149 MRR) — achievable within 12 months through association partnerships and LinkedIn outreach.

**Product:** ScanSpeed  
**Model:** $199/location/month SaaS | $999/location LTD option  
**MVP Build Time:** 3-4 weeks (Epicor Eclipse + Prophet 21 connectors, barcode scan UI, multi-branch inventory view)  
**Break-even:** 51 locations ($10,149 MRR)  
**TAM:** ~15,000-20,000 US locations × $199/month = $35.9M-$47.8M ARR

---

## Core Vision

### Problem Statement

Small distributors and warehouses in plumbing supply, HVAC parts, and electrical wholesale run on legacy ERP/WMS platforms — Epicor Eclipse, Prophet 21, Infor — that were architecturally designed for 1990s batch processing. These systems are physically incapable of returning real-time inventory queries in under 5 seconds against large transaction tables.

The result: every dock worker or counter staff member who scans a barcode or types a part number waits 30-45 seconds for a stock confirmation. At 50-200 daily queries per location, this compounds into measurable lost time, truck detention fees ($50-150/hour), and missed counter sales. The U.S. trucking industry pays an estimated $3.6B annually in detention charges — inventory lookup speed is a direct contributor at the dock.

This pain is documented at **Severity 4.5/5** (the second highest in a 39,000-complaint Indie Hackers dataset covering 5 distinct legacy WMS vendors, July 2026). Epicor's own user community forums document that barcode scanning "didn't have time to load data between each step." Blue Yonder's (JDA) support articles explicitly state that "as the size of transaction tables increases, queries take longer" — with no architectural fix in sight short of a full rewrite.

The operators experiencing this pain cannot fix it themselves. Full WMS replacement costs $500K-$1M+ and takes 6-18 months. No focused micro-SaaS overlay tool exists.

### Problem Impact

**Operational impact per location (conservative):**
- 100 queries/day × 30 seconds wasted per query = 50 minutes of pure wait time/day
- Dock workers: idle time during peak receiving/shipping windows
- Counter staff: customers waiting on stock confirmations, calls on hold, potential lost sales
- Truck idling: detention fees accumulate during dock waits partially caused by slow inventory lookup

**Financial impact per location (annual):**
- 100 queries × $200/hour dock idle rate × 0.5 minutes × 250 work days = ~$41,667/year in direct idle cost
- ScanSpeed at $199/location/month = $2,388/year
- **ROI: ~17x return in year one**

**Strategic impact:**
- Multi-location distributors cannot give consistent counter experiences across branches
- Branch-level inventory visibility requires phone calls between locations (5-10 minutes per lookup)
- Stale inventory data (batch-synced every 12 hours) leads to promise failures and customer dissatisfaction

### Why Existing Solutions Fall Short

| Solution Category | Why It Fails |
|---|---|
| Legacy ERP vendors (Epicor, Infor, P21) | Architecturally incapable of fast lookup without $500K+ full rebuild. The vendors know this — they're investing in next-generation cloud products (Epicor Kinetic), not fixing Eclipse. |
| SMB inventory tools (Fishbowl, inFlow, Cin7, Zoho) | All require full data migration away from the existing ERP. 6-18 month project, $50K-$500K cost. This is not a viable option for a 2-location plumbing supply house. |
| Enterprise API modernization (OpenLegacy) | Closest conceptual match, but minimum contract starts at $10,000+/year — 5x the annual cost of ScanSpeed. Targets Fortune 1000, not the sub-$100M distributor. |
| Custom integrations | One-off builds costing $5K-$50K+ per customer. Not productized, not repeatable, no ongoing support model. |

**The defining gap:** No productized, affordable, non-replacement overlay tool exists in the $100-300/location/month range for this specific use case. The gap between OpenLegacy's floor and the SMB market's ceiling is ScanSpeed's entire operating space.

### Proposed Solution

**ScanSpeed** is a thin API overlay that sits in front of the existing ERP/WMS without replacing it. The product intercepts inventory lookup queries from barcode scanners (USB or mobile camera), routes them through a pre-built connector to the customer's specific ERP API, and returns results in under 2 seconds — displayed in a clean, dock-optimized UI.

**How it works:**
1. Dock worker or counter staff scans a barcode (USB scanner or mobile phone camera)
2. ScanSpeed sends a real-time API query to the customer's Epicor Eclipse, Prophet 21, or Infor system
3. Results return in under 2 seconds — quantity on hand, location, and multi-branch availability
4. Worker confirms availability, adds to order, or routes to another branch — all in the ScanSpeed UI

**Key architectural principle:** Read-only API access to the existing ERP. Zero modification to the ERP data model. Zero migration. Zero IT project. Configured in one afternoon with ERP API credentials.

**MVP Integration Targets:**
- Epicor Eclipse (primary — highest pain, most concentrated in HVAC/plumbing)
- Epicor Prophet 21 (secondary — better REST API, broader distribution ERP market)

**Post-MVP Integration:**
- Infor CloudSuite Distribution (mid-market expansion)
- NetSuite Distribution (secondary market)

### Key Differentiators

1. **Non-replacement overlay** — The only product in the market that adds fast lookup without requiring ERP migration. "We don't touch your ERP, we just read from it" is the category-defining message.

2. **ERP-specific pre-built connectors** — Not generic middleware. ScanSpeed is built specifically for Epicor Eclipse and Prophet 21 — the exact systems causing the most pain in the target vertical. Customers see their ERP brand name in the marketing materials.

3. **Sub-2-second lookup guarantee** — A specific, measurable, demonstrable benchmark. Demo it in front of an ops manager next to their current 38-second Eclipse lookup and the sale is made.

4. **Per-location pricing that matches distributor thinking** — Distributors budget by branch/location. Per-seat SaaS creates friction (dock worker turnover is high). Flat $199/location/month eliminates the per-seat conversation entirely.

5. **Multi-branch inventory visibility** — See all branch stock from a single scan. Phone call to the other location is eliminated.

6. **One-afternoon setup** — Removes the "IT project" objection. The installation story is: provide API credentials, configure connector, train dock workers in 15 minutes.

7. **Permanent moat in legacy systems** — Epicor's architectural limitations are not being fixed. The installed base of legacy ERP in distribution is vast (10+ year migration horizon). Every year the problem persists is another year of ScanSpeed's value.

---

## Target Users

### Primary Users

**Persona 1: Marcus, Operations Manager at a Regional Plumbing Supply House**

- **Context:** Marcus manages a 3-location plumbing distributor in the Midwest. Each location has 8-12 counter and dock staff. They've been on Epicor Eclipse for 14 years. The thought of migrating off it is "not in the budget or the calendar."
- **Daily Reality:** Marcus gets 2-3 driver complaints per week about slow system response at the counter. His best counter rep has become the unofficial "workaround expert" — she knows which 20 parts are almost always in stock and skips the lookup for those. Everyone else waits.
- **Problem Experience:** At peak hours (8-11am and 1-3pm), the counter queue backs up because every lookup takes 30-40 seconds. HVAC contractors waiting for parts start calling other supply houses. Marcus estimates he loses 1-2 sales per day to this bottleneck.
- **Workarounds:** Printed stock lists (outdated by noon), phone calls to the warehouse floor, trained counter memory for fast-movers. All inadequate.
- **Buying Trigger:** A contractor tells Marcus that he started calling a competitor first because "your guys are always slow." Marcus starts Googling "faster Epicor Eclipse inventory lookup."
- **Decision Authority:** Can approve sub-$500/month tools without IT or owner sign-off.
- **Success Vision:** "Every lookup under 3 seconds. My counter staff stops apologizing to customers. My drivers stop idling."

**Persona 2: Dave, Owner of a 1-Location HVAC Parts Distributor**

- **Context:** Dave owns a single-location HVAC parts supply house with 15 employees. He's on Prophet 21. Revenue is $8M/year. He wears multiple hats — owner, purchasing director, occasional dock hand.
- **Daily Reality:** Dave's 3 counter staff handle 80-120 inventory queries per day. During peak season (summer and winter), it's 200+. He pays for the detention fees personally when trucks idle — he sees those invoice line items every month.
- **Problem Experience:** He had an IT consultant quote him $85,000 to migrate to a new inventory system. He said no. He's aware the problem exists but felt stuck — until a peer at the HARDI conference mentioned "a lightweight add-on that sits in front of your P21."
- **Buying Trigger:** Peer recommendation at a trade association event.
- **Decision Authority:** Full owner authority. Can decide same-day if shown ROI.
- **Success Vision:** "Pay for itself in detention fee savings within 2 months. My counter staff stops using sticky notes to track parts they know are in stock."

**Persona 3: Dock Worker / Counter Staff (End Users)**

- **Context:** 2-5 years at the supply house. Non-technical. Comfortable with barcode scanners — they've been using them for receiving for years. Frustrated with the current lookup experience but accepted it as "just how the system works."
- **Daily Reality:** They're the ones physically waiting for Eclipse or P21 to load. They've developed informal workarounds (memorized fast-movers, printed sheets, asking senior staff).
- **Success Vision:** Scan. See result in 2 seconds. Move on. That's it.
- **Adoption Requirement:** Must be simpler than current workflow. Any added complexity = rejection.

### Secondary Users

**IT Director / ERP Administrator (Gatekeeper Role)**

- **Context:** Present at mid-size distributors (5-50 locations). Protective of the ERP environment. Primary concern: "Will this break our system?"
- **Role:** Approval gatekeeper, not decision-maker. Needs technical reassurance.
- **Key Requirement:** Read-only API access documentation. Security scope documentation showing ScanSpeed cannot modify ERP data. Standard REST/SOAP API credential flow (no custom middleware installed on-premise).
- **Interaction:** Involved in setup call; ongoing interaction near-zero once live.

**Multi-Branch VP of Operations (Expansion Driver)**

- **Context:** At regional distributors with 5-20 locations. Runs efficiency initiatives. After a successful single-location ScanSpeed pilot, becomes the internal champion for rolling out to all branches.
- **Role:** Drives account expansion from 1 location to 10-20 locations.
- **Key Requirement:** Centralized dashboard showing lookup performance metrics across branches. Executive-level ROI summary.

### User Journey

**Marcus (Operations Manager) — Full Journey:**

1. **Discovery:** Google search for "Epicor Eclipse inventory lookup slow" or word-of-mouth from HARDI peer. Lands on a landing page titled "Fast inventory lookup for Epicor Eclipse users."

2. **Research:** Reads the ROI calculator on the marketing site. Inputs: 100 daily queries, 35 seconds average load time, $150/hour counter labor rate. Output: $21,875/year in idle labor. ScanSpeed: $2,388/year. ROI: 9x. He sends the calculator link to his office manager.

3. **Demo Request:** Books a 20-minute demo. The sales demo shows: (a) the current Eclipse lookup on a test system — 34 seconds, (b) the same query through ScanSpeed — 1.7 seconds. The contrast closes the conversation.

4. **Pilot Decision:** "Can we try one location first?" Month-to-month, no annual commitment. Single-location pilot at $99/month (early adopter pricing).

5. **Onboarding:** 90-minute setup call. ERP API credentials entered. Test barcode scans run. Counter staff shown the new UI (5-minute training). Go live.

6. **Aha Moment (Day 3):** Counter staff stops using the printed stock list. First unsolicited comment: "This is way faster." Marcus checks the dashboard — average lookup time: 1.4 seconds.

7. **Expansion (Month 2):** Marcus adds the other 2 locations. MRR: $597/month.

8. **Referral (Month 4):** At a local PHCC chapter meeting, Marcus tells two other supply house owners. One books a demo that week.

---

## Success Metrics

### Product Performance Metrics

| Metric | Target | Measurement Method |
|---|---|---|
| Inventory lookup latency (p95) | < 2 seconds | Automated per-query timing logged per customer session |
| Inventory lookup latency (p50) | < 1 second | Same |
| System uptime | > 99.5% | Infrastructure monitoring (critical: dock operations are time-sensitive) |
| API error rate | < 0.1% | Per-customer API call success/failure logs (silent failures are unacceptable) |
| Setup time (new location) | < 4 hours | Time from credential entry to first successful scan |

### Business Objectives

**12-Month Targets:**

| Objective | Target | Rationale |
|---|---|---|
| MRR at Month 12 | $10,149+ (51 locations) | Break-even threshold |
| Paying locations | 51+ | Based on $199/location/month model |
| Average locations per customer | 1.8 → 3.0 | Multi-location expansion after pilot success |
| Pilot-to-paid conversion | > 80% | Once dock workers use it, adoption is sticky |
| Monthly churn rate | < 3% | ERP-integrated tools have structurally low churn; target < 2% at Month 12 |

**24-Month Targets:**

| Objective | Target |
|---|---|
| MRR at Month 24 | $29,850 - $39,800 (150-200 locations) |
| ERP connectors live | 3 (Eclipse, P21, Infor) |
| Association partnerships active | 2 (HARDI + ASA) |

### Key Performance Indicators

**User Value KPIs:**
- **Lookup time reduction** — Baseline (pre-ScanSpeed) vs. post-adoption average lookup time per customer. Target: >90% reduction (35s → <2s).
- **Daily active usage rate** — % of dock/counter staff using ScanSpeed on a given workday. Target: >80% by Week 2 post-onboarding.
- **Workaround elimination** — Track whether customers stop using printed stock lists or phone lookups (via onboarding survey at Day 30 and Day 90).

**Business Growth KPIs:**
- **MRR growth rate** — 20%+ month-over-month in first 12 months.
- **Demo-to-pilot conversion** — >40% (high-intent buyers; short demo window).
- **NPS** — >50 (referral-driven growth requires high NPS in a word-of-mouth vertical).
- **Sales cycle length** — <30 days for single-location pilot (operations manager decides without IT).
- **Account expansion rate** — % of single-location customers adding a second location within 90 days. Target: >40%.

**Leading Indicators:**
- ERP-specific search traffic ("Epicor Eclipse slow inventory lookup") — indicates inbound demand without paid acquisition.
- Association vendor program applications submitted — leading indicator for channel traction.
- Pilot customer testimonials with specific ROI data — required for cold outreach effectiveness.

---

## MVP Scope

### Core Features

**Feature 1: ERP Connector — Epicor Eclipse**

The highest-pain integration. Eclipse runs on an older architecture with limited REST API capability; ScanSpeed will connect via ODBC/JDBC (database-level read access) rather than REST for maximum compatibility across Eclipse versions. Fallback: Eclipse API where available.

- Real-time inventory query: quantity on hand, location bin, committed quantity
- Multi-branch query: query all configured branch locations in a single scan
- Part search by barcode (UPC, SKU, manufacturer part number)
- Part search by text (partial part number, description)
- Result latency target: < 2 seconds at p95 for a 10M-row transaction table

**Feature 2: ERP Connector — Epicor Prophet 21**

P21 has a REST API (B2Sell and other integrators have proven the connectivity model). ScanSpeed will use the P21 REST API with connection pooling and query result caching (TTL: 30 seconds) to stay under API rate limits while delivering sub-2-second responses.

- Same inventory query fields as Eclipse connector
- API credential configuration (username/password or API key)
- Configurable cache TTL (default: 30s; adjustable per customer)

**Feature 3: Barcode Scan UI — Web App (Mobile + Desktop)**

A clean, dock-optimized web application accessible from any device with a browser. No native app required for MVP (reduces development complexity and app store friction).

- USB barcode scanner support (HID keyboard emulation — standard, no driver required)
- Mobile camera scanning via browser WebRTC (iOS Safari + Android Chrome)
- Result display: Part name, part number, quantity on hand, branch availability grid
- "Add to Order" shortcut: Creates a lightweight pending order list (email/print only in MVP)
- Multi-branch view: Side-by-side quantity on hand across all configured branches
- Optimized for gloves (large touch targets, high-contrast display)

**Feature 4: Location Configuration & Onboarding Flow**

Self-service setup wizard that reduces setup complexity for the operations manager or owner:

- ERP type selection (Eclipse or P21)
- API credential entry with connection test
- Branch/location configuration
- User account creation (email + password)
- Walkthrough for USB scanner pairing

**Feature 5: Basic Admin Dashboard**

Operations manager view showing:

- Last 7 days lookup volume and average latency
- Top 20 queried parts (useful for identifying parts to stock more aggressively)
- API error log (surface when ERP connectivity fails)
- User management (add/remove dock staff logins)

### Out of Scope for MVP

| Feature | Why Deferred |
|---|---|
| Infor CloudSuite connector | Third ERP connector increases MVP scope; Eclipse + P21 covers highest-pain segment |
| NetSuite connector | NetSuite customers tend to have more IT resources; lower urgency |
| Native iOS/Android apps | Browser-based handles 95% of use cases; native apps add App Store complexity |
| "Add to Order" → ERP write-back | Write access to ERP creates security/approval complexity; email/print order list is sufficient for MVP |
| Demand forecasting / AI suggestions | V2+ feature; requires sufficient usage data to train |
| Customer portal (B2B lookup) | Different product category; out of scope for internal dock/counter use case |
| Multi-tenant SSO / SAML | Enterprise feature; target market uses email/password |
| AppSumo launch | Per-location model is poor fit for AppSumo's buyer profile; defer |
| Automated billing (multi-location invoicing) | Manual invoicing acceptable for first 25 customers; automate at scale |

### MVP Success Criteria

The MVP is validated and ready for scaling when:

1. **Technical validation:** 3 pilot customers across 5+ total locations running production traffic with p95 lookup latency < 2 seconds for 30 consecutive days
2. **User adoption:** >80% daily active usage among dock/counter staff at pilot locations after Week 2
3. **Business validation:** Pilot-to-paid conversion >80%; at least 2 unsolicited referrals from pilot customers
4. **ROI validation:** At least 2 pilot customers provide documented ROI data (baseline vs. post-ScanSpeed lookup times) suitable for case study
5. **Financial threshold:** 20 paying locations within 90 days of public launch = $3,980 MRR

**Go/no-go decision point:** If 20 paying locations is not achieved within 90 days of launch, re-evaluate ERP integration approach and GTM channel before scaling.

### Future Vision

**Phase 2 (Months 6-18): Platform Expansion**

- Infor CloudSuite Distribution connector (mid-market, 5-50 location distributors)
- NetSuite Distribution connector
- Write-back capability: ScanSpeed scan triggers a reservation in the ERP (deducts from "available" quantity in real time, preventing double-promise at counter)
- Native mobile app (iOS + Android) for offline-capable scanning in poor connectivity environments
- Customer-facing lookup portal (contractors scan parts from their phones, see distributor stock before driving to pick up)

**Phase 3 (Months 18-36): Intelligence Layer**

- **Demand signals:** Every scan query is a demand signal. Aggregate scan data (anonymized across the customer base) to surface regional demand patterns.
- **Inventory optimization suggestions:** "Part X is queried 40 times/day at Branch 2 but only 5 are in stock — historical stockout rate: 23%. Consider increasing par level."
- **Receiving workflow:** Extend ScanSpeed to scan-to-receive (dock worker scans incoming shipment barcodes, ScanSpeed cross-references PO and updates ERP receiving queue)
- **Pick confirmation:** Light-touch pick-list execution with barcode scan confirmation (without full WMS replacement)

**Phase 4 (Months 36+): Market Expansion**

- Canadian market (same ERP landscape; HARDI and ASA both have Canadian members)
- Automotive parts distributors (similar legacy ERP pain; different ERP vendors — MAM Software, WHI Solutions)
- Industrial supply distribution (Epicor BisTrack for building materials; similar architecture)
- "Migration staging" positioning: ScanSpeed as the bridge layer for distributors evaluating full ERP modernization (positions for strategic acquisition or partnership with next-generation ERP vendors)

---

## Go-to-Market Strategy

### Primary Channel: Association Partnerships

**HARDI (Heating, Air-conditioning & Refrigeration Distributors International)**
- 490+ distributor members representing $37B+ in annual sales
- 2026 conference theme: "Data-Driven Confidence" — actively receptive to operational efficiency tools
- Apply to HARDI vendor program; target a co-marketing brief in HARDI's member newsletter
- Priority: Highest (HVAC distributors are the heaviest Epicor Eclipse users)

**ASA (American Supply Association — Plumbing)**
- 73% of members experimenting with technology in 2026; 34% piloting AI tools
- Vendor partnership program gives access to member directory and event sponsorship
- Priority: High (plumbing supply houses are the second-largest Eclipse user segment)

**NAED (National Association of Electrical Distributors)**
- Electrical distributors have similar legacy ERP pain but different ERP vendor mix
- Lower priority than HARDI/ASA for MVP; pursue post-Eclipse/P21 validation

### Secondary Channel: LinkedIn Cold Outreach

- Target: Operations Managers, VP Operations, and Owner/Presidents at HVAC and plumbing supply houses
- Signal: Use LinkedIn Sales Navigator to filter by company size (10-200 employees), industry (HVAC/plumbing wholesale), and geography (US, within 500 miles initially)
- Message hook: "Your team is probably waiting 30+ seconds for Epicor Eclipse to load a stock query. I built a fix that takes that to under 2 seconds without replacing your ERP. Worth a 15-minute look?"
- Personalization: Reference specific ERP brand name in outreach (triggered by company tech stack data from ZoomInfo or LinkedIn)

### Tertiary Channel: SEO (Low-Competition, High-Intent)

Target keywords with low competition and clear buyer intent:
- "Epicor Eclipse slow inventory lookup"
- "fast barcode scan Prophet 21"
- "inventory lookup speed Epicor Eclipse"
- "speed up Epicor Eclipse search"

Each keyword maps to a landing page that names the specific ERP and shows the speed comparison demo.

### Pricing Strategy

**Primary Model:** $199/location/month (month-to-month, no annual commitment required)
- No annual lock-in for first 6 months — reduces adoption risk for conservative buyers
- Annual plan option: $1,990/location/year (saves 1 month; ~17% discount)
- Multi-location discount: 5+ locations = $169/location/month; 10+ = $149/location/month

**LTD Option (selective):** $999/location one-time
- Offered directly to association members and early adopters
- Not listed on public pricing page (avoid devaluing MRR model)
- Maximum 50 LTD purchases total to protect long-term revenue model

**Pilot Pricing:** $99/location/month for first 60 days (early adopter rate; builds case study data)

---

## Risk Assessment

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Epicor Eclipse API quality varies by version | High | High | Build Eclipse integration on ODBC/database layer rather than API for maximum version compatibility; accept 2-4 hour setup calls per customer for Eclipse |
| IT gatekeeping blocks API credential access | Medium | Medium | Provide read-only API security documentation; target owner-operated distributors for first customers where owner can bypass internal IT |
| Epicor launches competitive overlay add-on | Low | Medium | Eclipse architectural limitations are structural — Epicor cannot fix without full rewrite. Monitor Epicor Kinetic roadmap; moat is real for installed legacy base |
| Market too niche for viral growth | Medium | Low | High ARPU ($199/location) means profitability at small scale; 100 locations = $19,900 MRR; 500 = $99,500 MRR. This business does not need venture scale. |
| AppSumo LTD channel underperforms | High | Low | AppSumo is a supplemental channel only; MRR through association and LinkedIn is primary |
| OpenLegacy enters SMB market | Low | Medium | 2-3 year horizon at earliest; focus on dominating Eclipse niche before they can compete |

---

## Appendix: Research Validation

**Pain Severity:** Documented at Severity 4.5/5 in a 39,000-complaint Indie Hackers dataset (July 2026) across 5 distinct legacy WMS vendors — second highest pain point in the entire dataset.

**Market Size:** 9,426 US companies in hardware/plumbing/HVAC/R distribution; WMS market $4.77-5.60B in 2026 at 18-22% CAGR; ~15,000-20,000 total US distributor locations in target segment.

**Price Gap Validated:** Comprehensive pricing survey confirms the $149-249/location/month band for a non-replacement overlay is completely unoccupied. OpenLegacy (conceptual nearest competitor) starts at $10,000+/year.

**Build Feasibility:** REST/SOAP API overlays and barcode scanning UIs are standard engineering work. 3-4 week MVP sprint estimate (1 senior full-stack developer + 1 week of ERP integration testing).

**Key Sources:**
- VerticalIQ Hardware/Plumbing/HVAC Distributors Profile
- Mordor Intelligence WMS Market Report 2026
- Epicor User Community Forum (epiusers.help)
- Blue Yonder Slow Performance on Search Inventory History (support article)
- HARDI 2026 Conference Data
- OpenLegacy G2 Reviews and Capterra Pricing

---

**Product Brief Status:** Complete  
**Next Step:** Create PRD — `create-prd` workflow  
**Brief Author:** Root (automated)  
**Date:** 2026-12-05
