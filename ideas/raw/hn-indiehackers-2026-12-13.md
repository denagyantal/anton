# HN & Indie Hackers Research — 2026-12-13

> Focus: Boring business SaaS — trades, local services, field service, construction, hospitality, cleaning. Products validated with real revenue in unsexy verticals.

---

## Crewtavo — Open-Source Jobber Alternative for Lawn Care / Trades

- **Source**: https://news.ycombinator.com/item?id=50825833
- **Additional Links**: N/A
- **Platform**: HN
- **Type**: Show HN
- **Engagement**: 2 points, 0 comments (very fresh — Dec 9, 2026)
- **Revenue Data**: None disclosed — open-source AGPL-3.0 project
- **Boring Business Score**: 5
- **Target Industry**: Lawn care, roofing, paving, general trades
- **Core Value Prop**: Self-hostable, no per-seat pricing alternative to Jobber. Built by an actual lawn care owner who got priced out of Jobber. Quoting flow for roofing/paving, built-in AI assistant, automations.
- **Gap/Opportunity**: Jobber charges per-seat and is expensive for small crews. This validates that price pain is severe enough for a lawn care owner to build their own replacement. Signals strong unmet demand for affordable field service software with no per-seat model.
- **Our Angle**: Hosted SaaS version of a Jobber alternative at flat monthly pricing ($49-99/mo). No per-seat tax. Use Crewtavo's open-source foundation as market validation. Add Google LSA integration (see Crewbird below) as differentiator.
- **LTD Potential**: 4 — trades owners buy once, stay forever

---

## WorkWing — Field Service Software with Per-Job Pricing & Full API

- **Source**: https://news.ycombinator.com/item?id=50807654
- **Additional Links**: https://www.workwing.io
- **Platform**: HN
- **Type**: Show HN
- **Engagement**: 1 point, active thread (posted within hours of research)
- **Revenue Data**: Not disclosed
- **Boring Business Score**: 5
- **Target Industry**: Field service, ISPs, general trades, service teams
- **Core Value Prop**: Does one thing well — job scheduling/dispatch. Per-job pricing (not per-user). Full offline mobile app, webhooks, API on all plans including free, custom work forms, contractor invites, skills/certifications locking.
- **Gap/Opportunity**: The developer spent 10 years at an ISP and couldn't find affordable FSM that allowed customization. Entire market pain = "can't afford enterprise FSM + can't customize cheap tools." Per-job pricing is a novel model vs. the industry default of per-user.
- **Our Angle**: Per-job pricing is a genuine differentiator worth exploring. Could build a niche version of this for a single trade (e.g., HVAC only or pest control only) with trade-specific workflows baked in.
- **LTD Potential**: 3 — per-job model means LTD is tricky; could sell setup + first year

---

## ToolBerry — Free-Forever FSM After 15 Years of Paid SaaS

- **Source**: https://news.ycombinator.com/item?id=50870239
- **Additional Links**: https://toolberry.app
- **Platform**: HN
- **Type**: Show HN
- **Engagement**: 1 point, 1 comment (very recent)
- **Revenue Data**: Not disclosed; pivoted to free-forever BYOS model
- **Boring Business Score**: 5
- **Target Industry**: Trades — quotes, jobs, scheduling, invoices
- **Core Value Prop**: After 15 years building FSM, the company went free-forever. Strategy: BYOS (Bring Your Own Storage via Dropbox), BYOAI (bring your own AI key), BYOC (Google Calendar). No ToolBerry server in data path = near-zero cost per user. Local SQLite + Dropbox sync = works offline.
- **Gap/Opportunity**: This is a market-structure signal: a 15-year-old FSM company believes "features are becoming free" and is now competing on services/integrations. Opportunity = be the premium paid version of this model, with managed hosting, support, and integrations as the value-add.
- **Our Angle**: Build a managed version of BYOS-style FSM where the trade owner doesn't have to wire up Dropbox/AI keys themselves. $39/mo "we handle everything" tier vs. free DIY. The ToolBerry post actually proves the market exists.
- **LTD Potential**: 4

