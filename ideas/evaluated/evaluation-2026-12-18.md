# Idea Evaluation — 2026-12-18

**Sources today**: reddit-2026-12-18, hn-indiehackers-2026-12-18, competitor-analysis-2026-12-18, trends-2026-12-18
**Ideas evaluated**: 25+ distinct signals across 4 sources
**Existing shortlisted files checked**: lawn-chemical-tracking-route, cleaning-service-management, hvac-maintenance-agreements, hvac-refrigerant-compliance, auto-repair-shop-management, chiropractic-practice, ai-missed-call-receptionist-trades, property-management, bar-inventory-management, dental-practice, gc-job-costing, prior-authorization-automation, gym-fitness-management, ai-solo-contractor-phone-invoicing, cash-flow-forecasting, freight-broker-crm

---

## Tier 1: Strong Opportunities (Score 75+)

### Solo Contractor Quote-to-Payment Pipeline — Score: 92/105
*(NEW — no existing shortlisted file covers this specific gap)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 5/5 | 15 | 25K+/mo search volume; viral r/dataisbeautiful post April 2026 confirming gap; 3M+ solo contractors globally; two indie builders publicly confirming same gap |
| Competitor Weakness | 5/5 | 10 | Joist $32/mo: no scheduling/e-sig (confirmed Capterra March 2026); Jobber $39+: team-focused overkill for solo; $25–35/mo slot genuinely empty for complete-but-simple solo workflow |
| LTD Viability | 4/5 | 8 | Broad audience + simple workflow = strong AppSumo candidate |
| No Free Tier | 4/5 | 4 | No free complete solo workflow tool |
| Channel Access | 5/5 | 10 | r/Contractor, r/ConstructionManagers, trades Facebook groups (massive), YouTube |
| Content Potential | 4/5 | 4 | "contractor estimate app", "contractor invoicing software" = 25K+/mo |
| AppSumo Fit | 4/5 | 8 | Broad trades audience, one-time pricing hate = AppSumo sweet spot |
| Review Potential | 3/5 | 3 | Active on Capterra/G2 for tools in this category |
| MRR Path | 4/5 | 12 | Quote-to-payment = core daily loop = high retention |
| Build Feasibility | 4/5 | 8 | Quote + e-sig + schedule + photo + invoice + Stripe = achievable in 4-6 weeks |
| Boring Business Bonus | 5/5 | 10 | Solo trades = deeply boring/blue-collar |

**Total: 92/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build 3-screen prototype (quote builder → e-sig → Stripe pay link); validate with 10 solo plumbers/painters from r/Contractor or trades Facebook groups; offer first 50 LTDs at $29
**Risks**: Joist and Invoice Simple could add missing features quickly; Jobber could launch a "Solo" tier
**Key Source Links**:
- https://www.microgaps.com/gaps/solo-contractor-estimate-invoice-app
- https://www.reddit.com/r/ConstructionManagers/comments/1t987tx/is_there_contractor_software_that_handles/
- https://www.reddit.com/r/Contractor/comments/1iy0pkk/looking_for_estimate_invoice_app_other_than_joist/
- https://www.reddit.com/r/dataisbeautiful/comments/1sq7ju5/oc_3_of_15_construction_software_categories_have/
**Signal Frequency**: First confirmed today — multi-source viral confirmation (25K+/mo search, viral post, indie builders). HIGH urgency.

---

### Pest Control / Pool Service AI Receptionist — Score: 89/105
*(NEW — adjacent to ai-missed-call-receptionist-trades.md but that covers HVAC/plumbing; pest control/pool is explicitly "zero competition")*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Rezora YC $23K MRR; Clairvo $1M ARR; bootstrapped voice startup $979K TTM revenue — all prove AI receptionist model for trades |
| Competitor Weakness | 5/5 | 10 | HVAC/plumbing space "saturated"; pest control / pool service "zero competition" explicitly in trends data |
| LTD Viability | 4/5 | 8 | "Never miss a call" LTD at $299-499 converts; contractors price-sensitive |
| No Free Tier | 4/5 | 4 | No free AI receptionist for pest control |
| Channel Access | 4/5 | 8 | Pest control industry forums, r/pestcontrol, pool service Facebook groups, state licensing communities |
| Content Potential | 4/5 | 4 | "pest control scheduling software", "never miss a call pest control", "pool service AI receptionist" |
| AppSumo Fit | 4/5 | 8 | Same buyer persona as HVAC; LTD model confirmed working in adjacent verticals |
| Review Potential | 3/5 | 3 | Moderate — pest/pool owners less prolific reviewers than HVAC |
| MRR Path | 4/5 | 12 | Sticky monthly subscription; 110% net dollar retention confirmed in category |
| Build Feasibility | 5/5 | 10 | Twilio + LLM + calendar integration = 2-3 week MVP; known stack |
| Boring Business Bonus | 5/5 | 10 | Pest control / pool service = maximum boring |

