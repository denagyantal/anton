---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/ai-phone-answering-invoicing-solo-contractors.md
  - _bmad-output/planning-artifacts/market-research-ai-solo-contractor-phone-invoicing.md
workflowType: 'product-brief'
lastStep: 6
project_name: ai-solo-contractor-phone-invoicing
author: Root
date: '2026-12-07'
---

# Product Brief: AI Phone Answering + Invoicing for Solo Contractors

---

## Executive Summary

Solo trade contractors — the plumbers, HVAC techs, electricians, and handymen running one-person operations — are trapped in a fragmentation tax. They pay $200–$400/month for a live answering service that just takes messages, $30–$80/month for QuickBooks they barely use, and still lose 30–40% of inbound calls because they're physically on a job site. No single affordable tool closes this loop.

**The product** (working name: **RingDesk**) is an all-in-one mobile app that answers calls 24/7 using trade-aware AI, turns every missed call into a job card, and lets contractors create and send invoices in under 90 seconds via voice. It replaces two to three monthly subscriptions with one flat-rate tool at $79/month — or $79 one-time via LTD.

The white space is confirmed: no product at a solo-operator price point ($49–$149/month) combines AI phone answering + voicemail-to-job creation + invoicing + expense tracking. Bizzen (the closest competitor) targets construction remodelers, not solo trades. Clairvo charges $250/seat for large businesses. AI answering services (Rosie AI at $49/month) have no invoicing. FSM suites (Jobber at $49/month) have no AI answering.

The market research validates this opportunity against a $5.5B FSM market growing to $14B by 2034, with an estimated $265M–$427M SAM for solo-focused tools at current penetration. Organic adoption of Bizzen by 3 out of 35 surveyed contractors — without any marketing — is the strongest possible early signal.

**Target launch:** AppSumo LTD at $79 (capped at 50 AI calls/month) + $79/month subscription for unlimited calls. Revenue target: $10K MRR by month 12–14.

---

## Core Vision

### Problem Statement

A solo trade contractor on a job site cannot answer their phone. Every missed call from a new prospect is a potential $500–$2,000 job handed to a competitor. After the work day, that same contractor must manually reconstruct what parts they used and what labor they performed to generate an invoice — often from memory, often on a cracked phone screen, often late at night.

Today's "solutions" make this worse, not better:
- **Live answering services** ($200–$400/month) take a message and nothing else. No job card. No follow-up automation. No connection to billing.
- **FSM suites** (Jobber, Housecall Pro) are built for 5–50 employee operations. A solo plumber doesn't need dispatcher views, route optimization for 8 trucks, or multi-tech scheduling. And they don't want to pay for it.
- **Standalone AI answering** (Rosie AI, Dialzara) handles calls but creates zero connection to the contractor's job management or invoicing workflow.
- **QuickBooks** was designed for accountants, not for a plumber logging a service call at 8pm after changing out a water heater.

No single tool — at any price point accessible to a solo operator — integrates AI call answering with job creation with invoicing with expense tracking. That gap is the product.

### Problem Impact

The financial cost of this fragmentation is measurable:

- **Missed calls:** 3–4 missed new-customer calls per week at $500–$2,000 per job = $6,000–$32,000 in lost annual revenue, conservatively
- **Subscription overhead:** Average solo contractor paying $230–$480/month for the fragmented toolset (answering service + QuickBooks + maybe a basic invoicing app)
- **Invoice delay:** Paper/manual invoicing averages 45-day payment collection vs. 12 days for digital-first contractors — a $33-day cash flow gap across every invoice
- **Administrative time:** 1–3 hours of after-hours administrative work per day that could be reduced to 15–20 minutes with automation

From r/skilledtrades: *"A lot of solo guys are paying for a platform when what they actually dread is one specific step: typing out descriptions and prices on a cracked screen after a long day on the tools."* The dread is real, the cost is real, and no tool is designed from the ground up to fix it.

### Why Existing Solutions Fall Short

| Category | Product | Root Failure |
|----------|---------|-------------|
| Live answering | Ruby, PATLive, MAP | Expensive humans doing a narrow job; no job/invoice integration |
| AI answering | Rosie AI, Dialzara | Great for call handling; zero connection to job management or billing |
| FSM suites | Jobber, Housecall Pro | Built for small teams; solo operators pay for features they resent |
| AI voice enterprise | Clairvo, Avoca AI | Priced for $4M+/year operations ($250/seat); structurally unaffordable for solo |
| Invoicing only | Joist, Invoice Simple | No AI, no call handling, no automation |
| Closest combo | Bizzen | Targets construction remodelers, not solo trades; no visible solo-tier pricing |

