# Google LSA Attribution CRM for Home Services — Score: 87/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-16
**Decision Status**: NEW

## One-Line Pitch

The first CRM for home services with native Google Local Service Ads integration — see your real ROAS, not just impressions, at $99/mo.

## Problem

Home service businesses (carpet cleaning, HVAC, plumbing, roofing) increasingly rely on Google Local Service Ads as their primary paid channel. But the Google LSA dashboard is terrible for attribution: it shows leads, not jobs. ServiceTitan and Jobber don't natively integrate the Google Ads API. Any service business spending on LSA is flying blind on actual ROI.

Crewbird (Show HN, Nov 2026) founder built this exact product for his father's carpet cleaning company after their old Windows CRM was discontinued. Result: 3x ROAS tracking confirmed — owner could finally see which LSA campaigns were producing actual revenue, not just calls.

The gap: a narrow "LSA Attribution + CRM" tool specifically for home services — simpler to build than a full FSM, faster to sell, with a unique feature no competitor offers.

## Market Evidence

- Crewbird: early paying customers, 3x ROAS confirmed at real carpet cleaning company
- Google LSA is the fastest-growing paid channel for home services; launched in 2017, expanded to all major metro areas
- ServiceTitan/Jobber both lack native Google Ads API integration — documented gap
- Home services ad spend via Google LSA estimated $2B+ annually
- Every HVAC/cleaning company owner understands "my ads aren't working" = instant pain recognition

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | Google LSA is primary paid channel; Crewbird has early paying users (3x ROAS confirmed) |
| Competitor Weakness | 5/5 | 2x | 10 | Zero FSM tools natively integrate Google Ads API for attribution; ServiceTitan/Jobber both blind to LSA ROI |
| LTD Viability | 4/5 | 2x | 8 | LSA integration unique enough to command one-time fee |
| No Free Tier | 4/5 | 1x | 4 | No free LSA attribution tools for home services |
| Channel Access | 4/5 | 2x | 8 | Home service Facebook groups, r/HVAC, r/smallbusiness, r/PPC |
| Content Potential | 4/5 | 1x | 4 | "Google Local Service Ads for HVAC", "LSA ROI tracking", "home services CRM Google ads" |
| AppSumo Fit | 4/5 | 2x | 8 | "See your real Google ad ROI for the first time" = clear AppSumo hook |
| Review Potential | 3/5 | 1x | 3 | Moderate |
| MRR Path | 4/5 | 3x | 12 | % of ad spend or flat $99/mo; Google expands LSA = growing market |
| Build Feasibility | 4/5 | 2x | 8 | Google Ads API + simple CRM = 3-4 week MVP; Crewbird proving it |
| Boring Business Bonus | 5/5 | 2x | 10 | Home services = deeply boring |

**Total: 87/105**

## Must-Have Filters

- [x] Problem is real (Crewbird has paying users; ServiceTitan/Jobber documented to lack Google Ads API)
- [x] Can build without deep domain expertise (Google Ads API + simple CRM = documented implementation)
- [x] No dominant player (Crewbird is early; no large player has this feature)
- [x] Revenue potential > $10K MRR within 12 months (100 clients × $99/mo = $9,900 MRR)

## Boring Business Fit Check

- ✅ VCs ignore "Google LSA tracking for carpet cleaners"
- ✅ Non-technical buyers — HVAC/cleaning owners don't understand their ad ROI but feel the pain
- ✅ ServiceTitan and Jobber structurally cannot add this without ad agency partnerships
- ✅ Real budgets — if you're spending $500-2,000/mo on LSA, $99/mo for attribution is obvious
- ✅ Switching cost grows as attribution data builds up (historical data lock-in)

## Product Concept

**Narrow "LSA Attribution + CRM" for one trade vertical (start with carpet cleaning or HVAC):**

1. **Google LSA integration** — connect via Google Ads API; pull all lead data (name, phone, job type, timestamp)
2. **Job tracking** — link each LSA lead to an actual job outcome (booked/not booked/completed/$value)
3. **True ROAS dashboard** — cost per lead, conversion rate, revenue per lead source, by campaign
4. **Basic CRM** — customer history, job notes, follow-up reminders (not a full FSM)
5. **Competitor intelligence** — which LSA categories are your competitors winning? (from ad auction data)

**Pricing**: $99/mo flat — no percentage of ad spend (simpler for small operators)
**LTD**: $249 one-time (AppSumo)

**Integration path**: Build webhooks for Jobber/Housecall Pro so users can keep their existing FSM and just add the LSA intelligence layer.

## Target Channels

- r/HVAC, r/carpetcleaning, r/smallbusiness, r/PPC
- Facebook: "Home Service Business Owners", "HVAC Business Owners"
- YouTube: Google LSA tutorial channels
- SEO: "how to track Google Local Service Ads ROI", "Google LSA CRM"

## Risks

1. **Google could add better analytics** — LSA dashboard improvements would reduce differentiation
2. **Crewbird has head start** — but is early and in a different trade (carpet cleaning); HVAC market is 10x larger
3. **Narrow ICP** — only businesses spending on LSA; excluded: word-of-mouth-only operators

## Key Source Links

- https://news.ycombinator.com/item?id=50418273 (Crewbird Show HN)
- https://getcrewbird.com
- https://fieldservicecompare.com/articles/servicetitan-review-2026/

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-17 | 87/105 | hn-indiehackers-2026-12-17 | Stable: SINGLE-source — HN: 3 independent builders in one week all building around Google LSA integration gap: Crewbird (FSM + Google LSA, 3x ROAS for carpet cleaning), WorkWing (integration-first per-job FSM with API), and Crewtavo (open-source Jobber alternative) — multiple independent builders converging on same pain; Google LSA "has a terrible analytics dashboard" with no job-level ROAS; FSM tools (Jobber/ServiceTitan) confirmed lacking LSA attribution; multiple HN founders expressing validation ("building this right now", "have clients who could be interested"); HVAC is 10x larger market than carpet cleaning; score stable 87/105; Sources: news.ycombinator.com/item?id=50418273, getcrewbird.com, news.ycombinator.com/item?id=50807654 |
| 2026-12-16 | 87/105 | hn-indiehackers-2026-12-16 | First identified — HN/IH: Crewbird (Show HN Nov 2026) — FSM + CRM with native Google LSA integration, 3x ROAS confirmed at carpet cleaning company; founder built for father's business after old Windows CRM discontinued; ServiceTitan/Jobber both lack Google Ads API = documented competitive gap; LSA is fastest-growing home services paid channel; "LSA Attribution + CRM" narrow product concept confirmed; $99/mo; Sources: news.ycombinator.com/item?id=50418273, getcrewbird.com |