---

## Pest Control Vertical SaaS — $2M ARR Validation + Fresh Competition

- **Source**: https://news.ycombinator.com/item?id=47509571
- **Additional Links**: https://pestpro.app (newly launched competitor), https://onhand.pro
- **Platform**: HN
- **Type**: Ask HN / Discussion
- **Engagement**: 448 points, 182 comments (massive engagement for a niche)
- **Revenue Data**: commenter "colesantiago" runs pest control SaaS at $2M ARR. Market confirmed viable. PestPro.app just launched (registered ~1 month prior to post).
- **Boring Business Score**: 5
- **Target Industry**: Pest control (residential + commercial)
- **Core Value Prop**: The original founder took a pest control tech job to understand the domain, then decided not to build SaaS (pivoted to tech-enabled operator instead). Key quotes from thread: incumbent VSaaS is "decent, cheap, and ubiquitous" — meaning there's a low bar to clear. Voice-input while driving/wearing gloves is the unmet need. Smart upsell prompting, hands-free data entry.
- **Gap/Opportunity**: Existing VSaaS in pest control is "decent but basic." The winning features mentioned: voice input that works while driving or wearing gloves, automatic upsell prompting, smart appointment scheduling, hands-free CRM data entry. $2M ARR existing proof that market pays.
- **Our Angle**: Mobile-first pest control SaaS with voice-first data entry (ElevenLabs / Whisper), glove-friendly UI, automatic upsell suggestions based on job history. Target the 40% of operators still on pen-and-paper. Price at $49-79/mo vs. incumbent.
- **LTD Potential**: 4

---

## Zirco.ai — AI Front Desk for Dental Practices

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Additional Links**: https://zircoai.vercel.app
- **Platform**: HN
- **Type**: Show HN / Product Launch
- **Engagement**: 1 point, 3 comments (March 2026)
- **Revenue Data**: Not disclosed, beta stage with 30+ discovery calls completed
- **Boring Business Score**: 4
- **Target Industry**: Dental practices
- **Core Value Prop**: AI that handles full dental front desk workflow: answers inbound calls (Vapi voice AI), verifies insurance benefits automatically via carrier API + Playwright browser automation, books appointments directly into Dentrix/Open Dental/Eaglesoft, sends SMS/email reminders. Replaces $40-50K/yr front desk employee with 40% annual turnover.
- **Gap/Opportunity**: Dental front desks spend 2-3 hours/day manually verifying insurance across 10+ carrier portals. This is the killer feature — nobody else has automated insurance verification well. The technical moat is real (carrier portal scraping, HIPAA compliance, multi-tenant row-level security).
- **Our Angle**: Build the insurance verification automation as a standalone add-on that plugs into existing dental software — lower barrier to adoption than a full replacement. $99-199/mo per practice just for the insurance verification piece. The whole AI receptionist is a bigger sell; insurance verification is a quick win.
- **LTD Potential**: 2 — HIPAA/healthcare makes LTD structurally hard, but medical billing integrations are very sticky

---

## Crewbird — FSM/CRM with Google Local Service Ads Integration

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com
- **Platform**: HN
- **Type**: "What are you working on?" comment thread (Nov 2026)
- **Engagement**: Comment in thread with active discussion; parent post had significant engagement
- **Revenue Data**: Dad's carpet cleaning company approaching 3x ROAS — real live customer
- **Boring Business Score**: 5
- **Target Industry**: Home services / field service (carpet cleaning, general)
- **Core Value Prop**: FSM + CRM built specifically with deep Google Local Service Ads (Google LSA) integration. Existing SaaS CRMs have poor Google Ads API integrations. Tracks ROI per dollar spent on LSA directly in the CRM. Built because the dad's Windows desktop CRM was discontinued.
- **Gap/Opportunity**: Commenter "tropicalhunter" explicitly validated the gap: "The space between a full blown ERP and a tracker on an Excel Spreadsheet is absolutely abysmal." Google LSA is THE primary channel for home service leads — but no existing FSM integrates it well. This is a genuine white space.
- **Our Angle**: FSM/CRM with native Google LSA integration as the hero feature. Show ROI from every ad dollar inside the CRM. Target HVAC, plumbing, carpet cleaning, pest control companies running LSA. $49/mo with 14-day trial.
- **LTD Potential**: 4

