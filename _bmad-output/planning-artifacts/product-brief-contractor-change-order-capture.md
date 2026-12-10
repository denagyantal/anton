---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/contractor-change-order-capture.md
  - _bmad-output/planning-artifacts/market-research-contractor-change-order-capture.md
workflowType: 'product-brief'
lastStep: 6
date: '2026-12-10'
author: Root
---

# Product Brief: Contractor Change Order Capture

---

## Executive Summary

Solo contractors and small trade crews lose an estimated $500–$4,000 per job on verbal change orders — work they completed but could never prove was agreed to. The root cause is structural: the moment a customer says "while you're here, can you also..." is fleeting. By the time a contractor pulls up Jobber, navigates 5+ screens, creates a job, adds line items, and sends an estimate, the moment and the money are both gone.

**Contractor Change Order Capture** is a standalone mobile app that intercepts the moment of consent: the customer types a price or reviews line items on the contractor's phone, signs with their finger, receives a PDF via email, and an invoice is triggered before the contractor leaves the job site. The entire flow takes under 60 seconds.

The market is validated, the gap is structural, and the competitive window is open. Multiple indie builders confirmed paying customers in 2025–2026 (first revenue at $49 within 3 weeks of cold outreach). No standalone tool has captured the solo-operator price point ($19–$29/month or $59–$89 LTD). Full FSM platforms (Jobber, ServiceTitan, Housecall Pro) deliberately avoid fast on-site capture because it conflicts with their enterprise dispatch UX paradigm.

**Target users:** Solo HVAC techs, plumbers, electricians, and general contractors who complete "while you're here" work daily.
**Revenue model:** $19/month (solo) / $29/month (team) or $59/$89 LTD. AppSumo launch target: 300–1,000 units.
**MVP build estimate:** 1–2 weeks to working prototype (line items + signature + PDF + email + Stripe).
**12-month MRR target:** $9,500–$12,000 (500 active subscribers at $19/month).

---

## Core Vision

### Problem Statement

Contractors lose thousands of dollars monthly on verbal change orders. The pattern repeats 3–10 times per week for any active field operator:

1. Tech completes the original job
2. Customer says "while you're here, can you also…"
3. Work gets done on verbal agreement
4. Billing happens later — or never
5. Customer disputes it ("I don't remember agreeing to that price")
6. Contractor backs down rather than damage the relationship and eats the cost

The result: **77% of specialty contractors write off change order work as bad debt** at least occasionally (Clearstory 2026, n=500+). The average disputed amount is $1,200–$4,000 per incident. At five incidents per month, a contractor can lose $72K–$240K in contested revenue annually.

The problem is not that contractors don't want to document change orders. The problem is that the documentation tools they have (paper pads, general FSM platforms) are either too fragile or too slow. The moment of consent is a 30-second window; existing tools require a 5-minute setup. By the time the tech finishes setting up an estimate in Jobber, the customer has already moved on and the implicit agreement has evaporated.

### Problem Impact

The financial and operational impact on target customers is severe and measurable:

- **77%** write off change order work as bad debt at least occasionally
- **83%** say the change order process negatively impacts cash flow
- **66%** still use paper T&M tags — vulnerable to loss, illegibility, and denial
- **97%** begin work before formal approval is captured
- **48 days** average from completing T&M work to receiving signed approval (nearly two billing cycles)
- **94%** report negative relationship effects from change order disputes
- **$177 billion** estimated annual cost to the US construction industry from disputed, undocumented, or written-off change orders

For a solo HVAC tech doing 15–25 jobs per week with 3–5 change order opportunities per week, even a 50% improvement in capture rate at $400 average change order value is worth $1,500–$3,000 in recovered revenue per month — a 79–158x return on a $19/month tool.

### Why Existing Solutions Fall Short

**Full FSM platforms (Jobber, Housecall Pro, ServiceTitan):**
These tools are designed for the "book a job, dispatch a tech, invoice the customer" workflow. Change order capture requires interrupting an on-site conversation to navigate: open app → find customer → create job → add line items → send estimate → wait for signature. This is 5+ steps requiring 3–8 minutes in a 30-second consent window. The result: 66% of contractors still use paper because paper is faster than the app. Jobber also explicitly lacks budget-vs-actual tracking by phase and has no PDF auto-generation for change orders.

