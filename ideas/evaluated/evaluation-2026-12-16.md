# Idea Evaluation — 2026-12-16

**Sources evaluated**: reddit-2026-12-16, hn-indiehackers-2026-12-16, competitor-analysis-2026-12-16, trends-2026-12-16
**Total ideas evaluated**: 24 distinct signals (12 Reddit, 12 HN/IH/Competitor/Trends)
**Deduplication applied**: Yes — 10 ideas mapped to existing shortlisted files; 11 new files created

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. Solo Contractor Job Profitability Tracker — Score: 95/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | 473K+ specialty contractors in US; recurring pain across r/Contractor, r/handyman, r/Construction |
| Competitor Weakness | 5/5 | 10 | Joist ($8-32/mo) stops at estimates; no actual-vs-estimate comparison exists in any affordable tool |
| LTD Viability | 5/5 | 10 | $59 LTD for solo contractors is a natural impulse buy — same price as 1 job |
| No Free Tier | 4/5 | 4 | No free job costing tool for trades |
| Channel Access | 5/5 | 10 | r/Contractor (500K+), r/handyman, r/Construction, r/lawncare, r/EntrepreneurRideAlong |
| Content Potential | 4/5 | 4 | "job costing app contractors", "estimate vs actual contractor" — real search intent |
| AppSumo Fit | 5/5 | 10 | "Know if your job made money before the check clears" = strong AppSumo pitch |
| Review Potential | 3/5 | 3 | Moderate — solo contractors share in community but not heavy reviewers |
| MRR Path | 4/5 | 12 | $19-29/mo ongoing job tracking; upsell to multi-job reporting |
| Build Feasibility | 5/5 | 10 | 3 features only: estimates + actuals tracking + profit dashboard; 2-3 week MVP |
| Boring Business Bonus | 5/5 | 10 | Solo trade contractors = deeply boring, non-technical, loyal once adopted |

**Total: 95/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Survey r/Contractor on current stack; build MVP (estimate + cost tracking + profit dashboard); launch AppSumo at $59 LTD
**Risks**: (1) Many contractors don't track job costs at all — habit formation required; (2) Joist could add profit dashboard; (3) Feature creep toward full FSM
**Key Source Links**:
- https://www.microgaps.com/gaps/contractor-job-estimate-profitability-tracker
- https://www.reddit.com/r/Contractor/comments/estimating-invoicing/
- https://www.reddit.com/r/handyman/comments/jobber-too-pricey/
**Signal Frequency**: 1st appearance (new idea today, 4+ subreddits confirming same pain)

---

### 2. Small Landlord Financial Intelligence (LandlordLedger) — Score: 90/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | 17M US individual landlords; Stessa validates bank sync; Plaid ecosystem proves demand |
| Competitor Weakness | 5/5 | 10 | No tool combines: bank sync + Schedule E tax prep + rent increase calculator + lease renewal automation |
| LTD Viability | 4/5 | 8 | $79 LTD "pays for itself at tax time, year 1" = crystal clear ROI conversion |
| No Free Tier | 3/5 | 3 | Stessa has free bank sync tier — partial overlap at the low end |
| Channel Access | 5/5 | 10 | r/Landlord (200K+), r/realestateinvesting (1.9M), BiggerPockets forums |
| Content Potential | 5/5 | 5 | "landlord tax software", "Schedule E worksheet 2026", "how to track rental income" |
| AppSumo Fit | 5/5 | 10 | "Save 10 hrs at tax time and $200 CPA fees" = classic AppSumo ROI story |
| Review Potential | 4/5 | 4 | Landlords will review if it saves real money at tax time |
| MRR Path | 4/5 | 12 | Annual plan natural (tax year); per-property upsell; lease doc add-ons |
| Build Feasibility | 4/5 | 8 | Plaid + categorization + Schedule E PDF export + rent increase logic = 3-4 week MVP |
| Boring Business Bonus | 4/5 | 8 | Small landlord financial admin = deeply unglamorous |

