# HN & Indie Hackers Scan — 2026-12-03

**Agent**: HN & Indie Hackers Scanner
**Focus**: Boring business SaaS — trades, local services, field service, property management
**Sources**: Hacker News (Show HN, Ask HN), Indie Hackers (revenue posts, milestones, launches)

---

## Crewbird — Field Service CRM with Google Local Service Ads Integration

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com/
- **Platform**: HN
- **Type**: Ask HN (What are you working on? November 2026)
- **Engagement**: Active discussion, multiple people validating the gap
- **Revenue Data**: Early — dad's carpet cleaning company "quickly approaching 3x ROAS"
- **Boring Business Score**: 5
- **Target Industry**: Field service / home services (carpet cleaning, any service-based)
- **Core Value Prop**: FSM + CRM for service businesses with native Google LSA integration and proper ROAS tracking — something existing SaaS CRMs don't have
- **Gap/Opportunity**: Builder was laid off, found dad's Windows desktop CRM discontinued (one OS update from death), and discovered Google LSA dashboard is weak + existing SaaS CRMs lack Google Ads API integrations. Comments lit up: "the space between a full blown ERP and a tracker on an Excel Spreadsheet is absolutely abysmal." Multiple HNers said they're building similar tools because everything existing "sucks, bad." One commenter said existing solutions like Odoo feel like "cookie cutter CRUD implementation rather than something designed by people who understand the problems really well."
- **Our Angle**: Google LSA is becoming the dominant lead source for home service businesses, yet zero FSM tools have first-class LSA analytics + ROAS tracking. Build FSM + CRM with native Google Ads / LSA integration as the wedge. Price-sensitive market: target the "1-10 crew" tier at $49-99/mo.
- **LTD Potential**: 3 — services businesses prefer MRR, but LTD tier could work for solo operators

---

## Prelay — Weather-Based Work Planning for Outdoor Contractors

- **Source**: https://news.ycombinator.com/item?id=50341158
- **Additional Links**: https://prelay.lwnn.news
- **Platform**: HN
- **Type**: Show HN (November 2026)
- **Engagement**: 2 points, 0 comments (very early)
- **Revenue Data**: None disclosed — beta/launch stage
- **Boring Business Score**: 4
- **Target Industry**: Landscaping, roofing, construction — outdoor contractors
- **Core Value Prop**: Monitors contractor job schedules against hyper-local weather + ground conditions (62 activities across 12 trades). Sends proactive reschedule alerts before the 6am dispatch cutoff. Owners currently wake at 4am and manually check weather apps for each job site.
- **Gap/Opportunity**: Weather disruptions are a massive hidden cost for outdoor trades — crews must be paid even if they can't work once dispatched. No existing FSM tool has weather-aware scheduling built in. Generic weather apps give no job-site-specific trade guidance (roofing needs different thresholds than landscaping).
- **Our Angle**: Integrate weather intelligence directly into existing FSM workflows as an add-on or standalone tool. Focus on landscaping and roofing first (highest weather sensitivity, largest market). Key insight from founder: "raw data vs. actionable recommendation" — the product that wins will make the decision for the owner, not just show probabilities.
- **LTD Potential**: 3 — data subscription model, but LTD for smaller tier could work

---

## Clawbolt — AI Assistant for Contractors Living in Messaging Apps

