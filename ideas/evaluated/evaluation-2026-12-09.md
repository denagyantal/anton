# Idea Evaluation — 2026-12-09

**Sources**: reddit-2026-12-09, hn-indiehackers-2026-12-09, trends-2026-12-09, competitor-analysis-2026-12-09
**Evaluator**: idea-evaluator agent

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. Flat-Rate FSM for Micro-Trades (TradePilot) — Score: 100/105 ★ NEW ENTRY

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | ServiceTitan, Jobber, HCP all actively hated by micro-shops; Fieldora validates flat-rate model |
| Competitor Weakness | 5/5 | 2x | 10 | Per-tech pricing kills small shops; "$1k/mo just for software feels insane"; hidden Housecall Pro costs reach $328–700/mo |
| LTD Viability | 5/5 | 2x | 10 | $79–99 LTD vs $200–600+/mo Jobber/ServiceTitan = crystal-clear ROI |
| No Free Tier | 4/5 | 1x | 4 | No significant free all-trades FSM; Yardbook only for lawn care |
| Channel Access | 5/5 | 2x | 10 | r/HVAC, r/Plumbing, r/Electricians, r/Contractor, FB "HVAC Business Owners" (120K+) |
| Content Potential | 4/5 | 1x | 4 | "Jobber alternative", "ServiceTitan alternative small business", "flat-rate FSM" |
| AppSumo Fit | 5/5 | 2x | 10 | FSM tools huge on AppSumo; similar tools $500K+ LTD launches documented |
| Review Potential | 4/5 | 1x | 4 | Tradespeople are vocal reviewers when tool fails or succeeds |
| MRR Path | 5/5 | 3x | 15 | Flat $49/mo after LTD exhausted; maintenance agreements = natural sticky recurring |
| Build Feasibility | 4/5 | 2x | 8 | Scheduling + dispatch + mobile invoicing + route: ambitious but doable in 5–6 weeks MVP |
| Boring Business Bonus | 5/5 | 2x | 10 | HVAC/plumbing/electrical = deeply boring |

**Total: 100/105**

**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**: Build the core dispatch + mobile invoicing loop first; flat-rate positioning from day 1; cold outreach to r/HVAC and FB groups simultaneously
**Risks**:
1. ServiceTitan and Jobber both have sales teams — expect aggressive retention/counter-pricing
2. Mobile-first requirement means iOS + Android from day 1 adds build complexity
3. Tradespeople have high churn from tool-to-tool (need fast time-to-value)
**Key Source Links**:
- https://www.reddit.com/r/HVAC/comments/1ty6tme/good_bye_service_titan/
- https://www.reddit.com/r/Contractor/comments/1qk5y04/im_really_disappointed_with_jobber/
- https://www.godispatchpro.com/blog/best-dispatch-software-small-trades-business-reddit
- https://fieldtics.com/blog/best-hvac-software-small-business
- https://news.ycombinator.com/item?id=50807654 (WorkWing validates per-job/flat model)
**Signal Frequency**: 9+ mentions across Reddit, HN, Competitor Analysis today; recurrent weekly signal for 10+ months — increasing

---

### 2. Landscaping & Lawn Care OS — Score: 99/105 (returning, confirmatory)

Existing file: `landscaping-lawn-care.md` — no score change. Today's data confirms:
- Route optimization for 1–5 crews remains unaddressed at ≤$49/mo
- Chemical compliance (EPA-required spray logs) confirmed gap again via competitor analysis
- SprayLog concept (standalone chemical compliance wedge at $59/89 LTD) is validated sub-angle

**Key Source Links (new today)**:
- https://www.reddit.com/r/landscaping/comments/1w4esy3/switching_softwares_again/
- https://lawncrewpro.com/software/jobber-alternatives/

---

### 3. Pool Service Route + Chemical Log — Score: 95/105 (returning — multi-player signal)

