# HN & Indie Hackers Scan — 2026-12-01

> Focus: Boring business SaaS in unsexy but profitable industries. Sources: HN Show/Ask threads, IH milestones, revenue stories, review-analysis posts. Prioritized by recency and signal strength.

---

## Field Service CRM with Google Local Service Ads Integration (Crewbird)

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com/
- **Platform**: HN
- **Type**: Ask HN ("What are you working on?" Nov 2026)
- **Engagement**: Active discussion, multiple people validating the gap
- **Revenue Data**: Early — dad's carpet cleaning business at ~3x ROAS; founder still looking for work
- **Boring Business Score**: 5
- **Target Industry**: Carpet cleaning / home services (generalizes to all field service)
- **Core Value Prop**: FSM + CRM built specifically with Google Local Service Ads integration, closing the loop between ad spend and job revenue that generic CRMs miss
- **Gap/Opportunity**: Existing SaaS CRMs have poor Google Ads API integration. No one has nailed ROAS tracking for service businesses running LSA. Comment from `tropicalhunter`: "The space between a full blown ERP and an Excel spreadsheet is absolutely abysmal" — validated by multiple replies. Many other devs saying they're building the same thing.
- **Our Angle**: First-class Google LSA + Google Ads integration baked in from day one. Show ROAS per job type, per crew member. Auto-reconcile ad spend against booked/completed jobs. Priced for 1–10 employee shops.
- **LTD Potential**: 4

---

## Locksmith Scheduling & Dispatch SaaS (Lockin — $30K MRR, solo founder)

- **Source**: https://spoken.md/episode/how-a-solo-founder-built-a-saas-by-selling-to-locksmiths-1000777514479
- **Additional Links**: N/A (podcast transcript, July 2026)
- **Platform**: Indie Hackers / Podcast
- **Type**: Revenue milestone / founder story
- **Engagement**: Podcast feature
- **Revenue Data**: ~$30K MRR, ~400 subscribers, $75 ARPU avg. Solo, zero employees. 3 years.
- **Boring Business Score**: 5
- **Target Industry**: Locksmiths
- **Core Value Prop**: Scheduling, dispatch, CRM, text-to-pay — purpose-built for locksmiths. Auto-sends missed-call text to callers. Parts-supplier API integration (key blanks auto-priced). Mobile-first.
- **Gap/Opportunity**: Most locksmiths were on paper notebooks in 2026. Emergency callout dispatch was broken. Mark validated with 30 cold calls (73% said yes) — nobody had ever asked them about software. Similar pattern likely holds for other single-trade niches: glaziers, garage door, chimney sweep, mobile tire repair.
- **Our Angle**: Replicate the Lockin playbook in an adjacent trade niche that's equally underserved. The missed-call auto-text alone drove conversion. Any trade with heavy emergency callouts (plumbing, locksmith, 24hr HVAC) fits.
- **LTD Potential**: 4

---

## HVAC Maintenance Plan State Machine (Breezy — $250K ARR in 9 months)

- **Source**: https://www.silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/
- **Additional Links**: N/A
- **Platform**: Indie Hackers / blog
- **Type**: Founder retrospective / revenue story
- **Engagement**: Referenced across IH and indie bootstrapper circles
- **Revenue Data**: $0 → $250K ARR in 9 months as sole founding engineer. 2,300+ active maintenance plans by end. Customers switched specifically for maintenance plan handling.
- **Boring Business Score**: 5
- **Target Industry**: HVAC
- **Core Value Prop**: The "manual workflow nobody has bothered to codify" — specifically the HVAC maintenance plan as a multi-axis state machine: payment (recurring, prorations, declines), scheduling (visits owed per customer per season), enrollment (grandfathered pricing), and renewal (auto-renew queue, price-bump logic).
- **Gap/Opportunity**: Most HVAC software treats maintenance plans as a checkbox. Breezy built it correctly through 1,000+ operator conversations and 3 rebuilds. The incumbent software in this space (Successware, etc.) hasn't innovated in years. The moat is the spec, not the code.
- **Our Angle**: Build the same rigorous maintenance-plan state machine for plumbing, electrical, or pest control — verticals with identical recurring service structures but fewer dedicated tools. The key lesson: "boring CRUD" that handles every operator edge case is the entire game.
- **LTD Potential**: 4

