# Idea Evaluation — 2026-12-05

**Sources scanned**: reddit-2026-12-05, hn-indiehackers-2026-12-05, competitor-analysis-2026-12-05, trends-2026-12-05
**Agent**: Idea Evaluator
**Ideas surface**: 27 distinct opportunities identified across 4 sources

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. Field Service Management + Job Profitability Analytics — Score: 99/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | "Sunday Excel ritual" confirmed again across r/FieldService, r/smallbusiness, r/Contractor, r/landscaping; Jobber 200K+ users; $18K MRR at $18K reported |
| Competitor Weakness | 5/5 | Jobber zero per-job analytics; ServiceTitan analytics $500-1200+/mo; no standalone API-layer analytics at $49-199/mo |
| LTD Viability | 5/5 | "Save 2 hours every Friday" = strong LTD psychology; $199 LTD confirmed |
| No Free Tier | 4/5 | No free analytics layer for Jobber/HCP users |
| Channel Access | 5/5 | r/HVAC, r/sweatystartup, Jobber/HCP Facebook groups (50K+ members) |
| Content Potential | 4/5 | "Jobber reporting dashboard", "HVAC business analytics" |
| AppSumo Fit | 4/5 | "Saves you 2 hours every Friday" = clear ROI pitch |
| Review Potential | 3/5 | Will review if dashboard delivers measurable weekly insight |
| MRR Path | 5/5 | $49-199/mo; Jobber has 200K+ users = massive TAM |
| Build Feasibility | 5/5 | API reads + weekly email digest + dashboard = 2-3 weeks |
| Boring Business Bonus | 3/5 | Field service analytics = small biz but tech-adjacent |

**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**: Build Jobber OAuth integration + 5-metric weekly email digest (2 weeks); launch with 10 beta from r/sweatystartup
**Risks**: (1) The Nut Report is pre-launching same concept; (2) API dependency — Jobber can revoke; (3) Wrong numbers = churn
**Key Source Links**:
- https://www.reddit.com/r/FieldService/comments/1tggzn6/anyone_actually_know_their_numbers_or_are_we_all/
- https://www.reddit.com/r/smallbusiness/comments/1tb80v3/why_do_most_service_business_owners_not_know/
- https://www.reddit.com/r/decisionlayer/comments/1ukt3xg/how_do_you_track_margin_by_job_type_when_your/
- https://www.reddit.com/r/CFORealtalk/comments/1vbnwr3/home_services_companies_how_do_you_track_job/
**Signal Frequency**: 10+ mentions across 15+ days — increasing

> **Maps to**: `shortlisted/field-service-management.md` (currently 99/105) — update Signal History

---

### 2. Lawn Care / Landscaping Route Optimization — Score: 99/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 600K+ landscaping businesses in US; Service Autopilot post-Xplor acquisition = active switcher exodus NOW |
| Competitor Weakness | 5/5 | SA "downhill extremely fast since Xplor bought them" — 25%+ price hikes, bugs, support collapse, forced payment processor |
| LTD Viability | 5/5 | Lawn care operators hate monthly subscriptions; $59-79 LTD strong AppSumo fit |
| No Free Tier | 4/5 | Yardbook free captures basic use case but breaks at 2nd employee |
| Channel Access | 5/5 | r/lawncare 500K+, r/landscaping, FB "Lawn Care Business Owners" 100K+, LawnSite.com |
| Content Potential | 4/5 | "Service Autopilot alternative", "lawn care route optimization", "Yardbook alternative" |
| AppSumo Fit | 5/5 | No lawn care software on AppSumo = first-mover; SA refugees = active buyers NOW |
| Review Potential | 4/5 | Will review if routing saves measurable time vs. SA |
| MRR Path | 4/5 | $29-59/mo; seasonal billing = churn risk; snow module extends retention |
| Build Feasibility | 4/5 | Route optimization + recurring billing + invoicing = 4-5 weeks |
| Boring Business Bonus | 5/5 | Lawn care = deeply boring, local, non-tech-savvy buyers |

**Verdict**: BUILD
**Decision Status**: NEW — see `../ideas/decisions.md`
**Next Steps**: Target Service Autopilot refugees; feature: no pricing cliff at first hire (145% jump Jobber → team plan); flat per-company pricing
**Risks**: (1) Service Autopilot has loyal power users; (2) Seasonal revenue; (3) Multiple new entrants in Nov 2026 (Shortcut, Motive AI, Verdapt)
**Key Source Links**:
- https://lawncrewpro.com/software/service-autopilot-review/
- https://optimizeit.ai/resources/blog/lawn-care-crm-buyers-guide-2026
- https://lowpointlabs.com/blog/jobber-vs-lmn-missing-piece-landscaping-tech-stack
- https://www.crewnest.app/lawn-care-software
**Signal Frequency**: 150+ days of continuous signals — accelerating with SA acquisition

> **Maps to**: `shortlisted/landscaping-lawn-care.md` (currently 99/105) — update Signal History

---