---

## BarBrain — Bar/Restaurant Inventory Management at €50k MRR

- **Source**: https://www.indiehackers.com/post/we-went-from-knocking-on-bar-doors-to-50k-mrr-heres-what-we-learned-selling-software-to-an-industry-that-hates-software-DsJJD4Fb7QWH0Rm0VtWq
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Revenue milestone / Founder story
- **Engagement**: Major IH post, March 2026
- **Revenue Data**: €50k MRR, 1,000+ paying businesses, blended CAC ~€140, starting price €52/mo, payback under 4 months. Team of 10. Angel-funded.
- **Boring Business Score**: 5
- **Target Industry**: Bars and restaurants (DACH region — Germany, Austria, Switzerland)
- **Core Value Prop**: Inventory management software for bars and restaurants. Price every job from task times and hourly rate. The key insight: high setup effort = massive lock-in. Once a bar has uploaded 200+ bottles, their whole product catalog lives there.
- **Gap/Opportunity**: Market lesson: enterprises churn (avoid concentration risk), small single-operator bars stay forever. Onboarding is the #1 churn reason — not price or features. Meta ads work for hospitality owners (€20 CAC per trial, €140 blended). US/non-DACH market is wide open.
- **Our Angle**: Clone the BarBrain model for US bars/restaurants. Key differentiation: guided onboarding with bulk import, templates per bar type. Add POS integration (Square/Toast) which BarBrain doesn't have. Target US indie bars and restaurant groups.
- **LTD Potential**: 3 — inventory management is recurring by nature, LTD would work for setup + 1 year cap

---

## Small Construction Firm Software Gaps — Validated by ConTechFinder

- **Source**: https://www.indiehackers.com/post/procore-is-worth-8b-heres-what-they-don-t-build-and-won-t-e985092d14
- **Additional Links**: https://www.indiehackers.com/Mc_MCTools (WithoutMe — SOP tool, $39/mo)
- **Platform**: Indie Hackers
- **Type**: Market analysis / Discussion
- **Engagement**: Significant IH post, April 2026 — cataloged 570 construction tools
- **Revenue Data**: WithoutMe (SOP tool for HVAC/plumbing/cleaning) at $39/mo, launched 2025. ConTechFinder directory generates $119 one-time listings.
- **Boring Business Score**: 5
- **Target Industry**: Small construction / residential contractors (1.5M US firms, mostly <10 employees)
- **Core Value Prop**: Analysis of Procore's whitespace. Five specific unserved product gaps identified:
  1. **$29/mo daily log app** — photo uploads + weather tagging for solo GCs (no PM in office)
  2. **Single-trade takeoff tool** — 6 trades have ZERO dedicated takeoff software; Procore's is a Swiss Army knife
  3. **$49/mo OSHA checklist app** — required for every 1-employee firm, cheapest serious safety software is $200/seat/mo
  4. **Residential remodeler CRM** — completely different workflow from commercial GC pipeline
  5. **Permit tracker** — solo contractor multi-jurisdiction permits at $19-29/mo doesn't exist
- **Gap/Opportunity**: 55% of construction software vendors won't show prices without a sales call. Only 45% have mobile apps. 9% target solo operators. This is a massive distribution moat for anyone willing to build a simple, transparent, mobile-first product.
- **Our Angle**: The OSHA checklist app ($49/mo) is the fastest to build and easiest to sell — compliance is mandatory, decision is non-discretionary, incumbent is priced out of reach. Build a phone-first safety checklist for 5-person crews. Easy AppSumo LTD story.
- **LTD Potential**: 5 — compliance tools with one-time purchases are perfect LTD candidates

