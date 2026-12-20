---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/ai-missed-call-receptionist-trades.md
  - _bmad-output/planning-artifacts/research/market-ai-missed-call-receptionist-trades-research-2026-12-19.md
workflowType: product-brief
lastStep: 6
project_name: ai-missed-call-receptionist-trades
date: 2026-12-20
author: Root
---

# Product Brief: AI Missed-Call Receptionist & Dispatch for Trades

---

## Executive Summary

**The Opportunity in One Sentence:** Every HVAC, plumbing, and electrical contractor loses $45,000–$200,000/year to missed calls while on job sites — and no product under $200/month solves this for 1–10 truck operations.

Small trades businesses — HVAC, plumbing, electrical, cleaning — run almost entirely by phone. When a contractor is under a sink, on a roof, or in a crawl space, they cannot answer. Missed calls go to competitors. Voicemail is ignored by 97% of callers. The average small contractor misses 27–74% of inbound calls, losing $45K–$200K annually in revenue that simply walks out the door.

**The Product:** An AI-powered missed-call receptionist and dispatch platform built specifically for trades businesses. At $49/month, the AI answers every missed call 24/7 with HVAC/plumbing/electrical-specific scripts, books the job, and texts the owner a summary. At $99–$149/month, it dispatches directly into Jobber, Housecall Pro, and ServiceTitan. No humans. No per-call fees. No enterprise pricing.

**The Gap It Fills:** Avoca AI dominates the enterprise trades market at $1,100–$3,500/month — validated by its $1B valuation and $125M in VC funding. Generic AI receptionists (Rosie at $49, Goodcall at $59) exist but lack emergency triage, dispatch logic, or FSM integrations. The $99–$299/month trades-specific segment combining AI call answering + emergency dispatch + Jobber/HCP webhooks is unoccupied by any well-adopted product.

**Validation Signals:** Avoca AI's $1B unicorn valuation proves the market. Four independent builders validating the same thesis on HN/IH in December 2026. Rezora IO (YC Fall 2026) at $23K MRR with 20% week-over-week growth. 74.1% contractor call miss rate documented in a NextPhone audit of 130,175 real calls. 82% of unanswered callers go to a competitor.

**Strategy:** Wedge at $49/month for call answering alone (immediate ROI: one recovered call pays for 2–3 months of subscription). Expand to $99–$149/month with FSM dispatch integration. AppSumo LTD at $299 for the scheduling/dispatch module (non-AI-call component) to drive awareness. Build the proprietary call recording dataset and emergency triage logic that make this defensible as generic voice AI commoditizes.

**12-Month Target:** 200 customers at $100 ARPU = $20,000 MRR.

---

## Core Vision

### Problem Statement

Small trades contractors — HVAC, plumbing, electrical, cleaning — are running their businesses from their personal mobile phones while simultaneously doing physical work on job sites. When they're in a crawl space, on a roof, under a sink, or on top of an HVAC unit, they cannot answer their phone. Each unanswered call is a potential job lost to the competitor who picks up.

The scale of the problem is documented and severe:
- **74.1% of contractor calls go unanswered** (NextPhone audit of 130,175 real calls)
- **82% of unanswered callers go to a competitor** without calling back
- **97% of callers don't leave voicemail** — they simply move on
- **62% of HVAC calls arrive after 5pm** — when owners are exhausted or unavailable
- **46.7% of calls are urgent/same-day requests** — the highest-value jobs

The result: an average small contractor loses $45,000–$120,000 annually in missed-call revenue. During peak season (summer AC, winter heat), that number spikes to $200,000+.

A 22-comment Reddit thread on r/smallbusiness — "How do small service businesses handle missed calls?" — has no consensus answer. No single tool at $49–$149/month currently handles: AI call answering + scheduling + dispatch + follow-up.

### Problem Impact

**Financial Impact (per business):**
| Scenario | Miss Rate | Daily Lost Revenue | Annual Loss |
|----------|-----------|-------------------|-------------|
| Conservative | 27% | $1,900 | $45,600 |
| Realistic | 50% | $4,500 | $108,000 |
| Peak season | 71% | $21,300 | $255,600 |