**ScopeProof ($9.99 one-time):**
Best feature set among standalone tools (GPS timestamps, offline-first, SHA-256 integrity). But $9.99 signals low quality, limits LTV, and rules out AppSumo-caliber distribution. No QBO integration.

**Signed Off ($99–$299/month):**
Well-built for residential construction GCs but priced out of the solo operator market. $99/month minimum excludes approximately 80% of target customers.

**SiteSign ($29/month):**
Browser-based, 60-second creation, legally binding. But the domain appeared inactive during research (December 2026) — may be abandoned. Even if active, no known distribution or community presence.

**QuoteIQ ($29.99–$299/month):**
Full CRM with native change order signing — the most credible competitive threat. 4.7-star rating with 4,100+ reviews. However, it requires wholesale CRM adoption. A contractor already using Jobber will not switch everything to QuoteIQ for change order signing alone, but they will pay $19/month for a companion tool.

**The gap:** No standalone change order signing tool at $19–$29/month is dominating the solo operator market. The LTD position is completely unclaimed.

### Proposed Solution

A mobile-first standalone app (iOS and Android) that makes capturing on-site change orders faster than the conversation itself.

**Core user flow:**
1. Open app → "New Change Order" (one tap)
2. Add line items — voice input ("2 hours labor, $150; capacitor part, $45") or manual entry
3. Customer reviews the total on the contractor's phone screen
4. Customer signs with their finger directly on screen
5. PDF generated and emailed to both customer and contractor instantly
6. Invoice triggered via Stripe "collect now" button (optional — available before contractor leaves)
7. Works offline; syncs when signal returns

The entire interaction: under 60 seconds. The customer signs before the contractor leaves the job site. The PDF is timestamped, legally binding, and both parties have a copy before anyone "forgets."

**Positioning:** Not a CRM replacement. The companion tool that fills the 60-second gap that Jobber doesn't cover. Works alongside any existing FSM or nothing at all.

### Key Differentiators

1. **Zero learning curve** — the entire app is one workflow: New Change Order → line items → customer signs → done. A contractor can learn it in 90 seconds.

2. **Offline-first** — works in basements, rural sites, and low-signal areas where contractors actually do the most change order work. Syncs when connectivity returns.

3. **Standalone companion positioning** — explicitly works alongside Jobber, ServiceTitan, Housecall Pro, or nothing. Removes the switching cost objection entirely.

4. **LTD "pays for itself" ROI story** — a $59 one-time payment vs. the first recovered change order dispute ($400–$2,000 average) is a self-evident purchase. This is the strongest AppSumo pitch in the contractor tools category.

5. **QuickBooks Online integration (moat)** — one-click push of a signed change order to QBO as an invoice. Once embedded in a contractor's bookkeeping workflow, churn approaches zero.

6. **Positioned as "stop losing money," not "another tool"** — the entire product identity is built around recovering revenue, not managing workflows. This resonates with contractors who already feel over-tooled.

---

## Target Users

### Primary Users

**Segment A — The Solo Tradesperson (Highest Pain, Fastest to Adopt)**

*Persona: Marcus, 34, independent HVAC technician*

Marcus has been running his own one-person HVAC business for 6 years in a mid-sized metro area. He earns $120K–$180K gross annually doing 15–20 service calls per week. He already uses Jobber for scheduling and invoicing ($49/month), Square for payments, and his phone for everything else.

Three to five times per week, Marcus finds additional work at a job site — a capacitor that needs replacing, a secondary unit that needs cleaning, a duct that needs sealing. He quotes the customer verbally, does the work, and plans to add it to the invoice later. By the time he bills, the customer "doesn't remember" or "didn't realize it would cost that much." Marcus backs down rather than damage the relationship.

He's lost an estimated $2,000–$4,000 this month alone on undocumented add-ons. He knows the problem. He just doesn't have a solution that fits into the actual moment.

*What Marcus needs:*
- Something he can open in 3 seconds while still standing in the customer's utility room
- A flow the customer trusts (not a random app popup — a professional PDF)
- Something that works without cell signal
- An experience that doesn't feel like confrontation — the signature is just "paperwork," not an accusation

*Marcus's "aha" moment:* The first time a customer signs the screen before he leaves, and he checks his email an hour later and sees the PDF — with the timestamp, the customer's name, the line items, and the signature — sitting there as proof.

**Segment B — Small Crew Owner-Operator (Highest LTV)**

*Persona: Diane, 42, owner of a 3-tech plumbing company*