**The root failure is positioning:** every existing tool is built for either (a) a larger operation or (b) one piece of the problem. No product has looked at the solo trade contractor's day — calls, jobs, parts, invoices — as a single connected workflow to automate.

### Proposed Solution

**RingDesk** is a mobile-first app (iOS + Android) that closes the entire incoming-call-to-paid-invoice loop for solo trade contractors:

1. **AI call answering** — A trade-aware AI voice agent answers every call the contractor can't. It captures the caller's name, number, and problem in natural language, handles common FAQs ("Do you service my area?" / "What are your rates?"), and builds a complete call summary.

2. **Voicemail-to-job** — Every missed call automatically creates a job card in the app: customer name, callback number, problem description, timestamp. The contractor reviews their queue on their phone and schedules with one tap. Zero leads fall through the cracks.

3. **Voice-first invoicing** — When the job is done, the contractor speaks the description: "Replaced kitchen faucet, 1.5 hours, $90 service call, $65 parts." RingDesk auto-fills the line items from their saved price list, generates a PDF, and sends a Stripe payment link to the customer via SMS. Invoice delivered in under 90 seconds.

4. **Job expense tracking** — Each job has an expense log. Contractor photos a supply house receipt → OCR extracts the amount → it's logged against the job. The invoice automatically shows job margin. No manual bookkeeping.

5. **Customer history database** — Every call and job builds a persistent customer record. When a repeat customer calls back, the AI recognizes them and shows the contractor their service history before the callback.

This is the tool that lets a solo plumber say: "My AI answered the call while I was under a sink, created the job, and by the time I called the customer back, I already had their history on my screen."

### Key Differentiators

1. **Solo-operator pricing** — $79/month flat, no seat fees, no add-ons, no "dispatcher console" you'll never use. Designed for one person.

2. **End-to-end loop** — Missed call → AI answers → job card created → invoice generated → payment collected. No manual hand-off between apps.

3. **Trade-aware AI voice** — Pre-trained on HVAC, plumbing, and electrical terminology. Understands "my Carrier unit is short-cycling" and "my P-trap smells like sewer gas." Generic AI receptionists embarrass contractors in front of customers; RingDesk doesn't.

4. **Voicemail-to-job automation** — Not just call answering — every call becomes an actionable work item. This is the feature that makes the product sticky from day one.

5. **Voice-first invoicing** — The core differentiator on the invoicing side. Speak it, send it, get paid. No cracked-screen form-filling at 9pm.

6. **Data lock-in that earns itself** — Historical call recordings, job history, customer records, expense data, and payment history all accumulate in RingDesk. The longer a contractor uses it, the more valuable it becomes — and the harder it is to leave.

---

## Target Users

### Primary Users

#### Persona 1: Marcus — Solo HVAC Technician

**Background:** Marcus, 38, has run his own HVAC business for 11 years in suburban Texas. He grosses about $140K/year on residential service and repair work. He owns his own van, buys parts from Ferguson and Johnstone Supply, and does everything himself — including answering the phone, scheduling, and billing. His wife used to help with invoicing but stopped two years ago when she went back to work full-time.

**Current tools:** A live answering service at $280/month (he calls it "a voicemail that talks"), QuickBooks Self-Employed at $15/month (mostly for his accountant at tax time), and texting invoices as photos of paper forms.

**Daily experience of the problem:** Marcus misses 2–4 calls per work day because he's installing a system or diagnosing a heat pump. The answering service texts him a name and number. Sometimes he calls back within 2 hours; sometimes it's the next day. He estimates he loses 1–2 jobs a week to competitors who called back faster. His biggest dread is the end of day: sitting in his truck in the customer's driveway, trying to remember whether he used a 3-ton or 3.5-ton coil, reconstructing the work order from memory, then typing it into a note app to send later.

**What success looks like:** "I never worry about a call going to voicemail again, because I know the AI handled it. And after I wrap up a job, I just say what I did into my phone and the invoice goes out before I start my truck."

**Acquisition path:** Sees a demo in the "HVAC Technicians" Facebook group; free trial; converts within 2 weeks.

---

#### Persona 2: Sofia — Solo Plumber

**Background:** Sofia, 44, runs a licensed plumbing business in the Pacific Northwest. She specializes in emergency repairs and service calls; no new construction. Annual revenue ~$120K. She's tried Jobber twice and cancelled both times ("It's built for a company with a dispatcher, not for me").