### 3. HVAC Equipment-First Service History + Maintenance Agreements — Score: 92/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 150,000+ HVAC shops in 1-5 tech segment in US; FieldEdge/ServiceTitan validated at high end |
| Competitor Weakness | 5/5 | Jobber tracks jobs per *client* not per *equipment unit*; FieldEdge 4x overpriced for small shops; "small HVAC team lost $450 in billable time because tech couldn't find service history for a specific Lennox rooftop unit" |
| LTD Viability | 4/5 | $79-99 LTD per tech seat; 5-tech shop = ~$395-495 LTD |
| No Free Tier | 4/5 | No free HVAC-specific FSM with equipment tracking |
| Channel Access | 4/5 | r/HVAC, r/HVACAdvice, HVAC-Talk forums, ACCA Facebook groups, PHCC member lists |
| Content Potential | 4/5 | "HVAC software small business", "HVAC equipment history tracking", "maintenance agreement software" |
| AppSumo Fit | 4/5 | Jobber has appeared on AppSumo; equipment-centric angle differentiates |
| Review Potential | 4/5 | ROI story is specific — one correctly tracked unit = money saved |
| MRR Path | 4/5 | $79-149/mo; maintenance agreement renewals = natural upsell/expansion |
| Build Feasibility | 4/5 | Equipment-centric data model + maintenance agreement automation = 4-6 weeks |
| Boring Business Bonus | 5/5 | HVAC = deeply boring, blue-collar, loyal customers |

**Verdict**: BUILD
**Decision Status**: NEW
**Next Steps**: Validate 1-5 tech HVAC shops specifically; build equipment serial number tracking + maintenance agreement auto-renewal first
**Risks**: (1) Horizontal FSM tools (Jobber) could add equipment tracking; (2) Narrow ICP limits AppSumo scale; (3) HVAC shops buy conservatively
**Key Source Links**:
- https://fieldserviceguide.com/best-hvac-software/
- https://www.hvacstack.io/blog/best-servicetitan-alternatives
- https://www.runacall.com/learn/articles/hvac-software-pricing-2026-real-costs-for-7-platforms
- https://www.repair-crm.com/2026/04/04/hvac-field-service-management-software-for-small-teams-the-2026-operational-guide/

> **Maps to**: `shortlisted/hvac-maintenance-agreements.md` — update Signal History

---

### 4. Gym / Fitness Studio Management (Mindbody Replacement) — Score: 93/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Mindbody $139-700+/mo + 20% marketplace commission; 50K+ boutique studios; $2.2B market |
| Competitor Weakness | 5/5 | Mindbody bait-and-switch from $99→$500-700/mo documented; Glofox 70% price hike post-ABC acquisition; migration fear the #1 barrier — free data migration = winning differentiator |
| LTD Viability | 4/5 | $99 LTD; Mindbody exodus = compelling pitch |
| No Free Tier | 3/5 | PushPress free tier competitive; Vagaro $30/mo |
| Channel Access | 4/5 | r/FitnessStudioOwner, r/mindbody, r/pilates, r/gymowner, r/yoga |
| Content Potential | 4/5 | "Mindbody alternative" = growing search; "$500/mo → $99 forever" angle |
| AppSumo Fit | 4/5 | No boutique fitness software on AppSumo = first-mover |
| Review Potential | 3/5 | Moderate — fitness market slightly trendy |
| MRR Path | 4/5 | Per-member monthly or flat $49-79/mo; payment processing upsell |
| Build Feasibility | 4/5 | Class scheduling + membership billing + booking app + Stripe = 4-5 weeks |
| Boring Business Bonus | 3/5 | Independent gyms are boring but fitness has trendy overlap |

**New signals today**: r/mindbody explicitly complaint forum; Mindbody costs climbed from $129/mo to $387-900+/mo; Momence/Arketa high-pressure sales; Punchpass $64/mo well-regarded but limited = clear gap at $49-79/mo with great mobile client app
**Verdict**: BUILD
**Decision Status**: NEW
**Key Source Links**:
- https://www.reddit.com/r/FitnessStudioOwner/comments/1vmd2ed/best_pilates_studio_software_for_a_small_studio/
- https://www.reddit.com/r/mindbody/comments/1tcxzh8/mindbody_costs_keep_climbing_what_did_you_switch/
- https://www.reddit.com/r/pilates/comments/1qzkbst/has_anyone_migrated_away_from_mindbody/

> **Maps to**: `shortlisted/gym-fitness-management.md` (currently 93/105) — update Signal History

---

### 5. Small Fleet TMS for 1-10 Trucks / Roll-Off Dispatch — Score: 100/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 500K+ owner-operators; 91.5% of US carriers <10 trucks; Haullytics/RovexOne with paying customers confirm |
| Competitor Weakness | 5/5 | McLeod $500K for mid-size carrier; enterprise TMS $18-40K/yr; "everything falls into two categories: expensive enterprise stuff OR free/cheap options with 2005 interfaces" |
| LTD Viability | 5/5 | Truckers hate recurring subscriptions; $149 LTD "pay once" = strong conversion |
| No Free Tier | 4/5 | AscendTMS free but insufficient; market willing to pay |
| Channel Access | 5/5 | r/TruckDispatchers, r/OwnerOperators, r/logistics; TruckersReport 400K+ members |
| Content Potential | 4/5 | "small fleet TMS", "owner operator app", "trucking dispatch software" |
| AppSumo Fit | 2/5 | Truckers not typical AppSumo audience; direct Reddit/forums better |
| Review Potential | 4/5 | Will review when compliance simplified and time saved |
| MRR Path | 5/5 | $29-99/truck/mo; IFTA quarterly = recurring must-pay; compliance = non-discretionary |
| Build Feasibility | 3/5 | Load board API + dispatch + IFTA + invoicing = 5-6 week MVP; ELD compliance complex |
| Boring Business Bonus | 5/5 | Trucking = deeply boring |

