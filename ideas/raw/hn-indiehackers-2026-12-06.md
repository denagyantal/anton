# HN & Indie Hackers Scan — 2026-12-06

*Boring business SaaS opportunities from Hacker News and Indie Hackers*

**Sources scanned**: Hacker News (Show HN, Ask HN, What are you working on), Indie Hackers (revenue posts, milestones, product pages, discussions)
**Focus**: Non-sexy, high-willingness-to-pay verticals: trades, local services, logistics, healthcare, field service

---

## ZenMaid — Maid Service Scheduling SaaS ($4M ARR Validated)
- **Source**: https://www.indiehackers.com/post/tech/from-a-cleaning-side-hustle-to-a-3m-yr-saas-for-cleaning-services-suhsqkDZB1zIwRmXxrFm
- **Additional Links**: https://www.highsignal.io/4m-a-year-from-maid-cleaning-software/ | https://zenmaid.com
- **Platform**: Indie Hackers
- **Type**: Revenue milestone / Founder interview
- **Engagement**: Multiple interviews and podcast appearances across 2024–2026
- **Revenue Data**: Started 2013, bootstrapped to $4M ARR by 2026, ~3,000 maid service customers, ~30 team members, $200K+ MRR
- **Boring Business Score**: 5/5
- **Target Industry**: Residential cleaning / maid services
- **Core Value Prop**: Scheduling, booking, SMS reminders, and operations management built specifically for maid and cleaning businesses — not generic SaaS adapted for them
- **Gap/Opportunity**: The vertical is now well-served by ZenMaid specifically. However, adjacent sub-niches remain underbuild: Airbnb turnover cleaners (mentioned as "quite different scheduling"), commercial cleaning companies (different compliance, B2B invoicing), and specialty cleaners (carpet, window, pressure washing) all still use generic tools or spreadsheets
- **Our Angle**: Hyper-niche down from ZenMaid's broad "cleaning" to a single specialty: e.g., carpet cleaning (mentioned specifically in HN thread) or pressure washing with dedicated quoting/scheduling. BlastoClean (IH, October 2026) just launched for cleaning but has $0 MRR yet — the market is active
- **LTD Potential**: 3/5 — Pricing needs to be recurring given ops-critical nature, but initial LTD could onboard first 100 customers

---

## Breezy HVAC — Maintenance Plan State Machine ($250K ARR in 9 Months)
- **Source**: https://www.silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/
- **Additional Links**: N/A (founding engineer retrospective)
- **Platform**: External blog (surfaced via Exa)
- **Type**: Founding engineer case study / growth analysis
- **Engagement**: Widely cited in vertical SaaS circles
- **Revenue Data**: $0 to $250K+ ARR in 9 months, grew past 2,300 active maintenance plans on platform
- **Boring Business Score**: 5/5
- **Target Industry**: HVAC service businesses
- **Core Value Prop**: Correctly modeled HVAC maintenance plans (the multi-axis state machine of payments + scheduling + enrollment + renewal that everyone runs on sticky notes). The moat was the spec, not the code
- **Gap/Opportunity**: The lesson here generalizes: every trade vertical has 1-2 "maintenance plan"-equivalent workflows that generic FSM software (Jobber, Housecall Pro, ServiceTitan) handles poorly. Plumbing has backflow testing compliance tracking. Pest control has service agreements. HVAC has EPA refrigerant logs (see HeatAlgo compliance ledger launched Oct 2026 on IH at $540/mo). These are the moats
- **Our Angle**: Identify the equivalent "maintenance plan" workflow for a specific underserved trade (plumbing compliance, refrigerant tracking, pest service agreements) and build it correctly — not as a CRM feature, but as a first-class domain object
- **LTD Potential**: 2/5 — Ops-critical recurring billing is the right model, not LTD

---

