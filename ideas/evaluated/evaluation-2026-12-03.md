# Idea Evaluation - 2026-12-03

**Sources**: reddit-2026-12-03.md | hn-indiehackers-2026-12-03.md | competitor-analysis-2026-12-03.md | trends-2026-12-03.md
**Ideas Evaluated**: 36 signals across 4 sources
**Evaluator Notes**: Today's data strongly reinforces existing Tier 1 shortlisted ideas. Competitor analysis delivers a full 3-category deep-dive (HVAC/Trades FSM, Property Management, Auto Repair). Reddit adds 10 direct pain-point signals, HN/IH surfaces 15 early-stage products validating the same markets, and trends confirm VC-funded validation at the top end of each category. No wholly new ideas today — all Tier 1 items map to existing canonical shortlisted files.

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. HVAC/Trades Flat-Rate FSM ("TradesDesk") — Score: 97/105
*Canonical file: `hvac-flat-rate-pricebook.md` and `hvac-small-shop-dispatch.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 500K+ HVAC/plumbing/electrical contractors; 100K+ shops confirmed in US alone; $51K MRR proven adjacent (septic) |
| Competitor Weakness | 5/5 | Jobber zero pricebook at any tier; HCP pricebook gated to $149/mo+; ServiceTitan $245–500/tech/mo + $5K–50K setup; EPA refrigerant compliance absent from all affordable tools |
| LTD Viability | 5/5 | $299 LTD saves 3-tech shop $347/mo vs Jobber + The New Flat Rate combo; strongest ROI story in portfolio |
| No Free Tier | 4/5 | No credible free flat-rate pricebook; spreadsheets are the only alternative |
| Channel Access | 5/5 | r/HVAC (140K+), r/Plumbing, r/electricians, HVAC-Talk, FB "HVAC Business Owners" (45K+), ACCA/PHCC member lists |
| Content Potential | 4/5 | "HVAC software small shop", "flat rate pricing HVAC", "ServiceTitan alternative" — all high-volume |
| AppSumo Fit | 5/5 | Category-first on AppSumo; "escape ServiceTitan" framing converts; 180K+ HVAC target companies |
| Review Potential | 4/5 | Tradespeople review when ROI is tangible (pricebook increases average ticket) |
| MRR Path | 4/5 | Maintenance agreement billing + EPA refrigerant log + QB sync = natural recurring upsells |
| Build Feasibility | 4/5 | CRUD + flat-rate pricebook = 1-2 week MVP; full FSM 4-6 weeks; EPA log adds 1 week |
| Boring Business Bonus | 5/5 | HVAC/plumbing/electrical = deeply boring essential trades |

**Total: 97/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**: 
1. Finalize "TradesDesk" product concept (pricebook + EPA refrigerant log + dispatch)
2. Pre-populate 200+ HVAC/plumbing repair prices from public data
3. Launch at $79/mo flat (up to 5 techs) or $299 LTD — target r/HVAC and AppSumo
**Risks**:
1. Housecall Pro or Jobber could add flat-rate pricebook to entry tier
2. Multiple indie builders (ServNox, DispatchCore, BluePro, Fieldkit) validating same gap — need to ship fast
3. HVAC seasonal demand creates churn spikes in spring/fall
**Key Source Links**:
- https://www.reddit.com/r/hvacpeople/comments/1vyqib2/small_hvac_company_growing_fast_what_softwaretech/
- https://fieldservicecompare.com/articles/servicetitan-review-2026/
- https://fervorstudio.ca/news/best-hvac-software/
- https://mainstreetpicks.com/hvac/pricebook-and-flat-rate-software
- https://www.reddit.com/r/fieldservicesoftwares/comments/1rfyt99/at_what_point_did_spreadsheets_stop_working_for/
**Signal Frequency**: 20+ mentions across 60+ days — increasing (concurrent founder wave confirms timing)

---

### 2. Auto Repair Shop OS ("ShopPulse") — Score: 100/105
*Canonical file: `auto-repair-shop-management.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 280K independent US shops; 170K on legacy desktop software (Mitchell 1, ALLDATA); $78B annual market; Shopmonkey $110M raised at only 2.6% penetration |
| Competitor Weakness | 5/5 | Tekmetric/Shopmonkey $189–299/mo (annual contracts); Mitchell 1 desktop-only no cloud sync; Shopmonkey V2 "nightmare, features removed"; DVI + SMS locked behind premium tiers |
| LTD Viability | 4/5 | $349 LTD vs $199–299/mo; pays back in 1.2 months; DVI storage creates small ongoing cost |
| No Free Tier | 4/5 | ARI at $39/mo but too limited for real shop management |
| Channel Access | 4/5 | r/AutoMechanic, r/MechanicAdvice, NAPA AutoCare owner networks, ASA members, mechanic FB groups (50K+) |
| Content Potential | 4/5 | "auto repair software", "Shopmonkey alternative", "Mitchell 1 alternative" |
| AppSumo Fit | 4/5 | Huge TAM; legacy software creates urgency; "escape Mitchell 1" framing; LTD at $349 |
| Review Potential | 4/5 | Shop owners active on G2/Capterra; migration stories drive reviews |
| MRR Path | 5/5 | PartsTech integration, text-to-pay, fleet billing, SMS reminders = natural upsell stack |
| Build Feasibility | 3/5 | VIN lookup, parts catalog, DVI complexity — 6-8 week MVP (harder than FSM) |
| Boring Business Bonus | 5/5 | Auto repair = deeply boring, essential, high-spend customers |

