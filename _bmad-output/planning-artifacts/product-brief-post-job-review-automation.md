---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/post-job-review-rebook-referral-automation.md
  - _bmad-output/planning-artifacts/market-research-post-job-review-automation.md
workflowType: product-brief
lastStep: 6
date: 2026-12-08
author: Root
---

# Product Brief: AfterJob — Post-Job Review, Rebook & Referral Automation for Trades

---

## Executive Summary

AfterJob is a SMS-first post-job automation platform for trade service businesses (plumbers, HVAC techs, landscapers, painters, cleaners) that fires a 5-step follow-up sequence automatically when a technician marks a job complete in Jobber or HousecallPro. The sequence moves from immediate thank-you → Google review request → 30-day check-in → 90-day rebook reminder → 180-day referral ask, delivered via SMS (98% open rate) with negative-sentiment gating to protect against bad reviews.

The business problem is fully validated: CraftBoop ($29/mo, email-only) has paying users proving willingness to pay, and Ops Badger ($8K MRR) proved the same workflow can be sold as a human VA service — meaning the problem is real and customers pay for it at scale. What neither existing solution offers is the winning combination: **SMS delivery + FSM webhook trigger + complete 5-step sequence + unhappy customer protection**, all at a solo-trades-friendly $49/mo.

The go-to-market strategy is community-first (r/sweatystartup, Facebook contractor groups, Jobber Community Forum) followed by an AppSumo LTD launch at $99 to build a user base rapidly, then sustained growth through the Jobber App Marketplace.

**Key numbers:**
- TAM: 600K–800K US trade businesses
- SAM: ~150K Jobber/HCP users doing 10+ jobs/month
- Target: 500 monthly customers ($24.5K MRR) within 12 months
- AppSumo LTD: $99 (target 500–1,500 sales in 60-day window)
- Build timeline: 3–4 weeks MVP

---

## Core Vision

### Problem Statement

Trade service businesses — plumbers, HVAC technicians, landscapers, painters, cleaners — lose 30–50% of their potential reviews, repeat bookings, and referrals by simply not following up after job completion. The tradesperson does great work, marks the job complete in Jobber or HousecallPro, drives to the next site, and the customer is never contacted again.

The root cause is not laziness or poor customer service — it is structural: the tradesperson is physically mobile all day, their bandwidth for post-job admin is zero while driving between sites, and asking for a review or a referral via text is awkward and easy to forget. The result is systematic, invisible revenue loss:

- **58.1% of contractors have fewer than 10 Google reviews** despite being in business for years
- **66.2% of contractor profiles saw no new Google review in 30 days** (Roscoesitepro 2026, 2,068 San Diego contractors)
- **47% of consumers won't use a business with fewer than 20 reviews**, meaning most contractors are below the trust threshold
- A single Google review is worth an estimated **$400–$2,400 in annual lifetime customer value** from improved local search ranking (2–3 new calls/year × $200–$800/job average)

### Problem Impact

For the solo HVAC tech doing 25 jobs/month:
- Each job is a missed review request (conversion: 0%)
- Each seasonal service is a missed rebook prompt (winter tune-up customers go cold)
- Each satisfied customer is a missed referral ask (71% of trades referrals come from post-job asks)

The cumulative impact over 12 months: 300 jobs, 0 follow-up sequences, an estimated 30–60 Google reviews not captured, 20–40 seasonal rebooks not triggered, and 10–20 referrals not asked. At $200–$800 per job, that is **$6,000–$48,000 in revenue lost to inaction** that feels invisible because the tradesperson never knew the opportunity existed.

Ops Badger, a human VA service doing this follow-up manually for home service businesses, reached **$8,000 MRR in 2 months** — confirming that trades businesses will pay real money to solve this, even with a human in the loop. AfterJob replaces the human with automation, delivering the same follow-up at $49/mo instead of $299/mo.

### Why Existing Solutions Fall Short

