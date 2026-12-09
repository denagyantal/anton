---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-02b-vision', 'step-02c-executive-summary', 'step-03-success', 'step-04-journeys', 'step-05-domain', 'step-06-innovation', 'step-07-project-type', 'step-08-scoping', 'step-09-functional', 'step-10-nonfunctional', 'step-11-polish', 'step-12-complete']
inputDocuments:
  - ideas/shortlisted/post-job-review-rebook-referral-automation.md
  - _bmad-output/planning-artifacts/product-brief-post-job-review-automation.md
  - _bmad-output/planning-artifacts/research/market-post-job-review-automation-research-2026-12-08.md
workflowType: prd
lastStep: 12
date: 2026-12-09
author: Root
project_name: AfterJob
classification:
  projectType: saas_b2b
  domain: smb_marketing_automation
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document — AfterJob

**Author:** Root
**Date:** 2026-12-09
**Product:** AfterJob — Post-Job Review, Rebook & Referral Automation for Trades

---

## Executive Summary

AfterJob is an SMS-first post-job automation platform for trade service businesses (plumbers, HVAC technicians, landscapers, painters, cleaners) that fires a 5-step follow-up sequence automatically when a technician marks a job complete in Jobber or HousecallPro. The sequence moves from immediate thank-you → Google review request → 30-day check-in → 90-day rebook reminder → 180-day referral ask, delivered via SMS (98% open rate) with negative-sentiment gating to protect against bad reviews going public.

The core problem is structural, not behavioral: tradespeople mark jobs complete on their phones while sitting in a customer's driveway, then drive to the next job. The post-job follow-up window — where customer satisfaction is highest — expires without contact every time. The result: 58.1% of contractors have fewer than 10 Google reviews despite years in business; 66.2% of contractor profiles saw no new Google review in the last 30 days. A single Google review is worth an estimated $400–$2,400 in annual customer value from improved local search ranking. At 25 jobs/month, the cumulative revenue loss from zero follow-up runs $6,000–$48,000/year.

Ops Badger ($8K MRR in 2 months) proved the same workflow sells as a human VA service. CraftBoop ($29/mo) validated email-based automation has paying users. Neither delivers SMS + FSM webhook trigger + complete 5-step sequence + unhappy customer protection — the specific combination that eliminates both the channel problem (email vs. SMS) and the trigger problem (manual vs. automatic).

AfterJob launches at $49/mo or $99 LTD (AppSumo), targeting 500 paying customers ($24.5K MRR) within 12 months via community-first GTM (r/sweatystartup, Facebook contractor groups, Jobber Community Forum) followed by AppSumo and Jobber App Marketplace distribution.

**Key targets:** TAM 600K–800K US trade businesses; SAM ~150K active Jobber/HCP users; build timeline 3–4 weeks MVP.

### What Makes This Special

AfterJob's moat is the specific combination of four capabilities no sub-$75/mo tool offers simultaneously:

1. **SMS-first delivery** — 98% open rate vs. email's 20%; 15–20% review conversion vs. email's 3–5%. CraftBoop validates the category but loses on channel.

2. **Automatic FSM webhook trigger** — fires when job is marked complete in Jobber or HousecallPro with zero manual action from the tradesperson. Manual trigger means it doesn't happen. Automatic means it always happens.

3. **Complete 5-step sequence** — not just a review ask. The check-in builds loyalty and catches issues before they become bad reviews, the rebook reminder drives direct repeat revenue, and the referral ask grows the customer base. No sub-$75/mo tool offers all five.

4. **Unhappy customer protection** — the #1 objection to review automation is "what if it sends to someone who had a bad experience?" AfterJob is the only tool at this price point that pauses the sequence and alerts the owner when negative sentiment is detected, turning the objection into a selling point.

The tagline captures the product's essence: **"Your jobs don't end when you leave the driveway."**

## Project Classification

- **Project Type:** SaaS B2B — web application with webhook integrations, SMS delivery pipeline, and FSM OAuth connections
- **Domain:** SMB marketing automation with regulatory compliance (TCPA SMS regulations, opt-in mechanics)
- **Complexity:** Medium — third-party OAuth integrations (Jobber, HCP, Google Business Profile), Twilio SMS delivery, TCPA consent management, webhook ingestion pipeline, Stripe billing
- **Project Context:** Greenfield — new product, no existing codebase

---

## Success Criteria

### User Success

A trade business owner using AfterJob is successful when Google reviews accumulate without any manual action after initial setup. The defining success signal: a user who receives 10+ new Google reviews via AfterJob will almost never cancel — the product has visibly changed their business trajectory.

**Primary user success milestones:**

- **First review received within 7 days** of connecting their Jobber/HCP account — the leading retention indicator; users who don't see a review in week 1 churn at 3× the base rate
- **5+ new Google reviews per month** for a business completing 25+ jobs/month — the threshold where local search ranking begins to shift
- **At least 1 rebook per 10 rebook prompts sent** — proves the sequence delivers revenue value beyond reviews
- **Zero setup effort after initial configuration** — users describe the experience as "I did nothing, reviews just appeared"
- **Unhappy customer caught before review** — at least 1 service recovery per 50 sequences (vs. 0 recoveries with no follow-up)

### Business Success