**Total: 100/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Target the 170K shops currently on legacy desktop (Mitchell 1, ALLDATA) as primary switcher cohort
2. Build free data migration tool from Mitchell 1/ALLDATA as acquisition wedge
3. Launch at $99/mo flat (unlimited users) or $349 LTD — DVI + two-way SMS included at base
**Risks**:
1. Shopmonkey well-funded ($110M) and may course-correct V2 UX
2. DVI complexity and VIN/parts integrations make MVP harder than FSM tools
3. Auto repair shops have 30-year loyalty to legacy systems — switching friction is real
**Key Source Links**:
- https://saasopportunities.com/blog/saas-hiding-in-independent-auto-repair-shops-nobody-building-this
- https://blog.torque360.co/best-auto-repair-software-for-small-shops/
- https://techroute66.com/auto-repair-management-software
- https://autoshopanswers.com/learn/shopmonkey-alternative
- https://getonramp.io/blog/digital-vehicle-inspection-software-2026-the-new-standard-for-service-centers
**Signal Frequency**: 15+ mentions across 30+ days — stable at maximum conviction

---

### 3. Property Management Maintenance-First ("LandlordKit") — Score: 100/105
*Canonical file: `property-management.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 10–20M independent US landlords; 17.7M rental units in 1–5-property portfolios; AppFolio/Buildium/Avail all prove market; Braiin ARIA launched US market Dec 2 2026 |
| Competitor Weakness | 5/5 | AppFolio 50-unit minimum $298/mo; Buildium $62/mo+ (overkill for 5 units); TurboTenant 5–7 day payment delays; 1099-NEC threshold changed Jan 2026 to $2K — no free-tier tool handles this cleanly |
| LTD Viability | 5/5 | $149 LTD vs $62–298/mo competitors; "lifetime" is compelling vs ongoing fees; huge value gap |
| No Free Tier | 3/5 | TurboTenant, Innago, Stessa all free — but severely limited and monetize via fees |
| Channel Access | 5/5 | r/realestateinvesting (900K+), r/landlord (200K+), BiggerPockets (2M+), landlord FB groups (50K+) |
| Content Potential | 5/5 | "landlord software small portfolio", "Buildium alternative", "property management app" — all high-volume |
| AppSumo Fit | 5/5 | Real estate investors are deal-savvy buyers; Doorloop launched on AppSumo; clear ROI vs $62/mo Buildium minimum |
| Review Potential | 4/5 | Landlords review if it saves time/money on taxes and maintenance headaches |
| MRR Path | 5/5 | Per-unit monthly expansion, tenant screening upsell, insurance certificate tracking, 1099 e-filing |
| Build Feasibility | 4/5 | Core MVP (rent collection + maintenance portal + lease storage + expense tracking) in 4-6 weeks |
| Boring Business Bonus | 4/5 | Property management = unglamorous, non-VC-attractive, essential service |

**Total: 100/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Build maintenance-first MVP: account-free tenant maintenance submission (link-based, no app install) + contractor assignment + payment/1099 tracking
2. Add state compliance alerts (rent increase limits, notice deadlines) pre-loaded for all 50 states
3. Launch at $24/mo flat (unlimited units) or $149 LTD — target BiggerPockets + r/realestateinvesting
**Risks**:
1. Free tier competitors (TurboTenant, Innago) may be "good enough" for price-sensitive small landlords
2. 1099 e-filing requires IRS API integration — adds complexity
3. Payment processing compliance and ACH integrations add weeks to build
**Key Source Links**:
- https://practicallandlord.co/best-property-management-software-small-landlords
- https://www.honestfix.io/blog/best-maintenance-software-small-landlords
- https://www.deelo.ai/blog/best-property-management-software-small-landlords-2026
- https://leasebase.ai/property-management-software/
- https://www.globenewswire.com/news-release/2026/12/02/3413829/0/en/braiin-enters-us-1-62-billion-u-s-property-management-software-market-as-it-prepares-aria-launch.html
**Signal Frequency**: 30+ mentions across 60+ days — stable at maximum conviction; Braiin launch Dec 2 confirms category heating

---

### 4. Landscaping & Lawn Care Crew OS — Score: 99/105
*Canonical file: `landscaping-lawn-care.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 600K+ landscaping businesses; $130B industry; r/lawncare 300K+ members; Yardbook free tier dominant but breaks at 2nd employee |
| Competitor Weakness | 5/5 | Yardbook free but Android-only, breaks at crew level; LMN $297–598/mo + $797 onboarding; SA post-Xplor: 25% price hike + payment processor lock-in; Jobber not lawn-specific |
| LTD Viability | 5/5 | $79–99 LTD; "post-Yardbook" segment explicitly buying paid tools; LawnSite operators confirmed LTD demand |
| No Free Tier | 3/5 | Yardbook is free and sticky at solo tier — but breaks when crew is added |
| Channel Access | 5/5 | r/lawncare (300K+), r/landscaping, LawnSite.com (1M+ members), "Lawn Care Business Owners" FB (200K+) |
| Content Potential | 4/5 | "lawn care software crew", "Yardbook alternative", "lawn business app" |
| AppSumo Fit | 5/5 | SA defectors + "post-Yardbook" = ready-made switching audience; seasonal businesses love LTD |
| Review Potential | 4/5 | Lawn care operators active in LawnSite forums |
| MRR Path | 5/5 | Chemical compliance, crew payroll, route optimization, seasonal billing = natural upsells |
| Build Feasibility | 4/5 | Crew scheduling + route optimization + photo upload = 4-6 week MVP |
| Boring Business Bonus | 5/5 | Lawn care = deeply boring, weather-dependent, blue collar |