**Total: 89/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build HVAC-proven AI voice agent but with pest control service types (roach, ant, termite, bed bug, rodent, preventive), pool service urgency triage (green pool = emergency), and GorillaDesk/PestRoutes integration. Launch at $199/mo.
**Risks**: OneClickBuddy, Conduit AI, Dolfyn could expand to pest control; pest control route density means owners often in cell-service-poor areas
**Key Source Links**:
- https://www.ycombinator.com/launches/Xi8-rezora-io-the-self-improving-ai-receptionist-actually-built-for-nontechnical-users ($23K MRR, 20% WoW growth)
- https://www.linkedin.com/posts/nick-saraev_we-just-hit-1m-in-arr-with-clairvo-a-saas-activity (Clairvo $1M ARR confirmed)
- https://xitter.cf/agazdecki/status/2114778346089283919 ($979K TTM, bootstrapped AI voice)
- https://bittide.aicompass.dev/article/8059957b-a647-46cc-90d9-b15b0842c900 (NebulaAI: 10 AI agent business ideas for trades)
**Signal Frequency**: First confirmed today — Trends explicitly names pest control/pool as "zero competition" adjacent to proven HVAC voice agent model.

---

### Home Service CRM with Google LSA Integration — Score: 87/105
*(NEW — Crewbird angle; no existing file covers Google LSA + FSM integration)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Crewbird founder proving 3x ROAS for carpet cleaning company; Google LSA is now dominant home service lead source |
| Competitor Weakness | 5/5 | 10 | "No major FSM tool has first-class LSA integration" explicitly confirmed; existing tools require manual export/import or no attribution |
| LTD Viability | 4/5 | 8 | Home service businesses spend heavily on tools with ROI; "stop paying per click with no attribution" = strong pitch |
| No Free Tier | 4/5 | 4 | No free LSA-integrated CRM for home services |
| Channel Access | 4/5 | 8 | Google LSA advertiser communities, home service owner Facebook groups, r/homeservicebusiness |
| Content Potential | 4/5 | 4 | "Google Local Service Ads software", "LSA ROAS tracking", "home service CRM Google ads" |
| AppSumo Fit | 4/5 | 8 | High LTD potential; home service businesses spend heavily on tools |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | ROAS tracking = core daily value; LSA dispute management = premium upsell |
| Build Feasibility | 4/5 | 8 | Google LSA API available; CRM + attribution layer = 4-6 week MVP |
| Boring Business Bonus | 5/5 | 10 | Carpet cleaning, pest control, HVAC = deeply boring |

**Total: 87/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Validate with Crewbird's exact use case (carpet cleaning + LSA). Build: LSA lead import → CRM → job scheduling → invoice → ROAS attribution. Add LSA dispute management (fighting bad reviews, fraudulent leads) as a premium tier. Target HVAC, plumbing, carpet cleaning first.
**Risks**: Google could change LSA API; ServiceTitan/Jobber could add LSA integration; niche requires Google LSA expertise
**Key Source Links**:
- https://news.ycombinator.com/item?id=50418273 (Crewbird HN thread, 3x ROAS confirmed)
- https://a16z.com/announcement/investing-in-probook/ ($34M from a16z — proves home service CRM market)
- https://www.businesswire.com/news/home/20261214129735/en/ServiceAgent-Launches-Free-AI-CRM (ServiceAgent free CRM launch validates space)
**Signal Frequency**: First confirmed today — multiple independent HN builders confirming LSA gap in comments.

---