**CraftBoop ($29/mo):** Validates the category but underdelivers on the core value. Email-only delivery achieves 3–5% review conversion vs SMS's 15–20%. Requires manual trigger or CSV upload — the tradesperson must actively do something for each job, which breaks the "zero effort" promise. No FSM webhook integration, no negative sentiment gating, severely underpriced for the value delivered.

**OnToolsAI (beta, free):** Message template library only — no delivery mechanism, no automation. Effectively a document tool, not a product.

**NiceJob ($75–125/mo):** Has SMS delivery and some FSM integrations, but positions for established multi-truck operations. No rebook reminders, no check-in sequence, no unhappy customer gating. At $75–125/mo it overshoots the solo/2-truck budget.

**Jobber/HousecallPro built-in:** Both platforms have basic review request features, but they max out at 2 follow-ups with no rebook reminders, no referral asks, no negative sentiment detection, and no trade-specific message templates. HCP's AI-personalized review request is the strongest native option, but it's still a single-step ask.

**Podium/Birdeye ($299–999/mo):** Enterprise platforms priced at 6–20× the target budget for 1–3 person trades operations.

The gap: **Nothing at $29–75/mo combines SMS delivery + FSM webhook trigger + 5-step sequence (review → check-in → rebook → referral) + negative sentiment gating** for trades. That bracket is completely unoccupied.

### Proposed Solution

AfterJob is a webhook-triggered post-job automation platform that connects to Jobber or HousecallPro via OAuth and fires a configurable 5-step sequence via SMS + email every time a job is marked complete — with zero manual work from the tradesperson.

**The 5-Step AfterJob Sequence:**

1. **Day 0, ~1 hour post-completion** — Thank you: *"Hi [Name], thanks for having us out today! Great working on your [system/lawn/property]. If you have any questions, just reply to this text. — [Business Name]"*
2. **Day 2** — Review request: *"Hi [Name], if you have 60 seconds, we'd really appreciate a Google review — it helps more homeowners find reliable [trade] service: [Google Review Direct Link]. Thank you!"*
3. **Day 30** — Check-in: *"Hi [Name], just checking in — how is everything going after our visit? Any concerns we should know about?"*
4. **Day 90** — Rebook: *"Hi [Name], it's been about 3 months since we serviced [address]. Want us to schedule your next [HVAC tune-up / pest treatment / lawn service]? Just reply YES and we'll get you on the calendar."*
5. **Day 180** — Referral: *"Hi [Name], if any neighbors or friends need [trade service], we'd love a referral. You'll both get [discount] on your next service — just share this link: [referral link]."*

**Unhappy Customer Guard:** If any customer reply is detected as negative (keyword matching for MVP; NLP for v2), the sequence is immediately paused and the business owner receives an SMS alert: *"[Name] replied with a concern after their last job — check in before continuing the follow-up sequence."*

**Integration triggers:**
- Jobber webhook: job status → Completed
- HousecallPro webhook: job status → Completed
- Manual CSV upload for non-integrated users
- Zapier connector for other FSM tools (ServiceTitan, etc.)

### Key Differentiators

1. **SMS-first delivery** — 98% open rate vs email's 20%; 15–20% review conversion vs email's 3–5%. This is the single most impactful capability gap over CraftBoop.

2. **Automatic FSM webhook trigger** — Fires when job is marked complete with zero manual action. Manual trigger = won't happen. Automatic = always happens. This is what makes AfterJob work for non-technical sole traders who have no bandwidth for post-job admin.

3. **Complete 5-step sequence** — Not just a review ask. The check-in builds loyalty, the rebook reminder drives direct revenue, the referral ask grows the customer base. No sub-$75/mo tool offers all five.

4. **Unhappy customer protection** — The #1 objection to review automation is *"what if it sends to someone who had a bad experience?"* AfterJob is the only tool at this price point that pauses the sequence and alerts the owner when negative sentiment is detected. This turns the objection into a selling point.

5. **Trade-specific message templates** — HVAC, plumbing, landscaping, cleaning, pest control, electrical — each has distinct job types, seasonal patterns, and customer expectations. Generic "how was your experience?" messages underperform by 30–40% vs trade-specific copy.