- **Source**: https://news.ycombinator.com/item?id=47545485
- **Additional Links**: https://github.com/mozilla-ai/clawbolt, https://blog.mozilla.ai/the-hardest-part-of-running-a-small-business-in-the-trades/
- **Platform**: HN
- **Type**: Show HN (Apr 2026, Mozilla.ai)
- **Engagement**: 7 points, 6 comments
- **Revenue Data**: Open source / early stage — Mozilla.ai backed
- **Boring Business Score**: 4
- **Target Industry**: General contracting, trades (plumbing, HVAC, electrical)
- **Core Value Prop**: AI assistant that lives in messaging apps contractors already use (WhatsApp, iMessage), connects to QuickBooks + Google Calendar, proactively follows up on unpaid invoices, flags material cost changes, handles scheduling — without requiring a new app.
- **Gap/Opportunity**: Most productivity AI tools are built for desk workers. Tradespeople spend evenings on admin because they're in the field all day. The insight: they won't adopt a new SaaS platform, but they already use WhatsApp. Meeting them where they are. HN commenter building something similar in UK: "I have to manage tax, invoices, reconciliation, payroll, accountant emails" — same pain everywhere.
- **Our Angle**: Build a WhatsApp/SMS-first AI assistant for trades that surfaces the top 3 things needing attention at end of day: unpaid invoices, follow-up quotes, overdue jobs. Zero new app to learn. Charge $49-79/mo per business. Privacy/security concerns raised in comments — could be a differentiator for a more locked-down version.
- **LTD Potential**: 4 — clear one-time tool purchase angle, good fit for AppSumo audience

---

## Autonomous Home Services Businesses — AI Running Entire Cleaning/Home Service Companies

- **Source**: https://news.ycombinator.com/item?id=48769010
- **Additional Links**: https://rainslice.ai
- **Platform**: HN
- **Type**: Show HN (5 months ago, ~Jul 2026)
- **Engagement**: 4 points, 2 comments
- **Revenue Data**: Running 3 live cleaning companies in California — DFY model
- **Boring Business Score**: 5
- **Target Industry**: Home services (cleaning, home repair, any appointment-based service)
- **Core Value Prop**: AI that runs the entire home services business 24/7: handles inbound calls/SMS, creates quotes, dispatches workers, runs ads, follows up with leads, handles customer support. Full autonomy model.
- **Gap/Opportunity**: Validated end-to-end AI ops for cleaning companies already. The gap is a productized version — most tools stop at "answering the call" (Dolfyn.ai commenter made same observation). The full workflow from call → quote → dispatch → follow-up → review request is still stitched together manually in most tools.
- **Our Angle**: Build the "full ops" platform for cleaning companies specifically (most homogeneous, easiest to automate) — not just AI receptionist but the whole pipeline. ZenMaid does $3M/yr at scheduling alone; the AI-automation layer on top is wide open. White-label for cleaning franchise operators.
- **LTD Potential**: 2 — operational/AI platform needs MRR, but could sell a "starter" LTD tier

---

## Zirco.ai — AI Employee for Dental Front Desk Operations

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Additional Links**: https://zircoai.vercel.app/
- **Platform**: HN
- **Type**: Show HN (Mar 2026)
- **Engagement**: 1 point, 3 comments (early beta, 30+ dental practices interviewed)
- **Revenue Data**: Beta stage — 30+ discovery calls done
- **Boring Business Score**: 5
- **Target Industry**: Dental practices
- **Core Value Prop**: AI handles full dental front desk workflow: answers inbound calls (Vapi), verifies insurance automatically (Playwright + Availity), books appointments into Dentrix/Open Dental/Eaglesoft, sends reminders. Replaces $40-50K/yr front desk staff with 40% annual turnover.
- **Gap/Opportunity**: Insurance verification alone takes 2-3 hrs/day manually across 10+ carrier portals. Voice AI + browser automation + deep EHR integration (not generic scheduling) = very high technical moat. Competitor pain is real: nobody has solved the full workflow. HIPAA compliance from day 1 is a forcing function that keeps out casual competitors.
- **Our Angle**: The technical depth here (Playwright scraping insurance portals, multi-EHR support) is exactly the "manual workflow nobody has bothered to model correctly" moat from the Breezy playbook. If dental is too regulated, the same pattern applies to optometry, chiro, or physical therapy — all have the same insurance verification hell.
- **LTD Potential**: 2 — high ACV ($500-2K/mo per practice), not LTD-friendly, but could sell implementation package as one-time

---

## CraftBoop — Automated Follow-Ups for Service Businesses (Just Launched)

