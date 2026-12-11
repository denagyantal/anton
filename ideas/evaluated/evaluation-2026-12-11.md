# Idea Evaluation — 2026-12-11

**Sources**: reddit-2026-12-11, hn-indiehackers-2026-12-11, competitor-analysis-2026-12-11, trends-2026-12-11

**Deduplication note**: All 12 Tier 1 ideas map to existing shortlisted files. Signal History rows have been appended to those files. No net-new Tier 1 files created today.

---

## Tier 1: Strong Opportunities (Score 75+)

### 1. Field Service Job Profitability Analytics — Score: 96/105
*(Updates `job-profitability-tracker-trades.md` — was 95)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | "Anyone actually know their numbers or are we all just guessing?" r/FieldService thread ID reconfirmed; 6 source URLs from different subreddits |
| Competitor Weakness | 5/5 | Jobber analytics superficial; ServiceTitan $200–$500/user/mo; no lightweight middleware under $100/mo |
| LTD Viability | 4/5 | $59–79 LTD; "stop guessing which jobs are profitable" = AppSumo-ready pitch |
| No Free Tier | 4/5 | No free job-level P&L tool confirmed |
| Channel Access | 4/5 | r/FieldService, r/decisionlayer, r/smallbusiness, r/CFORealtalk, r/Tech4LocalBusiness — 5 communities |
| Content Potential | 4/5 | "job costing HVAC", "Jobber analytics" = low-competition SEO |
| AppSumo Fit | 4/5 | "See which jobs are making you money" = clear AppSumo pitch |
| Review Potential | 4/5 | Owners review when margin improvements are measurable |
| MRR Path | 4/5 | Jobber/ServiceTitan API = recurring stickiness |
| Build Feasibility | 4/5 | API connector + dashboard = 3–4 weeks MVP |
| Boring Business Bonus | 5/5 | HVAC/plumbing/landscaping = deeply boring |

**Weighted Total: 96/105** (↑1 from 95)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Build Jobber API integration first (largest user base); ServiceTitan second. Ship "Friday night Excel vs Sunday dashboard" framing.  
**Risks**: MarginRun + JobCova competitors emerging; build window narrowing. Jobber may add profitability analytics natively.  
**Key Source Links**:
- https://www.reddit.com/r/FieldService/comments/1tggzn6/anyone_actually_know_their_numbers_or_are_we_all/
- https://www.reddit.com/r/decisionlayer/comments/1ukt3xg/how_do_you_track_margin_by_job_type_when_your/
- https://www.reddit.com/r/smallbusiness/comments/1t84e60/how_are_you_guys_tracking_profit_per_technician/
- https://www.reddit.com/r/CFORealtalk/comments/1vbnwr3/home_services_companies_how_do_you_track_job/
- https://www.reddit.com/r/Tech4LocalBusiness/comments/1vasnmv/a_lesson_from_building_software_for_trades/

**Signal Frequency**: Persistent across 6+ months; 10+ community appearances; still increasing

---

### 2. Small Landlord Property Management (10–80 Units) — Score: 100/105
*(Updates `property-management.md` — stable at max)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 10.6M US individual landlords; AppFolio 50-unit minimum documented; Buildium "SO MANY bugs"; DoorLoop 10-day payment delays; AveryIQ AI-native building in this space |
| Competitor Weakness | 5/5 | AppFolio $3–4/unit/mo actual cost; Buildium hours-long support; DoorLoop support "vanished after 3-4 meetings" |
| LTD Viability | 5/5 | $79–99 LTD confirmed; "pay once, manage forever" = strong landlord framing |
| No Free Tier | 3/5 | TurboTenant/Innago free — but both lack maintenance loop |
| Channel Access | 5/5 | BiggerPockets 2M+; r/realestateinvesting 500K+; r/LeaseLords, r/PptyMgmtSoftware active |
| Content Potential | 5/5 | "landlord software", "AppFolio alternative", "Buildium alternative" = high intent |
| AppSumo Fit | 5/5 | No dedicated PM tool for small landlords on AppSumo = first-mover |
| Review Potential | 4/5 | Landlords review when it saves time and reduces disputes |
| MRR Path | 5/5 | Maintenance ticketing, e-sign leases, compliance = recurring stickiness |
| Build Feasibility | 4/5 | Core MVP: rent collection + maintenance + leases = 4–6 weeks |
| Boring Business Bonus | 4/5 | Unglamorous property management |

