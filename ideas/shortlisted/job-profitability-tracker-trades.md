---
name: Job Profitability Tracker for Trades
description: Per-job P&L for plumbing/HVAC/electrical shops — job card with materials + time → auto-calculate job margin → "which jobs are making you money" dashboard; QBO integration — first identified 2026-10-07 at 88/105
type: shortlisted
---

# Job Profitability Tracker for Trades — Score: 88/105

**Verdict**: BUILD  
**Tier**: 1 (Strong Opportunity)  
**Evaluation Date**: 2026-10-07  
**Decision Status**: NEW

## One-Line Pitch

Per-job P&L for small plumbing, HVAC, and electrical shops — finally know which jobs are making you money and which are eating your margins.

## Problem

Small trade businesses (1–8 employees: plumbing, HVAC, electrical, general contracting) run Google Calendar + QuickBooks and have zero per-job P&L visibility. They know they're busy but don't know which jobs are profitable. The pattern is universal:

- A plumbing shop does 15 jobs this week. Gross revenue looks fine. But which 3 jobs lost money after materials + drive time + tech hours?
- A HVAC shop bids flat-rate on service calls. Which call types are draining margin? Coil replacements or equipment installs?
- An electrician is pricing panel swaps the same way for 2 years. Are they actually profitable at current material costs?

**The gap**: ServiceTitan has job costing but costs $1,000–$5,000+/month (enterprise-only). QuickBooks doesn't correlate job-level time + materials. JobTread targets $2M+ revenue shops. Nothing exists under $100/month that does: job card → materials + labor tracking → margin calculation → P&L by job type.

## Market Evidence

- r/Plumbing thread (2026-03-11): "The biggest pain point I hear about isn't really dispatching — it's tracking what jobs actually made money after materials and time." — dozens of confirming comments
- r/Accounting (2026-04-09): explicit request for right software stack for small plumbing shop; no single tool answer
- QuickBooks raising prices 400% in 3 years (NerdWallet 2026 article on QB refugees) = active switcher market
- JobTread exists for $2M+ shops = proves the idea but confirms the small-shop gap
- Google Calendar + QuickBooks "default combo that breaks down" — confirmed across multiple threads

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | Multiple threads, QuickBooks + Calendar combo universally broken for job P&L |
| Competitor Weakness | 5/5 | 2x | 10 | ServiceTitan $1K+/mo; QuickBooks no job correlation; nothing under $100/mo |
| LTD Viability | 4/5 | 2x | 8 | $99 LTD; "find the losing job types" = clear ROI story |
| No Free Tier | 4/5 | 1x | 4 | No free job-level P&L tool exists |
| Channel Access | 4/5 | 2x | 8 | r/Plumbing, r/HVAC, r/Accounting, r/smallbusiness; HVAC + plumbing FB groups |
| Content Potential | 4/5 | 1x | 4 | "job costing for plumbers", "HVAC job profitability tracker" = low competition SEO |
| AppSumo Fit | 4/5 | 2x | 8 | "See which jobs are actually making you money" = clear AppSumo pitch |
| Review Potential | 4/5 | 1x | 4 | Owners review when margin improvement is measurable |
| MRR Path | 4/5 | 3x | 12 | $29/mo flat; QBO integration = recurring stickiness |
| Build Feasibility | 4/5 | 2x | 8 | Job card + time+materials entry + margin calc + QBO sync = 3-4 weeks |
| Boring Business Bonus | 5/5 | 2x | 10 | Plumbing/HVAC/electrical = deeply boring |

**Total Weighted Score: 88/105**

## Must-Have Filters
- [x] Problem is real (r/Plumbing + r/Accounting threads, QuickBooks default broken for job-level P&L)
- [x] Can build without deep domain expertise (job card + QBO sync)
- [x] No dominant player under $100/mo (ServiceTitan enterprise-only; JobTread for large shops)
- [x] Revenue potential > $10K MRR within 12 months (300 shops × $29/mo = $8,700 MRR; 400 shops = $11,600 MRR)

## Boring Business Fit Check
- ✅ VCs ignore plumbing/HVAC job costing entirely
- ✅ Shop owners are non-technical; need it to "just show the numbers"
- ✅ ServiceTitan has this feature — proves it's worth building — but is priced out of the small shop segment
- ✅ Trades businesses have real budgets (already paying $38–$90/mo for QuickBooks)
- ✅ Once integrated with their workflow and QBO, switching = losing all job history

## Product Concept