- **Source**: https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39
- **Additional Links**: https://www.craftboop.com
- **Platform**: Indie Hackers
- **Type**: Launch post (Apr 2026)
- **Engagement**: Active IH post with community feedback
- **Revenue Data**: Few users, $29/mo with 14-day free trial — early days
- **Boring Business Score**: 4
- **Target Industry**: Service businesses (plumbers, HVAC, cleaners, painters, landscapers)
- **Core Value Prop**: After each job, sends automated 5-email sequence: thank you → review request → check-in → rebooking reminder → referral request. Add customer once, automation handles the rest.
- **Gap/Opportunity**: Service businesses do great work but are terrible at follow-up — missing Google reviews, rebooking revenue, and referrals. This is pure LTV recovery with zero tech complexity for the customer. $29/mo is extremely accessible for a solo operator.
- **Our Angle**: The email sequence is a good start but SMS/WhatsApp is where service customers actually engage. Combine the follow-up sequence with a review-gating feature (ask for internal feedback first, then route happy customers to Google) and an automated rebooking link. Bundle with the AI receptionist/missed-call tools for a complete post-job automation suite.
- **LTD Potential**: 5 — perfect LTD product, one-time tool, clear ROI from first review captured, AppSumo audience is exactly this type of user

---

## Yapper — AI Phone Receptionist Specifically for Trades (Plumbing, HVAC, Electrical)

- **Source**: https://trustmrr.com/startup/yapper
- **Additional Links**: https://tryyapper.com
- **Platform**: Indie Hackers / TrustMRR
- **Type**: Revenue milestone / product page
- **Engagement**: $510 MRR, $27K total revenue, founded Apr 2026
- **Revenue Data**: $510 MRR (early), $99/mo starter → $349/mo pro, 7-day trial for $2
- **Boring Business Score**: 5
- **Target Industry**: Solo and small-crew trades: plumbing, HVAC, electrical, contracting, roofing, landscaping, locksmiths, pest control
- **Core Value Prop**: 24/7 AI phone receptionist — answers every call, sounds human, books appointments, captures lead info, transfers emergencies to cell. Email summary after every call with caller name, number, and need.
- **Gap/Opportunity**: The AI receptionist space is getting crowded (Cira, Dolfyn, KraftunAI, one-click-buddy, Yapper) but all are sub-$1K MRR early-stage. No clear winner yet. The Yapper founder's public "gas leak scenario" debugging is good operator transparency — the gap is in trades-specific safety scripting and emergency routing that generic AI tools miss.
- **Our Angle**: This is a validated market with many early entrants and no dominant winner. Rather than another generic AI receptionist, the opportunity is deeper trade-specific integration: routing a plumbing emergency directly to the nearest on-call tech's cell vs. booking a non-urgent appointment. Or building directly into Housecall Pro / Jobber as an add-on.
- **LTD Potential**: 3 — operational tool with ongoing AI costs, but small LTD possible

---

## InstaBid Solo — Instant Quote Wizard for Service Contractors (Multi-Tenant)

- **Source**: https://www.indiehackers.com/post/launched-instabid-solo-multi-tenant-saas-for-service-contractors-here-is-whats-in-it-DAo4lRgyKwrwVAOnqWHJ
- **Additional Links**: https://getinstabid.app
- **Platform**: Indie Hackers
- **Type**: Launch post (Jul 2026)
- **Engagement**: Solo dev, 5 months of nights/weekends, just launched
- **Revenue Data**: Not disclosed — just launched
- **Boring Business Score**: 4
- **Target Industry**: Service contractors (pressure washing, home services, cleaning)
- **Core Value Prop**: Embeds an instant quote wizard on contractor websites. Customer answers questions → gets transparent price in <60 seconds → becomes a qualified lead. Even partial completions get captured. Analytics show funnel drop-off and price sensitivity.
- **Gap/Opportunity**: Most contractor websites use generic contact forms — customer submits, waits days for quote, calls competitor who responded faster. First-mover advantage goes to whoever quotes fastest. The partial-lead capture (even bail-outs) is clever — it captures intent signals even when conversion fails.
- **Our Angle**: This is the "quote-fast" wedge. Pair instant quoting with AI-generated scope customization per trade (roofing measurements from address → automatic quote) and integrate with Google LSA lead flow. Sell as a white-label tool to agencies managing multiple contractor websites.
- **LTD Potential**: 4 — clear one-time tool for a website widget, good LTD framing

