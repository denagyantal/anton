# Idea Evaluation — 2026-12-08

**Sources**: reddit-2026-12-08, hn-indiehackers-2026-12-08, competitor-analysis-2026-12-08, trends-2026-12-08
**Total ideas processed**: 30 unique signals across 4 source files
**Deduplication**: Multiple ideas mapped to existing shortlisted files; 3 genuinely new Tier 1 ideas created

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. Post-Job Review / Rebook / Referral Automation for Trades — Score: 88/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | CraftBoop $29/mo live with early users; OnToolsAI 7 trades live; Ops Badger $8K MRR (VA version); problem thoroughly documented across plumbing, HVAC, landscaping, painters |
| Competitor Weakness | 4/5 | CraftBoop severely underpriced at $29/mo; no SMS delivery; no Jobber/HCP webhook integration; OnToolsAI is templates only; zero dominant player |
| LTD Viability | 5/5 | $99 LTD is very viable; recurring value is high (automated reviews = continuous business impact) |
| No Free Tier | 4/5 | No free post-job automation with SMS for trades |
| Channel Access | 4/5 | r/sweatystartup, r/ContractorsUS, r/HVAC, r/landscaping, Facebook contractor groups |
| Content Potential | 4/5 | "get more Google reviews", "follow up after service jobs", "review automation for contractors" |
| AppSumo Fit | 5/5 | "More Google reviews on autopilot" = extremely compelling AppSumo narrative with immediate tangible ROI |
| Review Potential | 4/5 | Direct measurable impact (review count) = strong reviewer motivation |
| MRR Path | 4/5 | Natural expansion: add re-engagement sequences, seasonal upsells, referral tracking; add FSM integrations |
| Build Feasibility | 4/5 | Webhook triggers from Jobber/HCP → SMS/email sequence via Twilio = 3–4 week build |
| Boring Business Bonus | 4/5 | Plumbers, HVAC techs, landscapers = unglamorous |

**Weighted Total: 88/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Validate Jobber webhook + Twilio SMS flow. Build 5-step post-job sequence (thank you → review → 30-day check-in → rebook → referral). Launch on AppSumo at $99 LTD. Target r/sweatystartup and r/ContractorsUS.
**Risks**:
1. CraftBoop/OnToolsAI could raise prices and add SMS — first-mover needs speed
2. FSM platforms (Jobber, HousecallPro) could add this natively
3. TCPA compliance for SMS marketing = legal overhead
**Key Source Links**:
- https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39
- https://www.indiehackers.com/post/3-days-live-built-for-the-tradespeople-nobody-builds-for-cvMhopGD1uRgpZ1AVTcD
- https://www.reddit.com/r/sweatystartup/comments/mtqixb/i_solved_one_of_the_biggest_problems_in_our/
**Signal Frequency**: 2 IH launches + 1 Reddit validation in 1 day — first identified today

---

### 2. Field Service Analytics / BI Dashboard (Jobber Add-On) — Score: 87/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Active Reddit thread r/FieldService "anyone actually know their numbers?"; contractor survey (28 people) showed everyone does BI in Excel; multiple threads across r/HVAC, r/Contractor, r/ContractorsUS |
| Competitor Weakness | 5/5 | Jobber, HousecallPro, ServiceTitan all COLLECT the data but surface zero BI; Tableau/Looker = enterprise-priced; no purpose-built analytics layer for field service SMBs |
| LTD Viability | 4/5 | $79–99 LTD for analytics connection setup + historical reports is very viable |
| No Free Tier | 4/5 | No free BI layer for trades |
| Channel Access | 4/5 | r/FieldService, r/HVAC, r/ContractorsUS, r/Contractor |
| Content Potential | 4/5 | "HVAC business analytics", "field service job costing", "which jobs are making money" |
| AppSumo Fit | 4/5 | "Find the leaks in your business" = strong AppSumo hook with clear ROI narrative |
| Review Potential | 3/5 | Less tangible than a review spike, but money saved = reviews written |
| MRR Path | 4/5 | Natural recurring value: data refreshes weekly; upsell to multi-FSM platform aggregation |
| Build Feasibility | 4/5 | Jobber + HousecallPro APIs → read data → compute metrics → weekly email = 4–6 week build |
| Boring Business Bonus | 5/5 | HVAC/trades BI = deeply boring |

