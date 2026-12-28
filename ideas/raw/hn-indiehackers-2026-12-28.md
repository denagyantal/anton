# HN & Indie Hackers Research — 2026-12-28

Scan of Hacker News and Indie Hackers for boring-business SaaS opportunities. Focus on validated products, underserved niches, and direct demand signals in unglamorous but profitable industries.

---

## HVAC Maintenance Agreement Tracker

- **Source**: https://www.microgaps.com/blog/saas-niches-nobody-talking-about-2026
- **Additional Links**: https://www.microgaps.com/gaps/hvac-maintenance-agreement-manager
- **Platform**: Indie Hackers (via MicroGaps research)
- **Type**: Market gap analysis / demand signal
- **Engagement**: N/A — structured market research
- **Revenue Data**: ServiceTitan charges $250-400/tech/month; 3-tech shop = $900-1,200/month. No focused maintenance agreement tool exists under $49/month.
- **Boring Business Score**: 5/5
- **Target Industry**: HVAC (118,000 US businesses, mostly 2-5 techs)
- **Core Value Prop**: Track maintenance agreement renewals, automate 60-day renewal notices, log service visits. The piece of the FSM that generates the most recurring revenue for small HVAC shops.
- **Gap/Opportunity**: ServiceTitan is priced out of reach for 80%+ of HVAC shops. Most track agreements in spreadsheets or paper files. Nobody built a focused tool for just this workflow — not full FSM, just maintenance contracts.
- **Our Angle**: $29-49/month focused app: who's on contract, when it renews, automated reminders, service visit log. No dispatch, no invoicing bloat. Target the 118K shops ServiceTitan can't touch.
- **LTD Potential**: 5/5

---

## Solo Contractor Estimate + Job Profitability Tracker

- **Source**: https://www.microgaps.com/blog/saas-niches-nobody-talking-about-2026
- **Additional Links**: https://www.microgaps.com/gaps/contractor-estimate-profitability-tracker
- **Platform**: Indie Hackers (via MicroGaps research)
- **Type**: Market gap analysis
- **Engagement**: N/A
- **Revenue Data**: Joist (estimates only) charges $8/month. Jobber adds job costing at $39-199/month. Validated willingness-to-pay at $15-17/month for a focused tool.
- **Boring Business Score**: 5/5
- **Target Industry**: Solo trades (plumbers, electricians, landscapers, 3-5 jobs/week)
- **Core Value Prop**: Write estimates + a "job closeout" screen to log actual materials and hours → see profit vs. estimate. Two-screen app.
- **Gap/Opportunity**: Joist users are stuck tracking profitability in spreadsheets. Jobber bundles job costing inside CRM/dispatch features solo operators don't need. Clear $15-17/month upsell gap.
- **Our Angle**: Build estimate creation (Joist UX) + simple job closeout. Market to Joist's existing frustrated users who want to know if their jobs actually made money.
- **LTD Potential**: 4/5

---

## ToolBerry — Field Service App with BYOS/BYOAI Model

- **Source**: https://news.ycombinator.com/item?id=50870239
- **Additional Links**: https://toolberry.app
- **Platform**: Hacker News
- **Type**: Show HN — Dec 12, 2026
- **Engagement**: 1 point, 1 comment (early post)
- **Revenue Data**: Not disclosed. 15 years building FSM software. Free-forever model monetized through services (storage, AI, calendar) rather than feature gating.
- **Boring Business Score**: 5/5
- **Target Industry**: Trades (quotes, jobs, scheduling, invoices)
- **Core Value Prop**: Free FSM app for the trades using BYOS (bring your own Dropbox), BYOAI (bring your own ChatGPT), BYOC (bring your own Google Calendar). Works offline via local SQLite. No ToolBerry server in the data path = near-zero cost per free user.
- **Gap/Opportunity**: Radical pricing model insight: AI commoditizes features, services are what cost money. First FSM to execute "free forever + BYOX" for trades. If this pricing model works, it destroys per-seat competition in the sub-$200/month trades FSM market.
- **Our Angle**: Model to watch/study. The BYOX pricing architecture is a template for entering any crowded vertical software market. Consider applying to other verticals (pest control, lawn care) before ToolBerry expands.
- **LTD Potential**: 3/5 (unusual model, but concept is extractable)

---

## Zirco.ai — AI Front Desk for Dental Practices