---

## WorkPhotos — Mobile Job Recording App for Physical Trades

- **Source**: https://news.ycombinator.com/item?id=37144027
- **Additional Links**: https://www.workphotos.com/
- **Platform**: HN
- **Type**: Show HN (Aug 2023) — still live and operating
- **Engagement**: 33 points, 11 comments — highest engagement on this scan
- **Revenue Data**: Not disclosed — ongoing product, available across 6 countries
- **Boring Business Score**: 4
- **Target Industry**: Physical trades (engineering, workshops, construction, field service)
- **Core Value Prop**: Mobile-first job recording — take and share photos at work without cluttering personal photo gallery. Jobs organized like a messaging app, unlimited photo storage, shareable read-only links for clients (no account needed). Annotate photos with drawings.
- **Gap/Opportunity**: HN comment: "This is good — it's like Loom but for physical work environments like workshops!" Strong validation. Tradespeople document work for insurance, client proof, warranty claims, training new hires — all currently done via personal phone galleries and texting. The documentation need is real and underserved.
- **Our Angle**: WorkPhotos proved the demand. The gap: integrate job photos with the FSM workflow (attach photos to specific work orders, auto-send to clients on job completion). Build this as a module within a FSM platform or as a Zapier-connectable add-on that pushes photos to Housecall Pro / Jobber jobs.
- **LTD Potential**: 4 — clear one-time tool, storage-based model works well for LTD

---

## HVAC Maintenance Plans Software — The "Manual Workflow" Moat (Breezy Case Study)

- **Source**: https://www.silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/
- **Additional Links**: N/A (Breezy acquired/case study)
- **Platform**: Indie Hackers / SaaS case study
- **Type**: Revenue milestone case study
- **Engagement**: Widely shared / cited in vertical SaaS circles
- **Revenue Data**: $0 → $250K ARR in 9 months (sole founding engineer)
- **Boring Business Score**: 5
- **Target Industry**: HVAC service businesses
- **Core Value Prop**: The key insight: "The moat is the manual workflow nobody else has bothered to model correctly." For HVAC: Maintenance Plans (recurring billing + scheduling + enrollment + renewal) is a multi-axis state machine that every HVAC shop runs on spreadsheets and sticky notes. Building it correctly (3 rewrites to get right) created a moat competitors can't copy quickly.
- **Gap/Opportunity**: 2,300+ active maintenance plans by month 9. Customers switched specifically because Breezy modeled this workflow better than anyone else. The same pattern exists in every vertical: plumbing has service agreements, pest control has quarterly treatment schedules, HVAC has seasonal tune-ups. The "hard-to-spec" workflow is different per vertical but the opportunity is identical.
- **Our Angle**: Apply the Breezy playbook to a different vertical with the same maintenance-plan pain. Pest control's renewal/recurring treatment tracking is currently on GorillaDesk/FieldRoutes at $49-99/mo — there may be a gap at the sub-$49 tier for 1-3 route operations. The lesson: don't build another generic CRM, model the specific painful manual workflow.
- **LTD Potential**: 3 — operational platform, complex to LTD, but starter tier could work

---

## ZenMaid — Scheduling SaaS for Maid Services ($3M/yr Bootstrapped)