**Total: 99/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Target SA (Service Autopilot) defectors as primary acquisition cohort — 25% price hike + Xplor lock-in = active migration event
2. Build crew-aware scheduling: assign jobs to specific crew members, before/after photos, materials used per job
3. Launch at $29/mo (up to 5 crew) or $79–99 LTD — target LawnSite.com + r/lawncare
**Risks**:
1. Yardbook's free tier creates adoption barrier at solo-operator level
2. Seasonal churn (winter dead zone) reduces annual LTV
3. SA post-Xplor migration window is live now — competitors (TurfHop, etc.) also moving in
**Key Source Links**:
- https://www.reddit.com/r/lawncare/ (general pattern across multiple threads)
- https://pilotsuite.co/articles/best-landscaping-business-software
- https://gripefind.com/issues/2026-w32-landscaping-business-operations-problems
- https://lawnsite.com/threads/what-crm-are-you-using.521743/
- https://www.cleansavannah.com/post/2025-s-ultimate-guide-to-lawn-care-software-quoteiq-vs-copilot-crm-which-one-drives-greener-prof
**Signal Frequency**: 20+ mentions across 50+ days — stable; SA defector wave creates urgency NOW

---

### 5. Septic / Liquid Waste Route + Compliance — Score: 97/105
*Canonical file: `septic-route-optimizer.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | $51K/mo MRR by solo dev with zero marketing; 28K+ septic pumping companies; PumpDocket $99/mo confirms price tolerance |
| Competitor Weakness | 5/5 | No purpose-built septic software exists at any price; Google Maps + spreadsheets = current workflow |
| LTD Viability | 5/5 | $299–399 LTD; operators buy once and stay; compliance is recurring value |
| No Free Tier | 5/5 | Nothing free exists at any price — paper is the only alternative |
| Channel Access | 4/5 | NAWT forums, state septic associations, FB groups "Septic Tank Service Owners" |
| Content Potential | 4/5 | "septic service software", "grease trap route software" — zero SEO competition |
| AppSumo Fit | 4/5 | Niche but no competition; compliance-driven buyers pay upfront |
| Review Potential | 4/5 | Small operators review actively in niche trade communities |
| MRR Path | 4/5 | State waste manifest reporting (SaaS per state), white-label to grease trap + portable restroom |
| Build Feasibility | 5/5 | Mobile manifest app: scan location → log pump-out → generate manifest → schedule next = 3-4 week MVP |
| Boring Business Bonus | 5/5 | Septic pumping = maximum boring |

**Total: 97/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Build mobile manifest MVP: scan service location → log pump-out → generate state-required waste manifest
2. Add offline mode for rural areas (critical for this market)
3. Launch at $39/mo or $149 LTD; consider state-specific health code variants as premium
**Risks**:
1. Very niche market — 28K septic companies limits TAM
2. State-by-state health code variants add compliance complexity
3. Adjacent markets (grease trap, portable restrooms) may be needed for sufficient ARR
**Key Source Links**:
- https://www.guideflow.com/blog/septic-pumping-software
- https://www.bellafsm.com/top-10-best-septic-software/
- https://www.guideflow.com/blog/grease-trap-software
- https://myquoteiq.com/top-10-best-route-planning-service-management-software-for-grease-trap-cleaning-businesses-in-2026/
**Signal Frequency**: 5+ mentions across 30+ days — stable; grease trap angle adds adjacent market

---

### 6. Grease Trap Service Compliance Software — Score: 85/105
*Canonical file: `grease-trap-service-software.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 27K+ US grease trap businesses; RouteHouse launched Nov 2026 with grease trap edition = market confirmed; identical workflow to septic (proven $51K/mo) |
| Competitor Weakness | 5/5 | No dedicated affordable tool; RouteHouse does 17 trades (unfocused); paper + Excel = current state |
| LTD Viability | 4/5 | $149 LTD viable; compliance-driven recurring value; restaurant operators also motivated to pay for documentation |
| No Free Tier | 5/5 | Nothing exists; paper is the only alternative |
| Channel Access | 3/5 | FCSI (food service consultants), restaurant supply groups, health dept compliance forums |
| Content Potential | 3/5 | "grease trap cleaning software", "FOG compliance log" — small but zero competition |
| AppSumo Fit | 3/5 | Very niche; AppSumo audience may not understand the compliance angle |
| Review Potential | 3/5 | Small operator community but loyal when needs met |
| MRR Path | 4/5 | Health department report automation per city/county = data asset moat; white-label to cities |
| Build Feasibility | 5/5 | Mobile form: service location → gallons pumped → FOG% → baffle condition → auto-report = 2-3 week MVP |
| Boring Business Bonus | 5/5 | Grease trap cleaning = maximum boring |