6. **Priced for solo/2-truck operations** — $49/mo = 1 extra job per year for HVAC, 2 jobs for landscaping. Budget objection is functionally zero.

---

## Target Users

### Primary Users

**Persona 1 — Marcus, Solo HVAC Tech (The Core Customer)**

Marcus runs a one-person HVAC operation in suburban Atlanta. He does 20–30 jobs/month — residential AC service, heat pump installs, annual tune-ups. He's been in business for 4 years and has 14 Google reviews. His competitor across town has 187.

Marcus uses Jobber ($22/mo) to track jobs, invoice clients, and dispatch himself. He marks jobs complete on his phone while sitting in the customer's driveway before driving to the next site. He's thought about asking for reviews — he even has a Google review link saved in his Notes app — but he never remembers to send it. After a 9-hour day in the heat, the last thing he does is text 20 customers asking for reviews.

**Marcus's pain:** "I know I should ask for reviews but I never do it. By the time I remember, the moment has passed and it feels weird to ask a week later."

**Marcus's success:** 3 months after connecting AfterJob to Jobber, his review count goes from 14 to 47. He books 4 repeat tune-ups through the 90-day rebook sequence without picking up the phone. His Google Maps ranking improves and he starts getting 3–4 more inbound calls per month. He pays $49/mo and estimates it's generating $1,200–$2,000/month in extra revenue.

**Discovery path:** Sees a post in r/sweatystartup — "I added 33 Google reviews in 60 days with this — here's the exact setup." Checks the product page. It works with Jobber. $49/mo. He signs up in 15 minutes.

---

**Persona 2 — Diane, Owner of a 4-Person Landscaping Crew (The Growth-Minded Operator)**

Diane runs a residential landscaping company in Phoenix with 4 crew members. She does 60–80 jobs per week (mostly weekly/biweekly maintenance, seasonal cleanups, one-time installs). She uses HousecallPro Essentials ($99/mo) and has 38 Google reviews.

Her challenge isn't getting customers — word-of-mouth keeps her busy — but converting satisfied customers into reviewers, referrers, and long-term contracts. She tried sending review requests manually from her personal phone but it felt unprofessional and she only did it for about 3 weeks before stopping.

**Diane's pain:** "We do great work and customers tell us so. But they don't leave reviews unless we ask, and I can't remember to ask after every single job. I need something that does it automatically."

**Diane's success:** AfterJob fires automatically through HCP when any job is completed. Her review rate goes from 2/month to 12/month. The referral sequence generates 3 new residential accounts in the first 90 days. The rebook reminder recovers 8 customers who hadn't booked a fall cleanup.

**Discovery path:** Hears about it from another landscaper in a Facebook group ("HVAC/Lawn Care Business Owners"). Checks it works with HousecallPro. Buys the $99 LTD during the AppSumo launch.

---

**Persona 3 — Tony, Plumber with 2 Vans (The Skeptical Upgrader)**

Tony runs a plumbing operation with himself and one full-time apprentice in Chicago. He's been using HousecallPro for 2 years and has the built-in review request feature enabled. He gets maybe 1 review per month — the HCP feature "kind of works" but response rate is low.

Tony has seen ads for Podium and NiceJob but balked at the price. He's skeptical of marketing software ("I tried an SEO agency for $500/mo for 6 months and got nothing"). He needs to see proof from other plumbers before he'll consider a new tool.

**Tony's pain:** "HCP's review thing barely works. I get maybe 1 review a month. I need something that actually works, but I'm not paying $100/month for it."

**Tony's success:** AfterJob's comparison landing page ("Get 3x more reviews than HousecallPro's built-in tool") directly targets his current situation. A case study from a Chicago plumber with before/after review counts converts him. At $49/mo vs NiceJob's $75/mo, it's an easy decision.

---

### Secondary Users