**Total: 90/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build LandlordLedger: Plaid bank sync → auto-categorize by property → Schedule E worksheet → rent increase calculator
**Risks**: (1) Stessa is free and has bank sync — need to differentiate clearly on tax prep + rent intelligence; (2) Real estate market slowdown reduces new landlord formation; (3) State-specific tax rules add complexity
**Key Source Links**:
- https://www.turbotenant.com/property-management-software/best-property-management-software-for-small-landlords/
- https://practicallandlord.co/best-property-management-software-small-landlords
- https://www.clarybook.com/blog/accounting-software-small-landlords/
**Signal Frequency**: 1st appearance as distinct "financial intelligence" product; existing property management idea already in portfolio at 100/105

---

### 3. AI Missed-Call Receptionist + Dispatch for Trades — Score: 88/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Avoca AI $1B unicorn; multiple IH/HN builders validating; Reddit 22-comment thread with no consensus winner |
| Competitor Weakness | 4/5 | 8 | No affordable unified package: AI call answering + scheduling + dispatch + follow-up + invoicing exists under $200/mo |
| LTD Viability | 3/5 | 6 | AI call answering has per-minute costs — pure LTD hard; core scheduling/dispatch at $299 LTD viable |
| No Free Tier | 4/5 | 4 | No free AI receptionist tools for trades |
| Channel Access | 5/5 | 10 | r/smallbusiness, r/sweatystartup, r/HVAC, every trade subreddit |
| Content Potential | 4/5 | 4 | "AI receptionist for HVAC", "missed call recovery for plumbers" |
| AppSumo Fit | 4/5 | 8 | "Never lose a job to voicemail again" = strong AppSumo hook |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 5/5 | 15 | High-retention subscription (missed calls = lost jobs = owners feel pain daily) |
| Build Feasibility | 4/5 | 8 | Vapi/Twilio + scheduling logic = achievable in 3-4 weeks; wedge at call answering alone first |
| Boring Business Bonus | 5/5 | 10 | HVAC/plumbing/electrical = deeply boring |

**Total: 88/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Start with AI call answering wedge at $49/mo; integrate with existing FSM via webhooks (Jobber, Housecall Pro); expand to full unified dispatch
**Risks**: (1) Usage costs make LTD/AppSumo economics difficult; (2) Multiple funded players (Avoca, Conduit, Dolfyn) validating same space; (3) Requires trade-specific scripts and workflows to differentiate from generic voice AI
**Key Source Links**:
- https://www.reddit.com/r/smallbusiness/comments/1t346dm/how_do_small_service_businesses_handle_missed/
- https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HfU7QyKGE
- https://news.ycombinator.com/item?id=47138087 (Conduit AI)
- https://www.ideafast.pro/pains/sweatystartup
**Signal Frequency**: 1st dedicated file — multiple builders validating simultaneously

---

### 4. Google LSA Attribution CRM for Home Services — Score: 87/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Google LSA is primary paid channel for home services; Crewbird has early paying users (3x ROAS confirmed) |
| Competitor Weakness | 5/5 | 10 | Zero FSM tools natively integrate Google Ads API for attribution; ServiceTitan/Jobber both blind to LSA ROI |
| LTD Viability | 4/5 | 8 | LSA integration unique enough to command one-time fee |
| No Free Tier | 4/5 | 4 | No free LSA attribution tools for home services |
| Channel Access | 4/5 | 8 | Home service Facebook groups, r/HVAC, r/smallbusiness |
| Content Potential | 4/5 | 4 | "Google Local Service Ads for HVAC", "LSA ROI tracking" |
| AppSumo Fit | 4/5 | 8 | Specific "see your real Google ad ROI" = clear AppSumo hook |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | % of ad spend or flat $99/mo; Google expands LSA = growing market |
| Build Feasibility | 4/5 | 8 | Google Ads API + simple CRM = 3-4 week MVP; Crewbird proving it |
| Boring Business Bonus | 5/5 | 10 | Home services = deeply boring |

**Total: 87/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build narrow "LSA Attribution + CRM" for one trade vertical; carpet cleaning is proven (Crewbird); HVAC has the larger market
**Risks**: (1) Google could add better analytics to LSA dashboard; (2) Crewbird has head start; (3) Narrow ICP — only businesses spending on LSA
**Key Source Links**:
- https://news.ycombinator.com/item?id=50418273 (Crewbird Show HN)
- https://getcrewbird.com
**Signal Frequency**: 1st appearance