- **Source**: https://news.ycombinator.com/item?id=47385090
- **Additional Links**: https://zircoai.vercel.app/
- **Platform**: Hacker News
- **Type**: Show HN — March 15, 2026
- **Engagement**: 1 point, 3 comments. 30+ dental practices interviewed during discovery.
- **Revenue Data**: In beta. Front desk employee = $40-50K/year, 40% annual turnover. AI replaces the entire role.
- **Boring Business Score**: 5/5
- **Target Industry**: Dental practices (Dentrix, Open Dental, Eaglesoft users)
- **Core Value Prop**: AI handles full front desk workflow: inbound voice calls (Vapi), insurance verification via Playwright + Availity, appointment booking into practice management software, SMS/email reminders.
- **Gap/Opportunity**: 10+ carrier portals with different data formats; insurance verification alone costs 2-3 hours/day. HIPAA compliance moat. No lightweight AI that integrates with existing dental PMS at SMB price. Stack: Python/FastAPI, Next.js, pgvector, Claude for reasoning.
- **Our Angle**: Similar concept validated (30+ practices interviewed). The insurance verification automation piece (Playwright + Availity) is the hardest and most valuable moat. Could build a narrower "just insurance verification" tool at $99-199/month instead of full front desk replacement.
- **LTD Potential**: 3/5 (HIPAA complexity + integrations reduce LTD fit; better as MRR subscription)

---

## Conduit AI — AI Voice Agent for Missed Calls (Service Businesses)

- **Source**: https://news.ycombinator.com/item?id=47138087
- **Additional Links**: https://conduitai.io
- **Platform**: Hacker News
- **Type**: Show HN — February 24, 2026
- **Engagement**: 1 point, 1 comment
- **Revenue Data**: Not disclosed. 14-day free trial. 80% of callers won't leave voicemail — they call competitors.
- **Boring Business Score**: 4/5
- **Target Industry**: HVAC, plumbing, salons, dental offices, any service business
- **Core Value Prop**: AI voice agent answers missed calls, has natural conversation, captures caller info, delivers lead via email. Custom-trained per business. 24/7, setup in minutes.
- **Gap/Opportunity**: Every service business misses calls during jobs, after hours, or when overwhelmed. Validated pain + simple hook ("every missed call is a lost customer"). AI voice is now cheap enough to automate this for $50-100/month.
- **Our Angle**: Space is getting crowded (similar products appearing monthly). Differentiate by deep integration into FSM tools (Jobber, Housecall Pro) so captured leads auto-create jobs — not just email alerts.
- **LTD Potential**: 3/5

---

## WorkWing — Field Service Software with Per-Job Pricing

- **Source**: https://news.ycombinator.com/item?id=50807654
- **Additional Links**: https://workwing.io
- **Platform**: Hacker News
- **Type**: Show HN — recent 2026
- **Engagement**: Low (early post)
- **Revenue Data**: Not disclosed. 10 years ISP field service experience. Per-job pricing model (not per-user), full API on all plans including free.
- **Boring Business Score**: 5/5
- **Target Industry**: Field service (ISP installations, service calls, field teams)
- **Core Value Prop**: FSM that integrates with existing CRM/accounting/marketing tools via webhooks and full API. Per-job pricing, offline mobile app, skills/certifications tracking, custom work forms, contractor invites, customer portal with job status.
- **Gap/Opportunity**: Existing FSM tools are expensive per-seat and hard to integrate. WorkWing's model (per-job + open API) is the right model for small shops who want to keep existing tools. Skills/certification locking and custom work forms are unique for specialized trades.
- **Our Angle**: Business model innovation over feature innovation. The per-job pricing model and full API even on free tier is the differentiator to study. Apply this pricing philosophy to other underserved verticals (pest control, tree service).
- **LTD Potential**: 3/5

---

## Rainslice.ai — Fully Autonomous Home Services Businesses

- **Source**: https://news.ycombinator.com/item?id=48769010
- **Additional Links**: https://rainslice.ai
- **Platform**: Hacker News
- **Type**: Show HN — July 3, 2026
- **Engagement**: 4 points, 2 comments. Already running 3 cleaning companies in California fully on AI.
- **Revenue Data**: Not disclosed. Early access + consultation booking.
- **Boring Business Score**: 5/5
- **Target Industry**: Home services (cleaning companies, expand to others)
- **Core Value Prop**: AI runs the entire home services business 24/7 — inbound calls/SMS, quotes, dispatch, ads, lead follow-up, customer support. Currently operational for 3 cleaning companies.
- **Gap/Opportunity**: End-to-end AI operation of a service business is the logical end-state of FSM + AI voice + marketing automation. 3 live companies is real validation. The question is whether this is a software product or a managed service.
- **Our Angle**: The managed-service angle (take a % of revenue) may be more defensible than pure software for cleaning/home services. Consider a "white-glove autonomous ops" offering for 1-5 person service businesses that can't afford staff.
- **LTD Potential**: 2/5 (service model, not software LTD)

---

## Small Event Venue Booking Software