**Business Owner's Admin (the person who actually sets it up):** In 20–30% of small crews, there's an office manager, spouse, or part-time admin who handles software setup. AfterJob's onboarding must be completable by a non-technical person in under 20 minutes — the FSM OAuth connection, Google review link input, and sequence timing configuration are all they need to touch once.

**Jobber/HousecallPro Partner Ecosystem:** Other tools that integrate with the same FSMs (scheduling, invoicing, quoting tools) represent potential co-marketing partners. When Jobber lists AfterJob in their App Marketplace, the implicit endorsement is worth significant distribution.

### User Journey

**Discovery:**
- Sees a post in r/sweatystartup, r/ContractorsUS, r/HVAC, or a Facebook contractor group
- Searches YouTube for "get more Google reviews as a contractor" or "review automation for HVAC"
- Sees a comparison article: "AfterJob vs CraftBoop vs Jobber built-in review requests"
- Finds the AppSumo LTD listing while browsing deals

**Consideration (1–3 days):**
- Checks if it works with their FSM platform (Jobber or HCP is a binary pass/fail)
- Reads reviews on AppSumo or G2
- Asks in their Facebook contractor group "has anyone tried AfterJob?"
- Watches the 3-minute demo video

**Purchase Decision:**
- LTD buyers: $99 is below the "just try it" threshold — purchases without trial
- Monthly buyers: 14-day free trial → connects FSM → sees first sequence fire → converts

**Onboarding (target: <20 minutes):**
1. Connect Jobber or HCP via OAuth (2 clicks)
2. Paste Google Business review link (1 field)
3. Select trade type for template pre-population (dropdown)
4. Review sequence timing defaults (can customize)
5. Done — next completed job triggers the first sequence

**"Aha!" Moment:** First SMS from AfterJob sent to a customer within 1 hour of job completion. No action from the owner required. Customer replies "Great job, will definitely leave a review!" — owner gets notified. This is the moment they realize it works.

**Long-term Retention:** The tool is invisible after setup. Reviews accumulate. Rebooks come in through the 90-day sequence. The owner opens the dashboard monthly to see the review count trend. They mention it in a Facebook group when someone asks how they got so many reviews. Word-of-mouth referral flywheel begins.

---

## Success Metrics

**The North Star Metric:** Average Google reviews per customer per month (baseline: 1–2; target after 90 days: 5–8)

This is the metric that proves value to the customer and drives retention, word-of-mouth, and expansion revenue. Everything else is downstream of this number increasing.

### User Success Metrics

| Metric | Baseline | 30-Day Target | 90-Day Target |
|--------|----------|---------------|---------------|
| Monthly review captures per customer | 1–2 | 3–4 | 5–8 |
| Rebook conversions from 90-day sequence | 0% | — | 8–12% of sequences |
| Referrals generated from 180-day sequence | 0 | — | 2–4 per customer/year |
| Sequence completion rate (5/5 steps) | N/A | >65% | >70% |
| Negative sentiment gate activations | N/A | Measured only | <5% of sequences |

**User Success Signal:** A customer who gets 5+ new Google reviews in their first 30 days using AfterJob becomes a permanent advocate. They post about it unprompted in trades communities. This is the product's primary growth engine.

### Business Objectives

**12-Month Targets:**

| Objective | Target | Rationale |
|-----------|--------|-----------|
| Monthly paying customers | 500 | 0.05% of Jobber's 1M+ user base |
| MRR (monthly subscription) | $12,250–$24,500 | 250–500 customers × $49/mo |
| AppSumo LTD revenue | $50K–$150K | 500–1,500 × $99 LTD |
| Total ARR equivalent | $200K–$350K | Subscription + LTD |
| Churn rate | <5%/month | Tool "just works" after setup |
| Gross margin | >80% | SMS COGS ~$4/customer/month; hosting <$1/customer |

**Strategic Objectives:**
- Jobber App Marketplace listing within 6 months (passive distribution to 1M+ users)
- G2/Capterra presence with >50 verified reviews within 12 months
- AppSumo campaign completed and 500+ LTD customers active within 3 months

