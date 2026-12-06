---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
inputDocuments:
  - ideas/shortlisted/warehouse-inventory-lookup.md
  - _bmad-output/planning-artifacts/product-brief-warehouse-inventory-lookup.md
workflowType: 'prd'
project_name: 'warehouse-inventory-lookup'
product_name: 'ScanSpeed'
user_name: 'Root'
date: '2026-12-06'
author: Root
classification:
  projectType: saas_b2b
  domain: distribution_wholesale
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document - ScanSpeed

**Author:** Root
**Date:** 2026-12-06
**Product:** ScanSpeed — Fast Inventory Lookup Layer for Small Warehouses & Distributors
**Version:** 1.0

---

## Executive Summary

ScanSpeed is a **read-only inventory lookup overlay** for small warehouses and regional distributors (plumbing supply, HVAC parts, electrical wholesale) trapped on legacy ERP/WMS platforms — Epicor Eclipse, Prophet 21, Infor — that return inventory queries in 30-45 seconds. ScanSpeed intercepts barcode scan or text queries, routes them through pre-built ERP connectors, and returns results in under 2 seconds with zero modification to the customer's existing ERP.

**Core value proposition:** "We don't replace your ERP — we just make it fast."

**Target users:** Operations managers, counter staff, and dock workers at 2-50 employee wholesale distributors in HVAC, plumbing, and electrical supply. These businesses run on legacy ERP for 10-20+ years, have no IT budget for replacement ($500K-$1M+), and suffer $37K+/year per location in measurable idle time, truck detention fees ($50-150/hour), and missed counter sales from slow inventory lookup.

**Business model:** $199/location/month SaaS | $999/location LTD (selective) | Break-even at 51 locations ($10,149 MRR)

**TAM:** 15,000-20,000 US distributor locations × $199/month = $35.9M-$47.8M ARR

### What Makes This Special

ScanSpeed is the only productized, affordable non-replacement overlay in the $149-249/location/month price band for the distribution ERP market. The defining gap: OpenLegacy (nearest conceptual competitor) starts at $10,000+/year — 5x the annual cost of ScanSpeed. SMB inventory tools (Fishbowl, inFlow, Cin7) all require full ERP migration, which is a 6-18 month, $50K-$500K project — not viable for a 2-location plumbing supply house.

**Structural moat:** Epicor Eclipse's architectural limitations are permanent until a full database redesign. Epicor's own investment is in next-generation cloud (Epicor Kinetic), not fixing Eclipse. Every year the installed base continues on legacy ERP is another year ScanSpeed's value proposition stands. The pain is documented at Severity 4.5/5 in a 39,000-complaint Indie Hackers dataset (July 2026) — the second-highest severity in the entire dataset across five distinct legacy WMS vendors.

**Key differentiators:**
1. ERP-specific pre-built connectors (Epicor Eclipse via ODBC, Prophet 21 via REST) — not generic middleware
2. Sub-2-second lookup guarantee — demonstrably provable in a 20-minute demo vs. 34-second legacy lookup
3. Per-location pricing that matches how distributors budget (not per-seat; dock worker turnover is high)
4. One-afternoon setup — no IT project, no data migration, no on-premise software install
5. Multi-branch inventory visibility from a single scan — eliminates branch-to-branch phone calls

## Project Classification

- **Project Type:** SaaS B2B — web application with ERP API integrations, subscription billing, and multi-tenant architecture
- **Domain:** Distribution & wholesale supply chain
- **Complexity:** Medium — no regulated compliance requirements; principal complexity is ERP API heterogeneity (ODBC vs. REST, version variance across Eclipse installs) and sub-2-second latency guarantee under real ERP load
- **Project Context:** Greenfield — new product with no existing codebase

---

## Success Criteria

### User Success

Dock workers and counter staff at pilot locations achieve the following:

- **Lookup speed:** Average inventory lookup completes in under 2 seconds (p95), measured from barcode scan to result display — baseline from customers' existing ERP is 30-45 seconds
- **Workaround elimination:** >80% of dock/counter staff stop using printed stock lists or phone-based branch-to-branch lookups within 2 weeks of go-live (tracked via Day-30 onboarding survey)
- **Adoption:** >80% daily active usage among dock/counter staff by Week 2 post-onboarding
- **Usability:** Dock worker completes first successful barcode scan to result in under 60 seconds of training — no manual or formal instruction required

Operations manager success:
- Zero complaint escalations about inventory lookup slowness within 30 days of go-live
- Dashboard showing all pilot locations' average lookup latency < 2 seconds
- Positive ROI demonstrated within first 60 days (documented detention fee savings and reduced idle labor costs)