**Current tools:** Joist (free tier) for invoices, a $195/month live answering service, and a whiteboard at home to track outstanding jobs.

**Daily experience of the problem:** Emergency calls are her highest-value work — a burst pipe at 11pm is a $600–$1,500 job with almost no competition for a plumber who answers. She misses those calls constantly because she's already under a sink somewhere. The answering service texts her an hour later. She's had customers tell her directly they called someone else because nobody answered.

**What success looks like:** "My phone never actually rings during a job anymore — the AI handles it and I get a notification. When I come up for air, I see exactly what every caller needed. And when I finish a job, the invoice goes out before the customer's even back inside their house."

**Acquisition path:** Finds RingDesk via a comparison post on r/ContractorsUS; converts directly from free trial.

---

#### Persona 3: Darnell — Solo Electrician

**Background:** Darnell, 51, master electrician in Atlanta running a solo shop for 16 years. Revenue ~$180K/year from panel upgrades, service calls, and small commercial work. He's the most tech-savvy of the target personas — uses Square for payments, tried a few scheduling apps.

**Current tools:** Square Invoices (free), no answering service (relies on voicemail), a Google Sheet for tracking active jobs.

**Daily experience of the problem:** Unlike Marcus and Sofia, Darnell doesn't pay for an answering service — he just misses calls and hopes they leave a voicemail. He loses the follow-up discipline: voicemails pile up, some get called back the same day, some don't. He knows he's leaving revenue on the table but hasn't found a tool worth paying for.

**What success looks like:** "I want to know that every single caller got a real response — not voicemail — and that I have all their info waiting for me. And I want to stop manually building invoices in Square; it's tedious."

**Acquisition path:** Sees a YouTube review video from an HVAC contractor who switched from an answering service to RingDesk; recognizes his own problem; signs up for trial.

---

### Secondary Users

**Trade business owners with 1 part-time employee** — When a solo contractor hires their first part-time helper (typically a spouse or apprentice), the job management and scheduling features become more valuable. These users are the natural upgrade path to a future "Crew Mode" tier.

**Trade accountants / bookkeepers** — Solo contractors often have a part-time bookkeeper or accountant who handles quarterly taxes. The job expense tracking and QuickBooks export (Phase 2) are built for this person. They influence the contractor's tool decisions at year-end.

---

### User Journey

#### Discovery → Activation → Habit Loop for Marcus (Primary Journey)

**Discovery:** Marcus sees a Facebook post in "HVAC Technicians" group: a 60-second demo video showing a missed call → AI answer → job card created → invoice sent in 90 seconds. The caption: "I cancelled my $280/month answering service last month." He clicks, reads the pricing page, starts a free trial.

**Onboarding (Day 1):** RingDesk provisions a local phone number. Marcus sets the AI's greeting ("Hi, you've reached Marcus HVAC. I'm on a job right now — tell me what you need and I'll call you right back."). He inputs his standard service rates: service call $95, hourly labor $85/hour. Setup takes 15 minutes. His old answering service gets his new RingDesk number as a forwarding target.

**First value moment (Day 3):** Marcus is installing a mini-split and his phone buzzes: "New job created from call — Jennifer R., needs AC service, says unit isn't cooling. Called at 2:17pm." He didn't hear his phone ring. The job card is already in his queue. He calls Jennifer back during lunch. She books the same afternoon. This is the "aha" moment: a lead he would have missed is now a $350 job.

**Core habit loop (Week 2–4):** Every completed job ends with Marcus saying into his phone: "Replaced capacitor and contactor on a Rheem 3-ton unit, service call $95, labor $85, parts $47." Invoice appears, he taps "Send." Customer gets a text with a payment link. By week 3, he's calling his answering service to cancel.

**Long-term:** At 90 days, Marcus has a database of 47 customer records with full service history. When repeat customers call, the AI greets them by name and RingDesk shows Marcus their last job. He starts using the "re-engage" feature (Phase 2) to remind customers about annual maintenance. His on-site review rate goes up because invoices include a Google review link.

---

## Success Metrics

### User Success Metrics

The North Star metric is **calls converted to paid jobs** — a direct measure of the core value proposition. Every other metric traces back to this.

