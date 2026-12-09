# HN & Indie Hackers Scan — 2026-12-09

## Summary
Today's scan reveals a strong and consistent theme: AI-powered voice/call handling for trades and home services is heating up fast, with multiple indie founders launching near-simultaneously. Beyond the AI angle, genuine gaps persist in pool service management, dental front desk automation, oil & gas compliance, and funeral home SaaS — all with real paying customers and low competition. The pest control vertical was validated by a remarkable 448-point HN thread from a founder who literally became a technician to understand the domain.

---

## AI Missed-Call / Voice Receptionist for Trades (Multi-Player Signal)

- **Source**: https://news.ycombinator.com/item?id=47138087 (Conduit AI)
- **Additional Links**:
  - https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HfU7QyKGE (KraftunAI)
  - https://www.indiehackers.com/post/i-built-an-ai-receptionist-for-hvac-and-plumbing-companies-you-can-call-it-right-now-xbiUAuPUWl8V8U4sCGmf (OneClickBuddy)
  - https://news.ycombinator.com/item?id=48580402 (Dolfyn AI)
  - https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfWH0FFtY3gE
- **Platform**: HN + Indie Hackers
- **Type**: Multiple Show HN / IH Launch posts
- **Engagement**: Multiple concurrent launches; AI receptionist IH post shows live callable demo numbers; Dolfyn has paying clients
- **Revenue Data**: AI Voice SaaS/agency playbook targets $300–800 MRR per client; $1–2K setup fee; ~80% margin
- **Boring Business Score**: 5
- **Target Industry**: HVAC, plumbing, electrical, roofing, dental offices, cleaning services
- **Core Value Prop**: 80% of callers won't leave voicemail — they call a competitor. AI voice agent answers 24/7, captures lead, routes to CRM
- **Gap/Opportunity**: Market is fragmented — many single-use "just answer the call" tools. The real gap is post-call workflow: feeding the lead into the CRM, triggering dispatch, booking the job automatically. Dolfyn is trying to own this but is very early. Most competitors stop at answering.
- **Our Angle**: Build the full "call-to-dispatch" workflow for a single vertical (e.g., HVAC only or plumbing only) with deep integration into Jobber/ServiceTitan/Housecall Pro. Charge flat $500/mo rather than per-minute metering.
- **LTD Potential**: 3 — recurring value high, but clients would want SLA guarantees; LTD works for smaller shops

---

## WorkWing — Field Service Software with Per-Job Pricing

- **Source**: https://news.ycombinator.com/item?id=50807654
- **Platform**: HN
- **Type**: Show HN (very recent — "1 hour ago" at time of scan)
- **Engagement**: Just posted; active
- **Revenue Data**: Not disclosed; product live at workwing.io
- **Boring Business Score**: 5
- **Target Industry**: Any field service business (ISP, telecoms, trades, maintenance)
- **Core Value Prop**: Per-job pricing (not per-user), offline mobile app, webhooks/API for existing system integration, customizable field names, skills/certifications locking jobs
- **Gap/Opportunity**: Most FSM software is priced per technician, which penalizes growth. Per-job pricing is a genuine differentiator. The API-first approach ("talks to your existing systems") solves the integration complaint that shows up as a top pain point in IH's 39k complaint analysis.
- **Our Angle**: Similar concept but focused on a single vertical with deeper vertical-specific features (e.g., HVAC-specific forms, warranty tracking, supply-house integration)
- **LTD Potential**: 4 — per-job model maps well to LTD math; small shops would readily pay upfront

---

## Crewbird — Field Service CRM with Google LSA Integration

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Platform**: HN (Ask HN: What are you working on? Nov 2026)
- **Type**: Ask HN comment thread
- **Engagement**: Strong responses; multiple commenters asking for newsletter signups, confirming widespread pain
- **Revenue Data**: Dad's carpet cleaning company approaching 3x ROAS; product is getcrewbird.com
- **Boring Business Score**: 5
- **Target Industry**: Carpet cleaning, field service, home services generally
- **Core Value Prop**: FSM + CRM with native Google Local Service Ads integration. Existing SaaS CRMs have poor Google Ads API integration; dedicated Google LSA-to-CRM tracking is unique
- **Gap/Opportunity**: Google LSA is now the dominant lead source for home service businesses, but no FSM tool tracks LSA spend to closed job ROAS natively. This is a real and growing gap.
- **Our Angle**: Narrow even further — build the Google LSA analytics + FSM wedge specifically for cleaning companies. The founder noted his old CRM was a discontinued Windows desktop app, which means there are thousands of orphaned customers needing a modern replacement.
- **LTD Potential**: 4 — clear ROI story, easy to show payback; LTD at $500–700 makes sense