---

## Weather-Based Work Planning for Outdoor Contractors (Prelay)

- **Source**: https://news.ycombinator.com/item?id=50341158
- **Additional Links**: https://prelay.lwnn.news
- **Platform**: HN
- **Type**: Show HN (Nov 2026, just launched)
- **Engagement**: 2 points, 0 comments — very early
- **Revenue Data**: None yet; former SpaceX/Varda engineer, serious technical founder
- **Boring Business Score**: 4
- **Target Industry**: Landscaping, roofing, outdoor contractors
- **Core Value Prop**: Monitors contractor's full job schedule across sites for weather suitability across 62 activities / 12 trades. Ground-wetness model for soil conditions. Sends weather-triggered notifications so owners can reschedule before crew drives out.
- **Gap/Opportunity**: Owners wake up at 4am to manually check weather apps for 10+ job sites. If they notify crew after 6am, they pay for the day regardless. No existing FSM tool has proper hyper-local weather intelligence baked in. Huge time/money pain for landscaping and roofing shops.
- **Our Angle**: Integrate weather suitability into an existing FSM as a module ($X/month add-on), or build standalone with API for Jobber/HouseCall Pro. The "wake up at 4am" quote is gold — that's a $200/month feature for a landscaping owner if it saves a wasted crew day ($500–2K).
- **LTD Potential**: 3

---

## Field Inspection Mobile App for Construction/Field Service (Gap Analysis)

- **Source**: https://www.indiehackers.com/post/i-analyzed-39-000-software-complaints-the-best-micro-saas-gaps-are-all-in-boring-industries-801c41685b
- **Additional Links**: N/A (IH post, July 2026, Om Patel)
- **Platform**: Indie Hackers
- **Type**: Market research / complaint analysis (39,000+ reviews from Capterra/G2/Reddit)
- **Engagement**: Strong IH engagement (long post with detailed methodology)
- **Revenue Data**: N/A (gap analysis, not a product)
- **Boring Business Score**: 5
- **Target Industry**: Construction, field service (plumbing, electrical, roofing subcontractors)
- **Core Value Prop**: Desktop-first field service platforms have mobile apps as afterthoughts. Field workers can't submit inspection reports from job sites. The specific need: photo uploads with GPS tagging, form-based inspections, instant office sync. No Gantt charts, no invoicing bloat.
- **Gap/Opportunity**: 4.0/5 severity score, 5+ companies reporting the same complaint, no focused micro-SaaS solving it (only enterprise platforms at $500+/month). Suggested price: ~$29/user/month to subcontractors with 5–20 field workers. Post author ran quantitative methodology across 39K reviews — this is a demand-validated gap.
- **Our Angle**: Mobile-first inspection/job-reporting app for small subcontractors. Fast photo + GPS + form → auto-sync to office. No feature bloat. Priced at $29/seat/month. Built to eventually integrate with Procore or Buildertrend for the GC side.
- **LTD Potential**: 4

---

## AI for Concrete Takeoff & Estimation (Rudus — YC P26)

- **Source**: https://news.ycombinator.com/item?id=48374528
- **Additional Links**: https://www.rudus.ai/ — https://www.youtube.com/watch?v=PAMNDRWEdlI
- **Platform**: HN
- **Type**: Launch HN (YC P26, June 2026)
- **Engagement**: 41 points, 14 comments
- **Revenue Data**: YC-backed; in production with paying customers; "incumbent software hasn't been updated since 2020"
- **Boring Business Score**: 5
- **Target Industry**: Concrete subcontractors (construction)
- **Core Value Prop**: AI takeoff for concrete subs — auto-classifies structural PDFs, detects concrete elements via computer vision, expands each into full assembly line items (concrete, formwork, rebar with lap splices). Typical foundation package: manual handful of assemblies → 80–120 priced line items. Copilot model: estimator stays in control, AI extends their work.
- **Gap/Opportunity**: Bidding can take weeks or months manually. Most firms can only bid a fraction of available work because they have 2–3 estimators. Incumbent software (last updated 2020) doesn't handle concrete subcontractors specifically. VLMs fail on concrete sheets because of drawing variation — requires proprietary computer vision trained on customer takeoffs.
- **Our Angle**: YC-backed = well-funded competition. Better to look at adjacent sub-trades with the same estimation problem: structural steel detailing, masonry, or mechanical ductwork takeoffs. Same painful manual PDF → spreadsheet workflow, but underserved even compared to concrete.
- **LTD Potential**: 2 (YC-backed competitor exists; look at adjacent sub-trades instead)