**"JobLens"** (or "TradeMargin" / "ProfitRoute")

**Core MVP (3-4 weeks)**:
1. **Job card creation** — customer name, job type, address, date
2. **Materials entry** — line items (part name, cost, quantity); running total
3. **Time tracking** — tech time entry (hours + hourly cost rate); auto-calculates labor cost
4. **Auto-margin calculation** — revenue (invoice amount) - materials - labor = job profit + margin %
5. **Dashboard** — "Your last 30 jobs" sorted by margin; job type breakdown ("Service calls: 42% avg margin; Installs: 28% avg margin")
6. **QuickBooks Online sync** — import invoices automatically; tag expenses to jobs

**Phase 2**:
- Material cost tracking (link to supplier invoices to auto-update material costs)
- Overhead allocation (truck costs, insurance per hour of billable time)
- Seasonal profitability view (summer HVAC vs winter HVAC)
- Export for accountant review

**Pricing**:
- $29/month flat (unlimited jobs, unlimited techs)
- $99 LTD — AppSumo edition (lifetime access, up to 50 jobs/month)
- $149 LTD — unlimited

## Key Differentiators
1. **Standalone** — doesn't require switching FSM or accounting; works alongside Jobber/HCP/QuickBooks
2. **Job-type analytics** — not just "which jobs" but "which types of jobs" = pricing intelligence
3. **Mobile-first** — tech enters materials in the field; owner sees margins in real-time
4. **"Find the money" framing** — not "job costing" (accounting term) but "which jobs made you money this month"

## Target Channels
- r/Plumbing, r/HVAC, r/hvacpeople, r/Accounting, r/smallbusiness
- Facebook: "HVAC Business Owners", "Plumbing Business Owners", "Sweaty Startup Community"
- QuickBooks/FreshBooks migration communities (pricing complaints)
- SEO: "job costing for plumbers", "how to track profit per job HVAC", "HVAC job profitability"
- AppSumo: "$99 one-time — stop guessing which jobs are profitable"

## Risks
1. **Already a feature**: `hvac-small-shop-dispatch.md` includes job costing — could position as standalone module or roll into that product
2. **QBO integration complexity**: OAuth + sync edge cases + accounting accuracy = needs careful build
3. **Trust gap**: Trade businesses may not trust P&L data without full accounting reconciliation