---

## Pest Control Vertical SaaS / Tech-Enabled Operator

- **Source**: https://news.ycombinator.com/item?id=47509571
- **Platform**: HN
- **Type**: HN comment (448 points — highest engagement of all items scanned today)
- **Engagement**: 448 points, 182 comments — exceptional for a trades-industry post
- **Revenue Data**: One commenter already running pest control SaaS at $2M ARR. Incumbent SaaS is "decent, cheap, and ubiquitous." Pest control SaaS market confirmed viable.
- **Boring Business Score**: 5
- **Target Industry**: Pest control ($60B+ market, ~60% consolidated but fragile)
- **Core Value Prop**: The OP took a technician job, concluded SaaS alone won't win, but identified real gaps: hands-free CRM data entry, smart scheduling/dispatch, upsell automation, exam training tools
- **Gap/Opportunity**: The incumbent VSaaS is cheap and ubiquitous but hasn't had meaningful innovation. Opportunity is narrow AI features bolted onto existing workflows: voice-to-CRM data entry while driving, automated smart-trap data, compliance certificate automation for operator licensing
- **Our Angle**: "AI layer for pest control SaaS" — a lightweight add-on to FieldRoutes/PestPac that adds voice logging, automated upsell triggers, and smart scheduling. Sell to the 40% of independent operators not on ServiceTitan.
- **LTD Potential**: 3 — compliance/recurring nature means monthly is better; LTD viable as wedge for smaller operators

---

## Zirco.ai — Dental Front Desk AI (Insurance Verification + Scheduling)

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Platform**: HN
- **Type**: HN post (beta, 30+ discovery calls completed)
- **Engagement**: 3 comments; product live (with website issues)
- **Revenue Data**: Beta stage; discovery validated with 30+ dental practices
- **Boring Business Score**: 5
- **Target Industry**: Dental offices
- **Core Value Prop**: Automates dental front desk: insurance verification via browser automation (Playwright against 10+ carrier portals), inbound call scheduling (Vapi voice AI), SMS/email reminders — all integrated with Dentrix/Open Dental/Eaglesoft
- **Gap/Opportunity**: Dental front desk staff costs $40–50K/year with 40% annual turnover. Insurance verification alone takes 2–3 hours/day per practice. No existing tool handles the full workflow end-to-end at under $500/mo. HIPAA compliance from day one is a real moat.
- **Our Angle**: Focus purely on insurance verification automation as the wedge — this is the highest-pain, most time-consuming task. Charge $299/mo per practice, upsell to full front desk AI. Stack is validated (Playwright + Availity + Vapi).
- **LTD Potential**: 3 — HIPAA compliance and PHI handling make perpetual access tricky; better as annual subscription

---

## BarBrain — Inventory Management for Bars/Restaurants at €50K MRR

- **Source**: https://www.indiehackers.com/post/we-went-from-knocking-on-bar-doors-to-50k-mrr-heres-what-we-learned-selling-software-to-an-industry-that-hates-software-DsJJD4Fb7QWH0Rm0VtWq
- **Platform**: Indie Hackers
- **Type**: Revenue milestone / Founder story
- **Engagement**: Major IH post; detailed case study
- **Revenue Data**: €50K MRR, 1,000+ paying businesses, team of 10, CAC ~€140, payback under 4 months, pricing €52/mo
- **Boring Business Score**: 5
- **Target Industry**: Bars and restaurants (DACH region primarily)
- **Core Value Prop**: Bar inventory management with self-setup menus, tasks, supplier links; solves churn via high setup investment (once set up, almost no one leaves)
- **Gap/Opportunity**: No dominant US equivalent at this price point for independent bars. Toast and Square handle POS/payments but not deep inventory management for liquor. BarBrain's model works in EU; North American bar market is bigger and even more fragmented.
- **Our Angle**: Build US-focused version with integrations to common US POS systems (Toast, Square). Target bar owners via local bartending/hospitality Facebook groups (same channels BarBrain used in DACH).
- **LTD Potential**: 4 — restaurants/bars have clear ROI on waste reduction; LTD at $500–800 would convert well on AppSumo

