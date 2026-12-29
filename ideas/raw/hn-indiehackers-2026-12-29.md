# HN & Indie Hackers Scan — 2026-12-29

_Focusing on boring-business SaaS: trades, local services, logistics, healthcare, property management, field service._

---

## Conductor — Modern API for QuickBooks Desktop
- **Source**: https://indieniche.substack.com/p/he-built-this-for-one-customer-it
- **Additional Links**: https://untoldstartups.com/stories/conductor-danny-nemer-quickbooks-desktop-api | https://conductor.is/blog/quickbooks-desktop-api-in-2026
- **Platform**: Indie Hackers / Starter Story
- **Type**: Revenue milestone / Founder interview
- **Engagement**: Widely syndicated across indie hacker newsletters
- **Revenue Data**: $25K MRR (April 2026 interview) → $45.9K MRR (later 2026 audit) → ~$59K MRR (TrustMRR live data). Zero CAC, all inbound via GitHub and SEO. $49/company file/month.
- **Boring Business Score**: 5
- **Target Industry**: Construction, manufacturing, field services, logistics, nonprofits — any SMB still running QuickBooks Desktop
- **Core Value Prop**: Clean, typed JSON/REST API and SDK that sits on top of QuickBooks Desktop's ancient Web Connector, so modern software teams can integrate with legacy on-prem accounting without owning the nightmare stack themselves
- **Gap/Opportunity**: QuickBooks Desktop has ~4M active company files; it's being deprecated slowly but construction and field services operators won't switch for years. No other modern API layer for it. Ramp ($32B fintech) is a paying customer.
- **Our Angle**: Clone the approach for other legacy vertical software (e.g., ServiceTitan, Jonas, Jonas Premier, Sage 100 Contractor) — build typed API wrappers around the dominant but legacy vertical platforms that field service teams depend on
- **LTD Potential**: 2 (developer tool sold per company file — subscription model is natural, LTD awkward)

---

## WorkWing — Field Service Software That Talks to Your Existing Stack
- **Source**: https://news.ycombinator.com/item?id=50807654
- **Additional Links**: https://hnshowcase.com/post/50807654/workwing-field-service-software-that-talks-to-your-existing-
- **Platform**: Hacker News
- **Type**: Show HN (December 9, 2026)
- **Engagement**: Active Show HN thread; founder built it over 10 years at an ISP nights/weekends
- **Revenue Data**: Not disclosed; bootstrapped solo build
- **Boring Business Score**: 5
- **Target Industry**: Any field service business (ISPs, HVAC, electrical, plumbing, maintenance crews)
- **Core Value Prop**: Job scheduling, dispatch, offline field app, plus webhooks/REST API and native Claude/ChatGPT integration so it pushes job status updates into whatever CRM or accounting tool the customer already uses. Pricing per-job, not per-user.
- **Gap/Opportunity**: Most field service software (ServiceTitan, Jobber) locks you into their ecosystem. WorkWing bets on composability — it integrates with existing stacks rather than replacing them. Per-job pricing removes the per-seat bloat that kills adoption at small shops.
- **Our Angle**: Build a lighter "API-first field service brain" that orchestrates dispatch, job notes, and invoicing but intentionally stays thin and delegates to existing accounting/CRM — same composability angle but positioned explicitly for 1-10 van operations
- **LTD Potential**: 3

---

## ToolsAi — AI Quote Generator for Tradespeople
- **Source**: https://news.ycombinator.com/item?id=44082149
- **Additional Links**: https://news.ycombinator.com/item?id=44100570
- **Platform**: Hacker News
- **Type**: Show HN (two separate HN posts)
- **Engagement**: Two HN submissions; validated with real handyman and electrician users pre-launch
- **Revenue Data**: Freemium — first 3 quotes free; paid tier for volume. No MRR disclosed.
- **Boring Business Score**: 4
- **Target Industry**: Electricians, plumbers, landscapers, handymen, any licensed tradespeople
- **Core Value Prop**: Paste in a job scope in plain English (e.g., "Replace 200A panel, 3 hours labor, surge protection, bond to code") and get a clean client-facing quote with labor + materials breakdown, estimated pricing, and a summary paragraph — ready to send, PDF download optional
- **Gap/Opportunity**: Most trades still quote in Notes, Word templates, or paper. The gap is two-layer: (1) quote generation and (2) downstream e-sign + deposit collection. Existing tools (Jobber, Housecall Pro) are overbuilt for the solo operator who just needs a 5-minute quote to close a job on the phone.
- **Our Angle**: Build the full "quote to cash" micro-stack for solo tradespeople — AI quote from voice input → PDF → e-sign → deposit via Stripe → reminder for unpaid invoices. Price at $29/month. Undercuts full FSM platforms entirely.
- **LTD Potential**: 5

