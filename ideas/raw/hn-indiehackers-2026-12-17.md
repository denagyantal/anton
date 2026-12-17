# HN & Indie Hackers Scan — 2026-12-17

**Agent**: HN & Indie Hackers Scanner
**Focus**: Boring business SaaS — trades, local services, field service, unsexy verticals
**Sources**: Hacker News (Show HN, Ask HN, monthly threads), Indie Hackers (revenue posts, milestones)

---

## Crewbird — FSM + CRM with Google Local Service Ads Integration

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com/
- **Platform**: HN
- **Type**: Ask HN "What are you working on?" (November 2026)
- **Engagement**: Active discussion, multiple founders expressing validation ("building this right now", "would love newsletter signups", "have several clients who could be interested")
- **Revenue Data**: None disclosed publicly; founder using it for father's carpet cleaning company showing 3x ROAS on Google LSA
- **Boring Business Score**: 5/5
- **Target Industry**: Home services / field service (carpet cleaning, general service businesses)
- **Core Value Prop**: FSM + CRM purpose-built to integrate with Google Local Service Ads — tracks every dollar to ROAS. Existing CRMs have poor Google Ads API integration.
- **Gap/Opportunity**: The gap between full ERP and Excel spreadsheet is "absolutely abysmal." Existing CRMs don't track Google LSA ROAS well. No single tool handles fleet + field crew + procurement + AR/AP + lead attribution in one place without being overwhelming.
- **Our Angle**: Google LSA integration is a specific underserved wedge. Home services businesses spend heavily on LSA and have zero good dashboards for it. Could build a narrow, LSA-first CRM that expands.
- **LTD Potential**: 3/5 (operation-critical software; LTD possible but recurring preferred)

---

## Crewtavo — Open-Source Self-Hosted Jobber Alternative

- **Source**: https://news.ycombinator.com/item?id=50825833
- **Additional Links**: https://crewtavo.com/
- **Platform**: HN
- **Type**: Show HN (December 9, 2026)
- **Engagement**: 2 points, 0 comments (very fresh)
- **Revenue Data**: None (open source, AGPL-3.0)
- **Boring Business Score**: 5/5
- **Target Industry**: Lawn care, roofing, paving, general trades
- **Core Value Prop**: Lawn care owner built their own Jobber alternative after Jobber removed per-seat pricing (too expensive). Self-hosted with AI assistant, automations, specific quoting flows for roofing/paving, one-click deploy.
- **Gap/Opportunity**: The signal here is **Jobber pricing frustration is real and ongoing**. Multiple founders this week building Jobber alternatives confirms the pain. Open-source means no commercial model from Crewtavo — SaaS wrapper opportunity exists.
- **Our Angle**: Managed/hosted version of an open-source FSM with better onboarding, support, and integrations. Target the "got priced out of Jobber" segment explicitly.
- **LTD Potential**: 4/5 (clear LTD-compatible segment, strong frustration with subscription pricing)

---

## WorkWing — Integration-First Field Service Software

- **Source**: https://news.ycombinator.com/item?id=50807654
- **Additional Links**: https://www.workwing.io/
- **Platform**: HN
- **Type**: Show HN (December 2026)
- **Engagement**: 1 point, active discussion
- **Revenue Data**: Not disclosed; free tier with per-job pricing (not per-user)
- **Boring Business Score**: 5/5
- **Target Industry**: Field service (ISP installations, general trades, service call businesses)
- **Core Value Prop**: Does one thing — field service scheduling/dispatch — and integrates via webhooks + full API with existing CRM/accounting/marketing. Per-job pricing instead of per-seat. Full offline mobile app. Builder spent 10 years at an ISP doing exactly this work.
- **Gap/Opportunity**: Most FSM software either (a) tries to replace everything or (b) locks you into their ecosystem. WorkWing's wedge is integration-first + per-job pricing. Per-job pricing is a major differentiator for smaller operations.
- **Our Angle**: Similar positioning is worth exploring — integration-first FSM with per-job pricing as the killer feature. Skills certification tracking + contractor invitations are genuinely underbuilt in this space.
- **LTD Potential**: 4/5