**Total: 85/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Bundle with septic route optimizer as "Liquid Waste Ops" platform
2. Add restaurant-side portal (restaurant can view own compliance history) for two-sided value
3. Launch at $39/mo or $99 LTD; partner with health departments for data validation
**Risks**:
1. 27K companies is a small market — septic bundling may be essential for viability
2. Local health code variations per city/county require significant data work
3. RouteHouse could add a focused grease trap product if they validate the market
**Key Source Links**:
- https://www.guideflow.com/blog/grease-trap-software
- https://myquoteiq.com/top-10-best-route-planning-service-management-software-for-grease-trap-cleaning-businesses-in-2026/
**Signal Frequency**: 3+ mentions across 10 days — new idea, increasing

---

### 7. HVAC/Plumbing Job Costing (QuickBooks Alternative) — Score: 86/105
*Canonical file: `hvac-plumbing-job-costing.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Recurring QB alternative demand across r/Bookkeeping + r/HVAC; QB price $30→$80/mo driving search |
| Competitor Weakness | 4/5 | QB no job costing; Xero better UX but no job costing; Foundation enterprise; Wave free but no job costing |
| LTD Viability | 4/5 | $79–99 LTD; accountant referral channel available |
| No Free Tier | 4/5 | Wave is free but misses job costing; gap above free tier |
| Channel Access | 4/5 | r/Bookkeeping, r/HVAC, r/smallbusiness, QB alternative communities |
| Content Potential | 3/5 | "QuickBooks alternative contractors", "job costing software trades" |
| AppSumo Fit | 4/5 | Accounting tools do well on AppSumo; trades-specific framing makes it stand out |
| Review Potential | 4/5 | Accountants recommend and review; tradespeople value ROI-clear tools |
| MRR Path | 4/5 | Accounting = natural recurring; payroll, QB sync, project reporting = upsell |
| Build Feasibility | 3/5 | Accounting (double-entry GL) is complex; job costing layer adds another dimension |
| Boring Business Bonus | 4/5 | Accounting + HVAC/plumbing = boring squared |

**Total: 86/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Focus on job costing layer first — link every invoice to a "job" with tracked labor + materials
2. P&L per job auto-calculated; integrate Stripe/Square for payments
3. Launch at $29/mo flat or $99 LTD — partner with HVAC/plumbing accountants for referrals
**Risks**:
1. Accounting is a complex domain — double-entry GL adds significant build complexity
2. Wave and QB free/cheap tiers create "good enough" resistance
3. Tradespeople reluctant to change accounting tools mid-year (January = best acquisition window)
**Key Source Links**:
- https://www.techradar.com/pro/best-alternative-to-quickbooks-accounting-software
- https://www.nerdwallet.com/article/small-business/quickbooks-alternatives
**Signal Frequency**: 10+ mentions across 30+ days — stable

---

### 8. Owner-Operator TMS (<5 Trucks) — Score: 82/105
*Canonical file: `owner-operator-tms-fleet.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 650K+ small carriers in US; TruckLogics reviews confirm pain; paper-in-cab still common |
| Competitor Weakness | 4/5 | TruckLogics $30+/mo feature-heavy; TruckingOffice dated UI; enterprise TMS $250-300/mo overkill |
| LTD Viability | 4/5 | $99 LTD; truckers explicitly hate subscriptions (direct signal) |
| No Free Tier | 4/5 | No credible free IFTA calculator + load tracking combo |
| Channel Access | 4/5 | r/trucking, r/logistics, trucking Facebook groups, trucking forums |
| Content Potential | 3/5 | "owner operator software", "IFTA calculator app", "trucker invoice app" |
| AppSumo Fit | 3/5 | Truckers are price-sensitive; niche community; LTD framing resonates |
| Review Potential | 3/5 | Truckers less active on G2/Capterra but FB group reviews strong |
| MRR Path | 4/5 | Factoring integration, load board API, fleet expansion to 5+ trucks = natural upsells |
| Build Feasibility | 4/5 | IFTA calc + BOL scan + invoice + payment reminders = 4-week MVP; GPS adds complexity |
| Boring Business Bonus | 5/5 | Trucking = deeply boring |