### Trades AR/Collections SaaS — Score: 86/105
*(NEW — distinct from cash-flow-forecasting.md which covers forecasting; this is automated collections workflows)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Factoring industry exists specifically because this problem is severe; m3thods research 28+ Reddit posts; "most-cited pain point" across r/smallbusiness, r/HVAC, r/Plumbing |
| Competitor Weakness | 5/5 | 10 | Jobber/HCP only send invoices — no collections follow-up system; factoring at 3-5% cost = expensive workaround; nobody in $49-79/mo range does collections |
| LTD Viability | 4/5 | 8 | High pain, recurring need; sticky once integrated with invoicing workflow |
| No Free Tier | 4/5 | 4 | No free AR automation for small trades |
| Channel Access | 4/5 | 8 | r/smallbusiness, r/HVAC, r/Plumbing, LinkedIn trades communities |
| Content Potential | 3/5 | 3 | "contractor payment collection software", "invoice follow-up automation" — moderate volume |
| AppSumo Fit | 4/5 | 8 | "Stop chasing invoices forever" = clear LTD narrative |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | AR = ongoing recurring pain; integrate with invoicing = very sticky |
| Build Feasibility | 4/5 | 8 | SMS/email sequences + QBO/Jobber integration + AR aging dashboard = achievable |
| Boring Business Bonus | 5/5 | 10 | HVAC, plumbing, roofing = deeply boring |

**Total: 86/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build MVP: QBO/Jobber webhook on invoice creation → automated reminder sequences (SMS + email) at 7/14/30/60 days → one-click "pay now" → AR aging dashboard. Integrate early-pay discount option ($25-35/mo). Target 3-truck HVAC/plumbing shops via r/HVAC and LinkedIn.
**Risks**: QBO/Jobber could add collections features themselves; Housecall Pro launched payment tools recently; small shops may resist another tool cost
**Key Source Links**:
- https://m3thods.substack.com/p/analysis-small-trades-hvac-plumbing (28+ posts analyzed)
- https://www.reddit.com/r/smallbusiness/comments/VARIOUS (multiple threads cited in source)
**Signal Frequency**: 28+ mentions across Reddit aggregation sources; highest-intensity pain across m3thods research.

---

### Real-Time Job Costing for Solo Remodelers — Score: 86/105
*(UPDATE to gc-job-costing.md — adds RemodelFin validation and solo remodeler budget-burn alert angle)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | RemodelFin built specifically for this gap; Reddit consistently recommends spreadsheets = validation by absence |
| Competitor Weakness | 5/5 | 10 | Buildertrend $399+/Procore enterprise; $49-89/mo gap with real-time job costing + budget burn alerts = unoccupied |
| LTD Viability | 4/5 | 8 | High pain, solo market accessible; YouTube/Instagram remodeling communities |
| No Free Tier | 4/5 | 4 | No free real-time job costing with alerts |
| Channel Access | 4/5 | 8 | YouTube remodeling channels, Instagram, r/Construction, r/HomeImprovement |
| Content Potential | 3/5 | 3 | "job costing software small contractor", "remodeling cost tracking" — moderate |
| AppSumo Fit | 4/5 | 8 | Solo remodeler = AppSumo buyer; "know when job is going sideways" = strong pitch |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Per-job tracking = ongoing use = high retention |
| Build Feasibility | 4/5 | 8 | Mobile cost entry + photo receipt + labor clock + P&L per job = achievable |
| Boring Business Bonus | 5/5 | 10 | Solo remodeling contractors = boring |

**Total: 86/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Key insight from RemodelFin — the unique feature is budget-burn ALERTS at 70%/85%/95% thresholds while options still exist. Build this as the core differentiator vs. passive job costing (which Buildertrend offers). Price: $49-89/mo.
**Risks**: RemodelFin is already building this; broader job costing tools (JobTread) could add alert features
**Key Source Links**:
- https://remodelfin.com/guides/remodeling-software-reddit-consensus/ (RemodelFin validates gap)
- https://remodelfin.com (product already in market = validation)

---