---

## Zirco.ai — AI Front Desk for Dental Practices (Insurance Verification)

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Additional Links**: https://zircoai.vercel.app/
- **Platform**: HN
- **Type**: Show HN / product launch (March 2026)
- **Engagement**: 1 point, 3 comments; 30+ dental practices interviewed during discovery
- **Revenue Data**: Beta stage, no revenue disclosed
- **Boring Business Score**: 4/5
- **Target Industry**: Dental offices / healthcare front desk
- **Core Value Prop**: AI handles full dental front desk workflow: answers inbound calls (Vapi), verifies insurance across 10+ carrier portals (Playwright automation + Availity), books directly into Dentrix/Open Dental/Eaglesoft, sends SMS reminders. Replaces $40-50k/yr front desk staff that turns over at 40% annually.
- **Gap/Opportunity**: Insurance verification is 2-3 hours/day of manual portal work. No existing product fully automates this. HIPAA compliance + multi-tenant architecture from day one. Stack is solid: FastAPI, pgvector, Claude for reasoning.
- **Our Angle**: Narrower entry — dental insurance verification-only tool at $X/month rather than full AI employee. Prove the hardest part first, then expand. Or pick a different vertical with similar insurance pain (optometry, physical therapy, chiropractic).
- **LTD Potential**: 2/5 (HIPAA/compliance makes LTD tricky; MRR model more appropriate)

---

## Conduit AI — AI Voice Agent for Missed Calls (Service Businesses)

- **Source**: https://news.ycombinator.com/item?id=47138087
- **Additional Links**: https://conduitai.io/
- **Platform**: HN
- **Type**: Show HN (February 2026)
- **Engagement**: 1 point, 1 comment
- **Revenue Data**: 14-day free trial; pricing not disclosed
- **Boring Business Score**: 4/5
- **Target Industry**: HVAC, plumbing, salons, dental, any service business that can't miss calls
- **Core Value Prop**: 80% of callers won't leave voicemail — they call a competitor. AI voice agent answers missed calls, natural conversation, captures caller info, delivers instantly via email. 24/7, setup in minutes.
- **Gap/Opportunity**: Missed call recovery is a $X/month direct ROI story for trades. Multiple products now in this space (also Dolfyn.ai) but most stop at answering the call. Post-call automation (CRM sync, dispatch trigger) is underbuilt.
- **Our Angle**: Build the "answer + act" layer: call answered → CRM created → job dispatched. Tight integration with Jobber/ServiceTitan/HouseCall Pro is the differentiator.
- **LTD Potential**: 3/5

---

## Dolfyn.ai — AI Agents for Contractors (Beyond Call Answering)

- **Source**: https://news.ycombinator.com/item?id=48580402
- **Additional Links**: https://dolfyn.ai/
- **Platform**: HN
- **Type**: Show HN (5 months ago, ~July 2026)
- **Engagement**: 1 point, 1 comment
- **Revenue Data**: Not disclosed; has paying clients
- **Boring Business Score**: 4/5
- **Target Industry**: Trades / contractors (general)
- **Core Value Prop**: Unlike call-answering-only tools, Dolfyn connects post-call into whatever the client runs (CRM, scheduling, lead tracker, dispatch system) via API. Call gets answered → right things happen → nobody touches it.
- **Gap/Opportunity**: The "last mile" after answering — feeding into the contractor's actual workflow — is where most tools fail. This is the real opportunity: not voice AI but voice AI + workflow automation.
- **Our Angle**: Same positioning but with pre-built integrations to top 5 FSM tools (Jobber, ServiceTitan, HouseCall Pro, Housecall Pro, FieldEdge). Integration depth = moat.
- **LTD Potential**: 3/5

---

## Clawbolt — AI Assistant for Trades (Mozilla.ai)