### Business Success

**12-Month Targets:**

| Metric | Target |
|---|---|
| MRR at Month 12 | $10,149+ (51 paying locations) |
| Pilot-to-paid conversion | > 80% |
| Monthly churn | < 3% |
| Average locations per customer | 1.8 → 3.0 (multi-location expansion) |
| Demo-to-pilot conversion | > 40% |
| NPS | > 50 |
| Sales cycle (single-location pilot) | < 30 days |
| Account expansion: single → second location within 90 days | > 40% of single-location customers |
| MRR growth rate (Months 1-12) | > 20% month-over-month |

**24-Month Targets:**
- MRR: $29,850-$39,800 (150-200 locations)
- 3 ERP connectors live (Eclipse, P21, Infor)
- 2 association partnerships active (HARDI + ASA)

### Technical Success

- Inventory lookup latency p95 < 2 seconds against a 10M-row transaction table on a production Eclipse or P21 instance
- System uptime > 99.5% (critical: dock operations are time-sensitive; outages cause direct business impact)
- API error rate < 0.1% per customer per day (silent ERP connectivity failures are unacceptable)
- New location setup time < 4 hours from credential entry to first successful production scan
- Zero ERP data modification: read-only access verified per-connector with automated audit logging

### Measurable Outcomes

**MVP validation gates — required within 90 days of public launch:**
1. 3 pilot customers across 5+ total locations running production traffic with p95 < 2 seconds for 30 consecutive days
2. 20 paying locations at $3,980 MRR — go/no-go decision point before scaling sales investment
3. 2 pilot customers provide documented ROI data (baseline vs. post-ScanSpeed lookup times) suitable for published case study
4. At least 2 unsolicited customer referrals (indicates NPS > 50 and word-of-mouth channel viability)

---

## Product Scope

### MVP — Minimum Viable Product

**MVP Philosophy:** Problem-solving MVP — the minimum set of capabilities that eliminates the core pain (30-45 second inventory lookups) for the target customer (Epicor Eclipse and Prophet 21 users), enabling a demo-able, deployable product that closes a sale in under 30 days and deploys in one afternoon.

**Core user journeys supported by MVP:**
- Dock worker: scan barcode → inventory result in <2 seconds
- Counter staff: type partial part number → result in <2 seconds
- Either user: view multi-branch availability in a single query
- Operations manager / owner: self-service location setup in under 4 hours

**Must-Have Capabilities:**
- Epicor Eclipse connector (ODBC/database-layer read access, Eclipse 8.x and 9.x)
- Epicor Prophet 21 connector (REST API with connection pooling and 30s TTL cache)
- Barcode scan UI: USB HID keyboard emulation support + mobile browser WebRTC camera scanning
- Text search: partial part number and description search
- Multi-branch inventory grid: quantity on hand and bin location per configured branch, all in one scan
- Inventory result display: part name, part number, quantity on hand, bin location, committed quantity
- Self-service location setup wizard: ERP type selection, credential entry with connection test, branch configuration, user account creation
- Basic admin dashboard: 7-day lookup volume, average latency, top 20 queried parts, API error log, user management
- Lightweight order list: "Add to Order" creates a pending list, exported via email or print (no ERP write-back in MVP)

**Explicitly deferred (out of MVP scope):**

| Feature | Reason Deferred |
|---|---|
| Infor CloudSuite connector | Third ERP connector increases MVP scope; Eclipse + P21 covers highest-pain segment |
| NetSuite connector | NetSuite customers tend to have IT resources; lower urgency |
| Native iOS/Android apps | Browser-based handles 95% of use cases; native adds App Store complexity |
| ERP write-back / reservation | Write access creates security/approval complexity; email/print order list sufficient for MVP |
| Demand forecasting / AI suggestions | V2+ feature; requires sufficient usage data |
| Contractor-facing lookup portal | Different product category |
| Multi-tenant SSO/SAML | Enterprise feature; target market uses email/password |
| AppSumo launch | Per-location model is poor fit for AppSumo buyer profile |
| Automated multi-location billing | Manual invoicing acceptable for first 25 customers |

### Growth Features (Post-MVP, Phase 2: Months 6-18)

- Infor CloudSuite Distribution connector
- NetSuite Distribution connector
- ERP write-back: scan triggers a quantity reservation in the ERP (prevents double-promise at counter)
- Native mobile apps (iOS + Android) for offline-capable scanning in poor connectivity environments
- Contractor-facing lookup portal (B2B customers scan part numbers from phones, see distributor stock before driving to pick up)
- Centralized multi-location executive dashboard: comparative performance, NPS, and volume across all branches
- Automated subscription billing and multi-location invoicing

