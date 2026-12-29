---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/hvac-supply-house-warranty-rebate-credits-reconciliation.md
  - _bmad-output/planning-artifacts/market-research-hvac-warranty-rebate-credits.md
workflowType: 'product-brief'
research_type: 'product-brief'
research_topic: 'hvac-warranty-rebate-credits'
product_name: 'CreditsDesk'
user_name: 'Root'
date: '2026-12-29'
---

# Product Brief: CreditsDesk — HVAC Supply-House Warranty & Rebate Credits Reconciliation

---

## Executive Summary

HVAC contractors are leaving tens of thousands of dollars on the table every year — not because they don't know about warranty credits, but because reconciling supply-house statements is a manual, tedious process with zero dedicated tooling. The average multi-truck shop loses $8,000–$25,000 per truck annually in missed or unreconciled distributor credits from supply houses like Ferguson, Winsupply, and Johnstone Supply.

**CreditsDesk** is a browser-based reconciliation tool that parses HVAC supply-house statements (PDF or CSV upload) entirely client-side — no server storage, no data breach risk, no complex setup. It flags missed warranty credits, short-pays, duplicate RMAs, and price-creep; matches RMA numbers against open POs; and exports QBO-ready Vendor Credit CSVs for direct import into QuickBooks Online. The entire reconciliation workflow that takes 2–3 hours per week today becomes a 10-minute browser task.

The go-to-market strategy is a Lifetime Deal on AppSumo ($79 single location / $129 multi-location), targeting the 15,000–30,000 HVAC shops large enough to have meaningful statement volume but too small to have dedicated AP staff. Zero direct competitors serve this price point. Hopscotch AP Profit Shield launched December 4, 2026 at $299/month but has minimal traction — the LTD window is open and time-sensitive.

**Key opportunity metrics:**
- 125K+ HVAC contractor establishments; 178K+ owner-operator shops
- $8K–$25K/truck/year in unclaimed credits — 35–40% of valid credits never captured
- 3 nascent competitors; none at LTD pricing; Winsupply unsupported by primary competitor
- AppSumo LTD target: 1,000 buyers × $89 avg = ~$89K; MRR at Month 12: $8,700 (300 subscribers × $29)
- Build timeline: 2–4 weeks for MVP (PDF/CSV parser + pattern matching + QBO export)

---

## Core Vision

### Problem Statement

HVAC contractors receive complex monthly statements from supply houses — Ferguson, Winsupply, Johnstone Supply, Baker Distributing, Carrier Enterprise — packed with warranty credit entries, return merchandise authorizations (RMAs), manufacturer rebate adjustments, and pricing corrections. These statements contain real money owed back to the contractor, but supply houses provide zero tooling to verify accuracy.

The typical shop today: print the statement, manually scan for credits, compare line items to QuickBooks bills by hand, re-enter any recovered credits manually. The process takes 2–3 hours per week at shops processing 20–50 supply house invoices monthly.

The result: an estimated 35–40% of valid credits are never captured. For a 10-truck shop spending $300K/year at supply houses, that's $15,000–$30,000 per year in money already owed but never collected.

**No dedicated tool exists for this workflow at any price point accessible to small and mid-sized HVAC shops.**

### Problem Impact

The financial impact is well-documented and direct:

- **Per-truck cost:** $8,000–$25,000/truck/year in missed warranty credits and unreconciled supply-house entries
- **Claim recovery rate:** Only 12–18% of eligible warranty claims are actually recovered (WarrantyCatch data, December 2026)
- **Time cost:** 2–3 hours/week of owner or office manager time — worth $5,000–$10,000/year in opportunity cost at a $100/hr rate
- **Hidden compounding:** Price-creep (SKU prices quietly raised 3–10% month-over-month) multiplies unchecked across all purchase categories

For a 10-truck shop, the total annual leakage from missed credits, price creep, and duplicate charges easily exceeds $25,000 — an amount that makes a $79 lifetime tool purchase an instant, obvious ROI decision.

### Why Existing Solutions Fall Short

**Hopscotch AP Profit Shield ($299/month):** The only direct competitor as of December 2026. Technically capable — client-side parsing, Ferguson/Johnstone/Baker/Carrier Enterprise support, duplicate detection, price-creep flagging. But $299/month is prohibitively expensive for the 1–10 truck segment that represents the majority of the market. No LTD option. No Winsupply support. No direct QBO CSV import (only "AP email drafts"). Launched 24 days ago with 2 HN points — extremely limited traction.

