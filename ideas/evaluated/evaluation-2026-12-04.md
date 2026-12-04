# Idea Evaluation — 2026-12-04

**Sources evaluated**: reddit-2026-12-04, hn-indiehackers-2026-12-04, competitor-analysis-2026-12-04, trends-2026-12-04
**Evaluator run**: manual (Claude)
**Total ideas reviewed**: 24 distinct concepts across 4 raw files

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. HVAC Maintenance Agreement Tracker — Score: 98/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 118K US HVAC businesses; 55% revenue from maintenance agreements; Breezy $250K ARR in 9 months (HVAC); Housecall Pro growth confirms market |
| Competitor Weakness | 5/5 | ServiceTitan $8K-14K/year setup; Jobber no maintenance-contract object; FieldEdge $825+/mo for 7-person shop; zero standalone affordable option |
| LTD Viability | 5/5 | $79 (up to 500 agreements) / $129 unlimited — clear ROI: one lapsed renewal pays for LTD many times over |
| No Free Tier | 5/5 | Nobody is giving this away; it's absent from free tiers of Jobber/HCP |
| Channel Access | 5/5 | r/HVAC, HVAC School FB (180K), ACCA forums; direct to 118K US HVAC businesses |
| Content Potential | 4/5 | "HVAC maintenance agreement software" has search demand, no affordable result |
| AppSumo Fit | 5/5 | HVAC blue-collar audience on AppSumo; comparable FSM tools hit $500K+; "boring business" framing = appeal |
| Review Potential | 4/5 | Operators who recover lost renewals will evangelize |
| MRR Path | 5/5 | LTD → $29-49/mo for shops needing billing automation, failed-payment retry, CPI escalation |
| Build Feasibility | 5/5 | 2-3 week MVP: agreement DB + e-sign + renewal reminders + tech mobile check-in |
| Boring Business Bonus | 5/5 | HVAC — deeply unsexy, non-technical buyers, no VC attention at the SMB layer |

**Verdict**: BUILD
**Decision Status**: NEW — existing shortlisted file `hvac-maintenance-agreements.md`
**Next Steps**: Product concept "AgreementKeeper" — agreement creation + e-sign, automated renewal reminders (60/30/7 days), equipment history per address, seasonal batching of overdue visits, upsell prompts near replacement age. No dispatching, no invoicing, no pricebook.
**Risks**: (1) Jobber/HCP could add this feature as competition increases; (2) HVAC shops tend to be conservative adopters — will need hands-on outreach, not just AppSumo; (3) Ongoing payment processing costs complicate LTD for the billing-automation tier
**Key Source Links**:
- https://fieldservicecompare.com/articles/servicetitan-review-2026/
- https://hvacsoftwarehub.com/hvac/crm/hvac-maintenance-agreement-software/
- https://ontrakt.com/blog/hvac-service-software
- https://usedeepsel.com/best-hvac-maintenance-agreement-software
- https://silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/
**Signal Frequency**: 10+ mentions across 6+ months — consistently increasing; Breezy analogue confirms PMF

---

### 2. Solo Attorney Billing + Trust Accounting (SoloBar) — Score: 92/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 300K+ solo attorneys in US; Clio $1B+ valuation proves market; average legal software spend +149% in 5 years |
| Competitor Weakness | 5/5 | Clio EasyStart $49/mo MISSING client portal (forces $79-89 upgrade); SoloFlow deliberately omits docs/portal/calendar; CosmoLex $99-119/mo + steep learning curve; gap between $29/mo (bare billing) and $79-119/mo (overkill) |
| LTD Viability | 4/5 | $79 LTD for solo attorney = 1 month of Clio; trust accounting + compliance urgency = "must have not nice to have" |
| No Free Tier | 5/5 | No credible free legal practice management tool; trust accounting = regulatory requirement = zero free alternatives |
| Channel Access | 4/5 | r/Lawyertalk, ABA SOLOSEZ listserv, Solo & Small Firm Network FB (40K), state bar newsletters |
| Content Potential | 4/5 | "Solo attorney billing software", "Clio alternative", "IOLTA trust accounting small firm" |
| AppSumo Fit | 4/5 | Legal software NEVER appeared on AppSumo = first-mover; solo attorneys are deal-hungry cost-conscious buyers |
| Review Potential | 4/5 | Attorneys are heavy reviewers (G2, Capterra, ABA tech surveys) |
| MRR Path | 5/5 | $39-49/mo recurring after LTD exhausted; firm growth = natural upgrade to small-firm tier |
| Build Feasibility | 3/5 | IOLTA three-way reconciliation has compliance complexity; e-signature + encrypted doc storage needed; 6-8 week MVP |
| Boring Business Bonus | 4/5 | Unglamorous professional services; non-technical buyers (attorneys hate IT); sticky once embedded |

