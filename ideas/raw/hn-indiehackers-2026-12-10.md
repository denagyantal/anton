# HN & Indie Hackers Research — 2026-12-10

**Focus:** Boring business SaaS — trades, local services, logistics, healthcare, property management. Prioritizing validated products with real revenue in markets VCs ignore.

---

## Crewbird — Field Service CRM with Google LSA Integration

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com/
- **Platform**: HN
- **Type**: Ask HN: What are you working on? (November 2026)
- **Engagement**: Strong discussion thread, multiple "I'm building something similar" replies
- **Revenue Data**: Dad's carpet cleaning company at ~3x ROAS; builder still job-hunting, early stage
- **Boring Business Score**: 5
- **Target Industry**: Residential field service (carpet cleaning, home services)
- **Core Value Prop**: FSM+CRM with native Google Local Service Ads integration — tracks exact ROAS per ad spend in a way existing CRMs don't
- **Gap/Opportunity**: Existing SaaS CRMs have no Google LSA API integration. ServiceTitan/Jobber don't expose the data homeowners and cleaners care about (which ad channel drove this job?). Legacy Windows desktop CRM being used by dad was discontinued — huge installed base of old desktop software users
- **Our Angle**: Build a simple FSM + CRM specifically for 1–5 person home service businesses that tracks marketing attribution (Google LSA, GMB, word of mouth) end-to-end. Price: flat monthly not per-seat. Companion reply in thread: "90% of companies only need something simple"
- **LTD Potential**: 4 — high appeal to cost-conscious small service businesses

---

## WorkWing — Per-Job Priced Field Service Software