**WarrantyCatch ($79–$149/month):** Adjacent but different — focused on outbound manufacturer warranty claims (Carrier, Trane, Rheem portals), not inbound supply-house statement reconciliation. Does not parse distributor statements. Does not match RMAs to supply-house credit entries. Complementary to CreditsDesk, not competing.

**Operlay ($500 one-time):** Process management tool, not a parser. Requires manual data entry. No PDF/CSV ingestion. No QBO export. Niche operation with high-touch onboarding model.

**ServiceTitan / Housecall Pro / FieldEdge:** Full-stack FSM platforms with warranty registration features but zero supply-house statement parsing. No distributor credit reconciliation. Priced at $200–$600+/month for functionality that doesn't address the specific problem. Positioned as complementary, not competing.

**Manual/Spreadsheet (99% of market):** The de facto current solution. Painful, error-prone, time-consuming, and guaranteed to miss credits systematically.

The gap is clear: no tool at LTD or entry-level monthly pricing handles supply-house statement parsing with QBO export. The market is forming right now.

### Proposed Solution

CreditsDesk is a browser-based, client-side tool that turns the painful manual reconciliation workflow into a 10-minute task:

1. **Upload** — Drag and drop supply-house statement (PDF or CSV). No account creation required for the demo.
2. **Parse** — Instant client-side analysis. The statement never leaves the browser.
3. **Review** — Dashboard shows flagged items: missed warranty credits, short-pays, duplicate RMAs, price-creep alerts, overdue returns.
4. **Match** — RMA numbers automatically matched against open POs (via manual mapping table or CSV import of your PO list).
5. **Export** — One click generates a QBO-ready Vendor Credit CSV for direct import into QuickBooks Online.
6. **Dispute** — "Dispute this" export generates a formatted email draft with the specific credit claim pre-populated.

The core value proposition is intentionally simple: upload a statement, find what your supply house owes you, export it to QuickBooks. No API setup, no distributor login, no complex configuration.

### Key Differentiators

**1. Client-Side Privacy Architecture**
Supply-house statements contain sensitive financial data: pricing agreements, vendor relationships, credit terms. HVAC contractors are acutely privacy-conscious and have been burned by cloud software data issues. CreditsDesk runs entirely in the browser — zero server uploads, zero data storage, zero breach risk. This is both a technical differentiator and the primary marketing hook: "Your statements never leave your browser."

**2. Winsupply Coverage**
Hopscotch supports Ferguson, Johnstone, Baker, and Carrier Enterprise. Winsupply — which is aggressively expanding in 2026 (Philadelphia expansion confirmed, plus multiple new metro markets) — is explicitly unsupported by the only existing competitor. CreditsDesk launching with Winsupply support as a headline differentiator captures a growing market segment no one else serves.

**3. Direct QBO Vendor Credit CSV Import**
Hopscotch generates "AP email drafts." CreditsDesk generates importable QBO Vendor Credit CSVs — the file format that QuickBooks Online accepts directly under Expenses → Vendors → Import. This removes the last manual step and creates a true end-to-end workflow: upload statement → find credits → import to QuickBooks. This distinction is worth making explicit in all marketing.

**4. LTD Pricing at the Right Sweet Spot**
$79 LTD for a tool that finds its own cost in the first statement upload is a no-brainer purchase decision. No monthly commitment anxiety. No "is it worth it this month?" calculation. The AppSumo 60-day guarantee removes the last adoption barrier. This pricing tier is currently unoccupied by any competitor.

**5. Zero-Setup Workflow**
The primary adoption barrier for HVAC back-office tools is setup complexity. CreditsDesk requires no API credentials, no distributor portal login, no account linking. The workflow starts with dragging a file. This removes the #1 reason contractors abandon software trials.

---

## Target Users

### Primary Users

**Persona 1: "Mike" — The 10-Truck Independent Owner**

Mike is 42, owns and operates an HVAC company with 10 technicians in suburban Atlanta. His shop does $2.2M in annual revenue, with about $280,000 going to Ferguson and Johnstone Supply annually. He has an office manager (his wife, Sarah) who handles QuickBooks, but neither of them has time to reconcile supply-house statements in detail.