---

## Operator — Home Service Business Growth Platform at $15k/mo

- **Source**: https://www.indiehackers.com/product/operator
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Product page / Revenue milestone
- **Engagement**: Self-reported $15k/mo MRR as of September 2026
- **Revenue Data**: $15k/mo MRR, solo founder, started September 2025 — reached $15k/mo within ~12 months
- **Boring Business Score**: 5
- **Target Industry**: Home service businesses (construction & home services)
- **Core Value Prop**: "Growth platform for home service businesses." Minimal public detail, but $15k/mo in one year from a solo founder is strong validation for the niche.
- **Gap/Opportunity**: One-year-old, solo-built product already at $15k/mo in home services = strong PMF signal. The category is validated. What's missing from public descriptions is the specific growth mechanic (likely lead gen, ad management, or review automation).
- **Our Angle**: Study what Operator does and find the adjacent gap. If Operator does growth/lead gen, there's space for the operations/dispatch side. If it does dispatch, there's space for growth/marketing.
- **LTD Potential**: 4

---

## AI Voice Receptionist for Trades — $300-800 MRR Per Client Validated

- **Source**: https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfHOFFtY3gE
- **Additional Links**:
  - https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HfU7QyKGE
  - https://www.indiehackers.com/post/i-built-an-ai-receptionist-for-hvac-and-plumbing-companies-you-can-call-it-right-now-xbiUAuPUWl8V8U4sCGmf
  - https://news.ycombinator.com/item?id=47138087 (Conduit AI on HN)
  - https://news.ycombinator.com/item?id=48580402 (Dolfyn AI agents for contractors)
- **Platform**: Indie Hackers + HN
- **Type**: Revenue milestone / Founder story / Multiple validation signals
- **Engagement**: Multiple IH posts in 2026, Conduit AI on HN
- **Revenue Data**: $300-800 MRR per client; $1-2K setup fee; 80%+ margins; Czech market early customers. One HVAC/plumbing AI receptionist founder: $500/mo flat (no per-call metering).
- **Boring Business Score**: 4
- **Target Industry**: HVAC, plumbing, dental, salons, home services
- **Core Value Prop**: AI phone receptionist that answers missed calls, books appointments, captures lead info, integrates with CRM/dispatch. 80% of callers won't leave voicemail — they call competitors. ROI is measurable.
- **Gap/Opportunity**: The market is crowded with generic AI voice platforms, but trade-specific trained agents (plumbing-specific scripts, gas leak protocols, HVAC troubleshooting triage) are still rare. The founder who built HVAC/plumbing explicitly found that gas leak safety + lead capture required custom trade knowledge. The Czech founder is already getting early customers via cold calling tradespeople.
- **Our Angle**: Build a trade-vertical AI receptionist with pre-built scripts per trade (plumbing, HVAC, pest control, roofing). One-click setup, no prompt engineering needed. $299/mo flat. Compete on trade-specific knowledge vs. generic voice platforms.
- **LTD Potential**: 3 — service with ongoing AI costs, but lifetime deal for setup + 1-year works

---

## ZenMaid — Maid Service SaaS at $3M/yr (Validated Market)