### Vision (Phase 3: Months 18-36+)

- **Demand intelligence:** Every scan query is an anonymized regional demand signal — aggregate across customer base to surface inventory optimization suggestions ("Part X queried 40x/day at Branch 2; stockout rate 23%; consider increasing par level")
- **Receiving workflow:** Scan-to-receive — dock worker scans incoming shipment barcodes, ScanSpeed cross-references PO and updates ERP receiving queue
- **Pick confirmation:** Light-touch pick-list execution with barcode scan confirmation (no full WMS replacement)
- **Market expansion:** Canadian market, automotive parts distributors (MAM Software, WHI Solutions), industrial supply distribution (Epicor BisTrack)
- **Migration bridge:** ScanSpeed as bridge layer for distributors evaluating full ERP modernization (positions for strategic acquisition or partnership with next-generation ERP vendors)

---

## User Journeys

### Journey 1: Marcus — Operations Manager, Discovery Through Multi-Location Expansion

**Persona:** Marcus, 44, Operations Manager at a 3-location plumbing supply house in the Midwest. 14 years on Epicor Eclipse. Can approve sub-$500/month tools without IT or owner sign-off. Manages 8-12 counter and dock staff per location.

**Opening Scene:** A plumbing contractor calls Marcus — the fourth this month — to say he's started calling a competitor first because "your guys are always slow." Marcus Googles "faster Epicor Eclipse inventory lookup" and finds ScanSpeed's landing page.

**Research:** He opens the ROI calculator. Inputs: 100 daily queries, 35s average load time, $150/hour counter labor rate. Output: $21,875/year in idle labor. ScanSpeed: $2,388/year. ROI: 9x. He sends the calculator link to his office manager.

**Demo:** Marcus books a 20-minute demo. The sales demo shows two side-by-side queries: Eclipse at 34 seconds, ScanSpeed at 1.7 seconds. The contrast closes the conversation.

**Pilot Decision:** "Can we try one location first?" Month-to-month, no annual commitment. Single-location pilot at $99/month early adopter pricing.

**Onboarding:** 90-minute setup call. ERP API credentials entered into the setup wizard. Test barcode scans run. Counter staff shown the UI in 5 minutes. Go live.

**Aha Moment (Day 3):** Counter staff stops using the printed stock list spontaneously. First comment: "This is way faster." Marcus checks the admin dashboard — average lookup time 1.4 seconds.

**Expansion (Month 2):** Marcus adds the other 2 locations. MRR: $597/month.

**Referral (Month 4):** At a local PHCC chapter meeting, Marcus tells two other supply house owners. One books a demo that week.

**Journey Requirements:** Eclipse connector, sub-2-second lookup, ROI calculator (marketing site), self-service setup wizard, admin dashboard, multi-location account management.

---

### Journey 2: Dave — Owner Decides Same-Day After Conference Referral

**Persona:** Dave, 51, Owner of a single-location HVAC parts distributor. $8M/year revenue, 15 employees, 3 counter staff. On Prophet 21. Pays detention fee invoices personally every month.

**Opening Scene:** Dave is at the HARDI annual conference. During a networking break, a peer mentions "a lightweight add-on that sits in front of your P21 — no migration, set up in an afternoon."

**Research:** Dave finds the ScanSpeed website on his phone. He scans the pricing page — $199/location/month. He pulls up last month's detention fee line items in his email: $2,340. ScanSpeed: $199. He requests a demo for next week.

**Demo:** The demo shows ScanSpeed running against a P21 test instance. 1.9 seconds. Dave says: "What do you need from me to get started?"

**Onboarding:** No IT involvement (Dave is owner — he provides P21 API credentials himself). Setup complete in 2.5 hours. Live the same afternoon.

**30-Day Check-In:** Counter staff productivity up. Detention fees down $1,800 in the month. Dave refers ScanSpeed to two other HARDI members.

**Journey Requirements:** Prophet 21 connector, association channel awareness, owner-led self-service setup (no IT intermediary required), fast time-to-value.

---

### Journey 3: Alicia — Dock Worker Daily Usage and Edge Case

**Persona:** Alicia, 28, dock receiver at a plumbing supply house. 3 years on the job. Comfortable with barcode scanners from receiving workflow. Used to waiting 35 seconds for Eclipse — she's accepted it as "how the system works."

**Opening Scene:** Monday morning. First truck arrives at 7:45am. The driver needs to confirm 12 line items before unloading. Under the old system this is 7 minutes standing in front of a terminal while the truck idles.

**First Use:** Alicia's manager shows her ScanSpeed on the dock tablet. "Just scan like you always do." She scans the first barcode. Result: 1.6 seconds. Scans the second. 1.4 seconds. "Wait, that's it?"