---

## FleetFix — Free Fleet Management for Small Trucking Operations
- **Source**: https://news.ycombinator.com/item?id=46468469
- **Additional Links**: https://peerpush.com/p/fleetfix
- **Platform**: Hacker News
- **Type**: Show HN (January 2026)
- **Engagement**: HN Show HN submission; aimed at the underserved 2-10 truck segment ignored by Fleetio/Samsara
- **Revenue Data**: Launched as free; monetization path not yet disclosed
- **Boring Business Score**: 5
- **Target Industry**: Small trucking companies, owner-operators, delivery fleets (2-10 vehicles)
- **Core Value Prop**: Vehicle management, maintenance logs with mileage/date reminders, parts tracking, downtime analytics, maintenance calendar, CSV export and printable logbooks — all the basics without enterprise pricing
- **Gap/Opportunity**: Fleetio starts at ~$5/vehicle/month and targets 25+ vehicle fleets. Owner-operators with 2-5 trucks pay the same overhead for features they don't use. DOT compliance logs, IFTA fuel tax reporting, and driver ELD compliance are mandated but under-served in this tier.
- **Our Angle**: "FleetFix Pro" — add DOT compliance automation (HOS logs, DVIR pre/post-trip, IFTA filing) and charge $49/month flat for up to 5 trucks. Compliance angle means operators must pay — it's not a nice-to-have.
- **LTD Potential**: 3

---

## Pest Control Vertical SaaS — HN 421-Point Deep Dive
- **Source**: https://news.ycombinator.com/item?id=47509571
- **Additional Links**: https://www.figuringoutwithai.com/playbooks/vertical-saas-pest-control-blue-collar-domain-expert-2026
- **Platform**: Hacker News
- **Type**: Ask/Tell HN (421 points, March 2026 — top-performing thread)
- **Engagement**: 421 upvotes; widely syndicated to daily.dev, Stacker News, figuringoutwithai.com
- **Revenue Data**: Founder took a pest control technician job, got licensed in 13 days, closed $30K ARR in 21 days selling services — proving the market. SaaS product not yet launched publicly.
- **Boring Business Score**: 5
- **Target Industry**: Pest control operators ($30B fragmented market in US)
- **Core Value Prop**: The thread documents the deep operational inefficiencies in pest control — heavily modified Salesforce stacks, paper routes, slow chemical compliance logging. Founder's moat is actual domain knowledge (licensed technician + sales experience) rather than code alone.
- **Gap/Opportunity**: Market is fragmented, resistant to change, and running on legacy tools (PestPac, ServSuite, FieldRoutes — all bloated). Solo/small operators (1-5 techs) are massively underserved. Chemical usage tracking for EPA/state compliance is mandatory but universally painful. Route optimization for recurring treatments is barely touched in affordable tiers.
- **Our Angle**: Narrow pest control SaaS: recurring treatment scheduling + automatic customer reminders + chemical log for compliance reporting + route optimization. Price at $79/month. Zero competition at that price/feature intersection for 1-5 tech shops.
- **LTD Potential**: 4

---