| Milestone | Target | Timeframe |
|---|---|---|
| Paying customers from beta | 25 | Month 1 post-launch |
| AppSumo LTD sales | 500–1,500 × $99 = $49.5K–$148.5K | Month 2–3 |
| Monthly subscribers | 100 at $49/mo ($4,900 MRR) | Month 3 |
| Monthly subscribers | 300 ($14,700 MRR) | Month 6 |
| Monthly subscribers | 500 ($24,500 MRR) | Month 12 |
| Trial-to-paid conversion | ≥25% | Month 3 onward |
| Monthly churn | ≤5% | Month 6 onward |
| NPS | ≥50 | Month 4 onward |
| Jobber App Marketplace listing | Published | Month 6 |

**AppSumo LTD target:** 500–1,500 sales in a 60-day campaign window at $99/sale. LTD is an acquisition strategy, not a revenue strategy — the goal is to build a large active user base rapidly.

### Technical Success

- SMS delivery rate ≥95% across all active accounts (Twilio 10DLC registration and carrier compliance achieved pre-launch)
- Webhook processing latency: job completion event → first SMS sent within 60 seconds (95th percentile)
- Negative sentiment detection accuracy ≥90% on seeded negative-reply tests (keyword-based MVP)
- TCPA consent flow passes legal review before any SMS is sent commercially
- Onboarding completion (FSM connect → first sequence configured) ≤20 minutes for ≥70% of new users
- System uptime ≥99.5% during business hours (6AM–10PM local time)
- Zero PII exposure incidents (measured continuously)

### Measurable Outcomes

| Metric | Baseline | 30-Day Target | 90-Day Target |
|---|---|---|---|
| Monthly reviews per customer | 1–2 | 3–4 | 5–8 |
| Rebook conversions from 90-day prompt | 0% | — | 8–12% of sequences |
| Referrals from 180-day prompt | 0 | — | 2–4 per customer/year |
| Sequence completion rate (5/5 steps) | N/A | >65% | >70% |
| Negative sentiment gate activations | N/A | Measured only | <5% of sequences |

**Gate 2 market validation (Month 1–2):** product is NOT ready to scale marketing spend until ≥25 paying customers; average reviews per customer ≥3/month; churn ≤10%/month in first cohort; NPS ≥40 from first 20 customers; at least 1 organic community mention.

---

## Product Scope

### MVP — Minimum Viable Product

**MVP Philosophy:** Problem-solving MVP. The product must solve one problem completely: a trades business connects Jobber or HousecallPro, the next job fires a 5-step SMS sequence, and customers leave Google reviews and rebook — with zero manual action from the owner after setup.

**Core MVP Capabilities:**

1. **FSM integration layer** — Jobber OAuth + webhook listener (`job.completed` event); HousecallPro OAuth + webhook listener (`job.completed` event); customer data extraction from webhook payload (name, phone, email, job address); manual CSV upload as fallback
2. **5-step sequence engine** — configurable timing (Day 0, 2, 30, 90, 180 defaults); per-step message editor with trade-category templates pre-loaded (HVAC, plumbing, landscaping, cleaning, pest control); dynamic variable substitution ([CustomerName], [BusinessName], [ServiceAddress], [GoogleReviewLink], [ReferralLink]); Google review direct link configuration (one-time setup); sequence pause/resume per customer
3. **SMS + email delivery** — Twilio SMS delivery for all sequence steps; SendGrid email as fallback channel (configurable: SMS-only, email-only, or SMS+email); delivery confirmation tracking (sent, delivered, failed); TCPA-compliant opt-in mechanics and opt-out handling
4. **Unhappy customer guard** — inbound reply monitoring via Twilio webhook; keyword-based negative sentiment detection; sequence pause + owner SMS alert on negative reply; reply log in dashboard
5. **Business dashboard** — review count tracker (Google Business Profile API or manual input); active sequences list with per-customer status; sequence history (sent, delivered, reply received); settings (business profile, Google review link, Zapier key, billing)
6. **Billing** — Stripe subscription at $49/mo (unlimited jobs, SMS+email, 1 FSM integration); LTD purchase option at $99; 14-day free trial for monthly plan

**MVP Build Estimate:** 3–4 weeks

### Growth Features (Post-MVP)

- Seasonal campaign automation ("send spring tune-up offer to all HVAC customers")
- Year-anniversary message sequence for existing customer re-engagement
- Referral tracking dashboard (which customers are top referrers, referral conversion rates)
- Multi-tech business support (customize sequences per technician)
- ServiceTitan integration (opens larger HVAC/plumbing market at $99+ budget)
- AI/NLP negative sentiment detection (reduces false positives from ambiguous replies)
- Campaign analytics (open rate, reply rate, booking conversion by sequence step)
- Pro tier ($79/mo): 2 FSM integrations, unlimited SMS, seasonal campaigns

### Vision (Future)

- AI-generated personalized messages using job notes from FSM ("Hi [Name], following up on the [specific issue] we fixed last Thursday")
- Predictive rebook timing based on historical job intervals per customer
- Referral network graph — visualize which customers generate the most referrals
- WhatsApp delivery for UK/Australian market expansion
- Multi-location support for franchise/territory-based trades operations
- White-label / agency tier ($199/mo) for home service networks
- AppSumo-style LTD exit scenario or strategic acquisition by Jobber, HCP, Birdeye, or Podium

---

## User Journeys

### Journey 1: Marcus — Solo HVAC Tech (Primary User, Happy Path)