Diane runs a small residential plumbing operation with 2 field techs and herself doing occasional jobs. Her techs are young and sometimes uncomfortable asking customers to pay for verbal add-ons. She's lost business because a tech "forgot" to document something or didn't want the awkward moment.

She needs a tool her techs can use without training — a standard process that takes the awkwardness out of the conversation entirely. ("The app does it, it's not me asking you to pay more.")

She'd pay $29/month for a 3-user plan. She's also the kind of customer who upgrades to the annual plan once she trusts the product.

*What Diane needs:*
- Multi-user support with her company name on the PDF
- Change order history by customer and by tech
- QBO integration (her bookkeeper uses QuickBooks and will love this)

**Segment C — Remodeling GC (Complex, Phase 2)**

*Persona: Tony, 51, residential remodeling contractor*

Tony runs a 5-person remodeling company doing $800K–$1.5M in annual work. He has persistent change order problems on longer projects where scope creeps week by week. He uses Buildertrend ($399/month) but it's overkill for the on-site "quick add" moment.

Tony is a later-stage customer — he needs photo evidence, lien waiver integration, and a GC/sub coordination layer that the MVP doesn't provide. He's the expansion opportunity, not the launch target.

### Secondary Users

**The Customer (Document Recipient)**

The homeowner or property manager who signs the change order is a secondary user of the experience. They don't install the app — they interact with it on the contractor's screen for 15 seconds and receive a PDF by email.