---

## Pool Service Scheduling / Route Dispatch SaaS (Multi-Player Signal)

- **Source**: https://www.reddit.com/r/microsaas/comments/1rqis3e/0_to_7700_mrr_in_25_months_working_after_hours/ (Pool dispatch SaaS, $7,700 MRR in 2.5 months)
- **Additional Links**:
  - https://deweyiq.com (DeweyIQ — route + chemistry + billing)
  - https://www.aaronmolina.me/projects/poolpuma/ (PoolPuma — Bun+Hono+SwiftUI, July 2026)
  - https://www.poolbosspro.com/pool-scheduling-software (PoolBossPro — from $59/mo)
- **Platform**: Reddit / Independent products
- **Type**: Revenue milestone + multiple product launches
- **Engagement**: $7,700 MRR in 2.5 months is exceptional validation; multiple independent builders converging on same niche
- **Revenue Data**: Reddit post: $7,700 MRR in ~2.5 months. PoolBossPro live at $59/mo. DeweyIQ live. PoolPuma built July 2026.
- **Boring Business Score**: 5
- **Target Industry**: Pool service companies (1–5 person route-based operations)
- **Core Value Prop**: Replace paper routes + text dispatching + spreadsheet reconciliation with integrated routing, chemistry logging, proof photos, billing
- **Gap/Opportunity**: Market validation is strong (multiple builders all landing customers). The gap is better water chemistry intelligence + AI route optimization + customer-facing portal with chemistry history. The founder who hit $7,700 MRR did it by identifying these businesses manually dispatching over text — that's the pain point.
- **Our Angle**: Focus on the water chemistry AI angle — predictive "your pool will turn green before Friday" alerts. This is a stickier hook than generic scheduling. Bundle with automated customer service reports sent after each visit.
- **LTD Potential**: 5 — pool season is real but software value is year-round; LTD at $299 for single-route operators would convert extremely well

---

## BasinCheck — Oil & Gas Safety Compliance SaaS

- **Source**: https://www.indiehackers.com/post/i-built-a-simple-safety-audit-tool-for-oil-gas-contractors-then-realized-my-main-competitor-is-excel-KhuDWyAtE6bStqAHISRb
- **Additional Links**: https://www.indiehackers.com/product/basincheck
- **Platform**: Indie Hackers
- **Type**: IH Launch + Revenue milestone
- **Engagement**: Detailed IH case study; verified Stripe revenue
- **Revenue Data**: Stripe-verified: $1.8K MRR Feb 2026, $2.2K Sep 2026, $1.7K Oct 2026, $860K Nov 2026 (some churn/fluctuation). One 6-month pilot customer confirmed.
- **Boring Business Score**: 5
- **Target Industry**: Oil & gas contractors, Permian Basin SMBs
- **Core Value Prop**: Mobile safety audit app with flat-rate unlimited-user pricing, audit-ready exports for OSHA inspections, real-time field crew compliance visibility
- **Gap/Opportunity**: Main competitor is Excel + paper binders. Enterprise EHS tools cost $500+/month, are built for large corps, and charge per seat. A $99–299/mo flat-rate tool for SMB oil & gas contractors is wide open. The "OSHA shows up → click Export" value prop is extremely concrete.
- **Our Angle**: Expand beyond Permian Basin to other high-concentration oilfield regions (Bakken, Eagle Ford, Marcellus). Add AI-generated pre-inspection reports and automatic OSHA 300 log. Compliance SaaS historically has very low churn.
- **LTD Potential**: 4 — compliance is recurring by nature; LTD viable but need to price for 2–3 year payback

---

## Conkoa AI — Voice-First Coordination for Construction