## Pest Control Vertical SaaS — $2M ARR Incumbent + Active Builder Demand
- **Source**: https://news.ycombinator.com/item?id=47509571
- **Additional Links**: https://dashp.io | https://onhand.pro
- **Platform**: Hacker News
- **Type**: HN discussion — "I wanted to build vertical SaaS for pest control, so I took a technician job"
- **Engagement**: 448 points, 182 comments (high engagement)
- **Revenue Data**: One commenter states "there is definitely money in the pest control SaaS business, mine is running at $2M ARR for a few years now." dashp.io (pest control commission/sales team management) is at $100K ARR as a narrower niche within the niche
- **Boring Business Score**: 5/5
- **Target Industry**: Pest control services
- **Core Value Prop**: The original poster (onhand.pro) concluded existing VSaaS is "decent, cheap, and ubiquitous" — meaning a pure SaaS play is hard. The opportunity is narrower: commission tracking for door-to-door pest control sales teams (dashp.io angle), service agreement management, or compliance/chemical tracking
- **Gap/Opportunity**: dashp.io proves a micro-niche within pest control (door-to-door commission software) can reach $100K ARR solo. The chemical compliance/application record angle (required by law, run on paper) is still open
- **Our Angle**: Pest control chemical application log + regulatory compliance — required documentation that technicians currently do on paper or in legacy desktop apps. Pure compliance SaaS with regulatory urgency = high WTP
- **LTD Potential**: 3/5 — Compliance tools often sell well on AppSumo; recurring for ongoing compliance

---

## AI Voice Receptionist for Trades — Crowded but Validated ($300–800 MRR/client)
- **Source**: https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfHOFFtY3gE
- **Additional Links**: https://www.indiehackers.com/post/i-built-an-ai-receptionist-for-hvac-and-plumbing-companies-you-can-call-it-right-now-xbiUAuPUWl8V8U4sCGmf | https://news.ycombinator.com/item?id=47138087 (Conduit AI) | https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HFU7QyKGE
- **Platform**: Indie Hackers + Hacker News
- **Type**: Revenue model discussion + multiple Show HN / product launches
- **Engagement**: Multiple independent builders validating the same model in 2026
- **Revenue Data**: $300–800 MRR per client, ~80% margin; setup $1–2K one-time. Target: local service businesses ($500K–$5M revenue). One HVAC/plumbing AI receptionist (IH, Aug 2026) priced at $500/mo flat
- **Boring Business Score**: 4/5
- **Target Industry**: HVAC, plumbing, dental, salons, home services broadly
- **Core Value Prop**: 80% of callers who reach voicemail call a competitor. AI answers 24/7, books appointments, captures lead info. ROI is measurable and immediate
- **Gap/Opportunity**: The market is filling up fast (Conduit AI, dolfyn.ai, KraftunAI, oneclickbuddy.com all launched in 2026). The differentiation gap is in post-call workflow integration — not just answering, but triggering CRM updates, dispatch, and lead scoring automatically. dolfyn.ai is explicitly positioning on this
- **Our Angle**: Build the "AI receptionist with deep FSM integration" as a white-label platform for a single vertical (e.g., HVAC only), with native Jobber/ServiceTitan/Housecall Pro dispatch triggers. Generic AI receptionists miss the vertical-specific workflow that happens after the call
- **LTD Potential**: 2/5 — Per-client recurring is the right model; LTD for agency resellers could work

---

## BarBrain — Bar Inventory Management (€50K MRR, 1,000+ Customers)
- **Source**: https://www.indiehackers.com/post/we-went-from-knocking-on-bar-doors-to-50k-mrr-heres-what-we-learned-selling-software-to-an-industry-that-hates-software-DsJJD4Fb7QWH0Rm0VtWq
- **Additional Links**: N/A (BarBrain, Germany)
- **Platform**: Indie Hackers
- **Type**: Founder growth retrospective
- **Engagement**: Detailed IH post, March 2026
- **Revenue Data**: €50K MRR, 1,000+ paying bars/restaurants, team of 10, angel-funded, blended CAC ~€140, payback under 4 months at €52/mo starting price
- **Boring Business Score**: 5/5
- **Target Industry**: Bars, restaurants (F&B hospitality)
- **Core Value Prop**: Inventory management where bar owners price jobs from actual task times and hourly rates, not guessing. Onboarding friction (setting up the product catalog) becomes the retention moat
- **Gap/Opportunity**: BarBrain is DACH-focused. The US independent bar/restaurant market (200,000+ establishments) has the same pain — MarketMan, BlueCart, and BinWise exist but are expensive and complex. The "simple inventory for a single bar" niche under $100/mo is open
- **Our Angle**: Clone the BarBrain model for US independent bars — a 20-minute onboarding, mobile-first inventory check, supplier ordering, and waste tracking. The key lesson: skip enterprise, stay with single-location independents, use Meta/Instagram ads (bar owners are there), and make the first setup call your AE does it for them
- **LTD Potential**: 3/5 — LTD for first 200 bars to seed the catalog data network effect

---