**Weighted Total: 100/105** (stable at max)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Ship "accidental landlord" positioning; instant ACH + maintenance portal as differentiators.  
**Risks**: 6+ new entrants in 90 days; AveryIQ AI-native direct competitor; market heating rapidly.  
**Key Source Links**:
- https://www.reddit.com/r/PptyMgmtSoftware/comments/1t6hth8/demoed_every_major_pm_platform_in_2025_before/
- https://www.reddit.com/r/PropertyManagement/comments/1jsg0tw/do_not_use_doorloop/
- https://www.reddit.com/r/PropertyManagement/comments/1moe246/doorloop_alternative/
- https://www.reddit.com/r/PptyMgmtSoftware/comments/1sx4uzr/keep_or_kill_appfolio/
- https://news.ycombinator.com/item?id=47741527

**Signal Frequency**: 50+ mentions across 9 months; consistently increasing

---

### 3. Lightweight TMS for Small Truck Fleets (5–30 Trucks) — Score: 99/105
*(Updates `small-fleet-tms.md` — stable)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 99.3% of trucking carriers are small to mid-size; ELD mandated; roll-off dispatcher 7 trucks confirmed on Excel |
| Competitor Weakness | 5/5 | McLeod/TMW $18-40K/yr; "looks like it's from 2005"; IFTA auto-calc eliminates 4-8 hrs/quarter = ROI story |
| LTD Viability | 3/5 | ELD hardware costs make LTD harder; IFTA tool standalone at $79 LTD viable |
| No Free Tier | 5/5 | No free ELD+IFTA+dispatch combo exists |
| Channel Access | 4/5 | r/TruckDispatchers, r/logistics, r/OwnerOperators, r/Truckers |
| Content Potential | 4/5 | "IFTA software", "small fleet TMS", "dispatch software 5 trucks" |
| AppSumo Fit | 3/5 | Truckers less AppSumo-native; direct community sales stronger |
| Review Potential | 4/5 | Truckers review on CDLLife, Truckpedia forums |
| MRR Path | 5/5 | Compliance = non-discretionary recurring |
| Build Feasibility | 3/5 | IFTA calc + dispatch = 4–6 weeks; ELD hardware adds complexity |
| Boring Business Bonus | 5/5 | Small trucking = deeply boring + compliance-driven |

**Weighted Total: 99/105** (stable)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Build IFTA automation first (best ROI story); add dispatch layer second; skip ELD hardware initially.  
**Risks**: TruckDocsAI $19.99/mo launched (DOT compliance); Aura Dispatch 2027 (pre-launch); Datatruck $12M from Jan 2026; market heating.  
**Key Source Links**:
- https://www.reddit.com/r/TruckDispatchers/comments/1r0wc5m/who_else_is_still_dispatching_roll_off_trucks/
- https://www.reddit.com/r/logistics/comments/1n7d5xl/recommendations_for_dispatch_software_migrating/
- https://www.reddit.com/r/TruckDispatchers/comments/1r0qmrb/dispatchers_ownerops_what_do_you_wish_your_tms/
- https://www.reddit.com/r/OwnerOperators/comments/1rq8sjh/small_fleet_owner_15_trucks_called_her_admin_work/
- https://www.businessfleet.com/news/truckdocsai-launches-ai-powered-compliance-platform-for-owner-operators-and-small-fleets

**Signal Frequency**: 15+ mentions over 6 months; stable; competitors now entering

---