**Daily Adoption:** By Day 5, Alicia uses ScanSpeed exclusively for all lookups. She shows a newer dock worker the multi-branch view: "You can see all three locations at once — saves calling the other store."

**Edge Case — Connectivity Failure:** One morning the ERP connector returns a timeout error. ScanSpeed displays a clear error message: "Unable to reach Eclipse — please use backup terminal." Alicia switches to the main Eclipse terminal without confusion. The incident appears in the admin error log.

**Journey Requirements:** USB HID barcode scanner support (no install), mobile browser camera scanning, dock-optimized UI with large touch targets and high-contrast display, sub-2-second results, clear ERP connectivity error state with actionable fallback message, multi-branch availability grid, works on existing tablets and desktops without any software install.

---

### Journey 4: Kevin — IT Director as Approval Gatekeeper

**Persona:** Kevin, 38, IT Director at a 12-location electrical distributor. 200 employees, $85M revenue. Protective of ERP environment. Primary concern: "Will this break our system?"

**Opening Scene:** The VP of Operations has decided he wants ScanSpeed after seeing it at a trade show. He asks Kevin to review it before sign-off.

**Security Review:** Kevin reviews ScanSpeed's read-only API access documentation: (1) ODBC credentials provisioned with SELECT-only permissions, (2) no middleware installed on-premise, (3) all API calls logged with query audit trail, (4) SOC 2 Type II summary available on request. He also confirms ERP credentials are not accessible from the browser.

**Integration Call:** Kevin joins the 90-minute onboarding call. He watches the credential entry flow — standard ODBC DSN, no custom DLL. He runs a test query. He asks: "If your service goes down, does it affect our ERP?" Answer: No — ScanSpeed is read-only and standalone; ERP continues to function normally.

**Sign-Off:** Kevin approves. His single ongoing requirement: monthly API access log review, available in the admin dashboard.

**Journey Requirements:** Read-only credential model, no on-premise middleware installation, API access audit log, security documentation package (read-only credential scope, TLS in transit, encrypted at rest), isolation guarantee (ScanSpeed outage does not affect ERP operations).

---

### Journey 5: Sandra — VP Operations Drives Enterprise Rollout

**Persona:** Sandra, 46, VP Operations at a 15-location electrical wholesale distributor. Runs efficiency initiatives. Responsible for $340M in annual distribution volume.

**Opening Scene:** One branch piloted ScanSpeed 60 days ago. The branch manager sends Sandra an email: "Average lookup time dropped from 38 seconds to 1.6 seconds. Counter staff is recommending it to customers instead of losing them."

**Expansion Decision:** Sandra pulls the centralized dashboard. She sees the pilot branch's lookup volume (1,247 queries in the last 7 days), average latency (1.4s), and API uptime (100%). She compares it to the 14 other branches still on direct Eclipse — no equivalent data visible for those.

**Rollout Planning:** Sandra requests a 15-location quote. She negotiates the multi-location discount: 15 locations at $149/location/month = $2,235/month. She requests a centralized executive dashboard showing comparative performance across all branches before full rollout.

**Journey Requirements (Phase 2):** Centralized multi-location performance dashboard, multi-location account management, volume discount pricing tier, branch performance comparison view, executive-level ROI summary.

### Journey Requirements Summary

| Journey | Key Capabilities Required | Phase |
|---|---|---|
| Marcus (Ops Manager) | Eclipse connector, dashboard, multi-location account management | MVP |
| Dave (Owner) | P21 connector, rapid self-service setup | MVP |
| Alicia (Dock Worker) | USB/camera scan, dock-optimized UI, error states, multi-branch grid | MVP |
| Kevin (IT Director) | Read-only credentials, audit log, security documentation, isolation guarantee | MVP |
| Sandra (VP Ops) | Centralized multi-location dashboard, volume pricing, branch comparison | Phase 2 |

---

## Domain-Specific Requirements

### Legacy ERP Integration Constraints

**Epicor Eclipse (Primary Integration):**
- Eclipse runs on a SQL Server or Oracle backend with 1990s-era schema design. No production REST API exists for inventory queries. Integration requires ODBC/JDBC read-only database access.
- Eclipse version variance is significant across the 1,100+ installed companies. ScanSpeed must support Eclipse 8.x and Eclipse 9.x schema variants. ODBC abstraction layer handles schema differences without customer-visible versioning complexity.
- Eclipse connection pooling is required: establishing a new ODBC connection per query causes unacceptable latency. Persistent connection pool with health-check pings at 60-second intervals.
- Eclipse-side performance degrades at peak hours (batch job contention). ScanSpeed must surface latency degradation above the 2-second SLA threshold as a visible user warning, not a silent failure.