*Based on 15 calls/day, $475–$1,200 average job value*

**Emotional Impact:** This is a daily anxiety trigger. Every missed call is a potential $1,200 HVAC job, $850 plumbing emergency, or $3,000 replacement installation that went to a competitor. Contractors feel this viscerally — it's not an abstract metric, it's income they can see walking away.

**Operational Impact:** The common "solutions" all fail:
- Hiring a part-time office person: $2,500–$3,500/month in salary, still misses nights/weekends
- Voicemail: 97% of callers don't leave messages
- Live answering services: $250–$650/month, don't understand HVAC terminology, can't book, can't triage emergencies
- Current FSM tools (Jobber, Housecall Pro): add AI features but impose conversation limits, ecosystem lock-in, and no emergency dispatch

**Market Scale:** 440,900+ HVAC technicians in the US, 189,085 non-employer HVAC/plumbing/heating businesses, 64,871+ small plumbing establishments. This is a $518B home services industry running almost entirely on phone calls.

### Why Existing Solutions Fall Short

**Enterprise Tier (Avoca AI, Sameday AI) — $449–$3,500/month:**
Built for 10+ truck operations with ServiceTitan integrations. The economics only work at scale. A solo HVAC technician or 2-truck shop cannot justify $1,100–$3,500/month on call answering. Avoca explicitly excludes the SMB segment; their 800+ customers are all larger operations. This is their intentional choice — and it leaves the SMB market wide open.

**Generic SMB AI Receptionists (Rosie, Goodcall, NextPhone) — $49–$199/month:**
These tools answer calls and book basic appointments, but they don't know the difference between "my furnace is making a banging noise" (emergency) and "I want a quote on a new AC unit" (scheduled appointment). They can't trigger emergency dispatch, escalate to a backup technician if the primary doesn't respond, or push bookings directly into Jobber job cards. They are horizontal products with no trade-specific depth.

**FSM Platform Native AI (Jobber, Housecall Pro) — $29–$unknown/month:**
Ecosystem-locked. Jobber's AI Receptionist caps at 30 conversations/month ($0.79 overage), making it uneconomical for active contractors. Housecall Pro's CSR AI doesn't even publish pricing. Neither offers emergency dispatch, after-hours routing, or any form of triage logic. And a contractor using both Jobber and Housecall Pro — or who switches platforms — has no portable AI receptionist.

**Human Answering Services (Ruby, Smith.ai) — $250–$1,725/month:**
20–40× more expensive than AI. Human agents don't understand trades terminology. They can't dispatch, can't integrate with FSM systems, and still miss calls during peak volume periods.