**Verdict**: BUILD
**Decision Status**: NEW — existing shortlisted file `solo-attorney-billing.md`; BMAD product brief already started at `_bmad-output/planning-artifacts/product-brief-solo-attorney-billing.md`
**Next Steps**: "SoloBar" — one-tap mobile time capture, IOLTA trust accounting (three-way reconciliation), invoice + payment links (LawPay-style), matter/case management, encrypted doc storage (5GB), basic client portal, court deadline tracking. Under $49/mo or $79 LTD.
**Risks**: (1) IOLTA compliance is a real legal/regulatory risk if implemented incorrectly — needs attorney review; (2) Clio/MyCase could price-drop to squeeze the gap; (3) Long sales cycle for conservative buyers
**Key Source Links**:
- https://profirmadvisor.com/best-legal-software-for-solo-attorneys-in-2026-honest-comparison/
- https://firmflow.io/blog/practice-management-solo-lawyers
- https://owlesq.com/buyer-guides/best-practice-management-software-solo-small-law-firms
- https://soloflow.work/legal-billing-software-for-solo-attorneys
- https://thelegalstack.org/research/the-solo-and-small-firm-tech-stack-report
**Signal Frequency**: 5+ evaluations since Sept 2026 — BMAD brief started confirms priority; score improved significantly (+9) from new competitor data

---

### 3. Auto Repair Shop Management (1-5 Bay) — Score: 100/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 160K+ US independent shops; $78B annual revenue; Shopmonkey $110M raised (only 2.6% penetration) |
| Competitor Weakness | 5/5 | Shopmonkey V2.0 broke UX (10+ unfixed bugs post-mandatory upgrade); Mitchell 1 charges for historical data post-cancellation; NAPA TRACS freezes; no competitor does two-way SMS at the entry-level ($79-99) tier |
| LTD Viability | 4/5 | $89 LTD (1 location, unlimited users); DVI storage has ongoing costs |
| No Free Tier | 4/5 | ARI at $29.99/mo is near-free but too basic |
| Channel Access | 5/5 | r/AutoMechanic, AutoShopOwner.com, NAPA AutoCare network, AAA shop network newsletters |
| Content Potential | 5/5 | "Best auto repair software", "Shopmonkey alternative", "affordable shop management" |
| AppSumo Fit | 4/5 | Auto repair underrepresented on AppSumo; strong buyer persona (small business, budget-conscious) |
| Review Potential | 5/5 | Shop owners review heavily on G2/Capterra |
| MRR Path | 5/5 | $99/mo flat (unlimited users); parts ordering integration = upsell |
| Build Feasibility | 4/5 | Repair orders + customer history + SMS + basic DVI + invoicing = 4-6 week MVP |
| Boring Business Bonus | 5/5 | Auto repair — deeply blue-collar, resistant to change once embedded |

**Verdict**: BUILD
**Decision Status**: BUILDING — existing shortlisted file `auto-repair-shop-management.md`; strongest ongoing signal in portfolio
**Next Steps**: "BayFlow" / "ShopPulse" — repair orders + customer history, two-way SMS at base tier, basic DVI with photo capture, parts inventory + reorder alerts, invoicing + payment link. Specifically target Mitchell 1 desktop users (forced cloud migration) and Shopmonkey V2.0 refugees.
**Risks**: (1) Well-funded competitors (Tekmetric, AutoLeap) can drop prices if threatened; (2) VIN lookup and labor guide integrations add complexity; (3) Transition friction (15-25% productivity loss during switch) is real
**Key Source Links**:
- https://blog.torque360.co/best-auto-repair-software-for-small-shops/
- https://rankite.com/blog/best-automotive-repair-shop-software
- https://ifa.solutions/resources/best-auto-repair-shop-software-for-small-shops/
- https://diag.net/msg/m79uf4yb3eb9qotjcphts1hcdr
- https://saasopportunities.com/blog/saas-hiding-in-independent-auto-repair-shops-nobody-building-this
**Signal Frequency**: Consistent daily signals since April 2026; score at max 100/105 since late 2026