## UK Trades Compliance SaaS — £2K MRR Bootstrapped in 4 Months
- **Source**: https://www.blackhatworld.com/seo/2k-mrr-in-4-months-selling-compliance-software-to-a-niche-most-people-would-scroll-past.1816384/
- **Platform**: Indie Hackers / BlackHatWorld
- **Type**: Revenue milestone post / founder write-up (May 2026)
- **Engagement**: Well-read community post with practical breakdown of LTD strategy and community distribution
- **Revenue Data**: £2K MRR (~$2.5K USD) in 4 months, 60 paying customers, tiers £19–£99/month. Stack: Replit + Claude Code + Supabase + Stripe + Resend. No ad spend.
- **Boring Business Score**: 5
- **Target Industry**: UK licensed tradespeople (gas engineers, electricians, etc.) required to issue statutory compliance certificates
- **Core Value Prop**: Software for contractors who must issue regulatory certificates to stay legal (e.g., Gas Safe certificates, electrical installation condition reports). Customers pay because they legally have to, not because they want to.
- **Gap/Opportunity**: Incumbent compliance software updates quarterly; this founder ships same-day. UK has ~1.8M licensed tradespeople; certification is mandatory across plumbing, gas, electrical, and scaffolding. Equivalent market exists in every EU country and in US contractor licensing.
- **Our Angle**: Clone the model for a specific US compliance niche — e.g., HVAC EPA 608 refrigerant tracking and certification management, or electrical contractor permit compliance. Regulatory obligation = zero churn from necessity.
- **LTD Potential**: 5

---