### Roll-Off Waste Hauler Dispatch — Score: 84/105
*(NEW — towing-dispatch.md exists but covers towing; roll-off waste hauling is distinct with container tracking)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | BID score 9/10; multiple r/TruckDispatchers threads confirm same pain; 650K+ small carriers in US; CurbWaste in market confirms demand |
| Competitor Weakness | 5/5 | 10 | McLeod/Trimble $5,000+/mo vs nothing at $50-300/mo; 7-truck shop has zero options at their price |
| LTD Viability | 4/5 | 8 | Niche but dense market; sticky recurring workflow; LTD at $299-499 |
| No Free Tier | 4/5 | 4 | No free dispatch tool for roll-off haulers |
| Channel Access | 4/5 | 8 | r/TruckDispatchers, LinkedIn, trucking Facebook groups, waste hauling associations |
| Content Potential | 3/5 | 3 | "roll off dispatch software", "waste hauler scheduling software" — niche but clear |
| AppSumo Fit | 3/5 | 6 | Niche audience may not be AppSumo users; direct outreach better |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Dispatch = core daily tool; container tracking = high retention |
| Build Feasibility | 4/5 | 8 | Job board + drag-drop schedule + container tracking + driver app + invoice gen = 5-7 weeks |
| Boring Business Bonus | 5/5 | 10 | Waste hauling = maximum boring |

**Total: 84/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build for the 7-truck waste hauler running 18-22 jobs/day: drag-drop daily schedule, 60-70 container location tracking, customer portal for order/pickup, auto-invoice from delivery tickets, driver app. Price $99-199/mo for 1-10 trucks.
**Risks**: CurbWaste is already in market — need to research their offering and pricing; McLeod could launch SMB tier
**Key Source Links**:
- https://www.reddit.com/r/TruckDispatchers/comments/1r0wc5m/who_else_is_still_dispatching_roll_off_trucks/
- https://www.reddit.com/r/TruckDispatchers/comments/1m9bqi1/small_dispatch_software/
- https://www.reddit.com/r/TruckDispatchers/comments/1knml9h/any_good_software_for_los_angeles_port_dispatching/
**Signal Frequency**: Multiple threads on r/TruckDispatchers confirming same pain; LA port dispatchers explicitly saying nothing exists under $5k/mo.

---

### Owner-Operator Trucking Factoring Automation — Score: 84/105
*(NEW — freight-broker-crm.md and freight-detention-tracking.md exist; factoring automation is distinct)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | freightline $19.50/mo with AI rate-con parsing validates segment; 350K+ owner-operators; Fleetchart at $49.99/mo with 669 loads tracked |
| Competitor Weakness | 5/5 | 10 | "Nobody owns factoring automation cleanly" — highest-daily-pain workflow explicitly named in trends |
| LTD Viability | 4/5 | 8 | Truckers cost-sensitive; LTD at $99-199 converts; "time-saver" pitch |
| No Free Tier | 4/5 | 4 | No free factoring automation for small carriers |
| Channel Access | 4/5 | 8 | r/Truckers, r/FreightBrokers, trucking Facebook groups, TruckersReport forum |
| Content Potential | 3/5 | 3 | "factoring software for trucking", "rate confirmation parser", "owner operator invoicing" |
| AppSumo Fit | 3/5 | 6 | Trucking niche not core AppSumo audience; direct outreach via forums better |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Factoring is daily workflow = high retention; upsell to full TMS |
| Build Feasibility | 4/5 | 8 | AI rate-con parser (PDF parsing) + factoring API integrations + packet generation = achievable |
| Boring Business Bonus | 5/5 | 10 | Trucking owner-operators = deeply boring |

**Total: 84/105**

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Build the AI rate-con parser → factoring packet automation: upload rate confirmation PDF → AI extracts load details → auto-generates factoring packet (rate-con + BOL + POD) → 1-click submit to factor (Thunder Funding, TCI Capital, OTR Capital APIs). Price $29-49/mo or $99-199 LTD.
**Risks**: freightline already has rate-con parsing; McLeod/TMW could add factoring automation; factoring companies may not expose clean APIs
**Key Source Links**:
- https://freightline.app/ (freightline $19.50/mo, AI rate-con parsing validated)
- https://www.fleetchart.ai/ ($49.99/mo, 669 loads tracked)
- https://www.morpro.io/ (MorPro AI TMS for 1-25 trucks)
- https://www.morningstar.com/news/business-wire/20261215789833/truckstart-launches-platform (TruckStart Dec 2026)
**Signal Frequency**: First confirmed today — Trends explicitly names factoring automation as "highest-pain daily workflow and no one owns it cleanly."

---