- **Source**: https://news.ycombinator.com/item?id=47325824
- **Platform**: HN
- **Type**: Show HN
- **Engagement**: 4 points, 1 substantive comment from industry expert (switchboard.audio) validating timing
- **Revenue Data**: "Dozens of companies across the construction trades" using it; product live
- **Boring Business Score**: 5
- **Target Industry**: Construction trades (general contractors, specialty subs)
- **Core Value Prop**: Voice-first team communication for field workers who can't type. Integrates with Procore. Auto-transcribes + translates Spanish-to-English. Voice-logs hours, work orders, and project data.
- **Gap/Opportunity**: Slack doesn't work for construction. Field workers are on ladders, in heavy equipment, wearing gloves. The voice-first + multilingual angle (Spanish crews + English PMs) is a real workflow pain not addressed by Procore or Buildertrend natively.
- **Our Angle**: Focus purely on the Spanish-English language bridge problem for construction crews. This is the most acute pain — it's a safety and compliance issue, not just a convenience issue. Market to Hispanic-majority subcontractors.
- **LTD Potential**: 3 — Procore integration dependency limits LTD model; better as usage-based

---

## UK Trades Compliance SaaS — £2K MRR, 60 Customers

- **Source**: https://www.blackhatworld.com/seo/2k-mrr-in-4-months-selling-compliance-software-to-a-niche-most-people-would-scroll-past.1816384/
- **Platform**: BlackHatWorld (crosspost signal)
- **Type**: Revenue milestone case study
- **Engagement**: Detailed 2K-word case study; author won't name the niche
- **Revenue Data**: £2K MRR, 60 paying customers, pricing £19–99/mo + LTD deals, 4 months in, low churn
- **Boring Business Score**: 5
- **Target Industry**: UK trades compliance (electrical, gas, roofing certificates — author won't name specific sub-niche)
- **Core Value Prop**: Compliance SaaS for contractors who must issue legal certificates to operate. Demand is mandatory not optional — they pay because they have to.
- **Gap/Opportunity**: The key insight from the author: "boring legal/regulatory obligations beat shiny consumer wants by a long way." Same compliance certificate model exists in US trades (HVAC 608 certifications, electrical licensing, gas line work). No focused micro-SaaS addresses US contractor compliance certificates.
- **Our Angle**: Clone the model for US HVAC contractors — EPA 608 certification tracking, work permit documentation, state licensing compliance. Bundle with automated renewal reminders. Build for HVAC first, then expand to plumbing and electrical.
- **LTD Potential**: 5 — mandatory compliance + legal obligation = perfect LTD candidate; customers pay once to "own" compliance forever

---

## Funeral Home Arrangement SaaS (Empathy Arrangements / 1Director)

- **Source**: https://spoken.md/episode/how-a-solo-founder-built-saas-selling-to-funeral-homes-1000775936891
- **Additional Links**:
  - https://techlist.ai/1director.com (1Director — $200K ARR, 3 employees)
  - https://www.wlad.me/blog/2026-11-05 (BoringBiz weekly roundup confirms funeral home SaaS growing)
- **Platform**: Podcast transcript / Product profiles
- **Type**: Founder interview
- **Engagement**: Episode 99 of Tech Founder Podcast; 40 paying locations
- **Revenue Data**: 40 locations at $149/mo = ~$6K MRR. 1Director: $200K ARR. Parting Pro: $2.5M revenue. Tukios: 10,000+ funeral homes, bootstrapped since 2010.
- **Boring Business Score**: 5
- **Target Industry**: Funeral homes (19,000 US locations, 85% family-owned, $20B industry)
- **Core Value Prop**: Replace paper 3-ring binders + legacy 1990s desktop software (Funeral Director's Assistant) with tablet-based arrangement conference tool, digital case management, cemetery/crematory integrations
- **Gap/Opportunity**: 85% family-owned, deeply fragmented, paper-based. Average spend on all software: $3,000/year. At $149/mo ($1,788/yr) a solo founder can undercut and still be profitable. Main competition is a 1990s Windows desktop app. Gross churn under 5% once installed (arrangement process is embedded in client-facing workflow).
- **Our Angle**: Build the "arrangement conference tablet" specifically — the moment the family is sitting at the funeral director's desk. This is the highest-value workflow and the clearest ROI (save 90 min per arrangement). Integrate with existing cemetery databases and obituary platforms.
- **LTD Potential**: 4 — high switching cost once set up; LTD at $999–1,500 per location would work for the owner-operator market

---

## HVAC Supply-House Warranty Credits Parser

- **Source**: https://news.ycombinator.com/item?id=50766762
- **Platform**: HN
- **Type**: Show HN (December 4, 2026 — very recent)
- **Engagement**: 2 points (early); hopscotchbuilt.com
- **Revenue Data**: None disclosed yet; free tool at launch
- **Boring Business Score**: 4
- **Target Industry**: HVAC contractors
- **Core Value Prop**: Client-side PDF/CSV parser for HVAC supply-house warranty credits. HVAC contractors receive warranty credit statements from distributors (Wesco, Ferguson, Johnstone) in PDF form and must manually reconcile them.
- **Gap/Opportunity**: HVAC warranty credit reconciliation is a pure administrative pain that most contractors handle manually. A tool that auto-parses PDFs from major supply houses and reconciles against jobs is a narrow but highly specific problem. Potential to expand into full HVAC back-office billing reconciliation.
- **Our Angle**: Build the full HVAC back-office reconciliation suite: warranty credits + parts invoices + job costing in one place. Charge $99/mo per company. The "client-side PDF" approach (no server, runs in browser) is a smart privacy play for HVAC financial data.
- **LTD Potential**: 4 — high friction problem worth solving once; LTD at $299–499 would convert

---

## Offline Calculators for Electricians (iOS App)

- **Source**: https://news.ycombinator.com/item?id=50762439
- **Platform**: HN
- **Type**: Show HN (December 4, 2026 — same week)
- **Engagement**: 2 points; renegadecitizen.app
- **Revenue Data**: Free web + paid iOS app; revenue not disclosed
- **Boring Business Score**: 4
- **Target Industry**: Electricians, electrical contractors
- **Core Value Prop**: Offline-capable electrical calculation tools (wire sizing, circuit load, conduit fill) for electricians who work in basements and job sites without cell service
- **Gap/Opportunity**: Electrical code calculations are required by NEC and are done repeatedly on job sites. Existing apps are either built by incumbents (expensive) or generic calculators. An offline-first, NEC-updated, subscription calculator app for electricians has strong recurring value at $5–15/mo.
- **Our Angle**: Expand from calculators to a broader "electrician job site toolkit" — NEC code lookup, inspection checklist, permit documentation, wire labeling printer integration. The offline-first constraint is a real differentiator on job sites.
- **LTD Potential**: 5 — perfect LTD candidate; electricians use the same calculations for years; $49–79 LTD would work extremely well on AppSumo

---

## Operator — Growth Platform for Home Service Businesses ($15K MRR)

- **Source**: https://www.indiehackers.com/product/operator
- **Platform**: Indie Hackers
- **Type**: IH Product Page (self-reported)
- **Engagement**: Active product; $15K MRR self-reported Sep 2026
- **Revenue Data**: $15K MRR self-reported (Sep 2026), started Sep 2025, solo founder
- **Boring Business Score**: 5
- **Target Industry**: Home service businesses (construction & home services)
- **Core Value Prop**: "Growth platform" for home service businesses — likely combines lead management, marketing automation, review generation, and repeat booking for cleaning/HVAC/etc.
- **Gap/Opportunity**: $15K MRR in 12 months by a solo founder confirms strong PMF. The market for home service business growth tools (review automation, repeat booking, referral programs) is large and underserved. This is validation that the category is real.
- **Our Angle**: Narrow specifically to review generation + reputation management for home service contractors. The founder of ProfileGuard (also IH-verified) is doing $250–850 MRR just monitoring contractor Google Business profiles — there is a clear revenue floor in this niche.
- **LTD Potential**: 4 — high perceived value for local service businesses; LTD at $197 would work

---

*Total ideas: 13 distinct opportunities identified. Strongest signals today: dental front desk AI, pool service SaaS (confirmed multi-player $7.7K MRR), and UK-style trades compliance for US market. The "per-job pricing" angle in field service software is a genuine differentiator vs. per-seat incumbents.*