Existing file: `pool-service-management.md` (was 94/105). Today's data adds:
- **$7,700 MRR in 2.5 months** by an independent builder targeting this exact niche (Reddit validated)
- DeweyIQ, PoolPuma, PoolBossPro — all live products means multiple teams found the same gap
- AI water chemistry angle: "your pool will turn green before Friday" predictive alerts = stickier hook than generic scheduling
- Skimmer per-pool pricing confirmed as top complaint; "paythepoolman.com $50/mo flat" favorably mentioned

**Key Source Links (new today)**:
- https://www.reddit.com/r/microsaas/comments/1rqis3e/0_to_7700_mrr_in_25_months_working_after_hours/
- https://www.reddit.com/r/PoolPros/comments/1r857ba/jobber_vs_skimmer_vs_pool360/

---

### 4. Pest Control SaaS — Score: 95/105 (returning — new VC entry)

Existing file: `pest-control.md` (was 95/105). Today's data adds:
- **Solea AI $10M seed** (Fifth Wall, Uncork Capital) — AI-native pest control OS validates category
- **ServiceTitan launches "Property Care"** for enterprise pest/lawn/pool (Oct 2026) — signals incumbent agrees the category is real, but targets enterprise; mid-market (10–50 techs) still open
- **Pest Share $28M Series A** — on-demand model for property managers = adjacent validation
- HN thread: 448 points, 182 comments — highest engagement of any trades topic scanned today
- One commenter already at $2M ARR in pest control SaaS

**Key Source Links (new today)**:
- https://www.solea.ai/blog/solea-raises-10m
- https://news.ycombinator.com/item?id=47509571
- https://aldervc.com/blog/b2b-saas-boring-industries/

---

### 5. Funeral Home Management — Score: 92/105 (returning — new funding data)

