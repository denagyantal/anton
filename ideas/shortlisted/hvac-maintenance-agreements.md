# HVAC Maintenance Agreement Autopilot — Score: 91/105

**Verdict**: EXPLORE FURTHER → BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-05-29

## One-Line Pitch

"Never lose a contracted visit again" — standalone maintenance agreement tracker for HVAC shops at $49–79/mo vs. $500/mo+ for ServiceTitan or spreadsheet chaos.

## Problem

Recurring maintenance agreements account for **55% of all HVAC services revenue** in the US (growing 8.3% CAGR). Yet industry data shows **1.4 contracted visits per asset go uncompleted annually** when unmonitored — meaning small HVAC shops lose revenue from agreements they've already sold, simply because they have no system to track whether contracted visits actually happened.

ServiceTitan handles this at $500–$1,500+/mo, priced for 50+ employee shops. Housecall Pro's implementation requires expensive plan upgrades. Most small shops (1–10 techs) use Excel spreadsheets to track when maintenance visits are due across dozens or hundreds of active service contracts — and miss visits constantly.

**No standalone, affordable maintenance agreement management tool exists under $100/mo.**

## Market Evidence

- ~100,000 HVAC contractors in the US; 60%+ of established shops have active maintenance agreement portfolios
- 55% revenue share from maintenance agreements = strong ROI incentive for operators to pay for this
- "HVAC maintenance agreement software" has search demand but no dominant affordable result below $100/mo
- ServiceTitan ($500–$1,500+/mo) and FieldEdge (mid-market) are the only tools addressing this — both priced for large shops
- Housecall Pro ($149–$279/mo) offers basic recurring scheduling with no contract-specific tracking
- Spreadsheets are the dominant "solution" for under-20-tech shops

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | Exists with paying customers at $500+/mo; standalone affordable tool doesn't exist yet |
| Competitor Weakness | 5/5 | 2x | 10 | No standalone tool under $100/mo; ServiceTitan overkill; HCP requires upgrade |
| LTD Viability | 4/5 | 2x | 8 | $79–$99 LTD; "never lose a contracted visit again" = strong ROI story |
| No Free Tier | 5/5 | 1x | 5 | Compliance and revenue-tracking tool; no free tier expected |
| Channel Access | 4/5 | 2x | 8 | r/HVAC, r/sweatystartup, HVAC-Talk forums, ACCA events, Facebook HVAC groups |
| Content Potential | 4/5 | 1x | 4 | "HVAC maintenance agreement software", "HVAC service contract tracking" = clear SEO |
| AppSumo Fit | 4/5 | 2x | 8 | Strong AppSumo story: "replace spreadsheets, never miss a contracted visit" |
| Review Potential | 4/5 | 1x | 4 | HVAC shop owners active reviewers; clear ROI to write about |
| MRR Path | 4/5 | 3x | 12 | Agreement management = recurring workflow = natural MRR; annual renewal tracking = built-in churn prevention |
| Build Feasibility | 5/5 | 2x | 10 | Relatively simple CRUD + reminder logic; 2–3 week MVP |
| Boring Business Bonus | 5/5 | 2x | 10 | Deeply boring: HVAC trades |
| **TOTAL** | | | **91/105** | |

## Product Concept

**"AgreementDesk"** — Standalone maintenance agreement tracker for HVAC contractors with 1–10 technicians.

**Core MVP features** (2–3 week build):
- Customer + equipment roster (unit type, age, location, serial number)
- Agreement type configuration (annual / semi-annual / quarterly) + price per agreement
- Auto-generated visit schedule per agreement
- Technician assignment per visit
- Visit completion tracking (status + photo proof + tech notes)
- Renewal date reminders at 90/60/30 days via SMS/email
- **"Missed visit alert"**: if a scheduled visit isn't completed within 7 days of due date → owner notification
- Monthly revenue dashboard: total agreement ARR, visits completed vs. scheduled, renewal pipeline

**Phase 2 (MRR upsells)**:
- QuickBooks integration for automated billing
- Automated renewal proposal email (generates draft renewal quote before expiration)
- Multi-tech assignment and route optimization for same-day agreement visits