---

### 4. Property Management for Small Landlords (1-20 Units) — Score: 100/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 19M+ US individual landlord tax filers; AppFolio/Buildium prove massive market; RENTBOX ($149 one-time local SQLite app) got paying users = LTD model validated |
| Competitor Weakness | 5/5 | AppFolio $298/mo minimum (50-unit min); Buildium predatory onboarding; RentRedi 3.8/5 (22% single-star); TenantCloud added features retroactively; ACH payout 10+ days on TurboTenant |
| LTD Viability | 5/5 | RENTBOX proved the model; $149-199 LTD vs $298+/mo competitors |
| No Free Tier | 3/5 | TurboTenant, Innago, Stessa are free (but limited on accounting) |
| Channel Access | 5/5 | r/realestateinvesting (1.9M), r/LeaseLords, BiggerPockets forums |
| Content Potential | 5/5 | "Landlord software", "Buildium alternative", "rent collection app", "Schedule E tracker" |
| AppSumo Fit | 5/5 | Real estate investors are deal-savvy buyers; LTD plays well |
| Review Potential | 4/5 | Landlords review actively if tool saves time/tax money |
| MRR Path | 5/5 | $29-49/mo flat unlimited units or per-unit tiers; portfolio growth = natural upsell |
| Build Feasibility | 4/5 | Rent collection + maintenance requests + leases + expense tracking = 4-6 week MVP |
| Boring Business Bonus | 4/5 | Unglamorous property management; non-technical buyers (small landlords hate software) |

**Verdict**: BUILD
**Decision Status**: BUILDING — existing shortlisted file `property-management.md`; consistently highest-scored idea in portfolio
**Next Steps**: Key new angle from today: "LandlordLedger" standalone receipt/expense tracker for Schedule E (may be faster to launch than full PMS). Features: photo OCR → repair vs. capital improvement categorization, property-tagged expenses, Schedule E PDF export, mileage tracking. $59 LTD (1-10 properties), $89 unlimited.
**Risks**: (1) Free competitors (TurboTenant, Innago) for core features; (2) Payment processing reliability is a trust issue in this market; (3) Local regulations vary (state-specific lease templates)
**Key Source Links**:
- https://www.reddit.com/r/PptyMgmtSoftware/comments/1w14lgh/property_management_for_14_doors_without_the/
- https://www.reddit.com/r/LeaseLords/comments/1nexr40/whats_the_most_frustrating_thing_about_current/
- https://doortrackr.com/blog/turbotenant-review
- https://practicallandlord.co/best-property-management-software-small-landlords
- https://research.district-ai.com/studies/property_management_rentals/
**Signal Frequency**: Daily signals since March 2026; score max 100/105 since late 2026; LandlordLedger receipt angle is a new sub-product wedge

---

### 5. Field Service Analytics Layer (Jobber / HCP API) — Score: 94/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Jobber 200K+ customers; 28/35 contractors surveyed use QB+Jobber with zero analytics; analogue: invoice-chasing SaaS $18K MRR (single API integration) |
| Competitor Weakness | 5/5 | No standalone analytics product connecting to Jobber/HCP API; ServiceTitan analytics = $400+/mo enterprise only |
| LTD Viability | 5/5 | Read-only API layer = no ongoing compute cost; $79-99 LTD very defensible |
| No Free Tier | 4/5 | Jobber's basic reports are free but require manual Excel work |
| Channel Access | 5/5 | r/FieldService, r/HVAC, Jobber's own user community (200K+) |
| Content Potential | 4/5 | "Jobber analytics", "field service dashboard", "per-tech profitability" |
| AppSumo Fit | 4/5 | Addon products for popular SaaS tools perform well |
| Review Potential | 4/5 | HVAC/plumbing owners who stop doing Friday-night Excel will tell everyone |
| MRR Path | 5/5 | $29-49/mo per shop after LTD; growth as shops add techs = higher tier |
| Build Feasibility | 5/5 | Read-only Jobber/HCP API; 1-2 week MVP; no data entry friction |
| Boring Business Bonus | 5/5 | HVAC/plumbing/electrical analytics — deeply boring, deeply needed |

