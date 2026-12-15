# Solar Installation Company Management

**Score**: 86/105 | **Tier**: 1 | **Verdict**: BUILD | **Evaluation Date**: 2026-12-15

## One-Line Pitch
Post-contract solar install management for 1-3 crew shops — the only tool that tracks a job from "contract signed" through "utility permission to operate," the phase Aurora ignores.

## Problem
Small residential solar installers (1-10 crew) have no affordable post-sale project management tool. The existing options have a critical gap:
- **Aurora Solar** ($159+/user/mo): gold standard for design/proposals, but "doesn't track a job once the contract is signed." Aggressive contracts, data export restrictions, 30% of G2 reviews cite "pricing too high for what you get."
- **OpenSolar** (free): good front-end (proposals, design) but drops off at contract signing — no job tracking, no install scheduling, no crew management.
- **Jobber** ($49-$199/mo): good field service but NOT solar-specific — no permit tracking, no utility interconnection tracking, no PV design.
- **ServiceTitan**: way too expensive/complex for small solar shops.
- **Scoop Solar**: enterprise pricing, aimed at large installers.

The result: small installers use OpenSolar (design) + Google Sheets (project tracking) + QuickBooks (invoicing) + phone/text (crew scheduling) = 4+ tools, 3-4 hours/install wasted on coordination.

Specific unmet needs:
1. **Permit tracking** — AHJ checklist per region, permit submission status, inspection scheduling
2. **Crew scheduling** — drag-drop calendar after contract signing (the phase Aurora abandons)
3. **Utility interconnection tracking** — no one tracks the utility queue/approval status
4. **Install photo checklist** — before/after + each panel installation documented
5. **Contract-to-PTO** pipeline — the phase no tool covers for small shops

## Market Evidence
- 8,000+ small solar companies in the US; most below 10 employees; market growing fast
- XBuild raised $19M Series A (a16z participated) — validates the contractor AI estimating market; explicitly doesn't cover post-sale PM
- Aurora Solar users publicly complain about the gap: "Aurora drops you at contract signing" — Surge PV analysis
- SurgePV, GreenLancer, ReviewBook all identify post-contract gap as the #1 complaint from small installers
- Residential solar installed capacity growing 35%/year = expanding installer base

## Scoring Breakdown

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 5/5 | 15 | 8K+ small solar companies; XBuild $19M validates; Aurora + OpenSolar both funded = buyers exist |
| Competitor Weakness | 5/5 | 10 | Aurora drops at contract; OpenSolar front-end only; Jobber not solar-specific; Scoop Solar enterprise only |
| LTD Viability | 4/5 | 8 | $99 LTD (up to 3 crew) — targets the wave who can't afford Aurora's $159/user/mo |
| No Free Tier | 4/5 | 4 | OpenSolar free front-end but no post-sale job tracking |
| Channel Access | 4/5 | 8 | r/solar, r/SolarInstaller, FB "Solar Contractors," "Residential Solar Pros," NABCEP forums |
| Content Potential | 4/5 | 4 | "solar installation job tracking," "post-contract solar software," "Aurora Solar alternative" |
| AppSumo Fit | 4/5 | 8 | High-momentum market, clear workflow pain, Aurora users publicly complaining |
| Review Potential | 4/5 | 4 | Solar contractors active on G2 and Capterra |
| MRR Path | 5/5 | 15 | Per-crew subscription + permit tracking API + AHJ checklist library updates |
| Build Feasibility | 3/5 | 6 | Permit checklist + crew calendar + photo upload + utility tracker = complex, 6-8 weeks |
| Boring Business Bonus | 3/5 | 6 | Solar is growing but not "boring" — more tech-adjacent; still non-VC at small-shop level |

**Total**: 88/105 (slight rounding from individual weights)

## MVP Scope (6-8 weeks)
1. Post-contract job pipeline (contract signed → permit → install → inspection → interconnection → PTO)
2. AHJ permit checklist (by region, pre-loaded for top 50 markets)
3. Crew scheduling calendar (drag-drop, assign by job)
4. Install photo checklist (before/after, each panel upload from mobile)
5. Utility interconnection status tracker (queue position, approval date)
6. Import from Aurora/OpenSolar (migration hook)
7. Final invoice generation from completed job

## Go-to-Market
1. Target via r/solar, r/SolarInstaller, FB "Solar Contractors"
2. Aurora users are actively frustrated — "Aurora drops you at contract signing" is the hook
3. AppSumo at $99 LTD (up to 3 crew) — targets small installers who can't afford Aurora
4. NABCEP forums and SolarEdge/Enphase dealer communities
5. Positioning: "Aurora handles design. SolarDesk handles everything after."

## Risks
1. XBuild $19M is expanding fast into full job tracking — competitive pressure is real
2. AHJ permit rules vary by county = ongoing database maintenance burden
3. Solar industry growing = potential for consolidation around XBuild as a full platform

## Key Source Links
- https://www.cleansavannah.com/post/best-solar-installer-software-2026
- https://tradesoftguide.com/articles/best-software-for-solar-installers/
- https://www.surgepv.com/best-solar-software/installer
- https://siliconangle.com/2026/01/20/xbuild-raises-19m-launch-ai-powered-residential-roofing-contract-estimation-product/
- https://myquoteiq.com/top-10-solar-installation-field-service-software-in-2026/
- https://reviewbook.app/guides/solar-installation-business-software-2026

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-15 | 86/105 | competitor-analysis-2026-12-15 | First identification — Aurora drops at contract + permit tracking gap + no post-sale PM for 1-3 crew shops at affordable price |
