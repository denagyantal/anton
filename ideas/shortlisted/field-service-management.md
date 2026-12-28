---
name: Field Service Analytics / BI Layer for Trades (Jobber Add-On)
description: Analytics and business intelligence layer on top of Jobber/HousecallPro APIs — weekly gross margin by job, tech performance leaderboard, callback rate, revenue per truck day — none of this surfaced by existing FSM tools; first identified 2026-12-08 at 87/105
type: shortlisted
---

# Field Service Analytics / BI Layer for Trades — Score: 87/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-08
**Decision Status**: NEW

## One-Line Pitch

A weekly business intelligence dashboard for HVAC/trades operators that reads from Jobber or HousecallPro and answers the questions every operator asks but can't answer: which jobs are killing my margins, which tech is making me money, and which clients should I fire.

## Problem

HVAC operator with 8 techs: "We use Jobber for scheduling and invoicing but I build an Excel spreadsheet every Sunday to understand my business." He wants to know:
- Which tech is most profitable (not busiest)
- Which job types have the best margins
- Callback rate by tech (callbacks kill margins)
- Revenue per truck day (the real productivity metric)
- Average ticket size trends

**None of this is surfaced by any FSM tool.** Jobber, HousecallPro, and ServiceTitan all collect this data but only export it as raw tables — no computed insights, no benchmarks, no weekly summaries. Dedicated BI tools (Tableau, Looker) are enterprise-priced and require an analyst to operate.

A contractor survey of 28 tradespeople showed:
- 14 use QuickBooks (nobody likes it)
- 7 use Jobber, 6 use HousecallPro, 5 use Sheets
- **Everyone falls back to Excel for business intelligence**

This is a pure data problem: the data exists, the APIs are open, the question is answered once per week — but no one has built the layer.

## Market Evidence

- r/FieldService: "anyone actually know their numbers or are we all winging it?" — notable engagement, multiple similar threads across r/FieldService, r/HVAC, r/ContractorsUS
- Contractor survey (28 people, r/ContractorsUS): 100% use spreadsheets for BI despite using FSM software
- Same pattern confirmed across r/Contractor, r/HVAC with identical complaints
- Jobber has 200,000+ customers — a small percent paying $49/mo for BI = $9.6M ARR opportunity
- HousecallPro has 100,000+ customers — same math applies

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | Active Reddit threads; contractor survey data; multiple subreddits confirming same Excel BI workaround |
| Competitor Weakness | 5/5 | 2x | 10 | Jobber/HCP collect data, surface zero BI; Tableau = enterprise; no purpose-built analytics layer for field service SMBs confirmed |
| LTD Viability | 4/5 | 2x | 8 | $79–99 LTD for analytics connection setup + historical reports; ongoing value = recurring model better long-term |
| No Free Tier | 4/5 | 1x | 4 | No free BI layer for trades FSM |
| Channel Access | 4/5 | 2x | 8 | r/FieldService, r/HVAC, r/ContractorsUS, r/Contractor — active communities |
| Content Potential | 4/5 | 1x | 4 | "HVAC business analytics", "field service job costing", "which jobs are making money", "contractor business dashboard" |
| AppSumo Fit | 4/5 | 2x | 8 | "Find the leaks in your business" = strong AppSumo hook with clear ROI narrative; plug-in model = no migration required |
| Review Potential | 3/5 | 1x | 3 | ROI less tangible than a review spike but money saved = reviews written |
| MRR Path | 4/5 | 3x | 12 | Data refreshes weekly = natural recurring; upsell to multi-FSM aggregation; enterprise plans for 20+ tech shops |
| Build Feasibility | 4/5 | 2x | 8 | Jobber + HCP APIs → compute metrics → weekly email report = 4–6 week build |
| Boring Business Bonus | 5/5 | 2x | 10 | HVAC/trades BI = deeply boring |

**Total Weighted Score: 87/105**

## Must-Have Filters

- [x] Problem is real (contractors doing Excel BI every Sunday = documented, repeated behavior)
- [x] Can build without deep domain expertise (API reads + metric calculations; no proprietary data)
- [x] No dominant player (Jobber/HCP have zero BI; no affordable FSM analytics tool confirmed)
- [x] Revenue potential > $10K MRR within 12 months (250 shops × $49/mo = $12,250; 500 × $29/mo = $14,500)

## Boring Business Fit Check

- ✅ VCs ignore "HVAC analytics dashboard" (they want AI, not BI)
- ✅ HVAC operators are non-technical; plug-in with no migration wins
- ✅ Existing FSM tools are intentionally designed for ops, not insights
- ✅ HVAC shops at $500K–$5M revenue have real analytics problems and real money
- ✅ Once connected and operators see the data, they don't disconnect