---

## AI CRM for Independent Insurance Agencies (HarborIQ)

- **Source**: https://news.ycombinator.com/item?id=50457867
- **Additional Links**: https://harboriq.co
- **Platform**: HN
- **Type**: Show HN (Nov 2026, just launched)
- **Engagement**: 1 point, 1 comment — very early
- **Revenue Data**: None disclosed; founder previously co-founded acquired ML startup
- **Boring Business Score**: 4
- **Target Industry**: Independent insurance agencies (<50 employees)
- **Core Value Prop**: Free CRM + insurance-specific intelligence tools: search across carrier documents instantly vs. 2 hours querying 7 portals manually. Carrier relationship management layer. Built specifically for independents — not a generic CRM repackaged.
- **Gap/Opportunity**: Independent agencies using "terribly outdated software" that is "mega-expensive and complicated." Some spend 2 hours per quote navigating carrier portals. Existing solutions (Applied Epic, AMS360) are legacy, expensive, and over-engineered for small agencies. Free CRM wedge with upsell to intelligence tools is classic GTM.
- **Our Angle**: The carrier-document search (RAG over dense insurance PDFs) is the high-value differentiator. If HarborIQ doesn't gain traction, the specific wedge of "find the right coverage clause in carrier docs in seconds" is independently buildable as an add-on for any agency management system.
- **LTD Potential**: 3

---

## Automated Post-Job Follow-Up for Service Businesses (CraftBoop)

- **Source**: https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39
- **Additional Links**: https://www.craftboop.com
- **Platform**: Indie Hackers
- **Type**: Launch post (Apr 2026)
- **Engagement**: IH community discussion; early users
- **Revenue Data**: Just launched; a few users; $29/month pricing
- **Boring Business Score**: 4
- **Target Industry**: Plumbers, HVAC techs, cleaners, painters, landscapers
- **Core Value Prop**: After each job, sends automated 5-email sequence: thank you → review request → check-in → rebooking reminder → referral request. Add customer once, done.
- **Gap/Opportunity**: Service businesses do great work but almost never ask for reviews, rebookings, or referrals systematically. This is 100% manual or skipped entirely. The sequence described is table stakes for e-commerce but nonexistent in the trades.
- **Our Angle**: Email alone is weak for trades — these customers are on SMS/text. Build SMS-first (not email-first) post-job automation with smart timing (send review request 2 hours after job completed, not 3 days later). Integrate with common FSMs (Jobber, HouseCall Pro) via webhooks so there's no manual customer entry.
- **LTD Potential**: 4

---

## Production Management for Micro-Bakeries / Small-Batch Manufacturers (Craftplan)

- **Source**: https://news.ycombinator.com/item?id=46847690
- **Additional Links**: https://github.com/puemos/craftplan — https://craftplan.fly.dev
- **Platform**: HN
- **Type**: Show HN (~9 months ago from today)
- **Engagement**: 577 points, 167 comments — exceptional for a niche tool
- **Revenue Data**: Open-source; no direct revenue data, but exceptional HN engagement validates demand
- **Boring Business Score**: 4
- **Target Industry**: Micro-bakeries, cottage food producers, small-batch manufacturers
- **Core Value Prop**: Recipes with versioned BOMs and cost rollups, inventory with lot traceability and allergen tracking, orders, production batch planning, purchasing. Built for small-batch workflows, not generic MRP.
- **Gap/Opportunity**: Existing software is either generic (too complex) or expensive ($500/month manufacturing ERPs). The 577 upvotes + 167 comments signal massive suppressed demand — founders of micro food businesses can't find anything that fits. The open-source version is a signal, not a competitor: a polished SaaS version with proper onboarding and support could charge $49–199/month.
- **Our Angle**: Productize Craftplan as a SaaS — hosted, with onboarding, support, and integrations (Square, Shopify for orders; Quickbooks for accounting). The founder built for their wife's bakery — there are hundreds of thousands of micro-food-producers who need exactly this but won't self-host.
- **LTD Potential**: 5