## fixRAgent — AI Visual Triage for Property Managers
- **Source**: https://www.indiehackers.com/product/fixragent
- **Additional Links**: https://fixragent.com/ | https://peerpush.com/p/fixragent
- **Platform**: Indie Hackers
- **Type**: Product launch (hit #44 on Product Hunt, April 2026)
- **Engagement**: Active IH profile; Product Hunt #44; targeted outreach to property managers in NC/SC with 70+ clients
- **Revenue Data**: Early stage — goal was 10 landlords saving $1K/month in service calls. No MRR disclosed publicly as of late 2026 update.
- **Boring Business Score**: 4
- **Target Industry**: Property management companies (100+ unit portfolios), individual landlords
- **Core Value Prop**: Tenant snaps a photo of maintenance issue → AI diagnoses the problem, identifies urgency, recommends which trade to dispatch, and pulls the exact hardware store parts needed — before an expensive "blind" contractor visit that costs $150+ just to show up
- **Gap/Opportunity**: Property managers hemorrhage money on blind maintenance dispatches. Standard PM software (AppFolio, Buildium) has zero AI triage. The photo-to-diagnosis step alone eliminates the most common waste. Extension opportunity: auto-generate work orders and vendor communication from the same photo.
- **Our Angle**: Add AI photo triage as a bolt-on module to existing PM workflows via API or Zapier — no need to replace AppFolio. Sell at $99/month per 100 units. Upsell: auto-sourcing 3 quotes from pre-vetted local contractors.
- **LTD Potential**: 3

---

## Faraday — Back-Office Automation for HVAC/Plumbing/Electrical Contractors
- **Source**: https://www.faraday.so/
- **Additional Links**: https://faraday.so/industries | https://faraday.so/products
- **Platform**: HN hiring listings / direct discovery (seed-stage startup, 4 open jobs Dec 2026)
- **Type**: Startup / Show HN adjacent
- **Engagement**: Seed-stage; 4 open roles as of December 2026; $600B home services industry TAM claimed
- **Revenue Data**: Not disclosed; seed stage, actively hiring
- **Boring Business Score**: 5
- **Target Industry**: Residential HVAC, plumbing, and electrical contractors
- **Core Value Prop**: AI agents handle three specific back-office workflows that consistently bleed contractor cash: (1) permit filing and inspection scheduling, (2) equipment warranty registration (95% automated), (3) manufacturer rebate claims. Contractors never see these tasks — they just happen.
- **Gap/Opportunity**: Every HVAC install generates 3-5 administrative tasks that technicians or office admins handle manually. Permits alone cost hours per job. No other product targets this specific post-install paperwork stack. The rebate angle is a hidden gem — most small contractors leave $500–$2,000/month in unclaimed manufacturer rebates because filing is too tedious.
- **Our Angle**: Build the rebate-only product first as a wedge — "we file your HVAC manufacturer rebates, you keep 80%, we keep 20% of recovered funds." Zero upfront cost, pure success fee. Land customers, then upsell permit and warranty automation as a flat $149/month subscription.
- **LTD Potential**: 2 (success-fee model better than LTD here)

---

## Lockin — Dispatch and Scheduling SaaS for Locksmiths
- **Source**: https://spoken.md/episode/how-a-solo-founder-built-a-saas-by-selling-to-locksmiths-1000777514479
- **Platform**: Indie Hacker Podcast (episode 123, July 2026)
- **Type**: Revenue milestone / founder case study
- **Engagement**: Podcast episode; widely referenced as exemplar of niche trade SaaS execution
- **Revenue Data**: $30K MRR, ~400 subscribers, 3 years in, solo founder (zero employees). Tiers: $49 (solo), $99 (2-5 techs), $199 (larger shops). ARPU ~$75.
- **Boring Business Score**: 5
- **Target Industry**: Locksmith businesses (solo operators to multi-van shops)
- **Core Value Prop**: Mobile-first scheduling calendar with auto-travel-time blocking, simple CRM logging customer addresses and lock types, text-to-pay, auto-SMS to missed callers ("We're on a job, calling back in 15 min") — directly eliminates the top 5 pain points from 30 cold customer interviews. Integration with locksmith parts supplier API for auto key blank lookup.
- **Gap/Opportunity**: Locksmiths had the choice between paper notebooks and enterprise field service platforms at $300+/month. Missed-call auto-response alone recovers 3 lost jobs per day. Referral program drives ~1/3 of new business. Parts supplier API integration creates switching cost.
- **Our Angle**: The cold-calling playbook (73% response rate by calling during slow hours) is repeatable verbatim for any trade: pool service, mobile auto detailing, mobile pet grooming, irrigation repair — all share the same dispatch pain, paper notebook starting point, and emergency callout revenue model.
- **LTD Potential**: 4

---

## Pckgr — IT Application Packaging SaaS for Microsoft Intune
- **Source**: https://www.starterstory.com/tom
- **Additional Links**: https://www.profitablefounder.xyz/blog/boring-saas | https://intunepckgr.com/
- **Platform**: Starter Story / Indie Hackers
- **Type**: Revenue milestone (March 2026 interview; updated July 2026)
- **Engagement**: Video interview + written profile; widely shared in indie hacker circles as the canonical "boring niche" success story of 2026
- **Revenue Data**: $60K MRR (early 2026) → $83K MRR AUD (July 2026) → past $1M ARR. 1,000+ paying customers across 60+ countries. 100% bootstrapped. Pricing: $49/month (100 devices), $99 (1,000), $149 (2,500), custom above.
- **Boring Business Score**: 5
- **Target Industry**: IT admins and MSPs managing Microsoft Intune device fleets at enterprises and SMBs
- **Core Value Prop**: Packages Win32 and macOS applications for Intune deployment in one click — turning a 1-hour per-app manual process into seconds. Browser-based, no special tooling required. Automated updates keep apps current without IT intervention.
- **Gap/Opportunity**: Microsoft Intune has 15M+ managed devices. Every enterprise IT team and MSP doing Intune work suffers from the same packaging bottleneck. Existing tools are either command-line-only or priced for enterprise. Pckgr's browser-based approach unlocks the mid-market MSP segment.
- **Our Angle**: The model is directly replicable in other "mandatory enterprise IT task" niches: SCCM application deployment, Jamf MDM for Mac-heavy shops, or Entra ID (Azure AD) permission audit automation. Each has the same profile — time-consuming mandatory task, existing tools are CLI-only or overpriced, large addressable base of IT admins on Reddit/forums.
- **LTD Potential**: 2 (subscription model dominant; IT buyers prefer OpEx)

---

## Breezy — AI-Native Field Service Management for Residential Trades
- **Source**: https://getbreezyapp.com/
- **Additional Links**: https://tracxn.com/d/companies/breezy/__7zPFVWuSksvzOpCRsjXEtTwAdrzOrI6ddvL7BnyLoeE
- **Platform**: HN hiring listings / direct discovery
- **Type**: Seed-stage startup (seed round, $1.4M raised, Denver CO, 11 employees)
- **Engagement**: Active hiring; listed in HN hiring threads June 2026
- **Revenue Data**: Not disclosed; seed stage
- **Boring Business Score**: 4
- **Target Industry**: Residential HVAC, plumbing, and electrical businesses
- **Core Value Prop**: Integrated AI agents that answer after-hours calls automatically, capture web leads, schedule jobs, and handle dispatch and invoicing. Competes with ServiceTitan/Housecall Pro but leads with AI-native answering rather than bolting AI onto a legacy FSM.
- **Gap/Opportunity**: Most HVAC companies miss 20-40% of after-hours calls. Answering service alternatives cost $300-800/month and still require human handoff. Breezy's AI agent handles the full call-to-scheduled-job loop. The gap: no one has nailed AI call handling specifically for trades where the caller needs to describe a symptom ("my AC is making a grinding noise") and get triaged correctly.
- **Our Angle**: Build a standalone "AI answering agent for trades" as a pure phone/SMS product — no FSM replacement needed. Integrates via webhook into Jobber, Housecall Pro, or ServiceTitan. Charge $99/month. Undercuts Breezy's full-platform bet with a focused wedge that any existing FSM customer can bolt on.
- **LTD Potential**: 3

---

## Duranta — Landscaping Business-in-a-Box
- **Source**: https://landscape.getduranta.com/
- **Additional Links**: https://www.geekwire.com/2025/software-for-landscapers-seattle-startup-duranta-lands-7m-to-help-lawn-care-companies/
- **Platform**: HN hiring / GeekWire
- **Type**: Funded startup ($7M seed, 2025) now scaling in 2026
- **Engagement**: $7M seed from Base10, Pear, Coalition Operators. GitHub CEO and PagerDuty co-founder as angels. Hiring aggressively in HN threads Nov 2026.
- **Revenue Data**: Not disclosed; growth stage post-seed
- **Boring Business Score**: 4
- **Target Industry**: Landscaping and lawn care companies
- **Core Value Prop**: AI property analysis (lot boundaries, hardscapes, greenery auto-measured from satellite/street view), instant service quotes, proposals, CRM, invoicing, payments — full business OS for landscapers. Flagship AIdan model eliminates the manual property measurement step that kills estimating speed.
- **Gap/Opportunity**: Landscaping is a $176B/year industry in the US. Estimating is entirely manual — crews drive out to measure a yard before quoting. Duranta eliminates the site visit for the quote stage. Opportunity for a leaner indie product: just the AI property measurement + quote tool as a standalone API/plugin at $49/month, without the full platform bet.
- **Our Angle**: Build "QuickMeasure for Landscapers" — an add-on that connects to Google Maps/satellite imagery to auto-measure any property address. Output: lawn sqft, bed areas, hardscape sqft, tree count. API-first, integrates with Jobber or any existing estimating workflow. $29/month per user. Avoids competing with Duranta's full platform.
- **LTD Potential**: 4

---

## Warehouse SaaS via Direct Mail — $10K MRR, Zero Digital Marketing
- **Source**: https://castro.fm/episode/Fkmh6M
- **Platform**: Indie Hacker Podcast (episode 108, July 2026)
- **Type**: Revenue milestone / unconventional go-to-market case study
- **Engagement**: Podcast episode focused on the novelty of direct mail as the sole acquisition channel for a B2B SaaS
- **Revenue Data**: $10K MRR in 9 months. 3% response rate on 500 handwritten postcards. Average customer LTV $4,800. No website, no ads, no social media during early growth.
- **Boring Business Score**: 5
- **Target Industry**: Manufacturing warehouses / light industrial facilities
- **Core Value Prop**: Niche B2B tool automating repetitive spreadsheet/data work for warehouse facility managers (exact features not fully disclosed). Sold exclusively via physical direct mail to facility managers — a channel completely ignored by SaaS competitors.
- **Gap/Opportunity**: Facility managers are notoriously hard to reach digitally (no LinkedIn, no Twitter, inbox full of spam). Physical mail cuts through. The 3% response rate on cold postcards dwarfs typical SaaS cold email (0.5-2%). Any niche B2B SaaS targeting blue-collar or operations managers can replicate this channel.
- **Our Angle**: Apply the direct mail playbook to a specific tool for fleet maintenance managers, warehouse safety compliance, or restaurant equipment service logs — industries where the buyer has a physical address, hates email, and responds to novelty. Budget $1,500 for 500 mailers as the entire marketing spend.
- **LTD Potential**: 3

---

_Scan completed 2026-12-29. Sources: Exa semantic search, WebSearch, Jina reader (HN rate-limited), podcast/newsletter syndication. 13 findings total. Exa hit rate limits after first batch; WebSearch used for full coverage._