- **Source**: https://www.indiehackers.com/post/tech/from-a-cleaning-side-hustle-to-a-3m-yr-saas-for-cleaning-services-suhsqkDZB1zIwRmXxrFm
- **Additional Links**: https://zenmaid.com
- **Platform**: Indie Hackers
- **Type**: Revenue milestone profile (Feb 2025)
- **Engagement**: IH profile feature
- **Revenue Data**: $3M/yr ARR, bootstrapped, started 2013, still growing
- **Boring Business Score**: 5
- **Target Industry**: Maid / cleaning services
- **Core Value Prop**: Scheduling software specifically designed for maid services — not generic field service tools. 11 years of domain depth.
- **Gap/Opportunity**: Market validation: $3M/yr bootstrapped for cleaning scheduling alone. The gap is everything ZenMaid doesn't do: AI receptionist, automated marketing, payroll, background check integrations, cleaning-specific inventory/supply tracking, cleaner app with photo documentation. Cleaning is a large, fragmented market with very low software adoption among independent operators.
- **Our Angle**: Build the "ZenMaid Plus" — scheduling + AI receptionist + automated review requests + cleaner mobile app with job photos + supply/inventory tracking. Target the 1-5 cleaners independent operator who can't afford ZenMaid's current pricing. Enter at a lower price point with a simple mobile-first tool.
- **LTD Potential**: 4 — operational tools work well for LTD in this market

---

## Home Memory — MCP-Based Local Database for House Infrastructure

- **Source**: https://news.ycombinator.com/item?id=47793061
- **Additional Links**: https://home-memory.com
- **Platform**: HN
- **Type**: Show HN (Apr 2026)
- **Engagement**: 56 points, 13 comments — highest points of any tool on this scan
- **Revenue Data**: Free/open source, early commercial stage
- **Boring Business Score**: 3
- **Target Industry**: Homeowners / property managers / contractors
- **Core Value Prop**: MCP server for a structured home database (outlets, circuits, pipe runs, appliances, vehicles). AI can read/write home data directly. Tracks physical connections: cables, pipes, ducts. Claude integration to query and add home data via chat.
- **Gap/Opportunity**: 56 HN points is a strong signal. Property managers with multiple units desperately need this — knowing what each unit's infrastructure contains is currently paper-based or tribal knowledge. For landlords with 5-20 units, this is a real operational tool. The MCP angle means it integrates into AI workflows.
- **Our Angle**: Pivot this from homeowner hobby to property manager SaaS: "Infrastructure Memory for Landlords." Track every unit's appliances (warranty dates, maintenance history), utility systems, and service records. When a tenant reports a problem, the property manager instantly knows the unit's plumbing config, appliance ages, and last service dates. Charge $15/unit/mo for 10+ unit landlords.
- **LTD Potential**: 3 — data tool, storage-based model, could work as LTD for small landlords

---

## Documentorium — Quote/Estimate/Contract PDF Engine for Tradespeople

- **Source**: https://news.ycombinator.com/item?id=47540841
- **Additional Links**: https://documentorium.com
- **Platform**: HN
- **Type**: Ask HN (Tradespeople feedback request, Mar 2026)
- **Engagement**: 4 points, 2 comments — but founder reported "hundreds of paying users, almost all renewed yearly" in another market
- **Revenue Data**: Hundreds of paying users (another country market), almost all renewed yearly
- **Boring Business Score**: 4
- **Target Industry**: Tradespeople (plumbers, electricians, any service provider)
- **Core Value Prop**: Clean PDF quote/estimate/contract generation. Faster than paper, simpler than Word. Free without account, extra features with account (prefill data, history). "No bullshit tools for 0-5 employee businesses."
- **Gap/Opportunity**: HN tradesperson commenter pushed back ("smaller shops do this by hand, larger shops have it in their ERP"), but founder's data shows otherwise: hundreds paying in another market, near-100% renewal. The 0-5 employee independent tradesperson is chronically underserved. They need fast, cheap, mobile-friendly document generation without learning a full FSM platform.
- **Our Angle**: The key insight from the founder: "once you're in, only show what you actually use." The winning product here is hyper-simple, mobile-first, with prefilled estimates by trade type. Integrate with a "send via WhatsApp" button — that's how small trades communicate with clients. Price at $9-19/mo or $99 LTD.
- **LTD Potential**: 5 — perfect LTD product, low ongoing cost, clear one-time utility