---

## Rental Equipment Operations Platform — AV/Event Industry (Rentman — $15–20M ARR)

- **Source**: https://www.indiehackers.com/post/tech/building-a-15m-arr-saas-from-a-gap-he-found-at-his-brick-and-mortar-HFriCBQLHukAmdXVEj1q
- **Additional Links**: N/A (IH story, Apr 2026)
- **Platform**: Indie Hackers
- **Type**: Revenue milestone / founder story
- **Engagement**: IH editorial feature
- **Revenue Data**: $15–20M ARR, bootstrapped to this point
- **Boring Business Score**: 4
- **Target Industry**: AV, lighting, staging, broadcast, film production companies (equipment rental + crew scheduling)
- **Core Value Prop**: Equipment rental, crew scheduling, quoting, logistics, invoicing — all in one system built for the "messy middle" of running a production company.
- **Gap/Opportunity**: The IH article quote is the signal: "Vertical SaaS in niche industries (AV, HVAC, dental, restoration) is where the biggest moats are quietly being built right now. Horizontal players cannot cross over without a domain shift that breaks their UX." The Rentman model (started at age 16 with frustration from using wrong-fit tools) can be replicated in other rental verticals: party/event rentals (tents, chairs, linens), construction equipment rental, medical equipment rental.
- **Our Angle**: Party/event rental (tents, tables, linens, AV) for smaller operators (under $2M revenue) is Rentman's underserved downmarket. These businesses are running on spreadsheets or legacy Windows apps. Build the same equipment + crew + logistics system at a price point ($99–299/month) that feels free to them vs. enterprise tools.
- **LTD Potential**: 4

---

## AI Voice Receptionist for Local Service Businesses

- **Source**: https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfHOFFtY3gE
- **Additional Links**: https://news.ycombinator.com/item?id=48769010 (rainslice.ai — autonomous home services AI)
- **Platform**: Indie Hackers + HN
- **Type**: IH playbook post (Jan 2026) + Show HN (5 months ago)
- **Engagement**: IH article; HN: 4 points, 2 comments (early)
- **Revenue Data**: IH playbook: $300–800 MRR per client, 80% margin. Rainslice: running 3 cleaning companies via AI agents. TheSolarAI: "high 4-figure MRR"
- **Boring Business Score**: 4
- **Target Industry**: Dental practices, plumbing/HVAC, hair salons, law firms, home services
- **Core Value Prop**: AI receptionist handles inbound calls + SMS → creates quotes → books appointments → dispatches workers → follows up with leads → handles customer support. 24/7 without hiring a $30K/year receptionist.
- **Gap/Opportunity**: 62M+ SMBs across US/EU still running on 2005 workflows. These businesses lose $500–2K per missed call. Businesses know this pain but don't know AI can solve it. The "implementation arbitrage" play: developer knows how to wire up APIs; local business owner doesn't. Done-for-you service model at $300–800/month with 80%+ margin.
- **Our Angle**: Most crowded AI vertical right now — many people building this. The differentiation is deep integration with one specific industry's existing software (e.g., build specifically for HVAC shops already using Jobber — calls → auto-create Jobber job, dispatch nearest available tech, text ETA). Vertical-specific beats generic receptionist every time.
- **LTD Potential**: 3 (crowded space — needs strong vertical niche focus)

---

## OSHA Compliance SaaS for Oil & Gas (BasinCheck)