## Crewbird — Field Service CRM with Google LSA Integration (Active Builder, Nov 2026)
- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com
- **Platform**: Hacker News (Ask HN: What are you working on? Nov 2026)
- **Type**: Builder update in monthly HN thread
- **Engagement**: Meaningful discussion — "the space between a full blown ERP and a tracker on an Excel Spreadsheet is absolutely abysmal" (comment with follow-up interest from multiple builders)
- **Revenue Data**: Very early, founder's father's carpet cleaning company is first customer approaching 3x ROAS on Google LSA
- **Boring Business Score**: 5/5
- **Target Industry**: Carpet cleaning, field service businesses running Google Local Service Ads
- **Core Value Prop**: FSM + CRM with native Google LSA integration and accurate ROAS tracking — the specific gap that forced the founder to build it. Existing CRMs don't integrate Google Ads API well
- **Gap/Opportunity**: HVAC contractors pay ~$600 per closed lead from online ads (mentioned in the same HN thread). Nobody has built the "LSA-native FSM" that closes this loop — not just CRM but attribution from first ad click through job completion. The comment thread shows multiple builders independently hitting the same gap
- **Our Angle**: "LSA-first FSM" — build the CRM backwards from ad attribution rather than from job management. Target HVAC and plumbing first (highest CPL = highest WTP for attribution tools). The LSA integration moat takes real API work that generic CRMs won't do
- **LTD Potential**: 4/5 — Strong AppSumo/LTD angle: "pay once, track your LSA ROI forever"

---

## HeatAlgo — HVAC Heat Loss Calculator (Early Revenue, $540/mo and Growing)
- **Source**: https://www.indiehackers.com/product/heatalgo
- **Additional Links**: https://hvac.ironwoodsoft.com (HVAC Field Service Ledger — EPA refrigerant compliance, launched Oct 2026)
- **Platform**: Indie Hackers
- **Type**: Product revenue milestone
- **Engagement**: IH product page with verified revenue
- **Revenue Data**: $35 → $215 → $540 MRR in Aug–Oct 2026, 27 paying customers, 683 registered users. Subscription + one-time payments
- **Boring Business Score**: 5/5
- **Target Industry**: HVAC contractors and engineers (heat loss calculation, underfloor heating design)
- **Core Value Prop**: Calculates room-by-room heat loss and designs underfloor heating loops from a home's floor plan — a mandatory engineering calculation that HVAC engineers currently do in spreadsheets or expensive legacy software
- **Gap/Opportunity**: HeatAlgo is a calculation tool. The adjacent gap is the EPA Section 608 refrigerant leak rate compliance ledger (a separate IH product launched Oct 2026 by ironwoodsoft) — HVAC techs are legally required to track refrigerant usage and leak rates, currently done on paper logs. Two separate IH founders independently found the same underserved HVAC compliance niche in October 2026
- **Our Angle**: HVAC compliance bundle — heat loss calculator + refrigerant log + equipment service history in one tool. Each is small alone; together they cover the full compliance and design workflow for small HVAC shops who can't afford expensive legacy software
- **LTD Potential**: 5/5 — Calculation/compliance tools are ideal LTD candidates; engineers buy once, use forever

---

## Transload — LTL Freight Dimensioning via Existing CCTV (YC P26)
- **Source**: https://news.ycombinator.com/item?id=48463273
- **Additional Links**: https://transload.io | https://hn.transload.io
- **Platform**: Hacker News (Launch HN)
- **Type**: YC-backed Launch HN
- **Engagement**: 56 points, 19 comments — strong engagement for a niche logistics product
- **Revenue Data**: Working with several LTL carriers. ~$50K/site/month in recoverable revenue from billing correction. Early commercial stage
- **Boring Business Score**: 4/5
- **Target Industry**: LTL (less-than-truckload) trucking, freight terminals, cross-dock warehouses
- **Core Value Prop**: Measures freight dimensions automatically using existing CCTV cameras, without adding new hardware or changing dock workflow. Carriers lose revenue when shippers understate freight dimensions; Transload provides visual evidence for billing correction
- **Gap/Opportunity**: 10,000 relevant cross-dock warehouses in US + Europe. If ~10% of checked shipments have dimension errors and each site has ~$50K/mo in recoverable revenue, the market is enormous. The moat is the CV model trained on dock footage, not off-the-shelf models. Expansion into warehouse putaway optimization is the next step
- **Our Angle**: For a bootstrapped angle, the same "use existing cameras to audit something legally important" approach applies to smaller markets: restaurant health inspection prep (using kitchen cameras to flag violations before official inspections), or construction site safety compliance documentation. Same CV-on-CCTV playbook, different regulatory pain
- **LTD Potential**: 1/5 — B2B enterprise pricing, not LTD-compatible at this scale