### Key Performance Indicators

**Acquisition:**
- Monthly new signups (target: 50/month by M3, 100/month by M6)
- Trial-to-paid conversion rate (target: >25%)
- AppSumo LTD sales velocity (target: 500 in first 60 days)
- Cost per acquisition via community channels (target: <$30)

**Activation:**
- Onboarding completion rate — users who connect FSM within 24 hours of signup (target: >70%)
- Time-to-first-sequence — time from signup to first job triggering a sequence (target: median <48 hours)
- First "aha!" moment — customer receiving first reply to a review request (target: >40% experience this within 7 days)

**Retention:**
- Monthly churn rate (target: <5%)
- 6-month retention (target: >65%)
- Net Promoter Score (target: >50 within 6 months)

**Expansion:**
- Multi-integration upgrades (customers adding second FSM platform)
- Referral-driven signups (target: >20% of new signups from customer referrals by M6)
- Seasonal upsell attach rate (HVAC tune-up campaign package)

**Revenue Health:**
- MRR growth rate (target: >20%/month for first 6 months)
- LTV:CAC ratio (target: >3:1 within 12 months)
- Payback period (target: <60 days)

---

## MVP Scope

### Core Features

The MVP must deliver exactly one thing flawlessly: **fire the right SMS at the right time when a job is marked complete, without the trades owner doing anything after initial setup.**

**MVP Feature Set (3–4 week build):**

**1. FSM Integration Layer**
- Jobber OAuth connect + webhook listener (job.completed event)
- HousecallPro OAuth connect + webhook listener (job.completed event)
- Customer data extraction from webhook payload (name, phone, email, job address)
- Manual CSV upload as fallback (non-integrated users)

**2. Sequence Engine**
- 5-step sequence builder with configurable timing (Day 0, 2, 30, 90, 180 defaults; owner can adjust)
- Per-step message editor with trade-category templates pre-loaded (HVAC, plumbing, landscaping, cleaning, pest)
- Dynamic variable substitution: [CustomerName], [BusinessName], [ServiceAddress], [GoogleReviewLink], [ReferralLink]
- Google review direct link configuration (one-time setup per business)
- Sequence pause/resume controls (manual override per customer)

**3. SMS + Email Delivery**
- Twilio SMS delivery for all sequence steps
- SendGrid email delivery as fallback channel (configurable: SMS-only, Email-only, or SMS+Email)
- Delivery confirmation tracking (sent, delivered, failed)
- TCPA-compliant opt-in mechanics: customer consent collected at job booking stage; opt-out link in every SMS

**4. Unhappy Customer Guard**
- Inbound reply monitoring via Twilio webhook
- Keyword-based negative sentiment detection (MVP: keyword list; v2: NLP model)
- Negative reply triggers: sequence pause + owner SMS alert ("Customer [Name] replied with a concern — check in before continuing")
- Simple reply log in dashboard

**5. Business Dashboard**
- Review count tracker (integrates with Google Business Profile API or manual count input for MVP)
- Active sequences list with status per customer
- Sequence history (sent, delivered, reply received)
- Simple settings: business profile, Google review link, Zapier key, billing

**6. Billing**
- Stripe subscription: $49/mo (unlimited jobs, SMS + email, 1 FSM integration)
- LTD purchase option: $99 one-time (AppSumo or direct)
- 14-day free trial for monthly plan

### Out of Scope for MVP

The following are explicitly deferred to Phase 2 or beyond:

