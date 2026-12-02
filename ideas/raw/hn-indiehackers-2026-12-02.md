# HN & Indie Hackers Research — 2026-12-02

Scanned HN Show/Ask HN posts and Indie Hackers for boring-business SaaS signals. Focused on validated products with real revenue in unsexy industries (trades, field service, cleaning, dental, property management, home services).

---

## HVAC Maintenance Plan Management (Breezy case study)

- **Source**: https://www.silasreinagel.com/product/software-engineering/saas/vertical-saas/founding-engineer/2023/11/15/breezy-0-to-250k-arr-owning-the-manual-workflow/
- **Additional Links**: https://www.indiehackers.com/post/should-i-just-create-a-boring-b2b-saas-b6181991c0
- **Platform**: Indie Hackers / external case study
- **Type**: Revenue case study / founder deep-dive
- **Engagement**: High — extensively cited in IH and SaaS communities
- **Revenue Data**: $0 → $250K ARR in 9 months (Breezy, solo founding engineer)
- **Boring Business Score**: 5/5
- **Target Industry**: HVAC field service businesses
- **Core Value Prop**: Properly codified maintenance plan management — multi-axis state machine tracking payment, scheduling, enrollment, and renewal simultaneously. HVAC shops were running this on spreadsheets. The moat is correctly specifying the manual workflow nobody else has modeled (grandfather pricing, prorations, renewal cliffs, partial payments).
- **Gap/Opportunity**: The article is explicit: generic CRM dashboards don't solve HVAC-specific operational workflows. The spec requires sitting with actual HVAC operators. At 2,300+ active maintenance plans by month 9, this was core infrastructure — not a side feature. The gap: most competitors copy generic features; nobody owns the painful domain-specific workflows.
- **Our Angle**: Build a focused "maintenance plan management + renewal automation" module as a standalone vertical SaaS for HVAC operators who already use Jobber/ServiceTitan but hate how those tools handle maintenance plan renewal queues. Price at $99-149/mo vs ServiceTitan's $1,000+/mo.
- **LTD Potential**: 3/5 (B2B SaaS for HVAC — LTD viable at right price point, recurring model preferred)

---

## Crewbird — Field Service Management + Google LSA Integration