**New signals today**: LA port dispatcher explicit: "none of them could satisfy my need AND THEY ARE EXPENSIVE!!!"; roll-off dumpster operators (5-20 trucks) running 18-22 daily jobs on whiteboard + Excel + group text; FleetFix Show HN (Jan 2026) validates gap; Datatruck $12M Series A validates category from VC side
**Verdict**: BUILD
**Decision Status**: NEW
**Key Source Links**:
- https://www.reddit.com/r/TruckDispatchers/comments/1m9bqi1/small_dispatch_software/
- https://www.reddit.com/r/OwnerOperators/comments/1m1z4y1/tms_expensive_af/
- https://www.reddit.com/r/OwnerOperators/comments/1lpypr4/how_are_you_guys_communicating_with_your_drivers/
- https://news.ycombinator.com/item?id=46468469

> **Maps to**: `shortlisted/small-fleet-trucking-tms.md` (currently 100/105) — update Signal History

---

### 6. Voice-to-Invoice / AI Job Notes for Solo Tradespeople — Score: 93/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 5+ independent builders shipping this globally in 2026; "keyboard not features" insight confirmed by multiple community comments |
| Competitor Weakness | 4/5 | No voice-first invoice tool exists; Jobber overkill; ServiceM8 Australian-centric; existing competitors (Chuffed Quotes, PaidLane, TradeDesk) have no dominant winner |
| LTD Viability | 5/5 | Solo operators love set-and-forget; $39-79 LTD = strong AppSumo candidate |
| No Free Tier | 4/5 | Willing to pay for time savings after a 10-hour day |
| Channel Access | 5/5 | r/skilledtrades, r/sweatystartup, r/electricians, r/Plumbing — 2M+ solo contractors |
| Content Potential | 4/5 | "voice invoice app for contractors", "invoicing app for solo tradespeople" |
| AppSumo Fit | 5/5 | Solo tools are perfect AppSumo fare |
| Review Potential | 4/5 | Tradespeople share tools in Reddit communities |
| MRR Path | 3/5 | Solo user = lower ARPU ($19/mo) |
| Build Feasibility | 5/5 | Voice → Whisper → AI line-item fill → one-tap SMS/WhatsApp = 3 weeks MVP |
| Boring Business Bonus | 5/5 | Solo plumbers/electricians = deeply boring |

**New signals today**: Angebotsmeister (Germany), SMASH Voice to Invoice, Korda Pro (AU), ViperJob (UK), InvoiceTicket (EN/ES bilingual), Yebo Invoices (South Africa), IronKite (voice-first), Fergus (26K tradies adds AI voice) = 8 geographic entrants confirming global market pull; bilingual EN/ES voice-to-invoice = white space
**Verdict**: BUILD
**Decision Status**: NEW
**Key Source Links**:
- https://www.reddit.com/r/skilledtrades/comments/1wqzh0z/how_much_of_your_invoicing_software_do_you/
- https://www.reddit.com/r/EntrepreneurRideAlong/comments/1rfibak/im_a_builder_not_a_dev_after_writing_my_1000th/
- https://www.reddit.com/r/sweatystartup/comments/1ho5jv8/tradespeople_deserve_better_admin_tools_so_i/

> **Maps to**: `shortlisted/solo-tradesperson-voice-invoice.md` (currently 93/105) — update Signal History

---

### 7. Pest Control Vertical SaaS — Score: 98/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | HN commenter confirmed $2M ARR from solo pest control SaaS; GorillaDesk 437% bootstrapped growth; pest control software $280M→$570M by 2032 |
| Competitor Weakness | 5/5 | FieldRoutes (ServiceTitan acquisition) active migration event; GorillaDesk lacks chemical compliance depth; PestPac 9-week onboarding + $10K ETFs |
| LTD Viability | 4/5 | Chemical compliance = high perceived value; $89-149 LTD for no-lock-in tool |
| No Free Tier | 4/5 | No free pest control tools worth using |
| Channel Access | 4/5 | r/pestcontrol, NPMA events, pest control Facebook groups |
| Content Potential | 5/5 | "pest control software", "EPA compliance tracking", "GorillaDesk alternative" |
| AppSumo Fit | 3/5 | Pest control ops less on AppSumo; direct community better |
| Review Potential | 4/5 | ROI is clear: one avoided fine covers tool cost |
| MRR Path | 5/5 | Recurring route model = lowest churn of any trade vertical; chemical log stickiness |
| Build Feasibility | 4/5 | Route scheduling + EPA chemical log + invoicing + mobile app = 4-5 weeks |
| Boring Business Bonus | 5/5 | Pest control = deeply boring, non-tech-savvy buyers |