Marcus is 38, runs a one-person HVAC operation in suburban Atlanta. He does 20–30 jobs/month — residential AC service, heat pump installs, annual tune-ups. Four years in business, 14 Google reviews. His competitor across town has 187. He uses Jobber ($22/mo) and marks jobs complete from the customer's driveway before driving to the next site. He has a Google review link saved in his Notes app but never remembers to send it.

**Opening Scene:** Marcus sees a post in r/sweatystartup: "I added 33 Google reviews in 60 days with this — here's the exact setup." He clicks through to AfterJob's landing page. It works with Jobber. $49/mo. His pain: "I know I should ask for reviews but I never do it. By the time I remember, the moment has passed and it feels weird to ask a week later."

**Rising Action:** Marcus starts the free trial. He connects Jobber via OAuth — two clicks, three minutes. AfterJob asks for his Google Business review link — he pastes it. He selects "HVAC" from the trade type dropdown, sees his 5-step sequence pre-populated with HVAC-specific copy ("following up on your AC service" rather than generic "how was your experience?"). He checks the TCPA consent box, reviews the SMS disclosure language, and enables the sequence. Total time: 14 minutes.

**Climax:** The next morning Marcus completes a job for a customer named Dave. Jobber marks it complete. Within 60 seconds AfterJob fires: "Hi Dave, this is Marcus from Atlanta HVAC — thanks for letting us take care of your AC today. If you have any questions, just reply to this text." Two days later: "Hi Dave, if you have 60 seconds, we'd really appreciate a Google review — it helps more homeowners find reliable HVAC service: [direct review link]." Dave taps through and leaves a 5-star review. Marcus gets a push notification. His review count is 15.

**Resolution:** Over 90 days, AfterJob fires sequences on 73 more jobs. Marcus gets 31 new Google reviews — more than double his 4-year total. His Google Maps ranking improves and he starts receiving 3–4 more inbound calls per month. He estimates AfterJob generates $1,200–$2,000/month in extra revenue. He pays $49/mo and has never logged in since the initial setup.

**Journey Requirements Revealed:** Jobber OAuth, `job.completed` webhook trigger, Day 0 and Day 2 SMS messages, Google review direct link in Day 2, delivery confirmation, push notification for new reviews, HVAC trade-specific templates, TCPA consent flow.

---

### Journey 2: Diane — 4-Person Landscaping Crew (Growth-Minded Operator)

Diane runs a residential landscaping company in Phoenix with 4 crew members. She does 60–80 jobs/week (weekly/biweekly maintenance, seasonal cleanups, one-time installs). Uses HousecallPro Essentials ($99/mo), has 38 Google reviews. Her challenge: converting satisfied customers into reviewers, referrers, and long-term contracts. She tried sending review requests manually but stopped after 3 weeks.

**Opening Scene:** Diane hears about AfterJob in a Facebook group ("HVAC/Lawn Care Business Owners"). Another landscaper says it works with HCP and fires automatically after job completion. She checks the AppSumo LTD listing — $99 lifetime. She buys it without a trial.

**Rising Action:** Diane connects HousecallPro via OAuth. She selects "Landscaping" and reviews the template defaults, changing the rebook message timing from 90 days to 60 days (her clients typically want bimonthly cleanups). She sets her referral discount: "you'll both get 15% off your next service." Setup complete in 17 minutes.