| User Outcome | Leading Metric | Target |
|-------------|---------------|--------|
| No missed leads | AI call answer rate | >95% of calls answered without failure |
| Jobs created from calls | Voicemail-to-job conversion | >90% of calls produce a job card |
| Faster invoicing | Invoice creation time | <90 seconds from job completion tap |
| Faster payment | SMS payment link click-through | >60% of invoices paid via SMS link |
| Tool adoption | Week-1 retention | >80% of trial users still active after 7 days |
| Product stickiness | Month-3 retention | >60% of paying customers active at 90 days |

**Defining "aha moment" timing:** The first time a contractor sees a job card created from a missed call they didn't know they had, within the first 72 hours of the trial. This is the metric that predicts conversion to paid.

**Qualitative success signal:** Customer review language that includes "paid for itself in week one" or "cancelled my answering service." This is the AppSumo review copy that drives organic growth.

---

### Business Objectives

**12-Month Goals:**

| Objective | Target | Rationale |
|-----------|--------|-----------|
| MRR | $10,000 | 150 customers × $67 blended ARPU (mix of $79/mo + LTD conversions) |
| AppSumo LTD sales | 300–400 units at $79 | $23K–$32K upfront + community presence |
| Trial-to-paid conversion | >25% | Validated by strong Day-3 "aha moment" design |
| Churn | <5%/month | High switching cost (call history + customer database lock-in) |
| NPS | >50 | "Replaced my answering service" creates genuine promoters |
| LTD refund rate | <5% | AppSumo platform requirement; must maintain for continued listing |

**24-Month Goals:**

- $25K–$35K MRR with 350–500 paying customers
- 1,000+ LTD customers on upgraded plans ($49/month)
- AppSumo "Best of" category placement in Field Service
- Acquisition interest from Jobber / private equity at $3–$5M

---

### Key Performance Indicators

**Product KPIs (Weekly):**

- AI call success rate: % of inbound calls answered without dropped audio, hallucination, or hard failure
- Job card creation rate: % of calls that produce a correctly-structured job card
- Invoice send rate: % of jobs with a sent invoice within 24 hours of job completion
- Payment collection rate: % of invoices paid within 7 days

**Growth KPIs (Monthly):**

- New trial starts (target: 50+/month by month 3)
- Trial-to-paid conversion rate (target: >25%)
- Facebook group engagement rate per post (target: >20 comments on demo posts)
- YouTube review total view count (target: 50K+ across 3–5 trade review channels)

**Business KPIs (Monthly):**

- MRR net growth (new MRR − churned MRR)
- Average Revenue Per User (ARPU)
- Infrastructure cost per customer (target: <$35/month to maintain >50% gross margin)
- LTD vs. subscription mix (track to model long-term revenue vs. upfront cash)

**Lagging but critical (Quarterly):**

- AppSumo review score and volume
- G2/Capterra listing rating
- NPS survey score from active customers

---

## MVP Scope

### Core Features

The MVP ships with exactly **5 features**. No exceptions. Every other idea is explicitly deferred.

---

**Feature 1: AI Call Answering**

A trade-aware AI voice agent answers every call the contractor can't. The AI introduces itself in the contractor's name, captures the caller's name, callback number, and service need in natural language, and handles a configurable FAQ set (service area, rates, emergency availability). Every call is recorded and transcribed.

- Tech: Vapi.ai (telephony orchestration) + ElevenLabs (voice synthesis) + Deepgram (STT) + GPT-4o (dialogue)
- Pre-loaded trade terminology for HVAC, plumbing, and electrical
- Configurable greeting, name, and FAQ answers during onboarding
- Caller gets a friendly "you're all set, Marcus will call you back shortly" close

**Feature 2: Voicemail-to-Job Card**

Every AI-handled call automatically creates a job card: customer name, callback number, problem description (extracted by LLM), call timestamp, and call recording/transcript link. Cards appear in the contractor's job queue in the mobile app. One-tap to call back; one-tap to schedule; one-tap to archive.

- Job card structure: customer name, phone, address (if provided), service type, notes, status (New / Scheduled / In Progress / Complete)
- Push notification to contractor immediately on new job creation
- Repeat caller recognition: if the phone number already exists in the customer database, job card pre-populates customer history

**Feature 3: Voice-First Invoice Creation**

When a job is marked complete, the contractor speaks the job summary. RingDesk parses the description using the contractor's saved price list (labor rates, standard service items) and auto-fills line items. The contractor reviews, adjusts if needed, and taps "Send." Customer receives an SMS with a PDF invoice and a Stripe payment link.