**Prophet 21 (Secondary Integration):**
- P21 provides a documented REST API (B2Sell and similar integrators have established the connectivity model). ScanSpeed uses REST API with connection pooling.
- P21 API rate limits vary by customer configuration (some customers run on legacy on-premise P21 with strict rate limits). Per-customer configurable query result cache (default 30s TTL) prevents rate limit exhaustion while maintaining sub-2-second response times.
- P21 credential formats: username/password or API key depending on P21 version and customer configuration.

### Security & Data Handling

- **Read-only guarantee:** All ERP connectors connect with credentials that have SELECT-only database permissions. Write operations (INSERT, UPDATE, DELETE, EXEC stored procedures) are explicitly blocked at the credential level and verified during setup via a write-attempt test.
- **Credential storage:** ERP credentials stored encrypted at rest using AES-256. Keys managed in cloud provider secrets manager — never stored in the application database.
- **Data scope:** ScanSpeed queries and displays inventory data only. Customer financial data, pricing, AR, AP, and customer PII from ERP are excluded from query scope by connector design.
- **Tenant isolation:** Each customer's ERP credentials and configuration are fully isolated. Cross-customer data access is architecturally impossible (no shared query infrastructure or connection pools across tenants).
- **No PII from ERP:** Inventory data contains no customer PII. ScanSpeed user accounts (email, name) are stored separately from ERP query data.

### Compliance Considerations

No healthcare, financial, or government regulatory compliance requirements apply to MVP scope. Standard SaaS obligations:
- **GDPR/CCPA:** ScanSpeed stores user email addresses and usage logs. Privacy policy required. Users can request data deletion within 30 days.
- **SOC 2 Type II:** Target by Month 18 (required for enterprise accounts at 10+ locations; IT directors at mid-size distributors will request it).
- **Data retention:** Query audit logs retained for 90 days minimum; configurable to 12 months for enterprise accounts.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**Market positioning innovation (not technology innovation):** ScanSpeed is not a novel technology — REST API overlays and barcode scanning UIs are standard engineering work achievable in a 3-4 week MVP sprint. The innovation is **market scope definition and ERP-specific product focus**: the first productized, affordable, non-replacement overlay specifically built for the distribution ERP legacy installed base in the $149-249/location/month price band.

**Niche specificity as structural moat:** Every ERP brand ScanSpeed targets is named in its marketing materials (Epicor Eclipse, Prophet 21). Generic middleware vendors (OpenLegacy) cannot match this specificity — they must remain horizontal to serve their enterprise market. ScanSpeed's connector-per-ERP specificity is the differentiation that generic competitors cannot replicate without fragmenting their product strategy.

**Speed as the entire product:** The 2-second SLA is not a feature — it is the product. Every other capability (barcode scan UI, multi-branch grid, admin dashboard) is infrastructure for delivering and demonstrating speed. This creates a category of one: "fast inventory lookup for Eclipse and P21 users."

### Market Context & Competitive Landscape

| Competitor | Why They Cannot Win This Niche |
|---|---|
| Epicor (Eclipse vendor) | Architecturally incapable of fixing Eclipse speed; investing in Kinetic (new product); fixing Eclipse requires full database redesign |
| OpenLegacy | Minimum $10,000+/year; targets Fortune 1000; SMB distributor is below their ICP |
| Fishbowl, inFlow, Cin7 | Require full ERP migration; not viable for established distributors; different product category |
| Custom integrations | One-off, $5-50K per customer, no productized support, not repeatable |
| Generic API middleware | Not ERP-specific; require significant customer configuration effort; no SMB pricing |

**Validation approach:** 3-pilot customer program before public launch. Each pilot customer runs ScanSpeed against their production ERP with real query volume. Success threshold: p95 < 2 seconds for 30 consecutive days. The side-by-side speed demo (ScanSpeed vs. live Eclipse in front of the operations manager) is the primary sales validation tool.

**Risk mitigation:**
- Eclipse API quality varies by version → ODBC layer solves version variance
- Epicor launches competitive overlay → structural impossibility; Eclipse architecture cannot be patched without a full rewrite
- Market too niche for sustainable business → profitability at modest scale (100 locations = $19,900 MRR; 500 = $99,500 MRR); no venture scale required

---

## SaaS B2B Specific Requirements

### Project-Type Overview

ScanSpeed is a multi-tenant B2B SaaS product with per-location subscription billing. Each customer is a business entity (a distributor company) with one or more "locations" (physical branch sites). Users belong to a location. The operations manager or owner manages their company's locations and users through an admin interface. A customer may have multiple ERP types across locations (e.g., one branch on Eclipse, another on P21).