---

## DockOps — Hull Cleaning Field Operations (Solo, $1,500 MRR, 6 Businesses)
- **Source**: https://www.mikeycurtis.blog/work/dockops
- **Additional Links**: N/A
- **Platform**: Surfaced via Exa (developer portfolio)
- **Type**: Solo founder product page
- **Engagement**: N/A (not a public forum post)
- **Revenue Data**: 6 paying businesses, 30+ users, $1,500 MRR — built June 2025, solo
- **Boring Business Score**: 5/5
- **Target Industry**: Marine hull cleaning (boat maintenance contractors)
- **Core Value Prop**: Scheduling, diver reports, equipment and anode tracking, per-foot pay calculations with custom modifiers, invoicing, QuickBooks Online sync — all built around the specific primitives of the hull-cleaning industry (vessels, slips, divers, anchored recurring jobs)
- **Gap/Opportunity**: Perfect example of the niche-within-a-niche pattern. Generic field service software can't model "per-foot diver pay with custom modifiers" or "anchor-date shifting for weather-dependent recurring jobs." The same pattern applies to other marine trades (boat detailing, bottom painting, yacht provisioning) and other ultra-niche outdoor service businesses with unusual pay/scheduling rules
- **Our Angle**: Map out the 5-10 industries with unusual pay calculation rules that break generic FSM software (tree trimming with per-linear-foot pricing, irrigation system winterization with seasonal anchor dates, pest control with per-unit chemical pricing). Each is a DockOps-sized opportunity — 100-500 customers nationally, $1-2K ARR each
- **LTD Potential**: 4/5 — Niche enough that early LTD would be meaningful for customer acquisition in a small market

---

## WithoutMe — SOP Tool for Local Service Businesses ($39/mo, Active)
- **Source**: https://www.indiehackers.com/Mc_MCTools
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Solo founder product page
- **Engagement**: Active IH profile, 2025–present
- **Revenue Data**: Not disclosed, $39/mo Pro pricing — built for HVAC, plumbing, cleaning companies with 10-30 employees
- **Boring Business Score**: 4/5
- **Target Industry**: HVAC, plumbing, residential cleaning (10–30 employee businesses)
- **Core Value Prop**: SOP (standard operating procedure) tool — write down how work gets done once, share with crew via link, track who's following it. No per-seat fees, no signup required for crew members. Solves the "owner can't take a vacation" problem
- **Gap/Opportunity**: The 10-30 employee sweet spot is specifically underserved — too big for pen and paper, too small for enterprise process management software. The companion product is ConTechFinder ($119 one-time), a directory of 570+ construction software tools — itself a signal that there's no good discovery resource for trade software
- **Our Angle**: Build the "franchise playbook in a box" for independent trade businesses — combining SOPs, training checklists, photo documentation, and job auditing in one tool designed for owners who want to systematize so they can step back. The LTD model fits because owners buy it once to build their system
- **LTD Potential**: 5/5 — Perfect LTD product: buy once, build your SOPs, pay nothing more. Strong AppSumo angle

---

## Operator — Growth Platform for Home Service Businesses ($15K/mo, Sept 2026)
- **Source**: https://www.indiehackers.com/product/operator
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Product revenue milestone (self-reported)
- **Engagement**: IH product page
- **Revenue Data**: $15K/mo self-reported September 2026, 1 founder, started September 2025 — reached $15K MRR within 12 months
- **Boring Business Score**: 4/5
- **Target Industry**: Home service businesses (construction and home services broadly)
- **Core Value Prop**: "Growth platform for home service businesses" — exact feature set not disclosed from IH page, but the revenue trajectory ($0 to $15K/mo in 12 months, solo) validates strong PMF in this space
- **Gap/Opportunity**: The speed of growth (12 months, solo) suggests either a very specific pain point with a clear buyer, or a marketing/advertising angle (Google LSA, review generation, upsell sequences) rather than operations. Home service businesses specifically struggle with lead follow-up sequences and repeat customer generation — this is likely the wedge
- **Our Angle**: "Win-back and upsell automation for home services" — building the marketing automation layer that general CRMs don't do well for trade businesses (seasonal HVAC tune-up reminders, 2-year roof inspection follow-ups, water heater replacement upsells based on age)
- **LTD Potential**: 3/5 — Automation tools can go LTD if the value is in the template library, not the ongoing automation infrastructure

---

