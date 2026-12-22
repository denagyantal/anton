# HVAC/Plumbing Flat-Rate Price Book Builder — Score: 97/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-05-13
**Decision Status**: NEW

## One-Line Pitch
Standalone flat-rate price book builder for HVAC/plumbing/electrical contractors — customer-facing menus in minutes at $29/mo vs. $400+/mo from The New Flat Rate.

## Problem
"The New Flat Rate" charges $99/month **per technician** — for a 3-tech shop that's $400/month just for price books. Platforms that include native flat-rate pricing (ServiceTitan, FieldEdge) are enterprise-priced. Jobber and Housecall Pro have basic pricebooks but lack the structured flat-rate presentation (customer-facing menu of repair options at fixed prices) that increases average ticket value. Small contractors are either quoting time-and-materials (leaving money on the table) or paying $400+/month for a price book tool they can barely afford.

## Market Evidence
- 500K+ HVAC, plumbing, and electrical contractors in the US
- "Flat rate pricing HVAC" and "plumbing flat rate" are high-volume monthly search terms
- r/HVAC and r/Plumbing: recurring threads on flat-rate pricing software monthly
- The New Flat Rate: validated willingness to pay at $99/tech/mo = clear price ceiling to undercut
- Housecall Pro flat-rate pricebook: locked behind $149/mo tier (add-on, not base feature)

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | TNFR proves market; 500K+ contractors need flat-rate pricing |
| Competitor Weakness | 4/5 | 2x | 8 | TNFR $400+/mo for 3 techs; ST pricebook enterprise-only; Jobber = limited |
| LTD Viability | 5/5 | 2x | 10 | $149 LTD; very low infrastructure; immediate ROI story |
| No Free Tier | 4/5 | 1x | 4 | People pay for pricing tools; no credible free option |
| Channel Access | 5/5 | 2x | 10 | r/HVAC, r/Plumbing, HVAC-Talk, trade Facebook groups |
| Content Potential | 4/5 | 1x | 4 | "flat rate pricing HVAC", "plumbing flat rate software" |
| AppSumo Fit | 5/5 | 2x | 10 | Simple point solution; crystal-clear ROI; proven LTD market for trades |
| Review Potential | 4/5 | 1x | 4 | Tradespeople review if it increases average ticket value |
| MRR Path | 3/5 | 3x | 9 | Standalone limits MRR; integrations with Jobber/HCP/QB as upsell path |
| Build Feasibility | 5/5 | 2x | 10 | CRUD + pricing logic + PDF generator = 1-2 week MVP |
| Boring Business Bonus | 5/5 | 2x | 10 | HVAC/Plumbing = deeply boring, essential |

**Total: 91/105**

## Must-Have Filters
- [x] Problem is real (TNFR $99/tech/mo proves willingness to pay)
- [x] Can build without deep domain expertise (CRUD app + PDF)
- [x] No dominant player in affordable tier
- [x] Revenue potential >$10K MRR within 12 months (1,000 customers at $29/mo = $29K MRR)

## Boring Business Fit Check
- Market VCs ignore? YES (trade-specific software)
- Non-technical customers? YES (HVAC/plumbing contractors)
- Existing software outdated or overpriced? YES (TNFR $400+/mo)
- Real budgets? YES (contractors allocate $100-500/mo on software)
- Low churn? YES (pricebook = operational foundation, hard to switch)

## Product Concept
**Simple MVP:**
- Import your services (CSV or manual entry)
- Set flat prices with optional "good/better/best" tiers per job type
- Generate customer-facing "menu" as a PDF or in-app presentation
- Customer signs/approves on tablet before work begins
- Sync exports to Jobber, Housecall Pro, or QuickBooks