Existing file: `funeral-home-management.md` (was 92/105). Today's data adds:
- **1Director closes pre-seed**, wins NFDA Innovation Award — first mover getting institutional backing
- **1Director: $200K ARR**, **Parting Pro: $2.5M revenue**, **Tukios: 10,000+ funeral homes** — market size confirmed real
- 40 locations at $149/mo for interview-stage startup = $6K MRR = achievable early traction benchmark
- Paper 3-ring binders + 1990s desktop software (Funeral Director's Assistant) = modernization gap remains wide open
- Tight-knit industry: NFDA award = fast word-of-mouth distribution

**Key Source Links (new today)**:
- https://spoken.md/episode/how-a-solo-founder-built-saas-selling-to-funeral-homes-1000775936891
- https://techlist.ai/1director.com
- https://emwnews.com/1director-closes-pre-seed-fundraising-round-with-investments-from-nyc-and-san-francisco/

---

### 6. Small Fleet Trucking TMS — Score: 92/105 (returning, confirmatory)

Existing file: `small-fleet-trucking-tms.md` (was 92/105). Today's data confirms:
- r/OwnerOperators (550K members), r/FreightBrokers, r/Truckers — consistent "nothing exists for the middle" thread theme
- Owner-operator with 4 trucks still on "2009-era TMS + paper notebook for who owes what"
- Key ask confirmed: load entry, driver dispatch, IFTA auto-calc, invoice generation, basic maintenance log — all disconnected

**Key Source Links (new today)**:
- https://www.reddit.com/r/OwnerOperators/comments/1qg5gsz/what_tms_are_you_actually_using_everything_seems/
- https://www.reddit.com/r/Truckers/comments/1vqoaft/what_software_do_small_trucking_companies/

---

### 7. Veterinary Practice Management — Score: 92/105 (returning — new PMS angle)

Existing file: `veterinary-practice.md` (was 94/105 for communications layer only). Today expands scope to full PMS replacement:
- Covetrus Pulse: "crashes constantly (every hour or two), lab results don't download, payment refunds need separate portal"
- Cornerstone: "lags like hell, looks like it hasn't been updated since 1995"
- ezyVet: "printing a lab request takes 6 clicks"
- **30,000 vet practices** in US; no clear modern winner
- Full PMS approach: $149–299/mo per clinic (vs communication layer at $99–149/mo)
- **LTD viability decreases** for full PMS (lab integrations, compliance updates required) — better as recurring SaaS; comms-layer LTD still viable

**Key Source Links (new today)**:
- https://www.reddit.com/r/VetTech/comments/1u3qnzl/vet_techs_what_part_of_your_clinic_software_slows/
- https://www.reddit.com/r/Veterinary/comments/1d3wvu1/i_hate_my_practice_management_system_anyone_else/

---

### 8. Cleaning Business Management (MaidFlow) — Score: 90/105 (returning — elevated by competitor depth)

Existing file: `cleaning-service-management.md` (was 84/105). Today's data adds:
- **Jobber true stack reaches $700+/mo** (Plus $529 + CompanyCam + AI Receptionist + Pipeline)
- **ZenMaid has 9,000+ member community** — people actively looking for better alternative
- Three specific gaps documented: (1) persistent recurring schedule management, (2) photo sign-off per task, (3) payroll split calculator
- Cleaner SOS safety check-in = unique differentiator no competitor has
- Competitor analysis ranks MaidFlow as #1 conviction pick

**Key Source Links (new today)**:
- https://servicebusinessacademy.org/top-10-jobber-alternatives-for-cleaning-companies-in-2026/
- https://jjandradellc.com/blog/2026-02-18-best-cleaning-business-software-2026/
- https://thecleaningsoftware.com/best-cleaning-business-software-2026/

---

### 9. Contractor Change Order Capture — Score: 87/105 ★ NEW ENTRY

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | Validated: builder got first $49 revenue; DonePacket launched on Android 2026 |
| Competitor Weakness | 4/5 | 2x | 8 | FSM tools bury signing 5 screens deep; DonePacket is very early |
| LTD Viability | 5/5 | 2x | 10 | $59 LTD = "stop losing money on verbal agreements" sells itself |
| No Free Tier | 4/5 | 1x | 4 | No free change order tools |
| Channel Access | 4/5 | 2x | 8 | r/Contractor, r/sweatystartup, r/microsaas, local trade FB groups |
| Content Potential | 3/5 | 1x | 3 | "change order app", "contractor estimate signing", "on-site contract" |
| AppSumo Fit | 4/5 | 2x | 8 | Clear ROI story; "pay for itself in Week 1" = strong AppSumo pitch |
| Review Potential | 4/5 | 1x | 4 | Contractors are vocal reviewers |
| MRR Path | 4/5 | 3x | 12 | QBO connect = monthly hook; feature additions justify ongoing |
| Build Feasibility | 5/5 | 2x | 10 | MVP is narrow: line items + signature + PDF + email = 1–2 weeks |
| Boring Business Bonus | 4/5 | 2x | 8 | Contracting = boring |

**Total: 87/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build narrow MVP (line items → screen signature → PDF), validate with 10 contractors via cold outreach in r/sweatystartup before adding features
**Risks**:
1. Full FSM tools will add this feature — narrow moat unless integrated with QBO/Stripe deeply
2. DonePacket is a direct competitor (early but moving)
3. Low ACV ($19/mo) requires volume or move up to full estimation tool
**Key Source Links**:
- https://www.reddit.com/r/microsaas/comments/1q19ics/i_validated_a_boring_b2b_microsaas_in_48_hours/
- https://www.reddit.com/r/Tech4LocalBusiness/comments/1vy71a3/built_a_lightweight_tool_for_field_trade/
- https://www.reddit.com/r/droidappshowcase/comments/1vglal8/donepacket_signed_job_packets_and_pdf_proof_for/
**Signal Frequency**: 4 sources today; first identified today — strong immediate validation

---

### 10. AI Voice Receptionist for Trades — Score: 88/105 (returning — VC scale validated)

Existing file: `ai-voice-receptionist-trades.md` (was 88/105). Today's data adds:
- **Avoca AI $125M at $1B valuation** (Kleiner Perkins, Meritech, General Catalyst) — unicorn scale confirms category
- **Broccoli AI $52M** (Khosla Ventures) — second major VC bet
- **Elyos AI $13M Series A** (UK/EU focus)
- **Bootstrapped HVAC voice agent: $979K TTM, $360K profit** (on Acquire.com) — proves bootstrap path
- Market getting crowded (Avoca, Broccoli, Rezora, NextPhone, ServiceAgent, Estera) — differentiation now required
- Key white space: post-call workflow (call → CRM → dispatch → invoice loop) rather than just answering calls

**Key Source Links (new today)**:
- https://www.idlen.io/news/avoca-ai-1-billion-valuation-kleiner-perkins-services-economy-voice-agents-april-2026/
- https://emergent.sh/news/broccoli-ai-raises-52m-home-services-ai
- https://xitter.cf/agazdecki/status/2114778346089283919

---

### 11. Property Inspection Reports App — Score: 84/105 ★ NEW ENTRY

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | 100+ paying customers, $3.2K MRR in 4 months by one builder with zero paid ads |
| Competitor Weakness | 4/5 | 2x | 8 | HappyCo went from free → $99 setup + $40–95/mo; AppFolio/Yardi inspections are bolt-ons |
| LTD Viability | 4/5 | 2x | 8 | $59 LTD for up to 25 units = clear value vs $40+/mo ongoing |
| No Free Tier | 3/5 | 1x | 3 | Some property management free tiers exist but not inspection-specific |
| Channel Access | 4/5 | 2x | 8 | r/PropertyManagement (120K), r/Landlord (600K), BiggerPockets |
| Content Potential | 4/5 | 1x | 4 | "rental inspection app", "property inspection report software" |
| AppSumo Fit | 3/5 | 2x | 6 | Property software does okay on AppSumo |
| Review Potential | 4/5 | 1x | 4 | Property managers are active reviewers |
| MRR Path | 4/5 | 3x | 12 | $19/mo for 25 units, $49/mo for 100 units = natural ladder |
| Build Feasibility | 4/5 | 2x | 8 | Photo + voice → PDF report → work order: mobile app, doable in 4 weeks |
| Boring Business Bonus | 4/5 | 2x | 8 | Property management = boring/professional |

**Total: 84/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Mobile-first prototype; validate with 5 independent landlords; focus on photo-to-PDF inspection report as wedge, add work order creation in v2
**Risks**:
1. Market is validated but also more crowded (HappyCo, zInspector, inspection.app all exist)
2. Landlords (not property managers) have lower willingness-to-pay
3. Need iOS + Android from day 1 for field use
**Key Source Links**:
- https://www.reddit.com/r/advancedentrepreneur/comments/1pne1iv/validated_a_boring_b2b_idea_in_12_hours_now_at/
- https://www.reddit.com/r/PptyMgmtSoftware/comments/1svd9x8/is_anyone_actually_happy_with_their_inspections/
- https://research.district-ai.com/studies/property_management_rentals/
**Signal Frequency**: 4 sources today; builder-validated with real revenue — strong new signal

---

### 12. Auto Repair Margin Auditor (MarginWatch) — Score: 83/105 (new angle)

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | PartsTech survey of 618 shop owners: $40–70K/year leak proven |
| Competitor Weakness | 5/5 | 2x | 10 | No neutral third-party tool exists; SMS vendors have no incentive to show leaks |
| LTD Viability | 4/5 | 2x | 8 | $79 single-location LTD pays for itself immediately |
| No Free Tier | 5/5 | 1x | 5 | Nothing exists in this category |
| Channel Access | 4/5 | 2x | 8 | r/MechanicAdvice, FB "Auto Repair Shop Owners" groups, NAPA AutoCare network |
| Content Potential | 4/5 | 1x | 4 | "auto repair profitability", "shop margin tracking" |
| AppSumo Fit | 3/5 | 2x | 6 | ROI story very strong; "pays for itself in Week 1" = AppSumo gold |
| Review Potential | 4/5 | 1x | 4 | Shop owners review software extensively |
| MRR Path | 4/5 | 3x | 12 | Monthly audit service; nightly scan = natural recurring value |
| Build Feasibility | 3/5 | 2x | 6 | Requires API or CSV integration with Tekmetric/Mitchell 1/Shop-Ware |
| Boring Business Bonus | 5/5 | 2x | 10 | Auto repair = deeply boring |

**Total: 85/105** — elevated from initial estimate

**Verdict**: BUILD
**Decision Status**: NEW (new angle; maps to auto-repair-shop-management.md)
**Next Steps**: Validate with 5 shop owners on ROI story first; build Tekmetric CSV integration as MVP before API
**Risks**:
1. SMS vendors could add this feature internally as a defensive move
2. Data access depends on export quality from each SMS
3. Auto repair owners are cost-sensitive; $79 LTD needs strong ROI proof upfront
**Key Source Links**:
- https://gripefind.com/issues/auto-repair-shops-and-mechanics
- https://blog.torque360.co/the-top-auto-repair-software/
- https://supportlane.io/blog/autoleap-alternatives

---

### 13. Bar / Restaurant Inventory Management — Score: 81/105 (returning — BarBrain case study)

Existing file: `bar-inventory-management.md` (was 78/105). Today's data adds:
- **BarBrain: €50K MRR, 1,000+ paying businesses, €52/mo, CAC €140, payback under 4 months** — strongest European validation for this exact model
- Team of 10, detail-rich IH case study on how they cracked a market that "hates software"
- US bar market is bigger and more fragmented than DACH; no dominant affordable US equivalent under $100/mo
- Distribution channel confirmed: local bartending/hospitality Facebook groups (same as BarBrain used)
- Score bump: 78 → 81 (BarBrain case study adds strong financial validation)

**Key Source Links (new today)**:
- https://www.indiehackers.com/post/we-went-from-knocking-on-bar-doors-to-50k-mrr-heres-what-we-learned-selling-software-to-an-industry-that-hates-software-DsJJD4Fb7QWH0Rm0VtWq

---

### 14. Property Maintenance Vendor Tracking — Score: 79/105 (returning, confirmatory)

Existing file: `property-maintenance-coordination.md`. Today's data confirms:
- Yardi Android maintenance app broken; "switch to Apple" is the official support response
- AppFolio has no accurate "Owner Owes Us" report
- DoorLoop 2.0 made search worse — PM platform quality declining
- Small PMs still on Google Sheets for vendor tracking on week 2 of their job

**Key Source Links (new today)**:
- https://www.reddit.com/r/PropertyManagement/comments/1qczzyl/starting_off_how_are_you_tracking_vendors_and/
- https://www.reddit.com/r/yardi/comments/1wya08j/maintenance_app_and_android/

---

### 15. Dental Front Desk AI (Insurance Verification Focus) — Score: 78/105 (returning — Zirco validation)

Existing file: `dental-practice.md`. Today's data adds:
- **Zirco.ai**: browser automation (Playwright) against 10+ insurance carrier portals + Vapi voice AI + integrations with Dentrix/Open Dental/Eaglesoft; 30+ discovery calls completed
- Insurance verification alone takes 2–3 hours/day per practice; front desk staff costs $40–50K/year with 40% annual turnover
- **Archy raises $50M Series C** — dental PMS maturing; niches remain (insurance verification, patient recall, compliance)
- **Amperos raises $16M Series A** (dental analytics + revenue intelligence)
- Best angle: standalone insurance verification automation as wedge at $299/mo per practice

**Key Source Links (new today)**:
- https://news.ycombinator.com/item?id=47385090
- https://www.extruct.ai/data-room/dental-clinic-vertical-saas-companies/

---

### 16. QuickBooks Alternative for Trade Businesses — Score: 77/105

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | QBO millions of unhappy users; 14 of 28 contractors using it in survey |
| Competitor Weakness | 3/5 | 2x | 6 | QBO hated but accountants locked in; Xero/Wave/FreshBooks all exist |
| LTD Viability | 4/5 | 2x | 8 | $79 LTD for QBO refugees; "accountant export to QBO format" mitigates lock-in objection |
| No Free Tier | 2/5 | 1x | 2 | Wave is free; Zoho Books has free tier |
| Channel Access | 4/5 | 2x | 8 | r/QuickBooks (110K), r/Bookkeeping (150K), r/ContractorsUS |
| Content Potential | 4/5 | 1x | 4 | "QuickBooks alternative" is high-volume search term |
| AppSumo Fit | 3/5 | 2x | 6 | Accounting tools do okay on AppSumo |
| Review Potential | 4/5 | 1x | 4 | Bookkeepers leave detailed reviews |
| MRR Path | 4/5 | 3x | 12 | Monthly subscription natural |
| Build Feasibility | 2/5 | 2x | 4 | Full accounting + job costing = very complex; 3–4 months realistic |
| Boring Business Bonus | 4/5 | 2x | 8 | Accounting = boring |

**Total: 77/105**

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW (may map to existing bookkeeping/accounting shortlisted file)
**Next Steps**: Narrow scope — job costing add-on for existing QB/Xero users is more buildable than full replacement
**Risks**:
1. Accountants lock contractors into QB — switching cost is high
2. Build complexity for full accounting is 3–4x harder than typical FSM
3. Wave's free tier creates a floor on willingness-to-pay
**Key Source Links**:
- https://www.reddit.com/r/quickbooksonline/comments/1wqajq5/quickbooks_is_getting_worse_with_every_update/
- https://www.reddit.com/r/ContractorsUS/comments/1smcm8c/asked_a_bunch_of_contractors_what_software_they/

---

## Tier 2: Worth Exploring (Score 55–74)

### Oil & Gas Safety Compliance SaaS (BasinCheck model) — Score: 73/105

Validated at $1.7–2.2K MRR (Stripe-verified) by BasinCheck. Main competitor is Excel. Enterprise EHS tools cost $500+/mo per seat — huge gap at $99–299/mo flat. OSHA compliance is mandatory not optional. Very low churn potential. Limited reach (Permian Basin / oilfield regions, not on Reddit/AppSumo). Score limited by narrow channel access and niche geography.

**Sources**: https://www.indiehackers.com/post/i-built-a-simple-safety-audit-tool-for-oil-gas-contractors-then-realized-my-main-competitor-is-excel-KhuDWyAtE6bStqAHISRb

### SaaS Subscription Cost Tracker for SMBs — Score: 72/105

2-person company discovering £847/mo in untracked SaaS subscriptions by manual review. SaaS inflation running at 12.2% (5x general inflation). Cledara exists for scale-ups; nothing for 2–20 person SMBs. $9/mo or $29 LTD. Very buildable (bank feed + recurring detection). Score limited by low ACV and low boring business score (not industry-specific). Maps to existing `saas-expense-analyzer.md`.

**Sources**: https://www.reddit.com/r/smallbusiness/comments/1rg6pym/added_up_my_saas_subscriptions_last_night_and/

### Offline Calculators / Electrician Job Site Toolkit — Score: 70/105

NEC code calculations required on every job site, often in basements with no cell service. Existing apps are built by incumbents (expensive) or generic. Paid iOS app + offline-first = clear use case. LTD at $49–79 would work well on AppSumo. Build complexity low. Score limited by AppSumo fit uncertainty and narrow category. Great standalone validation story.

**Sources**: https://news.ycombinator.com/item?id=50762439

### Marina / Boatyard Management — Score: 70/105

$9B industry, 12,000 US facilities, one aging dominant desktop platform that operators complain about at trade shows. Dockwa has $38M funding (partial coverage only). MareaOS and Naitiva are new European entrants. Four-business-type problem (property + hospitality + fuel + service) makes it complex. Score limited by high build complexity for full OS, niche audience, and unclear AppSumo fit.

**Sources**: https://aldervc.com/blog/marina-management-software-startup/

### UK Trades Compliance → US Clone — Score: 69/105

£2K MRR, 60 customers in 4 months selling compliance certificate SaaS to UK trade contractors at £19–99/mo + LTD. Key insight: mandatory legal obligations beat optional features. US equivalent: EPA 608 cert tracking for HVAC, electrical licensing compliance, gas line work certs. Very high churn resistance (legal requirement = must keep paying). Limited by niche addressable market per vertical.

**Sources**: https://www.blackhatworld.com/seo/2k-mrr-in-4-months-selling-compliance-software-to-a-niche-most-people-would-scroll-past.1816384/

### HVAC Supply-House Warranty Credits Parser — Score: 68/105

HVAC contractors receive warranty credit statements from distributors (Wesco, Ferguson, Johnstone) in PDF form and must manually reconcile them. Client-side PDF parser = no server = smart privacy play. Very early (2 HN points). Potential to expand into full HVAC back-office billing reconciliation. Limited by very narrow initial scope and minimal current validation.

**Sources**: https://news.ycombinator.com/item?id=50766762

---

## Tier 3: Weak / Pass (Score <55)

| Idea | Score | Reason for Pass |
|------|-------|-----------------|
| AI Operations OS for Home Services (full dispatch OS) | 48 | 6–12 months to MVP, requires deep integration, a16z-backed Probook is direct competition, institutional buyers |
| WorkWing per-job pricing FSM | 55 | Folds into Flat-Rate FSM micro-trades above; too similar to track separately |
| Crewbird Google LSA + FSM | 52 | Very early (HN comment thread), LSA-specific angle is a feature not a product; folds into FSM category |
| PE Roll-up Analytics Dashboard | 45 | Institutional buyers (PE firms), no LTD fit, long sales cycles, $500K+ ACV territory |
| Spanish-Language Voice-to-Invoice | 55 | Valid white space but not standalone product — an angle for existing voice tool; build complexity high |
| Conkoa AI Voice Construction | 50 | 4 HN points, Procore integration dependency limits LTD model, "dozens of companies" unverified |
| Automated Invoice Follow-Up | 65 | Heavily covered by existing shortlisted files; multiple builders at $11–18K MRR shows category crowding |
| Stormy / Homeforce AI OS for Home Services | 40 | Same as AI Ops OS — complex platform play, YC-backed competition, not LTD-friendly |
| LeadFeed Exclusive HVAC Leads | 42 | Marketing agency model, not SaaS; $25K MRR claimed but lead gen margins are thin |

---

## Top 3 Recommendations

1. **Flat-Rate FSM for Micro-Trades (TradePilot)** — The highest-scoring new idea of 2026. Per-tech pricing is the #1 pain point for every 1–5 person HVAC/plumbing/electrical shop in the country. The gap is proven, the channels are accessible, the build is scoped, and the LTD story writes itself: "Pay once. Never pay more as you hire." Score: 100/105 — Key source: https://www.reddit.com/r/HVAC/comments/1ty6tme/good_bye_service_titan/

2. **Contractor Change Order Capture** — Narrowest possible MVP with immediate ROI. Every contractor loses money on verbal "while you're here" work. Builder validated with first revenue in 3 weeks. DonePacket exists but is early. $59 LTD = "stop losing $500/job on verbal agreements." Score: 87/105 — Key source: https://www.reddit.com/r/microsaas/comments/1q19ics/i_validated_a_boring_b2b_microsaas_in_48_hours/

3. **Property Inspection Reports App** — 100+ paying customers at $3.2K MRR in 4 months by one builder with zero paid ads. The most direct validation of any new idea today. Mobile-first: photo + voice → PDF report → auto work order. r/Landlord has 600K members. Score: 84/105 — Key source: https://www.reddit.com/r/advancedentrepreneur/comments/1pne1iv/validated_a_boring_b2b_idea_in_12_hours_now_at/

---

## Deduplication Notes

- **Flat-Rate FSM for Micro-Trades** is distinct from `field-service-management.md` (which is a BI analytics layer, not an FSM tool) → new file `affordable-fsm-trades.md`
- **WorkWing** and **Crewbird** fold into the flat-rate FSM category above
- **Automated Invoice Follow-Up** already covered by `invoice-auto-followup-trades.md`, `contractor-invoice-follow-up.md` → no new file
- **Pool Service**, **Pest Control**, **Landscaping**, **Cleaning**, **Trucking TMS**, **Funeral Home**, **Vet Practice**, **AI Voice Receptionist**, **Bar Inventory** all have existing files updated via Signal History entries only
- **Auto Repair Margin Auditor** (MarginWatch) maps to `auto-repair-shop-management.md` — update that file
- **SaaS Subscription Cost Tracker** maps to `saas-expense-analyzer.md` — update that file