---

### 5. D2D Sales Commission Tracking (Pest Control / Adjacent Verticals) — Score: 87/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 5/5 | 15 | Dashp at $100K+ ARR ($8,333 MRR), 1 founder, 0 employees — clearest possible PMF signal |
| Competitor Weakness | 5/5 | 10 | All D2D verticals still on spreadsheets/email; Dashp only plays pest control |
| LTD Viability | 3/5 | 6 | Per-seat model natural; LTD possible but seasonality (summer pest control) complicates it |
| No Free Tier | 4/5 | 4 | No free D2D commission tools in any vertical |
| Channel Access | 4/5 | 8 | Pest control FB groups, solar sales forums, r/sales |
| Content Potential | 3/5 | 3 | "commission tracking app for sales reps", "door to door sales software" |
| AppSumo Fit | 3/5 | 6 | Niche but clear use case; B2B tool for door-to-door sales managers |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Seat-based contracts ($10-30/rep/mo); seasonal companies = 6-9 month subs |
| Build Feasibility | 5/5 | 10 | Simple commission tracking = easy MVP; core: rep entry → payout calculation → visibility |
| Boring Business Bonus | 5/5 | 10 | Pest control, roofing storm chasers, home security D2D = deeply boring |

**Total: 87/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Clone Dashp model for solar D2D sales teams (larger market than pest control); $10-30/rep/mo; focus on real-time pay visibility during 10+ hr door-knocking days
**Risks**: (1) Dashp has head start in pest control; (2) Seasonality = revenue fluctuation; (3) Small companies → hard to find; channel is key
**Key Source Links**:
- https://www.starterstory.com/stories/dashp
- https://dashp.io
**Signal Frequency**: 1st appearance — Dashp PMF at $100K ARR validates the model

---

### 6. Dental Front Desk AI (Insurance Verification Focus) — Score: 82/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 5/5 | 15 | Dental practices pay $40-50K/yr for front desk staff with 40% turnover; Zirco.ai has 30+ discovery calls at beta |
| Competitor Weakness | 5/5 | 10 | No SaaS handles end-to-end: insurance verification (Availity portal) + AI scheduling + EMR integration + SMS reminders |
| LTD Viability | 2/5 | 4 | HIPAA compliance tools need ongoing updates; LTD less suitable |
| No Free Tier | 4/5 | 4 | No free dental front desk tools |
| Channel Access | 4/5 | 8 | Dental practice management FB groups, dental assistants forums, dental office manager communities |
| Content Potential | 4/5 | 4 | "dental insurance verification software", "dental front desk software" |
| AppSumo Fit | 2/5 | 4 | HIPAA concerns reduce AppSumo appeal; direct dental community sales better |
| Review Potential | 4/5 | 4 | Dental offices leave detailed software reviews |
| MRR Path | 5/5 | 15 | Clear $299-499/mo per practice; insurance verification alone = 2-3 hrs/day saved |
| Build Feasibility | 3/5 | 6 | HIPAA compliance + Availity integration complex; Playwright for portal automation is creative but fragile |
| Boring Business Bonus | 4/5 | 8 | Dental admin = deeply unglamorous |

**Total: 82/105**

**Verdict**: EXPLORE FURTHER (start with insurance verification standalone before full front desk)
**Decision Status**: NEW
**Next Steps**: Build standalone dental insurance verification tool ($199-499/mo); avoid full front desk scope initially; validate HIPAA/Availity integration complexity
**Risks**: (1) HIPAA compliance requires legal/security investment; (2) Availity portal automation via Playwright is fragile (UI changes break it); (3) Zirco.ai is ahead; (4) EMR integration (Dentrix, Open Dental) requires partnership or complex API work
**Key Source Links**:
- https://news.ycombinator.com/item?id=47385090 (Zirco.ai HN)
- https://zircoai.vercel.app/
**Signal Frequency**: 1st appearance

---