**New signals today**: HN confirms $2M ARR from solo pest control SaaS; "commercial pest control compliance reporting — food manufacturing, restaurants, healthcare" = highest-ARPU angle; $99-199/mo for compliance focus vs residential pricing
**Verdict**: BUILD
**Decision Status**: NEW
**Key Source Links**:
- https://news.ycombinator.com/item?id=47509571
- https://onhand.pro/
- https://gorilladesk.com/
**Signal Frequency**: Persistent high-conviction signal; FieldRoutes migration window active NOW

> **Maps to**: `shortlisted/pest-control.md` — update Signal History

---

### 8. HVAC & Plumbing Job Costing (Supplier Invoice OCR) — Score: 98/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 28/35 contractors in multi-subreddit survey using QB + Jobber with ZERO job-level analytics; $18K MRR at competing analytics tool |
| Competitor Weakness | 5/5 | No supplier OCR at any price point; ServiceTitan job costing manual = #1 complaint; Jobber has no job costing |
| LTD Viability | 4/5 | $249-299 LTD; one correctly-priced job = $500+ saved |
| No Free Tier | 5/5 | No free job costing tool for trades |
| Channel Access | 3/5 | r/HVAC, r/ProHVACR, r/Plumbing, ACCA chapters, PHCC |
| Content Potential | 4/5 | "HVAC job costing software", "plumbing job costing", "supplier invoice tracking" |
| AppSumo Fit | 3/5 | Higher price point; ROI story strong but more B2B/demo sell |
| Review Potential | 4/5 | ROI-driven = strong review driver |
| MRR Path | 4/5 | Monthly OCR subscription; QBO sync maintenance |
| Build Feasibility | 3/5 | OCR + parsing complex; 6-8 week MVP with Claude API |
| Boring Business Bonus | 4/5 | HVAC/plumbing = core blue-collar trades |

**New signals today**: Reddit: multiple threads confirm "I track per-job costs manually... I look at the monthly bank statement and hope I'm in the green"; 80-comment landscaping thread; MarginRun + JobCova competitors emerging = market confirmed
**Verdict**: BUILD
**Decision Status**: NEW
**Key Source Links**:
- https://www.reddit.com/r/FieldService/comments/1tggzn6/
- https://www.reddit.com/r/landscaping/comments/1l5j753/
- https://www.reddit.com/r/CFORealtalk/comments/1vbnwr3/
**Signal Frequency**: Increasing — multiple subreddits confirming simultaneously

> **Maps to**: `shortlisted/hvac-plumbing-job-costing.md` (currently 98/105) — update Signal History

---

### 9. Property Management Maintenance OS for Small Landlords — Score: 86/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 3M+ "accidental landlords" in US; multiple builders validating (RentrIQ at $49/mo); DoorLoop Receptionist Agent launch signals category heat |
| Competitor Weakness | 4/5 | Free tools (TurboTenant/Avail/Innago) have no vendor coordination; DoorLoop "hot garbage" per r/PropertyManagement; per-unit pricing "punishes you for being small" |
| LTD Viability | 4/5 | $59-79 LTD; legal-protection angle creates urgency |
| No Free Tier | 3/5 | TurboTenant/Innago have free tiers; differentiation needed |
| Channel Access | 4/5 | r/Landlord, r/RealEstate, r/PropertyManagement, BiggerPockets forums |
| Content Potential | 4/5 | "landlord software", "property management app", "tenant maintenance software" |
| AppSumo Fit | 4/5 | TurboTenant on AppSumo before = category proven; $59 LTD sweet spot |
| Review Potential | 3/5 | Moderate — legal protection angle creates specific use case reviews |
| MRR Path | 3/5 | $29-49/mo flat; risk of free tier competition |
| Build Feasibility | 4/5 | Maintenance portal + vendor SMS dispatch + photo upload + PDF export = 3-4 weeks |
| Boring Business Bonus | 4/5 | Independent landlords = unglamorous property management |

**New signals today**: Competitor analysis: "legal-protection angle — every maintenance interaction logged, timestamped, exportable as PDF for court use"; Trends: DoorLoop Receptionist Agent (Oct 2026) resolves 75% of tenant conversations = category validation; Immoly + walter (European) entering = international validation
**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Next Steps**: Validate legal-protection angle specifically with r/Landlord community
**Risks**: (1) Free tools could add this feature; (2) Market fragmented; (3) Low ARPU
**Key Source Links**:
- https://www.reddit.com/r/PropertyManagement/comments/1s17mmh/
- https://leasebasefoundation.org/blog/2026-09-08-property-management-technology-gap-small-landlords/
- https://www.doorloop.com/blog/doorloop-launches-receptionist-agent-that-resolves-tenant-requests-24-7-not-just-answers-them

> **Maps to**: `shortlisted/property-management.md` — update Signal History

---