Every month, Mike or Sarah prints the Ferguson statement, skims it for obvious credits, misses half of them, and moves on. He knows he's leaving money on the table — he had a $4,100 warranty credit that sat unprocessed for 6 months before his Ferguson rep mentioned it at a branch visit. That experience is still a sore point.

**Day in the life:** Mike is on the road from 7am, dispatching from his phone, reviewing job costing in the evening. Sarah runs QuickBooks entries in the morning and handles customer billing. Neither has 2 hours to dedicate to statement reconciliation — but both would spend 10 minutes on it if the tool made it obvious.

**What success looks like for Mike:** He uploads the Ferguson statement on the 5th of each month, sees "$3,200 in flagged credits" on the dashboard, clicks export, and Sarah imports it to QuickBooks. Done. That's the aha moment — the first month a real dollar amount appears on that dashboard.

**Willingness to pay:** $79 LTD is an instant yes. Sarah would have approved it without asking Mike. $29/month is acceptable if the tool proves itself. $149/month requires budget approval conversation.

---

**Persona 2: "Karen" — The Office Manager at a 25-Truck Regional Shop**

Karen is 38, works as the AP/AR manager at a 25-truck HVAC and refrigeration company in Phoenix. The company runs ServiceTitan and QuickBooks Enterprise. She's responsible for reconciling 6–8 supply house accounts monthly — Ferguson, Winsupply, Johnstone, and three smaller regional distributors.

Karen currently spends 6–8 hours per month on supply house reconciliation. She has a process — a master spreadsheet, color-coded by distributor — but she knows it's incomplete. She's found $12,000+ in credits just this year, but she's confident she's missing more. Her frustration is that there's no tool that just parses the PDF and shows her what to look for.

**Day in the life:** Karen processes invoices in the morning, reconciles accounts on Fridays. The supply-house statement reconciliation gets pushed to the last Friday of the month because it's the most painful task on her list.

**What success looks like for Karen:** She processes all 6 supply house statements in an hour instead of 6–8 hours. The tool automatically flags the credits she was missing. She can prove to her owner that she's recovering money. Her Friday afternoon is reclaimed.

**Willingness to pay:** $79–$129 LTD is easy budget approval (she can expense without asking). $299/month (Hopscotch) would need owner sign-off. $39/month is acceptable for multi-location tier.

---

**Persona 3: "Dave" — The 2-Truck Owner-Operator**

Dave is 55, solo HVAC business with one employee. Does primarily residential service calls in rural Ohio. Buys $60,000–$80,000/year at Winsupply and a local independent supply house. Does his own QuickBooks. Has never heard of warranty credit reconciliation software.

Dave is the latent market segment — he doesn't know he's losing money because he's never had a tool that showed him what he's missing. He'll be found through Facebook "HVAC Business Owners" groups, YouTube comments, or a Reddit post from a shop owner who shares their CreditsDesk results.

**What success looks like for Dave:** He sees a Facebook post from someone who found $2,800 in credits they didn't know they had. He tries the free demo. He sees his own credits flagged. He buys the $79 LTD immediately.

**Willingness to pay:** $79 LTD = impulse buy if the ROI story is told simply. $29/month = won't happen without sustained habit formation.

### Secondary Users

**Supply House Branch Reps / Sales Reps (Indirect)**
Branch reps at Ferguson, Winsupply, and Johnstone will sometimes become informal advocates — they field the credit dispute calls and would prefer contractors use a systematic tool rather than calling with vague complaints. Not a purchasing user, but a word-of-mouth amplifier in trade communities.

**HVAC Business Consultants and Accountants**
Bookkeepers and accountants who serve HVAC contractor clients may recommend CreditsDesk as part of their AP process optimization services. This creates a B2B2C referral channel — accountants who recommend it to multiple HVAC clients. Consider a referral or partner tier in Phase 2.

**Trade Association Staff (ACCA, PHCC)**
ACCA (60K+ members) and PHCC staff may reference CreditsDesk in member communications or buyer's guides once it has established credibility and testimonials. Not a direct user, but an institutional distribution channel.

### User Journey