### Dental Front Desk Automation Layer — Score: 82/105
*(NEW — dental-practice.md covers full PMS; this is a targeted add-on for insurance verification + no-show automation)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 5/5 | 15 | Developer sat in dental office, confirmed $8K/month problem; 60% of office manager role automatable; Zirco.ai (HN) + Patientdesk YC confirm active validation |
| Competitor Weakness | 4/5 | 8 | Dentrix/Open Dental no automation; large vendors (Cohere Health) target hospitals not independent practices; HIPAA compliance moat |
| LTD Viability | 4/5 | 8 | Recurring cost savings justify one-time fee; $150-299 LTD viable; AppSumo launch angle |
| No Free Tier | 4/5 | 4 | No free dental automation layer |
| Channel Access | 3/5 | 6 | r/Dentists, dental association forums, dental office manager communities |
| Content Potential | 3/5 | 3 | "dental no-show software", "insurance eligibility verification", "dental automation" |
| AppSumo Fit | 4/5 | 8 | ROI story is clear: $8K/month problem = easy justification |
| Review Potential | 4/5 | 4 | Dentists and office managers active reviewers on G2/Capterra |
| MRR Path | 4/5 | 12 | Daily workflow (insurance checks + reminders) = very high retention |
| Build Feasibility | 3/5 | 6 | Insurance eligibility APIs (Availity, Change Healthcare) + HIPAA compliance + BAA = complex |
| Boring Business Bonus | 4/5 | 8 | Dental practices = boring professional services |

**Total: 82/105**

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Next Steps**: Narrow to insurance eligibility auto-check only (the highest-pain, most automatable task). Don't build full front desk. Price at $299/mo vs $40K/year staff cost. Single integration with Open Dental (20K+ practices) first. Work with Zirco.ai data as reference architecture.
**Risks**: HIPAA compliance and BAA add significant ongoing burden; Lassie/Patientdesk/Zirco.ai all well-funded in this space; large vendors (Cohere Health) expanding downmarket
**Key Source Links**:
- https://www.reddit.com/r/Dentists/comments/1rcs26s/built_custom_automation_for_a_dental_practice/ ($8K/month problem confirmed)
- https://www.reddit.com/r/Dentists/comments/1s45bu8/engineer_here_what_dental_software_makes_you_want/
- https://news.ycombinator.com/item?id=47385090 (Zirco.ai HN launch)
- https://www.ycombinator.com/launches/Pka-patientdesk-ai-ai-native-operating-system-for-dental-clinics (Patientdesk YC $17K→$50K MRR)
**Signal Frequency**: Triple-source confirmation today (Reddit, HN, Trends); Lassie $35M a16z proves ceiling.

---

### COI Automation for Construction Specialty Subs — Score: 82/105
*(NEW — subcontractor-payment-retention.md covers payment; COI management is distinct)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Asterisk YC ($400M in active projects managed); Alloovium YC; Trayd $10M Series A (600% YoY) = construction compliance market proven |
| Competitor Weakness | 5/5 | 10 | "Asterisk targets GC side; sub-side COI management is open" explicitly in trends; Gabrio only does drafting (not full tracking) |
| LTD Viability | 4/5 | 8 | "Avoid a $20K fine" ROI; LTD at $199-299 works for compliance tools |
| No Free Tier | 4/5 | 4 | No free COI management for subs |
| Channel Access | 3/5 | 6 | Specialty sub trade forums, r/Construction, r/ContractorTalk |
| Content Potential | 3/5 | 3 | "subcontractor COI management", "construction certificate of insurance software" |
| AppSumo Fit | 3/5 | 6 | Compliance tools work on AppSumo; niche audience |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | Insurance renews annually = recurring billing reminder system |
| Build Feasibility | 4/5 | 8 | Document management + expiry reminders + COI request workflows = achievable |
| Boring Business Bonus | 5/5 | 10 | Specialty construction subs = deeply boring |

**Total: 82/105**

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Next Steps**: Build the sub-facing COI manager: upload your COI + endorsements, track expiry dates by GC/project, receive renewal reminders, generate COI request templates when GCs ask. Integrate with DocuSign for fast turnaround. Price $29-49/mo per sub.
**Risks**: Asterisk could add sub-facing features; GC-side tools (Procore, GCPay) expanding to sub onboarding
**Key Source Links**:
- https://asteriskcompliance.com/ (Asterisk — GC side, sub-side open)
- https://www.globenewswire.com/news-release/2026/03/25/3262211/en/trayd-raises-10m (Trayd $10M 600% YoY)
- https://www.ycombinator.com/launches/RK0-alloovium-automating-compliance-for-major-construction-projects (Alloovium YC)
- https://gabrio.ai/ (Gabrio — only COI drafting, not tracking)
**Signal Frequency**: First confirmed today — Trends explicitly names sub-side COI management as open white space.

