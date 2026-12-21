# Manufacturing ERP for SMEs — Score: 76/105

**Verdict**: EXPLORE FURTHER
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-05-13
**Decision Status**: NEW

## One-Line Pitch
Managed cloud ERP for 10-100 employee manufacturers — production orders, BOM, purchasing, inventory at $200-800/mo instead of Odoo's complexity or NetSuite's $30K+/yr.

## Problem
SME manufacturers (5-200 employees) have no modern, affordable, cloud-native ERP. SAP/Oracle require enterprise budgets. NetSuite starts at $30K+/yr. Odoo is bloated and painful to deploy. Legacy tools (IQMS, E2 Shop) are desktop-first and require on-site IT. The Carbon open-source ERP (Show HN: 322 points, 158 comments — top 5% engagement) demonstrates massive community validation that this gap is real and urgent. Comments specifically cited deployment complexity as the #1 challenge for self-hosted options — meaning there's a clear market for a managed SaaS version.

## Market Evidence
- HN thread on Carbon ERP: **322 points, 158 comments** = top 5% Show HN engagement; overwhelming community response
- NetSuite: $30K+/yr minimum; SAP: enterprise-only; Odoo: complex, bloated
- US SME manufacturing: 250K+ companies with 5-200 employees; $2.3T GDP contribution
- Average SME manufacturer loses $50K+/yr to inventory waste + production inefficiency (analyst estimates)
- Manufacturing software market: $10.7B in 2025, growing to $18.9B by 2030 (12% CAGR)
- Carbon GitHub: https://github.com/crbnos/carbon (open-source, modern architecture, deployable)

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | HN 322 pts/158 comments; NetSuite/SAP prove massive willingness to pay |
| Competitor Weakness | 4/5 | 2x | 8 | SAP enterprise, Odoo bloated, NetSuite $30K+/yr, legacy tools desktop-first |
| LTD Viability | 2/5 | 2x | 4 | Enterprise buyers rarely do LTDs; complex = risky for LTD |
| No Free Tier | 4/5 | 1x | 4 | Odoo community edition exists but very limited; manufacturers pay |
| Channel Access | 3/5 | 2x | 6 | HN, manufacturing LinkedIn, industry associations — harder than trades |
| Content Potential | 3/5 | 1x | 3 | "manufacturing ERP small business", "Odoo alternative" |
| AppSumo Fit | 2/5 | 2x | 4 | Too complex for typical AppSumo buyer profile |
| Review Potential | 3/5 | 1x | 3 | Manufacturers leave G2/Capterra reviews; software decisions reviewed carefully |
| MRR Path | 5/5 | 3x | 15 | ERP = stickiest possible software; $200-800/mo per company |
| Build Feasibility | 2/5 | 2x | 4 | Production orders + BOM + purchasing + inventory = very complex build |
| Boring Business Bonus | 5/5 | 2x | 10 | Manufacturing = deeply boring, essential, non-glamorous |

**Total: 76/105**

## Must-Have Filters
- [x] Problem is real (HN 322 pts/158 comments = undeniable demand signal)
- [~] Can build without deep domain expertise (ERP requires manufacturing workflow knowledge)
- [x] No dominant player in affordable SME manufacturing ERP
- [x] Revenue potential >$10K MRR within 12 months (50 customers × $200/mo = $10K MRR)

## Approach Options

**Option A (Fastest to market):** Managed SaaS on Carbon open-source core
- Fork/contribute to Carbon (https://github.com/crbnos/carbon)
- Add hosted/managed deployment, polished onboarding, and support
- Charge $200-500/mo vs. self-hosting complexity
- Target: 10-50 employee job shops and make-to-order manufacturers

**Option B (Niche-first):** Pick one manufacturing sub-vertical
- **Job shop / make-to-order** — most fragmented, spreadsheet-heavy
- **MRO / maintenance management** — adjacent to existing FSM knowledge
- **Food manufacturing** — traceability + compliance angle (FDA)
- Build deep vertical features (lot tracking, compliance reports) before going broad

**Recommended:** Option A (managed Carbon) + Option B (job shop niche-first) combined.

## Key Differentiators
1. **Managed SaaS** — zero deployment complexity (vs. Odoo self-hosted)
2. **Modern UX** — not a 1990s interface
3. **SME pricing** — $200-500/mo (vs. $30K+/yr NetSuite)
4. **White-glove onboarding** — "live in 5 days" positioning

## Target Channels
- Hacker News (Show HN — this audience is already validated as interested)
- LinkedIn Manufacturing groups
- NTMA (National Tooling & Machining Association)
- AME (Association for Manufacturing Excellence)
- Industry-specific subreddits: r/manufacturing, r/CNC, r/machining

## Top 3 Risks
1. Build complexity extremely high — ERP is the hardest SaaS category to build well
2. Requires manufacturing domain expertise (BOMs, work orders, MRP logic)
3. Odoo community edition is a strong free competitor for tech-savvy buyers

## Key Source Links
- https://news.ycombinator.com/item?id=44792005 (HN thread — 322 pts, 158 comments)
- https://github.com/crbnos/carbon (Carbon open-source ERP)
- https://entrepreneurloop.com/bootstrapped-saas-niches-solo-founders/

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-05-13 | 76/105 | hn-indiehackers-2026-05-13 | First identified; HN Carbon ERP 322 pts/158 comments = strongest single new-idea signal of research cycle; deployment complexity = managed SaaS opportunity; Option A (managed Carbon) + job shop niche recommended |
| 2026-12-21 | 76/105 | trends-2026-12-21 | Stable: SINGLE-source — Trends: Forgepoint launched Jul 2026 — "I've never worked on a data problem as hard, or as underserved, as the one sitting in American manufacturing's back office"; Cetec ERP at $40/user/month disrupting legacy ERPs ($200-500); MRPeasy targets 10-200 employee manufacturers with lightweight MRP; most small manufacturers (job shops, custom fabrication, made-to-order) still on spreadsheets + paper work orders + QuickBooks; white space: job shop quoting + scheduling + material tracking in single mobile-first tool under $100/month; "AI-powered what materials do I need to order today" based on upcoming jobs; build complexity: 6-10 weeks (focus on single niche like custom woodworking or CNC shops); score stable 76/105; Sources: trends-2026-12-21, nitter.cf/alexpareto/status/2079567581661303249, mie-solutions.com/10-best-manufacturing-erp-systems-that-small-businesses-trust-in-2026 |