**Discovery Phase:**
- Reddit (r/HVAC, r/sweatystartup): A contractor posts "Anyone using tools to reconcile supply house credits?" and CreditsDesk appears in the comments with a screenshot of a real dollar amount found
- Facebook Groups (HVAC Business Owners Network, 50K+ members): Targeted post showing before/after of reconciliation time, with real credit recovery dollar amounts
- YouTube: Sponsor placement on HVAC business channels (TheHVACShop, HVAC Know It All) with a demo showing a real Ferguson statement and credits found
- AppSumo browse: "HVAC", "accounting", "reconciliation" searches

**Consideration Phase:**
- Lands on landing page — immediately sees the ROI calculator ("How many trucks? × estimated credits = your annual leakage")
- Sees Desert Peak Heating & Cooling case study: "$8,813 found in first month" (or equivalent early user testimonial)
- Reads "Your statements never leave your browser" — privacy barrier addressed
- Sees the 60-day AppSumo guarantee — financial risk removed
- Watches the 2-minute demo video: upload → parse → dashboard → QBO export

**Decision / Purchase:**
- $79 LTD triggers impulse buy — same cognitive threshold as "buy the app"
- Alternative: "Let me try the demo first" — uploads sample Ferguson statement from the demo library → sees credits flagged → converts immediately
- AppSumo purchase flow handles payment; tool is immediately usable

**First Value Moment (Aha Moment):**
- User uploads their actual statement (not the demo)
- Dashboard shows: "3 warranty credits flagged — $1,840 | 1 price-creep alert — $312 | 1 duplicate PO — $89"
- Total: $2,241 found in under 2 minutes of setup
- User screenshots the dashboard and posts in Facebook group: "Just found $2,241 I didn't know Ferguson owed me"

**Habit Formation and Retention:**
- Month 1: Upload statement → find credits → export to QBO → recover money
- Month 2: Same workflow; becomes routine; faster because PO mapping is pre-loaded
- Month 3: User refers another HVAC owner from their trade group
- Month 6: User adds Winsupply second statement; considers upgrading to multi-location tier

**Viral Loop:**
"I found $X" is the natural share trigger in HVAC communities. Dollar amounts are concrete, credible, and emotionally resonant in a community where margin pressure is a constant topic. This word-of-mouth loop in trade forums is the primary growth engine.

---

## Success Metrics

The core user value is financial recovery: credits found, dollars recovered, time saved. Every metric traces back to whether CreditsDesk is actually finding money that contractors were missing.

### User Success Metrics

**Primary — Credits Found Per User**
- Target: Average $2,500+ in flagged credits per user in first month of use
- Why: This is the ROI proof metric. If the average user finds their $79 LTD cost back within 10 minutes, the product has earned its place in their workflow.
- Measurement: Track sum of credits flagged per statement upload session (can be anonymized/aggregated)

**Secondary — Time-to-First-Value**
- Target: < 5 minutes from first upload to seeing flagged credits
- Why: If the first statement upload doesn't produce visible credits quickly, users abandon before they see the value
- Measurement: Time from first PDF/CSV upload to dashboard display of flagged items

**Tertiary — Monthly Active Usage**
- Target: 60%+ of LTD users upload at least one statement per month within 90 days of purchase
- Why: Habit formation is the bridge from one-time LTD purchase to subscription upgrade
- Measurement: Monthly upload count per user (tracked anonymously in-browser or via minimal server-side event)

**Quaternary — QBO Export Rate**
- Target: 70%+ of statement sessions result in a QBO CSV export
- Why: The QBO export is the terminal action that connects found credits to actual money recovery. Low export rate = users finding credits but not capturing them
- Measurement: Export button click event per session

### Business Objectives

**Month 3 Objectives:**
- AppSumo LTD buyers: 500 (revenue ~$44,500)
- Average credits found per user in first session: $2,500+
- AppSumo rating: 4.5+ stars
- Distributor formats supported: 4 (Ferguson, Johnstone, Winsupply, Baker)
- Net Promoter Score from AppSumo reviews: 50+

**Month 12 Objectives:**
- Total LTD buyers (AppSumo + direct): 1,500
- Monthly recurring subscribers: 300 at $29/month avg = $8,700 MRR
- Total revenue: $135,000+
- Distributor formats supported: 7 (adds Carrier Enterprise, Lennox, one regional distributor)
- Avg credits found per user per year: $5,000+
- Churn rate on monthly subscribers: <5%/month

