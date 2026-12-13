---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments:
  - ideas/shortlisted/craft-brewery-inventory-ttb-compliance.md
  - _bmad-output/planning-artifacts/market-research-craft-brewery-management.md
workflowType: 'product-brief'
lastStep: 5
project_name: 'craft-brewery-management'
research_topic: 'craft-brewery-management'
user_name: 'Root'
date: '2026-12-13'
---

# Product Brief: Craft Brewery Inventory & TTB Compliance

<!-- Generated autonomously from shortlisted idea + completed market research — 2026-12-13 -->

---

## Executive Summary

**BrewCompliant** (working title) is a TTB-first brewery management SaaS built for the 5,000+ US nano and micro-breweries currently operating on spreadsheets, paper logs, and QuickBooks hacks. Every US brewery must file a Brewer's Report of Operations with the TTB (Alcohol and Tobacco Tax and Trade Bureau) — a federal legal requirement — yet no affordable, easy-to-use tool auto-generates this report from daily batch records. The result: owners spend 2–4+ hours monthly on manual compliance work and lose an average of $12,000/year to poor inventory tracking.

The dominant solution, Ekos, starts at $289/month ($3,468/year) — prohibitively expensive for nano breweries with $100K–$500K annual revenue. BrewLedger ($49.99/month, launched 2025) is the closest affordable alternative but lacks brand recognition, case studies, and direct distribution into the craft brewery community.

BrewCompliant targets the **$79/month** sweet spot — 73% less than Ekos, feature-superior to BrewLedger, and positioned on the two non-negotiable pain points: TTB compliance automation and ingredient inventory tracking. A founding-member **$349 lifetime deal** via direct craft-community distribution (state guild events, r/TheBrewery, Brewbound) validates the market before converting to SaaS pricing.

BarBrain's €50K MRR at 1,000+ paying beverage businesses (2026-12-08 confirmation) provides direct proof this business model works at scale. The craft brewery sub-vertical has a unique regulatory wedge — TTB compliance — that generic beverage inventory tools don't address.

**Opportunity window:** Beer30 Lite launched at $30/month in April 2026 and BrewLedger is gaining traction. A well-executed Q1 2027 launch can establish category leadership before BrewLedger gains brand recognition and case studies.

---

## Core Vision

### Problem Statement

5,000+ US nano and micro-breweries are running TTB-mandated federal compliance reports manually — copying numbers from spreadsheet tabs, re-calculating ingredient totals by hand, and spending hours each month on work that should take 10 minutes. The same breweries are losing ~$12,000/year to poor inventory management: over-purchasing ingredients, untracked waste, and inaccurate COGS on every batch.

The TTB Brewer's Report of Operations (Form 5130.9) is not optional. Every licensed brewery must file monthly or quarterly documentation of production volumes, materials used, and excise taxes owed. An error triggers penalties; an audit with incomplete records can shut a brewery down.

The problem has a simple technical solution — log batches, track ingredients, auto-calculate the TTB figures — but no affordable tool executes it well for small breweries.

### Problem Impact

**Compliance pain:**
- TTB estimates 18.75 hours/year for semi-monthly filers on the excise return alone; real-world experience is significantly worse as brewers pull from disconnected spreadsheets
- Compliance errors expose breweries to federal excise tax penalties
- Monthly deadline pressure creates a recurring stress cycle for every owner-operator

**Inventory loss:**
- Average $12,000/year lost per brewery to over-purchasing, waste, and yield discrepancies (documented across multiple sources)
- Spreadsheets break down at 4–6 active recipes; collapse completely at 10+ concurrent batches
- Inaccurate COGS leads to chronically underpriced beer and undetected margin erosion
- Lot tracking failures create food-safety liability when ingredient recalls occur

**Scaling pain:**
- Google Sheets lacks conflict prevention when multiple team members update inventory simultaneously
- No automatic linkage between recipe and actual batch means every batch requires manual reconstruction
- 15–25 hours/week of data entry and verification in some operations