**Climax:** AfterJob fires automatically through HCP when any job is completed. At Day 90, a check-in message goes to a customer who had a minor quality issue two weeks ago (Diane wasn't aware). The customer replies: "Actually, one section of the lawn wasn't edged properly." AfterJob detects negative sentiment, pauses the sequence, and texts Diane: "Customer Lisa replied with a concern after their last job — check in before continuing the follow-up sequence." Diane calls Lisa, sends a crew out for a free re-edge, and saves the relationship. Lisa goes on to leave a 5-star review two weeks later.

**Resolution:** AfterJob fires on 240+ jobs in the first 60 days. Diane's review rate goes from 2/month to 12/month. The referral sequence generates 3 new residential accounts. The rebook reminder recovers 8 customers who hadn't booked a fall cleanup. Diane mentions AfterJob in the Facebook group when someone asks how she went from 38 to 71 reviews so fast.

**Journey Requirements Revealed:** HousecallPro OAuth + webhook, Landscaping vertical preset with configurable rebook timing, Day 30 check-in message, negative sentiment detection, sequence pause, owner SMS alert with customer name and context, referral link with configurable discount, manual rebook timing override.

---

### Journey 3: Tony — Plumber with 2 Vans (The Skeptical Upgrader)

Tony runs a plumbing operation in Chicago with himself and one full-time apprentice. Uses HousecallPro for 2 years, has the built-in review request feature enabled, gets 1 review/month. Saw Podium and NiceJob ads, balked at the price. His objection: "HCP's review thing barely works. I need something that actually works, but I'm not paying $100/month for it."

**Opening Scene:** Tony lands on AfterJob's comparison landing page via a Google search: "get more reviews than HousecallPro built-in." The page shows a side-by-side comparison: HCP built-in (1 review request via email, no rebook, no referral, no negative gating) vs. AfterJob (5-step SMS sequence, automatic trigger, unhappy customer protection, $49/mo). A Chicago plumber case study shows going from 12 to 48 reviews in 3 months.

**Rising Action (Edge Case — Skeptic Path):** Tony starts the free trial but doesn't connect HCP immediately — he wants to see the product first. He browses the dashboard, reads the template messages, checks the TCPA disclosure language carefully ("I don't want to get sued"). Satisfied, he connects HCP, runs a test sequence to himself to see what customers receive. He approves the messages and enables the sequences.

**Climax:** Tony has his first "aha" moment 4 days after enabling: a customer named Ron replies to the Day 2 review request — "Sure, happy to" — then leaves a 4-star review. Tony sees the notification. This is the first Google review he's received in 3 months without asking for it personally.

**Resolution:** Tony gets 8 new reviews in his first 30 days. He writes a post in a plumber Facebook group: "If you're using HCP and getting 1 review a month, switch to AfterJob. $49/mo and it actually works." AfterJob acquires 3 new customers from Tony's referral.

**Journey Requirements Revealed:** Comparison landing page with HCP built-in vs. AfterJob, test-sequence-to-self capability, TCPA disclosure visible during setup, Day 2 review request with 1-tap reply flow, push notification for new reviews received, referral-driven acquisition tracking.

---

### Journey 4: Compliance Edge Case — TCPA Opt-Out

A plumber named Ray adds a customer and fires a sequence. The customer — Dave — receives the Day 0 thank-you SMS and replies STOP.

**What must happen (zero margin for error):**
1. AfterJob immediately ceases all SMS to Dave's number — within 30 seconds of STOP receipt
2. Dave's record is marked OPTED OUT in Ray's customer list
3. All remaining sequence steps for Dave are cancelled (Day 2, 30, 90, 180)
4. Ray is not notified of the opt-out unless he checks the customer list (opt-outs are routine; alert fatigue is bad)
5. If Ray manually tries to re-add Dave in future, AfterJob warns "This number has opted out — federal law requires opt-out to be permanent unless customer re-opts in"
6. Email fallback channel (if enabled) continues on its own schedule (TCPA is SMS-only)

This edge case reveals the TCPA compliance layer that underpins the entire product.

**Journey Requirements Revealed:** STOP keyword detection, immediate opt-out processing, permanent opted-out status per phone number, opt-out warning on re-add attempt, audit log of opt-out timestamp and content.

---

### Journey 5: Business Owner Admin (Onboarding Delegation)

In 20–30% of small crews, there's an office manager, spouse, or part-time admin who handles software setup. Sarah is the admin for a 6-person pest control company. The owner, Brad, signs up for AfterJob and hands the laptop to Sarah: "Get this set up."

**Opening Scene:** Sarah has never heard of Jobber OAuth or webhooks. She opens AfterJob's onboarding flow.

**Rising Action:** Step 1: "Connect your job management software." Sarah clicks Jobber, logs in, clicks "Allow." Two minutes. Step 2: "Paste your Google Business review link." She Googles the company name, finds the Google Business page, right-clicks the review button and finds the URL. Three minutes. Step 3: "What type of service do you offer?" She selects "Pest Control" from the dropdown. The templates auto-populate. She reads them — they sound professional and relevant. Step 4: "Review your message sequence." She checks the timing: Day 0, 2, 30, 90, 180 — looks right. Step 5: "Enable." Done. Total time: 18 minutes.

**Resolution:** Sarah texts Brad: "It's set up." Brad's next completed job triggers the sequence without either of them doing anything further. The onboarding required no technical knowledge and no decisions beyond "which trade type?"

**Journey Requirements Revealed:** Onboarding completable by non-technical users in ≤20 minutes; plain-English step descriptions with no jargon; Pest Control as a named trade-type option with appropriate templates; zero configuration required after onboarding to have the first sequence fire correctly.

---

### Journey Requirements Summary

| Capability | Required By |
|---|---|
| Jobber OAuth + `job.completed` webhook | Journeys 1, 3, 4 |
| HousecallPro OAuth + `job.completed` webhook | Journeys 2, 4 |
| 5-step SMS sequence engine (Day 0/2/30/90/180) | All journeys |
| Trade-specific templates (HVAC, Plumbing, Landscaping, Pest, Cleaning) | Journeys 1, 2, 3, 5 |
| Configurable rebook timing | Journey 2 |
| Negative sentiment detection + sequence pause | Journey 2 |
| Owner SMS alert on negative reply | Journeys 2, 4 |
| TCPA opt-out handling (STOP keyword) | Journey 4 |
| Opted-out phone number registry | Journey 4 |
| Non-technical onboarding flow (≤20 minutes) | Journey 5 |
| Test sequence (send to self) | Journey 3 |
| Push notification for new reviews | Journeys 1, 3 |
| Referral link with configurable discount | Journey 2 |
| Google Business review direct link | Journeys 1, 2, 3 |
| Manual CSV upload (non-integrated users) | Journey 5 |

---

## Domain-Specific Requirements

### Compliance & Regulatory (TCPA)

The Telephone Consumer Protection Act (TCPA) governs commercial SMS in the US. Non-compliance exposes AfterJob and its users to $500–$1,500 per message in statutory damages. This is the most critical compliance layer in the product.

**TCPA requirements for AfterJob's SMS delivery:**

- **Prior express written consent** required before sending any marketing SMS (review requests, rebook prompts, referral asks are marketing messages). The consent must be collected at the point of job booking — not at the time of the SMS. For MVP, AfterJob provides a consent disclosure template for users to present to customers at booking; in future, AfterJob can integrate with FSM booking flows to capture consent natively.
- **Opt-out handling:** Any "STOP," "UNSUBSCRIBE," "CANCEL," "QUIT," or "END" reply must immediately cease all SMS to that number. Opt-outs must be honored across all future sequences for that number. Opt-out must be confirmed via reply: "You've been unsubscribed. No further messages will be sent." This confirmation SMS is a transactional message and does not require prior consent.
- **Quiet hours enforcement:** No SMS between 9PM and 8AM recipient local time. AfterJob must calculate local time from job address before scheduling sequences.
- **Identification:** Each SMS must identify the sending business by name. The Day 0 template includes "[BusinessName]" as a required variable.
- **10DLC registration:** US SMS traffic requires 10-Digit Long Code (10DLC) carrier registration for commercial messaging. AfterJob registers a 10DLC campaign on behalf of users (or guides users through self-registration on Twilio). This determines deliverability — unregistered campaigns are filtered by carriers. Must be completed before commercial launch.
- **Record retention:** Consent records (timestamp, consent language version, job ID, customer phone) must be retained for 4 years per TCPA statute of limitations.

### Technical Constraints

**Twilio SMS delivery:**
- Outbound SMS via Twilio Messaging API; inbound replies via Twilio webhook
- One Twilio number per AfterJob account (or shared short code with per-customer context routing)
- 10DLC campaign registration required; toll-free or short code as alternatives for higher volume
- Message concatenation: SMS messages >160 characters become multi-part (MMS pricing); templates must be optimized to stay under 160 characters or accept multi-part cost

**Jobber API:**
- Jobber uses OAuth 2.0; app registration required via Jobber Developer Portal
- Webhook event: `job.completed` — delivers job ID, customer ID, address, completion timestamp
- Rate limits: Jobber API is undocumented but observed at ~1,000 requests/hour per token
- Customer phone numbers require a secondary API call to the Customers endpoint after webhook receipt
- Jobber App Marketplace listing requires passing Jobber's security review (typically 4–8 weeks)

**HousecallPro API:**
- HousecallPro uses OAuth 2.0; app registration required via HCP Developer Program
- Webhook event: `job.completed`
- Same pattern as Jobber; HCP has documented rate limits of 300 requests/5 minutes per token

**Google Business Profile API:**
- Required for review count display on dashboard
- Google Business Profile API requires OAuth; scope: `https://www.googleapis.com/auth/business.manage`
- For MVP: users paste their direct review URL manually (zero API dependency); review count display is optional/manual for MVP
- Phase 2: programmatic GBP connection for auto-generated review links and automated review count polling

### Integration Requirements

**Zapier connector** (MVP): For non-Jobber/HCP users (ServiceTitan, Workiz, etc.), AfterJob publishes a Zapier app that exposes a "Job Completed" trigger. This requires publishing AfterJob as a Zapier app (Zapier Developer Platform), which requires Zapier's review process (1–2 weeks).

**SendGrid email fallback** (MVP): Fallback email delivery for users without SMS consent or in markets where SMS isn't preferred. SendGrid transactional email API, configurable per-account. DKIM/SPF configured on user's sending domain for deliverability.

### Risk Mitigations

**TCPA liability:** AfterJob is the platform; individual business owners are the senders. Terms of Service must explicitly state that users are responsible for obtaining proper customer consent before enabling sequences. AfterJob provides consent disclosure templates. Consider mandatory acknowledgment step during onboarding: "I confirm my customers have consented to receive SMS from my business."

**FSM API changes:** Jobber and HCP update their APIs without advance notice in some cases. AfterJob must monitor both platforms' changelogs and maintain a Zapier fallback that works independently of direct integrations.

**Carrier filtering:** Even with 10DLC registration, some carriers filter marketing SMS based on content keywords. Message templates must avoid spam triggers ("FREE," excessive caps, URL shorteners). AfterJob uses full domain URLs in messages (not bit.ly or similar).

---

## Innovation & Novel Patterns

### Detected Innovation Areas

AfterJob is primarily a strong execution of validated components (SMS + webhooks + automation) in a combination that doesn't exist at the target price point. The genuine innovation is the **combination-at-price-point**: each individual component (SMS delivery, webhook automation, review requests, rebook sequences) exists separately, but no tool under $75/mo offers all five simultaneously for trades businesses.

**Structural innovation: the job-completion event as the universal trigger**

Trade service businesses have one reliable, high-intent customer signal that is currently ignored: the job completion event. The technician marks a job complete — customer satisfaction is at peak, job details are fresh, and the customer is in a receptive mindset. FSM platforms generate this event thousands of times per day across their user bases. AfterJob is the first tool designed specifically to monetize this event at scale for the small-team trades market.

**The unhappy customer guard as a trust primitive**

Review automation is blocked in many small businesses by one fear: "What if it asks an unhappy customer for a review?" Every competitor ignores this problem. AfterJob treats the negative sentiment gate as a first-class feature, not an edge case. The result: the product can be marketed as "safer than asking manually" because the automated system catches complaints that manual follow-up would miss.

### Market Context

Ops Badger's $8K MRR in 2 months (human VA service) is the clearest proof that the market will pay for this workflow. The VA service costs $299+/month and delivers the same 5-step follow-up. AfterJob delivers the same outcome at $49/mo via automation — a 6× cost reduction with identical (or better) consistency. This is classic software-eating-services disruption in a market where the VA layer has already done the demand validation work.

### Validation Approach

The MVP success validation gates (see Success Criteria, Gate 2) are explicitly designed to validate the core hypothesis before scaling marketing spend:

1. Do users who connect Jobber actually see sequences fire without manual work? (activation rate ≥70%)
2. Do fired sequences result in Google reviews? (≥3 reviews/customer/month)
3. Does the negative sentiment gate actually catch complaints? (≥1 recovery per 50 sequences)
4. Is the product retained after the first review? (churn ≤10%/month)

If any of these fail, the product needs iteration before paid acquisition.

---

## SaaS B2B Specific Requirements

### Multi-Tenant Architecture

Each AfterJob account is a fully isolated tenant:
- All customer phone numbers, sequence states, and message logs are tenant-scoped
- FSM OAuth tokens are stored per-tenant with encryption at rest
- Twilio sending numbers are either tenant-specific or shared with per-tenant context routing
- Google Business Profile OAuth tokens are per-tenant

**Data isolation is critical**: a data leak between tenant accounts (e.g., plumber A seeing plumber B's customers) would be a severe trust violation in a small-business market built on personal reputation.

### Permission Model

For MVP, single-user accounts only (1 owner = 1 account). No role-based access control needed.

For Phase 2 (multi-tech support): Owner role (full access) and Technician role (view-only on own jobs, no settings access).

### Webhook Infrastructure

The job completion event pipeline is the product's core infrastructure:

1. Jobber/HCP fires webhook to AfterJob endpoint
2. AfterJob validates webhook signature (Jobber uses HMAC-SHA256; HCP uses similar)
3. AfterJob looks up tenant by webhook source/token
4. AfterJob fetches customer details from FSM API (name, phone, email)
5. AfterJob creates a CustomerSequence record and schedules all 5 messages
6. Scheduled job queue (e.g., Sidekiq, BullMQ, or cloud scheduler) delivers messages at configured intervals
7. Twilio webhook delivers delivery status back to AfterJob
8. Inbound reply webhook processes STOP, positive sentiment, negative sentiment

Webhook processing must be idempotent — Jobber/HCP retry failed webhooks. Processing a `job.completed` event twice must not create duplicate sequences.

### Onboarding Flow (Critical Path)

The onboarding flow is the most important UX in the product. A user who fails to complete onboarding never activates, never sees value, and churns. The target is ≤20 minutes to first sequence enabled.

**Required onboarding steps:**
1. Connect FSM platform via OAuth (Jobber or HCP)
2. Enter Google Business review link (manual paste; Phase 2 adds auto-detection)
3. Select trade type (HVAC, Plumbing, Landscaping, Cleaning, Pest Control, Other)
4. Review and optionally customize the 5-step sequence (defaults should require zero changes)
5. Acknowledge TCPA consent ("I confirm my customers have consented to receive SMS")
6. Enable sequence

After step 6, the user is done until the next job completes. The onboarding must feel like setup, not configuration.

### Billing & Subscription

| Plan | Price | Included |
|---|---|---|
| Free Trial | $0 for 14 days | Full features, unlimited jobs |
| Monthly | $49/mo | 1 FSM integration, unlimited jobs, SMS+email, unhappy guard |
| LTD (AppSumo or direct) | $99 one-time | Same as Monthly, capped at 500 SMS/month |
| Pro (Phase 2) | $79/mo | 2 FSM integrations, unlimited SMS, seasonal campaigns |

Stripe-powered billing; subscription management via Stripe Customer Portal. Downgrade from Monthly to expired trial state if payment fails after 3 retries.

### API Design (Internal — Phase 2)

For the Zapier connector and potential third-party integrations, AfterJob will expose a webhook-accept API:

```
POST /api/v1/jobs/complete
Authorization: Bearer <api_key>
{
  "customer_name": "John Smith",
  "customer_phone": "+14045551234",
  "customer_email": "john@example.com",
  "job_address": "123 Main St, Atlanta GA 30301",
  "job_type": "HVAC Service",
  "completed_at": "2026-12-09T14:30:00Z"
}
```

This endpoint powers the Zapier "AfterJob — Trigger Follow-Up Sequence" action. Idempotency key: `customer_phone + completed_at` to prevent duplicate sequences from Zapier retries.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP. The goal is to prove one thing: a trades business owner can connect their FSM platform in ≤20 minutes, and the next job that completes triggers an automated 5-step SMS sequence that gets customers to leave Google reviews without any manual action.

Everything in the MVP serves this single proof. The unhappy customer guard is included in MVP because it's the #1 objection during sales ("what if it sends to an unhappy customer?") — removing this objection is part of the problem statement.

**Resource Requirements:** 1 developer (full-stack), 3–4 weeks. The technical stack is entirely standard: Node.js or Rails backend, Twilio for SMS, Stripe for billing, Jobber/HCP OAuth integrations, Postgres for data, Redis for job queue.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo HVAC tech using Jobber (Marcus — primary happy path)
- Landscaping business owner using HousecallPro (Diane — HCP integration, configurable timing)
- Skeptical upgrader who needs to test before trusting (Tony — test-to-self capability)
- Admin delegating setup (Sarah — non-technical onboarding)
- TCPA edge case (Dave — opt-out handling)

**Must-Have Capabilities:**
- Jobber OAuth + `job.completed` webhook (Day 1 prerequisite)
- HousecallPro OAuth + `job.completed` webhook (Day 1 prerequisite)
- 5-step SMS sequence engine with configurable timing
- 5 trade-specific template sets (HVAC, Plumbing, Landscaping, Cleaning, Pest Control)
- Google review direct link (manual configuration)
- Twilio SMS delivery + inbound reply monitoring
- TCPA opt-out handling (STOP keyword → immediate cease + permanent record)
- Negative sentiment detection (keyword-based) + sequence pause + owner alert
- Minimal dashboard (active sequences, sequence history, review count field)
- Non-technical onboarding (≤20 minutes to first sequence enabled)
- Stripe billing ($49/mo and $99 LTD)
- 14-day free trial
- Manual CSV upload fallback

### Post-MVP Features

**Phase 2 (Months 3–9):**
- Seasonal campaign automation (1-click "spring tune-up offers to all HVAC customers")
- Year-anniversary message sequence
- Referral tracking dashboard
- Multi-tech business support (per-technician customization)
- ServiceTitan integration
- AI/NLP negative sentiment detection
- Campaign analytics (conversion by step)
- Pro tier ($79/mo)

**Phase 3 (Months 9–18):**
- AI-personalized messages using FSM job notes
- Predictive rebook timing
- WhatsApp delivery for UK/Australian markets
- Multi-location/franchise support
- White-label/agency tier

### Risk Mitigation Strategy

**Technical Risks:**
- Jobber or HCP breaking their webhook API → Mitigation: Zapier fallback connector ships alongside direct integrations; monitor FSM changelogs weekly
- 10DLC registration delays blocking SMS delivery → Mitigation: Begin 10DLC registration during development, not at launch; toll-free number as interim fallback
- Twilio message filtering on templates → Mitigation: Templates reviewed against carrier content guidelines; full domain URLs used (no shorteners)

**Market Risks:**
- Jobber or HCP adds this natively → Mitigation: Speed to market; community moat (users who discover AfterJob through r/sweatystartup before the FSM platform copies the feature have brand loyalty); FSM-agnostic Zapier connector reduces dependency on any single platform
- CraftBoop adds SMS and raises prices → Mitigation: AfterJob must launch and establish community presence before CraftBoop can respond; a 2–3 month head start in Jobber Community Forum creates incumbent advantage

**Resource Risks:**
- 3–4 week build overruns → Mitigation: HCP integration can slip to Week 5 (Jobber alone covers 60%+ of the target market); manual CSV upload ships on Day 1 as fallback for all non-integrated users
- AppSumo campaign underperforms → Mitigation: LTD revenue is bonus; $49/mo monthly subscriptions from community channels fund the business independently

---

## Functional Requirements

### FSM Integration

- **FR1:** Business owner can connect their Jobber account via OAuth 2.0 from the AfterJob settings screen
- **FR2:** Business owner can connect their HousecallPro account via OAuth 2.0 from the AfterJob settings screen
- **FR3:** Business owner can disconnect a connected FSM account without losing existing customer records or sequence history
- **FR4:** System automatically creates a customer record when a `job.completed` webhook event arrives from Jobber or HousecallPro
- **FR5:** System extracts customer name, phone number, email, job address, and job completion timestamp from FSM webhook payload
- **FR6:** System prevents duplicate sequences from being created for the same customer and job (idempotent webhook processing)
- **FR7:** Business owner can upload a CSV file of customer records to manually trigger sequences for non-integrated FSM users
- **FR8:** Business owner can view the connection status of each FSM integration (connected, disconnected, error)

### Sequence Engine

- **FR9:** Business owner can configure a 5-step message sequence with default timing: Day 0 (1 hour post-completion), Day 2, Day 30, Day 90, Day 180
- **FR10:** Business owner can customize the timing of each sequence step (e.g., change Day 90 rebook to Day 60)
- **FR11:** Business owner can edit the message template for each sequence step, with dynamic variables: [CustomerName], [BusinessName], [ServiceAddress], [GoogleReviewLink], [ReferralLink]
- **FR12:** Business owner can select a trade type (HVAC, Plumbing, Landscaping, Cleaning, Pest Control) to pre-populate sequence templates with trade-specific copy
- **FR13:** Business owner can enter a Google Business direct review link that is inserted into the Day 2 review request template
- **FR14:** Business owner can preview the full 5-step sequence with all variables resolved before enabling it
- **FR15:** Business owner can manually pause or resume the sequence for a specific customer
- **FR16:** System pauses an active sequence when negative sentiment is detected in a customer reply
- **FR17:** System sends a test sequence to any phone number specified by the business owner to verify message content and delivery

### SMS & Email Delivery

- **FR18:** System sends each sequence message via SMS to the customer's phone number at the scheduled time
- **FR19:** System sends each sequence message via email to the customer's email address as a fallback or simultaneous channel (configurable per account)
- **FR20:** System records delivery status for each message (sent, delivered, failed) visible in the sequence history
- **FR21:** System enforces quiet hours: no SMS sent between 9PM and 8AM recipient local time (inferred from job address)
- **FR22:** System processes STOP, UNSUBSCRIBE, CANCEL, QUIT, and END reply keywords as opt-out requests
- **FR23:** System immediately ceases all SMS to an opted-out phone number within 60 seconds of opt-out receipt
- **FR24:** System sends a confirmatory "you've been unsubscribed" reply to opted-out customers
- **FR25:** System permanently records opted-out phone numbers and warns business owner if attempting to add them to a new sequence
- **FR26:** System records inbound customer replies in the sequence history with timestamp and content

### Unhappy Customer Guard

- **FR27:** System monitors inbound customer replies for negative sentiment using keyword-based detection
- **FR28:** System pauses the active sequence for a customer when negative sentiment is detected in their reply
- **FR29:** System sends an SMS alert to the business owner when negative sentiment is detected: "Customer [Name] replied with a concern after their last job — check in before continuing the follow-up sequence"
- **FR30:** Business owner can resume a paused sequence after investigating the customer concern
- **FR31:** Business owner can permanently cancel a sequence for a specific customer

### Business Dashboard

- **FR32:** Business owner can view a list of all active sequences with per-customer status (pending, in-progress, paused, completed, cancelled)
- **FR33:** Business owner can view the full sequence history for any customer (all messages sent, delivery status, replies received)
- **FR34:** Business owner can view a review count field showing their current Google review total (manual input or GBP API if connected)
- **FR35:** Business owner can search and filter the customer list by name, sequence status, or sequence step
- **FR36:** Business owner can view account-level metrics: total sequences initiated, total SMS sent, total replies received, delivery success rate

### Onboarding & Account Management

- **FR37:** New user can complete the full onboarding flow (FSM connect → review link → trade type → sequence preview → TCPA consent → enable) in ≤20 minutes without technical assistance
- **FR38:** System presents a TCPA consent acknowledgment during onboarding: "I confirm my customers have opted in to receive SMS from my business"
- **FR39:** Business owner can update their business name, Google review link, trade type, and notification preferences from the settings screen
- **FR40:** Business owner can configure a referral link and discount offer used in the Day 180 referral message
- **FR41:** Business owner can view their billing status, current plan, and upcoming renewal date

### Billing

- **FR42:** New user can start a 14-day free trial without entering a credit card
- **FR43:** User can subscribe to the Monthly plan ($49/mo) via Stripe-powered checkout
- **FR44:** User can purchase the Lifetime Deal ($99 one-time) via Stripe-powered checkout
- **FR45:** System restricts LTD accounts to 500 SMS/month and displays usage against the limit
- **FR46:** User can manage their subscription (cancel, update payment method) via Stripe Customer Portal

---

## Non-Functional Requirements

### Performance

- Webhook event to first SMS sent: ≤60 seconds at the 95th percentile under normal load (the customer is still in a receptive mindset in this window)
- Dashboard page load: ≤3 seconds on a 4G mobile connection (many trades owners access on phones)
- Onboarding OAuth redirect round-trip: ≤5 seconds (slow redirect = owner thinks it's broken)
- Scheduled message delivery: within 5 minutes of scheduled time (acceptable drift for Day 30/90/180 messages)

### Security

- All FSM OAuth tokens (Jobber, HCP) stored encrypted at rest (AES-256 or equivalent)
- All customer PII (name, phone, email) encrypted at rest
- TLS 1.2+ for all data in transit
- Twilio webhook signature validation on all inbound requests (prevent spoofed webhook injections)
- Jobber and HCP webhook HMAC validation on all inbound requests
- API keys and secrets stored in environment variables, never in codebase
- TCPA consent records (timestamp, language version, customer phone, job ID) retained for 4 years per TCPA statute of limitations
- Multi-tenant data isolation: query-level tenant scoping on all database reads/writes

### Scalability

- Initial target: 500 active accounts × 25 jobs/month = 12,500 sequences/month = ~415 sequences/day = ~25,000 SMS/month
- System must handle 10× this volume (5,000 accounts, 250,000 SMS/month) without architectural changes — just horizontal scaling of the job queue
- Webhook ingestion endpoint must handle concurrent delivery from both Jobber and HCP without dropped events (idempotent processing + dead letter queue for retries)

### Reliability

- System uptime ≥99.5% during business hours (6AM–10PM recipient local time, Monday–Saturday)
- Job queue durability: scheduled messages must survive a server restart (persistent queue storage, not in-memory)
- Failed SMS delivery retries: Twilio handles carrier-level retries; AfterJob records permanent failures after 3 Twilio attempts and marks message as "failed" in dashboard
- Webhook dead letter queue: failed webhook processing retried 3× with exponential backoff; permanently failed webhooks logged for manual review

### Integration

- Jobber API: OAuth 2.0 integration with token refresh; webhook endpoint must respond with 200 within 5 seconds (Jobber retries on timeout)
- HousecallPro API: OAuth 2.0 integration with token refresh; same webhook response requirement
- Twilio: Messaging Services API for outbound SMS; webhook endpoint for inbound replies and delivery status
- SendGrid: Transactional email API for email fallback
- Stripe: Subscription management + Customer Portal
- Google Business Profile API (Phase 2 — manual input sufficient for MVP)
- Zapier: Published app action for "Trigger Follow-Up Sequence" (available on Zapier Platform, Phase 2)

---

*Product Requirements Document for AfterJob — Post-Job Review, Rebook & Referral Automation for Trades*
*Created: 2026-12-09 | Based on product brief score: 88/105 (Tier 1 — BUILD)*
*Next step: Create Architecture Document*