**24-Month Strategic Objectives:**
- Expand to electrical distributor statements (Graybar, Rexel, WESCO)
- Launch second vertical: "ElecCredits" or "PlumbCredits" on AppSumo
- Establish brand recognition as the category leader for trade contractor credit reconciliation
- Acquisition interest from FSM platforms (ServiceTitan, Housecall Pro) or fintech players (Wex, AvidXchange)

### Key Performance Indicators

| KPI | Month 3 Target | Month 12 Target | Measurement Method |
|-----|---------------|----------------|--------------------|
| AppSumo LTD buyers | 500 | 1,500 | AppSumo partner dashboard |
| Monthly recurring subscribers | 50 | 300 | Stripe MRR |
| MRR | $1,450 | $8,700 | Stripe |
| Total revenue | $44,500 | $135,000 | Stripe + AppSumo |
| Avg credits flagged per session | $2,500 | $5,000 | In-browser aggregated events |
| Time-to-first-value | < 5 min | < 3 min | Session timing |
| Statement upload → QBO export rate | 65% | 75% | Event tracking |
| AppSumo rating | 4.5+ | 4.7+ | AppSumo reviews |
| Distributor formats supported | 4 | 7 | Product changelog |
| Monthly active users (of LTD buyers) | 55% | 65% | Usage events |
| NPS (survey at Day 30) | 50+ | 60+ | In-app survey |

**Break-even calculation:** At $79 LTD, break-even = 7 customers. Any traction at all is ROI-positive for the builder. This extremely low break-even threshold means early validation is fast and cheap.

**Leading indicator to watch:** AppSumo "Will Buy" ratings in the first 72 hours of launch. This is the best early predictor of total LTD deal performance on the platform.

---

## MVP Scope

### Core Features

The MVP must deliver exactly one thing flawlessly: upload a supply-house statement, see what money you're owed, export it to QuickBooks. Every feature included in the MVP must serve this core loop.

**Feature 1: PDF/CSV Statement Upload (Priority: P0)**
- Drag-and-drop or file picker upload for PDF or CSV formats
- Client-side only — no file upload to any server
- Supported formats at launch: Ferguson (PDF + CSV portal export), Johnstone Supply (PDF), Winsupply (CSV portal export)
- Auto-detection of distributor format based on document structure
- Fallback: manual column mapping UI for unrecognized formats

**Feature 2: Credit Detection Engine (Priority: P0)**
- Warranty credit line item detection (by keyword pattern matching and amount sign)
- Short-pay identification (invoice amount vs. credit amount discrepancy)
- Duplicate RMA detection (same RMA number appearing multiple times within 90-day window)
- Price-creep alert (SKU unit price exceeds historical baseline by >3% based on prior uploads from same distributor)
- Overdue return flags (warranty credits pending > 30 days)
- Confidence scoring on each flagged item (high/medium/low certainty)

**Feature 3: RMA-to-PO Matching (Priority: P1)**
- Manual PO mapping table: user enters RMA number → PO number pairs
- CSV import of open PO list (from QuickBooks or manual export) for bulk matching
- Visual match status: matched / unmatched / disputed for each line item
- Unmatch alert: RMAs on statement with no corresponding PO in the mapping table

**Feature 4: Reconciliation Dashboard (Priority: P0)**
- Summary header: Total credits flagged | Total amount | Action required
- Line-item table: sortable by type (warranty credit, short-pay, duplicate, price-creep), amount, age
- Status filter: All | Needs action | Disputed | Resolved
- One-click "flag as disputed" action per line item
- Statement-level confidence score: "High confidence — 94% of line items parsed successfully"

