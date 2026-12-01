---
name: STR/Airbnb Bookkeeping Automation
description: Automated bookkeeping for Airbnb/VRBO hosts — platform fee separation, occupancy tax tracking by jurisdiction, multi-property P&L, channel reconciliation; competitor validated at $22K MRR
type: project
score: 85
tier: 1
verdict: BUILD
date: 2026-12-01
---

# STR/Airbnb Bookkeeping Automation — Score: 85/105

**Verdict**: BUILD
**Decision Status**: NEW
**LTD Price**: $79 (1–5 properties); $149 (6–20 properties)

## One-Line Pitch
The only bookkeeping tool built for Airbnb/VRBO hosts — auto-imports reservations, splits cleaning fees and platform fees, tracks occupancy tax by state, and generates Schedule E data at tax time. All the work CPAs charge $300/month to do manually.

## Problem
Airbnb/VRBO hosts have bookkeeping needs that generic tools don't handle:
- **Cleaning fee splits** — cleaning fees don't go to the host at the same rate as nightly revenue
- **Platform fee separation** — Airbnb takes 3% host fee on top of guest service fee; VRBO takes 8%; reconciling what actually arrived vs. what was booked is manual in QB/Xero
- **Occupancy tax tracking by jurisdiction** — tax rules vary dramatically by city/county/state; some collected by Airbnb, some the host must remit separately
- **Multi-property P&L** — hosts with 3+ properties can't easily see which property is actually profitable
- **Channel reconciliation** — hosts on Airbnb + VRBO + direct bookings can't reconcile all channels in one ledger

A competitor is confirmed at **$22K MRR** building exactly this, found via Facebook groups and Reddit STR communities.

## Market Evidence
- Millions of Airbnb hosts globally; 7M+ properties on Airbnb platform
- STR host communities on Reddit (r/airbnb 300K+, r/realestateinvesting 1.4M) and Facebook are extremely active
- CPAs charging $300/month to handle STR bookkeeping = clear willingness to pay
- Competitor at $22K MRR = market confirmed and sized at significant revenue ceiling
- Generic QB/Xero require manual workarounds (documented pain, multiple IH and Reddit posts)

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | Competitor at $22K MRR = market size confirmed; millions of STR hosts |
| Competitor Weakness | 4/5 | 2x | 8 | No dominant STR-specific tool; QB/Xero too generic; $22K competitor may have brand moat |
| LTD Viability | 4/5 | 2x | 8 | $79 LTD for 1-5 properties compelling vs $300/mo CPA fees |
| No Free Tier | 4/5 | 1x | 4 | STR hosts already paying CPAs; willingness to pay confirmed |
| Channel Access | 4/5 | 2x | 8 | Reddit STR communities, Airbnb host FB groups, BiggerPockets very active |
| Content Potential | 4/5 | 1x | 4 | "Airbnb bookkeeping", "STR accounting", "short term rental taxes" = high intent |
| AppSumo Fit | 4/5 | 2x | 8 | Real estate investor crowd is AppSumo-adjacent |
| Review Potential | 4/5 | 1x | 4 | Tax-time value = tangible, reviewable outcome |
| MRR Path | 4/5 | 3x | 12 | Per-property monthly subscription grows with host portfolio |
| Build Feasibility | 4/5 | 2x | 8 | Airbnb/VRBO API + bookkeeping layer = 6-8 weeks MVP |
| Boring Business Bonus | 3/5 | 2x | 6 | STR hosting = real estate adjacent, not VC-trendy but not deeply boring |

**Total: 85/105**

## Must-Have Filters
- [x] Problem is real (CPAs charging $300/mo, QB workarounds documented, competitor at $22K MRR)
- [x] Can build without deep domain expertise (API integrations + bookkeeping logic = standard SaaS)
- [x] Market not dominated by single unbeatable player (competitor at $22K MRR = not yet dominant)
- [x] Revenue potential > $10K MRR within 12 months (confirmed by competitor)

## Product Concept
1. **Connect Airbnb/VRBO API** — auto-import all reservations, payouts, fees by property
2. **Auto-categorize transactions** — platform fees, cleaning fees, nightly revenue, taxes collected by platform
3. **Multi-property P&L** — per-property revenue, expenses, net profit; portfolio-level roll-up
4. **Occupancy tax tracking** — which taxes did Airbnb collect on your behalf, which must you remit; by state/city/county
5. **Schedule E ready** — export annual summary for tax prep (or send directly to CPA)
6. **Channel reconciliation** — Airbnb + VRBO + direct booking in one ledger

**Pricing:**
- $19/month per property (or $14/mo annual)
- $79 LTD for 1–5 properties
- $149 LTD for 6–20 properties

## Key Differentiators
1. **Platform fee auto-separation** — no manual categorization needed
2. **Occupancy tax by jurisdiction** — knows which taxes Airbnb collected vs. host-remit-required
3. **Schedule E export** — exact format CPAs need
4. **Multi-channel** — works across Airbnb, VRBO, and direct booking tools

## Target Channels
- r/airbnb (300K+), r/realestateinvesting, r/financialindependence
- Facebook groups: "Airbnb Hosts Forum" (500K+), "STR Owners Network"
- BiggerPockets STR forum
- YouTube: STR-focused creators (Robuilt, Host Financial)
- AppSumo (real estate investor adjacent)

## Top 3 Risks
1. **Airbnb API access restrictions** — Airbnb's API is not fully open; may require workarounds or screen-scraping payout PDFs for some data
2. **$22K MRR competitor already has brand moat** — their community presence may be strong; need to differentiate on UI, pricing, or specific features
3. **Tax rule maintenance overhead** — occupancy tax rules change frequently by jurisdiction; requires ongoing compliance updates

## Key Source Links
- https://www.reddit.com/r/buildinpublic/comments/1oejjnd/i_niched_down_so_hard_people_said_id_never_scale/
- https://www.reddit.com/r/realestateinvesting/comments/1gpopdc/avail_price_increase/

## Signal History
| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-01 | 85/105 | reddit-2026-12-01 | First identified — competitor at $22K MRR confirmed via r/buildinpublic; millions of STR hosts; QB/Xero too generic; CPAs charging $300/mo; Airbnb/VRBO API automation opportunity; $79 LTD for 1-5 properties |