### 10. Automated Invoice Follow-Up / AR Automation for Trades — Score: 94/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Someone built this and hit $18K MRR; $11K MRR for accountant invoice speed tool — direct validation |
| Competitor Weakness | 4/5 | HoneyBook/Dubsado for creative freelancers; Jobber/HCP basic follow-up not standalone/affordable |
| LTD Viability | 5/5 | Small, specific, understandable value prop = easy AppSumo pitch; $39 LTD |
| No Free Tier | 4/5 | No good free invoice follow-up for trades |
| Channel Access | 4/5 | r/sweatystartup, r/SaaS, r/microsaas |
| Content Potential | 4/5 | "invoice follow-up automation", "auto invoice reminder trades" |
| AppSumo Fit | 5/5 | Simple tool, clear value, easy demo |
| Review Potential | 4/5 | Measurable outcome (reduced unpaid invoices) = strong reviews |
| MRR Path | 4/5 | $19-39/mo; multiple integrations = platform expansion path |
| Build Feasibility | 5/5 | Zapier-style integration to Jobber/QB/Square + SMS sequences = 2 weeks |
| Boring Business Bonus | 4/5 | Trade invoice collection = boring but adjacent to tech |

**New signals today**: Reddit: $18K MRR confirmed at r/SaaS ($1,400/mo per customer for accountant invoice speed); $47K uncollected receivables from forgetting to follow up; quote follow-up neglect is equally chronic
**Verdict**: BUILD
**Decision Status**: NEW
**Key Source Links**:
- https://www.reddit.com/r/SaaS/comments/1s19sc9/i_built_a_boring_saas_that_solves_one_small/
- https://www.reddit.com/r/sweatystartup/comments/xet68u/how_and_when_do_you_follow_up_with_clients_who/
- https://www.reddit.com/r/microsaas/comments/1u38pi1/sharing_how_i_went_from_0_to_85k_in_revenue_in_14/

> **Maps to**: `shortlisted/invoice-auto-followup-trades.md` (currently 94/105) — update Signal History

---

### 11. Dental Practice AI Operating System — Score: 87/105 (UPDATE)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Archy $50M Series C ($300M/yr payments, 1,000 practices); tab32 Alpine 17 AI agents at $95/mo; Aivory investment by European Dental Group |
| Competitor Weakness | 4/5 | Dentrix/Eaglesoft 20-year-old software; no tool automates insurance verification end-to-end |
| LTD Viability | 4/5 | High for point tools (AI scribe, insurance checker); dentists pay well and hate admin |
| No Free Tier | 4/5 | Dental software never free; willingness to pay very high |
| Channel Access | 3/5 | Dental industry requires specific channels (ADA, state dental assoc. forums, Dentaltown) |
| Content Potential | 4/5 | "dental practice management software", "dental insurance billing software", "AI dental scribe" |
| AppSumo Fit | 2/5 | Dentists not on AppSumo |
| Review Potential | 4/5 | HIPAA context = trust-critical = review-driven |
| MRR Path | 5/5 | $99-299/mo; insurance verification is daily = sticky subscription |
| Build Feasibility | 3/5 | HIPAA compliance + insurance portal integration = complex; "insurance eligibility checker" wedge = 2-3 weeks |
| Boring Business Bonus | 4/5 | Dentistry = unglamorous professional service |

**New signals today**: Zirco.ai detailed — AI handles full dental front desk: answers calls, verifies insurance (Playwright automation for carrier portals + Availity API), books in Dentrix/Open Dental; "insurance verification only" tool first ($99/mo) = beachhead; tab32 Alpine $95/mo with 17 AI agents
**Verdict**: EXPLORE FURTHER — start with "insurance eligibility checker" wedge
**Decision Status**: NEW
**Key Source Links**:
- https://news.ycombinator.com/item?id=47385090 (Zirco.ai)
- https://www.archy.com/blog/weve-raised-50-million-to-bring-dental-practices-into-the-ai-era
- https://tab32.com/tab32-launches-alpine-bringing-agentic-ai-to-independent-dental-practices/

> **Maps to**: `shortlisted/dental-practice.md` — update Signal History

---

### 12. Veterinary Practice AI (SOAP Notes + Receptionist) — Score: 83/105 (NEW)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Provet $55K professionals / 45 countries adds AI agents; Acorn Plus AI receptionist + SOAP notes launched Oct 2026 |
| Competitor Weakness | 4/5 | Dental is 2-3 years ahead; vet is following same pattern — legacy software pain, staffing crisis, same dynamics |
| LTD Viability | 5/5 | Vets well-paid, hate paperwork; $299-499 LTD for scribe tool is feasible |
| No Free Tier | 4/5 | Vet software never free |
| Channel Access | 3/5 | Veterinary-specific channels; VIN (Veterinary Information Network), state vet assoc. |
| Content Potential | 4/5 | "veterinary SOAP notes AI", "vet clinic scheduling", "vet practice management software" |
| AppSumo Fit | 2/5 | Vets not on AppSumo |
| Review Potential | 4/5 | ROI-driven when documentation time saved |
| MRR Path | 4/5 | $99-199/mo per practice; controlled substance tracking = sticky compliance layer |
| Build Feasibility | 4/5 | AI SOAP note generator for vets = 2-3 weeks; full PIMS = 12+ months |
| Boring Business Bonus | 4/5 | Veterinary = unglamorous professional service |