### 7. DOT Compliance Copilot for Owner-Operators — Score: 80/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Owner-operators fined constantly for HOS/inspection/drug-test compliance errors; real recurring cost |
| Competitor Weakness | 5/5 | 10 | No cheap DOT compliance checklist + reminder tool for 1-5 truck operators |
| LTD Viability | 3/5 | 6 | Regulations change; tool needs updates; MRR model better |
| No Free Tier | 3/5 | 3 | Some basic ELD apps include HOS (mandated by law); DOT safety compliance broader |
| Channel Access | 4/5 | 8 | r/Truckers, owner-operator Facebook groups, CDL communities, OOIDA forums |
| Content Potential | 4/5 | 4 | "DOT compliance app owner operator", "DOT audit checklist", "trucking safety software" |
| AppSumo Fit | 3/5 | 6 | Niche but high compliance anxiety = willing to pay |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Compliance = ongoing (regulations change annually); $29-49/mo natural |
| Build Feasibility | 4/5 | 8 | Checklist + reminder + deadline tracking = achievable; HOS logs more complex |
| Boring Business Bonus | 4/5 | 8 | Trucking compliance = deeply boring |

**Total: 80/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build DOT compliance checklist app: vehicle inspection records, drug testing schedules, insurance cert reminders, CSA score tracking — $29-49/mo
**Risks**: (1) ELD mandates mean HOS already handled by ELD vendors; (2) DOT regulations change frequently = maintenance overhead; (3) Small operators don't adopt software proactively
**Key Source Links**:
- https://finance.yahoo.com/small-business/articles/roxstart-ai-logistics-launches-agentic-120000328.html
- https://dispatchmvp.ai/dispatch-software-small-fleets
- https://truckpedia.io/resources/best-trucking-software-small-fleets
**Signal Frequency**: 1st appearance (from trends scan)

---

### 8. Veterinary Practice Clinical-to-Billing AI — Score: 77/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Digitail 10K+ vet professionals; Shepherd $299/mo; $615B US veterinary market growing |
| Competitor Weakness | 4/5 | 8 | AI scribe becoming commodity; clinical-to-billing automation (15-20% missed charges per visit) is specific white space |
| LTD Viability | 3/5 | 6 | Clinical tools need ongoing updates; LTD at $299-499 possible for small clinic segment |
| No Free Tier | 3/5 | 3 | Some basic PIMS have free tiers |
| Channel Access | 3/5 | 6 | Vet practice forums, FB groups for practice managers |
| Content Potential | 3/5 | 3 | "veterinary billing software", "vet SOAP note to invoice" |
| AppSumo Fit | 3/5 | 6 | Possible but trust concerns for clinical tools |
| Review Potential | 4/5 | 4 | Vets and practice managers review software actively |
| MRR Path | 5/5 | 15 | Clear $200-500/mo per practice; charge capture ROI is obvious (15-20% missed) |
| Build Feasibility | 3/5 | 6 | SOAP note parsing + charge list generation = achievable via API; PIMS integration complex |
| Boring Business Bonus | 4/5 | 8 | Veterinary admin = deeply unglamorous |

**Total: 77/105**

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Next Steps**: Build SOAP-to-charge-list MVP using existing dictation API (Whisper); position as "clinical charge capture" add-on to Digitail/Shepherd rather than full PIMS replacement
**Risks**: (1) Clinical liability if AI misses charges; (2) PIMS integrations require partnerships; (3) Market may be too small (only 30K vet clinics in US)
**Key Source Links**:
- https://www.deelo.ai/blog/best-veterinary-software-2026
- https://www.daysmart.com/vet/resources/top-veterinary-ai-software-tools-in-2026-how-they-can-help-your-practice/
- https://resources.rework.com/tools/ai-tools/best-ai-tools-for-veterinary-clinics-2026
**Signal Frequency**: 1st appearance (trends scan)

---