- **Source**: https://news.ycombinator.com/item?id=46598970
- **Additional Links**: https://basincheck.com
- **Platform**: HN
- **Type**: Show HN (Jan 2026)
- **Engagement**: 2 points, 2 comments — early
- **Revenue Data**: None disclosed; solo founder; "vibe coded" in first production deployment
- **Boring Business Score**: 5
- **Target Industry**: Oil & gas (Permian Basin safety managers)
- **Core Value Prop**: Replaces clipboard/Excel for safety managers — offline audits, hot work permits, OSHA 300 log automation. AI suggests OSHA codes from incident descriptions; human must approve every classification.
- **Gap/Opportunity**: Safety managers in oil & gas are running paper-and-clipboard workflows. OSHA 300 logs are still done in spreadsheets at most small operators. Fines for non-compliance are massive ($15K+ per violation). Existing compliance software is enterprise-grade and expensive. The Permian Basin alone has hundreds of small E&P and service companies.
- **Our Angle**: The "AI suggests, human approves" model is exactly right for regulated industries. If BasinCheck doesn't gain traction, the same pattern applies to: OSHA compliance for construction (more workers, more incidents, broader market), DOT compliance for trucking fleets, or food safety compliance (HACCP) for restaurants and food manufacturers.
- **LTD Potential**: 4

---

## Pest Control Commission Tracking for D2D Sales Teams (dashp — $100K ARR)

- **Source**: https://www.starterstory.com/stories/dashp
- **Additional Links**: https://dashp.io
- **Platform**: Starter Story / Indie Hackers ecosystem
- **Type**: Revenue milestone ($100K ARR)
- **Engagement**: Starter Story feature
- **Revenue Data**: $100K ARR, solo founder, no employees. 3+ years in market.
- **Boring Business Score**: 5
- **Target Industry**: Pest control (specifically companies using door-to-door sales)
- **Core Value Prop**: Commission management, performance tracking, and communication for pest control D2D sales teams. Solves "pay anxiety" for commission-only salespeople who knock doors 10+ hours/day and can't see their real-time earnings.
- **Gap/Opportunity**: Pest control D2D sales teams were running on spreadsheets and emails. No existing software addressed the 3-party structure: owners (want reporting), sales managers (want team visibility), salespeople (want real-time pay). Key insight: the same "pay anxiety" problem + D2D sales structure exists in solar, roofing, home security, pest control, and alarms. Cross-vertical expansion possible.
- **Our Angle**: D2D commission tracking is a universal pain for any industry with door-to-door sales reps. Build the same tool for solar (much larger market, same D2D structure). Or add financial planning features to dashp's model: "you need X more deals to hit your savings goal" to deepen salesperson stickiness.
- **LTD Potential**: 4

---

## CNC Shop Quoting Software (Isonq — local, offline)

