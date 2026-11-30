# HN & Indie Hackers Scan — 2026-11-30

Boring-business SaaS scan of Hacker News and Indie Hackers. Focus: validated products/demand signals in unsexy verticals (trades, field service, local services, property management, industrial).

---

## Crewbird — FSM + CRM with Google LSA Integration Gap

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com/
- **Platform**: HN
- **Type**: Ask HN: What are you working on? (November 2026)
- **Engagement**: Multiple enthusiastic replies validating the gap
- **Revenue Data**: Early — built in weeks by laid-off dev
- **Boring Business Score**: 5
- **Target Industry**: Field service / home services (carpet cleaning, HVAC, plumbing, etc.)
- **Core Value Prop**: Field Service Management CRM with native Google Local Service Ads integration and proper ROAS tracking — existing FSM tools (Jobber, etc.) have poor/no Google LSA API integration, making ad spend invisible
- **Gap/Opportunity**: Dev was laid off, found his dad's carpet cleaning CRM was discontinued (old Windows desktop app). Existing SaaS CRMs don't connect to Google LSA API. One commenter noted the broader gap: "The space between a full blown ERP and a tracker on an Excel Spreadsheet is absolutely abysmal" — especially when adding fleet/field crew/procurement/AR/AP on top. Dad now approaching 3x ROAS.
- **Our Angle**: Build a FSM that natively integrates Google LSA + Google Ads API so home service businesses can see true ROAS. The main gap is not the CRM itself but the measurement/attribution layer. Could be a lightweight wrapper/addon to existing tools.
- **LTD Potential**: 4

---

## Prelay — Weather-Based Work Planning for Outdoor Contractors

- **Source**: https://news.ycombinator.com/item?id=50341158
- **Additional Links**: https://prelay.lwnn.news
- **Platform**: HN
- **Type**: Show HN (November 2026)
- **Engagement**: 2 points (early)
- **Revenue Data**: Just launched, pre-revenue
- **Boring Business Score**: 5
- **Target Industry**: Outdoor contractors — roofing, landscaping, HVAC install, paving
- **Core Value Prop**: Monitors contractor's full job schedule and determines site suitability for 62 activities across 12 trades using weather ensemble models + custom ground-wetness model. Sends weather-triggered notifications to reschedule early.
- **Gap/Opportunity**: Owners currently check phone weather apps per-site manually, often waking up at 4am. If crew is notified after 6am, the owner must still pay them even for cancelled jobs. No existing tool connects weather conditions to the specific job type requirements.
- **Our Angle**: The pain is real and the market (roofers, landscapers, paving, concrete) is massive. A simpler version — a "weather alert dispatcher" that just SMS-notifies crews when a job should be postponed — could be an LTD product. The insight about "62 activities across 12 trades" is a strong signal they've done the domain work.
- **LTD Potential**: 3

---

## BasinCheck — Safety Audit Software for Oil & Gas Contractors

- **Source**: https://www.indiehackers.com/post/i-built-a-simple-safety-audit-tool-for-oil-gas-contractors-then-realized-my-main-competitor-is-excel-KhuDWyAtE6bStqAHISRb
- **Additional Links**: https://www.indiehackers.com/product/basincheck
- **Platform**: Indie Hackers
- **Type**: Milestone post + product page with verified Stripe revenue
- **Engagement**: Active community discussion
- **Revenue Data**: $2,200+/mo verified on Stripe (Sep 2026). Two pilots at $399-$740/mo. Crossed $1.2K MRR with just 2 customers.
- **Boring Business Score**: 5
- **Target Industry**: Oil & gas contractors (Permian Basin), safety/EHS compliance
- **Core Value Prop**: Flat-rate unlimited-user safety audit SaaS for small-to-midsize oil & gas contractors. When OSHA shows up, one click exports a PDF instead of a "Code Red" searching coffee-stained binders. Pricing: flat-rate vs. per-seat (crew size fluctuates monthly, per-seat kills SMBs).
- **Gap/Opportunity**: Main competitor = Excel + paper binders + Word docs. Enterprise EHS tools (SafetyCulture, KPA, Cority) are built for dedicated safety departments with big budgets. No flat-rate simple tool for 20-50 person contractor crews.
- **Our Angle**: Model is working. The wedge: flat-rate pricing is a sharp differentiator in a market where crew headcount fluctuates. Could expand to adjacent industries: construction, roofing, electrical commissioning. Early stage, one founder — could be acqui-merged or competed against in adjacent verticals.
- **LTD Potential**: 4

