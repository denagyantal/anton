# Idea Evaluation — 2026-12-14

**Sources**: reddit-2026-12-14, hn-indiehackers-2026-12-14, competitor-analysis-2026-12-14, trends-2026-12-14
**Total ideas evaluated**: 28 distinct signals across 4 sources
**Deduplication**: 27 signals mapped to 11 existing shortlisted files (updated); 1 new Tier 1 file created (`str-airbnb-bookkeeping.md`)

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. Auto Repair Shop Management — Score: 100/105
*(Existing file: `auto-repair-shop-management.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 190K+ US shops; Shopmonkey, Tekmetric, AutoLeap all funded = market validated |
| Competitor Weakness | 5/5 | Shopmonkey "gone to handwritten tickets"; two AI-native entrants launched Dec 2026 (Autograff ShopOS Oct 7, Klipboard Autowork Dec 8) = market is ripe, no dominant affordable winner yet |
| LTD Viability | 4/5 | $129-199 LTD — $39-179/mo dead zone confirmed; Shopmonkey exodus crowd actively looking NOW |
| No Free Tier | 4/5 | ARI is near-free but too basic; meaningful free tier absent |
| Channel Access | 4/5 | r/mechanics (AutoShopOwner.com 100K+), FB groups, NAPA AutoCare network |
| Content Potential | 4/5 | "Shopmonkey alternative", "auto repair software under $100" |
| AppSumo Fit | 4/5 | No mainstream auto repair tool on AppSumo = first-mover |
| Review Potential | 4/5 | Shop owners active on G2/Capterra |
| MRR Path | 5/5 | DVI storage, parts ordering, labor guide add-ons |
| Build Feasibility | 3/5 | VIN lookup, parts catalog, DVI = real complexity; 6-8 weeks |
| Boring Business Bonus | 5/5 | Auto repair is deeply boring, non-VC-funded |

**Verdict**: BUILD
**Decision Status**: BUILDING — see `ideas/decisions.md`
**Next Steps**: Two AI-native entrants (Autograff, Klipboard) launched within 60 days = market timing is right now. Focus on the $39-$179/mo dead zone with per-shop flat pricing. Ship before these entrants build momentum.
**Risks**: (1) Rising AI-native competition (Autograff ShopOS, Klipboard Autowork both launched Q4 2026) — time pressure, (2) Parts catalog API integrations add scope, (3) Mitchell 1 / ALLDATA have dealer channel leverage
**Key Source Links**:
- https://www.capterra.com/p/169022/Shopmonkey/reviews/
- https://www.autoshopowner.com/forums/topic/20599
- https://www.tirereview.com/klipboard-autowork-ai-shop-management-platform/
- https://www.prnewswire.com/news-releases/autograff-launches-shopos-an-auto-repair-shop-management-system-with-ai-built-in-302900680.html
- https://bookingautomotive.com/auto-repair-shop-software/for-small-shops
**Signal Frequency**: 10+ mentions across 4+ days — strong and urgent

---

### 2. Property Management for Small Landlords — Score: 100/105
*(Existing file: `property-management.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 20M+ individual US landlords; $26.55B→$52.21B PM software market |
| Competitor Weakness | 5/5 | Avail $131→$522/mo (8-year user); Buildium unauthorized tenant SMS; TenantCloud ACH dispute no recourse |
| LTD Viability | 5/5 | $79 LTD (up to 20 units) — DoorLoop precedent on AppSumo |
| No Free Tier | 3/5 | TurboTenant, Innago, Stessa all have free tiers |
| Channel Access | 5/5 | r/Landlord (200K+), BiggerPockets (2M+), r/realestateinvesting |
| Content Potential | 5/5 | "landlord software for small landlords", "Avail alternative" |
| AppSumo Fit | 5/5 | Landlord software STILL ABSENT from AppSumo catalog = first-mover opportunity |
| Review Potential | 4/5 | Landlords will review if maintenance tracking saves time |
| MRR Path | 5/5 | Per-unit subscription; portfolio growth = natural upsell |
| Build Feasibility | 4/5 | Core MVP (tenant portal + maintenance loop + rent collection) in 4–6 weeks |
| Boring Business Bonus | 4/5 | Unglamorous property management — VCs ignore small landlord segment |

**Verdict**: BUILD
**Decision Status**: BUILDING — see `ideas/decisions.md`
**Next Steps**: Competitor analysis confirms the LandlordLoop gap: tenant submits with photos → vendor SMS dispatch → auto status updates → photo proof of completion → Schedule E export. Build this loop first.
**Risks**: (1) Payment processing complexity (Stripe for rent collection has KYC requirements), (2) Free tier incumbents (TurboTenant, Innago) will resist paid alternatives, (3) Legal/lease compliance varies by state
**Key Source Links**:
- https://www.reddit.com/r/realestateinvesting/comments/1gpopdc/avail_price_increase/
- https://www.mrlandlord.com/landlordforum/display.php?id=14746757
- https://www.capterra.com/p/147659/Turbo-Tenant/reviews/
- https://www.biggerpockets.com/forums/899/topics/1247908-small-landlords-what-are-your-top-3-pain-points-managing-properties
- https://innago.com/5-best-free-property-management-software-for-small-landlords-in-2025/
**Signal Frequency**: 10+ mentions per day for 100+ consecutive days — unwavering

---

### 3. Landscaping & Lawn Care Business OS — Score: 100/105
*(Existing file: `landscaping-lawn-care.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 600K+ US landscaping businesses; $130B+ industry |
| Competitor Weakness | 5/5 | Aspire 1% revenue model "predatory"; LMN $297/user/mo prohibitive; Crewtavo open-source AGPL-3.0 built by practitioner = price pain so intense someone self-built a full replacement |
| LTD Viability | 5/5 | $99-149 LTD compelling vs $220-550+/mo SingleOps |
| No Free Tier | 4/5 | Yardbook free but "bottlenecks past $300K revenue" |
| Channel Access | 5/5 | r/lawncare (500K+), LawnSite.com (1M+), FB "Lawn Care Business Owners" |
| Content Potential | 4/5 | Chemical compliance angle is SEO moat for licensed applicators |
| AppSumo Fit | 5/5 | No dedicated lawn-care-specific tool with route optimization on AppSumo |
| Review Potential | 4/5 | Lawn care operators active on Capterra, LawnSite |
| MRR Path | 5/5 | SA post-Xplor migration wave = captive audience for subscription conversion |
| Build Feasibility | 4/5 | Route optimization + chemical log + seasonal scheduling = 6-8 week MVP |
| Boring Business Bonus | 5/5 | Lawn care is deeply boring — VCs don't touch it |

**Verdict**: BUILD
**Decision Status**: BUILDING — see `ideas/decisions.md`
**Next Steps**: 18-person crew confirming they use 4 separate apps (CRM, estimating, scheduling, payroll) = exact ICP. CrewRoute concept: recurring job scheduling → route optimization → crew dispatch app → before/after photos → invoice with pay link → profit-per-job report. Chemical/EPA compliance log is the moat feature.
**Risks**: (1) Yardbook's free tier creates adoption barrier, (2) SA defector migration window is time-limited, (3) Chemical log compliance varies by state = ongoing legal research
**Key Source Links**:
- https://www.reddit.com/r/smallbusiness/comments/1uuzrtc/scheduling_apps_built_around_jobsprojects/
- https://www.reddit.com/r/landscaping/comments/1riirwi/those_of_you_running_your_own_landscaping_crew/
- https://news.ycombinator.com/item?id=50825833
- https://www.capterra.com/p/161544/Aspire/reviews/
- https://readybusinesssystems.com/lmn-vs-jobber-vs-service-autopilot-vs-aspire
**Signal Frequency**: 10+ mentions per day continuously — multiple confirmed migration events ongoing

---

### 4. HVAC Small Shop Dispatch & Invoicing — Score: 98/105
*(Existing file: `hvac-small-shop-dispatch.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Validated builder: $8K MRR, 89 companies at $89/mo; DispatchHawk launched cheaper alternative |
| Competitor Weakness | 5/5 | ServiceTitan "won't demo" for <30-person shops; solo electrician at $185K/yr quoted $1K+/mo; FieldEdge 2.0/5 stars Mobile |
| LTD Viability | 4/5 | $149 LTD compelling vs $398+/mo ServiceTitan floor |
| No Free Tier | 5/5 | No meaningful free tier in FSM for trades |
| Channel Access | 4/5 | r/HVAC, r/hvacpeople, Facebook "HVAC Business Owners" |
| Content Potential | 3/5 | "ServiceTitan alternative", "HVAC software small company" |
| AppSumo Fit | 4/5 | Proven: multiple FSM entrants have AppSumo-compatible pricing |
| Review Potential | 4/5 | HVAC operators leave reviews on G2 and industry forums |
| MRR Path | 5/5 | Flat-rate subscription + customer portal, GPS, pricebook add-ons |
| Build Feasibility | 4/5 | Drag-drop dispatch, tech mobile app, same-day invoicing = 4-6 weeks |
| Boring Business Bonus | 5/5 | HVAC is as boring as it gets |

**Verdict**: BUILD
**Decision Status**: BUILDING — see `ideas/decisions.md`
**Next Steps**: HN shows WorkWing's per-job pricing model is differentiating. Validated builder at $8K MRR (89 companies × $89/mo). Focus on ultra-tight 1-5 tech segment: drag-drop schedule board, tech mobile app with job details + customer history, same-day invoicing. No feature creep.
**Risks**: (1) Multiple VC-backed entrants (Rebar $14M, Drillbit $4.4M, Avoca $1B for AI layer), (2) ServiceTitan actively blocking small shops means they don't want you as competition, (3) Feature creep risk building toward ServiceTitan
**Key Source Links**:
- https://www.reddit.com/r/HowToEntrepreneur/comments/1u9gxe1/what_is_the_best_service_company_software_that_i/
- https://servicetitan.pissedconsumer.com/complaints/RT-P.html
- https://connecteam.com/reviews/fieldedge/
- https://www.reddit.com/r/msp/comments/1s3y6x4/we_open_sourced_our_smb_business_platform_agpl/
- https://workwing.io
**Signal Frequency**: 8+ mentions per day — consistent trades FSM signal for months

---

### 5. Invoice Auto-Follow-Up for Trades — Score: 94/105
*(Existing file: `invoice-auto-followup-trades.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | $18K MRR validated independently; $47K in uncollected receivables from one plumber = mass market pain |
| Competitor Weakness | 5/5 | Jobber buries this in $199/mo Grow plan; Clawbolt open-source (Mozilla.ai) leaves commercial opportunity wide open |
| LTD Viability | 5/5 | $59-79 LTD — classic AppSumo product, easy to explain |
| No Free Tier | 4/5 | No free alternatives doing SMS+email automated dunning |
| Channel Access | 5/5 | r/sweatystartup (500K+), r/HVAC, FB "Sweaty Startup Community" |
| Content Potential | 4/5 | "recover unpaid invoices contractors", "invoice follow-up software" |
| AppSumo Fit | 5/5 | Perfect: narrow scope, clear ROI story ("$47K recovery"), strong demo |
| Review Potential | 3/5 | Tradespeople will review if it recovers real money |
| MRR Path | 5/5 | Jobber/HCP/QB integrations as upsell; SMS volume-based pricing |
| Build Feasibility | 5/5 | SMS + email sequences + Stripe "pay now" link = 2-week MVP |
| Boring Business Bonus | 5/5 | Plumbers, HVAC techs, cleaners = deeply boring |

**Verdict**: BUILD
**Decision Status**: BUILDING — see `ideas/decisions.md`
**Next Steps**: Clawbolt (Mozilla.ai open-source) validates the "proactive rather than reactive" follow-up angle. UK builder independently building confirms global demand. Build "ChaseIt" standalone: Day 7/14/30 sequences + "Pay Now" SMS link + trades-specific tone templates + recovery calculator on landing page.
**Risks**: (1) DunningOS and OwePilot launched in same 90-day window = market heating, (2) Jobber/HCP could add this feature as a quick update, (3) SMS regulations vary by jurisdiction
**Key Source Links**:
- https://www.reddit.com/r/SaaS/comments/1s19sc9/i_built_a_boring_saas_that_solves_one_small/
- https://www.reddit.com/r/sweatystartup/comments/1ho5jv8/tradespeople_deserve_better_admin_tools_so_i/
- https://github.com/mozilla-ai/clawbolt
- https://news.ycombinator.com/item?id=47545485
**Signal Frequency**: 5+ mentions per week — increasing

---

### 6. Mobile Pet Grooming Business Management — Score: 91/105
*(Existing file: `pet-grooming.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Profitable no-code build (mobile grooming); MoeGo $59-129/mo validates market |
| Competitor Weakness | 4/5 | Square too rigid; Acuity team hated on mobile; dev quoted $12K for MVP = no affordable specialist tool |
| LTD Viability | 5/5 | $69 LTD replaces $59-129/mo MoeGo or 3+ separate tools |
| No Free Tier | 3/5 | Square Appointments free tier (zero pet features) |
| Channel Access | 5/5 | FB groups massive (145K+ combined); Instagram-friendly; SuperZoo conference |
| Content Potential | 4/5 | "mobile pet grooming software", "dog grooming booking app" |
| AppSumo Fit | 4/5 | Pet industry LTD buyers are deal-conscious |
| Review Potential | 3/5 | Groomers will review; smaller community vs trades |
| MRR Path | 4/5 | Multi-van expansion, boarding module, SMS credit upsell |
| Build Feasibility | 4/5 | Per-pet profiles + multi-van scheduling + mobile = 4-6 weeks |
| Boring Business Bonus | 4/5 | Pet grooming is unglamorous professional service — VCs ignore it |

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Validated no-code builder running 6 vans + 4 groomers proves multi-van route scheduling + per-pet medical notes are MVP requirements. Build breed-aware scheduling + multi-van dispatch + "your pet is ready" notification + before/after photo sharing. Mobile-first.
**Risks**: (1) MoeGo has momentum and broader feature set, (2) Limited MRR ceiling vs trades tools (groomers have lower revenue per client), (3) Some mobile grooming markets seasonal
**Key Source Links**:
- https://www.reddit.com/r/microsaas/comments/1pi9il3/i_built_a_niche_doggrooming_app_with_no_coding/
- https://www.moego.pet/
- https://www.softwareadvice.com/pet-grooming/
- https://www.animalo.com/blog/pet-grooming-software-ultimate-2026-guide-for-salons
**Signal Frequency**: 2 mentions this week (mobile grooming + general pet grooming) — stable

---

### 7. QuickBooks Replacement / Simple Small Business Accounting — Score: 90/105
*(Existing file: `small-business-accounting.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | QBO Self-Employed discontinued (forced migration event); "Nummo" entrant got traction fixing autocategorization |
| Competitor Weakness | 5/5 | QBO "autocategorization is unhinged"; $976/yr for a solo business owner; Wave free but limited reports |
| LTD Viability | 4/5 | $99-199 LTD — strong AppSumo precedent (Invoicely, Invoice Ninja) |
| No Free Tier | 2/5 | Wave free; QBO still has cheaper tiers |
| Channel Access | 5/5 | r/QuickBooks (500K+), r/smallbusiness, r/Bookkeeping |
| Content Potential | 4/5 | "QBO alternative", "simple accounting software small business" |
| AppSumo Fit | 4/5 | Accounting tools consistently perform on AppSumo |
| Review Potential | 4/5 | Business owners will review if it simplifies tax prep |
| MRR Path | 4/5 | Payroll add-on, accountant collaboration, bank sync upgrades |
| Build Feasibility | 3/5 | Double-entry accounting with reconciliation = 10-16 week MVP |
| Boring Business Bonus | 3/5 | Small business accounting = moderately boring, not deep trades-specific |

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Next Steps**: QBO Self-Employed discontinued → forced migration event NOW. "Nummo" is gaining traction specifically on autocategorization fix. Mobile-first with 3 screens: Cashflow, Profitability, Tax Ready. No chart-of-accounts visible to user. QBO data import = migration hook.
**Risks**: (1) Build complexity — 10-16 week MVP; math errors are business-critical, (2) Wave's free tier creates pricing pressure, (3) Intuit's accountant partner channels = distribution lock
**Key Source Links**:
- https://www.reddit.com/r/smallbusiness/comments/1tlk34s/anyone_else_feel_like_accounting_software_is_way/
- https://www.reddit.com/r/smallbusiness/comments/1rdrkoz/bookkeeping_alternatives_now_that_qb_self/
- https://www.reddit.com/r/Bookkeeping/comments/1tczezx/everyone_hates_qbo_but_what_are_the_alternatives/
- https://www.reddit.com/r/smallbusiness/comments/1psailn/fed_up_with_qbo_whats_the_replacement/
**Signal Frequency**: 5+ thread mentions per week — consistent and growing as QBO degrades

---

### 8. Google LSA-Native CRM for HVAC/Plumbing — Score: 85/105
*(Existing file: `google-lsa-trades-crm.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Crewbird founder: carpet cleaning company 3x ROAS with LSA-native CRM — real validation |
| Competitor Weakness | 5/5 | Zero CRMs natively integrate with Google LSA today — unique gap confirmed by HN thread |
| LTD Viability | 3/5 | $299-499 LTD — higher complexity = higher price point |
| No Free Tier | 4/5 | No free CRM with LSA integration exists |
| Channel Access | 4/5 | r/HVAC, r/ContractorsUS, ACCA/PHCC member comms |
| Content Potential | 4/5 | "Google LSA tracking for HVAC", "how to track Google Local Service Ads ROI" |
| AppSumo Fit | 5/5 | Perfect AppSumo product: clear ROI story, easy demo |
| Review Potential | 3/5 | HVAC shops active on G2 |
| MRR Path | 5/5 | CRM + ongoing LSA reporting + FSM integration = strong recurring |
| Build Feasibility | 3/5 | Google LSA API + Jobber/HCP integration + HVAC-specific dispatch logic — 6-8 weeks |
| Boring Business Bonus | 5/5 | HVAC is deeply boring blue-collar |

**Verdict**: EXPLORE FURTHER → BUILD
**Decision Status**: NEW
**Next Steps**: Crewbird is building this, but they're a one-person operation post-HN thread. Time pressure. Build the standalone "LSA attribution dashboard" as fastest wedge: webhook from Google LSA call → auto-create lead in Jobber → track job outcome → report ROAS. Charge $49-99/mo.
**Risks**: (1) Crewbird is actively building — time-to-market competition, (2) Google API access and policy changes could break core functionality, (3) Requires deep HVAC-specific channels (not generic SaaS forums)
**Key Source Links**:
- https://news.ycombinator.com/item?id=50418273
- https://getcrewbird.com/
**Signal Frequency**: 3+ mentions per week — relatively new, increasing

---

### 9. CPA Tax Document Collection Portal — Score: 83/105
*(Existing file: `cpa-tax-document-portal.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Builder validated $8.5K revenue in 14 months from zero; second builder at $3K+ MRR independently |
| Competitor Weakness | 4/5 | TaxDome $400+/yr is massive overkill for 1-3 accountant shops; SmartVault expensive |
| LTD Viability | 5/5 | $99 LTD (single firm, unlimited clients) — January tax season timing is perfect |
| No Free Tier | 4/5 | No decent free alternatives; Dropbox/Google Drive isn't purpose-built |
| Channel Access | 4/5 | r/taxpros, FB "CPA Practice Management", "Small CPA Firm Owners" |
| Content Potential | 3/5 | "tax document portal small firm", "W-2 collection software CPA" |
| AppSumo Fit | 4/5 | Seasonal tool — January launch on AppSumo before crunch = perfect timing |
| Review Potential | 4/5 | CPAs actively review practice management tools |
| MRR Path | 3/5 | Annual billing aligned with tax season; e-signature and secure messaging upsells |
| Build Feasibility | 5/5 | Checklist + file upload = standard web CRUD; 2-3 week MVP |
| Boring Business Bonus | 4/5 | Accounting/CPA practice = unsexy, stable |

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Tax season is approaching NOW (January 2027 is weeks away). Build the core MVP immediately: accountant creates checklist → magic link to client → client uploads to labeled slots → accountant notified when complete. Launch on AppSumo with January timing story.
**Risks**: (1) Seasonal business model — most revenue Jan-April, (2) TaxDome has brand recognition in the space, (3) Needs to handle various file types reliably (corrupted PDFs are a complaint)
**Key Source Links**:
- https://www.reddit.com/r/microsaas/comments/1u38pi1/sharing_how_i_went_from_0_to_85k_in_revenue_in_14/
**Signal Frequency**: 3+ mentions — consistently validated, urgent due to January timing

---

### 10. Small Carrier TMS (1-5 Trucks) — Score: 83/105
*(Existing file: `small-carrier-tms.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 500K+ US carriers <20 trucks; TruckingOffice + Tailwind prove paid market; Datatruck $12M validates category |
| Competitor Weakness | 4/5 | McLeod "insane per-user costs"; 22-year accounting veteran confused running 3-truck fleet; "paper notebook for who owes what" = unserved |
| LTD Viability | 3/5 | Trucking is cash-flow sensitive; LTD could work for dispatcher tool |
| No Free Tier | 4/5 | No free TMS; paper is the workaround |
| Channel Access | 4/5 | r/TruckDispatchers, r/OwnerOperators, TruckersReport.com forums |
| Content Potential | 3/5 | "TMS for small carriers", "owner operator dispatch software" |
| AppSumo Fit | 3/5 | Trucking community responds to LTD but AppSumo reach is limited here |
| Review Potential | 3/5 | Owner-ops leave reviews on trucking-specific sites |
| MRR Path | 4/5 | IFTA compliance add-on, driver app, broker integrations |
| Build Feasibility | 3/5 | Load tracking, driver assignment, IFTA tracking = 6-8 weeks |
| Boring Business Bonus | 5/5 | Trucking is extremely boring — perfect |

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Next Steps**: Strong multi-thread signal from r/FreightBrokers, r/TruckDispatchers, r/OwnerOperators (20-32 comments each). Focus on the 1-5 truck segment: load entry, driver assignment, invoice to brokers, IFTA fuel tax tracking, maintenance log. Flat pricing (not per-truck) to avoid sticker shock.
**Risks**: (1) FMCSA compliance/ELD integration could expand scope, (2) Trucking community slower SaaS adopters, (3) Complex rate agreement logic per shipper
**Key Source Links**:
- https://www.reddit.com/r/FreightBrokers/comments/1u53sl3/small_carrier_owner_asking_for_advice/
- https://www.reddit.com/r/TruckDispatchers/comments/1r0qmrb/dispatchers_ownerops_what_do_you_wish_your_tms/
- https://www.reddit.com/r/OwnerOperators/comments/1rq8sjh/small_fleet_owner_15_trucks_called_her_admin_work/
- https://www.freightwaves.com/news/datatruck-raises-12m-to-build-the-ai-native-operating-system-for-long-haul
**Signal Frequency**: 4+ mentions today from multiple subreddits — consistent

---

### 11. STR/Airbnb-Specific Bookkeeping Tool — Score: 80/105
*(New file: `str-airbnb-bookkeeping.md` — CREATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Validated builder at $22K MRR; 7M+ Airbnb listings globally |
| Competitor Weakness | 3/5 | Generic tools don't understand STR-specific categories; entrant at $22K means market works but competition exists |
| LTD Viability | 4/5 | Airbnb hosts are cost-conscious; $79-99 LTD would convert well |
| No Free Tier | 3/5 | Wave free, QBO has options |
| Channel Access | 4/5 | Airbnb host Facebook groups (100K+), BiggerPockets, r/airbnb |
| Content Potential | 3/5 | "Airbnb bookkeeping software", "STR tax tracking" |
| AppSumo Fit | 4/5 | Real estate investor buyers respond well to LTD offers |
| Review Potential | 3/5 | STR hosts leave reviews on AppSumo-category tools |
| MRR Path | 4/5 | Multi-property tier, STR manager edition, Schedule E export upsell |
| Build Feasibility | 4/5 | Import Airbnb payout CSV, categorize, generate Schedule E = 3-4 weeks |
| Boring Business Bonus | 3/5 | Airbnb hosts are somewhat tech-savvy; not pure boring-biz, but adjacent |

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Next Steps**: The gap is multi-platform STR managers (Airbnb + VRBO + direct booking simultaneously) — the validated entrant covers Airbnb but not multi-platform. Angle: "one import from all 3 platforms → single Schedule E-ready report." Target STR managers with 2-10 properties.
**Risks**: (1) Validated competitor already at $22K MRR — market is not uncontested, (2) Airbnb regulation changes (STR bans) in various cities = shrinking market in some areas, (3) Platform API access could be restricted by Airbnb
**Key Source Links**:
- https://www.reddit.com/r/buildinpublic/comments/1oejjnd/i_niched_down_so_hard_people_said_id_never_scale/
**Signal Frequency**: 1 mention today — fresh validated signal, first-time appearance

---

### 12. Bar Inventory Management (US Independent Bars) — Score: 81/105
*(Existing file: `bar-inventory-management.md` — UPDATED)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | BarBrain €50K MRR, 1,000+ bars, blended CAC €140, 4-month payback — validated in Germany |
| Competitor Weakness | 4/5 | MarketMan $239+/mo targets restaurant groups; no $29-99/mo clean tool for single US bar |
| LTD Viability | 4/5 | $79 LTD (single location, lifetime) compelling vs $29/mo ongoing |
| No Free Tier | 4/5 | No free tier in bar inventory management |
| Channel Access | 3/5 | Meta/Instagram to bar owners (BarBrain's proven channel); r/bartenders skews employees |
| Content Potential | 3/5 | "bar inventory software", "liquor cost control" |
| AppSumo Fit | 4/5 | Clear before/after story ("stop guessing your pour costs") |
| Review Potential | 3/5 | Bar owners will review if it saves Sunday morning count sessions |
| MRR Path | 4/5 | Multi-location, recipe cost calculator, POS integration add-ons |
| Build Feasibility | 4/5 | Inventory count + variance tracking + reorder list = 4-5 weeks |
| Boring Business Bonus | 5/5 | Bars are quintessentially non-VC-funded boring business |

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW — validate US willingness-to-pay before building
**Next Steps**: BarBrain's AI photo scanning onboarding (take photo → AI identifies bottles) is the attack vector for US market. The EU validation proves demand; US validation needs 20 bar owner interviews. Specifically: AI-scan bottle to auto-populate inventory vs. BarBrain's manual SKU entry.
**Risks**: (1) BarBrain result is Germany-specific; US channel and willingness-to-pay unconfirmed, (2) POS integration complexity (Square, Toast, Clover all have different APIs), (3) Bar owners notoriously cash-strapped and tech-averse
**Key Source Links**:
- https://www.indiehackers.com/post/we-went-from-knocking-on-bar-doors-to-50k-mrr-heres-what-we-learned-selling-software-to-an-industry-that-hates-software-DsJJD4Fb7QWH0Rm0VtWq
**Signal Frequency**: 2 mentions this week (IH featured post + HN scan) — increasing

---

## Tier 2: Worth Exploring (Score 55-74)

### AI-Assisted Load Board + Broker Email Automation — Score: 70/105
*(Maps to: `freight-dispatcher-crm.md` or `owner-operator-trucking-tms.md` — UPDATE existing)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | DAT/Truckstop exist as paid load boards; no AI email automation tools validated yet |
| Competitor Weakness | 4/5 | Nobody doing AI broker negotiation loop specifically — rate negotiation email back-and-forth is unserved |
| LTD Viability | 3/5 | Ongoing AI costs make LTD risky; dispatcher-side tool could be LTD |
| No Free Tier | 4/5 | Paid load boards; no free AI negotiation tools |
| Channel Access | 4/5 | r/TruckDispatchers, r/OwnerOperators, r/FreightBrokers |
| Content Potential | 2/5 | Niche search terms |
| AppSumo Fit | 2/5 | Niche, not mainstream AppSumo fit |
| Review Potential | 3/5 | Dispatchers will share on trucking forums |
| MRR Path | 4/5 | Save 2-3 hrs/day has clear ROI story |
| Build Feasibility | 3/5 | AI email loop with broker templates = real integration complexity |
| Boring Business Bonus | 4/5 | Trucking/freight = deeply boring |

**Total: 70/105 (Tier 2)**

**Verdict**: EXPLORE FURTHER — validate before building
**Next Steps**: Confirm how many loads/day the average small carrier dispatcher handles and what the email loop looks like in practice. If 10+ emails/day on rate negotiation, the ROI is clear.
**Key Source Links**:
- https://www.reddit.com/r/FreightBrokers/comments/1th1j4k/has_anyone_tried_using_ai_for_freight_dispatch/
- https://www.reddit.com/r/OwnerOperators/comments/1lpypr4/how_are_you_guys_communicating_with_your_drivers/

---

### CA AB1738 Remote Inspection Contractor App — Score: 68/105
*(Maps to: `contractor-permit-inspection-tracker.md` — UPDATE existing)*

Compliance-forced adoption: California AB1738 (signed Sept 2026) requires jurisdictions to offer remote video inspections for HVAC, roofing, solar, and smoke/CO detector installations by January 2028. Contractors need a mobile documentation app to record inspectable work (photos, video, timestamps, permit linkage) for remote inspectors. No clear winner for the contractor side.

**Verdict**: MONITOR — compliance deadline Jan 2028 gives 13 months; watch for CA contractors discussing requirements before building
**Key Source Links**:
- https://virtualinspection.ai/blog/ab-1738-california-virtual-building-inspections
- https://www.gettaskhatch.com/blog/california-remote-inspection-law-ab-1738
- https://www.globenewswire.com/news-release/2026/12/09/3418297/0/en/solarapp-s-platform-is-ready-for-new-ca-legislation-ab1738-and-sb222.html

---

### AI Missed-Call Agent for Trades (crowding warning) — existing files
*(Maps to: `ai-voice-receptionist-trades.md`, `ai-answering-dispatch-trades.md`)*

Avoca raised $1B at unicorn valuation (April 2026). Rebar $14M Series A, Drillbit $4.4M, Sophiie AI A$5M. Market is **crowded at the pure "answer the call" layer**. Opportunity has shifted to: (a) sub-trade-specific deep integrations (e.g., locksmith + roadside, appliance-only), (b) full job lifecycle ownership (call → quote → dispatch → invoice → collect), not just answering. The generic AI receptionist play is now VC-dominated territory.

**Verdict**: PASS on generic AI receptionist. EXPLORE only with deep vertical integration play.

---

## Tier 3: Weak / Pass (Score <55)

| Idea | Why Pass |
|------|----------|
| Per-User SaaS Pricing Revolt | Meta signal, not a product — the resentment is an opportunity for *any* flat-rate product, not a standalone build |
| sparQ / Managed Open-Source FSM | Low margin; competing with free; needs community scale before monetization |
| TabPref (Hospitality LinkedIn + Ops) | Too broad; LinkedIn for bartenders + scheduling + vendor catalog + POS integrations = too many bets |
| Dwellable B2B White-Label (home maintenance reminders) | Adjacent to existing ideas; needs white-labeling infrastructure; better served by HVAC maintenance agreements (existing file) |
| "Replit for Trades" / Dalton Mills | $9.2M seed = VC-funded platform play; not viable for indie/small team; requires years to build |
| Franchise & Multi-Location Management | Too complex (multi-tenant architecture); franchise operators have recurring budgets and want SLAs = no LTD fit |
| Open-Source SMB Platform (sparQ signal) | Signal for FSM demand, not a standalone opportunity — the hosted/managed play has thin margins with open-source competition |

---

## Top 3 Recommendations

1. **Auto Repair Shop Management** — Shopmonkey exodus happening NOW + two AI-native entrants just launched = single best market timing signal of the week. Build the $39-$179/mo dead zone with per-shop flat pricing before Autograff/Klipboard get traction. Score: 100/105
   - Best source: https://www.capterra.com/p/169022/Shopmonkey/reviews/

2. **Property Management for Small Landlords** — Most signal volume, most consistent, most fully documented. The LandlordLoop maintenance gap (tenant → vendor → completion photo → Schedule E) remains unbuilt at an affordable price. Landlord software STILL absent from AppSumo. Score: 100/105
   - Best source: https://www.reddit.com/r/realestateinvesting/comments/1gpopdc/avail_price_increase/

3. **CPA Tax Document Collection Portal** — January 2027 is weeks away. Two independent builders validated ($8.5K in 14 months + $3K+ MRR independently). Two-week MVP. Classic AppSumo timing play. Build NOW, launch by January 1. Score: 83/105
   - Best source: https://www.reddit.com/r/microsaas/comments/1u38pi1/sharing_how_i_went_from_0_to_85k_in_revenue_in_14/