### 4. Landscaping / Lawn Care Operations Software — Score: 100/105
*(Updates `landscaping-lawn-care.md` — stable at max)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 600K+ landscaping businesses; LMN $6K+/yr confirmed; SA Xplor lock-in still active refugee market |
| Competitor Weakness | 5/5 | SA post-Xplor: 25% price hike + GPS removed + payment processor lock-in = "single largest switching moment in lawn care software history" |
| LTD Viability | 5/5 | $79–99 LTD; "no processor lock-in" = landable AppSumo hook |
| No Free Tier | 3/5 | Yardbook is free (Android-only, iOS still beta) |
| Channel Access | 5/5 | r/lawncare 500K+; r/landscaping; LawnSite.com 1M+; Lawn Care Business Owners FB 100K+ |
| Content Potential | 5/5 | "Service Autopilot alternative", "lawn care scheduling software", "LMN alternative" |
| AppSumo Fit | 5/5 | No lawn-care-specific tool on AppSumo = first-mover |
| Review Potential | 4/5 | Lawn care operators leave reviews after switching from SA |
| MRR Path | 5/5 | Recurring route scheduling = high retention; chemical compliance = regulatory stickiness |
| Build Feasibility | 4/5 | Route optimization + recurring billing + chemical log = 6–8 weeks |
| Boring Business Bonus | 5/5 | Lawn care = deeply boring + seasonal compliance |

**Weighted Total: 100/105** (stable at max)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Build SA refugee migration tool first; chemical compliance log as regulatory differentiator; Crewtavo open-source as market signal — build cloud-hosted version faster.  
**Risks**: Crewtavo (open-source AGPL-3.0 lawn/roofing FSM) now live; 3+ new entrants in 90 days. Speed to market critical.  
**Key Source Links**:
- https://www.reddit.com/r/landscaping/comments/1w0673o/landscaping_software/
- https://www.reddit.com/r/LawnCarePros/comments/1d0mlrh/what_do_you_dislike_about_your_current_lawncare/
- https://www.reddit.com/r/LandscapingPros/comments/1w4njea/built_a_schedulingquotinginvoicing_tool_after_my/
- https://news.ycombinator.com/item?id=50825833
- https://xplorpay.com/insights/clearent-acquires-controlling-interest-in-green-industry-field-services-management-saas-business-service-autopilot/

**Signal Frequency**: 50+ mentions across 9+ months; stable at max

---

### 5. Auto Repair Shop Management (Solo/2-Bay) — Score: 100/105
*(Updates `auto-repair-shop-management.md` — stable at max)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 190K+ US shops; Shopmonkey 2.0 fallout still fresh; QB sync broken on Shopmonkey 2.0 confirmed |
| Competitor Weakness | 5/5 | Mitchell 1 "outdated and cumbersome"; Shopmonkey "disaster"; Tekmetric $199-349/mo; $79-99 dead zone confirmed |
| LTD Viability | 4/5 | $79–99 LTD confirmed viable; DVI photo storage is ongoing cost |
| No Free Tier | 4/5 | ARI $29/mo near-free but very limited |
| Channel Access | 4/5 | r/MechanicAdvice, r/AutoRepair, ASA forums, NAPA AutoCare network |
| Content Potential | 4/5 | "best auto repair software", "Shopmonkey alternative", "Mitchell 1 alternative" |
| AppSumo Fit | 3/5 | Auto repair underrepresented on AppSumo; Shopmonkey 2.0 fallout creates urgency |
| Review Potential | 4/5 | Shop owners active on G2/Capterra when switching |
| MRR Path | 4/5 | DVI storage, labor guides, parts ordering = recurring |
| Build Feasibility | 3/5 | VIN lookup + parts catalog + DVI = complex; 8–10 weeks |
| Boring Business Bonus | 5/5 | Auto repair = deeply boring, high churn loyalty |

**Weighted Total: 100/105** (stable at max)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Android-first MVP (competitors iOS-biased); flat $79/mo + no contracts as positioning vs Shopmonkey's forced processor; DVI as wedge feature.  
**Risks**: AutoLeap well-funded ($179+/mo but moving upmarket); Shopmonkey may fix 2.0 issues.  
**Key Source Links**:
- https://www.capterra.com/p/169022/Shopmonkey/reviews/?page=6
- https://www.capterra.com/p/190952/Tekmetric/reviews/
- https://shoptechscore.com/tekmetric-vs-shopmonkey/
- https://repairius.com/best-auto-repair-shop-software

**Signal Frequency**: 30+ mentions across 9 months; stable at max

---