| Feature | Reason Deferred |
|---------|----------------|
| Seasonal campaign automation ("Send spring tune-up to all HVAC customers") | High value but requires campaign builder UI; Phase 2 |
| Year-anniversary message sequence | Phase 2 — works on existing customer base; needs MVP users first |
| AI/NLP negative sentiment detection | MVP keyword matching is sufficient; NLP adds latency and cost |
| Referral tracking dashboard | Phase 2 — referral link works via URL param; dashboard comes later |
| Multi-tech business support (customize per tech) | Phase 2 — solo/2-person ops don't need this |
| ServiceTitan integration | Phase 2 — target larger HVAC/plumbing ops with higher budget |
| WhatsApp delivery | Phase 2 — US market is SMS; international expansion later |
| AI-generated personalized messages (using job notes) | Phase 3 — requires LLM integration; too heavy for MVP |
| Reporting/analytics beyond basic counts | Phase 2 — simple list view sufficient for MVP |
| White-label / agency tier | Phase 3 |

**The key MVP discipline:** Every feature deferred keeps the 3–4 week build timeline realistic. The first version must do one thing — trigger the 5-step sequence flawlessly — before adding anything else.

### MVP Success Criteria

The MVP is successful and ready to scale when it clears these gates:

**Gate 1 — Technical Validation (Week 4):**
- Jobber webhook successfully triggers sequence for 100% of job.completed events in testing
- SMS delivery confirmation rate >95% (Twilio)
- Sequence completes all 5 steps for >80% of initiated sequences in test accounts
- Negative sentiment gate fires correctly on >90% of seeded negative reply tests
- Onboarding completion (FSM connect → first sequence configured) <20 minutes for 10 test users

**Gate 2 — Market Validation (Month 1–2):**
- 25+ paying customers (trial converts to paid, or LTD purchase)
- Average review captures per customer >3/month (vs baseline of ~1)
- Churn rate <10%/month in first cohort
- NPS >40 from first 20 customers
- At least 1 organic community mention (unprompted post in r/sweatystartup or Facebook group)

**Gate 3 — Growth Validation (Month 3):**
- 100+ total paying customers
- MRR growing >20%/month
- CAC <$50 via community channels
- At least 3 customer case studies with before/after review counts

### Future Vision

**Phase 2 (Months 3–9) — Complete Post-Job CRM Layer:**
- Seasonal campaign automation — 1-click "send spring tune-up offers to all HVAC customers"
- Year-anniversary message sequence — automated 12-month re-engagement
- Referral tracking dashboard — see which customers are top referrers
- Multi-tech business support — customize sequences per technician
- ServiceTitan integration — open the larger HVAC/plumbing market
- AI negative sentiment detection — reduce false positives from ambiguous replies
- Campaign analytics — open rate, reply rate, booking conversion by sequence step

**Phase 3 (Months 9–18) — Intelligence Layer:**
- AI-generated personalized messages using job notes from FSM ("Hi [Name], following up on the [specific issue from job notes] we fixed last Thursday")
- Predictive rebook timing — suggest optimal rebook timing based on historical job intervals per customer
- Referral network graph — visualize which customers are generating the most referrals
- WhatsApp delivery for UK/Australian markets
- Multi-location support for franchise/territory-based trades operations

**Long-Term Vision (Year 2+):**
AfterJob becomes the post-job CRM layer that sits on top of every FSM platform, turning the job completion event into an automated revenue cycle — reviews, rebooking, referrals, seasonal campaigns, and eventually proactive service reminders. The long-term moat is not the automation itself (FSM platforms will eventually build this natively) but the **trade-specific intelligence, community trust, and customer relationship data** accumulated across thousands of trades businesses.

The 2-3 year exit or scale scenario: acquisition by Jobber, HousecallPro, or a marketing platform company (Birdeye, Podium, Yext) seeking SMB trades market share — or standalone growth to $3–5M ARR serving 5,000+ trades businesses across the US, Australia, Canada, and UK.

---

## Competitive Positioning

### Positioning Statement

**"AfterJob is the only post-job automation tool that fires automatically when you mark a job complete in Jobber or HousecallPro — sending the right message, at the right time, via SMS, every single time."**

### Head-to-Head Differentiation