---

## FreshLeads.pro — Google Maps Lead Scraping for Local Businesses (Dentists, Plumbers, HVAC)

- **Source**: https://www.indiehackers.com/post/i-found-a-gap-apollo-and-zoominfo-completely-ignore-and-built-a-saas-around-it-bKPCMuinaao69AHm5kVK
- **Additional Links**: https://freshleads.pro
- **Platform**: Indie Hackers
- **Type**: Launch post (Feb 2026)
- **Engagement**: Active IH post
- **Revenue Data**: $100 MRR (1 paying customer), 50K+ leads generated, 2.4% bounce rate vs. 15-18% on Apollo
- **Boring Business Score**: 4
- **Target Industry**: Lead generation agencies targeting local businesses (dentists, plumbers, HVAC, restaurants)
- **Core Value Prop**: Searches Google Maps → scrapes actual websites for real email addresses → verifies via MX records. 200+ leads per search vs. ~12 on Apollo for local niches. No "confidence scores" — real emails from real websites.
- **Gap/Opportunity**: Apollo/ZoomInfo are built for enterprise B2B, not local businesses. 33M small businesses in the US, most not in any B2B database but all have Google Maps listings and websites. Cold email agencies, local marketers, and solo founders targeting plumbers/dentists have no good data source.
- **Our Angle**: This is the "find boring business customers" infrastructure layer. The wedge for us: use this approach to build an outbound engine for selling our own boring-business SaaS — not build another lead gen tool. But if building in this space, the gap is adding trade-specific enrichment (license numbers, years in business from state databases, review counts).
- **LTD Potential**: 4 — lead generation tool, good AppSumo fit, credit-based model

---

## AI Voice SaaS Agency for Trades — $300-800 MRR Per Client Playbook

- **Source**: https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfHOFFtY3gE
- **Additional Links**: https://callin.io (white-label platform used)
- **Platform**: Indie Hackers
- **Type**: Strategy post (Jan 2026)
- **Engagement**: Active IH post with detailed playbook
- **Revenue Data**: $1-2K setup + $300-800/mo per client, 80% margins
- **Boring Business Score**: 4
- **Target Industry**: Dental practices, plumbing/HVAC contractors, hair salons, small law firms, medical clinics, home service providers
- **Core Value Prop**: Done-for-you AI receptionist + automated appointment booking as a service. Clear ROI: missed calls = lost revenue. Decision maker is business owner. 2-4 week implementation. Stack: Callin.io + n8n + Cal.com.
- **Gap/Opportunity**: The IH post is essentially a GTM playbook that's being replicated by many founders. The market validation is strong — but the crowding is increasing. The gap is building the productized platform version of this service model, with self-serve onboarding, so it doesn't require white-glove for every client.
- **Our Angle**: Build the platform that agencies like this run on — a no-code AI receptionist builder specifically for trades, with pre-built scripts for plumbing emergencies, HVAC service calls, roofing storm inquiries, etc. White-label for the agencies building this business. Charge $99/mo per agency + $29/mo per client they onboard.
- **LTD Potential**: 2 — operational platform, ongoing AI costs, MRR model more natural

---

## HandyPay — Deposits and Payments for Service Businesses ($1K MRR in 60 Days)

- **Source**: https://www.indiehackers.com/post/the-boring-way-we-reached-1k-mrr-in-less-than-60-days-61739ba3d9
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Milestone post (Jan 2026)
- **Engagement**: Active IH post with community discussion
- **Revenue Data**: $1K MRR in <60 days through direct sales (no ads, no funnels)
- **Boring Business Score**: 5
- **Target Industry**: Spas, salons, service businesses (deposit management, no-show reduction)
- **Core Value Prop**: Simple way to get paid deposits and reduce no-shows. Set up customers on the spot via WhatsApp and referrals. "One clear use case: get paid fast and reduce no-shows."
- **Gap/Opportunity**: The key insight: "features mattered less than trust, clarity beat complexity, being close to customers beat optimization." Direct sales to service businesses (in-person, WhatsApp, referrals) outperformed digital marketing. Deposit management + no-show reduction is a universal pain for appointment-based businesses.
- **Our Angle**: The vertical matters: spas/salons is crowded (Square, Fresha). The same no-show/deposit problem exists for HVAC service calls, pest control treatments, cleaning services — all appointment-based, all suffering from no-shows. Build deposit-collection specifically for home service businesses with trade-specific workflows (HVAC diagnostic fee, cleaning service deposit).
- **LTD Potential**: 4 — payment tool, could sell a "no-show protection" LTD for independent operators