### 6. Insurance Agency Management (Small AMS) — Score: 98/105
*(Updates `insurance-agency-management.md` — stable)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 40K+ indie agencies; AMS360/HawkSoft/Applied Epic all confirmed; agencies losing 15–25 hrs/week to manual work |
| Competitor Weakness | 5/5 | Applied Epic $10-25K setup; AMS360 14% YoY hike; Vertafore $1,500 exit fee; "They all suck" = consistent sentiment |
| LTD Viability | 4/5 | $89–119 LTD viable; zero AMS on AppSumo = first-mover |
| No Free Tier | 5/5 | No free AMS exists |
| Channel Access | 4/5 | r/Insurance, r/InsuranceAgent, Big I (IIABA) community, state PIA chapters |
| Content Potential | 3/5 | "insurance agency software small", "AMS360 alternative", "affordable AMS" |
| AppSumo Fit | 4/5 | Completely absent from AppSumo; agents price-sensitive and spreadsheet-heavy |
| Review Potential | 4/5 | Insurance professionals active on G2/Capterra/Capterra |
| MRR Path | 5/5 | Policy renewals, compliance tracking = persistent recurring value |
| Build Feasibility | 4/5 | Client/policy DB + renewal alerts + commission calc + document vault = 4–6 weeks MVP |
| Boring Business Bonus | 5/5 | Insurance agency management = completely VC-ignored, unglamorous |

**Weighted Total: 98/105** (stable)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Flat $69/mo per agency (unlimited users) + AI-powered client intake that follows up automatically for missing information = differentiated wedge vs NowCerts.  
**Risks**: IVANS carrier integrations expected by mature agencies; E&O documentation varies by state.  
**Key Source Links**:
- https://capterra.com/p/79412/HawkSoft-CMS/reviews/?page=3
- https://madgeek.ai/resources/insurance-agency-software-gap-map-2026
- https://getperspective.ai/blog/best-insurance-agency-management-software-2026-8-platforms-ranked-by-client-intake
- https://insuranceaitools.com/best/insurance-agency-software/
- https://www.sonant.ai/blog/best-insurance-agency-management-system

**Signal Frequency**: 20+ mentions over 7 months; stable; AI intake angle is new today

---

### 7. AI Voice Receptionist for Trades (1–5 Tech Shops) — Score: 86/105
*(Updates `ai-voice-receptionist-trades.md` — ↑1 from 85)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | Avoca $125M at $1B; Ops Badger $8K MRR at 11 customers ($727/client); category fully proven |
| Competitor Weakness | 3/5 | Category crowded at top; white space = pool/spa/chimney + Spanish-first + sub-$99/mo for 1-5 tech |
| LTD Viability | 3/5 | Telephony ongoing costs; $299–499 team LTD feasible |
| No Free Tier | 5/5 | No free AI voice for trades |
| Channel Access | 4/5 | r/HVAC 140K+, r/Plumbing, r/sweatystartup, trade FB groups |
| Content Potential | 4/5 | "AI phone answering HVAC", "missed call AI service business" |
| AppSumo Fit | 3/5 | LTD software layer + call credits model workable |
| Review Potential | 4/5 | Contractors evangelize when they recover missed jobs |
| MRR Path | 5/5 | Monthly telephony = high LTV |
| Build Feasibility | 4/5 | Vapi/Twilio + scheduling webhook = 3–4 weeks MVP |
| Boring Business Bonus | 5/5 | HVAC/plumbing = deeply boring |

**Weighted Total: 86/105** (↑1 from 85)

**Verdict**: BUILD (sub-vertical niche angle)  
**Decision Status**: NEW  
**Next Steps**: Build for pool & spa or chimney sweep — sub-verticals not yet served by Avoca/Broccoli. OR go Spanish-first for Latino-owned trades. OneClickBuddy confirmed flat-fee $500/mo model works.  
**Risks**: Market crowding accelerating; Broccoli $52M (Khosla+YC) + Avoca $1B consolidating; entering general HVAC/plumbing head-on is risky.  
**Key Source Links**:
- https://pivot180.ai/resources/ai-home-service-business-guide-2026
- https://www.indiehackers.com/post/i-built-an-ai-receptionist-for-hvac-and-plumbing-companies-you-can-call-it-right-now-xbiUAuPUWl8V8U4sCGmf
- https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HfU7QyKGE
- https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfHOFFtY3gE
- https://www.reddit.com/r/sweatystartup/comments/14dmdsl/how_my_brothers_roofing_business_sparked_an_idea/