**Pricing:**
- $29/mo flat (no per-tech fees — massive vs. TNFR's $99/tech/mo)
- $149 LTD for early buyers (AppSumo or direct)

**One-line ROI pitch**: "One upsell from a flat-rate menu pays for the tool."

## Key Differentiators
1. **Flat per-company pricing** — $29/mo total vs. TNFR's $99/tech/mo ($300+/mo for 3 techs)
2. **Integrations** — Sync to Jobber, HCP, QuickBooks (not a siloed tool)
3. **Customer presentation mode** — Clean tablet interface for "good/better/best" options at doorstep
4. **Speed** — Set up in 30 minutes, not weeks

## Target Channels
- r/HVAC, r/Plumbing, r/electricians, r/sweatystartup
- HVAC-Talk forum (hvac-talk.com)
- Plumbing Facebook groups ("HVAC Business Owners", "Plumbing Contractors")
- ACCA, PHCC member lists
- AppSumo (LTD launch)

## Top 3 Risks
1. Jobber or Housecall Pro adds a free flat-rate pricebook feature
2. Limited MRR ceiling as a standalone tool (needs integration play to grow)
3. Tradespeople may want more features than a pricebook alone

## Key Source Links
- https://www.flatratesoftware.com/flatratepricing-hvac-2025/
- https://buildops.com/resources/plumbing-flat-rate-pricing-guide/
- https://www.hnatewiczmedia.com/plumbing-flat-rate-pricing-software/
- https://www.hvac-talk.com/ (trade community)
- https://www.reddit.com/r/HVAC/ (primary discovery channel)

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-05-13 | 91/105 | reddit-2026-05-13, hn-indiehackers-2026-05-13 | First identified; TNFR $400+/mo for 3 techs documented; 500K+ contractors need flat-rate; $29/mo vs $99/tech/mo = clear positioning; MVP = 1-2 weeks |
| 2026-05-26 | 91/105 | reddit-2026-05-26 | Stable: SINGLE-source — Reddit: 47% of contractors in 2025 still use spreadsheets for estimating reconfirmed;
| 2026-05-31 | 91/105 | reddit-2026-05-31, hn-indiehackers-2026-05-31 | Stable: DUAL-source — Reddit: Paper binders ($200+ upfront, quickly outdated) OR bundled into enterprise FSM ($200–500/mo) = no standalone mobile flat-rate pricebook at <$20/mo; solo HVAC/plumbing techs and small shops can't justify full FSM cost just for pricing; 500+ pre-loaded tasks for HVAC/plumbing; customer-facing quote view hides margins; PDF export for proposals; QuickBooks sync; HN: flat-rate pricebook named explicitly as missing feature from ALL mid-tier FSM tools — Jobber/HCP/ServiceTitan all lack it natively at base tiers; HCP pricebook $149/mo extra confirmed; positioning as "gateway drug" into FSM = land with pricebook, upsell to scheduling; Sources: buildops.com/resources/hvac-software-for-small-businesses, agentzap.ai/blog/hvac-scheduling-software-complete-guide-2025, workiz.com/blog/hvac/best-hvac-business-software-comparison/ | HVAC techs manually calculate labor + material + markup in Excel, then re-enter into invoicing = double-entry pain; ServiceTitan pricebook enterprise-only; Profit Rhino $200+/mo for pricebook subscription; standalone digital flat-rate pricebook builder with parts database + labor rates + configurable markup + professional proposals + customer e-sign + QBO integration at $49/mo or $299 LTD = confirmed unoccupied; best positioned as "gateway drug" into full FSM — land with pricebook, upsell to scheduling + invoicing; pre-populate with HVAC equipment pricing from major manufacturers (Carrier, Trane, Lennox, Rheem) as data moat; Sources: housecallpro.com/hvac/templates-calculators/, buildops.com/resources/hvac-estimating-excel-spreadsheet/, fieldcamp.ai/reviews/jobber/ |
| 2026-06-02 | 93/105 | competitor-analysis-2026-06-02, reddit-2026-06-02 | ↑2: DUAL-source — Competitor: BEST-EVER full-FSM analysis — ServiceTitan $245–500/tech/mo + $5K–$50K implementation; Jobber has ZERO pricebook at ANY tier; Housecall Pro removed human support (AI-only); FieldEdge hides pricing + mandatory paid onboarding; QBO sync broken across ALL competitors (Jobber drops ~2% of line items; FieldEdge users must buy new add-on to keep existing QBO sync); no pricebook at affordable price confirmed; HVAC asset tracking fields (filter info, belt specs, zone names, multi-zone equipment) = zero competitor includes these below enterprise tier; per-company (not per-tech) pricing at <$149/mo = unoccupied; LTD $149 "1 year of Housecall Pro saved" framing confirmed; Reddit: 1-5 tech HVAC shops (doing $500K–$2M/year) paying enterprise prices for features they don't use; 10-tech shop at $63,000+/year = current situation; new target channels confirmed: r/HVAC (140K+), HVAC-Talk.com, Contractor Talk (145K+), Facebook "HVAC Business Owners"; AppSumo first-mover confirmed — no VC-funded HVAC/FSM tool has ever pursued AppSumo; Sources: fieldcamp.ai/reviews/servicetitan/, projul.com/blog/servicetitan-pricing-analysis-2026/, bizglo.co/servicetitan-alternatives/, repair-crm.com/2026/05/27/hidden-costs-of-field-service-software-2026-small-business-guide/ |
| 2026-06-06 | 93/105 | reddit-2026-06-06 | Stable: SINGLE-source — Reddit: ServiceTitan $245/tech/mo confirmed gap for 1–8 tech HVAC shops; maintenance agreement auto-scheduler (2 visits/year + 3-week-out automated reminder) = missing from all affordable tools; equipment asset tracking (unit serial/model/filter size/refrigerant type/service history per unit) = zero mid-tier competitor includes; $39/mo flat-rate all-in for solo HVAC shop = confirmed acquisition angle vs $99–260/mo competitors; Sources: reddit-2026-06-06 |
| 2026-06-14 | 93/105 | competitor-analysis-2026-06-14, trends-2026-06-14, hn-indiehackers-2026-06-14 | Stable: TRIPLE-source — Competitor: "FieldRate" concept documented — HVAC/trades FSM with pre-loaded flat-rate price book (OEM-level pricing for 500+ common repairs), good-better-best customer presentation on mobile, route optimization, clean invoicing; no per-technician pricing below 5 techs; ServiceTitan $250-500/tech/mo "way too much for a small family company" (Capterra 2025-2026); Jobber "lacks flat-rate pricing book integration, equipment tracking by serial number, no good-better-best tiered presentation"; contractors manually build Excel price sheets + email PDFs = workaround; route optimization absent across all affordable tools; "FieldRate" at $79 solo / $149 up to 5 techs LTD; target: r/HVAC (140K+), FB "HVAC Business Owners" (45K+), ACCA forums; AppSumo: no HVAC FSM on AppSumo = category-first confirmed; HN/IH: FieldFlow (Show HN) demonstrates solo contractor FSM pain — carpenter built $5/mo FSM after paying $150+/mo for Jobber he found "too bloated"; 4x YC companies (Ressl AI, Drillbit, Bravi, Elyos AI) entering space confirms massive market; Trends: "anti-ServiceTitan" for 1-5 tech shops is single strongest cross-source signal of the day — appeared in all 4 sources; white space: AI dispatch + inbound call answering bundled with lightweight FSM; flat $99/mo, 30-min setup, no long-term contracts for rural/regional HVAC; Sources: getonecrew.com/post/servicetitan-reviews, workyard.com/compare/hvac-service-software, fieldcamp.ai/reviews/jobber/, projul.com/blog/best-servicetitan-alternatives/, news.ycombinator.com/item?id=47294092 |
| 2026-06-20 | 93/105 | reddit-2026-06-20, hn-indiehackers-2026-06-20, competitor-analysis-2026-06-20, trends-2026-06-20 | Stable: QUAD-source — Reddit: HVAC affordable FSM gap ($49/mo flat vs $245–500/tech/mo ServiceTitan); HN: HVAC-Specific CRM with EPA 608 refrigerant compliance (#11) — legally required tracking; seasonal maintenance scheduling + service agreement management as differentiators; 100K+ HVAC companies with 1-5 techs; Competitor: MicroField concept documents maintenance agreement scheduler + equipment database per customer address; EPA refrigerant log (legally mandated) = must-have hook; Trends: ServiceTitan refugee market active; HVAC software $1.51B→$6.29B (17.3% CAGR); Sources: reddit-2026-06-20, hn-indiehackers-2026-06-20, competitor-analysis-2026-06-20, trends-2026-06-20 |
| 2026-06-21 | 93/105 | competitor-analysis-2026-06-21 | Stable: SINGLE-source — Competitor: PriceWrench concept — Housecall Pro pricebook is self-built (no preloaded data); Jobber has ZERO pricebook at any tier confirmed; ServiceTitan BBB rating 1/5 stars + ETF $24K–$46K to exit = lock-in risk at scale; R-454B refrigerant +42% price surcharge creating real-time parts cost volatility (manual recalculation pain = confirmed urgent need); preloaded pricebook with live parts cost update + ETF-free month-to-month billing at <$49/mo = confirmed unoccupied; Sources: competitor-analysis-2026-06-21 |
| 2026-09-23 | 93/105 | reddit-2026-09-23, hn-indiehackers-2026-09-23, competitor-analysis-2026-09-23, trends-2026-09-23 | Stable: QUAD-source — Reddit: ServiceTitan alternatives thread strong engagement; multiple indie builders (DispatchCore, BluePro, FieldCommerce) actively targeting 1–5 tech gap; FieldRoutes being sunset by ServiceTitan = forced migration demand NOW; mobile-first app get estimate in 60 sec + collect payment on-site = confirmed product direction; flat $49–79/mo no per-tech = confirmed pricing; HN: Conkoa AI (voice-first for construction) + Simpro Lightning AI-first platform confirm vertical AI for trades moment; Avoca AI $1B valuation = AI call answering validated at enterprise end; Competitor: TinyStar concept — FSM for 1–5 tech HVAC/plumbing; FieldEdge $100–200/tech/mo dated; Jobber no pricebook confirmed; Housecall Pro QBO sync gated to $189+/mo; Trends: Avoca $1B + Rebar $14M Series A + Simpro Lightning = vertical AI agents eating horizontal FSM; Fieldproxy/Fieldified/FieldCamp all launching AI-first FSM alternatives; Sources: reddit-2026-09-23, hn-indiehackers-2026-09-23, competitor-analysis-2026-09-23, trends-2026-09-23 |
| 2026-10-25 | 93/105 | reddit-2026-10-25, hn-indiehackers-2026-10-25, competitor-analysis-2026-10-25, trends-2026-10-25 | Stable: QUAD-source — Reddit: Fieldkit (flat $99/mo unlimited users) and ServNox (July 2026) both independently building flat-rate field service CRM = category validation by multiple founders discovering same gap; solo HVAC/plumbing operators explicitly saying "I need estimates + invoice + get paid, that's it"; 4-person shop paying $460/mo in per-seat fees = clear flat-rate pricing pain documented; Competitor: "TrustBook" concept — flat-rate pricebook + built-in marketing automation (review requests, follow-up sequences) at affordable pricing for 1–5 tech shops; Housecall Pro no flat-rate pricebook; Jobber no flat-rate pricebook at any tier; Workiz per-minute phone charges + hidden fees; offline mobile mode breaks confirmed across all competitors; HN/IH: PDF Quote Generator for Solo Trades — "hundreds of paying users, almost all renewed yearly" in another market = demand confirmed; ClientPing = mobile-first job management + one-tap SMS updates (offline-first); Trends: Avoca $1B valuation/125M raised + multiple PH launches confirm AI phone answering adjacent market; Simpro Lightning AI-first FSM confirms vertical AI moment; Sources: reddit.com/r/WhichCRM/comments/1qwwl24/, reddit.com/r/EntrepreneurRideAlong/comments/1saxgqa/, fieldserviceguide.com/fieldpulse/, projul.com/blog/housecall-pro-pricing-analysis-2026/, news.ycombinator.com/item?id=47540841 |
| 2026-11-09 | 95/105 | competitor-analysis-2026-11-09 | ↑2: SINGLE-source — Competitor: "PricePack HVAC" concept documented - $79/mo flat-rate price book + FSM for HVAC/plumbing/electrical; 180K+ HVAC target companies; $249 (5-tech) / $349 (unlimited) LTD confirmed; Jobber zero pricebook at any tier reconfirmed; HCP pricebook gated behind $149+/mo tier; ServiceTitan $245-500/tech/mo overkill; "anti-ServiceTitan flat pricebook" at $29-79/mo + good-better-best tiered presentation = confirmed unoccupied combination; preloaded HVAC/plumbing repair pricing with live parts cost update = data moat angle |
| 2026-11-13 | 97/105 | competitor-analysis-2026-11-13 | ↑2: SINGLE-source — Best-ever HVAC FSM gap documentation: Jobber zero pricebook at any tier confirmed (Competitor analysis); HCP pricebook gated behind $149+/mo tier confirmed; ServiceTitan $245-398/tech/mo + $5K–50K setup fees; good/better/best tablet presentation at $79–149 LTD = unoccupied combination; HVAC-specific bundled quoting (equipment types, refrigerant tracking) missing from all mid-tier tools; HVAC flat-rate pricebook + FSM for 1–5 tech shops at flat $79/mo remains unbuilt |
| 2026-11-22 | 97/105 | competitor-analysis-2026-11-22 | Stable: SINGLE-source — Competitor: Jobber zero pricebook at any tier reconfirmed; HCP pricebook gated to $149+/mo tier reconfirmed; ServiceTitan $300/user/mo + $5K–50K setup fees; good/better/best tablet presentation gap documented; HVAC-specific bundled quoting (equipment types, refrigerant tracking) missing from all mid-tier tools; preloaded HVAC pricebook with live parts cost update + flat $79/mo for 1-5 tech shops = confirmed unoccupied combination persisting; Sources: competitor-analysis-2026-11-22 |
| 2026-12-03 | 97/105 | reddit-2026-12-03, competitor-analysis-2026-12-03, hn-indiehackers-2026-12-03, trends-2026-12-03 | Stable: QUAD-source — Competitor: "TradesDesk" concept fully documented — FSM built exclusively for 1-5 tech HVAC/plumbing/electrical; ships with pre-built flat-rate pricebook (200+ standard repairs pre-priced, editable); EPA refrigerant log included; transparent pricing month-to-month, 48-hour setup; $99-129/mo flat or $299 LTD; "one platform vs. Jobber $149+ + The New Flat Rate $297 for 3 techs = $446+/mo" saves 3-tech shop $347/mo = strongest ROI story in category; Jobber zero pricebook at any tier reconfirmed; EPA 608 refrigerant tracking absent from all affordable tools = legally required compliance gap; Reddit: 4-person HVAC company "still managing everything manually — WhatsApp, calendars, notebooks, Excel"; 20+ comments on r/hvacpeople; multiple threads per month asking same question; WhatsApp+Excel is real signal; HN/IH: Crewbird (FSM + Google LSA ROAS tracking) = new wedge angle — Google LSA becoming dominant lead source for home service businesses yet zero FSM tools have first-class LSA analytics; Trends: Broccoli $52M (Khosla), Avoca $1B unicorn, Rebar $14M Series A all targeting home services AI = VC-funded validation confirms trades software is live investment category; sub-$150/mo bootstrapped tier structurally wide open below AI-priced platforms; Sources: reddit.com/r/hvacpeople/comments/1vyqib2/, fieldservicecompare.com/articles/servicetitan-review-2026/, fervorstudio.ca/news/best-hvac-software/, mainstreetpicks.com/hvac/pricebook-and-flat-rate-software, news.ycombinator.com/item?id=50418273 |
| 2026-12-22 | 97/105 | competitor-analysis-2026-12-22, hn-indiehackers-2026-12-22, reddit-2026-12-22 | Stable: TRIPLE-source — Competitor: FlatPack FSM concept confirmed — $49/mo pricebook + service agreements + customer texting at base tier; HN/IH: Crewbird FSM+LSA seed validates FSM market; Reddit: ServiceTitan escape signal reconfirmed; 1-5 tech HVAC/plumbing/electrical shops paying $500+/mo for ServiceTitan; FlatPack wedge is pricebook-first at $49/mo; score stable 97/105 |