---

### Small Plumbing Shop All-in-One (Work Orders + PO + Payroll + Job Costing) — Score: 78/105
*(UPDATE to hvac-plumbing-job-costing.md — adds specific plumbing shop need for PO + payroll combo)*

| Criterion | Score | Weighted | Notes |
|-----------|-------|----------|-------|
| Market Validation | 4/5 | 12 | Multiple r/Accounting + r/smallbusiness threads with specific feature requirements |
| Competitor Weakness | 4/5 | 8 | QBO accounting only; Jobber no payroll/PO; ServiceTitan enterprise overkill |
| LTD Viability | 3/5 | 6 | Multi-feature scope makes LTD harder; starter plan viable |
| No Free Tier | 4/5 | 4 | No free multi-function solution for small trades |
| Channel Access | 4/5 | 8 | r/Plumbing, r/Accounting, r/smallbusiness, LinkedIn trades |
| Content Potential | 3/5 | 3 | Moderate — specific feature combination search |
| AppSumo Fit | 3/5 | 6 | Multi-feature complexity = harder LTD |
| Review Potential | 3/5 | 3 | Moderate |
| MRR Path | 4/5 | 12 | All-in-one = recurring; payroll = highest-retention anchor |
| Build Feasibility | 3/5 | 6 | Work orders + PO + payroll + job costing = complex scope; 8-12 weeks |
| Boring Business Bonus | 5/5 | 10 | Plumbing shops = deeply boring |

**Total: 78/105**

**Verdict**: EXPLORE FURTHER
**Decision Status**: UPDATE to hvac-plumbing-job-costing.md
**Next Steps**: Confirm whether hvac-plumbing-job-costing.md already covers this; if so, add signal. The specific plumbing use case (15-employee startup, need PO + payroll bridge) is a good ICP refinement.
**Risks**: Too broad a scope for a small team; ServiceTitan is adding SMB tiers
**Key Source Links**:
- https://www.reddit.com/r/Accounting/comments/1sgf7ho/software_for_small_plumbing_shop/
- https://www.reddit.com/r/smallbusiness/comments/18rb3xs/need_some_software_for_my_small_plumbing_electric/

---

### Existing Files Updated Today (Tier 1 Confirmations)

| File | Old Score | New Score | Why |
|------|-----------|-----------|-----|
| ai-missed-call-receptionist-trades.md | 88/105 | **90/105** | Rezora YC $23K MRR (20% WoW growth); Clairvo $1M ARR confirmed; bootstrapped AI voice $979K TTM; 4+ concurrent builders validating demand |
| prior-authorization-automation.md | 77/105 | **82/105** | $41K MRR solo PT founder fully confirmed with model cost data ($4K/mo), pricing ($5/auth), and 40+ clinic customers; chiro extension angle documented |
| gym-fitness-management.md | 93/105 | **94/105** | r/gymowner 24-upvote/48-comment thread; 6 threads scoring 8-9/10; Indian market underserved angle confirmed |
| hvac-refrigerant-compliance.md | 89/105 | **90/105** | A2L transition data: R-410A ban + R-454B/R-32 requiring $2-5K/truck transition → customer equipment database, tech A2L credential tracking = new compliance angle on top of existing HFC compliance |
| lawn-chemical-tracking-route.md | 95/105 | **96/105** | QuoteIQ chemical tracking shipped Sep 2026 (competitor entered); satellite property measurement gap reconfirmed; EPA stormwater GPS requirement unchanged |
| bar-inventory-management.md | 78/105 | **80/105** | BarBrain detail confirmed: 1,000+ paying businesses, blended CAC €140, payback under 4 months — best-ever unit economics data for US equivalent validation |
| dental-practice.md | 78/105 | **82/105** | Lassie $35M a16z (700+ practices, $10K+ ACV); Patientdesk YC ($17K→$50K MRR in 8 weeks); Isaac PracticeOS $299/mo with 8K dentists via word-of-mouth; Zirco.ai dental front desk (insurance verification + AI scheduling) |
| gc-job-costing.md | 85/105 | **86/105** | RemodelFin validates solo remodeler gap; budget-burn alerts at 70%/85%/95% = key differentiator; "spreadsheets tell you in March about a job you finished in January" = best-ever articulation of real-time gap |
| cleaning-service-management.md | 100/105 | Stable | ZenMaid $5M ARR (up from $4M) confirmed Dec 2026; BlastoClean still at $0 MRR = entry window open; CleanOps concept validated by competitor; flat-rate + GPS + payroll + Android-first = confirmed unoccupied |
| auto-repair-shop-management.md | 100/105 | Stable | Tekmetric "too expensive" (Capterra); Shopmonkey SMS dead-number complaint confirmed; $79-99 gap; GreaseGoose and ARI at budget end but no two-way SMS from real number; RepairDesk Lite concept validated |
| property-management.md | 100/105 | Stable | DoorLoop "hot garbage" (r/PropertyManagement); Buildium AI "threw off all my categorization and workflows"; Bevado $10M (Dec 2026); Re-Leased $120M (Dec 2026); mid-market (50-300 units) opportunity confirmed |
| hvac-maintenance-agreements.md | 98/105 | Stable | HVAC Solo concept from competitor: equipment-centric data model + maintenance agreement automation + flat pricing; WorkWing skills/certifications for dispatch compliance; Crewtavo open-source Jobber = hosted SaaS opportunity |