### Why Existing Solutions Fall Short

| Solution | Why It Fails Nano/Micro Breweries |
|----------|----------------------------------|
| **Ekos Essentials** ($289/mo) | Prohibitively expensive at $3,468/year for a brewery with $200K revenue; add-ons inflate cost further (+$75/mo keg tracking, +$20/mo lot tracking, +$50/mo QuickBooks) |
| **OrchestratedBEER** ($1K–$2.5K+/mo) | Enterprise-only; requires dedicated IT staff; months of implementation |
| **Ollie** ($201/mo floor) | Still $2,412/year; underserves producers under 500 bbl/year |
| **Beer30** ($118–$313/mo) | Modular pricing creates decision complexity; Beer30 Lite ($30/mo) lacks full TTB automation |
| **BrewLedger** ($49.99/mo) | Launched 2025, limited brand recognition, no case studies, no community distribution |
| **Google Sheets / QuickBooks** | No understanding of brewery workflows; TTB reports require complete manual reconstruction every period |

The fundamental gap: no product combines **TTB Form 5130.9 auto-generation + batch inventory tracking + recipe costing** at a price point accessible to nano/micro breweries with a user experience that doesn't require weeks of onboarding.

### Proposed Solution

BrewCompliant is a **TTB-first brewery management tool** that auto-generates the Brewer's Report of Operations directly from daily batch records — eliminating the monthly compliance scramble and providing real-time ingredient inventory as a natural byproduct.

**Core workflow:**
1. Owner logs a batch by selecting a recipe and entering actual ingredients used + volumes at each stage
2. System tracks grain → wort → fermented → packaged automatically, calculating yield and losses
3. Ingredient inventory deducts automatically; reorder alerts fire when thresholds are crossed
4. At month/quarter end, TTB Form 5130.9 auto-populates from accumulated batch records — owner reviews and files in under 30 minutes
5. Recipe costing updates in real-time as ingredient prices change — COGS is always accurate

**Delivery model:**
- Web app + offline-first mobile (for cellar operations — logging from walk-in coolers and tank rooms)
- Flat-rate pricing ($79/month) — no production volume gates, no add-on fatigue
- Founding member LTD ($349 one-time) for first 150–200 customers via direct community channels
- Same-day setup ("operational by end of your first batch") — not a 3-month ERP implementation

### Key Differentiators

1. **TTB accuracy guarantee** — no competitor makes an explicit compliance guarantee; first mover creates trust moat; compliance professional validation of Form 5130.9 logic before launch

2. **Sub-30-minute onboarding** — guided setup flow that creates first TTB report during onboarding; vs. weeks-long Ekos implementation with dedicated onboarding team

3. **Offline-first mobile** — cellar operations happen in refrigerated rooms with poor WiFi; BrewLedger is the only competitor with this; we match and extend it with tank-side logging UX

4. **Transparent flat-rate pricing** — $79/month, no add-ons, no volume gates; eliminate the add-on anxiety that makes Ekos feel like a bait-and-switch

5. **Recipe costing with live ingredient pricing** — real-time COGS per batch as ingredient costs change; universally unmet by competitors; directly addresses the $12K/year inventory loss

6. **Community-led distribution** — founding member program via state guild events and r/TheBrewery creates social proof before SaaS launch; brewery community is tight-knit and word-of-mouth spreads rapidly

7. **Pricing pitch that writes itself** — "$349 once vs. $3,468/year Ekos" is immediately compelling to any nano brewery owner

---

## Target Users

### Primary Users

**Persona 1: The Homebrewer-Gone-Pro (Nano Brewery Owner-Operator)**

*"Marcus" — 42-year-old owner of a 7-barrel nano brewery in Colorado. Runs the business alone with part-time weekend help. Produces 10–12 batches per month of 4–6 rotating styles. Annual revenue: ~$280K, mostly taproom pints and crowlers.*