For this to work, the customer experience must feel:
- Professional (contractor's logo/name on the PDF)
- Non-confrontational (the screen shows a summary, not a demand)
- Trustworthy (a real signature, a real email, a real timestamp)
- Fast (they sign once and they're done)

**The Bookkeeper**

For Segment B customers with QBO integration, the bookkeeper becomes a secondary beneficiary: change orders appear automatically in QuickBooks as draft invoices, correctly categorized. This person often becomes an internal champion for the tool — "please never stop using this."

### User Journey

**Discovery:**
Marcus sees a post on r/sweatystartup: "Built a change order signing app in 3 weeks, got my first paying customer from cold outreach." He reads the comments. Someone links the app. He downloads it, creates a free account, and sets up a test change order in 4 minutes.

**Onboarding:**
The first screen shows one button: "New Change Order." He taps it, adds two line items, signs it himself to see what the customer sees, and gets a PDF in his email. He shows his wife. She says "why didn't you have this 6 years ago?" He enters his credit card for the $19/month plan.

**Core Usage:**
Marcus uses it 3–5 times per week. The workflow is muscle memory within a week. When a customer says "while you're here…" he pulls out his phone before he even confirms he'll do the work.

**Success Moment:**
Six weeks after signup, a customer calls to dispute a $380 capacitor replacement add-on. Marcus sends the PDF — timestamped, signed, with the customer's name. The customer goes quiet and pays. Marcus screenshots the interaction and posts it to r/Contractor: "This app just paid for itself 20 times over." The post gets 847 upvotes and 6 DMs asking for the link.

**Long-Term:**
Marcus has 4 months of signed change order history. He connects QBO and his quarterly taxes take 20 minutes instead of 2 hours because all the add-on revenue is already in QuickBooks with line items. He refers two friends in his HVAC association. He upgrades to annual.

---

## Success Metrics

**The fundamental success condition:** A contractor recovers revenue they would have lost. Everything else is a leading indicator.

### User Success Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Time to first completed change order | < 5 minutes from install | In-app event tracking |
| Change orders completed per active user/week | > 3 | Active user = at least 1 CO in trailing 7 days |
| PDF delivery success rate | > 99% | Email delivery receipts |
| Offline sync success rate | > 99.5% | Sync failure logs |
| NPS score | > 50 | Post-first-CO survey (triggered after 3rd CO) |
| User-reported disputes resolved with PDF | Qualitative | Support tickets + testimonial collection |

**Leading indicator of product-market fit:** When users post unprompted testimonials about a specific dispute they won using the app. Target: 3 organic posts within 60 days of beta launch.

### Business Objectives

**Month 1 (Beta):**
- 20–50 paying users at $19/month or $49 beta LTD
- $380–$950 MRR or $980–$2,450 LTD revenue
- 10 genuine testimonials with specific dollar amounts recovered

**Month 3 (AppSumo Launch):**
- 300+ LTD units sold ($17,700+ at $59)
- 50+ AppSumo reviews averaging 4.5+ stars
- < 0.5% refund rate
- QBO integration live and in use by 20+ connected accounts

**Month 6:**
- 200 active monthly subscribers
- $3,800 MRR
- 50 QBO-connected accounts (indicates stickiness and low churn risk)
- Monthly churn rate < 5%

**Month 12:**
- 500 active monthly subscribers
- $9,500–$12,000 MRR
- CAC payback < 3 months
- Monthly churn < 3% (QBO-integrated users target < 1%)

**Strategic objective (12–18 months):** Be discoverable as "the change order app Jobber doesn't have" via SEO and community mentions before Jobber ships a native quick-change-order module.

### Key Performance Indicators

**Acquisition:**
- Monthly new signups from organic channels (target: 60% organic vs. 40% paid by month 6)
- AppSumo deal conversion rate (clicks to purchase)
- r/sweatystartup and r/Contractor referral traffic (UTM-tracked)

**Activation:**
- % of signups who complete a first change order within 24 hours (target: > 60%)
- % of signups who complete 3+ change orders in first week (target: > 35%)

**Retention:**
- Weekly active rate among paying subscribers (target: > 70%)
- 30-day retention for LTD buyers (target: > 80%)
- Annual plan upgrade rate from monthly (target: > 25% at month 6)

**Revenue:**
- MRR growth rate (target: 20% month-over-month through month 9)
- LTV / CAC ratio (target: > 3:1)
- QBO integration attach rate (target: > 25% of paying users by month 6)

**Product quality:**
- Support ticket volume per 100 active users (target: < 5/week)
- PDF delivery failure rate (target: < 0.5%)
- App crash rate (target: < 0.1% of sessions)

---

## MVP Scope

### Core Features

The MVP scope is intentionally narrow. The validation signal from multiple indie builders confirms that the 5-step core flow is exactly right — the risk is adding complexity, not missing features.

**MVP Feature Set (1–2 week build):**

**1. New Change Order Creation**
- Open app → one tap to "New Change Order"
- Pre-filled contractor name from profile (set once during onboarding)
- Customer name field (typed, not looked up — no customer database in MVP)
- Line item entry: description + quantity + unit price
  - Voice input as alternative to typing (reduces friction on job site)
  - Running total visible at all times
  - Add/remove line items freely

**2. On-Screen Customer Signature**
- Full-screen signature canvas
- Clear "By signing, you agree to the work and pricing listed above" statement
- Customer signs with finger
- Signature image captured and embedded in PDF

**3. PDF Generation**
- Auto-generated PDF with:
  - Contractor name, company, and phone number
  - Date and timestamp
  - Customer name
  - Line items with quantities, unit prices, and subtotals
  - Grand total
  - Signature image
  - Change order number (sequential, auto-assigned)
- Professional template (contractor can upload a logo — optional)

**4. Dual Email Delivery**
- PDF emailed to customer (email entered at time of CO creation)
- PDF emailed to contractor (from their account profile)
- Delivery confirmation logged in app

**5. Offline Mode**
- Full change order creation and signing works without internet
- PDFs generated offline, queued for email delivery
- Auto-sync when signal returns
- Clear "offline mode — will sync when connected" indicator

**6. Stripe "Collect Now" Button**
- Optional — appears after signature is captured
- Opens Stripe payment link in browser for immediate card collection
- Not required to complete the change order flow; purely additive

**7. Change Order History (Basic)**
- List of all change orders created (date, customer name, total amount, status)
- Tap to view PDF
- Status: Signed / Sent / Collected

**8. User Profile / Settings**
- Contractor name and company name
- Logo upload (displayed on PDFs)
- Email address (for PDF copies)
- Stripe connection (optional, for "Collect Now")

### Out of Scope for MVP

The following are explicitly deferred. They are valuable but not required to validate the core concept and generate initial revenue:

- **Customer database / address book** — contractors type customer names per job; no CRM layer needed in MVP
- **QuickBooks Online integration** — critical for retention and stickiness, but deferred to month 2 (pre-AppSumo application)
- **Photo evidence attachment** — GPS-tagged job photos are a strong V2 feature but not required for the dispute-prevention use case
- **Customer portal** — ability for customers to view their signed documents online; deferred to V2
- **Team/multi-user accounts** — Segment B needs this; MVP serves Segment A (solo operators) exclusively
- **Change order templates** — predefined line item sets (e.g., "HVAC service call standard items"); useful but not critical for MVP validation
- **Lien waiver integration** — Phase 2/3 expansion, not MVP scope
- **GC/sub coordination** — Segment C feature, not MVP
- **Custom PDF branding beyond logo** — basic contractor info on PDF is sufficient for MVP; full custom template is V2
- **In-app payment collection** — Stripe "Collect Now" button uses external Stripe checkout; native in-app payment UI is deferred

### MVP Success Criteria

The MVP is validated and ready for AppSumo application when:

1. **20 paying users** (at any price: $19/month or $49 beta LTD) who have used the app to capture at least 3 real change orders each
2. **10 testimonials** that include a specific dollar amount recovered or a dispute resolved
3. **NPS > 40** from post-CO survey (triggered after 3rd change order)
4. **PDF delivery reliability > 99%** across diverse conditions (various email providers, offline sync)
5. **Offline mode tested** in conditions with no signal (basement, rural) with successful sync confirmation
6. **Zero critical bugs** — the app must work flawlessly for the core 5-step flow; a single failure in a customer-facing moment is brand damage

**Go/no-go decision point for AppSumo application:** All 6 criteria met, plus 20+ reviews collected from beta users (community posts count).

### Future Vision

**V2 — Integration and Team (Months 3–6):**
- QuickBooks Online integration: one-click push of signed change order as QBO invoice
- Multi-user team accounts (up to 5 techs, shared change order history by tech and customer)
- Photo evidence: GPS-tagged, timestamped photos attached to change orders
- Change order templates: save reusable line item sets (e.g., "HVAC diagnostic fee", "capacitor replacement")
- SHA-256 PDF integrity verification (following ScopeProof's model for dispute-proof documentation)

**V3 — Ecosystem and Depth (Months 6–12):**
- Customer portal: web view where customers can view all their signed documents
- Referral mechanic: "Your next change order is free — share with another contractor"
- Deposit collection flow: request partial payment at time of signature
- Jobber integration: sync signed change orders to Jobber as completed jobs
- AppSumo review-driven expansion into adjacent trades (landscaping, roofing, handyman)

**Long-term vision (12–36 months):**
The product becomes the **contractor agreement layer** — the place where every on-site agreement (new job estimate, change order, warranty, lien waiver, final sign-off) gets captured digitally. At sufficient scale (5,000+ active contractors), the product becomes acquisition-attractive to DocuSign, Adobe Sign, Jobber, or a vertical FSM consolidator.

The lien waiver integration is the clearest path to premium pricing ($99–$299/month for the GC segment) and the natural extension of the MVP's core capability (signature + PDF + legal proof).

**AI-augmented roadmap (2027–2028):**
- Voice-to-change-order: contractor speaks the line items, AI transcribes and formats
- Dispute pattern detection: flags customers with repeat dispute history
- Auto-pricing suggestions: "Similar HVAC capacitor replacements in your area average $425"
- Payment terms AI: suggests net-30 vs. collect-now based on customer history

---

## Strategic Summary

**The opportunity in one sentence:** Be the first standalone change order signing app to achieve AppSumo distribution at the solo-operator price point before Jobber ships a native quick-change-order module (estimated 12–18 months away).

**The moat:** QuickBooks Online integration + offline reliability + contractor community testimonials = a product that is embedded in financial workflows, works in the conditions contractors actually face, and has social proof from people who recovered real money.

**The path:**
1. MVP live (week 2) → beta users from r/sweatystartup cold outreach (week 3–4)
2. QBO integration (month 2) → AppSumo application with 20+ testimonials
3. AppSumo launch (month 3–4) → 300–1,000 LTD units, $17K–$59K immediate revenue
4. Subscription flywheel (month 6+) → 500 MRR subscribers at $19/month = $9,500 MRR
5. Team features + integrations (month 6–12) → LTV 2.5x with $29/month team tier

**The risk to manage:** QuoteIQ already has 4,100+ reviews at $29.99/month. The defensive play is positioning — "not a CRM, just change orders, works with any tool you already have." A contractor using Jobber will not switch to QuoteIQ for change orders alone. They will pay $19/month for the specific tool that solves the specific problem they already know they have.

---

**Product Brief completion date:** 2026-12-10
**Next step:** Run PRD workflow (`/bmad-bmm-create-prd`) using this brief as the foundation.
