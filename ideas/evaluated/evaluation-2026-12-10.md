# Idea Evaluation — 2026-12-10

**Sources**: reddit-2026-12-10, hn-indiehackers-2026-12-10, competitor-analysis-2026-12-10, trends-2026-12-10
**Evaluator**: idea-evaluator agent

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. Affordable FSM for 1-5 Person Trade Shops — Score: 100/105 (returning, stable at max)

Existing file: `hvac-small-shop-dispatch.md` (and related FSM files) — no score change. Today's data provides another rich cross-source confirmation:

- **Reddit**: Idea #1 — ServiceTitan won't demo to <$2M revenue companies; Jobber $150-350/mo with add-ons; Housecall Pro support degrading; sparQ AGPL too technical for small trades. HVAC scheduling micro-SaaS at $8K/MRR ($89/mo × 89 customers) confirmed as validation data point
- **HN**: Crewtavo (AGPL self-hosted Jobber alternative) built by lawn care owner — Jobber removed per-seat pricing → price creep drove this founder to build own tool. WorkWing (per-job pricing FSM) confirmed. "90% of companies only need something simple" (Crewbird thread reply)
- **Competitor Analysis**: HVAC Pilot concept fully documented — flat $79/mo, service agreement module, per-asset equipment log, mobile-first dispatch. FieldEdge "feels like 2008"; Jobber has no service agreement management; ServiceTitan $200-400/user/mo. r/HVAC + Facebook "HVAC Contractors" (170K+) = channel confirmed
- **Trends**: HCP launched trade-specific packages for HVAC, Plumbing, Electrical in July 2026 → added $96K MRR immediately = strongest possible proof that vertical-specific is what the market wants

**Key Source Links (new today)**:
- https://www.reddit.com/r/smallbusiness/comments/1ozkt4m/looking_for_all_in_one_tool_for_home_services/
- https://news.ycombinator.com/item?id=50825833 (Crewtavo — open-source Jobber alt)
- https://www.saasrise.com/news/housecall-pro-adds-96k-mrr-with-tradespecific-saas-for-hvac-plumbing-and-electrical-a5f4591c-b035-4228-b070-69e732790528
- https://www.capterra.com/p/111740/FieldEdge/reviews/

---

### 2. Pest Control w/ Chemical Compliance — Score: 101/105 (returning, stable at max)

Existing file: `pest-control.md` — today's competitor analysis delivers the most detailed pricing matrix yet for this category:

- **PestPac**: ~$150/user/mo quote-only; nickel-and-dimes per module; 15-month contracts; steep learning curve
- **FieldRoutes (ServiceTitan)**: $350+/mo + $1,300+ setup; bugs frequent; BBB cancellation complaints; "lies to make a sale" (Capterra reviews)
- **Jobber/HCP**: ZERO chemical tracking or EPA compliance logging — built-in regulatory gap
- **GorillaDesk**: $49-99/mo best current option — but limited compliance features
- BugBook concept confirmed: $59/mo flat, EPA-compliant chemical application log, route optimization, recurring service scheduling
- 38% of pest control operators still on paper/spreadsheets globally confirmed
- Solea AI $10M (Fifth Wall, Uncork Capital) = VC confirming category from above; Solea targeting mid-market ($500K-$5M), SMB tier ($100K-$500K) structurally wide open below them

**Key Source Links (new today)**:
- https://pestcontrolsoftwareguide.com/pestpac-review/
- https://capterra.com/p/146076/FieldRoutes/reviews/
- https://www.bug-hq.com/blog/best-pest-control-software-2026

---

### 3. Landscaping & Lawn Care OS — Score: 99/105 (returning, confirmatory + new satellite angle)

Existing file: `landscaping-lawn-care.md` — today's competitor analysis introduces the **CutRoute satellite lot measurement** concept as the strongest new differentiator:

- Satellite lot measurement reduces quoting from 20 minutes to 2 minutes — no current tool under $299/mo does this
- Weather-aware recurring schedule (auto-pause on rain + text alert to client) confirmed absent from all affordable tools
- LMN UI "hasn't changed meaningfully in years"; Service Autopilot "takes weeks to master"; Jobber estimating "serviceable but not landscape-specific"
- Missing from all tools: satellite lot measurement, weather-shift recurring schedule, estimated vs actual hours reporting
- CutRoute concept: $69/mo flat, satellite lot measurement (Google Maps Area API), weather-linked recurring schedule, route optimization
- Reddit: solo/2-man crew operators confirming spreadsheet + text use, Jobber "too expensive"

**Key Source Links (new today)**:
- https://pilotsuite.co/articles/best-landscaping-business-software
- https://greenrouteapp.com/compare/best-lawn-care-software
- https://skillmammoth.com/blog/lawn-care-software

---

### 4. Cleaning Business Management — Score: 100/105 (returning, stable at max + Android gap confirmed)

Existing file: `cleaning-service-management.md` — today's competitor analysis provides the most detailed Android/iOS gap data yet:

- **Housecall Pro Android app: 3.3 Google Play stars vs iOS 4.7 stars** — cleaning crews are predominantly Android users → "huge problem for Android-heavy cleaning crews"
- ZenMaid 2.3 Trustpilot — booking forms "have broken user websites"; post-cancellation billing documented
- Jobber per-user pricing: 10 cleaners costs dramatically more than advertised entry price
- Missing across ALL tools: rotation-based cleaning schedules, square footage-based estimating, supply tracking per job, geofencing for clock-in verification
- CleanFlow concept: flat $49/mo unlimited cleaners, Android-first app, rotation scheduling, geofenced clock-in, sq-ft estimating
- AppSumo potential: "Cleaning Business Owners" FB (200K+), "House Cleaning Business Owners" group

**Key Source Links (new today)**:
- https://connecteam.com/cleaning-business-software-solutions/
- https://www.fieldvibe.com/articles/top-6-best-cleaning-business-software-in-2026/
- https://thecleaningsoftware.com/best-cleaning-business-software-2026/

---

### 5. Small Fleet Trucking TMS — Score: 100/105 (returning, stable at max)

Existing file: `small-fleet-trucking-tms.md` — today's data provides rich competitor landscape and the HaulDesk concept:

- **Reddit**: "Everything falls into two categories: expensive enterprise stuff or 'free' options from 2005" — multiple threads. 5-25 truck operators stuck; nothing at $200-500/mo clean and modern
- **Competitor Analysis**: HaulDesk concept — all-in-one for owner-operators: load dispatch, IFTA auto-calculation from GPS, DOT compliance docs, invoicing at $59/mo flat. McLeod $400+/truck/mo enterprise; AscendTMS free but insufficient; TruckLogics $30-60/mo dated UI
- 91.5% of US carriers ≤10 trucks confirmed; 500K+ small trucking companies

**Key Source Links (new today)**:
- https://www.reddit.com/r/OwnerOperators/comments/1qg5gsz/what_tms_are_you_actually_using_everything_seems/
- https://fleetcollect.net/blog/best-dispatch-software-for-owner-operators-2026
- https://truckpedia.io/resources/best-trucking-software-small-fleets

---