**Verdict**: EXPLORE FURTHER — AI SOAP note generator as wedge first
**Decision Status**: NEW
**Next Steps**: Confirm whether VetScribe / existing shortlisted vet file covers this; build narrow AI SOAP note tool for indie vet clinics
**Risks**: (1) Dental is saturated; vet may face same wall soon; (2) HIPAA-equivalent compliance (VCPR); (3) Acorn.vet already there
**Key Source Links**:
- https://news.cision.com/nordhealth-oy/r/provet-launches-the-first-all-in-one-veterinary-pims-built-for-ai-agents,c4366240
- https://acorn.vet/blog/introducing-acorn-plus-ai-receptionist

> **Maps to**: `shortlisted/vetscribe-ai-soap-notes.md` — check and update Signal History

---

### 13. Auto Repair Fleet Account Billing + Parts Reconciliation — Score: 80/105 (NEW)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | Tekmetric ($179/mo), Shopmonkey ($199-475/mo) confirm market; fleet billing gap documented in Capterra reviews |
| Competitor Weakness | 4/5 | Mainstream tools optimize for retail customer flow; fleet billing (net-30, PO-based) is a different AR model they defer to QB for |
| LTD Viability | 3/5 | $79-99 LTD; moderate fit — B2B fleet shops buy on demo/ROI not impulse |
| No Free Tier | 4/5 | No free auto shop fleet billing tools |
| Channel Access | 3/5 | r/MechanicAdvice, r/AutoMechanic, NAPA AutoCare owner Facebook groups, ASA forums |
| Content Potential | 3/5 | "fleet account billing auto repair", "auto shop fleet management" |
| AppSumo Fit | 2/5 | Auto repair shops less AppSumo-native |
| Review Potential | 3/5 | Niche audience; word-of-mouth in shop owner circles |
| MRR Path | 4/5 | $29/mo SaaS; upsell to multi-shop at $149/mo |
| Build Feasibility | 4/5 | Fleet customer profiles + PO-linked ROs + net-30 statements + parts variance = 4-5 weeks |
| Boring Business Bonus | 5/5 | Auto repair = deeply boring |

**Verdict**: EXPLORE FURTHER
**Decision Status**: NEW
**Key Source Links**:
- https://blog.torque360.co/the-top-auto-repair-software/
- https://www.capterra.com/p/169022/Shopmonkey/reviews/
- https://capterra.com/p/190952/Tekmetric/reviews/

> **New file**: `shortlisted/auto-repair-fleet-billing.md`

---

## Tier 2: Worth Exploring (Score 55-74)

### 14. AI Voice Receptionist for Trades (Multi-Market) — Score: 71/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Broccoli $52M (1,500 businesses, 10M conversations, 2.5M booked appointments); UpSmith $10M Series A |
| Competitor Weakness | 3/5 | Crowded at the "answer the call" layer; differentiation = post-call workflow (CRM sync, dispatch trigger, insurance verification) |
| LTD Viability | 2/5 | AI infra costs → subscription required |
| No Free Tier | 3/5 | Conduit/Dolfyn/KraftunAI all in market |
| Channel Access | 3/5 | HVAC/plumbing communities exist but crowded pitches |
| Content Potential | 3/5 | "AI answering service HVAC", "miss fewer calls contractor" |
| AppSumo Fit | 2/5 | AI infra cost = not LTD-able |
| Review Potential | 3/5 | ROI story is clear (never miss a call) |
| MRR Path | 4/5 | $300-800 MRR per client at ~80% margin |
| Build Feasibility | 3/5 | Callin.io + n8n + Cal.com stack = 3-4 weeks per vertical |
| Boring Business Bonus | 4/5 | HVAC/plumbing = boring |

**Verdict**: EXPLORE FURTHER — differentiate on post-call workflow depth
**Signal Frequency**: Growing — multiple entrants confirming market timing
**Key Source Links**:
- https://news.ycombinator.com/item?id=47138087 (Conduit AI)
- https://news.ycombinator.com/item?id=48580402 (Dolfyn AI)
- https://www.newswire.com/news/broccoli-raises-52m-led-by-khosla-ventures-to-help-home-services-businesses

---

### 15. CMMS / Maintenance Work Order for Small Facilities Teams — Score: 68/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | UpKeep ($45+/user/mo); r/maintenance thread 44 comments = validated demand; Hippo → Eptura migration disruption active |
| Competitor Weakness | 4/5 | Hippo acquired by Eptura and broken; "simple like Hippo used to be" = exact positioning |
| LTD Viability | 3/5 | CMMS is B2B with longer sales cycles; LTD works for work order submission tier only |
| No Free Tier | 3/5 | UpKeep/Limble paid; some free tier exists |
| Channel Access | 3/5 | r/maintenance, facility manager LinkedIn groups |
| Content Potential | 3/5 | "simple CMMS software", "work order system small building", "Hippo CMMS alternative" |
| AppSumo Fit | 2/5 | CMMS is enterprise; LTD harder sell |
| Review Potential | 3/5 | Moderate |
| MRR Path | 3/5 | $29-79/mo for 2-10 maintainers; slower sales cycle |
| Build Feasibility | 4/5 | Location-based asset tree + work orders + mobile = 3-4 weeks |
| Boring Business Bonus | 4/5 | Facility maintenance = boring |