- **Source**: https://www.microgaps.com/blog/saas-niches-nobody-talking-about-2026
- **Additional Links**: https://www.microgaps.com/gaps/small-venue-event-management
- **Platform**: Indie Hackers (via MicroGaps research)
- **Type**: Market gap analysis
- **Engagement**: N/A
- **Revenue Data**: Tripleseat/Perfect Venue start at $79-150/month — built for hotel banquet halls. 72,000 small event venues in US.
- **Boring Business Score**: 4/5
- **Target Industry**: Small event venues: photography studios, rooftop spaces, garden venues, community halls, Airbnb-style event rooms
- **Core Value Prop**: Booking calendar + deposit collection + contract templates. Calendly for spaces instead of time slots.
- **Gap/Opportunity**: 72K+ venues manage bookings via spreadsheets/email. Full-featured platforms priced for enterprise. Clear gap at $29-49/month for a 3-feature tool (booking page, Stripe deposit, PDF contract).
- **Our Angle**: Build the simplest possible product: a booking URL for a space. Add deposit + contract. Charge $29/month. Distribution via Facebook Groups for event venue owners. This is a 2-week build.
- **LTD Potential**: 5/5

---

## Micro Rental Booking for Solo Operators

- **Source**: https://www.microgaps.com/blog/saas-niches-nobody-talking-about-2026
- **Additional Links**: https://www.microgaps.com/gaps/micro-rental-booking-solo-operators
- **Platform**: Indie Hackers (via MicroGaps research)
- **Type**: Market gap analysis
- **Engagement**: N/A
- **Revenue Data**: EZRentOut starts at $89/month. Nothing purpose-built under $29/month for 5-50 rental items.
- **Boring Business Score**: 5/5
- **Target Industry**: Solo rental operators: bounce houses, kayaks, camera gear, party tents, tables/linens
- **Core Value Prop**: Booking page for rental items — show availability, pick dates, collect deposit, damage waiver. Manage 5-50 items. That's the whole product.
- **Gap/Opportunity**: Operators take bookings via WhatsApp and cash. EZRentOut built for multi-location fleet management. Nothing between "free chaos" and "$89/month overkill" for a person renting 15 kayaks.
- **Our Angle**: $15/month. Launch on r/smallbusiness and Facebook rental groups. MVP is simpler than it sounds — an inventory calendar with Stripe checkout and a waiver form.
- **LTD Potential**: 5/5

---

## 39K Software Complaints — Boring Industry Gaps

- **Source**: https://www.indiehackers.com/post/i-analyzed-39-000-software-complaints-the-best-micro-saas-gaps-are-all-in-boring-industries-801c41685b
- **Additional Links**: N/A (Cloudflare blocked full read)
- **Platform**: Indie Hackers
- **Type**: Research / Discussion — July 26, 2026
- **Engagement**: High traction IH post (7K+ upvotes estimated from brief)
- **Revenue Data**: N/A
- **Boring Business Score**: 5/5
- **Target Industry**: Construction, payroll/HR, field operations
- **Core Value Prop**: Construction foreman filling paper inspection forms because no decent mobile app exists. Payroll admin copying employee data between three spreadsheets every Friday. Severity 3.5+ pain, 3+ companies reporting same issue, no focused micro-SaaS solving it (only enterprise at $500+/month).
- **Gap/Opportunity**: The methodology is the signal: Capterra/G2 negative reviews + Reddit complaints + Upwork postings filtered by severity + frequency + no focused solution. Construction mobile inspection and payroll admin workflows for small shops are specifically called out.
- **Our Angle**: Construction site inspection app (mobile-first, offline-capable, photo + form + signature) for 2-20 person crews. No existing focused product. ServiceTitan/Procore are $500+/month. A $49/month mobile-first inspection tool would own this space.
- **LTD Potential**: 4/5

---

## AI Job Quoting for Blue Collar Businesses (ToolsAI)

- **Source**: https://news.ycombinator.com/item?id=44100570
- **Additional Links**: https://tools-ai-4yev.onrender.com
- **Platform**: Hacker News
- **Type**: Show HN — May 26, 2025
- **Engagement**: 3 points, 3 comments. Tested with 1 handyman + 1 electrician (positive response).
- **Revenue Data**: First 3 quotes free. Early-stage.
- **Boring Business Score**: 4/5
- **Target Industry**: Service providers: electricians, landscapers, plumbers, general contractors
- **Core Value Prop**: Input job scope in natural language ("Replace 200A panel, 3 hours labor, surge protection") → AI outputs clean client-facing quote, labor + materials breakdown, estimated pricing, PDF download.
- **Gap/Opportunity**: Most contractors still quote in Notes app or Word templates. The key criticism from HN: AI doesn't know actual local material costs or what competitors charge. The gap is integrating real material price databases (supplier APIs) and local market rate data.
- **Our Angle**: "AI quote that knows your local prices" — integrate with supplier catalogs (Home Depot Pro, Grainger, Fastenal), pull local labor rates by trade/zip code. This beats generic AI quoting by being regionally accurate. Could pair with the job profitability tracker above.
- **LTD Potential**: 4/5