### Technical Architecture Considerations

**Tenancy model:** Customer (company) → Locations (1-N per customer) → Users (dock staff, counter staff, admins per location). ERP credentials are configured per location, not per company.

**Connector architecture:** Each ERP type runs as a dedicated connector service. Connector processes are isolated per customer-location connection — not shared across tenants. Isolation ensures one customer's slow or unavailable ERP does not degrade query latency for other customers.

**Caching layer:** Per-location query result cache with configurable TTL. Cache key: (customer_id, location_id, part_identifier). Cache invalidation: TTL-based only (no event-driven invalidation from ERP — read-only constraint). Default TTL: 30 seconds for P21 (rate limit protection); 0 seconds for Eclipse (real-time, configurable).

**Latency budget (p95 target: 2,000ms total):**
- Network (browser → ScanSpeed API): 50-100ms
- ScanSpeed API processing and routing: 50ms
- ERP query (ODBC/REST — dominant variable): 1,500-1,800ms
- Result processing and optional cache write: 50ms
- Response render in browser: 50ms

**Scan input handling:** Browser-based HID keyboard emulation for USB scanners (no driver or install required). Mobile browser WebRTC camera via JavaScript barcode library. Scan input debounced to prevent duplicate queries from multi-character barcode streams. Accepts 1D (Code 128, Code 39, EAN-13, UPC-A) and 2D (QR, Data Matrix) barcode formats.

### Authentication Model

- User authentication: email + password, session-based with JWTs (8-hour expiry for full shift coverage)
- ERP credential authentication: encrypted, stored server-side, never transmitted to browser client
- MFA: optional for admin accounts; not required for staff accounts in MVP (dock friction concern)
- Role model: Company Admin | Location Admin | Staff (lookup and order list only)

### Permission Matrix

| Role | Inventory Lookup | Add to Order | View Dashboard | Manage Users | Configure ERP | View Error Logs |
|---|---|---|---|---|---|---|
| Dock Staff | ✓ | ✓ | — | — | — | — |
| Counter Staff | ✓ | ✓ | — | — | — | — |
| Location Admin | ✓ | ✓ | ✓ | ✓ | — | ✓ |
| Company Admin | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

### Integration Requirements

- **ERP Integration (Eclipse):** ODBC/JDBC read-only connection to SQL Server or Oracle backend. Required queries: inventory on hand by part number, inventory by bin location, multi-branch quantity rollup across configured locations.
- **ERP Integration (P21):** REST API (authenticated). Endpoints accessed: item inventory by part number, inventory by location. Response caching per configurable TTL.
- **Email:** Transactional email for order list export, account creation welcome, and password reset flows.
- **Monitoring:** Infrastructure uptime monitoring for 99.5% SLA measurement. Per-customer API error tracking feeding the admin dashboard error log.

### Implementation Considerations

- **Browser compatibility:** Chrome (latest), Safari (latest), Firefox (latest) — all desktop and mobile. iOS Safari required for mobile camera scanning on Apple devices.
- **Progressive enhancement:** USB scanner workflow must function without JavaScript camera access. Mobile camera scanning is an enhancement layer.
- **Offline behavior:** Graceful degradation when ERP is unreachable. Clear, actionable error state; no silent failure. No offline caching of inventory data (data freshness is critical for dock operations).
- **Print formatting:** Order list and inventory results must render in a print-friendly format for dock contexts without digital display.
- **Dock UI requirements:** Large touch targets (minimum 44px), high-contrast display (readable in warehouse lighting conditions), optimized for gloved hands.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP — eliminate the core pain (30-45 second inventory lookups) with the minimum feature set necessary to close a sale in 30 days and deploy in one afternoon.

**Resource Requirements:** 1 senior full-stack developer + 1 week of ERP integration testing with an Epicor Eclipse or P21 staging environment. Estimated 3-4 week build time.

### MVP Feature Set (Phase 1)

**Core user journeys supported:**
- Dock worker: scan barcode → inventory result in <2 seconds
- Counter staff: type partial part number → result in <2 seconds
- Either user: multi-branch availability in a single query
- Operations manager / owner: self-service location setup in <4 hours

**Must-have capabilities:**
1. Epicor Eclipse connector (ODBC/database layer, 8.x and 9.x schema support)
2. Prophet 21 connector (REST API, connection pooling, configurable TTL cache)
3. Barcode scan UI (USB HID keyboard emulation + mobile WebRTC camera)
4. Text search (partial part number, partial description, minimum 3 characters)
5. Multi-branch inventory grid (single lookup shows all configured branches)
6. Self-service setup wizard (ERP credential entry, connection test, branch config, user creation)
7. User management (add/remove dock staff and counter staff, role assignment)
8. Basic admin dashboard (lookup volume, latency, top 20 queried parts, API error log)
9. Lightweight order list (Add to Order, email/print export, session-scoped)