**Signal Frequency**: 15+ mentions; market accelerating but crowding at top — white space narrowing to niches

---

### 8. Contractor Change Order Capture (On-Site Digital Sign-Off) — Score: 88/105
*(Updates `contractor-change-order-capture.md` — ↑1 from 87; already in BMAD pipeline)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | "Lost like $800 once because I trusted a handshake on 'just add that extra outlet'" = universal contractor pain |
| Competitor Weakness | 4/5 | FSM tools bury signing 5 screens deep; DonePacket is very early stage |
| LTD Viability | 5/5 | $59 LTD = "stop losing $500/job on verbal agreements" sells itself |
| No Free Tier | 4/5 | No free change order signing tools |
| Channel Access | 4/5 | r/Contractor, r/sweatystartup, r/ContractorEstimates, r/Construction |
| Content Potential | 3/5 | "change order app", "contractor estimate signing on-site" |
| AppSumo Fit | 4/5 | "Pays for itself on first job" = strong AppSumo pitch |
| Review Potential | 4/5 | Contractors vocal when tool saves real money |
| MRR Path | 4/5 | QBO + Stripe integration = natural monthly stickiness |
| Build Feasibility | 5/5 | Narrowest possible MVP: line items + signature + PDF + email = 1–2 weeks |
| Boring Business Bonus | 4/5 | Contracting = boring |

**Weighted Total: 88/105** (↑1 from 87)

**Verdict**: BUILD  
**Decision Status**: BUILDING (PRD created in `_bmad-output/planning-artifacts/prd-contractor-change-order-capture.md`)  
**Next Steps**: BMAD pipeline already running. Architecture → Epics → Sprint Planning next.  
**Risks**: Narrow moat; FSM tools can add this feature; DonePacket is a concurrent early-stage competitor.  
**Key Source Links**:
- https://www.reddit.com/r/SmallBusiness_US/comments/1vxbxol/what_software_do_you_use_to_track_change_orders/
- https://www.reddit.com/r/smallbusiness/comments/1qc97nc/ever_realize_later_you_never_billed_for_extra_work/
- https://www.reddit.com/r/ConstructionManagers/comments/1o99xjg/whats_your_dream_change_order_solution/
- https://www.reddit.com/r/microsaas/comments/1q19ics/i_validated_a_boring_b2b_microsaas_in_48_hours/
- https://www.reddit.com/r/ConstructionMNGT/comments/1vtlz2u/how_often_does_extra_work_get_missed_because_it/

**Signal Frequency**: 5+ mentions; fresh validation today confirms ongoing pain

---

### 9. Cleaning Business Operations Software — Score: 86/105
*(Updates `cleaning-service-management.md` — ↑2 from 84)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | BlastoClean IH launch got 100+ comments (viral); ZenMaid $3M ARR bootstrapped = adjacent playbook |
| Competitor Weakness | 4/5 | Jobber general FSM (not cleaning-specific); ZenMaid scheduling-only (lacks job costing + payroll bridge) |
| LTD Viability | 4/5 | $99–149 LTD reasonable; ZenMaid has LTD demand |
| No Free Tier | 3/5 | ZenMaid free tier exists |
| Channel Access | 4/5 | r/CleaningBusiness, r/sweatystartup, Cleaning Business Owner FB groups |
| Content Potential | 4/5 | "cleaning business software", "ZenMaid alternative", "Jobber for cleaning" |
| AppSumo Fit | 4/5 | Cleaning-specific tool absent from AppSumo |
| Review Potential | 4/5 | Cleaning owners review actively when switching from Jobber |
| MRR Path | 4/5 | GPS clock-in → payroll → invoicing = high retention |
| Build Feasibility | 4/5 | GPS clock-in + photo proof + auto-invoice + weekly payroll = 4–6 weeks |
| Boring Business Bonus | 5/5 | Cleaning = deeply boring, $100B+ industry |