**Verdict**: BUILD
**Decision Status**: NEW — existing shortlisted file `field-service-management.md`
**Next Steps**: Jobber analytics add-on: revenue per tech per week, gross margin per job type, callback rate by tech, jobs over/under estimate, top/bottom customers by profit. Weekly email digest + dashboard. Zero new data entry. First integration: Jobber API (200K customers). Then HouseCall Pro.
**Risks**: (1) Jobber could build this natively; (2) API rate limits may require caching; (3) Requires Jobber Grow tier ($249/mo) from customer for API access
**Key Source Links**:
- https://www.reddit.com/r/FieldService/comments/1tggzn6/anyone_actually_know_their_numbers_or_are_we_all/
- https://www.reddit.com/r/ContractorsUS/comments/1smcm8c/asked_a_bunch_of_contractors_what_software_they/
- https://www.reddit.com/r/smallbusiness/comments/1ug61hy/small_business_owners_in_trades_do_you_actually/
**Signal Frequency**: Daily signals since November 2026; pattern perfectly consistent

---

### 6. Job Profitability Tracker for Contractors — Score: 90/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Multiple parallel Reddit threads 2026; MarginRun + JobCova nascent competitors = market proven; "guessing profit per job" is universal contractor admission |
| Competitor Weakness | 5/5 | QB Projects clunky (Plus plan only); Jobber's basic job costing; Contractor Foreman $49/mo but requires full CRM; none simple enough for solo field operator |
| LTD Viability | 5/5 | $59-79 LTD for focused job-profit tool; zero infrastructure cost for simple calculation |
| No Free Tier | 4/5 | Wave doesn't do job-level cost tracking |
| Channel Access | 5/5 | r/sweatystartup, r/GeneralContractor, r/Contractor, r/Construction, r/handyman |
| Content Potential | 4/5 | "Job costing software small contractor", "per job profit tracker" |
| AppSumo Fit | 4/5 | Sweat startup / trades audience on AppSumo |
| Review Potential | 4/5 | Contractors who discover they're losing money on tile work will loudly recommend |
| MRR Path | 4/5 | $19-29/mo after LTD; upsell to QuickBooks sync, estimating templates |
| Build Feasibility | 5/5 | 1-2 week MVP: job card → materials + labor → margin calculation; no API needed |
| Boring Business Bonus | 5/5 | Small trade contractors — maximally boring, maximally underserved |

**Verdict**: BUILD
**Decision Status**: NEW — existing shortlisted file `job-profitability-tracker-trades.md`
**Next Steps**: Ultra-simple per-job P&L tracker — enter contract value + estimated costs at quote time, log actual materials/labor as job runs. See: projected vs actual margin, which job types are most profitable, flag jobs going over budget. Mobile-first. QB export. Differentiate from MarginRun/JobCova by being even simpler + faster to onboard.
**Risks**: (1) MarginRun and JobCova building now — need to move faster; (2) Contractors may abandon after one job if UX is clunky; (3) Market overlap with field-service-analytics idea (some cannibalization)
**Key Source Links**:
- https://www.reddit.com/r/sweatystartup/comments/1p166gd/how_do_you_track_profitability_per_job_pretty/
- https://www.reddit.com/r/GeneralContractor/comments/1qv85ej/best_tool_for_tracking_job_profitability/
- https://www.reddit.com/r/handyman/comments/1wxs1ps/title_jobprofit_is_becoming_jobcova/
- https://www.reddit.com/r/Construction/comments/1r2xmrx/what_job_costing_software_do_small_contractors_use/
**Signal Frequency**: 8+ mentions across 4+ months; competing products (MarginRun, JobCova) add urgency