**The Specific Gap:** No well-funded, well-adopted product at $99–$299/month combines:
- 24/7 AI call answering with trades-specific scripts
- Emergency triage (classify "no heat in January" vs. "want a quote" vs. "new installation")
- Dispatch escalation cascade (notify backup tech if primary doesn't respond in 5 minutes)
- Pre-built Jobber + Housecall Pro + ServiceTitan webhooks
- Flat-rate pricing with minutes included (no per-call surprises)

### Proposed Solution

**Product Name (working):** TradesLine AI *(or similar — to be validated with community)*

**Core Concept:** An AI-powered phone receptionist built exclusively for trades businesses that answers every missed call 24/7 with trade-specific intelligence — books jobs, dispatches emergencies, integrates with FSM tools, and texts the owner a summary of every interaction.

**How It Works:**

1. **Setup (10 minutes):** Owner forwards their business line to TradesLine. Selects their trade (HVAC, plumbing, electrical, cleaning). AI is pre-loaded with trade-specific scripts.
2. **Call Handling:** Every call the owner misses gets answered by the AI. The AI identifies the job type, urgency level, and available slots. For emergencies, it classifies and immediately dispatches. For standard bookings, it books and confirms.
3. **Owner Notification:** After every call, the owner gets a text summary: "[Name] called, booked AC repair for Thursday 2pm, their number is [number]. I told them you'd confirm."
4. **FSM Integration (Pro tier):** Booked jobs are pushed directly into Jobber/HCP job cards via webhook. No manual entry.
5. **Escalation Cascade:** If a primary tech doesn't acknowledge an emergency dispatch within 5 minutes, the system automatically escalates to the backup tech.

**Three-Tier Pricing:**
| Tier | Price | Includes |
|------|-------|---------|
| Starter | $49/month | 150 AI minutes, HVAC/plumbing/electrical scripts, text summaries |
| Pro | $99/month | 500 AI minutes, emergency triage, Jobber/HCP webhook |
| Growth | $149/month | 1,500 AI minutes, multi-trade scripts, analytics dashboard |
| LTD | $299 one-time | Scheduling/dispatch module (excludes AI call minutes) |

**Technology Stack:** Vapi for AI voice infrastructure ($0.082–$0.129/min fully loaded), Twilio for SMS notifications, Stripe for billing, OAuth integrations for Jobber and Housecall Pro APIs.

### Key Differentiators

**1. Trades-Specific Emergency Intelligence**
No generic AI receptionist understands that "my furnace won't turn on and it's January" is a 4-alarm emergency while "I'd like a quote for a new HVAC system" is a scheduled booking. TradesLine is pre-trained on HVAC/plumbing/electrical call scenarios with urgency classification built in. This is domain logic, not voice quality — it cannot be replicated by horizontal tools.

**2. Dispatch Escalation Cascade**
After an emergency call is answered and dispatched, the system monitors acknowledgment. If the primary technician doesn't respond within 5 minutes, it automatically contacts the backup tech. If neither responds, it texts the owner. This mirrors how professional answering services work, automated and affordable.

**3. FSM-Native Webhooks (No Zapier Required)**
Booked appointments push directly into Jobber job cards or Housecall Pro with job type, customer info, and urgency classification — no manual entry, no Zapier tax. This is the critical stickiness feature: once an owner has jobs flowing automatically, switching costs become significant.

**4. Price Point That Works for 1-Truck Shops**
$49/month is ROI-positive after a single recovered call. At an average HVAC job value of $1,200, one recovered call pays for 24 months of Starter plan. This math is simple enough to put in a Reddit comment and have it go viral.

**5. FSM-Agnostic**
Avoca is ServiceTitan-native. Jobber's AI only works in Jobber. TradesLine integrates with Jobber, Housecall Pro, and ServiceTitan — meaning it serves the entire market regardless of which FSM a contractor uses, and survives when contractors switch platforms.

**6. Proprietary Trades Call Data**
Every call handled builds a dataset of real trades-specific call flows, urgency patterns, and booking outcomes. This data becomes a training moat that generic platforms cannot replicate with synthetic data, and it compounds over time.

---

## Target Users

### Primary Users

**Persona 1: "Solo HVAC Owner" — Marcus, 42**

Marcus started as an HVAC technician at 22, worked for a large company for 15 years, and went out on his own 5 years ago. He runs one truck, does all the work himself, and handles his own calls. He's on job sites from 7am to 6pm most days. His phone is his business — calls come in while he's literally inside an air handler or under a house. He's lost count of how many calls he's missed.

*Current workaround:* Personal mobile with no answering solution. He checks missed calls during lunch and tries to call back, but by then 70% have already called someone else. His wife occasionally handles calls on her days off, but that's not reliable.

*Pain intensity:* High. He had one Tuesday in July where he missed 8 calls while replacing an HVAC system — he estimated he missed $4,000+ in potential jobs during a single 6-hour window.

*What would make him buy:* Hears that the AI "sounds like a real person," that it booked 3 jobs he would have missed, and that the whole setup took 10 minutes. He'll pay $49/month on the spot.

*Decision process:* Sees a Reddit post in r/HVAC or a Facebook group post from another contractor saying "this paid for itself in a week." Goes to the website, calls the demo number, and signs up during the free trial if the AI sounds good on that call.

---

**Persona 2: "Small Team Owner" — Diane, 38**

Diane runs a 3-truck plumbing business. She has two technicians working for her and handles dispatch and customer calls herself, mostly from her phone or a desk at home. She uses Jobber for scheduling and invoicing. During peak periods (spring thaw season, holiday weekends), call volume spikes and she simply can't handle everything manually.

*Current workaround:* She hired a part-time bookkeeper who also handles calls 3 days a week at $18/hour. This costs $1,800–$2,400/month and still misses evenings and weekends. She's looked at answering services but they don't know plumbing terminology and can't book into Jobber.

*Pain intensity:* Medium-high. She's not missing every call, but she's aware of the gap during evenings, weekends, and surge periods. A single missed emergency plumbing call on a Saturday night is $850–$1,200 in revenue lost to whoever answered.

*What would make her buy:* The Jobber integration is the hook. If the AI can push booked jobs directly into her Jobber calendar, that eliminates her biggest concern (double-booking, manual entry). She'll pay $99–$149/month for the Pro or Growth tier.

*Decision process:* Finds the product through a Jobber community forum post or Facebook "HVAC & Plumbing Business Owners" group. Downloads a free trial, sets up Jobber integration, watches the first booked job appear in her Jobber calendar. Converts within 7 days.

---

**Persona 3: "5-Truck Growth-Stage Owner" — James, 51**

James runs 5 HVAC trucks with Housecall Pro and a dedicated office manager. He's heard of Avoca AI but can't justify $1,100/month when his office manager already handles most calls. His pain point is after-hours and overflow calls — when his office manager goes home at 5pm, calls go to a phone tree that most people hang up on.

*Current workaround:* Standard phone tree after hours. He estimates 30–40% of after-hours emergency calls go unanswered or to competitors.

*Pain intensity:* Medium. He has daytime coverage but is bleeding revenue in the after-hours window. During summer surge, this window is his biggest capacity bottleneck.

*What would make him buy:* After-hours-only mode at $99/month that integrates with Housecall Pro. If the AI handles after-hours calls, dispatches emergencies to his on-call tech, and pushes bookings into Housecall Pro, it's a simple decision.

---

### Secondary Users

**Customers of the Trades Business (Indirect Users)**

The homeowners who call HVAC/plumbing/electrical businesses are the product's end-users in terms of call experience. Their primary need: reach someone who can help them, understand their situation, and either solve it or schedule a time to solve it. They experience TradesLine as the first contact point.

Key considerations:
- They must not feel "tricked" by the AI — natural-sounding voice and smooth call flow is essential
- For emergencies, they need immediate confirmation that someone is coming (dispatch confirmation)
- For bookings, they need a confirmation text with appointment details
- 85% will accept AI handling if they receive a text confirmation within 60 seconds of the call

**Backup Technicians (Dispatch Recipients)**

The secondary techs or on-call staff who receive dispatch alerts via text/call when primary techs don't acknowledge. For this user group, the product must:
- Send clear SMS dispatch notifications with customer details, address, and urgency
- Provide a simple acknowledgment mechanism (reply "Y" to confirm)
- Escalate automatically if no response within defined window

### User Journey

**Journey: First Week of a New Solo HVAC Owner**

*Day 1 — Discovery:*
Marcus sees a post in r/sweatystartup: "Built an AI receptionist for HVAC guys after losing a $3,000 job while in an attic. It paid for itself in day 1." He reads the comments, sees other HVAC owners confirming similar experiences, and clicks the link.

*Day 1 — Trial Setup (10 minutes):*
Lands on a simple landing page with a demo number. Calls it. Hears the AI answer: "Thanks for calling Marcus's HVAC — are you calling about a repair, maintenance, or new installation?" He's impressed. Signs up for the 7-day free trial. Enters his phone number and business name. Gets a forwarding number to point his calls to. Done.

*Day 2 — First Recovered Call:*
Marcus is in a crawl space when his phone rings. It doesn't interrupt him — the forwarding kicks in after 4 rings. That evening, he gets a text: "[First Last] called, concerned about AC not cooling, booked for Thursday 2pm. Their number is [XXX-XXX-XXXX]. I told them you'd confirm." Marcus texts the customer a simple confirmation. First recovered call.

*Day 4 — The "Aha" Moment:*
Three more call summaries in his inbox from Wednesday. He would have missed all three while replacing a condenser unit. He pulls up his calendar — 3 new bookings he didn't know about. He converts to the paid plan before the trial ends.

*Month 2 — Routine:*
Call summaries arrive throughout the day. Marcus reviews them during lunch and after jobs. He's stopped worrying about missed calls. It's become invisible infrastructure — like his van insurance, it just runs. When a competitor asks how he's staying so busy in peak season, he tells them about TradesLine.

---

**Journey: 3-Truck Shop Owner Upgrading to Pro**

*Discovery to trial:* Same as above, via Facebook group or Jobber community forum.

*Trial hook:* Sets up Jobber integration in the trial period. Books a test appointment through the AI. Watches it appear in her Jobber calendar. This is her conversion moment.

*Conversion:* Upgrades to Pro ($99/month) for Jobber integration + 500 minutes.

*Month 3:* Cancels part-time bookkeeper role (saves $1,800/month). Net gain: $1,700/month in reduced labor costs alone, before counting recovered call revenue.

---

## Success Metrics

**North Star Metric:** Recovered call revenue per customer per month (the AI answered a call that would have been missed, and that call became a booked job).

This metric uniquely aligns user success (more jobs booked) with business success (customers retain because they see ROI). Every other metric below is a proxy for this.

### Business Objectives

**Month 3:**
- 25 paying customers generating $1,500 MRR
- Prove the acquisition motion (Reddit/community posts → free trial → conversion)
- Validate that trial-to-paid conversion rate exceeds 25%

**Month 6:**
- 75 paying customers generating $5,250 MRR
- Jobber webhook integration live and used by >40% of Pro customers
- Monthly churn below 5%
- AppSumo LTD launched (dispatch module at $299) driving awareness and revenue

**Month 12:**
- 200 paying customers generating $20,000 MRR
- Housecall Pro integration live
- Plumbing + electrical scripts added to HVAC base
- Churn below 3% (benchmark: high-retention SaaS with daily-use product)

**24-Month Strategic Goal:**
- 500+ customers at $100+ ARPU = $50,000 MRR ($600K ARR)
- Adjacent vertical expansion: pest control, pool service (zero competition confirmed)
- UK/Canada launch (English-language markets, same pain, underserved)
- Potential acquisition interest from Jobber, Housecall Pro, or Avoca at $5–$15M ARR

### Key Performance Indicators

**Acquisition:**
| KPI | Month 3 | Month 6 | Month 12 |
|-----|---------|---------|---------|
| New trial starts per month | 50 | 150 | 400 |
| Trial-to-paid conversion rate | >25% | >30% | >35% |
| Customer acquisition cost (CAC) | <$150 | <$120 | <$100 |
| Primary channel attribution | Reddit/community | Reddit + AppSumo | Reddit + Paid FB |

**Activation & Usage:**
| KPI | Target | Measurement |
|-----|--------|-------------|
| Time to first call handled | <24 hours after signup | Vapi call logs |
| Setup completion rate | >80% of trial signups | Onboarding funnel |
| Calls handled per customer/week | 15–30 (Starter), 25–50 (Growth) | Vapi dashboard |
| AI call resolution rate (no escalation) | >80% → >90% by Month 12 | Call outcome logs |

**Retention:**
| KPI | Month 3 | Month 6 | Month 12 |
|-----|---------|---------|---------|
| Monthly churn | <8% | <5% | <3% |
| Average subscription age | 2+ months | 4+ months | 8+ months |
| Net Revenue Retention | >95% | >100% | >110% |

**Value Delivery:**
| KPI | Target | Measurement |
|-----|--------|-------------|
| Calls answered per customer per week | 15–50 | Vapi logs |
| Jobs booked via AI per customer per month | 4–12 | Calendar/FSM integration data |
| Estimated recovered revenue per customer | $1,000–$6,000/month | Job value × booking rate |
| Owner report: "AI paid for itself" within | First 2 weeks | NPS/survey |

**Financial Health:**
| KPI | Target |
|-----|--------|
| Gross margin | >65% at scale (after Vapi/Twilio costs) |
| COGS per customer per month (Starter) | <$15 (150 min × $0.10/min avg) |
| LTV:CAC ratio | >3:1 by Month 12 |
| Monthly burn rate | <$5,000 (bootstrapped) |

---

## MVP Scope

### Core Features

**MVP = Starter Plan Feature Set ($49/month)**

The MVP solves one and only one problem: the contractor misses a call, the AI handles it, the owner gets a text summary. Everything else is post-MVP.

**Feature 1: Call Forwarding & AI Answer**
- Owner sets up call forwarding from their existing number to a TradesLine number
- AI answers after a configurable ring delay (default: 4 rings)
- AI greets with business name and trade-specific opening: "Thanks for calling [Business Name] — are you calling about a repair, maintenance, or a new installation?"
- Handles the 5–7 most common call scenarios for HVAC (MVP trade):
  1. Emergency repair (no heat/no AC)
  2. Standard repair request
  3. New installation/replacement inquiry
  4. Maintenance/tune-up request
  5. Existing customer rescheduling
  6. Quote/estimate request
  7. After-hours emergency (special urgency flag)

**Feature 2: Appointment Booking (Availability-Based)**
- Owner configures available time slots via simple calendar input (manual, no FSM sync in Starter tier)
- AI books the customer into an available slot
- Sends customer a text confirmation: "You're booked with [Business Name] for [Date/Time]. They'll confirm shortly."
- Double-booking prevention

**Feature 3: Owner Text Summary**
- After every call, owner receives SMS: "[Customer Name] called — [job type] — booked [Date/Time] OR requested callback. Customer number: [XXX]."
- Simple, scannable format readable in 5 seconds while on a job site

**Feature 4: HVAC-Specific Script Library (MVP Trade)**
- Pre-built call flows for HVAC service businesses
- Urgency classification: emergency vs. standard vs. inquiry
- Maintenance plan language for upsell opportunities during booking
- After-hours handling with escalation message to customer ("I've notified the on-call technician")

**Feature 5: 7-Day Free Trial**
- Full feature access, no credit card required
- Automatic conversion prompt on Day 6
- Trial limited to 30 minutes to control COGS

**Feature 6: Basic Dashboard**
- Calls answered count
- Jobs booked count
- Minutes used this billing period
- Call recordings (accessible by owner, 30-day retention)

---

**Post-MVP Phase 1 (Pro Tier — $99/month, Month 4–6):**
- Jobber OAuth integration: booked jobs pushed directly to Jobber as job cards
- Housecall Pro webhook integration
- Emergency dispatch escalation cascade (5-minute SMS escalation to backup tech)
- Plumbing-specific scripts

**Post-MVP Phase 2 (Growth Tier — $149/month, Month 7–12):**
- Electrical scripts
- Cleaning scripts
- Call analytics dashboard (peak call hours, job type breakdown, missed call recovery rate)
- ServiceTitan webhook integration
- Maintenance renewal outbound scripts (AI initiates outbound calls for annual HVAC maintenance reminders)

### Out of Scope for MVP

The following are explicitly excluded from MVP to prevent scope creep and maintain focus on the wedge:

| Feature | Reason Deferred |
|---------|-----------------|
| Outbound calling / follow-up sequences | Adds complexity; inbound answering alone is sufficient value proposition |
| Invoice generation | Out of scope for receptionist function; handled by FSM tools |
| CRM functionality | Owners already use Jobber/HCP or don't need a full CRM; text summaries sufficient for Starter |
| Multi-location / franchise support | Enterprise feature; target is 1–5 truck operations |
| Web chat / SMS intake | Secondary channel; phone is the primary pain point for trades |
| AI coaching / call quality scoring | Phase 3 feature (Avoca's value-add); not needed for wedge |
| Multi-language support (Spanish) | Valuable but adds training complexity; English-first market |
| Custom webhook builder | FSM integrations must be pre-built for non-technical buyers |
| Billing / invoicing integrations | Out of scope; trades owners have FSM tools for this |
| Voice cloning / custom AI voice | Vapi's default voices are sufficient; custom voice is a Phase 2 premium feature |
| Mobile app | Web dashboard sufficient for MVP; mobile app adds development cost |

### MVP Success Criteria

The MVP is validated and ready to invest in Phase 2 when ALL of the following are true:

**Adoption Gate:** 25 paying customers at the end of Month 2 (not trial, paying)

**Retention Gate:** Monthly churn below 10% for two consecutive months

**AI Quality Gate:** >80% of calls handled without requiring owner callback or escalation (measured from call logs)

**Conversion Gate:** Trial-to-paid rate above 25% for two consecutive weeks

**Value Gate:** At least 5 customers have explicitly said (NPS survey, interview, or public comment) that the product "paid for itself" or "saved a job they would have missed"

**COGS Gate:** Gross margin above 60% per Starter customer (Vapi costs manageable within 150-minute plan cap)

If any gate is not met by Month 3, assess before investing in Pro tier FSM integrations.

### Future Vision

**12–24 Month Vision: "The AI Ops Layer for the 1–10 Truck Shop"**

After establishing the call answering wedge and Jobber/HCP dispatch integrations, TradesLine expands from "AI receptionist" to "AI operations layer" — the system that handles everything outside the actual physical work.

*Phase 3 (Months 12–18): Multi-channel + outbound*
- SMS intake alongside voice (customers can text the business line)
- AI handles follow-up texts post-job: "How was your service? Leave us a Google review: [link]"
- Maintenance renewal outbound: AI calls existing customers at the 11-month mark to book annual maintenance ("Hi, it's been almost a year since [Business] serviced your HVAC...")
- After-job upsell: "Your technician noted your capacitor is aging — would you like to schedule a preemptive replacement?"

*Phase 4 (Months 18–36): Platform + ecosystem*
- Adjacent vertical expansion: pest control, pool service, appliance repair (zero AI receptionist competition in these verticals as of December 2026)
- UK/Canada/Australia launch (English-language, same trades structure, underserved by US tools)
- TradesLine API: allow FSM tools to embed TradesLine AI as white-label
- Acquisition consideration: at $5–$15M ARR, become a natural acquisition target for Jobber, Housecall Pro, or a trades-focused PE roll-up

*The 5-Year Vision:*
TradesLine is the AI operations platform that runs the entire customer lifecycle for home services trades — from inbound call through job completion, follow-up, review, and renewal. The proprietary call recording dataset (millions of real trades calls by Year 5) becomes a defensible data moat that no generic platform or FSM tool can replicate. The company occupies the layer above FSM tools — making every FSM better rather than competing with them — and becomes an indispensable $50–$150/month infrastructure subscription that churns at <2% monthly.

---

## Open Questions & Assumptions

**Assumptions to Validate (Pre-MVP):**

1. **10-minute onboarding is achievable** — Non-technical HVAC owner can complete call forwarding setup and trade selection without IT help or a phone call. *Validate: beta test with 3–5 real contractors.*

2. **Text summary is sufficient for Starter tier** — Solo operators don't need FSM integration at $49/month; a text summary of every call handled is enough value to retain them. *Validate: post-trial churn analysis in Months 1–2.*

3. **Vapi voice quality meets "doesn't sound weird" bar** — Avoca has invested heavily in voice quality; Vapi's default voices are good but not identical. *Validate: call demo number A/B test with contractors before launch.*

4. **74.1% miss rate applies broadly** — The NextPhone audit of 130,175 calls may skew toward larger shops. Solo operators may have lower absolute call volumes but similarly high miss rates. *Validate: 3–5 contractor interviews.*

5. **$49/month pricing creates <40% COGS ratio** — At 150 minutes × $0.10/min avg = $15 COGS = 31% ratio. Sustainable. But high-call-volume customers on Starter plan could blow this up if they consistently exceed 150 minutes. *Validate: monitor minutes usage in first 30 days.*

**Key Risks (and mitigations already defined):**
- Avoca expanding downmarket → build FSM stickiness first
- Jobber removing conversation limits → multi-FSM strategy
- Voice AI commoditizing → vertical depth + proprietary data
- COGS pressure → minutes caps + volume pricing migration

---

*Product Brief created: 2026-12-20*
*Based on: Shortlisted Idea (Score: 90/105) + Market Research Report (2026-12-19)*
*Next step: Create PRD using /bmad-bmm-create-prd*
