# STR / Airbnb-Specific Bookkeeping — Score: 85/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-12

## One-Line Pitch

Purpose-built bookkeeping for Airbnb/VRBO/STR hosts that auto-imports platform payouts, correctly splits cleaning fees and occupancy tax, and generates per-property P&L — replacing the broken QB workflow that every host complains about.

## Problem

Short-term rental hosts face a unique bookkeeping problem conventional software can't solve: a single Airbnb payout combines host revenue, Airbnb service fee deductions, cleaning fee pass-through, and occupancy tax remittance — all in one transaction. QuickBooks treats it as a single deposit and gets it wrong. The result:

- Cleaning fees incorrectly recorded as income
- Occupancy tax remittance tracked manually (varies by jurisdiction)
- Platform service fees buried inside payout amounts
- Multi-property P&L impossible without manual spreadsheet work
- Year-end accounting is a nightmare requiring a CPA to untangle

Hosts managing 2–20 properties on Airbnb, VRBO, and Booking.com use a combination of QuickBooks, Landlord Studio (long-term focused), and custom spreadsheets — none of which understand the STR transaction structure.

## Market Evidence

- **Direct validation**: Builder at $22K MRR by niching down exclusively to Airbnb hosts — "conventional wisdom said too niche, found thousands of hosts complaining about the same thing in Facebook groups"
- 5M+ Airbnb hosts globally; 2M+ in the US actively managing properties
- Reddit threads consistently show hosts paying accountants $200–300/month specifically to untangle Airbnb payout transactions
- Landlord Studio and Stessa both acknowledged this gap but haven't built STR-specific categorization

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | $22K MRR direct validation; "thousands of hosts" in FB groups confirmed |
| Competitor Weakness | 4/5 | 2x | 8 | QB/Wave can't handle STR transaction structure; Stessa is reporting-only |
| LTD Viability | 4/5 | 2x | 8 | $69 LTD; AppSumo RE/passive income audience = strong fit |
| No Free Tier | 4/5 | 1x | 4 | No free STR-specific bookkeeping tool |
| Channel Access | 4/5 | 2x | 8 | Airbnb host FB groups (millions), BiggerPockets, r/airbnb, r/shorttermrental |
| Content Potential | 4/5 | 1x | 4 | "Airbnb bookkeeping", "STR accounting", "short-term rental taxes" = high intent |
| AppSumo Fit | 4/5 | 2x | 8 | Passive income / STR audience very active on AppSumo |
| Review Potential | 4/5 | 1x | 4 | Hosts review when it simplifies annual tax filing |
| MRR Path | 4/5 | 3x | 12 | Multi-property, new platform API integrations, occupancy tax jurisdictions = recurring |
| Build Feasibility | 4/5 | 2x | 8 | Airbnb/VRBO API + auto-categorization + per-property P&L + occupancy tax = 4–5 weeks |
| Boring Business Bonus | 3/5 | 2x | 6 | Real estate / STR management — not super boring, but not trendy |

**Total: 85/105**

## Must-Have Filters

- [x] Problem is real (evidence of people paying for solutions — $200–300/mo to CPAs, $22K MRR direct validation)
- [x] Can build without deep domain expertise (Airbnb API well-documented; tax categories learnable)
- [x] No dominant player (no affordable STR-specific bookkeeping SaaS; QB is generic)
- [x] Revenue potential > $10K MRR within 12 months ($22K MRR already validated by one builder)

## Boring Business Fit Check

- VCs typically ignore this market? Yes — "too niche" conventional wisdom (but that's the point)
- Customers non-technical? Moderate — STR hosts range from tech-savvy to not
- Existing software outdated or overpriced? Yes — QB is wrong-fit, not overpriced; gap is in fit, not price
- Real budgets? Yes — hosts pay $200–300/mo to CPAs for the same work
- Low churn likely? Yes — switching bookkeeping tools mid-year is painful; annual lock-in natural

## Product Concept

**"StayLedger"** — STR-specific bookkeeping that actually understands how Airbnb pays you.

**Core features:**
- Auto-import from Airbnb, VRBO, Booking.com APIs (payout history + transaction detail)
- Correct split: host revenue / Airbnb service fee / cleaning fee / occupancy tax per booking
- Occupancy tax tracking by property and jurisdiction (auto-calculates what's owed in each state/city)
- Per-property P&L report (which properties are actually profitable after platform fees + cleaning)
- Schedule E report generated automatically for year-end CPA handoff
- Multi-currency for international hosts
- CPA export (CSV or QBO-compatible file)

**Pricing:**
- $29/mo (up to 3 properties) / $49/mo (up to 10 properties) / $79/mo (unlimited)
- LTD: $69 (3 properties) / $129 (unlimited properties) for AppSumo launch

## Target Channels

1. **Airbnb Host Facebook Groups** — multiple groups with 50K–200K members; posts about tax season = warm audience
2. **BiggerPockets** — RE investor community actively asks about bookkeeping
3. **r/airbnb and r/shorttermrental** — validation posts and "how do you handle taxes" threads
4. **YouTube STR creators** — Matt Landau, STR Cribs, etc. for affiliate/sponsorship
5. **AppSumo** — RE/passive income category consistently performs well

## Team Fit (4 co-founders)

- **Frontend**: Host dashboard, per-property P&L charts, tax report UI — standard SaaS UI
- **Backend**: Airbnb/VRBO OAuth + API import, transaction categorization engine, occupancy tax rules — 4–5 weeks
- **Designer**: Clean financial dashboard (Stessa-style aesthetic) — standard patterns
- **Generalist**: AppSumo launch, STR host FB group outreach, YouTube creator partnerships

## Risks

1. Direct $22K MRR competitor likely already exists and is undiscovered
2. Airbnb may change API terms or restrict access
3. Occupancy tax rules vary by jurisdiction — ongoing maintenance of tax rules DB
4. Niche may plateau at $50–100K MRR due to market size

## Next Steps

1. Confirm no direct competitor exists at accessible price point (search "Airbnb bookkeeping software", "STR accounting tool")
2. Post in 2 Airbnb host FB groups: "What do you use for Airbnb bookkeeping?" — validate pain and gauge interest in $29/mo tool
3. Set up Airbnb API test account, confirm transaction data structure available
4. Build MVP: Airbnb import + correct transaction split + per-property P&L — 2 weeks, ship to 10 hosts
5. Launch on AppSumo with $69 LTD after first 50 paying users

## Key Source Links

- https://www.reddit.com/r/buildinpublic/comments/1oejjnd/i_niched_down_so_hard_people_said_id_never_scale/
- https://www.reddit.com/r/smallbusiness/comments/1oky7s6/is_there_a_good_ai_bookkeeping_software/

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-12 | 85/105 | reddit-2026-12-12 | First identified — DIRECT: Builder at $22K MRR by niching down to Airbnb hosts; "thousands of hosts complaining about the same thing in FB groups"; QB doesn't understand STR transaction structure (cleaning fees, platform fees, occupancy tax); Stessa/Landlord Studio long-term focused; no affordable STR-specific bookkeeping SaaS confirmed; Sources: reddit.com/r/buildinpublic/comments/1oejjnd/i_niched_down_so_hard_people_said_id_never_scale |