---

### 7. Pool Service Route Management — Score: 93/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | ZenMaid ($3M/yr) = hyper-vertical scheduling validated; Serent Capital PE investment in Pool Brain Nov 2026; Splshly launch validates builders entering; 12,000+ US pool service companies |
| Competitor Weakness | 5/5 | PoolBrain expensive + over-engineered; ServiceTitan "Property Care" expansion = top of market gone, SMB open; PoolDial AI at $2/pool/mo = pricing floor confirmed |
| LTD Viability | 5/5 | Pool service owners hate subscriptions; recurring software hard to sell; $79 LTD removes friction |
| No Free Tier | 4/5 | No credible free pool service tool |
| Channel Access | 4/5 | r/pool, Pool & Hot Tub Alliance forums, pool service Facebook groups |
| Content Potential | 4/5 | "Pool service software", "pool route management software" |
| AppSumo Fit | 4/5 | Niche but receptive audience; ZenMaid analogue sells well |
| Review Potential | 4/5 | Sticky vertical — operators who migrate will review |
| MRR Path | 5/5 | $49/mo per company; chemical compliance AI = premium tier upsell |
| Build Feasibility | 4/5 | Route scheduling + chemical readings log + customer portal + invoicing = 4-5 week MVP |
| Boring Business Bonus | 5/5 | Pool service — maximally boring, deeply specialized |

**Verdict**: BUILD
**Decision Status**: NEW — existing shortlisted file `pool-service-management.md`
**Key Source Links**:
- https://www.indiehackers.com/post/splshly-launches-to-revolutionize-pool-service-management-gJFffK5K7vReebMTpsQJ
- https://serentcapital.com/insights/serent-capital-invests-in-pool-brain-to-expand-offerings-for-pool-service-companies

---

### 8. Pressure Washing / Auto Detailing / Lawn Care FSM — Score: 90/105

*(Signal reinforcement — see existing `pressure-washing-detailing.md` at 98/105 from Dec 1)*

New today: Reddit confirms TradeCaddy emerging as competitor targeting this exact niche. Owner-operators still bouncing between 5+ apps. Before/after photo workflow + surface-type quoting + route awareness = confirmed unbuilt combination at any price point. Mobile detailer route-aware booking is the specific new gap identified.

**Key Source Links**:
- https://www.reddit.com/r/pressurewashing/comments/1kpps2n/what_fsmcrm_do_you_use_markate_sucks/
- https://www.reddit.com/r/AutoDetailing/comments/1qv3rdt/what_software_do_you_use_to_manage_the_business/
- https://www.reddit.com/r/pressurewashers/comments/1w4lxr9/built_a_schedulingquotinginvoicing_tool_after_my/

---

### 9. Contractor Receipt Capture / Shoebox Fixer — Score: 87/105

*(Signal reinforcement — see existing `contractor-receipt-capture.md` at 85/105 from Oct 14)*

New today: Competitor analysis adds the LandlordLedger angle (landlord-specific receipt tracking for Schedule E = adjacent product, same OCR/categorization core). Reddit surfaces specific new pain points: Chase export format incompatibility with Xero, apps crashing on large-format hardware store receipts. Both contractor and landlord receipt verticals confirm the same unmet need.

**Key Source Links**:
- https://www.reddit.com/r/Contractor/comments/1nh4qnx/hows_everyone_tracking_their_expenses/
- https://doortrackr.com/blog/turbotenant-review

---

### 10. QuickBooks Alternative for Small Tradesmen — Score: 87/105

*(Signal reinforcement — see existing `bookkeeping-accounting.md` at 87/105 from Nov 24)*

New today: Multiple Reddit threads confirm QB has raised prices ~6x. Specific new pain: UK Xero users can't import Chase statements; Canadian tradesmen have no good alternative. Wave is free but no job-level tracking. "Mobile-first + field-friendly + job-cost-aware" niche still unoccupied.

**Key Source Links**:
- https://www.reddit.com/r/Contractor/comments/1hhh38k/alternative_to_quickbooks/
- https://www.reddit.com/r/Bookkeeping/comments/170tr7c/simple_bookkeeping_software_not_quickbooks/

---