**Context:**
- Spends 3–4 hours the last weekend of each month pulling TTB numbers from a Google Sheet with 11 tabs
- Has a "TTB dread" feeling every month — worried he's miscalculated something, never sure the figures are right
- Uses a separate spreadsheet for ingredient inventory that's always 2–3 batches behind
- Knows he over-orders Cascade hops but can't see clearly enough to stop

**Current workflow:**
- Google Sheets for recipes and batch records (maintained by Marcus, often skipped mid-month)
- Paper log in the fermentation room for specific gravity readings and tank moves
- Quickbooks for payroll and utilities — doesn't connect to anything brewing-related
- TTB filing: manual calculator work every period; has filed late twice in 3 years

**Problem experience:**
- TTB filing anxiety: "I'm never 100% sure I'm filing the right numbers"
- Inventory waste: found 40 lbs of Crystal 60 malt behind the mill that he'd forgotten he bought
- Scaling difficulty: added a third fermenter last spring and spreadsheets became unmanageable
- Time cost: 2–3 hours/week of admin that could be brewing time

**What success looks like:**
- "I log my batch, it tracks my ingredients, and at the end of the month I click a button and get my TTB report. That's it."
- Knowing his actual cost per batch so he can price his seasonal specials correctly
- Not worrying about TTB compliance or audit exposure

**Software budget:** $0–$79/month; LTD receptivity **very high** — $349 one-time is less than one month's ingredient order
**Acquisition:** r/TheBrewery (active member), attends Colorado Brewers Guild quarterly meetings, reads Craft Brewing Business

---

**Persona 2: The Taproom Microbrewery Ops Manager**

*"Priya" — 34-year-old head brewer and de facto operations manager at a 15-barrel taproom brewery in Portland, OR. 6 employees, 20–25 styles/year, 400 bbl annual production. Revenue: ~$1.1M (taproom + small self-distribution).*

**Context:**
- Currently on Ekos Essentials ($289/month); dissatisfied with the UI and the add-on cost structure
- Spends 30+ minutes/month reconciling Ekos data with QuickBooks because the integration "loses" packaging records
- Distribution tracking is in a separate Google Sheet because Ekos's keg tracking module costs extra
- Responsible for TTB filing; delegates batch data entry to the assistant brewer who finds Ekos confusing

**Current workflow:**
- Ekos for batch records and TTB (mostly works but creates frustration)
- Separate spreadsheet for keg movements and distribution
- QuickBooks integration that partially works
- Monthly Ekos → QuickBooks reconciliation that takes 1.5 hours

**Problem experience:**
- Add-on fatigue: "Every feature I actually need costs extra"
- UI friction: assistant brewer enters data incorrectly 2–3 times per month due to confusing Ekos forms
- Reconciliation time: monthly QuickBooks sync still requires manual intervention
- Mobile gap: cellar notes go on paper because Ekos mobile is "basically unusable on the phone"

**What success looks like:**
- One tool that handles batches, inventory, and TTB — no extra reconciliation steps
- Mobile that works in the cellar (tank-side OG readings, dry hop additions, packaging logs)
- Flat pricing so she can predict the annual software budget

**Software budget:** Up to $150/month; LTD receptivity **moderate** — values reliability and support guarantees for compliance-critical work
**Acquisition:** Brewers Association events, Brewbound newsletter, state guild connections

---

### Secondary Users

**Assistant Brewer / Cellar Operator (Secondary)**

Young brewer (22–28), often part-time or seasonal. Responsible for tank moves, dry hop additions, packaging, and gravity readings. Currently logs on paper or in Ekos with minimal training. Needs:
- Simple mobile logging (one form, tap to log)
- No need to understand the TTB implications of what they're entering
- Offline capability for cellar environments

**Purchasing/Bookkeeper (Decision Influencer)**

For taproom microbreweries, a part-time bookkeeper manages ingredient POs and QuickBooks. They influence software decisions because they care about QuickBooks integration accuracy. Needs:
- Clean export of batch costs and ingredient spending for QuickBooks
- Reliable COGS figures per batch for P&L accuracy