- Voice parsing: contractor speaks → LLM extracts service type, labor hours, parts → maps to price list items
- Price list setup during onboarding: standard labor rate, emergency rate, common service items with prices
- Invoice output: branded PDF + SMS delivery + Stripe payment link
- Invoice status tracking: Sent / Viewed / Paid / Overdue (with auto-reminder after 7 days)

**Feature 4: Job Expense Tracking**

Each job card has an expense log. The contractor photographs a supply house receipt; OCR extracts the total; it's logged against the job. The invoice optionally displays job cost vs. invoice total for margin visibility. No manual data entry.

- Photo → OCR → auto-extracted amount → manual confirm before saving
- Expenses linked to job → visible on invoice review screen as job cost vs. revenue
- Not synced to any accounting software in MVP (Phase 2)

**Feature 5: Customer History Database**

Every call and job automatically builds a customer record: name, phone, address, complete job history, invoice history, and total lifetime spend. When a repeat caller calls back, the AI recognizes the number and the contractor sees the history before making the callback.

- Auto-built from calls and jobs — no manual entry required
- Caller ID matching on inbound calls
- Customer profile: contact info, job history, invoice total, notes
- Search and filter by name, phone, trade type, recency

---

### Out of Scope for MVP

The following are explicitly deferred. Building any of these before the 5 core features are production-stable constitutes scope creep.

| Feature | Deferral Rationale |
|---------|-------------------|
| QuickBooks / Xero sync | Contractors use QB for year-end taxes with an accountant; not needed day-to-day. Phase 2. |
| Outbound re-engagement campaigns | Powerful feature but requires a customer database that takes 60–90 days to populate first. Phase 2. |
| Multi-tech "Crew Mode" | Solo operators only for MVP; adding crew scheduling requires entirely different UX paradigm. Phase 2. |
| Scheduling / calendar integration | On-site booking is complex (availability windows, travel time). First confirm inbound call → job card loop is valuable without it. Phase 2. |
| Google Local Services Ads integration | High-value but requires Google partnership work and OAuth flows. Phase 2. |
| Maintenance agreement automation | HVAC/plumbing annual reminder feature. Requires populated customer history (see re-engagement above). Phase 2. |
| Payroll / subcontractor payments | Out of scope permanently for solo-operator tool. If crew mode is built in Phase 2, evaluate then. |
| Android tablet / web dashboard | Mobile app only for MVP. Web dashboard is a Phase 2 "office mode" feature for contractors who want a bigger screen at home. |

---

### MVP Success Criteria

The MVP is validated when **all three gates** are cleared:

**Gate 1 — Technical validation (by Beta, Week 7):**
- AI call answer rate ≥ 95% across 500+ test calls in HVAC, plumbing, electrical scenarios
- Voicemail-to-job card accuracy ≥ 90% (correct customer name, callback number, and service category extracted)
- Invoice creation time ≤ 90 seconds in user testing with 10 beta contractors
- Zero critical bugs (call drops, failed invoice sends, lost job cards) in 30 days of beta

**Gate 2 — User validation (by AppSumo launch, Week 12):**
- 10 beta users with ≥14 days of active usage; ≥7 would recommend to a fellow contractor (NPS proxy)
- At least 3 beta users have cancelled a competing service (answering service or invoicing app) as a result
- Week-1 trial retention ≥ 70% in soft launch cohort

**Gate 3 — Business validation (by Month 4–5):**
- 50+ paying customers
- MRR ≥ $2,500 (mix of LTD + subscriptions)
- AppSumo refund rate < 5%
- At least 10 unsolicited positive reviews on AppSumo or social channels

If any gate fails, do not proceed to Phase 2 feature development. Diagnose, fix, and re-test.

---

### Future Vision

**Phase 2 (Months 4–9): Deepen the loop**

- **Outbound re-engagement:** AI automatically sends a text or makes an outbound call to customers who haven't been seen in 11 months ("Hi, it's Marcus HVAC — time for your annual furnace checkup?"). High-margin recurring revenue driver for HVAC and plumbing.
- **QuickBooks / Xero export:** One-click export of all job revenue and expenses for tax season. Removes the last reason a solo contractor might keep QuickBooks active.
- **Google LSA integration:** Auto-create a job card from every Google Local Services Ads lead inquiry — not just phone calls. Closes the second-biggest lead channel.
- **Scheduling / calendar:** Simple availability calendar with customer-facing booking link. Reduces back-and-forth after the AI captures a lead.

**Phase 3 (Months 9–18): Expand the audience**