### Post-MVP Features

**Phase 2 (Growth, Months 6-18):**
- Infor CloudSuite Distribution connector
- NetSuite Distribution connector
- ERP write-back (quantity reservation to prevent double-promise)
- Native mobile apps (iOS/Android, offline-capable)
- Contractor-facing lookup portal (B2B)
- Centralized multi-location executive dashboard
- Automated subscription billing and multi-location invoicing

**Phase 3 (Expansion, Months 18-36+):**
- Demand intelligence layer (anonymized scan signal aggregation across customer base)
- Receiving workflow (scan-to-receive, PO cross-reference)
- Pick confirmation workflow
- Canadian market expansion
- Automotive distributor connectors (MAM Software, WHI Solutions)

### Risk Mitigation Strategy

**Technical risks:**
- Eclipse ODBC quality varies by install → start pilot program with customers who have DBA access to provision read-only credentials; build ODBC abstraction layer to handle schema variants before general release
- P21 rate limiting → 30s TTL cache as default; expose TTL as a customer-configurable parameter per location

**Market risks:**
- Sub-51 locations = not at break-even → break-even is achievable in 12 months via association partnerships (HARDI, ASA) and LinkedIn outreach; $199 ARPU means profitability at modest scale without venture funding
- IT gatekeeping blocks pilot → target owner-operated single-location distributors for first 10 customers; IT approval documentation package prepared for mid-size accounts

**Resource risks:**
- ERP integration testing takes longer than estimated → P21 (REST API) is the simpler integration; launch with P21-only MVP if Eclipse ODBC requires more than 1 week to test against a production schema; Eclipse connector follows in Week 5-6

---

## Functional Requirements

### ERP Connectivity & Integration

- FR1: Company Admin can configure an Epicor Eclipse connection using ODBC credentials (server host, database name, username, password) through a guided setup wizard
- FR2: Company Admin can configure an Epicor Prophet 21 connection using REST API credentials (base URL, username, password or API key) through a guided setup wizard
- FR3: The system validates ERP credentials and returns a pass/fail connection test result before saving configuration
- FR4: Company Admin can configure multiple branch locations per ERP connection, each identified by a branch code matching the ERP's branch identifier
- FR5: The system queries inventory data from the connected ERP in real time on each user lookup request
- FR6: The system caches P21 API query results per part number per location with a configurable TTL (default 30 seconds, range 0-300 seconds, configurable per location)
- FR7: The system displays a clear error message when the ERP connection is unavailable, distinguishing between timeout, authentication failure, and rate limit responses
- FR8: Company Admin can view an API error log showing connection errors with timestamp, error type, and affected query for the last 7 days

### Inventory Lookup & Search

- FR9: Dock Staff and Counter Staff can look up inventory by scanning a barcode (UPC, SKU, or manufacturer part number) using a USB or camera scanner
- FR10: Dock Staff and Counter Staff can look up inventory by typing a partial part number (minimum 3 characters)
- FR11: Dock Staff and Counter Staff can look up inventory by typing a partial part description (minimum 3 characters)
- FR12: The system returns inventory lookup results within 2,000ms at the 95th percentile for all configured ERP connector types
- FR13: Inventory results display: part name, part number, quantity on hand, bin location, and committed (reserved) quantity
- FR14: Inventory results display availability across all configured branch locations in a single lookup response (multi-branch grid)
- FR15: Counter Staff can view the branch phone number for any branch showing available stock when the queried part is out of stock at the current location
- FR16: The system returns a "Part Not Found" state with the queried identifier when the barcode or part number does not exist in the ERP

### Barcode Scanning

- FR17: Dock Staff can scan barcodes using a USB barcode scanner connected via HID keyboard emulation without any driver installation
- FR18: Dock Staff and Counter Staff can scan barcodes using a mobile device camera through a browser-based scanning interface on iOS Safari and Android Chrome
- FR19: The system processes barcode scan input and submits a lookup query within 300 milliseconds of the final barcode character received (debounce handling for USB scanners)
- FR20: The scan interface supports 1D barcodes (Code 128, Code 39, EAN-13, UPC-A) and 2D barcodes (QR Code, Data Matrix)

### User & Access Management