**Verdict**: EXPLORE FURTHER — target Hippo refugees specifically
**Key Source Links**:
- https://www.reddit.com/r/maintenance/comments/1jukvvq/work_order_system/
- https://www.reddit.com/r/maintenance/comments/1po18bd/cmms_software_for_work_order_recommendations/

---

### 16. Job-Based Crew Scheduling for Service Businesses — Score: 65/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | r/smallbusiness thread "surprised I'm not finding many options" (9 comments validation); ContractorsUS 27-comment thread showing fragmentation |
| Competitor Weakness | 3/5 | When I Work / 7shifts are shift-focused; no focused "job dispatch + crew scheduler + per-job labor cost" at affordable price |
| LTD Viability | 3/5 | Moderate — slightly narrower than other ideas |
| No Free Tier | 3/5 | Generic shift-scheduling free tiers exist |
| Channel Access | 3/5 | r/smallbusiness, r/ContractorsUS, r/landscaping |
| Content Potential | 3/5 | "job scheduling software small business", "crew scheduling by job" |
| AppSumo Fit | 3/5 | Small service business = AppSumo adjacent |
| Review Potential | 3/5 | Moderate |
| MRR Path | 3/5 | $29-69/mo |
| Build Feasibility | 4/5 | Job-centric scheduler = 3-4 weeks |
| Boring Business Bonus | 3/5 | Cleaning/landscaping/contractors = boring |

**Verdict**: EXPLORE FURTHER — validate before building; already close to multiple existing ideas
**Key Source Links**:
- https://www.reddit.com/r/smallbusiness/comments/1uuzrtc/scheduling_apps_built_around_jobsprojects/
- https://www.reddit.com/r/ContractorsUS/comments/1smcm8c/

---

### 17. Accounting Firm Client Document Collection Portal — Score: 72/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Indie hacker hit $8.5K in 14 months from single Reddit post start — direct validation |
| Competitor Weakness | 3/5 | Liscio/TaxDome/Canopy all $200-500/mo enterprise; gap at $49-99/mo |
| LTD Viability | 3/5 | Seasonal use case = LTD attractive; risk: low recurring usage |
| No Free Tier | 3/5 | Email chains = current state |
| Channel Access | 3/5 | CPA forums (AICPA, state society), accounting Facebook groups |
| Content Potential | 3/5 | "CPA client portal", "accounting document collection" |
| AppSumo Fit | 3/5 | Accountants are on AppSumo; $49 LTD for seasonal tool = strong pitch |
| Review Potential | 3/5 | Professional tool = reviews exist in niche forums |
| MRR Path | 2/5 | Seasonal = churn risk outside Jan-Apr |
| Build Feasibility | 5/5 | Checklist + file upload + email reminders = 2 weeks |
| Boring Business Bonus | 3/5 | Accounting = boring-adjacent |

**Verdict**: EXPLORE FURTHER — validated market, strong build feasibility, seasonal MRR risk
**Key Source Links**:
- https://www.reddit.com/r/microsaas/comments/1u38pi1/sharing_how_i_went_from_0_to_85k_in_revenue_in_14/
- https://www.reddit.com/r/SaaS/comments/1t3d0lh/a_boring_saas_thats_quietly_making_over_3k_mrr/

---

### 18. Salon & Beauty AI Receptionist (Standalone Overlay) — Score: 67/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 3/5 | Mangomint launched Mira (Oct 2026) with AI receptionist; Vagaro/Mindbody incumbents haven't added this yet |
| Competitor Weakness | 4/5 | Existing AI receptionist tied to one specific booking software; standalone overlay for Vagaro/Mindbody/Fresha unbuilt |
| LTD Viability | 4/5 | Salon owners understand value of never missing a call; $299-499 LTD feasible |
| No Free Tier | 3/5 | Generic call answering has free tiers |
| Channel Access | 3/5 | Salon owner Facebook groups, beauty industry forums |
| Content Potential | 3/5 | "AI receptionist beauty salon", "salon booking software" |
| AppSumo Fit | 2/5 | AI infra costs = LTD problematic |
| Review Potential | 3/5 | Moderate |
| MRR Path | 3/5 | $299-499 LTD or $49-99/mo per salon |
| Build Feasibility | 4/5 | Twilio-based AI receptionist with Vagaro/Mindbody API = 2-3 weeks |
| Boring Business Bonus | 2/5 | Beauty/salon = not boring |

**Verdict**: EXPLORE FURTHER
**Key Source Links**:
- https://www.mangomint.com/blog/introducing-mira-the-ai-receptionist-for-beauty-and-wellness/

---

### 19. Owner-Operator IFTA / Trucking Compliance Companion — Score: 72/105