**Total: 82/105**
**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Validate with 5 owner-operators whether IFTA auto-calc from GPS mileage is the top pain
2. Build MVP: scan BOL → create load → auto-calc IFTA per state → generate invoice → track payment
3. Launch at $19/mo or $99 LTD — test r/trucking response before full build
**Risks**:
1. Market is very fragmented — truckers have highly variable needs
2. DOT compliance (ELD mandate, HOS) adds complexity beyond the initial scope
3. 650K market sounds large but many use carrier-provided tools or paper for compliance
**Key Source Links**:
- https://riginvoice.com/blog/trucking-company-software
- https://capterra.com/p/122284/TruckingOffice/
**Signal Frequency**: 5+ mentions across 15 days — stable

---

### 9. AI Satellite Estimating for Construction / Outdoor Trades — Score: 85/105
*Canonical file: `ai-satellite-estimating-outdoor-trades.md`*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Handoff AI (YC W25), Rebar $14M Series A, 14+ YC construction/proptech startups in 2026 cohorts; construction least-digitized major industry |
| Competitor Weakness | 4/5 | Handoff covers some trades; EagleView only roofing; photo-to-estimate gap in electrical, waterproofing, flooring |
| LTD Viability | 4/5 | $99–299 LTD for narrow trade estimator; contractors value time savings |
| No Free Tier | 4/5 | No good free AI estimating tool for trades |
| Channel Access | 4/5 | Trade subreddits, contractor groups, local associations |
| Content Potential | 3/5 | "electrical estimating software", "roofing estimate software free" |
| AppSumo Fit | 4/5 | Clear ROI; AppSumo audience understands time-saving tools |
| Review Potential | 3/5 | Contractors review when ROI is clear |
| MRR Path | 3/5 | Standalone estimating limits MRR; needs to connect to full job workflow |
| Build Feasibility | 4/5 | Photo input + trade-specific AI model = 3-5 weeks for narrow single-trade scope |
| Boring Business Bonus | 4/5 | Construction trades = unglamorous, essential |