- **Source**: https://news.ycombinator.com/item?id=50418273
- **Additional Links**: https://getcrewbird.com/
- **Platform**: HN
- **Type**: Ask HN "What are you working on?" — November 2026
- **Engagement**: 4+ positive replies, strong validation from someone building a similar internal tool
- **Revenue Data**: Pre-revenue (beta, laid-off founder building for his dad's carpet cleaning business)
- **Boring Business Score**: 5/5
- **Target Industry**: Home services / carpet cleaning / field service with Google Local Service Ads
- **Core Value Prop**: CRM + FSM built specifically around Google LSA — tracks ROAS at the job level, integrates with Google Ads API (which existing SaaS CRMs don't do well). Dad's business approaching 3x ROAS after implementation.
- **Gap/Opportunity**: The key insight: Google LSA is now the dominant lead source for home services, but no existing CRM closes the loop from LSA lead → job → invoice → actual ROAS tracking. ServiceTitan/Housecall Pro don't have this. The commenter noted the gap between full ERP and spreadsheet is "absolutely abysmal" and that fleet + field crew + procurement tracking is "soul crushing."
- **Our Angle**: Build the Google LSA ↔ job management loop as the core wedge — simple CRM that answers "which ad spend led to which completed job and what was the margin?" Target carpet cleaning, pressure washing, lawn care, HVAC — all heavy Google LSA users. Price: $79-129/mo.
- **LTD Potential**: 4/5 (clear ROI story, easy to price as LTD)

---

## AI Front Desk for Dental Practices (Zirco.ai)

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Additional Links**: https://zircoai.vercel.app/
- **Platform**: HN
- **Type**: Show HN — March 2026
- **Engagement**: 3 comments, niche but high intent
- **Revenue Data**: Beta / pre-revenue (30+ dental practices interviewed for discovery)
- **Boring Business Score**: 5/5
- **Target Industry**: Dental practices
- **Core Value Prop**: AI that handles the full front desk workflow: inbound voice calls (via Vapi), insurance verification (Playwright automation for carrier portals + Availity API), appointment booking into Dentrix/Open Dental/Eaglesoft, SMS/email reminders. Targets the $40-50K/yr front desk employee with 40% annual turnover.
- **Gap/Opportunity**: Insurance verification is the killer feature — 2-3 hours/day manually logging into 10+ carrier portals with different data formats. No other tool does this end-to-end. The founder's technical approach (Playwright + Availity) is non-trivial to replicate. HIPAA compliance baked in from day one (row-level security, BAAs, audit logging).
- **Our Angle**: Focus on the insurance verification automation as the wedge — this is the highest-pain daily task. Build a standalone "insurance verification bot" that integrates with existing dental practice management software at $199-299/mo. Expand to full front desk later.
- **LTD Potential**: 3/5 (HIPAA compliance makes LTD model harder; MRR preferred)

---

## Operator — Growth Platform for Home Service Businesses

- **Source**: https://www.indiehackers.com/product/operator
- **Platform**: Indie Hackers
- **Type**: Product revenue milestone
- **Engagement**: Listed product page
- **Revenue Data**: $15,000/mo MRR (self-reported, September 2026) — solo founder, started Sep 2025
- **Boring Business Score**: 5/5
- **Target Industry**: Home service businesses (construction & home services)
- **Core Value Prop**: "Growth platform for home service businesses" — exact feature set not fully visible, but hitting $15K/mo as a solo founder in ~12 months is strong signal
- **Gap/Opportunity**: The fact that this reached $15K/mo in 12 months as a solo founder confirms high willingness-to-pay in home services. The market wants a growth platform (leads, conversions, reviews, repeat bookings) rather than just scheduling.
- **Our Angle**: Study what Operator does and find adjacent angles — specifically the "growth" side (review generation, re-booking automation, referral programs) which is underbuilt in existing FSM tools.
- **LTD Potential**: 4/5

---

## HandyPay — Deposits & Payment Recovery for Service Businesses

- **Source**: https://www.indiehackers.com/post/the-boring-way-we-reached-1k-mrr-in-less-than-60-days-61739ba3d9
- **Platform**: Indie Hackers
- **Type**: Revenue milestone post — January 2026
- **Engagement**: Listed milestone post
- **Revenue Data**: $1K MRR in under 60 days via direct outreach to spas/salons/service businesses. Pricing: $59/mo.
- **Boring Business Score**: 4/5
- **Target Industry**: Spas, salons, service businesses (plumbers, HVAC, cleaners)
- **Core Value Prop**: Simple way to collect deposits and reduce no-shows. No ads, no funnels — direct conversations with business owners. Solving: "How do you handle deposits? What happens when customers don't show up?"
- **Gap/Opportunity**: Reached $1K MRR in 60 days using just direct outreach proves the pain is immediate and ROI is obvious. The validation method itself (walk in and set them up on the spot) is the acquisition playbook.
- **Our Angle**: Build a "no-show reduction + deposit collection" SaaS specifically for trades and home services at $49-79/mo. Differentiate by integrating with common schedulers (Jobber, Housecall Pro, Google Calendar) for automated deposit requests at booking time.
- **LTD Potential**: 5/5 (clear one-time value, easy LTD pitch)

---

## AI Phone Receptionist for Tradespeople (KraftunAI)

- **Source**: https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HfU7QyKGE
- **Additional Links**: https://www.indiehackers.com/post/have-you-ever-considered-the-cost-of-a-missed-call-Gz8o6TACneZSANbWf63A (Cira), https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfHOFFtY3gE (AI Voice playbook)
- **Platform**: Indie Hackers
- **Type**: Product launch / first customers post — May 2026
- **Engagement**: Multiple concurrent launches in this category, strong community engagement
- **Revenue Data**: KraftunAI: early customers. Cira: $59/mo, capturing early market. AI Voice playbook article: $300-800/mo per client, 80% margins, $1-2K setup fee. Vertical AI receptionist/booking tools reportedly at $179K MRR total (data aggregated by IH member).
- **Boring Business Score**: 5/5
- **Target Industry**: Plumbers, roofers, electricians, HVAC, cleaning companies, landscapers
- **Core Value Prop**: Answer every call 24/7, book appointments into Google Calendar, send call summaries. Prevents missed calls = missed revenue. Industry data: contractors lose $45K-120K/year to missed calls. Over 80% of home service businesses don't answer their phone (validated by cold calling).
- **Gap/Opportunity**: Market is real and validated with multiple indie founders hitting revenue. The gap is the "demo call" tactic — letting prospects call a live number and experience it themselves converts skeptical tradespeople. No single dominant winner yet. Cira's insight: start at $59/mo (vs HighLevel white-label at $200+/mo) and do white-glove onboarding.
- **Our Angle**: Build a narrowly focused "missed call AI + automatic callback + booking" for a single trade vertical (e.g., HVAC or plumbing) with deep integrations into their existing scheduling tools. Differentiate with trade-specific scripts and industry knowledge baked in.
- **LTD Potential**: 4/5

---

## CraftBoop — Automated Follow-Ups for Service Businesses

- **Source**: https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39
- **Platform**: Indie Hackers
- **Type**: Product launch — April 2026
- **Engagement**: Community launch post, positive feedback
- **Revenue Data**: Early — a few users at $29/mo, 14-day free trial. Very early stage.
- **Boring Business Score**: 4/5
- **Target Industry**: Plumbers, HVAC, cleaners, painters, landscapers
- **Core Value Prop**: After each job, automated 5-email sequence: thank you → review request → check-in → rebooking reminder → referral request. Service businesses do great work but never ask for reviews or referrals — it all falls through the cracks.
- **Gap/Opportunity**: The specific sequence (thank you → review → rebook → referral) maps directly to the revenue levers service businesses care about but don't act on. Existing tools (Jobber, Housecall Pro) have basic follow-ups but not automated multi-step sequences with the right timing. Market also confirmed by IH comment: "Free tools attract contractors who like doing paperwork themselves... most plumbers and HVAC owners want the follow-up handled."
- **Our Angle**: Build a "post-job automation engine" that integrates with Jobber/HousecallPro/ServiceTitan job completion webhooks to trigger the sequence automatically. Zero manual work from the contractor. Price at $49/mo with a "gets you 1 extra review per week" value pitch.
- **LTD Potential**: 5/5

---

## Lightweight Quoting/Invoicing for Solo Tradespeople (Gap vs ServiceTitan)

- **Source**: https://www.indiehackers.com/post/70-of-smbs-cancelled-a-saas-over-price-this-year-5-products-to-disrupt-3-demands-to-build-80e6a2941f
- **Additional Links**: https://www.indiehackers.com/post/help-me-pick-3-micro-saas-ideas-for-underserved-niches-which-would-you-pay-for-5b0c370d3b (SoloBid validation), https://www.indiehackers.com/post/launched-instabid-solo-multi-tenant-saas-for-service-contractors-here-is-whats-in-it-DAo4lRgyKwrwVAOnqWHJ (InstaBid), https://www.indiehackers.com/post/launching-an-easy-quote-estimate-invoicing-tool-SnQGTbuNtRRURREZ1qpC (SpeedBill, Nov 30 2026)
- **Platform**: Indie Hackers / HN
- **Type**: Market validation data + multiple concurrent launches
- **Engagement**: Reddit thread with 3,536 upvotes, 314 comments on payment-reminder SaaS for tradespeople at $29-49/mo; multiple concurrent indie launches in this space
- **Revenue Data**: IH data point: Reddit-validated payment-reminder SaaS for tradespeople hit $14,000/month. ServiceTitan costs $1,000+/mo — solo tradespeople are priced out. Jobber $50-150/mo. SoloBid (pre-launch) got 8 signups vs 3 for RentReady and 1 for CleanRoute, confirming quoting is the top pain. SpeedBill just launched Nov 30 2026.
- **Boring Business Score**: 5/5
- **Target Industry**: Solo electricians, plumbers, HVAC techs, handymen (1-5 person shops)
- **Core Value Prop**: Send a professional estimate from your phone in under 60 seconds, customer accepts with one tap, auto-converts to invoice. Everything in mobile browser — no app download. This is the gap between "napkin math" and Jobber.
- **Gap/Opportunity**: The gap is explicitly confirmed by multiple data sources: 600K+ US solo/micro contractors are priced out of ServiceTitan ($1,000+/mo) and don't need Jobber's crew management features. Want: mobile-first quoting → customer acceptance → invoice → payment. Market is proven (multiple products launching). Differentiation needed on: (1) speed of quote creation, (2) customer-facing experience, (3) price.
- **Our Angle**: Build the fastest mobile quoting tool for solo tradespeople — focused exclusively on the quote→accept→invoice→pay loop. Integrate with Stripe for instant payment links. Price at $19/mo (below Jobber's floor). Add AI-assisted line items from a price list as the AI differentiator.
- **LTD Potential**: 5/5 (perfect LTD candidate — obvious one-time value, $59-99 LTD easily justified)

---

## ZenMaid Model — Vertical Cleaning Business SaaS

- **Source**: https://www.indiehackers.com/post/tech/from-a-cleaning-side-hustle-to-a-3m-yr-saas-for-cleaning-services-suhsqkDZB1zIwRmXxrFm
- **Additional Links**: https://www.indiehackers.com/post/2020-in-review-0-to-100k-mrr-for-our-cleaning-saas-ecommerce-d53de6dde5 (Onedesk: $0 → $100K MRR for commercial cleaning)
- **Platform**: Indie Hackers
- **Type**: Founder interview / revenue milestone
- **Engagement**: Featured article on IH
- **Revenue Data**: ZenMaid: $3M/yr (bootstrapped, 2 founders, since 2013). Onedesk: $0 → $100K MRR in 2020 for commercial cleaning scheduling. Both prove the cleaning vertical is large and recurring.
- **Boring Business Score**: 5/5
- **Target Industry**: Residential maid services / commercial cleaning
- **Core Value Prop**: Scheduling software specifically for maid services — not generic field service tools. Deep domain specialization (cleaning-specific workflows: recurring jobs, cleaner assignments, customer communication, checklists).
- **Gap/Opportunity**: ZenMaid owns residential. Onedesk pivoted to commercial. The underserved wedge: **pool cleaning** (Splshly just launched Nov 2025 targeting this), **pressure washing**, **window cleaning** — all have specific chemical tracking / equipment checklists / seasonal patterns that generic FSM tools don't model well.
- **Our Angle**: Clone the ZenMaid model but for pool service businesses (40K+ pool service companies in the US). Pool service has: chemical readings (must track per visit), seasonal equipment winterization checklists, recurring routes. No dominant indie player (PoolBoss, Skimmer exist but are dated/expensive). Price: $49-99/mo.
- **LTD Potential**: 4/5

---

## Spectora Model — Niche Inspection/Certification Software

- **Source**: https://www.indiehackers.com/post/tech/hitting-30m-arr-with-the-first-product-he-built-oJ1E1ukp60M7OZZXl2AJ
- **Platform**: Indie Hackers
- **Type**: Founder interview — January 2026
- **Engagement**: Featured IH article
- **Revenue Data**: Spectora (home inspection software): $30M ARR in 2026, acquired at $110M valuation. Started 2017 by two brothers. Pure boring-business SaaS.
- **Boring Business Score**: 5/5
- **Target Industry**: Home inspection industry (but model applies to: pest inspection, roof inspection, elevator inspection, fire safety inspection, food service inspection)
- **Core Value Prop**: Spectora won by making mobile inspection reports beautiful and fast — inspectors could generate a full HTML report on-site instead of going home to do it in office. The key insight: inspectors hate paperwork; software that eliminates the post-job report session wins.
- **Gap/Opportunity**: The Spectora model (niche inspection software) can be replicated for adjacent verticals: **pest inspection reports**, **fire suppression system inspection**, **elevator/lift inspection**, **food service compliance inspection**. All have: regulatory requirements, mobile field work, mandatory reports, recurring inspections. None have a dominant Spectora-equivalent.
- **Our Angle**: Build Spectora-equivalent for pest inspection (30K+ PCOs in the US, all required to document inspections). Focus on mobile-first report generation with photos + regulatory compliance templates per state. Price: $79-129/mo.
- **LTD Potential**: 4/5

---

## Prelay — Weather-Based Work Planning for Outdoor Contractors

- **Source**: https://news.ycombinator.com/item?id=50341158
- **Platform**: HN
- **Type**: Show HN — November 2026
- **Engagement**: 2 points, 0 comments (very early/quiet launch)
- **Revenue Data**: Pre-revenue / early commercial launch
- **Boring Business Score**: 4/5
- **Target Industry**: Landscaping, roofing, outdoor contracting (12 trades, 62 weather-sensitive activities)
- **Core Value Prop**: Monitors contractor's upcoming job schedule across all sites, determines weather/ground-conditions suitability per job per day, sends proactive notifications to reschedule before 6am cutoff (the "wake up at 4am" problem). Uses ensemble weather models + custom ground-wetness model.
- **Gap/Opportunity**: The 4am wake-up problem is real and painful. No existing FSM tool (Jobber, Housecall Pro) has weather-triggered job reschedule automation. The founder's key UX question ("raw data vs. concrete recommendation") is the right one — contractors want "reschedule this job" not "35% chance of rain."
- **Our Angle**: Build this as a feature/add-on for existing scheduling tools rather than standalone — integrate with Jobber, Housecall Pro, Google Calendar via API, send weather-triggered reschedule notifications. Charge $29/mo as an add-on. Lower acquisition barrier than a full FSM.
- **LTD Potential**: 3/5 (weather data has ongoing costs; LTD harder, but possible)

---

## WorkPhotos — Job Photo Documentation for Trades

- **Source**: https://news.ycombinator.com/item?id=37144027
- **Platform**: HN
- **Type**: Show HN — August 2023 (older but high engagement)
- **Engagement**: 33 points, 11 comments — highest-engagement trades HN post found
- **Revenue Data**: Had paying users (launched Jan 2023, preparing official launch Aug 2023). Available in AU, CA, NZ, ZA, UK, US.
- **Boring Business Score**: 4/5
- **Target Industry**: Physical trades — plumbers, electricians, builders, mechanics
- **Core Value Prop**: Mobile-first job photo documentation — take photos on site, organize to jobs (not personal camera roll), share read-only links with customers (no account needed), generate photo reports. "Like Loom but for physical work environments."
- **Gap/Opportunity**: 33-point engagement on HN for a trades tool is notable. The core gap: tradespeople use their personal phone camera for job photos, those photos get lost in personal photos, and there's no easy way to share a job report with a customer. No major FSM tool does this cleanly as a standalone.
- **Our Angle**: Build this feature as the foundation for a broader "field documentation" tool — job photos + voice notes + customer-facing reports. Integrate AI to auto-generate job descriptions from photos. Differentiate with the AI angle (describe what you see, suggest follow-up work). Price: $19-29/mo.
- **LTD Potential**: 5/5

---

## Underserved Industry Signal: Local Business Lead Gen (FreshLeads)

- **Source**: https://www.indiehackers.com/post/i-found-a-gap-apollo-and-zoominfo-completely-ignore-and-built-a-saas-around-it-bKPCMuinaao69AHm5kVK
- **Platform**: Indie Hackers
- **Type**: Product launch — February 2026
- **Engagement**: Community post
- **Revenue Data**: $100 MRR at 6 weeks (1 paying customer Agency plan). Early stage but validates the gap. 50,000+ leads generated through platform.
- **Boring Business Score**: 3/5
- **Target Industry**: Lead gen agencies targeting local businesses (dentists, plumbers, HVAC, restaurants)
- **Core Value Prop**: Apollo/ZoomInfo don't index local businesses (33M+ SMBs in the US). FreshLeads searches Google Maps → scrapes actual business websites for real emails → verifies via MX records. Result: 2.4% bounce rate vs 15-18% on Apollo, 200+ leads per search vs ~12.
- **Gap/Opportunity**: 33 million SMBs are invisible to enterprise B2B databases. Any agency selling to local businesses (dentists, plumbers, HVAC) is using broken data. The local business database gap is structural.
- **Our Angle**: Build a "local trades outreach engine" specifically for agencies selling to trades businesses — combine Google Maps data with trade-license verification to find only currently-licensed, active businesses. Add enrichment for "has a website but no booking form" as a signal for AI receptionist sales.
- **LTD Potential**: 4/5

---

## Key Themes & Cross-Cutting Opportunities

### Strongest signals today (Dec 2026)

1. **AI missed-call → booking for trades** — Multiple concurrent launches, $179K MRR total market, 80% margins. The race is on; wedge into one trade vertical.
2. **Lightweight quoting for solo contractors** — ServiceTitan is $1K+/mo, Jobber is $50-150/mo. Solo plumbers/electricians want $19-29/mo mobile-first quoting. SoloBid getting signups, SpeedBill just launched.
3. **Post-job automation (reviews + rebooking + referrals)** — CraftBoop validating $29/mo. High LTD potential. Integrates into existing FSM tools.
4. **HVAC maintenance plan management** — Breezy proved $250K ARR in 9 months. Deep domain specificity is the moat. No well-known indie winner yet.
5. **Field photo documentation + AI job reports** — WorkPhotos showed HN traction. Underbuilt in all existing FSM tools.

### Industries with no dominant indie player (build here)
- Pool service management (chemical tracking + routes)
- Pest inspection report software
- Weather-triggered job reschedule automation
- Google LSA ↔ job management ROAS tracking