This is a focused wedge of the Small Fleet TMS (already Tier 1). An IFTA-only mobile app for solo truckers as a beachhead.

**Verdict**: EXPLORE FURTHER — build as wedge into full TMS
**Key Source Links**: Same as Small Fleet TMS above

---

### 20. FSM + Google LSA Attribution (Crewbird Model) — Score: 71/105

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | Crewbird founder's dad carpet cleaning approaching 3x ROAS; multiple HN commenters validating gap |
| Competitor Weakness | 4/5 | No existing FSM tool has native Google LSA API integration at any price point |
| LTD Viability | 3/5 | LTD feasible for FSM component; LSA tracking = recurring value |
| No Free Tier | 4/5 | No free FSM + LSA combo |
| Channel Access | 3/5 | Home service businesses spending $2K+/mo on LSA with zero ROAS visibility |
| Content Potential | 3/5 | "Google LSA tracking", "HVAC CRM Google Ads" |
| AppSumo Fit | 3/5 | Moderate |
| Review Potential | 3/5 | ROI-driven = clear reviews |
| MRR Path | 4/5 | $29-49/mo; Google LSA spend visibility = very sticky |
| Build Feasibility | 4/5 | Crewbird already building; Google Ads API + FSM = 4-6 weeks |
| Boring Business Bonus | 4/5 | Home services = boring |

**Verdict**: EXPLORE FURTHER — Crewbird may already be solving this
**Key Source Links**:
- https://news.ycombinator.com/item?id=50418273
- https://getcrewbird.com/

---

## Tier 3: Weak / Pass (Score <55)

21. **Direct Mail SaaS for Manufacturing Warehouses** — Pass. The distribution innovation (physical mail) is interesting but the product category is too narrow and the acquisition strategy isn't replicable via typical SaaS channels. Score: 45/105

22. **Mizarah / Progress Billing for UAE Contractors** — Pass for US build (highly regional with VAT specifics); EXPLORE for US AIA G702/G703 billing subcontractors (progress billing = 700K+ US subcontractors doing stage billing on Excel). Score: 52/105 as-is, 68/105 for US AIA clone.

23. **Franchise Operations AI (Delightree model)** — Pass. Too complex to build (6+ weeks minimum); Delightree already funded at $25M and growing 20x. Score: 42/105

24. **Documentorium / PDF Quote Engine for Trades** — Weak. Hundreds of paying users validates niche but too narrow as standalone; better as feature within FSM product. Score: 48/105

25. **InstaBid Solo / Instant Quote Wizard** — Weak. Specific quoting wizard for pressure washing / home services; founder built it but no revenue disclosed. Too narrow for standalone product. Score: 50/105

26. **Agentic CRM for Solo Field Workers via WhatsApp** — Interesting pattern but 2027 opportunity; AI tool costs still need to come down; too early for profitable LTD product. Score: 50/105

27. **Contractor Compliance & Safety Tech (COI Tracker)** — Moderate potential but niche audience (small GCs with subcontractor COI compliance). Covered indirectly by existing shortlisted `subcontractor-compliance-tracking.md`. Score: 55/105

---

## Top 3 Recommendations

1. **Lawn Care Route Optimization / SA Replacement** — Service Autopilot's post-Xplor acquisition collapse is an *active* market dislocation happening right now. 500K+ potential buyers. No lawn care software on AppSumo = first-mover. Score: 99/105 — Key source: https://lawncrewpro.com/software/service-autopilot-review/

2. **Field Service Management + Job Profitability Analytics** — 200K+ Jobber users with zero per-job analytics. "Friday night Excel ritual" is a universal pain. API-layer tool = no behavior change required. Score: 99/105 — Key source: https://www.reddit.com/r/FieldService/comments/1tggzn6/

3. **Small Fleet TMS for 1-10 Trucks** — 500K+ owner-operators between free tools with 2005 interfaces and enterprise TMS at $18-40K/yr. At peak signal (100/105). Score: 100/105 — Key source: https://www.reddit.com/r/OwnerOperators/comments/1m1z4y1/tms_expensive_af/

---

## Signal Frequency Summary

| Idea | Days of Signal | Trend | Priority |
|------|---------------|-------|---------|
| Small Fleet TMS | 200+ days | Stable at max (100/105) | CRITICAL |
| Landscaping/Lawn Care | 200+ days | Accelerating (99/105 + SA collapse) | CRITICAL |
| Field Service / Job Analytics | 60+ days | Increasing (99/105) | CRITICAL |
| HVAC Job Costing | 60+ days | Increasing (98/105) | HIGH |
| Pest Control Vertical | 150+ days | Stable-High (98/105) | HIGH |
| Gym/Fitness Studio | 120+ days | Stable (93/105) | HIGH |
| Voice-to-Invoice Trades | 20+ days | Increasing (93/105 + global wave) | HIGH |
| Invoice Auto-Follow-Up | 60+ days | Stable (94/105) | HIGH |
| Property Management | 90+ days | Increasing (86/105) | MEDIUM |
| Dental AI OS | 15 days | Growing (87/105) | MEDIUM |