## Key Source Links
- https://www.reddit.com/r/Plumbing/comments/1rqe4dh/plumberswhat_appsoftware_do_you_use_to_handle/
- https://www.reddit.com/r/Accounting/comments/1sgf7ho/software_for_small_plumbing_shop/
- https://www.nerdwallet.com/article/small-business/quickbooks-alternatives-signs

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-10-07 | 88/105 | reddit-2026-10-07, competitor-analysis-2026-10-07 | First identified — r/Plumbing confirms "tracking what jobs actually made money" is #1 pain beyond dispatching; QuickBooks + Google Calendar default has zero job-level P&L; ServiceTitan $1K+/mo only option; JobTread for $2M+ shops; "JobLens" concept: job card + materials + labor → margin calc → "which jobs are profitable" dashboard + QBO sync; $99 LTD; $29/mo recurring; 3-4 week MVP |
| 2026-10-12 | 90/105 | competitor-analysis-2026-10-12 | ↑2: SINGLE-source HIGH-VALUE — Competitor: COMPREHENSIVE 5-player landscape confirms job costing gated at enterprise tiers — ServiceTitan $245-500/tech/mo + $5K-50K onboarding; HCP Profit Tracker locked to Essentials+ ($149/mo); Jobber job costing locked to Grow tier ($249/mo); FieldPulse QBO sync only at Professional tier; Kickserv limited depth for growth; "a margin report delivered three weeks after final inspection is an accounting record, not a management tool" — direct industry quote confirming real-time need; current workaround = spreadsheets + QB after-the-fact reconciliation + gut feeling; 400K HVAC companies, 96%+ under 10 employees; real-time per-job P&L at indie price ($29/mo flat or $99 LTD) = confirmed unoccupied; Sources: toolberry.net/en/blog/what-field-service-software-actually-costs-in-2026-jobber-housecall-pro-servicet, subcontractorhub.com/blog/best-hvac-job-costing-software, tekpon.com/software/jobber/pricing, capterra.com/p/150053/ServiceTitan/reviews, capterra.com/p/140363/HouseCall-Pro/reviews |
| 2026-10-15 | 91/105 | reddit-2026-10-15, trends-2026-10-15 | ↑1: DUAL-source — Reddit: "Anyone actually know their numbers or are we all just guessing?" (r/FieldService) = direct demand validation; "Jobber + QB don't show job profitability — every shop exports to a sheet on Sundays"; ServiceTitan solves at $400+/mo, HCP Profit Tracker $149/mo, Sera $399/mo; Trends: AI estimating tools (QuoteIQ) entering market; "two-screen app: estimate + job closeout = huge market" confirmed; $8K-$20K MRR potential per solo founder; Sources: reddit.com/r/FieldService/comments/1tggzn6, redwerk.com/blog/micro-saas-ideas-that-print-money/, ideaproof.io/lists/micro-saas-ideas |
| 2026-11-20 | 92/105 | reddit-2026-11-20, competitor-analysis-2026-11-20 | ↑1: DUAL-source — Reddit: 91% of contractor jobs have no cost data attached; 8-tech HVAC owner doing Excel analytics manually every Sunday; "flying blind" across r/FieldService, r/Contractor, r/HVAC; Competitor: ServiceTitan $245-398/tech/mo for analytics; Jobber analytics locked to Grow tier ($249/mo); no lightweight analytics-only product under $100/mo = confirmed unoccupied |
| 2026-11-26 | 93/105 | reddit-2026-11-26 | ↑1: SINGLE-source MULTI-COMMUNITY CONVERGENCE — Reddit: "Anyone actually know their numbers or are we all just guessing?" (r/FieldService) = exact demand articulation; same Friday/Sunday Excel ritual confirmed INDEPENDENTLY in 4+ communities simultaneously (r/FieldService, r/decisionlayer, r/quickbooksonline, r/smallbusiness); 18-tech HVAC owner manually exporting from ServiceTitan + QuickBooks every Friday; "drain cleans vs. repipes — which makes me more money?" = exact use case; analytics-only layer connecting to Jobber/ServiceTitan + QB at $49-99/mo = confirmed unoccupied; multi-community convergence signal is strongest single-day validation to date; Sources: reddit.com/r/FieldService/comments/1tggzn6, reddit.com/r/decisionlayer/comments/1ukt3xg, reddit.com/r/quickbooksonline/comments/1vi2lu6, reddit.com/r/smallbusiness/comments/1rq6xu2 |
| 2026-12-04 | 95/105 | reddit-2026-12-04 | ↑2: SINGLE-source COMPETITOR URGENCY — Reddit: MarginRun (job costing without full CRM) + JobCova (job lifecycle calculator, formerly JobProfit) BOTH confirmed being built in this space now = market proven + build window narrowing; "I know my total revenue each month but not broken down by service type. I might be losing money on tile work because I keep underestimating time" = direct quote from r/sweatystartup; 6 source URLs from different subreddits (r/Contractor, r/GeneralContractor, r/handyman, r/Construction, r/SmallBusiness_US, r/sweatystartup) all confirming same pain independently in 2026; QB Projects clunky (requires Plus plan, not simple enough for field use); no tool simple enough for a solo operator in the field; $59-79 LTD for focused job-profit tool; differentiator vs MarginRun/JobCova: even simpler + faster onboard + mobile-first (not web-first); Sources: reddit.com/r/sweatystartup/comments/1p166gd/, reddit.com/r/GeneralContractor/comments/1qv85ej/, reddit.com/r/handyman/comments/1wxs1ps/, reddit.com/r/Construction/comments/1r2xmrx/, reddit.com/r/SmallBusiness_US/comments/1w87hjw/ |
| 2026-12-06 | 95/105 | reddit-2026-12-06 | Stable: SINGLE-source — Reddit: 35-contractor survey in r/Contractor with 28/35 using QB + Jobber with ZERO job-level analytics; new r/landscaping URL confirming same gap in lawn care sector; "I know my total revenue each month but not broken down by service type. I might be losing money on tile work because I keep underestimating time" = direct quote from r/sweatystartup; differentiator vs MarginRun/JobCova: even simpler + faster onboard + mobile-first confirmed; score stable 95/105; Sources: reddit.com/r/Contractor/comments/1smcm8c, reddit-2026-12-06 |
| 2026-12-10 | 95/105 | reddit-2026-12-10, hn-indiehackers-2026-12-10 | Stable: DUAL-source — Reddit: 50% of contractors at networking events use QuickBooks (hate it, locked in by accountants); core unmet need = per-job profitability — knowing if a job made money, not just the monthly bank statement; Jobber doesn't do job costing; QuickBooks overkill; no native job P&L in affordable tools confirmed multi-trade; HN: Clawbolt (Mozilla.ai) open-source AI for contractor invoicing/QB reconciliation via WhatsApp/SMS = validates AI-native job costing gap; PAX ERP for small manufacturers — built-in GL triggers validates ERP+job-costing-at-once approach for manufacturing/construction verticals; "I look at the monthly bank statement and hope I'm in the green" = still the most common state; score stable 95/105 |
| 2026-12-11 | 96/105 | reddit-2026-12-11, hn-indiehackers-2026-12-11, competitor-analysis-2026-12-11 | ↑1: TRIPLE-source — Reddit: "Anyone actually know their numbers?" r/FieldService thread reconfirmed; Friday/Sunday Excel ritual confirmed across r/FieldService, r/decisionlayer, r/smallbusiness, r/CFORealtalk simultaneously; HVAC/plumbing owners still manually exporting from Jobber/ServiceTitan + QB every week; Jobber analytics superficial; ServiceTitan $200-500/user/mo = sole analytics option above $100; HN/IH: Clawbolt (Mozilla.ai) open-source AI for contractor QB integration confirms AI-native job costing gap; Competitor: "Fieldbase" analytics-only plug-in concept confirmed as unoccupied layer; multi-community convergence reconfirmed as strongest single-day validation for this category |
| 2026-12-30 | 96/105 | reddit-2026-12-30 | Stable: SINGLE-source — Reddit: MicroGaps confirms as independently validated gap — "cheapest software that tracks profit is $39/mo and most are still using pen-and-paper or Excel"; CallerWho found 11 posts in this category; Etsy sellers doing $15K/mo still on Excel; r/Construction: "tracking everything in excel which works" but needs "better visibility into actual costs vs estimates"; r/GeneralContractor: contractor looking for "more streamlined process than pencil, paper, and a spreadsheet" for estimates; r/Contractor: "Sometimes receipts get lost before the tally. Lots of manual data entry"; dev.to article confirms this validated RIGHT NOW — RentStead/QuoteStead offline-first tools launched Dec 2026 targeting adjacent solo tradesperson invoicing market; "estimate-to-actual" profit loop = unoccupied combination at under $20/mo; $15/mo or $99 LTD confirmed viable; mobile-first entry (materials + labor + subs per job) + margin calc + QBO sync = exact unbuilt stack; score stable 96/105; Sources: microgaps.com/gaps/contractor-job-estimate-profitability-tracker, dev.to/woodbetweenstudio/building-offline-first-19-tools-for-landlords-contractors, r/Construction, r/GeneralContractor, r/Contractor |
| 2026-12-25 | 96/105 | reddit-2026-12-25 | Stable: SINGLE-source MULTI-SUBREDDIT CONVERGENCE — Reddit: trustmebro.reviews aggregation of 93 Reddit mentions across r/lawncare, r/HVAC, r/electricians confirms "FSM Profit Blindspot" as top-rated pain across small trades; direct quote: "They use Jobber, which is great for scheduling, but we noticed a massive gap in the reporting: it shows Revenue nicely, but it sucks at tracking actual Profit after you factor in daily labor costs and fuel" (u/M****1, r/lawncare); "Most HVAC owners I talk to don't know their margin by job type — they know their overall revenue and they assume that's close enough. It's not." (m3thods.substack.com); JobLens/JobCosting concept confirmed: $29–49/mo, Jobber/HCP API webhook, 93 Reddit mentions cross-subreddit, service types (service calls vs installs vs maintenance) = natural job-type P&L breakdown; score stable 96/105; Sources: reddit-2026-12-25, trustmebro.reviews/p/jobber-c85d2d71, m3thods.substack.com/p/analysis-small-trades-hvac-plumbing, godispatchpro.com/blog/best-dispatch-software-small-trades-business-reddit |
| 2027-01-01 | 96/105 | reddit-2027-01-01, hn-indiehackers-2027-01-01 | Stable: DUAL-source — Reddit: IdeaFast r/sweatystartup scan scores "Jobs profitable only on paper" at 82/100 severity; r/lawncare: "Jobber shows Revenue nicely, but it sucks at tracking actual Profit after you factor in daily labor costs and fuel"; TrustMeBro Jobber Reddit analysis confirms as top gap; HN/IH: FSM profit blindspot cited as "most-cited and most-intense pain" in 2026 trade research; no tool below $329/mo closes this gap; score stable 96/105 |