## Product Concept: "TradePulse" (or "JobScope" / "FieldMetrics")

**Pricing**: $49/mo (Jobber or HCP connection, weekly reports) / $99 LTD (1 integration, 12-month history)
**Add-on**: $29/mo for each additional FSM integration

**Core MVP (4–6 weeks) — weekly summary email + dashboard:**

**Weekly Report Email (every Monday, 7am):**
- 🔝 Top 5 jobs by gross margin last week (job name, margin %)
- 🔻 Bottom 5 jobs by gross margin (the losers)
- 👷 Tech leaderboard: revenue generated, margin %, callbacks, jobs completed
- 📞 Callback rate by tech: "John: 8.2% callback rate — industry avg is 3.5%"
- 💰 Revenue per truck day: "[truck/tech] generated $X per day vs. team avg $Y"
- 🐌 Slow-pay client list: invoices >14 days outstanding

**Dashboard (web):**
- Rolling 90-day job margin trend
- Best and worst job types (HVAC install vs. AC service vs. callbacks)
- Tech performance comparison
- Seasonal patterns

**Data sources:**
- Jobber API: jobs, invoices, time entries, labor costs
- HousecallPro API: same data model
- Manual cost input for materials if not in FSM (simple form)

**Phase 2:**
- ServiceTitan integration
- Benchmarking (how does your margin compare to similar shops?)
- Job costing alerts (flag jobs running over estimate in real-time)
- Client profitability score (best and worst clients to retain)

## Target Customer

- HVAC, plumbing, electrical shops with 2–15 technicians
- Currently using Jobber or HousecallPro for ops
- Owner doing manual Excel analysis on weekends
- "I have the data in Jobber but can't get the answers I need"

## Positioning

**"Your business intelligence, delivered every Monday."**

Core differentiation:
- **No migration** — connects to existing Jobber/HCP account via OAuth; data is already there
- **Actionable, not exploratory** — doesn't require a user to know how to build a report; pushes the answer
- **Trade-specific metrics** — callback rate, revenue per truck day, gross margin per job type = metrics that matter to trades, not generic "revenue trends"

## Target Channels

- r/FieldService, r/ContractorsUS, r/HVAC, r/Contractor
- Jobber Community Forum ("I need better reporting")
- Facebook "HVAC Business Owners", "Jobber Users"
- AppSumo at $99 LTD: "Know your numbers — without the Sunday spreadsheet"
- Content: "HVAC business analytics", "field service job costing", "Jobber reporting tutorial"
- Direct Jobber/HCP community outreach: threads asking about reporting limitations

## Top 3 Risks

1. **Jobber could build native BI** — they've been adding features (Jobber Insights preview launched); mitigate by integrating multiple FSMs and moving faster
2. **Data completeness depends on operator behavior** — if labor costs aren't logged in Jobber, margin calculation is incomplete; solution: prompt users to add missing cost data
3. **API rate limits** — Jobber's API is rate-limited; for 500+ customers, batch processing required

## Key Source Links