- FR21: Company Admin can create user accounts for dock staff and counter staff with email and password
- FR22: Company Admin can assign users to one or more locations within the company account
- FR23: Company Admin can deactivate a user account, immediately revoking all access
- FR24: Company Admin can assign a Location Admin role to a user, granting configuration and user management access for their assigned locations
- FR25: Users can reset their own password via an email-based reset link valid for 1 hour
- FR26: Users can log in with email and password and maintain a session for a minimum of 8 hours without re-authentication (full shift coverage)

### Order Management (Lightweight)

- FR27: Dock Staff and Counter Staff can add a looked-up part to a pending order list during a session
- FR28: Dock Staff and Counter Staff can view and edit the pending order list (add, remove, adjust quantity)
- FR29: Dock Staff and Counter Staff can export the pending order list via email or print-formatted output
- FR30: The pending order list is session-scoped and clears on logout; no persistence to ERP or cross-session storage

### Admin Dashboard & Analytics

- FR31: Location Admin can view a dashboard showing total lookup volume for the last 7 days
- FR32: Location Admin can view average and p95 lookup latency for the last 7 days
- FR33: Location Admin can view the top 20 most frequently queried part numbers for the last 7 days
- FR34: Location Admin can view ERP connectivity errors for the last 7 days with timestamp, error type, and affected query identifier
- FR35: Company Admin can view dashboard data aggregated across all configured locations from a single account view

### Onboarding & Configuration

- FR36: A new customer can complete ERP connection setup, branch configuration, and first user account creation without assistance from ScanSpeed support in under 4 hours
- FR37: The setup wizard validates each configuration step before the next step becomes accessible (credential test must pass before branch configuration is available)
- FR38: Company Admin can add a new location to an existing account without contacting support
- FR39: The system sends a welcome email with setup instructions and a link to the setup wizard upon account creation

---

## Non-Functional Requirements

### Performance

- NFR1: Inventory lookup latency shall be under 2,000ms at p95, measured from barcode scan or search submission to result display, under production load with a 10M-row transaction table in the connected ERP
- NFR2: Inventory lookup latency shall be under 1,000ms at p50 under the same production load conditions
- NFR3: Browser-based barcode camera scan shall decode and submit a lookup query within 500ms of a valid barcode being framed in the camera view
- NFR4: Admin dashboard page load shall complete in under 3,000ms for 7-day data ranges at all supported customer scales
- NFR5: The system shall support up to 200 concurrent lookups across all customers without exceeding p95 latency targets (initial scale target for Year 1)

### Security

- NFR6: ERP credentials shall be encrypted at rest using AES-256, with encryption keys stored in the cloud provider's secrets manager and never in the application database
- NFR7: ERP credentials shall never be transmitted to or accessible from the browser client under any application state
- NFR8: All ERP connector credentials shall be provisioned with SELECT-only database permissions; the system shall verify read-only access via a write-attempt test on connection setup and reject write-capable credentials
- NFR9: All data transmitted between browser and ScanSpeed servers shall use TLS 1.2 or higher
- NFR10: User session tokens shall expire after 8 hours of inactivity; re-authentication required after expiry
- NFR11: Failed login attempts exceeding 10 within 5 minutes from a single IP address shall trigger a 15-minute account lockout for that IP

### Reliability

- NFR12: System uptime shall be ≥ 99.5% measured monthly, excluding scheduled maintenance windows announced 24 hours in advance to affected customers
- NFR13: ERP connectivity errors shall be surfaced to end users within 5 seconds of detection; silent failures that show stale or empty results without an error state are unacceptable
- NFR14: Lookup query audit logs shall be retained for a minimum of 90 days per customer location, accessible to Location Admins via the dashboard

### Integration

- NFR15: The Eclipse ODBC connector shall support Eclipse 8.x and Eclipse 9.x schema variants without customer-visible configuration differences
- NFR16: The P21 REST connector shall support per-customer configurable API base URLs to handle both on-premise and cloud-hosted P21 deployments
- NFR17: ERP query connection pools shall recover from transient ERP unavailability (timeout, restart) within 60 seconds without requiring a manual service restart
- NFR18: The system shall handle P21 API rate limit responses (HTTP 429) by queueing and retrying within the configured cache TTL window, without surfacing a rate limit error to users unless the wait time exceeds 10 seconds

### Scalability

- NFR19: The application architecture shall support horizontal scaling from 50 to 500 customer locations without architectural changes, through stateless API servers and isolated connector processes
- NFR20: Per-customer ERP connector processes shall be isolated so that one customer's slow or unavailable ERP has zero impact on query latency experienced by other customers

---

*PRD Status: Complete*
*Next Step: Architecture — `create-architecture` workflow*
*Document Author: Root (automated)*
*Date: 2026-12-06*