### User Journey

**Discovery:**
- Marcus finds BrewCompliant via an r/TheBrewery post: "I switched from spreadsheets to this — filed my TTB report in 20 minutes last month"
- Priya encounters BrewCompliant at a Brewers Association regional event where BrewCompliant is a sponsor/exhibitor; sees the "switch from Ekos" messaging
- Both search "Ekos alternative" and find a Brewbound editorial piece about BrewCompliant's founding member launch

**Onboarding:**
- Landing page CTA: "File your first TTB report today — set up in under an hour"
- Guided setup: enter brewery name, license number, production class → import first recipe (CSV template provided) → log first batch → system shows what the TTB report section looks like from that one batch
- "Aha!" moment: seeing Form 5130.9 auto-populated from batch data for the first time — "it actually pulled the numbers automatically"

**Core usage pattern:**
- Weekly: log 1–3 batches (10–15 minutes each), check ingredient inventory levels, review reorder alerts
- Monthly: review auto-populated TTB report, make any corrections, export/submit
- Quarterly: review batch costing report — COGS per style, yield efficiency trends

**Retention and expansion:**
- TTB compliance creates monthly lock-in — switching software means reconstructing months of batch records
- Recipe library grows over time, increasing switching cost
- Brewer advocates BrewCompliant at state guild event → 2–3 referrals per happy customer
- Upgrade path: nano brewery adds second tank → needs assistant brewer access → still on same flat-rate plan

---

## Success Metrics

### Business Objectives

**12-Month Goals:**
1. **Validate the market** — achieve 150 founding member LTD sales ($349 each) = $52,350 in launch revenue within 60 days of founding member launch
2. **Establish category presence** — become the primary "Ekos alternative" result for craft brewery software searchers by Month 9
3. **Hit $10K MRR** — 127 paying subscribers at $79/month by Month 12; demonstrates viable recurring business before seeking further investment or distribution
4. **Build social proof** — 15+ public testimonials from recognizable regional breweries before Month 10

**24-Month Goals:**
1. **$474K ARR** — 500 paying breweries at $79/month; demonstrates lifestyle SaaS or acquisition-worthy asset
2. **Community moat** — cited in top-3 by Brewers Association members when asked about software recommendations
3. **Channel diversification** — distribution relationships with 5+ state brewery guilds for direct member offers

### Key Performance Indicators

**Activation (Month 1–3):**

| KPI | Target | Measurement |
|-----|--------|-------------|
| Founding member LTD sales | 150 within 60 days of launch | Payment records |
| Onboarding completion rate | >70% complete first batch log within 7 days | Product analytics |
| Time-to-first-TTB-report | <60 minutes from signup | Product analytics |
| Beta brewery NPS | >40 from first 20 beta users | Manual survey |

**Engagement (Ongoing):**

| KPI | Target | Measurement |
|-----|--------|-------------|
| Monthly TTB report generated | >80% of active users per filing period | Product analytics |
| Weekly active usage | >60% of paying users log at least 1 batch per week | Product analytics |
| Mobile session % | >30% of batch logs from mobile | Product analytics |
| Churn rate | <5% monthly after Month 3 | Subscription data |

**Growth (Month 6–12):**

| KPI | Target | Measurement |
|-----|--------|-------------|
| MRR growth | 15–20% month-over-month during growth phase | Revenue tracking |
| CAC | <$150 per paying customer | Attributed referral tracking |
| LTV:CAC ratio | >4:1 at $79/month | Revenue ÷ CAC |
| Referral rate | >25% of new customers from peer recommendation | Signup survey |

**Value delivered:**

| KPI | Target | Measurement |
|-----|--------|-------------|
| TTB filing time reduction | From avg 3 hours → under 30 minutes | User survey at 90 days |
| Inventory accuracy improvement | Self-reported reduction in ordering errors | Customer interview |
| COGS accuracy | Users can report batch COGS within 5% of actual | Product calculation vs. user verification |