**Weighted Total: 86/105** (↑2 from 84)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Build cleaning-specific quoting logic (rooms, tasks, loaded labor rates) + before/after photo per job + SMS payment link. BlastoClean's IH virality confirms distribution via founder communities.  
**Risks**: BlastoClean is a live direct competitor (early stage); ZenMaid + Housecall Pro incumbent; autonomous AI cleaning companies emerging.  
**Key Source Links**:
- https://www.indiehackers.com/post/blastoclean-is-live-oct-1-MPyA9NmfNegxpdAaIRfp
- https://www.blastoclean.com
- https://news.ycombinator.com/item?id=48769010
- https://www.reddit.com/r/sweatystartup/comments/14xpnmg/ai_in_service_based_businesses/

**Signal Frequency**: 5+ mentions; BlastoClean IH virality is a new and significant signal today

---

### 10. QuickBooks Replacement for Solo Service Businesses — Score: 86/105
*(Updates `small-business-accounting.md` — ↑1 from 85)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | 76-upvote thread 108 comments "best alternatives"; Wave's paid transition fallout 2026 = time-sensitive |
| Competitor Weakness | 4/5 | QB $30 → $140/mo (10 years); Wave now paid; Xero $15-78/mo; crowded but mass exodus happening |
| LTD Viability | 4/5 | $79–99 LTD; "own your books forever" resonates with active switchers |
| No Free Tier | 3/5 | Wave was free — now limited; weakens pitch slightly |
| Channel Access | 5/5 | r/QuickBooks 500K+, r/smallbusiness, r/Bookkeeping, r/quickbooksonline |
| Content Potential | 5/5 | "QuickBooks alternative 2026", "Wave alternative" = very high search intent |
| AppSumo Fit | 4/5 | Accounting tools strong on AppSumo; "own your books" framing |
| Review Potential | 4/5 | Business owners review accounting software extensively |
| MRR Path | 4/5 | Payroll, tax filing, accountant collaboration = clear upsells |
| Build Feasibility | 3/5 | Double-entry accounting + bank reconciliation + reporting = real complexity; 10–16 weeks |
| Boring Business Bonus | 3/5 | Small business accounting = moderately boring |

**Weighted Total: 86/105** (↑1 from 85)