**Pricing**:
- $49/mo — up to 50 active agreements
- $79/mo — unlimited agreements, unlimited techs
- LTD: $79 (up to 50 agreements) / $129 (unlimited)

## Key Differentiators

- **No FSM required**: doesn't replace their dispatch software — adds the agreement management layer on top (works alongside ServiceTitan, Jobber, HCP, or nothing)
- **Revenue protection framing**: "1.4 missed visits per asset per year" = ~$150–$500 in lost revenue per asset — easy ROI calculation for HVAC shop with 100+ assets under contract
- **"Agreement ARR" dashboard**: first time many small shops will see their agreement revenue as a real number, not a spreadsheet cell

## Target Channels

- r/HVAC (250K+ members), r/sweatystartup, r/hvacadvice
- HVAC-Talk forum (industry forum for HVAC techs + owners)
- ACCA (Air Conditioning Contractors of America) — 60K+ members
- Facebook: "HVAC Business Owners Network" (50K+), "HVAC Contractor Talk" (30K+)
- YouTube HVAC business channels (TheHVACShop, HVAC Know It All, Kalos Services)
- Search: "HVAC maintenance agreement software", "HVAC service contract management"

## Risks

1. **Standalone vs. feature**: Could be positioned as an FSM module rather than a standalone product; ServiceTitan has this for their customers. Mitigation: explicitly targets shops NOT using ServiceTitan (80%+ of the market).
2. **Spreadsheet inertia**: Many shop owners don't realize how many visits they're missing. Mitigation: "missed visit calculator" on landing page (enter number of agreements → estimated missed revenue per year).
3. **Market size**: 100K HVAC contractors is smaller than cleaning or landscaping. Mitigation: expandable to HVAC + plumbing + electrical (any service-contract-heavy trade) after validating with HVAC.

## Source Links