### 9. Gym & Fitness Studio Software (Reliability Over Features) — Score: 77/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | 41K+ gyms in US; $35B boutique fitness market; every major platform has "AVOID" Reddit posts |
| Competitor Weakness | 5/5 | 10 | Glofox/PushPress/Mindbody/WellnessLiving all have recurring "avoid" posts; pricing integrity issues universal |
| LTD Viability | 3/5 | 6 | Member-count pricing doesn't translate cleanly to LTD; $199 LTD for <100 members possible |
| No Free Tier | 3/5 | 3 | Some basic booking tools are free for small studios |
| Channel Access | 4/5 | 8 | r/gymowner, r/crossfit, r/yoga, r/pilates, boutique fitness Facebook groups |
| Content Potential | 3/5 | 3 | "gym management software", "Mindbody alternative" — but crowded content space |
| AppSumo Fit | 3/5 | 6 | "Gym software that doesn't creep pricing or force AI" = clear narrative |
| Review Potential | 3/5 | 3 | Studio owners leave reviews when frustrated, not proactively |
| MRR Path | 4/5 | 12 | $49-99/mo per studio; member growth = natural upsell |
| Build Feasibility | 4/5 | 8 | Class scheduling + member check-in + billing = standard SaaS patterns |
| Boring Business Bonus | 3/5 | 6 | Boutique fitness not deeply boring — it's somewhat aspirational/lifestyle |

**Total: 77/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Target specifically CrossFit boxes and yoga studios fleeing Glofox pricing; compete purely on flat pricing + reliability + no forced AI add-ons
**Risks**: (1) Competitor (Zen Planner, Pike13) could cut pricing; (2) Member-count pricing limits LTD economics; (3) Payment processing integration complexity
**Key Source Links**:
- https://vibefam.com/mindbody-reviews-reddit-2026/
- https://vibefam.com/gym-management-software-reddit-2026/
- https://www.capterra.com/p/136861/Glofox/reviews/
**Signal Frequency**: 1st appearance

---

### 10. Small Business Payroll for Tiny Teams (< 15 Employees) — Score: 77/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 5/5 | 15 | 109 upvotes on Reddit = highest signal in today's scan; 6M+ US small businesses with employees |
| Competitor Weakness | 4/5 | 8 | Gusto/ADP complex for <15-person companies; real gap at $19/mo for simple tax-compliant payroll |
| LTD Viability | 3/5 | 6 | Tax filing liability is recurring by nature; $99 LTD for software-only viable |
| No Free Tier | 3/5 | 3 | Wave Payroll free for limited use; Gusto has discounted entry |
| Channel Access | 4/5 | 8 | r/smallbusiness (109-upvote thread), r/Entrepreneur, r/accounting |
| Content Potential | 4/5 | 4 | "simple payroll software small business", "best payroll for 5 employees" |
| AppSumo Fit | 3/5 | 6 | Yes but tax compliance concerns moderate enthusiasm |
| Review Potential | 3/5 | 3 | Moderate — most reviews are platform comparison articles |
| MRR Path | 4/5 | 12 | Recurring by nature (monthly payroll); per-employee upsell natural |
| Build Feasibility | 3/5 | 6 | Federal tax calculation achievable; state variations = significant complexity |
| Boring Business Bonus | 3/5 | 6 | Payroll = unglamorous; not trade-specific but a universal small business pain |

**Total: 77/105**

**Verdict**: EXPLORE FURTHER (high signal but regulatory complexity warrants caution)
**Decision Status**: NEW
**Next Steps**: Survey target market on current stack; validate whether $19/mo flat (all federal taxes, simple state tax) has PMF before building state-specific compliance
**Risks**: (1) Tax calculation is hard — state variations alone = months of compliance work; (2) Wave Payroll is free and functional for the simplest cases; (3) Regulatory liability risk if tax errors occur
**Key Source Links**:
- https://www.reddit.com/r/smallbusiness/comments/1nwzmtb/what_is_the_best_small_business_payroll_software/ (109 upvotes)
- https://www.reddit.com/r/smallbusiness/comments/1pviibf/whats_the_best_payroll_software_for_small_businesses/ (58 upvotes, 110 comments)
- https://businessideasdb.com/idea/small-business-payroll-replacing-spreadsheets
**Signal Frequency**: 1st appearance

---