- **Source**: https://news.ycombinator.com/item?id=47545485
- **Additional Links**: https://github.com/mozilla-ai/clawbolt
- **Platform**: HN
- **Type**: Show HN / Mozilla.ai blog (March 2026)
- **Engagement**: 7 points, 6 comments (highest engagement in this scan for a new product)
- **Revenue Data**: Open source; backed by Mozilla.ai
- **Boring Business Score**: 4/5
- **Target Industry**: Construction / general contracting / small trades businesses
- **Core Value Prop**: Proactive AI assistant living in messaging apps contractors already use (not a new app). Connects to QuickBooks + Google Calendar. Follows up on unpaid invoices, flags material cost changes — doesn't wait to be asked. Built for people spending evenings chasing invoices instead of being with family.
- **Gap/Opportunity**: Open source + backed by Mozilla = no commercial model. The "proactive, lives in messaging apps" angle is genuinely differentiated. Comment thread had another UK contractor builder validating the pain. QuickBooks + Google Calendar integration is table stakes; expand to Jobber.
- **Our Angle**: Commercial version of this — proactive AI admin for trades that lives in SMS/WhatsApp and handles invoice follow-up, job scheduling, and lead nurture automatically. No new app to learn.
- **LTD Potential**: 4/5

---

## QuoteCubby — Free Quote Calculators for Cleaners/Home Services

- **Source**: https://news.ycombinator.com/item?id=50715997
- **Additional Links**: https://quotecubby.com/
- **Platform**: HN
- **Type**: Show HN (December 1, 2026)
- **Engagement**: 1 point, 0 comments
- **Revenue Data**: Free product (lead gen / freemium model likely)
- **Boring Business Score**: 4/5
- **Target Industry**: Residential cleaning, home services
- **Core Value Prop**: Embeddable quote calculators for cleaning businesses and home service pros. Free to use.
- **Gap/Opportunity**: Lead gen tool — free calculators capture leads for the pro. Interesting wedge into the cleaning software market (ZenMaid validated at $5M ARR). The gap: once a prospect uses the calculator, what happens next? No CRM, no booking, no follow-up automation.
- **Our Angle**: Quote calculator → auto-booking flow → CRM. Full top-of-funnel for cleaning businesses as a standalone tool.
- **LTD Potential**: 3/5

---

## ToolsAI — AI Quote Generation for Blue-Collar Businesses

- **Source**: https://news.ycombinator.com/item?id=44100570
- **Platform**: HN
- **Type**: Show HN (May 2025)
- **Engagement**: 3 points, 3 comments
- **Revenue Data**: First 3 quotes free; early stage
- **Boring Business Score**: 4/5
- **Target Industry**: Electricians, landscapers, plumbers, handymen
- **Core Value Prop**: Paste in a job scope → get a clean client-facing quote with labor + materials breakdown, estimated pricing, and PDF download. Saves admin time for contractors still quoting in Notes or Word.
- **Gap/Opportunity**: Skeptical comment ("do they really accept AI so soon?") but founder showed 2 tradespeople who loved it. The long-term opportunity is not just quotes — it's an intelligent agentic CRM for blue-collar. Quote is the top-of-funnel entry point.
- **Our Angle**: Make the first quote free forever, upsell to full job management (invoice, payment, follow-up). Quote → CRM wedge.
- **LTD Potential**: 4/5

---

## Rainslice.ai — Fully Autonomous Home Services Business

- **Source**: https://news.ycombinator.com/item?id=48769010
- **Additional Links**: https://rainslice.ai/
- **Platform**: HN
- **Type**: Show HN (5 months ago, ~July 2026)
- **Engagement**: 4 points, 2 comments (early access only)
- **Revenue Data**: Running 3 cleaning companies in California autonomously
- **Boring Business Score**: 5/5
- **Target Industry**: Home services (specifically cleaning companies proven)
- **Core Value Prop**: AI runs entire home services business 24/7 — inbound calls, quotes, dispatch, ads, lead follow-up, customer support. Currently live for 3 cleaning companies.
- **Gap/Opportunity**: Most ambitious product in this scan. Actually has real deployments. The cleaning industry is the natural beachhead (ZenMaid $5M ARR proves the market). Question is whether "fully autonomous" is a feature or a threat to operators who want control.
- **Our Angle**: Less ambitious version — take 3 of these 7 functions and do them extremely well for cleaning companies. Dispatch + lead follow-up + call answering as a bundle.
- **LTD Potential**: 2/5 (too operational for LTD; needs MRR)