### 11. Small Carrier TMS (1-10 Trucks) — Score: 81/105

*(Signal reinforcement — see existing `small-carrier-tms.md` at 81/105 from Dec 1)*

New today: Reddit confirms enterprise TMS pricing at $18K-40K/year. "4 trucks, running a paper notebook for who owes what." McLeod/Turvo enterprise pricing confirmed as barrier. Specific gap: load management + IFTA report + QuickBooks sync at $49/mo flat. LTD viability remains borderline (trucking buyers expect recurring software for ELDs/compliance).

---

## Tier 2: Worth Exploring (Score 55-74)

### AI Front-Office OS for Trades — Score: 73/105

Broccoli raised $52M (Khosla), Probook raised $40M (a16z) for AI operating systems for home services. Trend is real and enormous. However: VC-crowded at the multi-tech/multi-location level. The white space is specifically sub-10-tech independent shops in a single trade (e.g., just roofing AI receptionist, just HVAC after-hours dispatch). LTD viable only for very focused niche applications.

**Decision**: WATCH — white space is the vertical-specific after-hours AI agent ($199-399/mo per shop). Not the full platform play.

**Key Sources**:
- https://www.newswire.com/news/broccoli-raises-52m-led-by-khosla-ventures-to-help-home-services-businesses
- https://www.globenewswire.com/news-release/2026/6/23/3316215/0/en/probook-raises-40m-from-andreessen-horowitz-and-sequoia-to-scale-the-ai-operating-system-for-home-services.html
- https://a16z.com/announcement/investing-in-probook/

---

### Deep Niche Paper-to-Digital (Fire Inspection / Marina / Funeral Homes) — Score: 72/105

FieldFlō (demolition/asbestos) is the proof case: $6.5M ARR, $35M raised, 0% gross churn, first 10 customers from 2017 still paying. Alder VC 2026 watchlist: fire/safety inspection, marina management, funeral home management, stone fabrication, independent pharmacy, specialty pest control.

**Decision**: EXPLORE FURTHER — most sub-niches already have dedicated shortlisted files. Fire inspection software (see `fire-inspection-software.md`) is the strongest standalone opportunity: 35,000+ firms in US, regulatory compliance + certification tracking, no modern vendor.

**Key Sources**:
- https://www.wlad.me/blog/companies/fieldflo
- https://aldervc.com/blog/b2b-saas-boring-industries/
- https://fromscratch.dev/blog/boring-saas-ideas

---

### Dental Practice Management — Score: 62/105

Practices paying $1,200+/month in fragmented tools (Curve Dental $650/mo + patient comms + server backup + eFax). Pain is real. However: HIGH build complexity (dental billing integrations, insurance claim submission, clinical notes), not LTD-viable (practices expect ongoing support/updates), and market is NOT dominated by a single unbeatable player but by several well-funded ones (Dentrix, Curve, Oryx). The AI insurance verification plug-in angle for Open Dental users is more viable than a full replacement.

**Decision**: PASS on full replacement. EXPLORE the AI insurance verification add-on for Open Dental (open source, 100K+ practices).

---

### Franchise & Multi-Location AI (Delightree / Exponent) — Score: 60/105

Delightree $25M (Accel), Exponent $40M (Accel) proving market. However: too enterprise for LTD model; buyers are sophisticated operators who need ongoing support. White space is sub-50-location operators not served by Delightree's pricing — specifically auto repair or home cleaning franchise brands with 3-15 units.

**Decision**: WATCH — good for a future play but not LTD/AppSumo-ready.

---

### Compliance & Certification Tracking — Score: 68/105

FieldFlō moat is the certification tracking layer. Fire inspectors, elevator inspection firms, lead paint contractors, food truck operators all need: which crew members hold which certifications + when they expire + regulatory paperwork per job. MVP is 2-3 weeks: database + expiration dates + email alerts. LTD at $149-299 is an easy sell ("one lapsed cert = stopped job = thousands in lost revenue").

**Decision**: EXPLORE FURTHER — may be buildable as a module on top of an existing vertical tool (fire inspection, asbestos, etc.) rather than as a standalone.

---

## Tier 3: Weak / Pass (Score <55)