### 11. Hazmat Small Fleet Routing (4-20 Trucks) — Score: 75/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 3/5 | 9 | $12B+ US hazmat/industrial waste hauling; direct Reddit signal (8 upvotes, 21 comments) |
| Competitor Weakness | 5/5 | 10 | Zero mid-market tools understand hazmat manifests, waste type restrictions, DOT compliance |
| LTD Viability | 4/5 | 8 | High compliance value = $199-299 LTD viable (can't risk non-compliance) |
| No Free Tier | 4/5 | 4 | No free hazmat routing tools |
| Channel Access | 3/5 | 6 | r/TruckDispatchers, environmental services forums, NWRA (National Waste & Recycling Association) |
| Content Potential | 3/5 | 3 | "hazmat fleet management software", "waste manifest tracking" |
| AppSumo Fit | 3/5 | 6 | Niche but high pain — compliance = must-have |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Compliance = ongoing ($99-199/mo); manifest generation = recurring |
| Build Feasibility | 3/5 | 6 | Hazmat manifest compliance requires domain knowledge; DOT regulations complex |
| Boring Business Bonus | 4/5 | 8 | Hazmat waste hauling = deeply boring |

**Total: 75/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Validate with 5 hazmat operators; build manifest tracking + route optimization + disposal site constraints; $99-199/mo
**Risks**: (1) Small market of operators (~5K in US); (2) DOT hazmat compliance is complex and varies by waste type; (3) Existing BOL software may be hard to displace
**Key Source Links**:
- https://www.reddit.com/r/TruckDispatchers/comments/1m9bqi1/small_dispatch_software/
- https://businessideasdb.com/reddit-business-ideas/TruckDispatchers
**Signal Frequency**: 1st appearance

---

## Tier 1 — Existing Ideas Updated with Today's Signal

The following existing shortlisted ideas received new signal today (Signal History rows appended to their respective files):

| Existing File | Current Score | New Signal Source | Notes |
|---|---|---|---|
| `hvac-small-shop-dispatch.md` | 98/105 | reddit, hn-indiehackers, competitor-analysis, trends | Offline-first angle + Crewtavo/WorkWing AGPL competitors + AI OS for Trades ($200M+ VC); score stable 98/105 |
| `property-management.md` | 100/105 | reddit, competitor-analysis, trends | DoorLoop-specific "hot garbage" Reddit post + AI property management wave (RentValet, Braiin, Propagentic); score stable 100/105 |
| `auto-repair-shop-management.md` | 100/105 | reddit, competitor-analysis, trends | ShopSimple concept; ShopSynq AI $79/mo new entrant; solo mechanic market 160K+ shops confirmed; score stable 100/105 |
| `landscaping-lawn-care.md` | 99/105 | competitor-analysis, trends | Service Autopilot post-Xplor exodus NOW; DeepLawn aerial measurement API; LawnDesk concept; score stable 99/105 |
| `lawn-chemical-tracking-route.md` | 95/105 | competitor-analysis | SA exodus creates window; DeepLawn aerial measurement as instant quoting feature; score stable 95/105 |
| `dumpster-rolloff-rental.md` | 84/105 | reddit | Roll-off dispatch pain confirmed: 7 trucks, 18-22 jobs/day, whiteboard+Excel+WhatsApp still the stack; CurbWaste only discovery; score ↑86/105 |
| `invoice-auto-followup-trades.md` | 94/105 | reddit | Sweatystartup 86/100 pain signal for unpaid invoice chasing confirmed; $19-29/mo standalone utility; Chaser targets mid-market; score stable 94/105 |
| `post-job-follow-up-automation.md` | 97/105 | hn-indiehackers | CraftBoop launched ($29/mo, 14-day trial); SMS-first version is better angle; photo proof of work trigger = differentiation; score stable 97/105 |
| `cleaning-service-management.md` | (current) | reddit, hn-indiehackers | Commercial/post-construction quote calculator gap; BlastoClean IH exceptional engagement (100+ comments); ZenMaid $3M/yr validates ceiling |
| `hvac-maintenance-agreements.md` | (current) | hn-indiehackers | Breezy $250K ARR in 9 months confirmed; maintenance plan state machine = moat; $0 → $250K ARR = fastest HVAC validation on record |

---

## Tier 2: Worth Exploring (Score 55-74)

### Drayage / Port Trucking Dispatch Software — Score: 71/105

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 3/5 | 9 | LA/Long Beach is largest US port complex; thousands of small drayage carriers; direct Reddit wish signal |
| Competitor Weakness | 4/5 | 8 | All tools $5K+/mo; hyper-specific port workflows unserved |
| LTD Viability | 3/5 | 6 | Partial — recurring dock appointments; $299 LTD for small fleets |
| No Free Tier | 4/5 | 4 | No free drayage tools |
| Channel Access | 3/5 | 6 | r/TruckDispatchers, drayage broker groups, LA-area trucking forums |
| Content Potential | 3/5 | 3 | "drayage dispatch software", "port trucking software" |
| AppSumo Fit | 3/5 | 6 | Niche but clear underdog pricing story |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Recurring dock appointments + compliance; $149-499/mo |
| Build Feasibility | 3/5 | 6 | Port-specific workflows (vessel tracking, chassis management) require domain knowledge |
| Boring Business Bonus | 4/5 | 8 | Port trucking logistics = boring |

**Total: 71/105**

**Verdict**: EXPLORE FURTHER — validate with 5 LA-area drayage operators before building; niche domain knowledge required
**Key Source Links**:
- https://www.reddit.com/r/TruckDispatchers/comments/1knml9h/any_good_software_for_los_angeles_port_dispatching/
- https://businessideasdb.com/reddit-business-ideas/TruckDispatchers

---

## Tier 3: Weak / Pass (Score < 55)

| Idea | Why Pass |
|---|---|
| **Embedded Finance in Vertical SaaS** | Strategic model for established platforms — requires $10M+ scale and lending partnerships; not a micro-SaaS entry point |
| **Outcome-Based Pricing** | This is a go-to-market strategy, not a product — apply to existing products rather than build |
| **Meta-Signal: Boring Business Beats AI Wrappers** | Macro trend reinforcing our thesis — no specific product to build |
| **Frontline/Deskless Worker Tools (generic)** | Too broad; better to build specific trade tools than a generic deskless worker platform |

---

## Top 3 Recommendations

1. **Solo Contractor Job Profitability Tracker** — Score: 95/105 — "Know exactly whether your last job made money before the check clears" — 3 features, 2-3 week build, $59 LTD — https://www.microgaps.com/gaps/contractor-job-estimate-profitability-tracker

2. **Small Landlord Financial Intelligence (LandlordLedger)** — Score: 90/105 — "Save 10 hours at tax time and $200 in CPA fees — connects to your bank, categorizes by property, generates your Schedule E" — Plaid + PDF export = clear ROI story — https://practicallandlord.co/best-property-management-software-small-landlords

3. **AI Missed-Call Receptionist + Dispatch for Trades** — Score: 88/105 — "Never lose a job to voicemail again — AI answers your calls, books the job, sends the invoice" — Avoca $1B validates the market; affordable wedge-in at $49/mo call answering — https://www.ideafast.pro/pains/sweatystartup

---

## Signal Cross-Reference

| Theme | Ideas Confirming | Signal Strength |
|---|---|---|
| FSM for small trades (HVAC/plumbing/electrical) | Offline-first app (reddit), HVAC Solo (competitor), WorkWing/Crewtavo (HN), AI OS for Trades (trends) | ★★★★★ Overwhelming |
| Property management dissatisfaction | DoorLoop refugees (reddit), LandlordLedger (competitor), Small Landlord AI (trends) | ★★★★☆ Strong |
| Auto repair shop modernization | Solo repair shop (reddit), ShopSimple (competitor), Auto AI (trends) | ★★★★☆ Strong |
| Lawn care / landscaping software exodus | LawnDesk (competitor), Lawn AI (trends), Chemical tracking (ongoing) | ★★★★☆ Strong |
| Post-job follow-up automation | CraftBoop (HN/IH), invoice chasing (reddit) | ★★★☆☆ Moderate |
| Trucking/logistics fragmentation | Roll-off dispatch, Drayage, Hazmat fleet | ★★★☆☆ Moderate |