---

## Zirco.ai — AI Front Desk Employee for Dental Practices

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Platform**: HN
- **Type**: Show HN (March 2026)
- **Engagement**: 3 comments, substantive technical discussion
- **Revenue Data**: Beta, 30+ discovery calls completed
- **Boring Business Score**: 5
- **Target Industry**: Dental practices
- **Core Value Prop**: AI that handles full front desk workflow: inbound voice calls (via Vapi), insurance benefit verification (via Availity + Playwright browser automation for 10+ carrier portals), direct appointment booking into Dentrix/Open Dental/Eaglesoft, SMS/email reminders. Front desk turnover is 40%/yr at $40-50K/employee.
- **Gap/Opportunity**: 2-3 hours/day manually verifying insurance benefits per practice. Insurance verification requires logging into 10+ different portals with different formats — nobody has automated this end-to-end. HIPAA compliance from day one is table stakes.
- **Our Angle**: Insurance verification automation is the actual moat here — not the voice AI (competitors do that). A standalone "insurance verification bot" that integrates with existing PMS (practice management software) could be a narrower, more sellable product than a full front desk AI. The Playwright + Availity combo is validated.
- **LTD Potential**: 2 (healthcare compliance makes LTD hard; recurring contracts better)

---

## AI Voice Receptionist for Tradespeople — KraftunAI (Czech market validation)