---

## MVP Scope

### Core Features

The MVP must solve two federally non-optional, universally painful problems: TTB compliance reporting and ingredient inventory tracking. Everything else is a nice-to-have.

**Feature 1: Recipe Management**
- Create and edit recipes with ingredients (grain, hops, yeast, adjuncts, water), amounts, units, and expected OG/FG
- Scale recipe to any batch size with auto-calculated ingredient adjustments
- Recipe library with version history (can't edit a recipe that has been used in a completed batch — only clone)
- Import via CSV template for migrating from spreadsheets

**Feature 2: Batch Record Creation & Tracking**
- Create a batch linked to a recipe; enter actual ingredients used (vs. expected) and actual volumes
- Production stage tracker: Brew Day → Fermentation → Conditioning → Packaging — each stage logged with date, gravity readings, and volumes
- Loss/yield tracking: system calculates actual yield vs. expected yield per batch; flags significant deviations
- Multi-user batch logging: assistant brewer can add cellar entries without full app access

**Feature 3: Ingredient Inventory**
- Ingredient stock levels maintained automatically via batch deductions
- Manual stock adjustments (deliveries, write-offs, spoilage)
- Reorder alerts: set minimum stock thresholds per ingredient; alert when triggered
- Basic lot tracking: link each inventory receipt to a supplier lot number for recall traceability

**Feature 4: TTB Brewer's Report of Operations (Form 5130.9) Auto-Generation**
- Accumulate production data by TTB production class (malt beverages, low-alcohol, etc.) from batch records
- Auto-populate all sections of Form 5130.9: materials used, production by class, tax-paid removals (taproom sales, kegs sold), on-hand quantities
- Taproom pour tracking: log firkin/keg taps consumed on-premise (required TTB line item for taproom breweries)
- Export as filled PDF and/or structured data for manual TTB portal entry
- Coverage: monthly, quarterly, and semi-monthly filing frequencies
- **Compliance professional verification** of report logic before launch (non-negotiable quality gate)

**Feature 5: Offline-First Mobile Web App**
- Progressive Web App (PWA) installable on iOS and Android
- Full batch logging capability offline; syncs when connection restored
- Optimized for one-handed cellar operation: large tap targets, minimal required fields, barcode scan for ingredient lots
- Key screens: log batch stage, add cellar note, check ingredient inventory

**Feature 6: Recipe Costing**
- Per-ingredient cost tracking (manual entry, updated when new stock received at different price)
- Automatic COGS per batch: actual ingredients used × current ingredient cost
- COGS per style over time: trend chart showing cost/barrel by recipe
- Target margin calculator: enter target price/pint, see required COGS ceiling

### Out of Scope for MVP

The following are explicitly deferred to post-MVP to prevent scope creep and ensure the TTB compliance wedge is executed with excellence:

| Feature | Rationale for Deferral |
|---------|----------------------|
| Distribution tracking (self-distribution routes, retailer accounts) | Complexity; nano/micro primary TAM mostly taproom-only |
| eCommerce / online ordering | Different product surface; Ollie/Oznr already serves this |
| POS integration | Arryved, Square, Toast POS cover taproom POS; not our lane |
| Accounts receivable / full accounting | QuickBooks/Wave handle this; we provide clean export, not replacement |
| State excise tax reports (non-TTB) | 50 different state forms; scope to 1–2 high-density states post-MVP |
| Sensory evaluation / quality lab integration | V2 feature for mid-size breweries |
| Automated ingredient pricing API | Manual entry sufficient for MVP; v2 can connect to BSG/MoreBeer catalogs |
| Supplier management / PO generation | Nice-to-have; spreadsheet + email works for nano/micro |
| Multi-location brewery support | <1% of target TAM has multiple locations |
| White-label or API for distributors | Post-revenue roadmap item |

### MVP Success Criteria

The MVP is validated and ready for SaaS pricing conversion when:

1. **Adoption:** 100 paying users (LTD or subscription) within 90 days of founding member launch
2. **TTB accuracy:** 0 known TTB filing errors in first 6 months (monitored via user support tickets and direct follow-up with beta users)
3. **Onboarding:** >70% of new signups complete first full batch log within 7 days without contacting support
4. **Retention:** <5% monthly churn after Month 3 (compliance stickiness validates the core loop)
5. **NPS:** >40 from customers who have filed at least one TTB report using the tool
6. **Community signal:** Minimum 3 unprompted positive mentions on r/TheBrewery or Brewers Association forums within 60 days of launch

**Go/No-Go decision point at Month 3:**
- If <50 paying users: re-evaluate distribution strategy; consider running a Brewers Association member survey before continuing
- If >50 paying users + NPS >30: proceed to SaaS pricing conversion and full launch campaign

### Future Vision

**Version 2 (Months 7–12 post-launch):**
- State excise tax report generation (starting with CA and CO — highest brewery density)
- QuickBooks Online two-way integration (not just export — pull invoice data back for COGS accuracy)
- Automated ingredient pricing updates via supplier catalog integrations (BSG, MoreBeer)
- Advanced yield analytics: OG/FG efficiency trends, hop utilization by style, fermentation temperature correlation
- Keg fleet tracking: monitor keg locations, deposits owed, overdue returns

**Version 3 (Year 2):**
- Distribution module: self-distribution route sheets, retailer accounts, delivery confirmations, state distributor reporting
- Sensory evaluation: forced-rank panel logging, track quality trends across batches and cellermen
- Canadian market: SFCR compliance (Canadian federal reporting equivalent to TTB) — doubles the TAM
- Multi-currency ingredient pricing for Canadian and UK markets
- Brewery benchmarking: aggregate anonymized yield and cost metrics; show how your brewery compares to peers

**Long-Term Platform Vision (Year 3+):**
- API for integration into craft beer marketplaces (Untappd for Business, BeerMenus) — real-time tap list updates from packaging records
- Brewery-to-brewery hop/grain spot market: use the inventory data to match surplus ingredients with breweries that need them
- Acquisition target: positioned as the affordable, compliance-first option that larger players (Ekos, Beer30) would acquire to capture the sub-$300/month segment; or independent lifestyle SaaS at $500K+ ARR

---

## Go-to-Market Summary

**Phase 1 — Beta (Weeks 1–8 before launch):**
- Recruit 15–20 beta breweries via r/TheBrewery DMs and 1 state guild partner (Colorado Brewers Guild first contact)
- Weekly feedback sessions; fix critical bugs; build first 5 case studies and testimonials
- TTB compliance professional review and sign-off on Form 5130.9 logic

**Phase 2 — Founding Member LTD Launch (Month 3–4):**
- $349 lifetime deal for first 200 customers
- Distribution: r/TheBrewery launch post with case studies + Brewbound press release + Colorado/California Craft Brewers Association member newsletter
- Goal: 150 LTD sales = $52,350 launch revenue; validates TAM before SaaS investment
- Avoid AppSumo — platform revenue down 50%, audience is digital marketers not brewery owners

**Phase 3 — SaaS Conversion (Month 5+):**
- Close LTD window; convert to $79/month with founding member discount ($59/month) for LTD holders who want the SaaS benefits (priority support, state tax reports when available)
- "Ekos alternative" SEO content: 10 articles targeting "brewery management software," "TTB compliance software," "Ekos alternative," "BrewLedger alternative"
- State guild partnership program: offer 20% revenue share to guild for member promotions; target 5 guilds in Year 1

**Competitive Positioning:**
- vs. Ekos: "Same compliance power, 73% less cost, setup in one day not one month"
- vs. BrewLedger: "TTB accuracy guarantee, offline-first mobile, recipe costing, brewery community backing"
- vs. spreadsheets: "File your TTB report in 30 minutes instead of 3 hours — your first month pays for itself"