- **Source**: https://www.indiehackers.com/post/tech/from-a-cleaning-side-hustle-to-a-3m-yr-saas-for-cleaning-services-suhsqkDZB1zIwRmXxrFm
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Interview / Revenue milestone
- **Engagement**: Major IH interview, February 2025
- **Revenue Data**: $3M/yr ($250K/mo) — bootstrapped, lifestyle business since 2013
- **Boring Business Score**: 5
- **Target Industry**: Maid / house cleaning services
- **Core Value Prop**: Scheduling software specifically for maid services. Founded by someone who actually ran a maid service. Pure vertical SaaS with deep domain knowledge baked in.
- **Gap/Opportunity**: ZenMaid is 11 years old and still growing. No VC has attacked this market. The founder never needed venture capital. Signals that adjacent verticals (commercial janitorial, carpet cleaning, window cleaning) have similar unmet needs.
- **Our Angle**: Build ZenMaid for commercial janitorial / office cleaning — the B2B side where contracts are recurring, crews are larger, and billing is more complex. ZenMaid focuses on residential maid services; commercial is an adjacent gap. Add bid/proposal management for multi-unit office contracts.
- **LTD Potential**: 4

---

## BlastoClean + Community — Cleaning Business Quoting/Scheduling

- **Source**: https://www.indiehackers.com/post/blastoclean-is-live-oct-1-MPyA9NmfNegxpdAaIRfp
- **Additional Links**: https://www.indiehackers.com/post/my-ih-launch-post-blew-up-heres-what-i-built-from-the-comments-a1cbb026a3
- **Platform**: Indie Hackers
- **Type**: Product launch + follow-up post
- **Engagement**: Follow-up post described 100+ comments — "most useful feedback I've had in a long time"
- **Revenue Data**: $0 at launch (Oct 2026), seeking first 10 customers
- **Boring Business Score**: 5
- **Target Industry**: Residential cleaning businesses
- **Core Value Prop**: Quoting based on actual task times and hourly rate (not guessing). Schedules and payments in one place. Free quote calculator as lead magnet. Open-slot offers when customers cancel (matching available customers to cancellation holes).
- **Gap/Opportunity**: The IH community gave 100+ actionable feedback comments on this. Key gaps surfaced: quoted vs. actual time tracking, W-2 vs. 1099 crew labor cost calculation, Google Business Profile integration, late-cancellation fee handling. These are all missing from generic field service software.
- **Our Angle**: The "honest job profit" feature (quoted vs. actual time, loaded labor rate by employee type) is not in any competitor we've seen. Build this as the differentiated feature for cleaning company software. Add Google LSA integration for lead source attribution (the Crewbird angle applied to cleaning).
- **LTD Potential**: 4

---

## ServiceTitan Displacement — Lightweight Invoicing for Solo Tradespeople at $29-49/mo

- **Source**: https://www.indiehackers.com/post/70-of-smbs-cancelled-a-saas-over-price-this-year-5-products-to-disrupt-3-demands-to-build-80e6a2941f
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Market analysis post
- **Engagement**: IH post, August 2026 — cross-verified across 20+ data sources
- **Revenue Data**: Reddit-validated payment-reminder SaaS for tradespeople hit $14K/mo at $29-49/mo (3,536 upvotes, 314 comments). ServiceTitan charges $1,000+/mo for solo tradespeople.
- **Boring Business Score**: 5
- **Target Industry**: Solo plumbers, HVAC, electricians — any single-person contractor
- **Core Value Prop**: Lightweight quoting + invoicing + payment reminders at $19-29/mo. ServiceTitan is enterprise-only pricing ($1,000+/mo). There are 600K+ US target companies who need basic FSM without enterprise pricing.
- **Gap/Opportunity**: The analysis explicitly names payment-reminder SaaS for tradespeople as the validated gap — a Reddit post about it hit 3,536 upvotes and $14K/mo revenue. This is a direct green light signal.
- **Our Angle**: Simple invoicing + payment reminders + job tracking for solo contractors. $29/mo. No per-seat pricing. No annual contracts. Mobile-first. AppSumo LTD at $59-79. This is the least risky idea on this list — it's already validated.
- **LTD Potential**: 5 — perfect LTD candidate: simple, low support cost, tangible ROI

---

## Clawbolt — Contractor AI Assistant Connecting to QuickBooks + Google Calendar