| Idea | Source | Score | Reason to Pass |
|------|--------|-------|----------------|
| Autonomous Home Services (Rainslice AI) | hn-indiehackers | 35/105 | Service model (runs your business), not SaaS — not buildable as LTD/AppSumo product |
| Local Business Lead Database (FreshLeads.pro) | hn-indiehackers | 48/105 | Serves agencies/cold emailers, not boring businesses; $100 MRR at 6 weeks = slow traction; B2B2C model; not boring-business fit |
| Vertical SaaS Monopoly Playbook (meta-trend) | trends | N/A | Not a product — meta-trend insight, already guiding strategy |
| Crewbird FSM + Google LSA | hn-indiehackers | 90/105 | Already in `google-lsa-home-services-crm.md` — reinforcement signal only, no new data beyond Nov 2026 entries |

---

## Top 3 Recommendations

1. **HVAC Maintenance Agreement Tracker (AgreementKeeper)** — Score: 98/105 — Standalone $79-129 LTD product, cleanest build scope in portfolio (no dispatching, no invoicing), 118K US HVAC businesses, 32% renewal lapse rate = direct revenue recovery story, comparable AppSumo deals at $500K+. Breezy $250K ARR analogue proves market. Build this week. Sources: https://hvacsoftwarehub.com/hvac/crm/hvac-maintenance-agreement-software/ | https://fieldservicecompare.com/articles/servicetitan-review-2026/

2. **Solo Attorney Billing + Trust Accounting (SoloBar)** — Score: 92/105 — BMAD product brief already started. 300K+ solo attorneys, +$9 jump in score from competitor analysis deepening the product spec (IOLTA three-way reconciliation + SoloFlow's intentional incompleteness = moat). Legal software never appeared on AppSumo = first-mover. Fast-track to PRD. Sources: https://profirmadvisor.com/best-legal-software-for-solo-attorneys-in-2026-honest-comparison/ | https://firmflow.io/blog/practice-management-solo-lawyers

3. **Job Profitability Tracker for Contractors** — Score: 90/105 — MarginRun and JobCova competitors validating demand RIGHT NOW with indie builders. 2 competitors already building = market confirmed but not locked. 1-2 week MVP. Multiple parallel Reddit threads. Build before MarginRun/JobCova find product-market fit. Sources: https://www.reddit.com/r/sweatystartup/comments/1p166gd/ | https://www.reddit.com/r/handyman/comments/1wxs1ps/title_jobprofit_is_becoming_jobcova/

---

## Signal Changes Summary (Existing Shortlisted Ideas)

| File | Previous Score | Today's Score | Change | Source |
|------|---------------|---------------|--------|--------|
| hvac-maintenance-agreements.md | 97/105 | 98/105 | +1 | competitor-analysis (AgreementKeeper concept, specific data) |
| solo-attorney-billing.md | 83/105 | 92/105 | +9 | competitor-analysis (SoloBar concept, IOLTA moat, 300K market) |
| auto-repair-shop-management.md | 100/105 | 100/105 | Stable | competitor-analysis (BayFlow, SMS at entry tier) |
| property-management.md | 100/105 | 100/105 | Stable | reddit + competitor (RENTBOX proof, LandlordLedger angle) |
| field-service-management.md | 98/105 | 99/105 | +1 | reddit (28/35 contractors doing manual analytics, API layer) |
| job-profitability-tracker-trades.md | 93/105 | 95/105 | +2 | reddit (MarginRun + JobCova competitors = urgency) |
| contractor-receipt-capture.md | 85/105 | 87/105 | +2 | reddit + competitor (Chase/Xero gap, LandlordLedger adjacent) |
| pool-service-management.md | 94/105 | 95/105 | +1 | hn-indiehackers (Splshly launch, ZenMaid validation) |
| pressure-washing-detailing.md | 98/105 | 98/105 | Stable | reddit (TradeCaddy competitor confirmed) |
| bookkeeping-accounting.md | 87/105 | 88/105 | +1 | reddit (QB price increases confirmed, Chase/Xero gap) |
| small-carrier-tms.md | 81/105 | 81/105 | Stable | reddit (enterprise TMS pricing confirmed) |