**Verdict**: EXPLORE FURTHER  
**Decision Status**: NEW  
**Next Steps**: The Wave refugee angle is time-sensitive (Wave's paid transition just happened this year). Consider a "contractor invoicing + job costing" wedge (simpler than full accounting) targeting Wave/Joist refugees. ContractorFlow concept: quote → job cost → invoice in under 3 minutes.  
**Risks**: Very crowded (Xero, FreshBooks, Zoho Books, Invoice Ninja); Wave's move created window but window is closing.  
**Key Source Links**:
- https://www.reddit.com/r/QuickBooks/comments/1r43tof/best_alternatives_to_quickbooks/
- https://www.reddit.com/r/quickbooksonline/comments/1vufw7k/whats_next_ridiculous_cost/
- https://www.reddit.com/r/smallbusiness/comments/1uo2my5/quickbooks_raising_prices_again/
- https://www.microgaps.com/gaps/2026-02-08-dead-simple-invoice-tool
- https://invoicefly.com/academy/wave-alternatives/

**Signal Frequency**: 10+ mentions over 2 months; Wave refugee window open NOW

---

### 11. Restaurant Delivery Consolidation & Food Cost AI — Score: 89/105
*(Updates `restaurant-operations.md` — stable)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 4/5 | 3-4 delivery tablets confirmed; vGrubs/Otter exist = market proven; only 26% using AI |
| Competitor Weakness | 4/5 | WISK/MarketMan $199+/mo; Otter exists but restaurant owners still complain; $49/mo gap real |
| LTD Viability | 4/5 | $99–149 LTD for 1 location; food cost ROI story is immediate |
| No Free Tier | 4/5 | No free delivery consolidation or food cost AI |
| Channel Access | 4/5 | r/restaurant, r/restaurateur, r/KitchenConfidential, restaurant FB groups |
| Content Potential | 4/5 | "restaurant inventory software", "food cost tracking app", "delivery tablet consolidation" |
| AppSumo Fit | 4/5 | Restaurant back-of-house gap on AppSumo |
| Review Potential | 4/5 | Restaurant owners review actively on G2/Yelp for Business |
| MRR Path | 4/5 | Ongoing platform API costs; delivery aggregation = recurring |
| Build Feasibility | 4/5 | POS integration + LLM reporting layer = 4–6 weeks for food cost; delivery aggregation API harder |
| Boring Business Bonus | 4/5 | Restaurants = unsexy, non-technical owners |

**Weighted Total: 89/105** (stable)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Build food cost AI wedge first (POS integration + weekly food cost report). Delivery tablet consolidation is secondary and harder (requires platform API partnerships).  
**Risks**: vGrubs, Otter, Deliverect are funded players in delivery consolidation; POS ecosystem lock-in.  
**Key Source Links**:
- https://www.reddit.com/r/restaurant/comments/1lmfneu/things_small_restaurant_owners_want_automated/
- https://www.reddit.com/r/POS/comments/1w6inj2/restaurant_owners_what_do_you_wish_your_pos_could/
- https://foodaidaily.com/blog/best-ai-tools-small-restaurants-2026/
- https://www.dooza.ai/blog/best-ai-tools-for-restaurants

**Signal Frequency**: 8+ mentions over 6 months; food cost AI 26% adoption = large underserved majority

---

### 12. Post-Job Follow-Up & Review Automation — Score: 97/105
*(Updates `post-job-follow-up-automation.md` — stable)*

| Criterion | Score | Notes |
|-----------|-------|-------|
| Market Validation | 5/5 | CraftBoop $29/mo with paying users (live!); OnToolsAI launched March 2026; both confirm tradespeople won't ask for reviews without automation |
| Competitor Weakness | 5/5 | CraftBoop email-only; SMS-first + Google Business Profile integration unbuilt |
| LTD Viability | 5/5 | $59–79 LTD; "get reviews automatically after every job" = immediate ROI |
| No Free Tier | 4/5 | No free post-job follow-up tool |
| Channel Access | 4/5 | r/sweatystartup, r/handyman, trade FB groups |
| Content Potential | 4/5 | "get more Google reviews contractor", "HVAC review automation" |
| AppSumo Fit | 5/5 | Perfect LTD product; immediate ROI story |
| Review Potential | 4/5 | Ironically, service owners will review a tool that gets them reviews |
| MRR Path | 4/5 | SMS integration = recurring cost = natural subscription stickiness |
| Build Feasibility | 5/5 | SMS + email sequence after job completion = 2–3 weeks |
| Boring Business Bonus | 5/5 | HVAC/plumbing/cleaning/landscaping = deeply boring |

**Weighted Total: 97/105** (stable)

**Verdict**: BUILD  
**Decision Status**: NEW  
**Next Steps**: Build SMS-first (not email-first like CraftBoop); integrate Google Business Profile link directly; FSM webhook integration (Jobber webhook to auto-trigger).  
**Risks**: CraftBoop is a live direct competitor; Jobber/HCP may add this natively.  
**Key Source Links**:
- https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39
- https://www.craftboop.com
- https://www.indiehackers.com/post/3-days-live-built-for-the-tradespeople-nobody-builds-for-cvMhopGD1uRgpZ1AVTcD

**Signal Frequency**: 5+ mentions; CraftBoop live product = strongest single validation signal today

---

## Tier 2: Worth Exploring (Score 55–74)

### AI Estimating for Small Contractors — Score: 73/105
Voice/photo → estimate in 60 seconds for 1–3 person painting/flooring/handyman crews. Kreo ($35/mo), EZ-Estimates, Handoff AI, Buildxact all entering 2024-2026. Market early-to-growing. LTD strong. Speed to market fast (4–6 weeks with LLM + phone camera). Existing shortlisted: `ai-quoting-estimating-trades.md`. Main concern: space heating up with multiple funded entrants. Vertical-specific pricing databases are the moat.

### Pest Control & Lawn Care AI-Native Disruption — Score: 70/105
GorillaDesk/FieldRoutes/Briostack serve mid-market; no AI-native competitor. Combined $60B+ market. AI route optimization + renewal nudges via SMS + chemical inventory + EPA compliance at $89/mo vs GorillaDesk's $139+. Market timing: early. Speed: moderate (chemical compliance = 4+ extra weeks). Existing shortlisted: `pest-control.md`.

### Construction Payroll & Compliance for Specialty Subs — Score: 67/105
Trayd $10M Series A validates market. Davis-Bacon Act enforcement tightening. Specialty subs (electrical, plumbing, HVAC) doing union + non-union mixed jobs across states. Very small subs (5–25 workers) have no affordable tool under $200/mo for multi-state prevailing wage. LTD unfit (compliance = ongoing). Complex to build. Speed: 8–12 weeks. Existing shortlisted: `trade-payroll-compliance.md`.

### Open-Source FSM Managed Hosting — Score: 62/105
sparQ (AGPL, full-featured, replaces $200–400/mo FSM tools) + Crewtavo (AGPL, lawn/roofing) both launched 2026. Opportunity: managed cloud hosting at $29–49/mo. Revenue model is thin. First 100 customers from GitHub stars. Build feasibility: fast (host existing open source). LTD fit: $99 LTD for managed hosting. Main risk: open-source community expects free; paying is friction.

### Restaurant Inventory & Food Cost AI (Standalone) — Score: 65/105
WISK/MarketMan at $199+/mo vs $49/mo gap. 26% of restaurants use AI per NRA 2026. Square/Toast POS integrations exist. Clear weekly-report wedge. LTD fit: strong. Main risk: WISK/MarketMan are well-resourced; POS ecosystem can lock out independent tools. Already covered by restaurant-operations.md at higher scope.

---

## Tier 3: Weak / Pass (Score <55)

- **Dental Practice AI OS** — HIPAA compliance + ongoing claims updates = no LTD fit; Archy $50M Series C + multiple well-funded players; too complex for 4-person team
- **hivemunk / Niche Agricultural Inspection Apps** — Very small TAM; beekeeping ceiling ~$10K ARR; voice-inspection generalization idea is interesting but too niche for our model
- **Geographic Niche AI Receptionists (Czech/Polish/Romanian)** — Good idea for someone in those markets; not relevant to our English-language focus
- **Autonomous AI-Run Cleaning Company Business Model** — Infrastructure/operations play (not a tool); too early; not a SaaS product
- **GrassDx AI Lawn Diagnosis** — B2C lead-gen → B2B lead-selling model; LTD doesn't fit affiliate model; interesting but not our model
- **Documentorium / WhatsApp-First Trade Documents** — Feature, not a product; too narrow for sustainable revenue; better as a feature within a larger trade tool

---

## Top 3 Recommendations

1. **Field Service Job Profitability Analytics** — Score: 96/105 — "Stop guessing which jobs make you money" — connects to Jobber/ServiceTitan API, shows Friday-night Excel equivalent in a dashboard — fastest to market, clearest ROI, narrowest MVP scope. Key URL: https://www.reddit.com/r/FieldService/comments/1tggzn6/

2. **Post-Job Follow-Up & Review Automation** — Score: 97/105 — CraftBoop $29/mo with paying customers is the live market validation this category needed. SMS-first + Google Business Profile + FSM webhook = clear differentiation over CraftBoop. 2–3 week MVP. Perfect LTD product. Key URL: https://www.craftboop.com

3. **Contractor Change Order Capture** — Score: 88/105 — ALREADY IN BMAD PIPELINE (PRD created). Highest build feasibility (5/5) of any Tier 1 idea; MVP is 1–2 weeks. The "stop losing $500/job on verbal agreements" pitch is immediately understood by every contractor. Key URL: https://www.reddit.com/r/microsaas/comments/1q19ics/i_validated_a_boring_b2b_microsaas_in_48_hours/

---

## Meta Signal: Boring SaaS Validation Roundup (2026-12-11)

Today's raw data includes 5 concrete validated examples reconfirming the meta-pattern:

| Product | Revenue | Notes |
|---------|---------|-------|
| HVAC Scheduling Tool | $8K MRR | 89 customers at $89/mo, solo founder, 3 hrs/day |
| Invoice Follow-Up Automation | $18K MRR | Simple tool auto-sends invoice follow-ups |
| Accountant Invoice Sender | $11K MRR | 180 customers, avg 14-month LTV |
| Property Inspection Mobile App | $3.2K MRR | 100+ paying customers, 4 months, mostly annual |
| Google Review Reporting | $800 MRR | 4 initial customers → word of mouth |

The pattern holds: single-problem, boring-business SaaS tools at $19–89/mo consistently reach $3–18K MRR within months when the pain is real.