- **Source**: https://news.ycombinator.com/item?id=48012600
- **Additional Links**: https://isonq.com
- **Platform**: HN
- **Type**: Show HN (May 2026)
- **Engagement**: 2 points, 1 comment — very early
- **Revenue Data**: "Live pilot at a Colorado CNC shop, v7.0.3 in production" — paying customer
- **Boring Business Score**: 5
- **Target Industry**: CNC machining shops (manufacturing)
- **Core Value Prop**: Reads PDF, DXF, DWG, and STEP files → produces priced quotes. Nothing leaves the machine (runs on local workstation). Reads 2D drawing + 3D model side-by-side. Auto-populates quote from geometry. Built with Rust + Tauri + Ollama (local LLM).
- **Gap/Opportunity**: CNC shops are quoting from PDFs manually, building Excel spreadsheets by hand. The "no per-drawing fees, no uploads" model addresses a real objection from manufacturing (IP sensitivity — they don't want files leaving their network). Many small job shops (5–50 employees) need this but can't afford enterprise quoting software ($200–500/month). v7.0.3 means serious iteration.
- **Our Angle**: The local/offline angle is a differentiator vs. cloud-based quoting tools. If Isonq stays niche/local, there's room for a hosted version at $99–199/month for shops with less IP sensitivity, with integrations to popular shop management software (ProShop, JobBOSS).
- **LTD Potential**: 3 (niche but very specific; manufacturing shops have budget if ROI is clear)

---

## Gardener / Trades Agentic CRM (Emerging Pattern)

- **Source**: https://news.ycombinator.com/item?id=47784724
- **Additional Links**: https://github.com/mjsweet/intake-api
- **Platform**: HN
- **Type**: Ask HN thread (OpenClaw/NanoClaw users, Apr 2026)
- **Engagement**: Active thread, multiple replies
- **Revenue Data**: Individual tradesperson using Claude + MCPs for their own business; mentions high conversion on AI-generated proposals
- **Boring Business Score**: 4
- **Target Industry**: Maintenance gardening, landscaping, small trades (generalizes)
- **Core Value Prop**: AI-powered proposal generation for tradespeople: takes job site photos → Claude analyzes → generates 14–32 page PDF proposal with terms, pricing, cover page. Routes work orders from real estate agents via Gmail MCP. Invoices via Xero MCP. All managed from phone in the truck.
- **Gap/Opportunity**: This tradesperson built their own tool but it's brittle DIY. The need is real: tradespeople spend evenings on admin instead of with family. No "agentic CRM" exists for this workflow. The 20-minute proposal vs. 3-hour manual equivalent is a clear ROI story. The market is every sole-trader maintenance gardener, landscaper, pest inspector, pool tech, etc.
- **Our Angle**: Productize this exact workflow as a vertical SaaS for maintenance gardeners / landscapers specifically. Photo → AI analysis → professional PDF proposal → Xero invoice. Mobile-first, voice-first. No learning curve. $79/month beats the $3,000/year they currently spend on admin time.
- **LTD Potential**: 4

---

## Cliniko → QuickBooks Invoice Sync (Invoice Funnel — micro integration)

- **Source**: https://news.ycombinator.com/item?id=50512735
- **Additional Links**: https://invoice-funnel.com — https://sandbox.invoice-funnel.com
- **Platform**: HN
- **Type**: Show HN (Nov 2026, very recent)
- **Engagement**: 2 points, 0 comments
- **Revenue Data**: None disclosed; free tier + paid; solo founder
- **Boring Business Score**: 4
- **Target Industry**: Small medical/allied health practices using Cliniko
- **Core Value Prop**: Automatically syncs invoices from Cliniko (practice management) to QuickBooks (accounting). Saves 30–60 min/day of manual export/import for small practices.
- **Gap/Opportunity**: Cliniko has ~15K practices using it (physios, chiros, psychologists, allied health). None of these have native QuickBooks sync. Founder wants to expand to other practice management software with the same QuickBooks gap. This "glue" niche is repeatable: any two B2B SaaS tools without native integration = opportunity.
- **Our Angle**: Build a broader "Cliniko sync hub" covering QuickBooks, Xero, and MYOB (all popular in AU/NZ/UK where Cliniko dominates). Then expand to other allied health practice management tools (Nookal, PowerDiary, Halaxy). The pattern: pick a vertical-specific tool → build accounting integrations it's missing → charge $29/month per practice.
- **LTD Potential**: 4

---

## Key Themes & Market Signals (2026-12-01)

### What's hot right now on HN/IH for boring SaaS:
1. **Post-LSA/Google Ads integration** — service businesses spending on LSA but can't track real ROAS inside their CRM. This gap is explicitly named in the Crewbird thread.
2. **Trade-specific dispatch for underserved single-trades** — Lockin ($30K MRR for locksmiths alone) proves the template works. Next candidates: garage door, chimney, mobile tire, glass repair.
3. **AI proposal generation for field tradespeople** — the gardener thread and Clawbolt both point to the same underserved use case. No polished product exists yet.
4. **Micro-food production management** — 577 HN upvotes for Craftplan (open source) = enormous suppressed demand for a hosted SaaS version.
5. **Field inspection mobile apps** — quantitatively validated via 39K complaint analysis. Clear price point ($29/seat). No dominant micro-SaaS yet.
6. **Automated post-job follow-up / review collection for trades** — CraftBoop shows the market; SMS-first version is the gap.
7. **Small operator rental equipment** — Rentman at $20M ARR shows the vertical SaaS model works for equipment rental. Party/event rental is the underserved downmarket.