---

## Plummerly — Plumbing-Specific Business Management Software (Solo Builder)

- **Source**: https://www.indiehackers.com/post/i-m-building-plummerly-plumbing-service-business-management-software-Yk7gp1SLquc1d8NPx1Ff
- **Additional Links**: N/A (early stage)
- **Platform**: Indie Hackers
- **Type**: Early feedback request (Jan 2026)
- **Engagement**: Solo developer, pre-revenue
- **Revenue Data**: None — actively seeking validation
- **Boring Business Score**: 5
- **Target Industry**: Plumbing service businesses
- **Core Value Prop**: Job scheduling, customer management, billing in a single platform designed specifically for plumbing service businesses (not generic FSM).
- **Gap/Opportunity**: Many plumbing companies still on spreadsheets/paper. The specific-trade focus (vs. generic field service) is the right instinct — but this founder is pre-revenue. There's a real gap for trade-specific tooling at the $29-79/mo level, below Jobber's $99+ tier.
- **Our Angle**: Watch this space — if Plummerly gains traction, it validates the hyper-vertical approach. The pattern worth following: plumbing → HVAC → electrical as separate trade-specific products vs. one generic platform.
- **LTD Potential**: 4 — trade-specific tool, AppSumo audience would understand this

---

## KEY TRENDS & PATTERNS FROM TODAY'S SCAN

### 1. AI Receptionist for Trades — Crowded but No Winner Yet
Multiple products (Yapper, Cira, KraftunAI, Dolfyn, one-click-buddy, rainslice.ai) are all pre-$1K MRR. The demand is validated (over 80% of called trade businesses don't answer). The winning product will be the one with the deepest trade-specific scripts, emergency routing, and FSM integration — not just "AI that answers calls."

### 2. The ERP/Spreadsheet Gap is a Recurring Complaint
Every HN thread about trade business software surfaces the same complaint: "the space between a full blown ERP and a tracker on an Excel Spreadsheet is absolutely abysmal." This gap is specifically for businesses with 2-15 employees. All existing tools are either overpriced/complex (Jobber, ServiceTitan) or too simple (spreadsheets).

### 3. Google Local Service Ads Integration = Clear Product Gap
Crewbird is the first tool to surface this explicitly. LSA is becoming the dominant lead source for home service businesses, but no FSM tool has proper LSA analytics + attribution built in. This is a wedge into the FSM market.

### 4. Manual Workflow Modeling = The Actual Moat (Breezy Lesson)
The Breezy case study ($0 → $250K ARR in 9 months) confirms: the moat in vertical SaaS is modeling the specific painful manual workflow nobody else has bothered to get right. For HVAC it's maintenance plans. For pest control it's quarterly treatment schedules. For cleaning it's supply/cleaner tracking. Find the workflow, model it correctly, win the market.

### 5. Post-Job Automation (Reviews, Rebooking, Referrals) is Underserved
CraftBoop is a pure play on this. Service businesses are terrible at follow-up despite it being the highest-ROI activity. Tools that automate review requests, rebooking sequences, and referral asks are still rare and early. This bundles well with AI receptionist.

### 6. Document Generation for 0-5 Employee Trades — Strong Retention Signal
Documentorium's "hundreds of paying users, near 100% renewal" in another market is a strong signal. Tradespeople need fast, mobile-friendly quote/estimate generation — not complex FSM. Very simple products with clear value and no learning curve win here.