| Competitor | AfterJob Advantage |
|------------|-------------------|
| CraftBoop ($29/mo) | SMS delivery (4–6× better review conversion) + FSM webhook (zero manual work) + unhappy customer protection |
| NiceJob ($75–125/mo) | Complete 5-step sequence (rebook + check-in NiceJob doesn't have) + 35% lower price for solo/2-truck segment |
| Jobber/HCP built-in | Full 5-step sequence vs single review ask; referral automation; check-in and rebook sequences; unhappy customer gating |
| Podium/Birdeye ($399–999/mo) | Built for 1-truck plumbers, not 50-location enterprises — $49/mo vs $399–999/mo |

### Brand Tagline

**"Your jobs don't end when you leave the driveway."**

---

## Go-to-Market Strategy

### Phase 1 — Community Seeding (Pre-Launch, Weeks 1–6)
Build authentic presence in target communities before launch:
- r/sweatystartup, r/ContractorsUS, r/HVAC, r/landscaping
- Facebook: "HVAC Business Owners", "Lawn Care Business Owners", "Plumbing Business Owners"
- Jobber Community Forum
- Publish: "How I helped my brother's HVAC company get 50 Google reviews in 60 days" case study
- Build 100-person email waitlist from community DMs

### Phase 2 — AppSumo LTD Launch (Months 1–2 post-build)
- $99 LTD: unlimited jobs, SMS + email, 1 FSM integration, 500 SMS/month
- Target: 500–1,500 LTD sales in 60-day campaign
- Use AppSumo email list (1M+ SMB buyers) for instant distribution
- Collect 50+ verified reviews and case studies from LTD cohort

### Phase 3 — Marketplace & SEO (Month 3+)
- Apply for Jobber App Marketplace listing (3–6 month review process)
- Apply for HousecallPro Pro Services Partner program
- Zapier app listing (opens non-Jobber FSM users)
- Publish comparison content: "AfterJob vs CraftBoop vs Jobber built-in review requests"
- Launch $49/mo monthly SaaS plan alongside LTD

### Pricing Architecture

| Plan | Price | Includes | Target |
|------|-------|----------|--------|
| LTD (AppSumo) | $99 one-time | 1 FSM integration, unlimited jobs, 500 SMS/month | AppSumo buyers, early adopters |
| Monthly | $49/mo | 1 FSM integration, unlimited jobs, SMS + email | Solo to 2-truck trades |
| Pro (Phase 2) | $79/mo | 2 FSM integrations, unlimited SMS, seasonal campaigns | 3–10 person operations |
| Agency (Phase 3) | $199/mo | Multi-location, white-label, unlimited integrations | Franchise, home service networks |

---

## Risk Summary

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Jobber/HCP builds natively | Medium | High | Speed to market; FSM-agnostic positioning; community moat |
| CraftBoop adds SMS + webhooks | Medium | Medium | Launch fast; brand in Jobber community they don't have |
| TCPA compliance issue | Low-Medium | High | Pre-built opt-in mechanics; legal review of SMS consent flow |
| Low LTD-to-monthly conversion | Low | Medium | LTD is user acquisition strategy, not revenue strategy; feature gate on LTD tier |
| Jobber API changes breaking webhooks | Low | High | Maintain Zapier fallback; monitor Jobber changelog |

---

## Implementation Timeline

| Week | Milestone |
|------|-----------|
| 1 | Jobber OAuth + webhook listener; customer DB; basic dashboard |
| 2 | Twilio SMS + SendGrid email; 5-step sequence builder |
| 3 | Google review link config; negative sentiment gate; pause + alert |
| 4 | HCP webhook integration; Zapier connector; onboarding flow; Stripe billing |
| M2–3 | Trade-specific template library; seasonal rebook sequences; AppSumo submission |
| M3–6 | AppSumo LTD campaign; Jobber Marketplace application; content SEO |
| M6–12 | Phase 2 features; Marketplace listing live; 500 customer target |

---

*Product Brief for AfterJob — Post-Job Review, Rebook & Referral Automation for Trades*
*Created: 2026-12-08 | Based on shortlisted idea score: 88/105 (Tier 1 — BUILD)*
*Next step: Create PRD (Product Requirements Document)*