---

## ZenMaid — Validated $5M ARR Cleaning Service SaaS (Market Signal)

- **Source**: https://www.indiehackers.com/post/tech/from-a-cleaning-side-hustle-to-a-3m-yr-saas-for-cleaning-services-suhsqkDZB1zIwRmXxrFm
- **Additional Links**: https://www.arr.club/signal/zenmaid-hit-5m-arr-in-13-years-without-investors — https://www.highsignal.io/4m-a-year-from-maid-cleaning-software/
- **Platform**: Indie Hackers
- **Type**: Revenue milestone / market validation
- **Engagement**: N/A (news signal)
- **Revenue Data**: $5M ARR as of December 2026, 13 years bootstrapped, 30 employees, $19–$49/month pricing
- **Boring Business Score**: 5/5
- **Target Industry**: Residential cleaning businesses
- **Core Value Prop**: Vertical SaaS for maid/cleaning service businesses — scheduling, dispatch, booking, invoicing, payments. Built by an actual cleaning business owner.
- **Gap/Opportunity**: This is market validation, not an opportunity to clone. ZenMaid proves cleaning software is a durable, profitable vertical. Adjacent gaps: (1) multi-service cleaning companies (commercial + residential), (2) cleaning company back-office (insurance, payroll, compliance), (3) AI-powered scheduling optimization for cleaning routes.
- **Our Angle**: Cleaning company route optimization + team scheduling AI — ZenMaid doesn't do this well. Could be a ZenMaid add-on (integration play) or standalone.
- **LTD Potential**: 4/5

---

## Field Service Management — Google LSA Dashboard Gap (Market Gap)

- **Source**: Multiple HN threads (see Crewbird + WorkWing above)
- **Additional Links**: https://news.ycombinator.com/item?id=50418273
- **Platform**: HN
- **Type**: Market gap identified across multiple discussions
- **Engagement**: Multiple independent builders converging on same pain point
- **Revenue Data**: N/A (gap, not product)
- **Boring Business Score**: 5/5
- **Target Industry**: Home services businesses spending on Google Local Service Ads
- **Core Value Prop**: Google LSA has a terrible analytics dashboard. Home services businesses spending $500-5000/month on LSA can't track job-level ROAS, can't attribute leads to jobs completed, can't see which ad types close highest value jobs.
- **Gap/Opportunity**: 3+ independent builders in November-December 2026 HN threads building around this. It's a narrow wedge but very high pain. Existing tools (Jobber, ServiceTitan) have generic Google Ads integrations, not LSA-specific.
- **Our Angle**: Standalone Google LSA analytics + attribution dashboard for home services. Connects to LSA API + FSM software. Single number: "each LSA lead costs $X, closes at Y%, worth $Z lifetime."
- **LTD Potential**: 4/5

---

## Documentorium — Document Engine for Trades (Estimates/Contracts)

- **Source**: https://news.ycombinator.com/item?id=47540841
- **Additional Links**: https://documentorium.com/
- **Platform**: HN
- **Type**: Ask HN / product feedback request (March 2026)
- **Engagement**: 4 points, 2 comments
- **Revenue Data**: Free without account; paid for history/prefill
- **Boring Business Score**: 3/5
- **Target Industry**: Trades (plumbers, electricians, general contractors)
- **Core Value Prop**: Document engine for creating professional estimates, quotes, and contracts for tradespeople. Clean PDFs, templates, prefill.
- **Gap/Opportunity**: Key insight from a tradesperson commenter: "smaller shops do this by hand, larger shops have it in their ecosystem — this targets no one." The document tool needs to be embedded inside a workflow, not standalone. The opportunity is making document generation a feature of FSM software, not a separate product.
- **Our Angle**: Build this as a native feature in an FSM tool, not a standalone. The tradesperson feedback is gold: be part of the workflow, not another app.
- **LTD Potential**: 3/5

---

## Inspection Software for Underserved Trades (Early Signal)