---

## Tier 2: Worth Exploring (Score 55-74)

### AI Bookkeeping / QuickBooks Alternative — Score: 69/105
- Market Val: 4/5 | Competitor Weakness: 3/5 | LTD: 3/5 | No Free Tier: 3/5 | Channel: 3/5 | Content: 4/5 | AppSumo: 3/5 | Reviews: 4/5 | MRR: 4/5 | Build: 3/5 | Boring: 2/5
- **Verdict**: PASS — market too crowded (Wave free tier, Bench, FreshBooks, multiple AI-native entrants). No clear differentiation path without deep accounting expertise. QBO has network effects (every accountant knows it).
- **Why Pass**: Bookkeeping.ai, Pilot, Bench, Wave all competing. No "boring business" angle; freelancers/small biz is a tech-adjacent audience. Build Feasibility hurt by bank integrations, categorization accuracy, and tax compliance.

### Post-Job Follow-Up Automation for Trades (CraftBoop angle) — Score: 72/105
- Market Val: 3/5 | Competitor Weakness: 4/5 | LTD: 5/5 | No Free Tier: 4/5 | Channel: 4/5 | Content: 3/5 | AppSumo: 5/5 | Reviews: 3/5 | MRR: 3/5 | Build: 5/5 | Boring: 4/5
- **Verdict**: EXPLORE FURTHER — perfect LTD product, underpriced at $29/mo by CraftBoop. Best executed as a vertical-specific product ("Google Review Autopilot for HVAC") at $79/mo with trade-specific templates. Risk: too thin to stand alone; better as a module within a larger trades CRM.
- **Source**: https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39

### Dental Supply Inventory Management (DIMS) — Score: 68/105
- Market Val: 4/5 | Competitor Weakness: 4/5 | LTD: 4/5 | No Free Tier: 3/5 | Channel: 2/5 | Content: 2/5 | AppSumo: 3/5 | Reviews: 3/5 | MRR: 3/5 | Build: 4/5 | Boring: 4/5
- **Verdict**: PASS for now — DIMS already in market; room-level dental inventory is a small sub-niche within dental; compliance angle (expiry tracking) is good but audience is very narrow. Better to build as a feature within a broader dental PMS.
- **Source**: https://www.reddit.com/r/Dentists/comments/1r2czga/dimsdental_inventory_management_software/

### Open Dental Analytics / AI Data Analyst — Score: 65/105
- Market Val: 3/5 | Competitor Weakness: 4/5 | LTD: 4/5 | No Free Tier: 4/5 | Channel: 2/5 | Content: 2/5 | AppSumo: 3/5 | Reviews: 2/5 | MRR: 3/5 | Build: 4/5 | Boring: 4/5
- **Verdict**: PASS — Reeza.ai already building this; market is specifically Open Dental users (~20K practices) which limits TAM; natural language analytics is a feature, not a product.
- **Source**: https://www.reddit.com/r/Dentists/comments/1sbbu2y/ai_data_analyst_for_open_dental_practices_looking/ | https://reeza.ai