**Feature 5: QBO-Ready Vendor Credit CSV Export (Priority: P0)**
- Export format: QuickBooks Online Vendor Credit CSV import format (Vendor, Date, Ref No, Account, Amount)
- Pre-populated from flagged credits: vendor = distributor name, date = statement date, amount = credit amount
- User can deselect line items before export (don't want to claim disputed items)
- One-click export to .csv file

**Feature 6: Dispute Email Draft Export (Priority: P1)**
- For each flagged item, generate a pre-formatted email body:
  - Subject: "Credit Dispute — [RMA #] — [Date]"
  - Body: itemized credit claim with statement reference, amount, expected resolution date
- Copy-to-clipboard for easy paste into email client

**Feature 7: Demo Mode (Priority: P0)**
- Pre-loaded sample Ferguson statement (sanitized, with real-looking format)
- Demo runs client-side with same parser as real statements
- Shows realistic flagged credits ($1,840 warranty credit | $312 price-creep | $89 duplicate)
- "Try with your own statement" CTA prominently displayed
- No login required for demo — zero friction entry

**Feature 8: Minimal Pricing and Auth (Priority: P0 for launch)**
- LTD purchase via AppSumo (handles billing)
- License key validation on tool access (simple key-based auth, no account creation required)
- For direct-sale site: Stripe checkout → license key delivery by email

### Out of Scope for MVP

The following are explicitly excluded from MVP to maintain focus and ship timeline:

- **Distributor API integrations:** No OAuth flows, no portal logins, no automated statement pulls. Upload-first is the MVP. API integrations are Phase 2.
- **Multi-user/team accounts:** MVP is single-user. Multi-location team access is Phase 2 (though the multi-location LTD tier at $129 covers it with a single license on multiple browser sessions).
- **Historical trend reporting:** No month-over-month credit recovery charts, no annual summary reports. These are Phase 2 analytics features.
- **Manufacturer warranty claim tracking:** WarrantyCatch handles this. CreditsDesk focuses exclusively on supply-house/distributor statement reconciliation. Explicit out-of-scope in all marketing to avoid confusion.
- **ServiceTitan / Housecall Pro integration:** No API-based job/PO sync for MVP. Users import PO CSV manually.
- **Mobile app:** Browser-based desktop tool only. Office managers use desktop/laptop for statement processing.
- **Automated email sending:** Dispute drafts are copy-to-clipboard only. No direct email sending from the tool.
- **Baker Distributing, Carrier Enterprise formats:** These are planned for Week 3 post-launch based on demand signals. Not blocking launch.
- **Electrical/plumbing distributor formats:** These are Phase 3 (Month 10+) expansion.
- **Rebate pipeline tracker:** Manufacturer rebate program tracking (Carrier, Trane, Lennox rebate programs) is adjacent but different from supply-house statement reconciliation. Phase 2.
- **Automated deduplication across multiple months:** The MVP tracks duplicates within a single statement upload. Cross-statement deduplication (e.g., same RMA appearing on two consecutive monthly statements) is Phase 2.

### MVP Success Criteria

The MVP is successful when it clears these validation gates:

**Gate 1 — Technical Validation (Week 2):**
- Parser correctly identifies warranty credits, short-pays, and duplicate RMAs in test statements from at least 3 real-world Ferguson and Winsupply formats
- QBO CSV export passes QuickBooks Online import validation (zero format errors)
- Full demo flow completes in < 60 seconds in a cold browser session
- Client-side processing confirmed: zero network requests containing statement data

**Gate 2 — Market Validation (AppSumo, Month 2):**
- 100 LTD buyers within 2 weeks of AppSumo launch (confirms real demand, not just curiosity)
- AppSumo rating ≥ 4.0 stars from first 20 reviews
- At least 3 user-submitted testimonials with specific dollar amounts recovered
- Zero critical bugs in statement parsing reported by AppSumo buyers

**Gate 3 — Business Validation (Month 3):**
- 500 total LTD buyers
- 10%+ of LTD buyers upgrade or express interest in monthly subscription (validates MRR path)
- Avg credits flagged per user per first session: $2,000+ (validates ROI story)
- At least one viral social post (trade forum, Reddit, Facebook group) with real user sharing their credits found

**Go/No-Go Decision:** If Gate 2 is not met (< 100 LTD buyers in 2 weeks), pause AppSumo and diagnose: landing page conversion, demo quality, or pricing. Do not pivot product until diagnosis is complete.

### Future Vision

**Phase 2 (Month 4–9): Subscription Transition + Deeper Integration**
- **Automated statement monitoring:** Monthly email alert with "New statement detected? Upload for analysis" reminder
- **Multi-month trend dashboard:** Month-over-month credits found, price-creep trends, aging credits by distributor
- **Additional distributor formats:** Baker Distributing, Carrier Enterprise, Lennox (based on user demand ranking)
- **ServiceTitan CSV import:** Auto-match statement RMAs against ServiceTitan job/parts data (via CSV export from ServiceTitan, not API)
- **Subscription tier at $29/month:** Unlocks trend dashboard, unlimited historical storage of statement results (client-side encrypted local storage), and priority format support
- **Referral program:** "Refer another HVAC shop owner, get 1 month free"

**Phase 3 (Month 10–24): Trade Vertical Expansion**
- **ElecCredits:** Port the parser engine to electrical distributor statement formats (Graybar, Rexel, WESCO, Platt Electric)
- **PlumbCredits:** Plumbing distributor formats (Ferguson plumbing division, Reece Group, Hajoca)
- **Unified "TradeCredits" platform:** One tool, multiple trade verticals, with separate landing pages per trade
- **ACCA/PHCC association partnerships:** Co-branded tool or bulk license deals with trade associations
- **Distributor portal API integrations (MVP of):** OAuth flows for Ferguson and Winsupply portals, enabling automated statement pulls without manual uploads
- **Rebate pipeline tracker:** Track manufacturer rebate programs (Carrier, Trane, Lennox) separately from supply-house credits — a Phase 3 adjacent product

**Long-Term Vision (2–5 Years): "The Plaid for Contractor Supply Houses"**
- Real-time credit monitoring via distributor portal API integrations across all major distributors
- AI-powered price anomaly detection trained on aggregated pricing baselines (fully anonymized and opt-in)
- Multi-trade reconciliation platform with $29–$79/month recurring tiers
- Potential acquisition by ServiceTitan, Housecall Pro, Wex, or AvidXchange as the definitive back-office reconciliation layer for field service businesses
- International expansion: Canadian supply houses (Emco, Wolseley), UK (Wolseley UK, City Plumbing)

---

## Competitive Positioning

### Positioning Statement

**For** mid-sized HVAC contractors (5–25 trucks) and their office managers **who** are losing thousands of dollars per year in missed supply-house warranty credits and spending hours on manual reconciliation, **CreditsDesk** is a browser-based reconciliation tool **that** finds and exports missed credits in 10 minutes — entirely within your browser, with no server uploads. **Unlike** Hopscotch ($299/month) or manual spreadsheets, **CreditsDesk** delivers an immediate ROI on a one-time $79 Lifetime Deal, includes Winsupply support that competitors lack, and exports directly to QuickBooks Online — removing the last manual step.

### Competitive Matrix

| Capability | CreditsDesk | Hopscotch | WarrantyCatch | Manual/Excel |
|-----------|-------------|-----------|---------------|-------------|
| Supply-house statement parsing | ✅ | ✅ | ❌ | ❌ |
| Ferguson support | ✅ | ✅ | ❌ | — |
| Winsupply support | ✅ | ❌ | ❌ | — |
| Johnstone support | ✅ | ✅ | ❌ | — |
| Client-side only | ✅ | ✅ | ❌ | ✅ |
| QBO CSV direct import | ✅ | ❌ | ❌ | ❌ |
| Price-creep detection | ✅ | ✅ | ❌ | ❌ |
| Duplicate RMA detection | ✅ | ✅ | ❌ | ❌ |
| LTD pricing option | ✅ | ❌ | ❌ | Free |
| AppSumo listing | ✅ (planned) | ❌ | ❌ | — |
| Monthly cost | $29 (sub) | $299 | $79–$149 | $0 (time cost only) |
| LTD cost | **$79–$129** | None | None | — |
| Manufacturer claims | ❌ | ❌ | ✅ | ❌ |

### Marketing Message Hierarchy

1. **Primary hook (awareness):** "Find what your supply house owes you"
2. **Value proof (consideration):** "HVAC contractors lose $15K–$30K/year in missed credits. CreditsDesk finds them in 10 minutes."
3. **Trust hook (conversion):** "Your statements never leave your browser. No server uploads. No data storage."
4. **Urgency / social proof:** "[User name] found $3,400 in Ferguson credits their first week. [AppSumo rating] ★★★★★"
5. **Friction removal:** "No setup. No integrations. Upload a PDF. See your credits. Done."

---

## Go-to-Market Plan

### Launch Sequence

**Pre-Launch (Weeks 1–4):**
- Build MVP: Ferguson + Winsupply + Johnstone parsers; dashboard; QBO export; demo mode
- Recruit 5–10 beta users from r/HVAC or personal network; iterate on parser accuracy
- Collect first testimonials with specific dollar amounts (the most important marketing asset)
- Prepare AppSumo submission (review process takes 2–4 weeks)
- Build landing page with ROI calculator and demo video

**Soft Launch — Trade Communities (Month 1):**
- Post to r/HVAC: "Show HN"-style post: "I built a tool that finds missed credits in HVAC supply house statements. Here's what it found on a real Ferguson statement [screenshot]"
- Post to r/sweatystartup: Business angle — "HVAC credit recovery tool, $79 LTD"
- Post to HVAC-Talk.com forum: Longer-form with case study and demo
- Facebook "HVAC Business Owners Network" (50K+): Targeted post with before/after comparison

**AppSumo Launch (Month 2):**
- $79 single-location LTD; $129 three-location LTD
- Target 500–1,000 buyers in 90-day AppSumo window
- Respond to every AppSumo review and question within 24 hours
- Collect and amplify testimonials with real dollar amounts

**Content Channel (Month 3+):**
- YouTube partner: sponsor 1–2 HVAC business channels with tool demo
- SEO: "HVAC warranty credit software", "supply house rebate reconciliation", "Ferguson statement reconciliation"
- Email outreach to ACCA member services for feature in member newsletter

### Pricing Structure

| Tier | Price | What's Included |
|------|-------|----------------|
| LTD — Single Location | $79 (AppSumo) | Unlimited statements, 1 company, all current distributor formats |
| LTD — Multi-Location | $129 (AppSumo) | Unlimited statements, up to 3 locations, all current distributor formats |
| Monthly — Solo | $19/month | Same as LTD Single, billed monthly; includes email alerts |
| Monthly — Multi | $39/month | Up to 3 locations, trend dashboard, priority format support |
| Direct Site LTD | $89 / $139 | Same tiers, $10 above AppSumo (AppSumo discount positioning) |

---

## Risk Register

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| Hopscotch launches AppSumo LTD before CreditsDesk | Medium | High | Prioritize speed; Winsupply + QBO CSV as differentiators remain valid even if Hopscotch goes LTD |
| Market size smaller than projected | Medium | Medium | Break-even at 7 customers; LTD revenue positive with any traction; low downside |
| Distributor PDF format changes break parsers | Low | High | Build column-mapping UI for resilience; customer-submitted format reports; design parser for format version detection |
| "What if I find nothing?" adoption barrier | High | Low | Free demo with pre-loaded statement; 60-day AppSumo guarantee; "Demo finds $2,241 — yours will too" framing |
| ServiceTitan builds natively (12–18 month horizon) | Low near-term | High long-term | Establish category brand before they enter; expand to electrical/plumbing for defensibility |
| AppSumo deal underperforms (<100 buyers in 2 weeks) | Medium | Medium | Diagnose: test landing page copy, demo video, ROI calculator messaging; don't pivot product without data |

---

## Appendix: Research Foundation

This product brief is informed by comprehensive market research conducted December 28, 2026, covering:

- **Market size:** 125,652 HVAC employer establishments; 178,663 owner-operator nonemployer businesses (BLS/Census NAICS 238220)
- **Industry revenue:** $159.4B (IBISWorld)
- **Competitor direct verification:** Hopscotch AP Profit Shield (hopscotchbuilt.com/scanner/), WarrantyCatch (warrantycatch.com/), Operlay (operlay.com/) — all fetched December 28, 2026
- **Financial impact:** $8K–$25K/truck/year unclaimed credits; 12–18% recovery rate (WarrantyCatch, industry reports)
- **Market formation signal:** Hopscotch Show HN December 4, 2026 — 2 HN points; confirms category forming, not yet viral
- **Winsupply expansion:** Philadelphia metro expansion confirmed 2026 (Distribution Strategy Group)

**Research Confidence:** HIGH for market size and competitor pricing (direct verification); MEDIUM for financial impact estimates (industry reports with variance).

**Primary competitive research sources:**
- https://hopscotchbuilt.com/scanner/
- https://warrantycatch.com/
- https://operlay.com/
- https://news.ycombinator.com/item?id=50766762
- https://distributionstrategy.com/2026/10/winsupply-plans-philadelphia-expansion-as-model-for-other-metro-markets/

---

*Product Brief created: 2026-12-29*
*Author: Root (Automated BMAD Pipeline)*
*Next step: create-prd — Build detailed Product Requirements Document from this brief*