### 6. STR / Airbnb Bookkeeping — Score: 86/105 ★ NEW ENTRY

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | $22K MRR directly validated by r/buildinpublic founder; Staystra, REI Hub, Baselane all existing = proven market |
| Competitor Weakness | 4/5 | 2x | 8 | QBO/Wave can't reconcile Airbnb payout structure, platform fees, occupancy tax by property; no STR-native workflow |
| LTD Viability | 4/5 | 2x | 8 | $59-79 LTD for STR hosts who hate recurring fees; "set and forget" bookkeeping aligns perfectly with LTD model |
| No Free Tier | 3/5 | 1x | 3 | Wave is free; Baselane has free tier; spreadsheets are free — not zero alternatives |
| Channel Access | 4/5 | 2x | 8 | r/airbnb (200K+), r/realestateinvesting, r/AirBnBHosts, BiggerPockets, "STR Investors" FB groups |
| Content Potential | 4/5 | 1x | 4 | "Airbnb accounting software", "short term rental bookkeeping", "STR accounting QuickBooks alternative" |
| AppSumo Fit | 4/5 | 2x | 8 | Real estate investors are prolific AppSumo buyers; LTD = "own your STR accounting forever" |
| Review Potential | 4/5 | 1x | 4 | Real estate/rental hosts leave very detailed reviews on G2/Capterra |
| MRR Path | 4/5 | 3x | 12 | Tax season add-ons, per-property tiers, Vrbo/direct booking integrations justify ongoing MRR |
| Build Feasibility | 4/5 | 2x | 8 | Airbnb API + Vrbo API + category rules + Schedule E export = 4-6 weeks; well-understood stack |
| Boring Business Bonus | 4/5 | 2x | 8 | Real estate/property management = boring, professional, stable |

**Total: 86/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build auto-import of Airbnb payout API + cleaning fee categorization + Schedule E by property; validate with 10 STR hosts before adding Vrbo integration
**Risks**:
1. Baselane (free) is well-known in the space — need clear differentiation (Schedule E automation, multi-platform reconciliation)
2. Airbnb may change API terms — platform dependency risk
3. Market maturing: Staystra, REI Hub, Guesty all exist; founder needs to find specific angle (Schedule E automation is the best wedge)
**Key Source Links**:
- https://www.reddit.com/r/buildinpublic/comments/1oejjnd/i_niched_down_so_hard_people_said_id_never_scale/ ($22K MRR validated)
- https://staystra.com/best-accounting-software-short-term-rental-hosts-2026/
**Signal Frequency**: 2 sources today; first identified today with strong direct validation — $22K MRR by solo builder

---

### 7. Property Management (5-50 Unit LandlordLedger) — Score: 94/105 (returning — new competitor data)

Existing file: `property-management.md` — today's competitor analysis delivers the most detailed 5-50 unit market breakdown yet:

- **AppFolio**: 50-unit minimum, $280-298/mo — actively excludes small landlords
- **Buildium**: $150-250+/mo, too complex for small portfolios
- **DoorLoop**: $69-199/mo, per-unit pricing scales steeply past 20 units
- **TurboTenant/Innago**: Free but clunky lease builder, no accounting depth, unreliable bank sync
- **24% of low-star reviews cite crashes/freezes** — District Research property management study
- LandlordLedger concept: $29/mo for up to 30 units (flat), Schedule E tax report built in, bank feed sync that actually works
- **AI-native entrants arriving**: Braiin ARIA launching US Dec 2026; Rentec Direct integrating Weblo for AI tenant communication (Dec 8, 2026); DoorLoop AI inspections (Feb 2026) — market accelerating
- Reddit: property vendor management gap confirmed (Idea #7) — landlords with 4-50 units stuck between Google Sheets and $200+/mo enterprise tools

**Key Source Links (new today)**:
- https://landlordmethod.com/blog/best-property-management-software-for-small-landlords/
- https://research.district-ai.com/studies/property_management_rentals/
- https://www.globenewswire.com/news-release/2026/12/02/3413829/0/en/braiin-enters-us-1-62-billion-u-s-property-management-software-market-as-it-prepares-aria-launch

---

### 8. AI Voice Receptionist for Trades — Score: 85/105 (returning — ↑2: Sophiie $5M AUD + Rezora YC 2026)

Existing file: `ai-voice-receptionist-trades.md` (was 83/105). Today's data adds:

- **Sophiie AI** raises AUD $5M at AUD $30M valuation, 10-15% month-on-month growth, expanding from Australia to US — validates category outside Avoca
- **Rezora IO** (YC W26): 10-minute setup, self-improving AI receptionist, recently launched — fastest-to-market entrant confirms setup simplicity is the competitive axis
- **ServiceAgent**: PH #6 day rank, industry-specific training data — proves trade-specific prompt layers are viable
- Conduit AI (HN, Show HN): confirms "80% of callers won't leave a voicemail — they just call your competitor" framing
- Dolfyn.ai (HN): connects voice AI into CRM/scheduling/dispatch via API — "what happens after the call" is the right differentiation angle
- Ops Badger human VA at $8K MRR (11 clients, 2 months) = $727/client/mo WTP confirmed; AI version at $79-149/mo = clear value proposition
- **Score bumped ↑2** on new entrants confirming market timing + Sophiie AUD $5M validation

**Key Source Links (new today)**:
- https://www.einpresswire.com/article/934145369/sophiie-ai-raises-aud-5-million-seed-round-and-launches-ai-operating-system-for-trades-and-service-businesses
- https://www.producthunt.com/products/rezora-io-ai-calling-assistant
- https://news.ycombinator.com/item?id=47138087 (Conduit AI Show HN)
- https://news.ycombinator.com/item?id=48580402 (Dolfyn.ai Show HN)

---

### 9. HVAC Service Agreement CRM — Score: 87/105 (returning — multi-source confirmation)

Existing file: `hvac-maintenance-agreements.md` — today's Reddit data (Idea #6) confirms the HVAC service agreement tracking gap from multiple threads:

- Small HVAC companies (4-9 techs) consistently report equipment history per customer (serial numbers, refrigerant type, install date, last service date, service agreements) is the #1 missing feature
- "Probably leaving money on the table" on maintenance agreements — recurring revenue wedge
- Current workaround: Jobber for basic jobs, separate Excel sheet for equipment history and service agreements
- Today's competitor analysis confirms: "No equipment history tracking per asset (serial number, service log, age) below $200/mo" — documented as #4 top complaint
- Housecall Pro: strong customer comms but no smart maintenance agreement module
- Target: HVAC 2-15 tech range; $79-149/mo or $149 LTD

**Key Source Links (new today)**:
- https://www.reddit.com/r/hvacpeople/comments/1vyqib2/small_hvac_company_growing_fast_what_softwaretech/
- https://tradeappreviews.com/servicetitan-alternatives-small-hvac/
- https://fieldservicecompare.com/articles/servicetitan-review-2026/

---

### 10. Job Costing & Profitability for Contractors — Score: 85/105 (returning — multi-source confirmation)

Existing file: `job-profitability-tracker-trades.md` — today's data provides strong multi-source confirmation:

- **Reddit** (Idea #4 + #15): 50% of contractors at networking events use QuickBooks (hate it, locked in by accountants); core unmet need = per-job profitability — knowing if a job made money, not just the monthly bank statement
- Jobber doesn't do job costing; QuickBooks overkill; no native job P&L in affordable tools
- **HN**: Clawbolt (Mozilla.ai) — open-source AI for contractor invoicing/QB reconciliation via WhatsApp/SMS; not commercialized = opportunity for commercial version
- **HN**: PAX ERP for small manufacturers — built-in GL triggers; validates the ERP+job-costing-at-once approach for manufacturing/construction verticals
- Target: general contractors, electricians, landscapers, painters — 1-10 person shops; $29-49/mo or $199 LTD

**Key Source Links (new today)**:
- https://www.reddit.com/r/ContractorsUS/comments/1smcm8c/asked_a_bunch_of_contractors_what_software_they/
- https://news.ycombinator.com/item?id=47545485 (Clawbolt Mozilla.ai)
- https://news.ycombinator.com/item?id=47741527 (PAX ERP)

---

### 11. Auto Repair Shop Management (BayPilot) — Score: 85/105 (returning — new competitor landscape)

Existing file: `auto-repair-shop-management.md` — today's competitor analysis delivers comprehensive 1-3 bay gap data:

- **AutoLeap**: 4.8/5 Capterra, modern UX — but quote-based ~$149-299/mo, newer with limited integrations
- **Shopmonkey**: 2.0 update "more clicks for routine tasks" — post-update Capterra/G2 complaints = active churn opportunity
- **Shop Boss Pro**: "expensive for smaller businesses", unclear pricing
- **ARI**: $24-79/mo best low-cost option but limited inventory management
- **Mitchell 1 / legacy tools**: very dated UI, complex, built for dealerships — 1-3 bay independent shops underserved
- BayPilot concept: $59/mo flat, live parts pricing (PartsTech integration), mobile-first work orders, digital vehicle inspections with photo
- Key ROI: live parts pricing saves 15-20 min per RO = "pays for itself in first week"

**Key Source Links (new today)**:
- https://dealr.cloud/blog/best-auto-repair-shop-management-software
- https://blog.torque360.co/the-top-auto-repair-software/
- https://shoptechscore.com/best-auto-repair-shop-management-software/

---

### 12. Veterinary Practice — Score: 92/105 (returning — AI challengers documented)

Existing file: `veterinary-practice.md` (was 92/105 expanded to full PMS scope yesterday). Today's trends data documents the AI-native challenger wave:

- **Digitail**: AI-native, mobile app, full platform — cloud-native challenger to Cornerstone
- **Shepherd**: cloud-based, modern UX, independent practice focus
- **NectarVet**: indie practice focus
- **DaySmart Vet + "Ask Daisy"**: AI assistant embedded in patient profiles
- **ScribbleVet AI** embedded into Cornerstone (IDEXX) post-acquisition Jan 2026
- IDEXX lock-in on diagnostics + software driving independent clinics to seek alternatives
- Key white space: AI medical scribe for vet SOAP notes as standalone $149-299 LTD (independent of full PMS replacement)

**Key Source Links (new today)**:
- https://www.provet.com/blog/best-veterinary-practice-management-software
- https://vetclinictech.com/best-veterinary-practice-management-software-2026/

---

### 13. COI Compliance for Small GCs — Score: 83/105 (returning — TrustLayer $23M validates)

Existing file: `subcontractor-compliance-tracking.md` — today's trends data confirms this category with institutional validation:

- **TrustLayer** raised $23M for AI-powered insurance certificate (COI) automation
- **SubDoc**: newer entrant focused specifically on subcontractors — free tier up to 3 vendors, AI OCR on ACORD 25 certs
- **Billy** (by TrustLayer): consumer-facing COI management
- GCs must collect/verify COIs from every subcontractor before job starts; COIs expire, go missing, have wrong coverage limits
- **White space**: COI compliance for small GCs (1-10 employees) at <$50/mo; block invoice payment until valid COI on file (QB integration); automated renewal reminder emails
- LTD: $99-149 "solve COI forever" = strong AppSumo pitch

**Key Source Links (new today)**:
- https://trustlayer.io ($23M raised, AI COI verification)
- https://subdoc.io/blog/construction-compliance-software-built-for-subcontractors
- https://billyforinsurance.com/resources/best-coi-compliance-software-construction/

---

### 14. Property Maintenance Vendor Tracking — Score: 82/105 (returning — ↑3: fixRAgent pivot validates)

Existing file: `property-maintenance-coordination.md` (was 79/105). Today's data adds:

- **fixRAgent** (IH product page, October 2026): pivoted from homeowners to property management companies after finding stronger PMF there; 70+ PM clients managing 10,000+ unit portfolios = proof of category depth
- **AveryIQ** (HN WAYO): "AI-native PM system built around your communication channels — handles tenant questions, work orders, vendor bids, lease signatures"; AppFolio/TurboTenant/Innago "are just an extra chore"
- Reddit: property managers starting new jobs still on Google Sheets week 2 for vendor tracking; Yardi maintenance app broken on Android ("switch to Apple" = official support response)
- **Score bumped ↑3** on fixRAgent PMF pivot confirming exactly this product direction

**Key Source Links (new today)**:
- https://www.indiehackers.com/product/fixragent (PM pivot, 70+ clients)
- https://news.ycombinator.com/item?id=50417407 (AveryIQ HN)
- https://www.reddit.com/r/PropertyManagement/comments/1qczzyl/starting_off_how_are_you_tracking_vendors_and/

---

### 15. Pet Grooming — Score: 78/105 (returning — MoeGo dominant but lighter version opportunity)

Existing file: `pet-grooming.md` — today's Reddit data (Idea #10) confirms:

- Mobile grooming businesses need van/route-first scheduling, not appointment-first
- Dog behavioral notes, medical histories (which shampoo, which dog bites), van route efficiency = specific unmet needs
- MoeGo generates $1,280/van/mo more revenue = validated product impact, well-funded
- Market: pet grooming $11.5B (2025), software market growing to $1.8B by 2033; 30-40% not yet using software
- **Opportunity**: lighter/cheaper alternative for solo operators who can't justify MoeGo pricing; $29-49/mo
- AppSumo LTD would convert well for cost-sensitive solo groomers

**Key Source Links (new today)**:
- https://www.reddit.com/r/microsaas/comments/1pi9il3/i_built_a_niche_doggrooming_app_with_no_coding/
- https://tryteddy.com/blog/best-mobile-pet-grooming-software-kg76y

---

## Tier 2: Worth Exploring (Score 55–74)

### AI Phone Answering for Trades (Ops Badger model) — Score: 73/105

Ops Badger hit $8K MRR with 11 clients in 2 months (human VA model at ~$727/client/mo). AI version at $79-149/mo is the wedge. Conduit AI, Dolfyn.ai both on HN this week building exactly this. Market validation from above: Avoca $125M ($1B valuation), Broccoli $52M (Khosla+YC), Sophiie AUD $5M. The constraint: category is getting crowded at every tier — Rezora (YC W26), ServiceAgent, Upfirst, Rosie, Goodcall all competing. Score limited by competitive saturation and narrow differentiation window. **Best angle**: post-call workflow integration (call → CRM → dispatch → invoice loop in one tool, not just lead capture).

**Sources**: https://www.reddit.com/r/sweatystartup/comments/14dmdsl/how_my_brothers_roofing_business_sparked_an_idea/ | https://news.ycombinator.com/item?id=47138087 (Conduit AI) | https://conduitai.io

### Job-Centric Crew Scheduling (not Shift-Based) — Score: 70/105

Reddit (Idea #5): scheduling apps built for restaurants/retail, not job-centric service businesses. Specific need: job-first scheduler with pre-job payroll cost estimation. Jobber gets close but lacks pre-job payroll cost estimation; Deputy/When I Work are shift-focused. Maps to `crew-scheduling-job-centric.md`. Score limited by niche and competitive landscape (Jobber already close).

**Sources**: https://www.reddit.com/r/smallbusiness/comments/1uuzrtc/scheduling_apps_built_around_jobsprojects/

### Instant Quote Widget for Trades — Score: 68/105

Reddit (Idea #13): custom instant quote builders for lawn/cleaning/junk removal cost $4K+ custom-built. 25 upvotes, 39 comments on r/sweatystartup, developer reported "a lot of people reaching out." ResponsiBid exists but niche. Embeddable SaaS widget at $29-79/mo + setup. Score limited by existing competition (Jobber has basic booking, HCP has booking widgets) and low standalone moat.

**Sources**: https://www.reddit.com/r/sweatystartup/comments/w7qz04/i_made_a_lawn_care_quote_generator_for_a_client_a/

### CMMS for Small Facilities — Score: 68/105

Reddit (Idea #12): BuildOps users waiting 2+ weeks for support; Sage Field Operations "app crashes"; fire alarm contractors on r/firealarms frustrated. Market: 10-50 asset facilities, facilities maintenance teams, fire/security contractors. Modern mobile-first CMMS with offline sync, clean work order management, easy photo attach. $79-199/mo. Score limited by niche and high build complexity for full CMMS.

**Sources**: https://www.reddit.com/r/maintenance/comments/1e72c2b/what_you_hate_most_about_your_cmms_system/

### Construction Field Reports / Punch List Tool — Score: 67/105

Reddit (Idea #11): ProCore overkill for small GCs; field supers use spreadsheets because ProCore doesn't handle unique situations easily. Daily field report builder + photo annotation for punch items + subcontractor issue tracking at $39-79/mo. Score limited by ProCore dominance and existing tools (Fieldwire, BuilderTrend). Best positioned as lightweight field-super daily log, not full replacement.

**Sources**: https://www.reddit.com/r/ConstructionManagers/comments/1lf6d28/how_much_spreadsheets_is_still_being_used_vs_new/

### Documentorium Model (PDF Quotes for Trades) — Score: 65/105

HN (Show HN): "hundreds of paying users, almost all renewed yearly" in another market being replicated for trades. Free without account; prefill data + history with account; yearly pricing. Smaller shops do quotes by hand, larger shops have it in management software — 0-5 employee tier needs "no bullshit" tools. Score limited by competition (tons of PDF/quote tools) and need for strong trade-specific templates to differentiate.

**Sources**: https://news.ycombinator.com/item?id=47540841

### Boring Local Classifieds — Score: 60/105

IH: $25K+ MRR after 5 years; pays the founder's rent. Local directories with deep coverage in specific cities/regions are defensible and generate predictable MRR. The moat is data depth and local trust, not technology. Score limited by: doesn't fit LTD model, long time-to-monetization, requires local sales effort, low recurring revenue ceiling per vertical.

**Sources**: https://www.indiehackers.com/post/five-years-in-how-a-boring-local-classifieds-site-quietly-crossed-25k-mrr-4d2395fb81

### "Agent-Run Service" / Outcome-Based Pricing Model — Score: 56/105

Trends: Avoca charges per job booked (not per seat), enabling "you got 12 jobs this month → here's your $96 bill" pricing. This is a business model innovation more than a product. Score limited by: antithetical to LTD model, complex to build trust/billing infrastructure, requires deep trust from customer. Worth watching as a pricing angle for existing ideas rather than a standalone product.

**Sources**: https://rethinklab.co/blog/from-0-to-10k-mrr-a-2026-indie-hacker-playbook | https://sumotrends.com/ideas/boring-saas-niches-printing-money-2026/

---

## Tier 3: Weak / Pass (Score <55)

| Idea | Score | Reason for Pass |
|------|-------|-----------------|
| WorkWing (per-job FSM) | 48 | Folds into flat-rate FSM micro-trades above; differentiator (per-job pricing) doesn't hold for LTD model; too early (1 HN point) |
| Crewbird (Google LSA + FSM) | 45 | Google LSA attribution is a feature not a standalone product; distribution moat requires deep ad spend expertise from team |
| Probook / Dalton Mills (AI Dispatch) | 38 | a16z-backed Probook ($40M Series A); too complex for MVP; institutional competition; not LTD-friendly |
| Rainslice.ai / Stormy (Full AI OS) | 40 | 8-12 month builds; VC-backed competition; white-glove onboarding required; no self-serve LTD story |
| Crewtavo (open-source Jobber) | 42 | AGPL license = no commercial model without fork; "Crewtavo Cloud" angle is possible but risky (community pushback) |
| Automated Invoice Follow-Up | 50 | Multiple builders at $4-18K MRR = crowded; maps to `invoice-auto-followup-trades.md` already shortlisted |
| IH: AI Agents for Local Boring Businesses | 45 | Meta-analysis post, not a product; validates the thesis broadly but no specific new opportunity |
| PAX ERP for Small Manufacturers | 55 | Good niche but HN WAYO thread only; build complexity 3-4× harder than typical FSM; maps to `manufacturing-erp-sme.md` |

---

## Top 3 Recommendations

1. **STR / Airbnb Bookkeeping** — $22K MRR directly validated by a solo founder who niched down on exactly this problem. QBO/Wave can't handle Airbnb payout reconciliation, cleaning fee categorization, or Schedule E by property. The founder who built this reached $22K MRR with zero paid ads because the niche finds you. 1.5M+ STR hosts in the US, QBO price increases drove mass searches for alternatives in 2025. Score: 86/105 — Key source: https://www.reddit.com/r/buildinpublic/comments/1oejjnd/i_niched_down_so_hard_people_said_id_never_scale/

2. **Affordable FSM for 1-5 Person Trade Shops** — The most persistent, multi-source, highest-conviction signal in the entire portfolio. ServiceTitan won't demo to <$2M revenue companies. Jobber charges $150-350/mo with add-on traps. HCP support degraded. Crewtavo (open-source Jobber alt) proves tradespeople are so frustrated they'll self-build. HCP adding $96K MRR by launching vertical-specific packages proves what the market will pay for. Score: 100/105 — Key source: https://www.saasrise.com/news/housecall-pro-adds-96k-mrr-with-tradespecific-saas-for-hvac-plumbing-and-electrical-a5f4591c-b035-4228-b070-69e732790528

3. **Property Management 5-50 Units (LandlordLedger)** — AppFolio has a 50-unit minimum and doesn't want small landlords. Buildium and DoorLoop are complex and expensive. TurboTenant/Innago are free but have no accounting depth and 24% of low-star reviews cite crashes. The LandlordLedger concept (flat $29/mo for up to 30 units, Schedule E tax report built in) is the clearest product concept in the property management space at the right price point. AI-native players arriving this month (Braiin ARIA Dec 2026, Rentec+Weblo Dec 8) = market timing pressure. Score: 94/105 — Key source: https://research.district-ai.com/studies/property_management_rentals/

---

## Deduplication Notes

- **FSM for 1-5 Person Trade Shops**: Maps to `hvac-small-shop-dispatch.md` (HVAC-specific) and broader FSM signal. WorkWing + Crewtavo both fold into this category.
- **STR/Airbnb Bookkeeping**: New file → `str-airbnb-bookkeeping.md` (genuinely distinct from `bookkeeping-accounting.md` which is generic)
- **Property Management (LandlordLedger)**: Update `property-management.md` — same category, significant new competitor data + AI timing pressure
- **AI Phone for Trades ($8K MRR Ops Badger)**: Maps to `ai-voice-receptionist-trades.md` — Conduit AI, Dolfyn.ai fold into same file
- **Clawbolt (Mozilla.ai)**: Maps to `whatsapp-trades-invoicing.md` or `contractor-back-office-ai.md` — commercial version angle
- **Documentorium**: Maps to `ai-quote-invoice-sole-trader.md` — PDF quotes for trades, same concept
- **AveryIQ**: Maps to `property-management.md` — AI-native PM, same category
- **fixRAgent**: Maps to `property-maintenance-coordination.md` — exact PMF match
- **PAX ERP**: Maps to `manufacturing-erp-sme.md` — small manufacturer ERP
- **Invoice Reminder SaaS ($4K MRR)**: Maps to `invoice-auto-followup-trades.md` — already tracked
- **Pet Grooming**: Maps to `pet-grooming.md` — same idea, lighter/cheaper angle
- **COI Compliance**: Maps to `subcontractor-compliance-tracking.md` — same compliance category