### Veterinary Clinic Full PMS — Score: 74/105
- Market Val: 5/5 | Competitor Weakness: 4/5 | LTD: 2/5 | No Free Tier: 4/5 | Channel: 3/5 | Content: 3/5 | AppSumo: 2/5 | Reviews: 4/5 | MRR: 5/5 | Build: 2/5 | Boring: 4/5
- **Verdict**: EXPLORE FURTHER — Dodo AI 1,000+ clinics validates segment; existing dental-practice.md partially covers this. Full PMS (charting + billing + scheduling) is a 6-month build. Better approach: build a vet-specific AI scribe (documented in chiropractic-practice.md as allied health opportunity) as a wedge.
- **Source**: https://dodo.ai/ | https://www.upstartsmedia.com/p/toothy-ai-lassie-raises-35m (Lassie $35M a16z)

---

## Tier 3: Pass (Score <55)

| Idea | Score | Reason |
|------|-------|--------|
| FreshLeads.pro (Google Maps local lead gen) | 52/105 | B2B lead gen for local services — not SaaS for the businesses themselves; serving agencies/cold emailers is too thin; Google Maps ToS risk |
| Crewtavo (open-source Jobber) | — | Competitor/inspiration, not a new product to build; hosted SaaS version interesting but would need distinct differentiation |
| WorkWing (API-first FSM) | — | Competitor product, not a gap; integration-first FSM is interesting but crowded |
| ToolBerry (freemium BYOS/BYOAI FSM) | — | Business model inspiration; freemium model hard to monetize for LTD; solo/small project |
| AI Dispatch OS / Probook mega-platform | — | VC-funded ($40M from a16z/Sequoia); not a bootstrappable opportunity; informational trend only |
| Diagonal SaaS / "Replit for Trades" | — | Very early market; Dalton Mills ($9.2M) already in space; too broad for LTD model |

---

## Top 3 Recommendations

1. **Solo Contractor Quote-to-Payment Pipeline** — Score: 92/105
   The most validated gap in today's data. 25K+/month searches, viral data viz confirming the gap, 3M+ addressable solo contractors globally, two indie builders confirming the same finding. The $25-35/mo slot between Joist (invoices only) and Jobber (team-first) is genuinely empty for a complete workflow. Build the MVP in 4-6 weeks, launch on AppSumo at $49 LTD.
   - Key source: https://www.microgaps.com/gaps/solo-contractor-estimate-invoice-app

2. **Pest Control / Pool Service AI Receptionist** — Score: 89/105
   The HVAC AI receptionist pattern is proven (Rezora YC $23K MRR, Clairvo $1M ARR), but the HVAC/plumbing space is "getting crowded." Pest control and pool service are explicitly named as "zero competition" with the same buyer pain (missed calls = $500 lost job). Twilio + LLM + GorillaDesk integration = 2-3 week MVP. The vertical training data for pest triage (roach emergency vs. preventive spray) is the defensible moat.
   - Key source: https://www.ycombinator.com/launches/Xi8-rezora-io-the-self-improving-ai-receptionist-actually-built-for-nontechnical-users

3. **Home Service CRM with Google LSA Integration** — Score: 87/105
   Crewbird founder proved 3x ROAS for a carpet cleaning company using FSM + Google LSA data. No major FSM tool (Jobber, Housecall Pro, ServiceTitan) has a first-class LSA integration — ROAS tracking is entirely manual. The LSA dispute management add-on (fighting bad reviews, fraudulent leads) is an additional pain point with no current solution. Google LSA is now the dominant home service lead source.
   - Key source: https://news.ycombinator.com/item?id=50418273 (Crewbird HN thread)

---

## Signal Summary

| Category | Ideas Found | Tier 1 New | Tier 1 Updated | Tier 2 | Tier 3 |
|----------|-------------|------------|----------------|--------|--------|
| Reddit | 12 | 5 | 3 | 3 | 1 |
| HN / Indie Hackers | 12 | 2 | 4 | 2 | 4 |
| Competitor Analysis | 4 | 0 | 4 | 0 | 0 |
| Trends | 8 | 2 | 3 | 1 | 2 |
| **TOTAL** | **36** | **9** | **14** | **6** | **7** |

**Strongest new signal today**: The viral r/dataisbeautiful confirmation that "3 of 15 construction software categories have zero tools built for solo operators" — this is the clearest, most quantified market gap spotted this cycle. Combined with 25K+/mo search volume and indie builder confirmations, the Solo Contractor Quote-to-Payment Pipeline should be top build priority.