- **Crew Mode at $129/month:** 1 office person + up to 3 field techs. Separate roles, job assignment, dispatch view. This is the natural upgrade path as solo contractors grow.
- **Trade expansion:** Pest control, pool service, appliance repair, landscaping — same pain points, same feature set, different AI voice training corpus. Each vertical can be marketed and priced identically.
- **Trade-specific AI models:** As call volume grows, fine-tune the AI voice models on real trade conversations. This creates a moat that generalist AI answering services (Rosie, Dialzara) cannot replicate without trade-specific training data.
- **Maintenance agreement platform:** Sell and manage annual service agreements from within RingDesk. AI handles reminder calls and renewal scheduling. Transforms a transactional tool into a recurring revenue engine for the contractor.

**5-Year Vision:**

RingDesk becomes the operating system for solo and micro trade contractors. The AI manages the full customer lifecycle autonomously for routine jobs: new caller → AI qualifies and books → AI sends confirmation → contractor does the work → AI sends invoice → AI follows up for review → AI schedules next maintenance visit. The contractor's role is the licensed technical expert. Everything else is RingDesk.

The long-term defensibility is **data**: thousands of trade-specific call recordings, millions of job descriptions, hundreds of thousands of customer interactions — a training corpus that makes the AI progressively more accurate and trade-specific, and impossible for a new entrant to replicate without years of real usage data.

Potential acquisition target at Year 2–3: Jobber ($100M+ raised, targeting growth path from solo), private equity field service roll-ups, or a vertical SaaS holding company. The solo-to-crew expansion story makes the product more attractive as an acquisition at the 500–1,000 customer mark.

---

## Open Questions and Assumptions

### Assumptions Going In (Validate in Beta)

1. **AI voice quality assumption:** Vapi.ai + ElevenLabs produces voice quality that solo contractors find professional and representative of their business. Must be validated with 10+ contractors before AppSumo launch. If voice quality fails to meet their standard, the product fails regardless of features.

2. **Pricing assumption:** $79/month is the right price floor. The market research shows Rosie AI charges $49/month for phone-only, and Jobber charges $49/month for FSM-only. Combined product at $79/month should clear the ROI bar easily. Beta pricing should test this.

3. **LTD cap assumption:** A 50-call/month cap on the $79 LTD is restrictive enough to protect unit economics but permissive enough that most solo contractors (who average 30–60 calls/month during non-peak seasons) stay within it. Beta data on actual call volume will confirm or refute this.

4. **Voice invoicing assumption:** Solo contractors will use voice input to create invoices rather than typed form entry. This is the core UX bet. If contractors prefer typing, the voice-first invoicing feature must be re-evaluated.

### Open Questions

- Does the product need a web dashboard at launch, or is mobile-only acceptable? (Assumption: mobile-only is fine based on target persona research; validate with beta users)
- What is the actual average call volume for a solo HVAC/plumber/electrician per month? (Assumption: 60–100; actual data will determine LTD cap viability)
- Is the AI greeting customizable enough that contractors feel comfortable forwarding their existing business phone line? (Critical for activation — test in onboarding)
- What percentage of beta contractors would cancel their current answering service within 30 days? (Target: >50%; this is the clearest conversion signal)

---

## Appendix: Competitive Positioning Map

```
                    HIGH AI INTEGRATION
                           |
  Clairvo ($250/seat)      |    ◉ RingDesk ($79/mo)
  Avoca AI                 |    AI Phone + Invoicing
  Vemra                    |    for Solo Trades
                           |
  ——ENTERPRISE FOCUS———————+————————SOLO FOCUS————————
                           |
  Jobber ($49/mo)          |    Rosie AI ($49/mo)
  Housecall Pro ($79/mo)   |    Dialzara ($25/mo)
  ServiceM8 ($29/mo)       |    (phone-only)
                           |
                           |    Joist (free)
                    LOW AI  |    Invoice Simple ($6/mo)
                            |    (invoicing-only)
```

**RingDesk's unclaimed position:** High AI integration + Solo focus + Sub-$100/month. No existing product occupies this quadrant.

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-07 | Root (Automated Pipeline) | Initial product brief created from shortlisted idea (82/105) + market research |

**Input sources:**
- Shortlisted idea: `ideas/shortlisted/ai-phone-answering-invoicing-solo-contractors.md` (scored 82/105, first identified 2026-10-26)
- Market research: `_bmad-output/planning-artifacts/market-research-ai-solo-contractor-phone-invoicing.md` (completed 2026-12-07)

**Next step:** PRD creation (`create-prd` workflow) using this brief as the foundation.