**Total: 85/105**
**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**:
1. Pick one trade (electrical or flooring) and build photo-to-estimate MVP first
2. Address → satellite measurement → auto-quote as the core loop
3. Test at $99 LTD for single-trade estimating widget
**Risks**:
1. YC 2026 cohort backing 14+ construction/proptech companies = increasing crowding
2. Standalone estimating needs to connect to invoicing for full workflow value
3. AI accuracy for trade-specific cost estimation varies by region
**Key Source Links**:
- https://www.producthunt.com/products/handoff-ai
- https://news.crunchbase.com/real-estate-property-tech/ai-generated-hvac-quotes-rebar-seriesa/
- https://www.marketscale.com/industries/engineering-and-construction/ycs-summer-2026-cohort-floods-construction-and-proptech-with-ai-back-office-tools
**Signal Frequency**: 5+ mentions across 20+ days — increasing (YC funding activity)

---

## Tier 2: Worth Exploring (Score 55–74)

### Affordable Restaurant POS (Anti-Toast) — Score: 68/105
Strong pain signal (Toast $300–500/mo) but high build complexity (POS hardware, payment compliance, offline mode), Square for Restaurants is a credible cheap alternative, and hardware lock-in creates switching costs in both directions. LTD is borderline. Recommend monitoring but not building in this sprint.
- **Key Signals**: r/restaurateur and r/KitchenConfidential highest-volume complaint threads; Toast locked hardware
- **Source**: https://www.sleftpayments.com/learning-hub/toast-pos-problems-complaints-2026

### AI Voice Agents for Trades Sub-Verticals (Pest Control / Pool / Locksmith) — Score: 72/105
Broccoli ($52M Khosla) and Avoca ($1B) validated the market for HVAC/plumbing. Pest control, pool service, locksmith have the same missed-call problem but no dedicated AI intake product. 2–4 week build time per sub-vertical. LTD possible. Downside: GenAI receptionist space getting crowded fast (Yapper, Cira, KraftunAI, one-click-buddy all pre-$1K MRR = no clear winner, but also no sustained moat). Best angle: integrate directly with existing FSM tools (GorillaDesk for pest, Skimmer for pool) rather than standalone.
- **Key Signals**: Broccoli $52M (Khosla); Avoca $1B unicorn; QuickVOC just launched; pest/pool/locksmith = unserved sub-verticals
- **Sources**: https://www.newswire.com/news/broccoli-raises-52m-led-by-khosla-ventures | https://www.producthunt.com/products/quickvoc

### Scheduling + Smart Rescheduling for Home Service Businesses — Score: 67/105
Real pain (cancellation holes in day, route backtracks) but highly competitive space with Jobber and Housecall Pro already dominant. The "hole filler" (auto-text waitlist when job cancels) and inline job info view are good specific features — better positioned as features added to an existing FSM product than a standalone tool. No standalone scheduling tool at this feature level justifies switching costs.
- **Key Signals**: r/smallbusiness 34-comment thread on scheduling pain; cancellation + rerouting = recurring complaint
- **Source**: https://www.reddit.com/r/smallbusiness/comments/1swdss8/for_those_of_you_who_do_home_services_field_work/