## InstaBid Solo — Instant Quote Wizard for Service Contractors (Multi-Tenant)
- **Source**: https://www.indiehackers.com/post/launched-instabid-solo-multi-tenant-saas-for-service-contractors-here-is-whats-in-it-DAo4lRgyKwrwVAOnqWHJ
- **Additional Links**: https://getinstabid.app
- **Platform**: Indie Hackers
- **Type**: Product launch post
- **Engagement**: IH launch post, July 2026
- **Revenue Data**: Just launched, no revenue reported yet. 5 months solo build
- **Boring Business Score**: 4/5
- **Target Industry**: Pressure washing, home services, service contractors broadly
- **Core Value Prop**: Customer-facing instant quote wizard that captures leads at every stage — even partial form submissions. Customer gets a price in 60 seconds, contractor gets a qualified lead with conversion analytics down to price range sensitivity
- **Gap/Opportunity**: The "instant quote as lead capture" model is validated by the contractor market needing faster response times. The partial-lead capture angle (capturing contact info even if the customer abandons mid-wizard) is the differentiator. Existing tools (generic contact forms) lose all partial traffic
- **Our Angle**: Build the InstaBid model but white-labeled specifically for a single high-ticket service vertical (pool renovation, kitchen remodeling, solar installation) where quoting friction is highest and lead value justifies $200+/mo pricing. The more complex the quote, the more valuable the instant-estimate wizard
- **LTD Potential**: 4/5 — White-label quote widgets are a classic LTD product; contractors pay once to embed a tool on their site

---

## Clawbolt (Mozilla.ai) — AI Contractor Assistant for Trades (Open Source)
- **Source**: https://news.ycombinator.com/item?id=47545485
- **Additional Links**: https://github.com/mozilla-ai/clawbolt | https://blog.mozilla.ai
- **Platform**: Hacker News
- **Type**: HN discussion — Mozilla.ai open source project
- **Engagement**: 7 points, 6 comments — niche but relevant
- **Revenue Data**: Open source / no revenue yet. Mozilla-backed, so no commercial urgency
- **Boring Business Score**: 4/5
- **Target Industry**: General contracting, small trade businesses (1-5 employees)
- **Core Value Prop**: AI assistant for contractors that lives in messaging apps they already use (WhatsApp, iMessage), connects to QuickBooks and Google Calendar, proactively follows up on unpaid invoices and flags material cost changes — built for the contractor who spends evenings chasing admin instead of with family
- **Gap/Opportunity**: Mozilla is open-sourcing the core. A commercial product that wraps this for a specific trade (e.g., electrical contractors or plumbers) with pre-built QuickBooks rules and trade-specific automation templates could capture the market before the open-source ecosystem fragments it. The UK builder independently mentioned building something similar
- **Our Angle**: "AI bookkeeper for plumbers" — a vertical-specific wrapper around QuickBooks + calendar automation that handles the specific invoice patterns, job types, and follow-up sequences common in one trade. White-glove onboarding with pre-configured templates removes the activation friction Mozilla's open source version will always have
- **LTD Potential**: 4/5 — Strong LTD candidate: buy once, get the AI bookkeeper templates and integration setup

---

## Summary of Key Signals

**Most validated revenue opportunities:**
1. Cleaning/maid SaaS ($4M ARR proven by ZenMaid) — adjacent niches (carpet, pressure wash, Airbnb turnover) still open
2. HVAC specialty tools: compliance + calculation bundle ($540/mo already validated with 27 customers in 3 months)
3. Field service CRM with Google LSA attribution — multiple builders independently discovering the same gap in Nov–Dec 2026
4. AI receptionist for trades — market filling fast, differentiation must come from post-call workflow integration

**Emerging/early signals:**
5. Bar/restaurant inventory (€50K MRR model validated in DACH, US equivalent open)
6. SOP/process tools for 10-30 employee trade shops ($39/mo, no competition in that size band)
7. Pest control compliance/chemical log (regulatory urgency, paper-based workflows, legally required)

**Industries mentioned as underserved across multiple independent sources:**
- Pest control (HN 448 points, $2M ARR incumbent confirmed, chemical compliance still paper-based)
- HVAC (multiple products launching simultaneously — refrigerant compliance, heat loss, maintenance plans)
- Carpet cleaning / specialty cleaning (mentioned in HN threads, BlastoClean at $0 MRR, wide open)
- LTL/freight terminals (Transload YC-backed, but CCTV audit pattern has smaller-market equivalents)
- Marine services (DockOps validates ultra-niche works)