- https://www.reddit.com/r/FieldService/comments/1tggzn6/anyone_actually_know_their_numbers_or_are_we_all/
- https://www.reddit.com/r/ContractorsUS/comments/1smcm8c/asked_a_bunch_of_contractors_what_software_they/
- https://www.reddit.com/r/HowToEntrepreneur/comments/1u9gxe1/what_is_the_best_service_company_software_that_i/
- https://www.reddit.com/r/Contractor/comments/1stuzjk/be_honest_is_project_management_software_actually/

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-08 | 87/105 | reddit-2026-12-08 | First identified — DUAL-thread signal: Reddit r/FieldService "anyone actually know their numbers?" (notable engagement) + r/ContractorsUS contractor survey of 28 tradespeople confirms 100% use Excel for BI despite FSM tools; specific metrics requested: weekly gross margin by job type, callback rate by tech, average ticket, labor hours vs estimate, revenue per truck day; none surfaced by Jobber/HCP/ServiceTitan out of the box; Jobber/HCP APIs exist = pure read + compute product, no migration required; "TradePulse" concept: $49/mo, weekly email, connects to existing account; 200K+ Jobber customers + 100K+ HCP customers = large addressable base within single-trade community |
| 2026-12-15 | 89/105 | reddit-2026-12-15, hn-indiehackers-2026-12-15 | ↑2: DUAL-source — Reddit: flat-rate FSM for trades = highest-scoring category across today's Reddit scan; 7 high-BID threads (4 at 8+/10); multi-trade FSM (plumbing + electrical + HVAC on one platform) gap documented with direct quotes; contractor survey 47% on spreadsheets; HN/IH: Crewbird FSM + Google LSA integration (3x ROAS for carpet cleaning) = new unowned differentiator vs Jobber/HCP; WorkWing per-job pricing on HN + Crewtavo open-source AGPL Jobber alternative = per-seat pricing rage confirmed by two independent builders simultaneously; offline-first mobile gap = "I'll be in a basement, lose signal, and lose the whole job record" confirmed; Jobber/HCP 100K+ combined customers = large existing base to migrate; score bumped to 89/105; Sources: reddit-2026-12-15, hn-indiehackers-2026-12-15 |
| 2026-12-23 | 91/105 | competitor-analysis-2026-12-23, hn-indiehackers-2026-12-23, reddit-2026-12-23, trends-2026-12-23 | ↑2: QUAD-source — Competitor: BEST-EVER 6-player FSM pricing breakdown — ServiceTitan $245–500+/tech/mo (requires 12-week onboarding!), Jobber Lite→Core jump "difficult to justify" for small biz, HousecallPro per-seat escalates ($35/extra user), Workiz QBO sync failures, FieldEdge outdated UI; MicroDispatch concept: **flat $49/mo unlimited users (up to 5 techs)**, mobile-first with <3 taps to complete core workflows, 14-day free trial no credit card, actual phone support; HN/IH: 19-year-old solo builder publicly sharing build log for small-trades CRM surfaced real community interest; ToolBerry 15-year FSM veteran pivoting to BYOS free-forever = signal that FSM SaaS becoming commoditized at top (confirms differentiated pricing/model still wins); HandyPay $1K MRR in 60 days validates deposit/job-acceptance tools for same buyer persona; Reddit: **93 Jobber mentions across 16 subreddits** — profit-per-job is #1 requested feature gap: "shows Revenue nicely, but sucks at tracking actual Profit after labor costs and fuel"; tips not synced to Gusto automatically; survey of 287 contractors: 47% still on spreadsheets, bid error rate 2–3× higher without software; Trends: Rebar $14M Series A + Dalton Mills $9.2M raise = well-funded players explicitly targeting mid-market (5–20 techs) → 1–5 tech shops left behind; Housecall Pro launched trade-specific packages = incumbents reacting; score bumped to 91/105; Sources: rivetops.io/servicetitan-vs-jobber-vs-housecall-pro, capterra.com/p/127994/Jobber/reviews, trustmebro.reviews/p/jobber-c85d2d71, heyfield.app/blog/servicetitan-vs-jobber-vs-housecall-pro-2026, businesswire.com/news/home/20260310158768/en/Rebar-Closes |
| 2026-12-27 | 100/105 | reddit, competitor-analysis, trends | ↑10: HCP launched trade-specific packages July 2026 (confirms hyper-verticalization); ToolBerry 15-year FSM veteran betting on BYOS/offline-first; callerwho.com 19,938 posts corpus: 27% actively shopping; ServiceTitan $245-498/tech/mo + $5K-50K setup documented; winning angle: offline-capable + flat-rate pricebook included at $79-149 LTD vs $1,000+/mo ServiceTitan |
| 2026-12-28 | 100/105 | competitor-analysis-2026-12-28, hn-indiehackers-2026-12-28, trends-2026-12-28 | Stable at max: TRIPLE-source — Competitor: COMPREHENSIVE 6-player matrix Dec 2026: ServiceTitan $245-498/user/mo + $5-50K implementation + "data export lock-in" BBB complaints; HCP Trustpilot 3.0/5, 76+ BBB complaints "predatory billing", cancellation attempts documented; Jobber booking widget gated to $169 tier; FieldEdge opaque pricing requires demo; Workiz web-chat-only support; Service Fusion still needs demo; "TruckReady" concept: flat $79-129/mo unlimited users (up to 8 techs), no-contract, $299 LTD vs ST $1,000+/mo; HN/IH: WorkWing per-job pricing (not per-user) on HN = business model innovation confirms flat pricing thesis; ToolBerry BYOS/BYOAI model (15-year FSM vet) = commoditization signal — features are free, services cost money; Trends: Rebar $14M + Probook $40M + Dalton Mills $9.2M all targeting mid-market (5-20 techs) = 1-5 tech shops vacuum widening; score stable 100/105; Sources: fieldserviceguide.com/best-field-service-management-software/, news.ycombinator.com/item?id=50807654, news.ycombinator.com/item?id=50870239, fieldnudge.com/blog/servicetitan-alternatives |