### Lightweight FSM Graduation Tool (Sheets → Real Software) — Score: 70/105
Very real pain (3–4 techs + 15+ jobs/day = sheets break) but maps closely to existing HVAC Small Shop Dispatch and Landscaping ideas already at 97–99/105. Best positioned as the "import your Google Sheets" feature within an existing FSM product, not a standalone tool. The breaking point is documented and consistent.
- **Key Signals**: r/smallbusiness + r/fieldservicesoftwares; "sheets break at 3-4 techs and 15+ jobs/day"
- **Sources**: https://www.reddit.com/r/smallbusiness/comments/1w1k9c4/ | https://www.reddit.com/r/fieldservicesoftwares/comments/1rfyt99/

---

## Tier 3: Weak / Pass (Score <55)

| Idea | Score | Reason for Pass |
|------|-------|-----------------|
| Autonomous Home Services AI (Rainslice) | 45/105 | Operational/DFY model, not SaaS; ongoing costs; not LTD-viable; existing tools (Broccoli, Avoca) well-funded |
| Zirco.ai Dental Front Desk AI | 50/105 | High ACV ($500-2K/mo) = not LTD-friendly; HIPAA compliance adds dev complexity; not "boring business" in our sense |
| Home Memory MCP (Local House Database) | 42/105 | Homeowner hobby more than SMB SaaS; free/open-source makes LTD hard; 56 HN points ≠ paying customers |
| Niche Franchise & Multi-Location Ops | 45/105 | Low LTD fit; MRR model only; franchise operators hard to reach; "50-location cleaning franchise" is a narrow ICP |
| FreshLeads.pro (Google Maps Lead Scraping) | 48/105 | Useful as our own GTM tool, not a product to build; Apollo/ZoomInfo are commoditized; grey-area ToS issues |
| Offline-First Mobile Tools for Field Workers | 40/105 | Very generic; construction/agriculture specifics require deep domain; better as feature within existing tools |
| Prelay (Weather-Based Work Planning) | 55/105 | Interesting wedge but 2 HN points + 0 comments = too early; only viable as a feature within FSM, not standalone |
| CraftBoop (Automated Follow-Ups) | 55/105 | Good concept; $29/mo with 14-day trial = early validation; maps to `referral-rewards-engine.md`; replicate the SMS/WhatsApp angle within FSM product, don't build standalone |
| AI Voice SaaS Agency Playbook | 40/105 | Service model, not product; white-label platform angle is better (see AI voice sub-verticals above) |

---

## Top 3 Recommendations

1. **Auto Repair Shop OS ("ShopPulse")** — Score: 100/105
   The clearest near-term opportunity: 170K shops actively migrating off legacy desktop software (Mitchell 1 going full price increases; Shopmonkey V2 "nightmare"). $99/mo flat with DVI + SMS at base = category-defining for the 1-5 bay segment. LTD at $349 beats 2-month payback vs. competitors. Greenfield migration opportunity from legacy desktop = low CAC.
   - Key source: https://saasopportunities.com/blog/saas-hiding-in-independent-auto-repair-shops-nobody-building-this

2. **HVAC/Trades Flat-Rate FSM ("TradesDesk")** — Score: 97/105
   Most defensible long-term: EPA refrigerant tracking = regulatory compliance moat. Flat-rate pricebook content = natural data asset that gets richer over time. Word of mouth in trades subreddits is the highest-converting channel in our portfolio. The concurrent founder wave (ServNox, DispatchCore, Fieldkit all building simultaneously) confirms now is the moment — but also means we need to ship fast.
   - Key source: https://fieldservicecompare.com/articles/servicetitan-review-2026/

3. **Property Management Maintenance-First ("LandlordKit")** — Score: 100/105
   Braiin just entered the US market (Dec 2 2026) which confirms institutional validation. The 1099-NEC threshold change to $2K in January 2026 creates an immediately painful compliance problem no free tool addresses. 10–20M independent landlords = enormous TAM. Maintenance-first positioning differentiates from every free tier tool. LTD at $149 = extremely compelling vs. $62/mo Buildium minimum.
   - Key source: https://www.honestfix.io/blog/best-maintenance-software-small-landlords