---

## Boring B2B SaaS — IH Community Discussion + Validation

- **Source**: https://www.indiehackers.com/post/should-i-just-create-a-boring-b2b-saas-b6181991c0
- **Additional Links**: https://www.indiehackers.com/post/tech/hitting-125k-mrr-as-a-solo-founder-by-doubling-down-on-the-right-segment-c4o2Tfs6mjdpip5yZhaO
- **Platform**: Indie Hackers
- **Type**: Discussion + revenue milestone
- **Engagement**: High — multiple IH veterans confirming the model
- **Revenue Data**: Several 7-figure companies built in "boring" verticals. TinySeed-funded companies in home improvement contractors, CAD add-ons, electrical commissioning. $125K MRR achieved by doubling down on right segment.
- **Boring Business Score**: 5/5
- **Target Industry**: Any SMB vertical (dental management, senior living placement, home improvement contractors)
- **Core Value Prop**: Competitive intelligence confirmation that boring B2B beats trendy consumer. Key IH insight: "pick a niche where customers are online and adopt tech quickly → straightforward growth; offline + slow adopters → slower growth but higher prices required."
- **Gap/Opportunity**: Strongest IH signal: SMBs with money to spend + large pain = highest willingness to pay. Pro-sumers (Etsy sellers, indie hackers themselves) can't pay much and have high churn. The sweet spot is small businesses (1-20 employees) with a real operational problem.
- **Our Angle**: Framework reminder: validate that the target customer is online (findable via Facebook Groups, Reddit, LinkedIn) and adopts new software within 6 months of learning about it.
- **LTD Potential**: 5/5 (framework applies to all ideas above)

---

## AR Collections Software for Contractors (Market Signal)

- **Source**: https://arworkflow.com/ai-collections-software
- **Additional Links**: https://www.seenn.ai/blog/ai-accounts-receivable-automation.html
- **Platform**: Web / market signal
- **Type**: Market validation — multiple products appearing
- **Engagement**: N/A — market activity signal
- **Revenue Data**: Industry median for trades AR: 45-75 days. Manual invoice processing: $12-19/invoice vs $3-6/invoice automated. AR Workflow targets QuickBooks Online users specifically.
- **Boring Business Score**: 4/5
- **Target Industry**: Trades contractors (plumbing, HVAC, electrical, general contracting)
- **Core Value Prop**: Automated follow-up on unpaid invoices by email, text, and voicemail. Let customers pay by card or ACH. Integrates with QuickBooks Online.
- **Gap/Opportunity**: Contractors doing $500K-$2M/year revenue with 60-90 day receivables have $50-150K of cash tied up in unpaid invoices at any time. Dedicated AR collections tools are appearing for this segment — market is heating up. Our BMAD pipeline already has trades-ar-collections as a PRD in progress.
- **Our Angle**: Already in pipeline. The QuickBooks Online integration angle (AR Workflow) confirms the right integration target. AI-driven follow-up sequences (email → text → voicemail) is the core loop.
- **LTD Potential**: 4/5

---

## Summary Table

| Idea | Boring Score | LTD Score | Validation | Build Complexity |
|------|-------------|-----------|------------|-----------------|
| HVAC Maintenance Agreement Tracker | 5 | 5 | High (118K market, clear gap) | Low |
| Solo Contractor Estimate + Job Costing | 5 | 4 | High (Joist users complaining) | Low |
| Small Event Venue Booking | 4 | 5 | Medium (72K venues, spreadsheets) | Very Low |
| Micro Rental Booking | 5 | 5 | Medium (operator validation) | Very Low |
| Construction Site Mobile Inspection | 5 | 4 | High (39K complaints dataset) | Medium |
| AI Job Quoting (Local Prices) | 4 | 4 | Medium (ToolsAI tested) | Medium |
| Dental Front Desk AI (narrow: insurance verify) | 5 | 3 | High (Zirco, 30 practices) | High |
| AI Voice for Missed Calls | 4 | 3 | High (multiple products launching) | Medium |
| AR Collections for Contractors | 4 | 4 | High (already in BMAD pipeline) | Medium |

**Top picks for immediate evaluation:**
1. **HVAC Maintenance Agreement Tracker** — clearest gap, lowest build complexity, 118K addressable market, $29-49/month price point, strong LTD candidate
2. **Small Event Venue Booking** — 2-week MVP, 72K market, Calendly-for-spaces concept, strong LTD candidate
3. **Micro Rental Booking** — extremely simple product, genuine underserved niche, $15/month easy sell
4. **Solo Contractor Estimate + Job Costing** — existing Joist user base as distribution, two-screen app, clear price gap