- https://www.servicetitan.com/blog/hvac-service-contracts
- https://ifactoryapp.com/industries/hvac/hvac-maintenance-agreement-management-service-contracts
- https://buildops.com/resources/hvac-service-agreement-software/
- https://oxmaint.com/industries/hvac/hvac-service-agreement-management-software
- https://www.bdrco.com/blog/hvac-business-software-guide/

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-05-29 | 91/105 | reddit-2026-05-29 | First identified — 55% HVAC revenue is agreement-based; 1.4 missed visits/asset/year = real daily revenue loss; ServiceTitan $500+/mo only option; no standalone tool under $100/mo; 100K contractors + 60%+ with agreement portfolios; 2–3 week MVP; "never lose a contracted visit again" LTD pitch; AgreementDesk concept |
| 2026-06-01 | 91/105 | reddit-2026-06-01 | Stable + NEW BILLING AUTOPILOT ANGLE: r/HVAC post from master tradesman in Germany dog-fooding a specific billing automation gap — spending "every Sunday manually triggering invoices, exporting SEPA XML files for the bank, and manually checking for failed payments" across 500+ maintenance contracts. Key new feature gap: **CPI price escalation** (auto-adjusts annual contract price by current CPI index) — shops with hundreds of contracts lose thousands annually because manually updating prices is too time-consuming to do more than once a year. ACH/SEPA batch export + failed-payment retry logic = also missing from all current tools. This is a billing-automation angle distinct from the "AgreementDesk" missed-visit-tracking concept; could be a premium billing tier at $49–79/mo (annual prepay preferred over LTD due to ongoing payment processing costs). Source: reddit.com/r/HVAC/1qa2jpi |
| 2026-06-07 | 91/105 | reddit-2026-06-07, competitor-analysis-2026-06-07, trends-2026-06-07 | Stable: TRIPLE-source — Reddit: small HVAC/plumbing shops (1-10 techs) massively overpaying — ServiceTitan costs $8,000-$15,000+/year with 12-16 week implementation; one contractor paid $4,000/month for 12-person team; ServiceTitan ease-of-setup 6.8/10 on G2 vs Jobber 8.8/10; alternatives (Jobber, FieldEdge) not HVAC-specific; Competitor: Housecall Pro Trustpilot 3.7→2.9 in 1 year; no built-in route optimization (requires Beeline Routes add-on); no offline mode (job editing breaks without internet); "built for enterprise, not 6-person shops" confirmed across multiple review sources; flat-rate pricing + zero onboarding + offline mode + built-in route optimization at <$100/mo = confirmed unoccupied combination; Trends: Rebar $14M Series A (HVAC AI estimating) + Avoca $125M AI call handling = VC validation of HVAC software market; white space is the dispatch/scheduling/FSM layer for 1-10 tech shops below $100/mo; r/HVAC, r/sweatystartup, ACCA chapters, FB "HVAC Business Owners" 50K+ = channels confirmed |
| 2026-06-17 | 91/105 | reddit-2026-06-17, competitor-analysis-2026-06-17 | Stable: DUAL-source — Reddit: ServiceTitan pricing backlash loudest consistent signal — $245+/tech/mo, $10K+ onboarding; even Housecall Pro $59–249/mo criticized for lack of customization; "no just right option for 1-10 tech HVAC shop"; communication failures (miscommunicated appointments, poor dispatch) = highest-cost problem; flat $39–79/mo no-per-tech pricing confirmed target; Competitor: ServiceTitan $8K–15K+/yr with 3–6 month onboarding; Housecall Pro GPS $20/vehicle/mo + Sales Proposals $40/mo + Price Book $149/mo as separate line items; Trustpilot 3.2/5 declining; QuoteIQ $29.99/mo solo as only sub-$50 player but limited integrations; "Solo Trades" concept: dead-simple scheduling + quoting + invoicing + payment for 1–5 tech shops; one flat price, no upsells; $79 LTD up to 3 users; r/HVAC, r/Plumbing, r/Electricians, ACCA forums; Sources: projul.com/blog/servicetitan-pricing-analysis-2026, fieldcamp.ai/reviews/servicetitan, serviceagent.ai/blogs/hvac-scheduling-software, outdoorservicehub.com/blog/housecall-pro-review |
| 2026-08-29 | 92/105 | reddit-2026-08-29, hn-indiehackers-2026-08-29, competitor-analysis-2026-08-29, trends-2026-08-29 | ↑1: QUAD-source — ServiceTitan KILLED Podium integration August 2026 with ~4 weeks notice (~1,000 contractors blindsided, trust severely damaged); Probook $40M from a16z + Sequoia (June 2026) = third major VC round this year validating 1-5 tech shop market; BuildOps approaching $100M ARR (Inc. August 2026 feature) proves trades buy software; FieldFlow Show HN ($5/mo flat, solo carpenter) confirms bottom-up demand; Housecall Pro launched trade-specific packages (HVAC, plumbing, electrical) validating trade-specific demand but execution still generic; HCP add-on costs at fever pitch — GPS $20/vehicle + proposals $40 + price book $149 = $209/mo in add-ons; competitor analysis: "Dispatch Done" concept — $59/mo all-in for 3 techs, real built-in GPS + route optimization, instant onboarding, no add-ons, no onboarding fee; Trends: AI voice agents (Avoca $1B) + AI dispatch (Probook $40M) = both raise confirms trades FSM market is 2026's hottest VC category; bootstrappable white space = 1-5 tech shops below $99/mo not served by any of them; Sources: projul.com/blog/servicetitan-pricing-analysis-2026, fieldcamp.ai/reviews/housecall-pro, fortune.com/2026/06/23/probook-40m-series-a, inc.com/ben-sherry/buildops-100m-arr, news.ycombinator.com/item?id=47294092 |
| 2026-09-11 | 93/105 | hn-indiehackers-2026-09-11 | ↑1: HN MicroGaps article (March 2026) explicitly names HVAC maintenance agreement tracking at $29-49/month as confirmed gap — 118K HVAC businesses using spreadsheets to track renewal dates; bdrco.com HVAC software guide confirms no standalone affordable tool; "one lapsed renewal per month pays for subscription many times over" = pitch confirmed; AgreementDesk concept validated at $49/mo up to 50 agreements; Sources: microgaps.com/blog/saas-niches-nobody-talking-about-2026, bdrco.com/blog/hvac-business-software-guide |
| 2026-10-10 | 93/105 | hn-indiehackers-2026-10-10, trends-2026-10-10 | Stable: DUAL-source — HN/IH: "HVAC Maintenance Agreement Tracker" confirmed in today's HN/IH scan; MicroGaps confirmation of 118K HVAC businesses on spreadsheets persists; Trends: Housecall Pro trade-specific AI packages (HVAC/Plumbing/Electrical) adding $96K MRR in July 2026 confirms vertical depth demand for HVAC — HCP verticalizing into big trades = opportunity for standalone maintenance agreement layer remains; agreement auto-renewal + missed-visit tracking + CPI price escalation (auto-adjusts annual contract price by CPI index) = core features unoccupied at $29-49/mo; AgreementDesk concept confirmed viable as standalone or as complement to any FSM; Sources: hn-indiehackers-2026-10-10, trends-2026-10-10 |
| 2026-10-13 | 93/105 | hn-indiehackers-2026-10-13, trends-2026-10-13 | Stable: DUAL-source — HN/IH: MicroGaps analysis reconfirmed — 118K HVAC businesses on spreadsheets to track maintenance agreement renewal dates; $29-49/mo gap explicitly confirmed by MicroGaps article (niche nobody's talking about); ServiceTitan $500+/mo remains only option with agreement management at scale; Trends: Roooster (launched July 2026) + Simpro Lightning + FieldCamp entering AI-first FSM but none targeting the maintenance agreement layer as standalone product; agreement auto-renewal + missed-visit tracking + CPI price escalation = AgreementDesk core features still unoccupied at $29-49/mo; standalone viability confirmed as wedge or complement to any FSM; Sources: hn-indiehackers-2026-10-13, trends-2026-10-13 |
| 2026-10-16 | 93/105 | hn-indiehackers-2026-10-16, trends-2026-10-16 | Stable: DUAL-source — HN/IH: MicroGaps HVAC maintenance agreement tracking signal reconfirmed — 118K HVAC businesses on spreadsheets persists; $29-49/mo gap confirmed; Trends: Housecall Pro trade-specific AI packages (HVAC/Plumbing/Electrical) verticalizing = opportunity for standalone agreement layer remains unoccupied; agreement auto-renewal + missed-visit tracking + CPI price escalation = AgreementDesk core features still unoccupied at $29-49/mo; standalone viability as wedge or FSM complement confirmed; Sources: hn-indiehackers-2026-10-16, trends-2026-10-16 |
| 2026-10-19 | 94/105 | reddit-2026-10-19, reddit-scanner-2026-10-19 | ↑1: DUAL-source — Reddit/Scanner: DIRECT SPECIFIC PAIN — 2-tech family HVAC shop, ~600 clients, abandoned HouseCall Pro ("keeps changing things constantly with no prevail to fix prior issues"), using Excel for preventive maintenance tracking: "Our biggest frustration is not being able to track preventive maintenance jobs"; features needed: who is due for annual checkup, who is overdue, auto-schedule when due, tech history per unit (serial numbers, filter sizes, notes); HCP named as failing on PM tracking while constantly breaking other things = clearest real-world PM tracking gap validation in months; PM-first design confirmed as correct differentiation angle from generic FSM; 2-tech family shop = primary ICP; Sources: reddit.com/r/hvacadvice/comments/1hhyk7z |
| 2026-10-31 | 94/105 | hn-indiehackers-2026-10-31, competitor-analysis-2026-10-31 | Stable: DUAL-source — HN/IH: Breezy HVAC $0 to $250K ARR in 9 months validated from startupheist.com + Silas Reinagel writeup; 'Field Manual Copilot' analysis projects $79K MRR at 1,000 shops × $79/mo = adjacent HVAC tool validates small shop spending capacity; 118K HVAC businesses on spreadsheets for maintenance renewals per MicroGaps (March 2026); 55% of HVAC services revenue from maintenance agreements = core revenue stream; standalone $29-49/mo tracker unoccupied — all incumbents require full platform adoption first; "maintenance plan manager for HVAC shops that can't afford ServiceTitan" positioning confirmed; 2-5 tech shops are primary ICP; Competitor: ServiceTitan per-tech fees + 12-36mo contracts reinforce why small shops can't access maintenance agreement management; flat standalone alternative confirmed unoccupied; Sources: hn-indiehackers-2026-10-31, competitor-analysis-2026-10-31, startupheist.com/the-field-manual-copilot-79k-mrr-underneath-servicetitan/, silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/
| 2026-10-21 | 94/105 | reddit-2026-10-21 |
| 2026-11-11 | 92/105 | hn-indiehackers-2026-11-11 | ↑Revalidated: SINGLE-source — HN/IH: Breezy HVAC BEST CASE STUDY: $0→$250K ARR in 9 months; "moat is the manual workflow nobody has bothered to model correctly"; maintenance plan state machine (payment + scheduling + enrollment + renewal); 2,300+ maintenance plans managed by month-end; spec took 1,000 customer conversations + 3 rewrites; "pretty CRMs" with generic dashboards = why incumbents lost; replicate Breezy playbook: find the painful manual state machine in adjacent trades; score bumped 94→92 recalibrated (IH/HN deep read of same source as prior confirmations) | Stable: SINGLE-source — Reddit: QUAD-VALIDATION DAY — r/hvacadvice: 2-tech family shop with ~600 clients still on Excel for PM tracking (most direct pain confirmation this cycle); r/ProHVACR: company asking for "all-in-one software" specifically to handle preventive maintenance scheduling; r/HVAC: 25-employee company stuck on Wintac (abandoned DOS-era legacy) with no modern replacement covering full workflow (CRM + work orders + invoicing + inventory + AR/AP); r/CRMSoftware: HVAC company seeking CRM + field service software with maintenance contract tracking; HCP failing on PM tracking confirmed again ("keeps changing things constantly"); ServiceTitan only PM-capable option at $500+/mo; standalone AgreementDesk at $49–79/mo = confirmed unoccupied for 2-10 tech HVAC shops; Sources: reddit.com/r/hvacadvice/comments/1hhyk7z, reddit.com/r/ProHVACR/comments/1k1n7ba, reddit.com/r/HVAC/comments/1g8dmv8, reddit.com/r/CRMSoftware/comments/1vh9rkf | |
| 2026-11-13 | 92/105 | hn-indiehackers-2026-11-13, trends-2026-11-13 | Stable: DUAL-source — HN/IH: WorkHero $5M seed (Navitas Capital, ex-ServiceTitan angel) confirms small HVAC back-office automation market; Field Manual Copilot projects $79K MRR at 1,000 shops × $79/mo = adjacent HVAC tool validates small shop spending capacity; Trends: 118K HVAC shops using spreadsheets for maintenance renewal dates reconfirmed; AgreementDesk at $29–49/mo still unoccupied; WorkHero hybrid human+AI model capital-intensive = pure-SaaS maintenance agreement layer remains unbuilt at accessible price points |
| 2026-11-14 | 93/105 | competitor-analysis-2026-11-14 | ↑1: SINGLE-source EQUIPMENT-FIRST ANGLE — Competitor: "recording that a customer has an agreement is easy; generating next season's visits...is the part that fails quietly. It fails a year after you buy" = best-ever articulation of maintenance agreement tracking gap; "if maintenance visits live in one place and refrigerant logs in another, somebody will reconcile them by hand at exactly the wrong moment" = confirms equipment-centric model; Housecall Pro maintenance agreements locked behind MAX ($299/mo) explicitly confirmed; Jobber missing contract management confirmed; FieldEdge 60-day implementation; HVAC-first equipment entity (each unit: install date + service history + refrigerant log EPA 608 + warranty + linked agreement) = still unoccupied at base tier of any FSM; flat pricing + no 60-day implementation = key differentiators; $299 LTD (up to 5 techs) confirmed; AppSumo: no HVAC-native tool in AppSumo catalog = category-first opportunity; Sources: comparehvacsoftware.com/hvac-maintenance-agreement-software/, contractorplus.app/blog/jobber-vs-housecall-pro, hvacsoftwarehub.com/hvac/crm/housecall-pro-review/, fieldtics.com/blog/best-hvac-software-small-business |
| 2026-11-21 | 93/105 | competitor-analysis-2026-11-21 | Stable: SINGLE-source — Competitor: usepact.io (free indie tool, launched Mar 2026) has validated demand — single-developer side project at $0-$29/mo with no integrations but real traction = confirms gap exists; PactTrack concept defined: per-shop pricing (not per-tech), QBO sync, SMS renewal reminders, multi-trade templates; Housecall Pro maintenance agreement tracking explicitly gated behind MAX ($299/mo); Jobber missing contract management; ServiceTitan $3,500/mo even after abandoning product (predatory contract); "between usepact.io (free but bare-bones) and ServiceTitan (enterprise)" gap documented; Sources: competitor-analysis-2026-11-21, ardncloudsolutions.com/compare/servicetitan-alternatives, microgaps.com/gaps/maintenance-agreement-renewal-tracker-for-trade-shops |
| 2026-11-23 | 93/105 | hn-indiehackers-2026-11-23 | Stable: SINGLE-source — HN/IH: Breezy $250K ARR in 9 months HVAC reconfirmed — "moat is the manual workflow nobody has bothered to model correctly"; maintenance plan state machine = exact playbook; PactTrack concept: per-shop pricing + QBO sync + SMS renewal reminders at $29-49/mo vs Housecall Pro MAX $299/mo; Sources: hn-indiehackers-2026-11-23 |
| 2026-11-25 | 95/105 | competitor-analysis-2026-11-25, reddit-2026-11-25 | ↑2: DUAL-source COMPETITOR DEEP DIVE — Competitor: Jobber workaround failures precisely documented: (a) two-job workaround leaks visit-count tracking, (b) no card-retry on failed charges, (c) no auto-renewal — all confirmed by Jobber vendor forums Sept 2026; AgreementDesk concept: $29/mo, set-up-in-afternoon, integrates alongside existing stack (no dispatch board replacement); card-on-file auto-renewal vs manual calls: community data 40–50% renewal manual vs 80–95% auto = ROI calculable in month 1; Reddit: ServiceTitan $1,000+/mo lock-out for small HVAC/electrical/plumbing confirmed multi-subreddit; direct quote "Paying over $1k a month just for software feels absolutely insane"; Sources: competitor-analysis-2026-11-25, reddit.com/r/smallbusiness/comments/1oj05gy/, fieldservicecompare.com/articles/servicetitan-review-2026/ |
| 2026-11-30 | 95/105 | hn-indiehackers-2026-11-30 | Stable: SINGLE-source — HN/IH: Breezy HVAC Maintenance $250K ARR reconfirmed = strongest competitor validation in portfolio; "moat is the manual workflow nobody has bothered to model correctly" continues to apply; maintenance plan state machine (payment + scheduling + enrollment + renewal) = core product spec confirmed; AgreementDesk at $29-49/mo vs Housecall Pro MAX $299/mo = confirmed unoccupied combination; card-on-file auto-renewal = highest ROI feature still unbuilt by all affordable competitors; Sources: hn-indiehackers-2026-11-30 |
| 2026-12-01 | 96/105 | hn-indiehackers-2026-12-01, reddit-2026-12-01 | ↑1: DUAL-source — HN/IH: Breezy $0→$250K ARR in 9 months full case study now public; "manual workflow nobody has bothered to codify" is the multi-axis maintenance plan state machine (payment, scheduling, enrollment, renewal); 2,300+ active maintenance plans by month-end; customers switched specifically for maintenance plan handling; spec took 1,000 customer conversations + 3 rebuilds = moat is the spec not the code; Breezy playbook applicable to plumbing, electrical, pest control (identical recurring service structures); Reddit: HVAC $8K MRR (89 companies × $89/mo) on r/microsaas = live PMF validation of market appetite; AgreementDesk at $29-49/mo unoccupied; Sources: silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/, reddit.com/r/microsaas/comments/1oejc24 |