- **Source**: https://news.ycombinator.com/item?id=47741527 (April 2026 Ask HN thread)
- **Platform**: HN
- **Type**: Ask HN "What are you working on?" (April 2026)
- **Engagement**: 5 users trialing; app store launch imminent
- **Revenue Data**: Pre-revenue, 5 trial users
- **Boring Business Score**: 5/5
- **Target Industry**: Various trade industries "stuck with pre-2010 software or pen and paper"
- **Core Value Prop**: Inspection software for trades that modernizes pen-and-paper workflows. AI "where it makes sense" but not forced.
- **Gap/Opportunity**: Many trade inspection workflows (HVAC service check, electrical inspection, pest control site survey) still run on paper or legacy software. Mobile-first inspection with photo capture, digital signature, and instant report generation is an unsolved problem for small-to-mid trades.
- **Our Angle**: HVAC service inspection app — tech arrives, opens app, runs through checklist, takes photos, generates PDF report for homeowner, auto-creates follow-up quote for any issues found. Single-trade focus.
- **LTD Potential**: 5/5

---

## Micro-SaaS Acquisition Strategy — Boring Vertical SaaS (IH Trend)

- **Source**: https://www.indiehackers.com/post/tech/acquiring-micro-saas-products-and-growing-them-to-120k-mrr-uC42WHXCFk9lKt3HTPK0
- **Platform**: Indie Hackers
- **Type**: Revenue milestone / strategy post
- **Engagement**: Featured post
- **Revenue Data**: $120k MRR portfolio; acquires $200k-$600k ARR businesses at 50%+ margins
- **Boring Business Score**: 4/5
- **Target Industry**: Any boring vertical SaaS
- **Core Value Prop**: Acquire small boring vertical SaaS businesses, don't disrupt them, compound quietly. Dental management software and senior living placement software named as examples.
- **Gap/Opportunity**: The market is validating boring vertical SaaS as an acquisition target — this means these businesses exist, have paying customers, and are worth buying. It also means building one with the intent to sell (5-7x ARR) is a viable indie hacker exit strategy.
- **Our Angle**: Build a narrow vertical SaaS with the acquisition exit in mind — price it for $200-$600k ARR (20-50 customers at $400-$1000/mo), then sell at 5x ARR = $1M-$3M exit.
- **LTD Potential**: N/A (strategy signal, not product)

---

## Summary & Rankings

| Rank | Idea | Signal Strength | Boring Score | LTD Score | Key Insight |
|------|------|----------------|-------------|-----------|-------------|
| 1 | HVAC Inspection App | Strong (HN gap + market pain) | 5 | 5 | Pen & paper → mobile, single trade focus |
| 2 | Google LSA Analytics Dashboard | Strong (3 independent builders) | 5 | 4 | No good LSA attribution tool exists for home services |
| 3 | Proactive AI Admin for Trades (Clawbolt-like) | Strong (7pts, Mozilla backed open-source = no commercial) | 4 | 4 | Lives in messaging apps, proactive, open-source gap |
| 4 | FSM Tool w/ Per-Job Pricing | Strong (WorkWing + Crewtavo signal) | 5 | 4 | Jobber pricing frustration is real and growing |
| 5 | Cleaning Route Optimization AI | Strong (ZenMaid $5M ARR validates market) | 5 | 4 | Existing leader doesn't do route optimization well |
| 6 | Dental Insurance Verification SaaS | Medium (Zirco.ai early, HIPAA moat) | 4 | 2 | 2-3 hrs/day manual work, 30+ practices interviewed |
| 7 | Quote → CRM Wedge for Trades | Medium (ToolsAI + QuoteCubby signal) | 4 | 4 | Quote is the entry point into full job management |

**Strongest new idea this scan**: HVAC Service Inspection App — zero existing competition at the mobile-first indie hacker level, strong pen-and-paper-to-digital tailwind, single trade focus is achievable, natural upsell to quotes/invoicing.

**Strongest validated market**: Cleaning service vertical SaaS — ZenMaid at $5M ARR with $19-$49/mo pricing proves the model. Adjacent features (route optimization, multi-service expansion) are underbuilt.