- **Source**: https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HfU7QyKGE
- **Platform**: Indie Hackers
- **Type**: Milestone post — first paying customers
- **Engagement**: Active discussion on acquisition tactics for offline trades
- **Revenue Data**: First paying customers (May 2026), early stage
- **Boring Business Score**: 5
- **Target Industry**: Tradespeople — plumbers, roofers, electricians (Czech market, but pattern is universal)
- **Core Value Prop**: AI voice receptionist that answers 24/7, books into Google Calendar, sends call summaries. Local phone number (+420) makes it feel natural. 1-2 week setup, no software for clients.
- **Gap/Opportunity**: Plumbers/roofers/electricians miss calls when working (can't answer phone on a roof). Missed call = customer calls competitor, rarely calls back. This pattern is universal across all markets, not just Czech.
- **Our Angle**: The Czech market validates demand in non-English markets but the pattern is US/UK/AU applicable. Key insight from discussion: "demo call first" sales strategy (let them call the number before they sign up) converts offline businesses. Also validates cold-calling as primary acquisition channel for trades.
- **LTD Potential**: 3

---

## Rainslice.ai / Dolfyn.ai — Autonomous Home Services AI

- **Source**: https://news.ycombinator.com/item?id=48769010 (Rainslice), https://news.ycombinator.com/item?id=48580402 (Dolfyn)
- **Platform**: HN
- **Type**: Show HN (2026)
- **Engagement**: 2-4 points each, limited comments
- **Revenue Data**: Rainslice running 3 cleaning companies in CA; Dolfyn early with contractor clients
- **Boring Business Score**: 5
- **Target Industry**: Home services — cleaning, trades (contractors)
- **Core Value Prop**: Rainslice: AI that runs the entire home services business 24/7 (calls, quotes, dispatch, ads, follow-up, support). Dolfyn: AI beyond just call answering — connects into the client's CRM/scheduling/dispatch system via API so "the right things happen, nobody has to touch it."
- **Gap/Opportunity**: Most AI call tools stop at answering the call. Dolfyn's insight: the value is in what happens *after* — triggering dispatch workflows, feeding lead trackers, integrating with existing systems. No integration orchestration layer for trades yet.
- **Our Angle**: Build an "AI ops layer" that integrates with the top 5 FSM tools (Jobber, ServiceTitan, HouseCall Pro) and handles the post-call workflow. The "stop at the call" gap is real and validated by multiple builders.
- **LTD Potential**: 3

---

## InstaBid Solo — Instant-Quote Wizard for Service Contractors

- **Source**: https://www.indiehackers.com/post/launched-instabid-solo-multi-tenant-saas-for-service-contractors-here-is-whats-in-it-DAo4lRgyKwrwVAOnqWHJ
- **Additional Links**: https://getinstabid.app
- **Platform**: Indie Hackers
- **Type**: Launch post (July 2026)
- **Engagement**: Active community feedback
- **Revenue Data**: 5-month solo build, just launched
- **Boring Business Score**: 4
- **Target Industry**: Service contractors — pressure washing, home services, landscaping
- **Core Value Prop**: Instant-quote wizard on contractor website — customer answers questions, gets transparent price estimate in 60 seconds, lands as qualified lead in contractor's inbox. Even partial abandons are captured. Analytics: funnel metrics, price sensitivity, what price ranges close best.
- **Gap/Opportunity**: Most contractor sites use generic "contact us" forms. Customer fills form, waits days, moves on. First-to-quote wins in home services. The partial capture on wizard abandonment is a real differentiator.
- **Our Angle**: The price sensitivity analytics angle ("what price ranges close best") is underused and very useful for contractors setting prices. Could be a standalone widget/addon that embeds on any contractor website, not requiring full platform switch.
- **LTD Potential**: 4

---

## Pest Control SaaS — Validated $2M ARR Niche

- **Source**: https://news.ycombinator.com/item?id=47509571
- **Platform**: HN
- **Type**: Discussion thread (448 points, 182 comments — high engagement)
- **Engagement**: 448 points on "I took a technician job to learn pest control"
- **Revenue Data**: Commenter: "There is definitely money in the pest control SaaS business, mine is running at $2M ARR for a few years now." Multiple others cite pest control as good software territory.
- **Boring Business Score**: 5
- **Target Industry**: Pest control operators
- **Core Value Prop**: The original poster went to work as a pest control tech specifically to understand the industry, then pivoted to acquiring an operator rather than building SaaS — because "incumbent VSaaS is decent, cheap, and ubiquitous." But a commenter independently confirms $2M ARR pest control SaaS exists.
- **Gap/Opportunity**: Key insight from discussion: "lots of antiquated operators not having newer technology for pest control, which makes this area lucrative for even $50K MRR." The moat isn't generic CRM features — it's compliance tracking (state-required treatment logs, chemical usage records), scheduling optimization for technician routing, and customer communication for recurring treatment programs.
- **Our Angle**: Compliance documentation + treatment record-keeping is the specific pain — pest control operators must keep detailed records of what chemicals they applied, where, and when for state licensing. Building a mobile-first treatment log that generates compliance reports is a narrow wedge into this market.
- **LTD Potential**: 4

---

## Documentorium — No-Bullshit Document Engine for Trades (0-5 employee shops)

- **Source**: https://news.ycombinator.com/item?id=47540841
- **Platform**: HN
- **Type**: Ask HN: Any Tradespeople Here? (March 2026)
- **Engagement**: 4 points, substantive feedback from actual tradesman
- **Revenue Data**: "Hundreds of paying users, almost all renewed their yearly" — in another country/market. Early stage in trades market.
- **Boring Business Score**: 4
- **Target Industry**: Independent tradespeople (electricians, plumbers, HVAC) with 0-5 employees
- **Core Value Prop**: Create estimates/quotes/contracts/PDFs quickly without complex software. Per-job, not per-seat/monthly. Fast output that looks professional.
- **Gap/Opportunity**: Tradesman feedback: "Larger shops will have these features in management software ecosystem. Smaller shops will do it by hand." But the builder correctly identified that 0-5 employee shops *want* a simple, cheap tool — not a full platform. Key insight: flat yearly pricing vs. monthly SaaS is better for this market.
- **Our Angle**: The "no bullshit, fast PDFs for tradespeople" angle is validated by paying users in another market. Combine with e-signature + payment collection to increase willingness to pay. Could be LTD-friendly.
- **LTD Potential**: 5

---

## HVAC Maintenance Plan SaaS — The Manual Workflow Moat (Breezy Case Study)

- **Source**: https://www.silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/
- **Platform**: External (via Exa search)
- **Type**: Founder retrospective — $0 to $250K ARR in 9 months
- **Engagement**: Published post, referenced widely
- **Revenue Data**: $250K ARR in 9 months, sole founding engineer. Ultimately 2,300+ maintenance plans on platform.
- **Boring Business Score**: 5
- **Target Industry**: HVAC service businesses
- **Core Value Prop**: The moat was modeling "Maintenance Plans" — a multi-axis state machine (payment state + scheduling + enrollment + renewal) that every HVAC shop ran on spreadsheets/stickies. Generic FSM tools had a checkbox for maintenance plans; Breezy built the full state machine.
- **Gap/Opportunity**: The "three times rebuilt until right" approach captured: prorations, grandfather pricing, renewal cliffs, per-customer custom rules. By month 9, 400 active plans managed. Insight applies broadly: every boring vertical has 1-2 "shameful manual workflows" nobody has bothered to spec correctly.
- **Our Angle**: This case study is the blueprint. For any new boring-vertical SaaS: find the equivalent of "Maintenance Plans" in that vertical — the multi-axis state machine everyone runs on spreadsheets. Build THAT, not the CRM wrapper.
- **LTD Potential**: 3 (HVAC market; but pattern applies to any vertical)

---

## ZenMaid — Maid Service Scheduling at $3M/yr (Market Validation)

- **Source**: https://www.indiehackers.com/post/tech/from-a-cleaning-side-hustle-to-a-3m-yr-saas-for-cleaning-services-suhsqkDZB1zIwRmXxrFm
- **Platform**: Indie Hackers
- **Type**: Founder interview (February 2025)
- **Engagement**: Interview feature
- **Revenue Data**: $3M/year ARR, bootstrapped, 11 years
- **Boring Business Score**: 5
- **Target Industry**: Residential maid/cleaning services
- **Core Value Prop**: Scheduling software for maid services. Started by an operator who ran a maid service, then built for others.
- **Gap/Opportunity**: Market is proven at $3M ARR for a solo/small team. Maid service owners are reachable via SEO (content about cleaning operations). Adjacent opportunity: add AI-powered route optimization, dynamic pricing, or customer retention tools to this established category.
- **Our Angle**: Market is validated and large. ZenMaid owns the scheduling layer. Opportunity in the layer *above* (demand generation, customer review collection, referral management) or *below* (payroll/labor cost tracking for cleaning teams, often 1099 contractors with complex scheduling).
- **LTD Potential**: 3

---

## Mizarah — Stage-Billing Software for UAE/Gulf Contractors

- **Source**: https://www.indiehackers.com/post/roast-my-saas-i-turned-13-years-of-hand-made-progress-bills-into-software-for-uae-contractors-NXy0BfRhpFBIXxatQd6H
- **Platform**: Indie Hackers
- **Type**: Roast/validation post (November 2026)
- **Engagement**: Active community discussion
- **Revenue Data**: 0 paying customers, 4 trial sign-ups at time of post
- **Boring Business Score**: 5
- **Target Industry**: UAE/Gulf fit-out and construction contractors (joinery, aluminium, MEP, gypsum)
- **Core Value Prop**: Handles progress billing — advance payments, retention, monthly % completion claims, VAT calculations (UAE VAT rules), English/Arabic dual-language invoices, one-click VAT return export. Prevents billing errors ("refuses to bill 101% of contract"). Built from 13 years doing this manually in spreadsheets.
- **Gap/Opportunity**: UAE construction is massive and underserved by Western SaaS. Progress billing (stage invoicing with retention) is genuinely complex and not handled well by generic invoice software. Arabic-language support + UAE VAT compliance is a real barrier to entry for Western tools.
- **Our Angle**: Regional compliance + Arabic language support is an underserved moat. Progress billing pattern exists everywhere (construction, fit-out, renovation globally). Could be expanded to other GCC markets or other stage-billing industries (custom fabrication, software development agencies).
- **LTD Potential**: 4

---

## Meta-Trends from This Scan

### 1. Google LSA Integration Gap
Multiple field service businesses are running Google Local Service Ads but existing FSM tools (Jobber, ServiceTitan) have poor/no native Google LSA API integration. Lead attribution from LSA to job completion is a blind spot. High demand signal from multiple threads.

### 2. AI Phone Answering → Post-Call Automation
Multiple builders (Dolfyn, Rainslice, KraftunAI) are building in this space. The differentiation is moving *past* call answering into actual workflow automation (booking, dispatch, CRM updates). Tools that stop at "we answer the call" are becoming commoditized.

### 3. Flat-Rate Pricing Beats Per-Seat in Trades
Validated repeatedly: trades businesses (HVAC, pest control, cleaning, oil & gas crews) have fluctuating headcount. Per-seat pricing is a dealbreaker. BasinCheck, ZenMaid, and others win specifically on flat-rate pricing.

### 4. Main Competitor = Excel / Discontinued Windows Desktop Apps
Every single field service and trades SaaS says this. The Crewbird founder found his dad's CRM was a discontinued Windows desktop app "one OS update away from no longer working." This is a persistent replacement opportunity cycle.

### 5. Regional Compliance as Moat
UAE/VAT rules (Mizarah), Czech market (KraftunAI), state licensing for pest control — regional compliance requirements create natural moats that generalist tools won't address. Underexplored strategy for indie hackers.