- **Source**: https://news.ycombinator.com/item?id=47545485
- **Additional Links**: https://github.com/mozilla-ai/clawbolt
- **Platform**: HN
- **Type**: Product Launch / Mozilla AI project
- **Engagement**: 7 points, 6 comments (March 2026)
- **Revenue Data**: Open source; not commercial yet
- **Boring Business Score**: 4
- **Target Industry**: General contracting, small trade businesses
- **Core Value Prop**: Proactive AI assistant living in messaging apps (not a web app). Connects to QuickBooks and Google Calendar. Follows up on unpaid invoices, flags material cost changes, runs in messaging apps tradespeople already use. Built by Mozilla AI.
- **Gap/Opportunity**: Key insight from Mozilla: "The AI productivity conversation has been almost entirely about desk workers and that's a miss." Contractors need proactive AI, not reactive AI. The IH commenter from UK building something similar noted QuickBooks MCP integration is the direction everything is heading.
- **Our Angle**: Build the commercial version of Clawbolt: a WhatsApp/SMS-based AI assistant for contractors that connects to QuickBooks and proactively chases invoices, reminds about quotes, and flags material price changes. This is the "CRM in a text message" for tradespeople who never open a web app.
- **LTD Potential**: 3 — service-heavy, but setup + first year LTD works

---

## Permit Tracker for Solo Contractors — Explicit Whitespace

- **Source**: https://www.indiehackers.com/post/procore-is-worth-8b-heres-what-they-don-t-build-and-won-t-e985092d14
- **Additional Links**: N/A
- **Platform**: Indie Hackers
- **Type**: Market gap analysis
- **Engagement**: Part of the ConTechFinder post (April 2026)
- **Revenue Data**: One existing product in the category costs enterprise money, targets 50+ firm GCs. No indie product exists at $19-29/mo.
- **Boring Business Score**: 5
- **Target Industry**: Solo general contractors and small construction firms
- **Core Value Prop**: Track permit status across multiple jurisdictions, get alerts when permits are approved/expiring, attach permits to job records. Currently the only tool is enterprise-priced.
- **Gap/Opportunity**: Every contractor who pulls permits (every GC on any project over a certain size) needs this. It's legally required. The pain is compliance-driven = non-discretionary spend. The existing product requires a sales call just to get pricing.
- **Our Angle**: Simple $19/mo permit tracker. Phone-first. Connect to common jurisdiction permit portals. Alert when permits are approved, expiring, or delayed. AppSumo LTD at $59 for lifetime. Zero competition at this price point.
- **LTD Potential**: 5 — compliance tool, low support burden, natural AppSumo fit

---

## Summary Table — Top Ideas by LTD Potential

| Idea | Industry | Validated Revenue | LTD Score | Boring Score |
|------|----------|-------------------|-----------|--------------|
| Payment reminders / lightweight invoicing for solo tradespeople | Trades (all) | $14K/mo Reddit post | 5 | 5 |
| OSHA compliance checklist app ($49/mo) | Small construction | Whitespace analysis (Procore gap) | 5 | 5 |
| Permit tracker for solo contractors | Construction / GC | Whitespace analysis | 5 | 5 |
| Pest control mobile-first SaaS (voice input) | Pest control | $2M ARR existing player | 4 | 5 |
| Field service CRM with Google LSA integration | Home services (cleaning/HVAC/plumbing) | Live customer 3x ROAS | 4 | 5 |
| Bar/restaurant inventory management (US, BarBrain model) | Hospitality | €50K MRR in DACH | 3 | 5 |
| Trade-vertical AI receptionist ($299/mo flat) | HVAC/plumbing/pest | Multiple IH founders building, paying customers | 3 | 4 |
| Commercial janitorial SaaS (adjacent to ZenMaid) | Commercial cleaning | $3M/yr ZenMaid validates residential | 4 | 5 |
| Dental insurance verification automation | Dental | 30+ discovery calls, strong moat | 2 | 4 |
| Contractor AI assistant (WhatsApp/SMS + QuickBooks) | Trades | Mozilla building OSS version | 3 | 4 |