- **Source**: https://news.ycombinator.com/item?id=50807654
- **Additional Links**: https://www.workwing.io
- **Platform**: HN
- **Type**: Show HN (very recent)
- **Engagement**: Just posted; 1 point
- **Revenue Data**: Not disclosed; built over 2 years evenings/weekends
- **Boring Business Score**: 5
- **Target Industry**: Field service / trades (ISPs, general service)
- **Core Value Prop**: Does one thing well (scheduling/dispatch) and talks to existing CRM/accounting via webhooks+API. Per-job pricing not per-user. Full offline mobile app. Custom terminology per business.
- **Gap/Opportunity**: Existing field service tools break the bank at scale (per-seat pricing kills profitability). WorkWing's per-job pricing is a genuine differentiator — but they haven't solved the marketing/customer acquisition gap. Builder validated 10 years working at an ISP.
- **Our Angle**: Per-job pricing FSM with better onboarding and marketing (WorkWing's weakness is no growth engine). Target ISPs, maintenance teams, telecoms — verticals underserved by Jobber/ServiceTitan
- **LTD Potential**: 3 — per-job makes LTD math tricky; could work as one-time setup fee

---

## Crewtavo — Open-Source Self-Hosted Jobber Alternative

- **Source**: https://news.ycombinator.com/item?id=50825833
- **Additional Links**: https://crewtavo.com
- **Platform**: HN
- **Type**: Show HN (very recent)
- **Engagement**: 2 points, just posted
- **Revenue Data**: Lawn care owner built for own use; no MRR disclosed
- **Boring Business Score**: 5
- **Target Industry**: Lawn care, roofing, paving, general trades
- **Core Value Prop**: AGPL-3.0 self-hosted alternative to Jobber; has quoting flow specific to roofing+paving, built-in AI assistant, automations, one-click deploy
- **Gap/Opportunity**: Jobber removed per-seat pricing → price creep drove this founder to build own tool. Market signal: tradespeople are actively fleeing SaaS pricing. The open-source angle means zero direct revenue — but a managed/hosted version could be a strong LTD play
- **Our Angle**: Build a managed/hosted "Crewtavo Cloud" — same open-source core, hosted for $X/month or one-time LTD. Target the many lawn care / roofing businesses priced out of Jobber. GitHub shows the demand.
- **LTD Potential**: 5 — this exact use case (hosted version of open-source FSM) is a proven AppSumo category

---

## Conduit AI — AI Voice Agent for Missed Service Business Calls

- **Source**: https://news.ycombinator.com/item?id=47138087
- **Additional Links**: https://conduitai.io
- **Platform**: HN
- **Type**: Show HN (February 2026)
- **Engagement**: 1 point, 1 comment
- **Revenue Data**: 14-day free trial; pricing not disclosed
- **Boring Business Score**: 4
- **Target Industry**: HVAC, plumbing, salons, dental offices, service businesses generally
- **Core Value Prop**: AI answers missed calls 24/7, captures caller info, sends to owner instantly. "80% of callers won't leave a voicemail — they just call your competitor."
- **Gap/Opportunity**: Multiple products building this (Conduit, Dolfyn, rainslice) = strong market validation. The differentiation gap is what happens after the call is answered. Most tools stop at capturing the lead; none fully close the loop into scheduling/dispatch.
- **Our Angle**: Voice AI + automatic job booking (not just lead capture). Connect to Jobber/ServiceTitan/Google Calendar for immediate job scheduling. HVAC + plumbing focus first (highest AOV per call, most missed-call pain)
- **LTD Potential**: 4

---

## Dolfyn.ai — AI Agent for Contractors (Beyond Call Answering)

- **Source**: https://news.ycombinator.com/item?id=48580402
- **Additional Links**: https://dolfyn.ai
- **Platform**: HN
- **Type**: Show HN comment thread
- **Engagement**: 1 point, 1 comment
- **Revenue Data**: Not disclosed; "looking for more beta users"
- **Boring Business Score**: 5
- **Target Industry**: Trades (contractors, general services)
- **Core Value Prop**: Voice AI that answers calls AND connects into CRM/scheduling/dispatch/lead tracker via API — the whole workflow, not just the first touch. One client feeds directly into lead tracker via API; another triggers dispatch workflow automatically.
- **Gap/Opportunity**: Most "AI for trades" products stop at "we answer the call." Dolfyn explicitly positions on what happens after. This is the right insight but they're early with limited distribution.
- **Our Angle**: Build the integration layer between AI voice capture and existing trade software (Jobber, ServiceTitan, HouseCall Pro). Position as "the AI that works inside your existing tools" not a replacement.
- **LTD Potential**: 4

---

## Zirco.ai — AI Employee for Dental Front Desk

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Additional Links**: https://zircoai.vercel.app/
- **Platform**: HN
- **Type**: Show HN (March 2026)
- **Engagement**: 1 point, 3 comments
- **Revenue Data**: Beta; spoken to 30+ dental practices during discovery
- **Boring Business Score**: 5
- **Target Industry**: Dental practices
- **Core Value Prop**: Fully autonomous dental front desk — AI verifies insurance benefits (2–3 hrs/day of manual work), answers inbound calls, books appointments in Dentrix/Open Dental/Eaglesoft, sends reminders. Replaces $40–50K/yr employee with 40% annual turnover.
- **Gap/Opportunity**: Insurance verification is uniquely painful — requires logging into 10+ carrier portals with different data formats. No other product fully solves this. Stack: Playwright for portals without APIs, Availity for the rest. HIPAA from day one. 
- **Our Angle**: Narrower entry point: **just insurance verification automation** as a standalone product at $200–400/mo (vs. trying to replace the entire front desk). Easier sell, faster time to revenue, upsell to full platform later.
- **LTD Potential**: 3 — HIPAA/healthcare compliance makes LTD tricky; enterprise ACV model more natural

---

## Rainslice.ai — Fully Autonomous AI for Home Services Businesses

- **Source**: https://news.ycombinator.com/item?id=48769010
- **Platform**: HN
- **Type**: Show HN (July 2026)
- **Engagement**: 4 points, 2 comments
- **Revenue Data**: Running 3 live cleaning companies in California autonomously
- **Boring Business Score**: 5
- **Target Industry**: Home services (cleaning, landscaping, home maintenance)
- **Core Value Prop**: AI runs your entire home services business 24/7 — inbound calls/SMS, quotes, dispatch, ads, lead follow-up, customer support. Already operating 3 real cleaning businesses.
- **Gap/Opportunity**: This is the most ambitious claim in this space and they have live proof (3 companies). The gap: "apply for early access" = white-glove onboarding, not self-serve. A self-serve, affordable version for the 10,000+ small cleaning businesses that can't afford custom implementation is wide open.
- **Our Angle**: Self-serve "AI ops for cleaning businesses" — standardized configuration wizard, flat monthly SaaS. Target cleaning first (simpler operations than HVAC), scale to other home services.
- **LTD Potential**: 5

---

## Clawbolt — AI Assistant for Contractors (Mozilla.ai)

- **Source**: https://news.ycombinator.com/item?id=47545485
- **Additional Links**: https://github.com/mozilla-ai/clawbolt, https://blog.mozilla.ai/the-hardest-part-of-running-a-small-business-in-the-trades/
- **Platform**: HN
- **Type**: Show HN / Blog post (March 2026)
- **Engagement**: 7 points, 6 comments
- **Revenue Data**: Open source, no direct revenue; Mozilla.ai project
- **Boring Business Score**: 5
- **Target Industry**: General contracting, trades
- **Core Value Prop**: Proactive AI assistant that lives in messaging apps contractors already use (WhatsApp, SMS). Connects to QuickBooks + Google Calendar. Auto-follows up unpaid invoices, flags material cost changes — doesn't wait to be asked.
- **Gap/Opportunity**: Mozilla is building this open-source but is *not* commercializing it. Reply in thread: "I am building something similar in the UK" — builder is managing tax, invoices, reconciliation, payroll, accountant emails. The commercial version of Clawbolt is wide open.
- **Our Angle**: Commercial hosted version of Clawbolt's approach: WhatsApp-native contractor assistant with QuickBooks integration. Target 1–5 person contracting firms in English-speaking markets. Subscription at $79–149/mo.
- **LTD Potential**: 4

---

## Documentorium — PDF Documents Engine for Trades

- **Source**: https://news.ycombinator.com/item?id=47540841
- **Platform**: HN
- **Type**: Ask HN: Any Tradespeople Here? (March 2026)
- **Engagement**: 4 points, 2 comments
- **Revenue Data**: "Hundreds of paying users, almost all renewed yearly" in another market (different country); validated model being replicated for trades
- **Boring Business Score**: 4
- **Target Industry**: Tradespeople (plumbers, electricians, general contractors)
- **Core Value Prop**: Clean PDF quote/contract/invoice tool for trades. Free without account; prefill data + history with account. Fast output, no bloat. Yearly pricing (small amount, doesn't feel like a cost).
- **Gap/Opportunity**: The tradesperson feedback in the thread is gold: "smaller shops do this by hand, larger shops have it in management software." The builder's insight is correct: the 0–5 employee tier needs "no bullshit" tools without the monthly/per-user complexity of Jobber. Already has proof of concept in another market with hundreds of paying annual customers.
- **Our Angle**: Clone this model but add trade-specific templates + direct integration with Google Business Profile (auto-generate quote from inquiry form). Yearly LTD pricing is exactly right for this audience.
- **LTD Potential**: 5

---

## AveryIQ — Modern AI-Native Property Management

- **Source**: https://news.ycombinator.com/item?id=50417407
- **Additional Links**: https://averyiq.com
- **Platform**: HN
- **Type**: Ask HN: What are you working on? (November 2026)
- **Engagement**: Mentioned in WAYO thread; no upvote data
- **Revenue Data**: Not disclosed; builder owns rental properties (dogfooding)
- **Boring Business Score**: 5
- **Target Industry**: Property management (long-term rentals)
- **Core Value Prop**: PM system that's an extension of your communication channels (email, SMS, voice) — handles tenant questions, work orders, vendor bids, lease signatures. Goal: run a moderately-sized portfolio on autopilot, owner texted only for important decisions.
- **Gap/Opportunity**: AppFolio/TurboTenant/Innago "are just an extra chore, they don't actually help you do the work." There's strong pent-up demand for a PM system built around AI-first automation rather than bolted on. Builder has personal portfolio to validate on (key advantage over outsiders).
- **Our Angle**: Go after the independent landlord with 5–50 units (the gap between hobbyist tools like TurboTenant and enterprise AppFolio). Focus on automated tenant communication + maintenance routing as the wedge.
- **LTD Potential**: 4

---

## PAX ERP — All-in-One ERP for Small Manufacturers

- **Source**: https://news.ycombinator.com/item?id=47741527
- **Additional Links**: https://www.paxerp.com
- **Platform**: HN
- **Type**: Ask HN: What are you working on? (April 2026)
- **Engagement**: Mentioned in WAYO thread
- **Revenue Data**: Not disclosed; built originally for internal use in medical device shop
- **Boring Business Score**: 5
- **Target Industry**: Small manufacturing (5–50 employees); medical devices, regulated trades
- **Core Value Prop**: ERP + CRM in one, no QuickBooks dependency, no implementation fees, 3-day go-live. Every transaction auto-generates GL entries via DB triggers — no separate accounting department needed.
- **Gap/Opportunity**: Fishbowl is QuickBooks-dependent (painful), Odoo requires heavy configuration. The 5–50 employee manufacturer segment is underserved by both. Builder has real customer (their own past company) and deep domain knowledge.
- **Our Angle**: Clone this niche for specific verticals (HVAC distributors, food manufacturing, electrical contractors) with industry-specific templates. The compliance angle (FDA/ISO 13485) is a moat.
- **LTD Potential**: 3 — ERP complexity makes LTD tricky; $500–2K one-time per company might work

---

## Boring Local Classifieds Site — $25K MRR (Indie Hackers)

- **Source**: https://www.indiehackers.com/post/five-years-in-how-a-boring-local-classifieds-site-quietly-crossed-25k-mrr-4d2395fb81
- **Platform**: Indie Hackers
- **Type**: Revenue milestone post
- **Engagement**: Featured post on IH
- **Revenue Data**: $25K+ MRR after 5 years; pays the founder's rent
- **Boring Business Score**: 5
- **Target Industry**: Local businesses (classifieds, directories)
- **Core Value Prop**: Local classifieds site in a specific geography — not glamorous, no VC attention, but generates sticky recurring revenue from local businesses paying to be listed
- **Gap/Opportunity**: Most founders chase national/global scale. Local directories with deep coverage in specific cities/regions are defensible and generate predictable MRR. The moat is data depth and local trust, not technology.
- **Our Angle**: Build a vertical local directory (e.g., HVAC companies in Texas, plumbers in Florida) with verified reviews + RFQ tools. Charge contractors $49–99/mo to appear. Much higher ARPU than generic Craigslist-style classifieds.
- **LTD Potential**: 2 — directory businesses don't fit the LTD model well; MRR is the right model

---

## fixRAgent — Maintenance Triage Tool for Property Management

- **Source**: https://www.indiehackers.com/product/fixragent
- **Platform**: Indie Hackers
- **Type**: Product page (updated October 2026)
- **Engagement**: Listed on IH products
- **Revenue Data**: Not publicly disclosed
- **Boring Business Score**: 5
- **Target Industry**: Property management companies
- **Core Value Prop**: AI triage tool for maintenance requests — routes and prioritizes work orders for property managers. Originally targeted homeowners but pivoted to property management companies after finding stronger PMF there.
- **Gap/Opportunity**: The pivot story is validating: property managers (not homeowners) are the real buyer for maintenance automation. With 70+ PM clients managing 10,000+ unit portfolios (mentioned in search context), this niche has genuine depth.
- **Our Angle**: Build the maintenance coordination layer specifically for PM companies managing 50–500 units (too big for spreadsheets, too small for enterprise tools). Include vendor matching + automatic work order dispatch.
- **LTD Potential**: 4

---

## IH: AI Agent Opportunities for Local Boring Businesses (25+ ideas post)

- **Source**: https://www.indiehackers.com/post/25-ai-agent-opportunities-indie-hackers-can-build-right-now-0c81efe78a
- **Platform**: Indie Hackers
- **Type**: Discussion / idea post
- **Engagement**: Featured on IH
- **Revenue Data**: N/A — opportunity analysis
- **Boring Business Score**: 4
- **Target Industry**: Plumbers, salons, local services
- **Core Value Prop**: The IH community explicitly identifies local boring service businesses (plumbers, salons, local shops) as the best AI agent opportunity: booking management, follow-up automation, review management
- **Gap/Opportunity**: The IH community is signaling this clearly — boring local services + AI agents = validated opportunity space. Multiple founders are circling this independently.
- **Our Angle**: Narrow down to one vertical (e.g., HVAC or salon) and build a complete AI ops layer: answer calls → book appointment → send reminders → request review → follow up for next service. All-in-one at $99–199/mo.
- **LTD Potential**: 5

---

## Cross-Cutting Themes & Meta-Signals

### Theme 1: Per-Job vs Per-Seat Pricing is a Growing Pain Point
Jobber's pricing shift away from per-seat is actively driving tradespeople to open-source (Crewtavo) and alternatives. Indie founders who price per-job or flat-monthly will win the SMB trades market.

### Theme 2: AI Voice for Missed Calls is Commoditizing
Conduit AI, Dolfyn, and rainslice all do this. It's validating but crowded. The differentiation is what happens *after* the call — job booking, dispatch, follow-up.

### Theme 3: "No Bullshit" Tools for 0–5 Employee Trades Businesses
Documentorium's insight applies broadly: smaller shops do things by hand, larger shops have it in their ERP. The 1–5 employee tier is structurally underserved — they can't afford Jobber/ServiceTitan per-seat pricing but their Excel/pen-and-paper workflows lose them money every day.

### Theme 4: Dental/Healthcare Front Office Automation is Hot
Zirco.ai has 30+ discovery calls with dental practices. Insurance verification automation (2–3 hrs/day of repetitive portal work) is a specific, painful, high-value problem. HIPAA compliance is the moat; it's hard to build but locks out competitors.

### Theme 5: Google LSA Integration Gap
Crewbird's angle (FSM + Google Local Service Ads ROI tracking) is genuinely novel — no existing FSM software integrates with Google LSA API for attribution. Home service businesses spend heavily on LSA with zero visibility into which calls converted to jobs.