**Weighted Total: 87/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Confirm Jobber API access to job-level cost data. Build weekly email report: top/bottom 5 jobs by margin, tech performance, callback rate, revenue per truck day. Beta with 5–10 HVAC operators.
**Risks**:
1. Jobber could add BI layer natively (they've been adding features steadily)
2. Data access depends on API completeness — may need Jobber API partnership
3. Operators who can't answer "which jobs make money" may not know to pay for the answer
**Key Source Links**:
- https://www.reddit.com/r/FieldService/comments/1tggzn6/anyone_actually_know_their_numbers_or_are_we_all/
- https://www.reddit.com/r/Contractor/comments/1stuzjk/be_honest_is_project_management_software_actually/
- https://www.reddit.com/r/ContractorsUS/comments/1smcm8c/asked_a_bunch_of_contractors_what_software_they/
**Signal Frequency**: 3 source files confirming this gap today; first identified today

---

### 3. AI Photo-to-Quote Sole Trader App (Landscaper/Gardener/Handyman) — Score: 79/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | HN thread shows founder using manually-built Claude AI quote system with "quite high" conversion rate; confirms demand but not yet paying customers at scale |
| Competitor Weakness | 5/5 | No polished non-technical product for this workflow; Clawbolt is open-source/requires coding; intake-api is GitHub-only |
| LTD Viability | 5/5 | $59–79 LTD is very viable; simple mobile tool |
| No Free Tier | 4/5 | No free AI quote tool for sole-trader trades people |
| Channel Access | 3/5 | r/landscaping, r/handyman, r/mow, garden professional forums, Facebook groups |
| Content Potential | 3/5 | "landscaping estimating app", "quote from phone", "AI estimating app gardener" |
| AppSumo Fit | 4/5 | Mobile-first, before/after (paper to AI), compelling solo entrepreneur narrative |
| Review Potential | 4/5 | Time-saving + revenue-increasing = strong reviewer motivation |
| MRR Path | 3/5 | Could expand to job tracking + invoicing; could become full FSM over time |
| Build Feasibility | 4/5 | Photo → Claude vision → adjustable quote form → PDF proposal → email → invoice trigger = 3–5 week build |
| Boring Business Bonus | 4/5 | Maintenance gardeners, landscapers = unglamorous |

**Weighted Total: 79/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build prototype: take photo → Claude vision generates scoped job description + price estimate → user adjusts → PDF proposal sent via email. Beta with 10 landscapers/gardeners.
**Risks**:
1. AI quote accuracy requires significant prompt engineering and feedback loops
2. Sole traders may not be willing to pay; market could be thin
3. Larger FSM tools (Jobber, Housecall Pro) could add AI quoting
**Key Source Links**:
- https://news.ycombinator.com/item?id=47784724
- https://github.com/mjsweet/intake-api
**Signal Frequency**: First identified today

---

### 4. HVAC Small Shop Dispatch & Invoicing — Score: 98/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/hvac-small-shop-dispatch.md`

Today's data reinforces this at 98/105 (stable):
- Reddit: Multiple solo-to-5-tech FSM gap threads; ServNox/DispatchCore/BluePro indie builders active in the space
- Competitor Analysis: BEST-EVER 7-player pricing matrix — ServiceTitan $245–500/tech/mo; HCP real cost 8.5-9× advertised; Jobber no HVAC-specific workflows; dead zone $79/mo flat confirmed
- Trends: Avoca $125M at $1B valuation; Broccoli $52M (Khosla); Probook $40M (a16z+Sequoia); Rebar $14M Series A; Sophiie AUD $5M — $200M+ VC into trades AI, all targeting mid-market; sub-$150/mo bootstrapped tier structurally wide open
- Google LSA integration (Crewbird) confirmed as differentiator nobody owns at affordable price point

---

### 5. Property Management for Small Landlords (1–50 Units) — Score: 100/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/property-management.md`

Today's data reinforces this at 100/105 (stable):
- Reddit: AppFolio 50-unit minimum; Buildium "cobbling together 3 apps"; 1–15 unit "squeeze zone" confirmed with strong engagement
- Competitor Analysis: LandlordKit concept — flat $19/mo, 1–15 units, zero per-transaction fees, free ACH, photo maintenance, Schedule E; AppFolio effective rate 4× advertised; Buildium hidden fees stack; gap at sub-$30/mo fully-featured confirmed
- Trends: RentValet (early access, 1–50 units, 24/7 AI assistant); MagicDoor AI platform; DoorLoop agentic rebuild; small landlord segment lags well behind enterprise

---

### 6. Auto Repair Shop Management (1–3 Bay Shops) — Score: 100/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/auto-repair-shop-management.md`

Today's competitor analysis "BayOne" concept provides the best-ever documentation:
- Desert between $40/mo (ARI Pro, Digital Wrench — dated) and $179/mo (Tekmetric, AutoLeap — enterprise)
- Shopmonkey 2.0 regression: removed features, 72hr payment settlement, $239–$499/mo
- AutoLeap 60-day cancellation, hides setup fees, mobile-web only
- Mitchell 1 Manager SE "designed in the 90s" rated 1 star on Capterra
- BayOne concept: $79/mo flat, VIN decode → labor times → estimate → customer text → invoice → Stripe payment in 5 steps, DVI photos, QB sync, 160K independent shops in US

---

### 7. Pest Control Route & Compliance — Score: 95/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/pest-control.md`

Today's competitor analysis "PestDesk" provides new gap documentation:
- GorillaDesk: no GPS fleet tracking, SMS extra cost, limited routing
- Chemical compliance absent from ALL affordable general tools
- Recurring billing locked behind expensive tiers (Jobber $90/mo upgrade; HCP $299/mo MAX)
- PestDesk concept: $59/mo flat (unlimited routes), FIFRA chemical logs, recurring billing, SMS included, GPS route sequencing, month-to-month

---

### 8. AI Voice Receptionist for Trades (1–5 Tech Shops) — Score: 88/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/ai-voice-receptionist-trades.md`

Today's data strongly reinforces:
- HN/IH: Conduit AI (HVAC/plumbing), KraftunAI (Czech market, first paying customers), AI voice agency model $300–800/mo per client at 80% margin; Dolfyn.ai (post-call dispatch)
- Trends: Avoca $125M at $1B; virtual receptionist market $4.64B in 2026 → $10.85B by 2035; QuickVOC Product Hunt launch this week
- Reddit: Ops Badger $8K MRR in 2 months (human VA version = validation of pain and WTP at scale)
- Key gap: niche-trade-specific AI receptionists (one trade only) = zero dominant player; horizontal players flooded market

---

### 9. Contractor Back-Office AI Agents — Score: 88/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/contractor-back-office-ai.md`

Today's data adds new delivery channel:
- Clawbolt (Mozilla.ai): WhatsApp/SMS-based AI for contractors — unpaid invoice follow-up, material cost alerts, QB integration — requires no new app to learn
- HN comment: "Services like QuickBooks will eventually just be an MCP server" = validates API-first approach
- WhatsApp-channel version of contractor back-office AI = new wedge for non-technical contractors who live in messaging apps

---

### 10. D2D Field Sales Commission Tracking — Score: 86/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/d2d-field-sales-commission-tracking.md`

Today's HN data reconfirms:
- DASHP: $100K ARR confirmed via Starter Story interview; pest control door-to-door commission tracking
- "What's your company called and how much does it cost?" at first meeting = fastest PMF signal
- Expansion confirmed: same problem in solar, roofing, home security (larger markets)

---

### 11. Craft Brewery Inventory & TTB Compliance — Score: 83/105 *(existing, updated)*

Existing shortlisted idea — see `ideas/shortlisted/craft-brewery-management.md`

Today's HN data adds strongest-ever validation:
- BarBrain (Germany): €50K MRR, 1,000+ paying businesses, team of 10, angel-funded; €52/mo starting, blended CAC €140, payback <4 months
- BarBrain validated model: going door-to-door (literally walking in) works for offline F&B businesses
- #1 churn reason: onboarding friction → first-mover who solves guided setup wins retention
- US opportunity: same playbook for US craft brewery taprooms or food trucks — $29–49/mo, US market still fragmented
- Score updated from 79 → 83

---

## Tier 2: Worth Exploring (Score 55–74)

### Job-Based Crew Scheduling (Not Shift-Based) — Score: 74/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | 9 comments original thread; multiple spreadsheet-breaking threads confirmed |
| Competitor Weakness | 4/5 | Deputy/When I Work = shift model (wrong); Jobber closest but expensive |
| LTD Viability | 4/5 | $59–79 LTD viable |
| No Free Tier | 4/5 | No free job-centric scheduler |
| Channel Access | 4/5 | r/smallbusiness, r/landscaping, r/Roofing |
| Content Potential | 3/5 | "job scheduling app contractors", "crew scheduling landscaping" |
| AppSumo Fit | 3/5 | Narrower market |
| Review Potential | 3/5 | Reviews when payroll chaos solved |
| MRR Path | 3/5 | Could expand to full FSM |
| Build Feasibility | 4/5 | Mobile job board with crew/cost = 3–4 weeks |
| Boring Business Bonus | 4/5 | Cleaning, landscaping = boring |

**Weighted Total: 74/105** (Tier 2 borderline)
**Sources**: https://www.reddit.com/r/smallbusiness/comments/1uuzrtc/scheduling_apps_built_around_jobsprojects/

---

### SaaS Subscription Audit Tool for Small Businesses — Score: 73/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 481 upvotes, 287 comments on main thread; "11 forgotten subscriptions" thread; recurring viral theme |
| Competitor Weakness | 3/5 | Cledara/Ramp exist but are startup-focused; no simple "5-person plumbing company" version |
| LTD Viability | 4/5 | $59–99 LTD very viable; affiliate revenue natural add-on |
| No Free Tier | 3/5 | Manual bank audits = free; some free tools exist |
| Channel Access | 4/5 | r/smallbusiness, r/Entrepreneur |
| Content Potential | 4/5 | "SaaS spend tracker", "small business subscription audit" |
| AppSumo Fit | 4/5 | Very relevant audience |
| Review Potential | 3/5 | People review when they save money |
| MRR Path | 3/5 | Single-use risk — audit once and cancel; affiliate model extends engagement |
| Build Feasibility | 4/5 | Bank API + categorization + alerts = 4–6 weeks |
| Boring Business Bonus | 2/5 | Generic SaaS territory |

**Weighted Total: 73/105** (Tier 2)
**Sources**: https://www.reddit.com/r/Entrepreneur/comments/1s5i577/the_saas_model_is_quietly_falling_apart_for_small/; https://www.reddit.com/r/smallbusiness/comments/1kgksiv/anyone_else_noticing_small_businesses_drowning_in/

---

### Roofing/Contractor Job Card (Photos + Status + Invoice) — Score: 74/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | 26-upvote handyman thread; roofing thread confirmed "you're not alone" |
| Competitor Weakness | 4/5 | CompanyCam photo-only; Jobber full FSM/overpriced; no simple 3-screen tool |
| LTD Viability | 4/5 | $59–79 LTD viable |
| No Free Tier | 4/5 | No free roofing-specific job card app |
| Channel Access | 3/5 | r/Roofing, r/handyman |
| Content Potential | 3/5 | "roofing job management app", "contractor job tracking app" |
| AppSumo Fit | 3/5 | Narrower audience |
| Review Potential | 3/5 | Reviews when job chaos is solved |
| MRR Path | 3/5 | Could expand to full FSM |
| Build Feasibility | 4/5 | Photo + status + invoice = 3–4 weeks |
| Boring Business Bonus | 5/5 | Roofing = deeply boring |

**Weighted Total: 74/105** (Tier 2)
**Sources**: https://www.reddit.com/r/Roofing/comments/1t9xbbv/anyone_else_still_piecing_roofing_jobs_together/; https://www.reddit.com/r/handyman/comments/1w3i9zz/at_what_point_did_you_stop_running_everything/

---

### Managed Hosting of Open-Source FSM (sparQ / Self-Hosted) — Score: 72/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | sparQ 22 upvotes on r/msp; confirms self-hosting appetite but small signal |
| Competitor Weakness | 4/5 | Nobody does "managed open-source FSM hosting for trades" |
| LTD Viability | 4/5 | $129 LTD for 1 year managed hosting is very appealing to self-hosted crowd |
| No Free Tier | 4/5 | The OSS is free but managed = paid |
| Channel Access | 3/5 | r/msp, r/selfhosted, r/homelab |
| Content Potential | 3/5 | "open source field service management", "self-hosted FSM" |
| AppSumo Fit | 3/5 | Tech-savvy audience; moderate AppSumo appeal |
| Review Potential | 3/5 | Niche but loyal reviewers |
| MRR Path | 3/5 | Could expand to migration tool (Jobber → self-hosted) |
| Build Feasibility | 4/5 | Docker + hosting infrastructure = 2–3 weeks |
| Boring Business Bonus | 4/5 | Trades MSPs = boring |

**Weighted Total: 72/105** (Tier 2)
**Sources**: https://www.reddit.com/r/msp/comments/1s3y6x4/we_open_sourced_our_smb_business_platform_agpl/

---

### Dental Front Desk AI / Insurance Verification (Zirco.ai Angle) — Score: 71/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 30+ dental practices spoken to during discovery; insurance verification 2–3 hrs/day confirmed |
| Competitor Weakness | 4/5 | Weave/NexHealth don't do autonomous insurance verification; browser automation moat |
| LTD Viability | 2/5 | HIPAA compliance + ongoing AI costs = LTD difficult |
| No Free Tier | 4/5 | No free dental front desk AI |
| Channel Access | 3/5 | Dental forums, ADA groups |
| Content Potential | 3/5 | "dental insurance verification software", "dental AI receptionist" |
| AppSumo Fit | 2/5 | HIPAA = AppSumo risky |
| Review Potential | 4/5 | High-value problem = strong reviewer motivation |
| MRR Path | 4/5 | Dental front desk = recurring, sticky |
| Build Feasibility | 2/5 | Carrier portal browser automation is technically complex |
| Boring Business Bonus | 5/5 | Dental practices = deeply boring |

**Weighted Total: 71/105** (Tier 2)
**Sources**: https://news.ycombinator.com/item?id=47385090

---

### Veterinary AI Practice Management (AI Scribe Wedge) — Score: 73/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Vetspire (Battery Ventures), Digitail $23M Series B, Lupa AI-first PMS; AVImark/Cornerstone = 20yr-old software |
| Competitor Weakness | 4/5 | Legacy PIMS dominant but aging; solo clinic AI scribe that integrates vs. replaces = new angle |
| LTD Viability | 3/5 | Ongoing AI costs; $499–999 LTD for scribe tool is feasible |
| No Free Tier | 4/5 | No free vet AI tools |
| Channel Access | 3/5 | AVMA forums, veterinary practice groups |
| Content Potential | 3/5 | "AI scribe for veterinarians", "veterinary practice management" |
| AppSumo Fit | 3/5 | Niche professional market |
| Review Potential | 4/5 | Time savings = enthusiastic reviewers |
| MRR Path | 4/5 | Sticky practice software; upsell to billing AI |
| Build Feasibility | 2/5 | PIMS integration complex; regulatory sensitivity |
| Boring Business Bonus | 4/5 | Vet clinics = unglamorous |

**Weighted Total: 73/105** (Tier 2)
**Sources**: https://secure.businesswire.com/news/home/20260813213622/en/Vetspire-the-AI-Operating-System-for-Veterinary-Practices-Receives-a-Significant-Growth-Investment-from-Battery-Ventures

---

### BirdDog / Marina Boat Storage Management — Score: 73/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | BirdDog $330k/mo in adjacent land management = validated asset-management niche |
| Competitor Weakness | 4/5 | No dominant marina/boat storage software sub-$10M revenue tier |
| LTD Viability | 3/5 | Per-slip or per-boat model; $299 LTD viable |
| No Free Tier | 4/5 | No free marina management tools |
| Channel Access | 3/5 | NMMA forums, marina operator groups |
| Content Potential | 3/5 | "marina management software", "boat storage management" |
| AppSumo Fit | 3/5 | Niche but willing buyers |
| Review Potential | 3/5 | Reviews when chaos solved |
| MRR Path | 4/5 | Annual seasonal billing model = recurring naturally |
| Build Feasibility | 3/5 | Slip management + haul-out + liveaboard = moderate complexity |
| Boring Business Bonus | 5/5 | Marina management = deeply boring |

**Weighted Total: 73/105** (Tier 2)
**Sources**: https://www.indiehackers.com/product/birddog

---

### Small Trucking Digitization (Mobile BOL Scanner + Invoice) — Score: 72/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | RoxStart, DispatchMVP, Truckpedia all launched; McLeod/MercuryGate = enterprise only |
| Competitor Weakness | 4/5 | Small fleet (1–20 trucks) = nobody owns this; paper BOL = still the standard |
| LTD Viability | 3/5 | $299–499 LTD for specific tool (BOL scanner + invoice) viable |
| No Free Tier | 4/5 | No free trucking ops tools |
| Channel Access | 3/5 | Trucking FB groups, CDL forums |
| Content Potential | 3/5 | "BOL invoicing app trucking", "small fleet dispatch software" |
| AppSumo Fit | 3/5 | Trucking owner-operators are cost-sensitive |
| Review Potential | 3/5 | Reviews when compliance chaos resolved |
| MRR Path | 4/5 | IFTA compliance = recurring annual need |
| Build Feasibility | 3/5 | BOL scanning + invoice generation = 3–5 weeks |
| Boring Business Bonus | 5/5 | Trucking = deeply boring |

**Weighted Total: 72/105** (Tier 2)
**Sources**: https://www.manilatimes.net/2026/06/16/tmt-newswire/globenewswire/roxstart-ai-logistics-launches-agentic-ai-platform-built-for-the-small-to-mid-sized-brokers-and-carriers-overlooked-by-current-ai-solutions/2366508

---

### SaaS Stack Consolidation (Flat-Price Bundle for Service Businesses) — Score: 66/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 113 upvotes, 481 upvotes on related threads; viral theme |
| Competitor Weakness | 3/5 | Zoho too complex; HoneyBook/17hats have audiences but competitors exist |
| LTD Viability | 3/5 | 5 tools in 1 = higher LTD price justified but complex |
| No Free Tier | 3/5 | Many free alternatives exist per category |
| Channel Access | 4/5 | r/smallbusiness, r/Entrepreneur |
| Content Potential | 3/5 | "all-in-one small business software" |
| AppSumo Fit | 4/5 | Compelling bundle narrative |
| Review Potential | 3/5 | Reviews when bills reduced |
| MRR Path | 3/5 | Naturally recurring |
| Build Feasibility | 2/5 | 5 integrated tools = enormous scope |
| Boring Business Bonus | 2/5 | Generic SaaS territory |

**Weighted Total: 66/105** (Tier 2)
**Sources**: https://www.reddit.com/r/smallbusiness/comments/1s8qtor/if_your_company_is_paying_for_10_software/; https://www.reddit.com/r/smallbusiness/comments/1nfyeh9/any_other_business_owners_sick_of_paying_per_user/

---

### No-Code Workflow Builder for Trades (Dalton Mills Model) — Score: 55/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | Dalton Mills $9.2M validates interest; Replit-for-trades concept compelling |
| Competitor Weakness | 3/5 | Dalton Mills IS the competitor — build templates/workflows for their platform instead |
| LTD Viability | 2/5 | Platform play = not LTD-friendly |
| No Free Tier | 3/5 | Templates could be standalone products |
| Channel Access | 3/5 | Same as trades channels |
| Content Potential | 3/5 | "HVAC workflow automation" |
| AppSumo Fit | 2/5 | Platform = poor AppSumo fit |
| Review Potential | 3/5 | Templates with strong use cases get reviews |
| MRR Path | 3/5 | Template marketplace model |
| Build Feasibility | 1/5 | Full platform = months+ of development |
| Boring Business Bonus | 3/5 | Workflow tools = mid-boring |

**Weighted Total: 55/105** (Tier 2 barely)
**Sources**: https://daltonmills.com/resources/fieldnotes/dalton-mills-raises-9m-to-build-the-platform-for-trades

---

## Tier 3: Weak / Pass (Score <55)

| Idea | Score | Reason |
|------|-------|--------|
| UK Letting Agency Software (LettingGuru) | N/A | UK-specific regulatory compliance; not relevant to US-focused team; distribution challenge too large |
| DockOps (Hull Cleaning FSM) | 51/105 | Hyper-niche validates the model, not a direct opportunity; 6 paying businesses = validation reference only; TAM too small for our targets |
| Open-Source FSM (sparQ as reference) | Tier 3 | The managed hosting angle scored 72 (Tier 2) but the OSS itself is not a product opportunity — it's a reference implementation |

---

## Top 3 Recommendations

1. **Post-Job Review / Rebook / Referral Automation** — Score: 88/105 — "Automated review requests + re-booking sequences for trades via SMS/email after every job, Jobber webhook integrated — CraftBoop validated the market at $29/mo but left $60/mo and SMS on the table." — Key sources: https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39 / https://www.reddit.com/r/sweatystartup/comments/mtqixb/

2. **Field Service Analytics / BI Dashboard** — Score: 87/105 — "Weekly gross margin by job, tech performance leaderboard, callback rate, revenue per truck day — none of this is in Jobber or HousecallPro; trades operators do it manually in Excel every Sunday." — Key source: https://www.reddit.com/r/FieldService/comments/1tggzn6/anyone_actually_know_their_numbers_or_are_we_all/

3. **AI Photo-to-Quote Sole Trader App** — Score: 79/105 — "Snap photos, Claude vision generates scoped proposal with pricing, one-tap PDF + email send, then auto-creates invoice when job completes — perfect for the 1-person landscaper/handyman who doesn't want new software to learn." — Key source: https://news.ycombinator.com/item?id=47784724

---

## Signal Cross-References (Existing Shortlisted Updates)

| File | Today's Signal | Score Change |
|------|---------------|-------------|
| `hvac-small-shop-dispatch.md` | QUAD-source: competitor analysis 7-player matrix; Reddit indie builder wave; Trends $200M+ VC confirming mid-market gap | 98 → 98 (stable) |
| `property-management.md` | QUAD-source: competitor analysis LandlordKit gap at 1-15 units; Reddit 10-80 unit squeeze; Trends AI property management wave | 100 → 100 (max, stable) |
| `auto-repair-shop-management.md` | BEST-EVER competitor data: BayOne concept, Mitchell 1 "designed in 90s", AutoLeap traps, Shopmonkey regression | 100 → 100 (max, stable) |
| `pest-control.md` | PestDesk concept: GorillaDesk gap documentation (no GPS, SMS add-on, chemical compliance absent at affordable tier) | 95 → 95 (stable) |
| `ai-voice-receptionist-trades.md` | Conduit AI, KraftunAI, Ops Badger $8K MRR, Avoca $1B reconfirm, $300-800/mo per client model | 88 → 88 (stable) |
| `d2d-field-sales-commission-tracking.md` | dashp IH Starter Story interview — $100K ARR confirmed, "What's your company called?" PMF signal | 86 → 86 (stable) |
| `craft-brewery-management.md` | BarBrain €50K MRR, 1,000+ businesses, door-to-door sales model validation, US angle | 79 → 83 (↑4) |
| `contractor-back-office-ai.md` | Clawbolt WhatsApp/SMS delivery channel angle; Mozilla.ai validation of concept | 88 → 88 (stable) |
