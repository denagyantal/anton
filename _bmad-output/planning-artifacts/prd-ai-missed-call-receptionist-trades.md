---
stepsCompleted: [
  "step-01-init.md",
  "step-02-discovery.md",
  "step-02b-vision.md",
  "step-02c-executive-summary.md",
  "step-03-success.md",
  "step-04-journeys.md",
  "step-05-domain.md",
  "step-06-innovation.md",
  "step-07-project-type.md",
  "step-08-scoping.md",
  "step-09-functional.md",
  "step-10-nonfunctional.md",
  "step-11-polish.md",
  "step-12-complete.md"
]
inputDocuments:
  - ideas/shortlisted/ai-missed-call-receptionist-trades.md
  - _bmad-output/planning-artifacts/research/market-ai-missed-call-receptionist-trades-research-2026-12-19.md
  - _bmad-output/planning-artifacts/brief-ai-missed-call-receptionist-trades.md
workflowType: prd
project_name: ai-missed-call-receptionist-trades
date: 2026-12-21
author: Root
classification:
  projectType: saas_b2b
  domain: home_services_field_service
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document: TradesLine AI

**Author:** Root
**Date:** 2026-12-21
**Project:** AI Missed-Call Receptionist & Dispatch for Trades
**Working Product Name:** TradesLine AI

---

## Executive Summary

Small trades contractors — HVAC, plumbing, electrical, cleaning — lose $45,000–$200,000/year because they cannot answer their phone while working on job sites. 74.1% of contractor calls go unanswered (NextPhone audit of 130,175 real calls). 82% of unanswered callers immediately call a competitor. 97% never leave voicemail. This is not an awareness problem — it is a physical impossibility problem: a technician inside a crawl space cannot answer a call.

TradesLine AI is a 24/7 AI-powered phone receptionist built exclusively for HVAC, plumbing, electrical, and cleaning contractors with 1–10 trucks. It answers every missed call with trade-specific intelligence, books appointments, dispatches emergencies, integrates with Jobber and Housecall Pro, and texts the owner a summary of every interaction — all for $49–$149/month flat-rate with no per-call fees.

The market is validated at scale: Avoca AI raised $125M at a $1B valuation (Kleiner Perkins) serving 10+ truck operations at $1,100–$3,500/month. The $49–$149/month segment for 1–5 truck shops is unoccupied by any well-funded, well-adopted product. Generic AI receptionists (Rosie, Goodcall) lack emergency triage, dispatch logic, and FSM integrations. FSM-native AI (Jobber AI Receptionist) is ecosystem-locked and conversation-capped. Human answering services are 10–40× the price. TradesLine fills a specific, documented gap.

**12-Month business target:** 200 paying customers at $100 ARPU = $20,000 MRR, bootstrapped.

### What Makes This Special

**Trades-specific emergency intelligence** is the core differentiator. Generic AI receptionists cannot distinguish "my furnace won't turn on and it's January at 11pm" (4-alarm emergency) from "I'd like a quote on a new HVAC unit" (scheduled estimate). TradesLine is pre-trained on HVAC/plumbing/electrical call scenarios with urgency classification — emergency, standard repair, maintenance, installation, follow-up — built into every call flow. This domain logic cannot be replicated by horizontal tools.

**Dispatch escalation cascade** turns AI answering into actual service delivery: after classifying an emergency, the system monitors technician acknowledgment and automatically escalates to backup techs if the primary doesn't respond within 5 minutes — mirroring professional answering service behavior at a fraction of the cost.

**FSM-native webhooks** — booked jobs pushed directly into Jobber job cards or Housecall Pro without Zapier — create switching costs that make TradesLine sticky. Once job bookings flow automatically into existing FSM workflows, the product becomes infrastructure.

**Price point economics**: at $49/month and an average HVAC job value of $1,200, one recovered call pays for 24 months of Starter plan. This ROI calculation is simple enough to put in a Reddit comment and generate organic acquisition.

**Proprietary call data moat**: every call handled builds a dataset of real trades-specific call flows, urgency patterns, and booking outcomes. This compounds over time into a training advantage that generic voice AI platforms cannot replicate with synthetic data.

## Project Classification

- **Project Type:** SaaS B2B (subscription service sold to small trades business owners)
- **Domain:** Home Services / Field Service Management
- **Complexity:** Medium — FSM API integrations (Jobber OAuth, Housecall Pro webhook), AI voice infrastructure (Vapi), SMS delivery (Twilio), subscription billing (Stripe), multi-tenant data isolation
- **Project Context:** Greenfield — no existing codebase
- **Primary Build Approach:** Lean bootstrapped SaaS; wedge at call answering alone; expand to dispatch integration

---

## Success Criteria

### User Success

A contractor using TradesLine AI succeeds when:

1. **Zero missed call anxiety**: The owner stops checking missed calls during jobs because they trust the AI is handling them. Measurable proxy: >80% of calls during work hours are handled by AI without manual owner follow-up.
2. **First recovered job within 7 days**: At least one job is booked via AI within the first week of setup that the owner would otherwise have missed. Measurable: at least one AI-booked job per customer in Week 1.
3. **10-minute setup**: Non-technical contractor can complete call forwarding setup and trade selection without calling support. Measurable: setup funnel completion rate >80% without support ticket.
4. **AI sounds professional**: Homeowner callers do not feel deceived or confused by the AI interaction. Measurable: <5% of AI-handled calls result in callback complaints to owner.
5. **Emergency calls dispatched correctly**: 100% of calls classified as emergencies result in owner/technician SMS notification within 60 seconds of call end.

### Business Success

| Milestone | Target | Measurement |
|-----------|--------|-------------|
| Month 2 | 25 paying customers | Stripe MRR |
| Month 2 | Trial-to-paid rate >25% | Trial cohort analysis |
| Month 3 | Monthly churn <8% | Stripe churn dashboard |
| Month 6 | 75 paying customers, $5,250 MRR | Stripe MRR |
| Month 6 | Jobber integration used by >40% of Pro customers | Integration activation rate |
| Month 6 | Monthly churn <5% | Stripe churn dashboard |
| Month 12 | 200 paying customers, $20,000 MRR | Stripe MRR |
| Month 12 | Monthly churn <3% | Stripe churn dashboard |
| Month 12 | Net Revenue Retention >110% | NRR calculation |
| Month 12 | LTV:CAC ratio >3:1 | Unit economics dashboard |

**Primary acquisition channel (Month 1–3):** Reddit community posts in r/HVAC, r/sweatystartup, r/Plumbing — organic "this paid for itself in a week" posts from early customers.

**AppSumo gate (Month 4–5):** Launch scheduling/dispatch module as $299 LTD to drive awareness and cash flow. Excludes AI call minutes (per-minute costs make unlimited LTD unviable).

### Technical Success

1. **AI call resolution rate**: >80% of calls handled to completion without requiring owner manual callback. Target >90% by Month 12.
2. **Call answer latency**: AI picks up within 2 seconds of forwarding trigger. No dead air.
3. **SMS delivery**: Owner summary text delivered within 60 seconds of call end. 99th percentile.
4. **Uptime**: 99.5% uptime for call answering. Downtime = missed calls = direct customer revenue loss.
5. **COGS per customer**: Gross margin >60% per Starter customer. Vapi costs at $0.082–$0.129/min mean 150-min Starter plan costs ~$12–$19/month. Must stay below $20 COGS at $49 price.
6. **Jobber/HCP webhook reliability**: >99% of Pro-tier booked jobs successfully pushed to FSM within 30 seconds of call end.

### Measurable Outcomes

The North Star Metric is **recovered call revenue per customer per month** — defined as: AI answered a call that would have been missed, that call became a booked job. Every other metric is a proxy.

Tracking mechanism: post-call owner text summary includes job type and booking status. FSM integration data (Pro tier) provides direct booking confirmation. Monthly NPS survey asks: "Did TradesLine pay for itself this month?"

**Success validation gate (required before Phase 2 investment):**
- 25 paying customers by end of Month 2
- Monthly churn below 10% for two consecutive months
- AI call resolution rate >80%
- Trial-to-paid conversion >25% for two consecutive weeks
- 5+ customers publicly or privately state "it paid for itself"
- Gross margin above 60% per Starter customer

## Product Scope

### MVP — Minimum Viable Product (Starter Tier, $49/month)

The MVP solves one problem: contractor misses a call, AI handles it, owner gets a text summary. Everything else is post-MVP.

**In scope:**
- Call forwarding setup (owner forwards business line to TradesLine number)
- AI answers after configurable ring delay (default: 4 rings / ~20 seconds)
- HVAC-specific call scripts (MVP trade only):
  - Emergency repair (no heat/no AC)
  - Standard repair request
  - New installation/replacement inquiry
  - Maintenance/tune-up request
  - Existing customer reschedule
  - Quote/estimate request
  - After-hours emergency (flags urgency)
- Appointment booking against owner-configured availability slots (no FSM sync)
- Double-booking prevention
- Customer confirmation text: "You're booked with [Business] for [Date/Time]."
- Owner SMS summary after every call: "[Name] called — [job type] — booked [Date/Time] OR requested callback. Number: [XXX]."
- 7-day free trial (full access, no credit card, capped at 30 minutes)
- Basic web dashboard: calls answered, jobs booked, minutes used, 30-day call recordings
- 150 AI minutes/month included

**Out of scope for MVP (see Phase 2 and Phase 3):**
- FSM integrations (Jobber, Housecall Pro, ServiceTitan)
- Emergency dispatch escalation cascade
- Plumbing, electrical, cleaning scripts
- Call analytics dashboard
- Outbound calling or SMS follow-up sequences
- Mobile app
- Multi-location / franchise support
- CRM functionality
- Invoice generation
- Voice cloning / custom AI voice
- Web chat / SMS intake channel
- Spanish language support

### Growth Features (Phase 2 — Pro/Growth Tiers, Month 4–6)

- Jobber OAuth integration: booked jobs pushed directly to Jobber as job cards
- Housecall Pro webhook integration
- Emergency dispatch escalation cascade: 5-minute SMS escalation to backup tech; 10-minute escalation to owner if no tech acknowledges
- Plumbing-specific scripts (second trade)
- Pro tier: $99/month, 500 minutes
- Growth tier: $149/month, 1,500 minutes
- Electrical scripts (Month 7–9)
- Cleaning/janitorial scripts (Month 7–9)
- AppSumo LTD launch (scheduling/dispatch module only, $299)

### Vision (Phase 3 — Months 12–24)

- ServiceTitan webhook integration
- Call analytics dashboard (peak call hours, job type breakdown, missed call recovery rate)
- Maintenance renewal outbound scripts (AI initiates outbound calls at 11-month mark)
- After-job review request automation
- After-job upsell scripts ("technician noted aging capacitor — schedule replacement?")
- SMS intake alongside voice (customers can text the business line)
- Adjacent vertical expansion: pest control, pool service, appliance repair
- UK/Canada/Australia launch
- TradesLine API for white-label embedding by FSM tools

---

## User Journeys

### Journey 1: Solo HVAC Owner — First Recovered Job (Primary Happy Path)

**Marcus, 42, one-truck HVAC owner.** Been on his own for 5 years. Phone is his entire business. July Tuesday, replacing a condenser unit in an attic for 6 hours. He can't answer calls. Last summer he estimated he lost $4,000+ in jobs during a single day like this.

**Discovery:** He sees a post in r/HVAC: "Built an AI receptionist for HVAC guys after losing a $3,000 job while in an attic. It paid for itself day 1." Reads the comments — other HVAC owners confirming similar experiences. Clicks the link.

**Trial signup (Day 1, 10 minutes):** Lands on landing page. Calls the demo number. Hears: "Thanks for calling Marcus's HVAC — are you calling about a repair, maintenance, or a new installation?" Impressed. Signs up for 7-day free trial. No credit card. Enters business name, phone number, trade (HVAC). Gets a forwarding number. Done.

**First recovered call (Day 2):** Marcus is in a crawl space. His phone rings at 10:17am. After 4 rings, the forwarding kicks in. He doesn't notice. At 10:24am, he gets a text: "[Jennifer Walsh] called — AC not cooling, wants repair ASAP — booked Thursday 2pm. Her number is 555-204-1891. I told her you'd confirm." Marcus texts Jennifer a confirmation. First recovered call. First job booked without picking up the phone.

**The "aha" moment (Day 4):** Three more call summaries in his inbox from Wednesday while he was replacing a condenser. He would have missed all three. He checks his calendar — 3 new bookings he didn't know about. He converts to paid before the trial ends. Total trial cost to TradesLine: ~$3 in Vapi minutes.

**Routine (Month 2+):** Call summaries arrive throughout the day. Marcus reviews them during lunch. He's stopped worrying about missed calls. It's invisible infrastructure.

**Journey reveals requirements for:** call forwarding setup, AI call handling, HVAC scripts, appointment booking, owner SMS notification, basic dashboard, trial management.

---

### Journey 2: 3-Truck Plumbing Owner — FSM Integration Conversion (Pro Tier Path)

**Diane, 38, runs a 3-truck plumbing business.** Two technicians working for her. Uses Jobber. Part-time bookkeeper handles calls 3 days/week at $18/hour ($1,800–$2,400/month). Evenings and weekends: uncovered. A Saturday plumbing emergency call that goes to voicemail is $850–$1,200 in revenue walking to a competitor.

**Discovery:** She finds the product through a Jobber community forum post. "AI receptionist that pushes jobs directly into Jobber — no manual entry." That's the hook.

**Trial (Day 1–2):** Signs up. Sets up call forwarding. Selects "plumbing" trade (available on Pro tier at Month 4+). Goes to Settings → Integrations → connects Jobber via OAuth. Takes 3 minutes.

**The conversion moment (Day 3):** Test call from her personal phone. AI answers, books a job for "Tuesday at 10am." She opens Jobber. The job card is there. Customer name, job type, time slot. No manual entry. She upgrades to Pro ($99/month) on the spot.

**Month 3:** She cancels the part-time bookkeeper role. Net gain: $1,700+/month in reduced labor costs before counting recovered call revenue. ROI is unambiguous.

**Journey reveals requirements for:** FSM OAuth integration setup, plumbing-specific scripts, job card creation webhook, Jobber API connectivity, Pro tier upgrade flow, integration settings UI.

---

### Journey 3: 5-Truck HVAC Owner — After-Hours Emergency Coverage

**James, 51, runs 5 HVAC trucks with Housecall Pro.** Has an office manager who handles calls 8am–5pm. After 5pm: phone tree that most callers hang up on. He estimates 30–40% of after-hours emergency calls go unanswered or to competitors. During summer surge, this is his biggest revenue leak.

**Discovery:** Hears about TradesLine from another owner at an HVAC trade association meeting. After-hours-only mode at $99/month that integrates with Housecall Pro.

**Setup:** Configures TradesLine to handle calls only after 5pm weekdays and all day weekends (after-hours mode). Connects Housecall Pro via webhook. Sets two backup technicians for dispatch escalation.

**First emergency call (Week 1):** Saturday 11pm, homeowner calls: "No heat, temperature dropping, have a baby." TradesLine AI answers, classifies as emergency, books on-call tech slot, texts the on-call tech: "[Smith household, 847 Oak Ave] — emergency HVAC call, no heat with infant. Reply Y to confirm." Tech confirms within 2 minutes. AI texts homeowner: "Your technician is on the way." Job card appears in Housecall Pro.

**Value to James:** His office manager handles all daytime calls unchanged. TradesLine only activates after hours. $99/month eliminates the after-hours revenue leak. He'd have paid $450+/month for a live answering service.

**Journey reveals requirements for:** after-hours scheduling mode (time-based activation), Housecall Pro webhook integration, emergency dispatch escalation cascade, backup technician SMS alerts, escalation acknowledgment mechanism, multi-tech configuration.

---

### Journey 4: Homeowner Caller — End-User Call Experience

**Sarah, 34, homeowner.** Her AC stopped working on a Tuesday afternoon in July. She's tried two HVAC companies who didn't answer. She calls a third: Marcus's HVAC.

**The call:** After 4 rings: "Thanks for calling Marcus's HVAC. I'm their AI assistant and I can help book a service call or take a message. Are you calling about a repair, a new installation, or maintenance?"

Sarah: "My AC stopped working."

"I'm sorry to hear that — I can get you booked quickly. Can you describe what's happening? Is it blowing warm air, making a noise, or not turning on at all?"

Sarah: "It's blowing warm air."

"Got it — sounds like a cooling issue. I have an appointment available Thursday at 2pm or Friday at 10am. Which works better for you?"

Sarah: "Thursday at 2pm."

"Perfect. I've booked you in for Thursday at 2pm. What's the best number to reach you, and can I get your address?" [collects info]

"You're confirmed for Thursday at 2pm. You'll get a text confirmation in a few minutes. Marcus will contact you if anything changes. Is there anything else I can help you with?"

Sarah gets a confirmation text 45 seconds later.

**What makes or breaks this journey:** The AI must sound natural, not robotic. It must not make Sarah feel deceived. It must confirm the appointment clearly and immediately. 85% of callers accept AI handling if they receive confirmation within 60 seconds.

**Journey reveals requirements for:** natural-sounding voice (Vapi configuration), information collection (name, address, contact number), customer confirmation SMS, graceful AI conversation flow, escalation path if caller is confused or hostile.

---

### Journey 5: Backup Technician — Emergency Dispatch Receipt

**Carlos, 29, backup HVAC tech** who works for Marcus 3 days/week. He's on the roster as backup for evenings and weekends.

**Receives dispatch (10:47pm Saturday):** Gets SMS from TradesLine: "EMERGENCY DISPATCH — Marcus's HVAC. Customer: Rodriguez family, 1247 Maple St. No heat, thermostat dead. Customer phone: 555-491-2234. Reply Y to accept or N to decline."

**Acknowledges:** Carlos replies "Y". Gets back: "Confirmed. Customer has been notified you're on the way. Job added to Jobber."

**If no response in 5 minutes:** System sends second SMS to Carlos. If no response in another 5 minutes, escalates to Marcus.

**Journey reveals requirements for:** technician roster management, emergency SMS dispatch with job details and address, acknowledgment mechanism (Y/N reply parsing), escalation timer and cascade logic, multi-tech priority ordering.

---

### Journey Requirements Summary

| Journey | Capabilities Revealed |
|---------|----------------------|
| Solo HVAC owner — recovered call | Call forwarding, AI answering, HVAC scripts, booking, owner SMS, dashboard, trial |
| 3-truck plumbing — FSM integration | Jobber OAuth, plumbing scripts, job card webhook, Pro upgrade flow |
| 5-truck after-hours coverage | Time-based activation, HCP webhook, dispatch cascade, backup tech roster |
| Homeowner call experience | Voice quality, information collection, customer confirmation SMS, graceful AI flow |
| Backup tech dispatch receipt | Emergency SMS alerts, acknowledgment parsing, escalation timer, tech roster |

---

## Domain-Specific Requirements

### Regulatory & Legal Compliance

**Call Recording Laws (All States):**
- Inbound calls to TradesLine numbers: one-party consent applies at federal level (federal wiretap law); 11 states require all-party consent (CA, CT, FL, IL, MD, MA, MI, MT, NH, OR, WA).
- **Requirement:** All calls must include an automated disclosure at start: "This call may be recorded for quality and service purposes." Activated by default; cannot be disabled.
- Recordings stored for 30 days. Owner can access via dashboard. Auto-deleted after 30 days.

**TCPA Compliance (Outbound SMS):**
- Owner notification texts (summaries) are business SMS from a recognized business number to an opted-in customer — TCPA compliant.
- Customer confirmation texts are transactional; triggered by customer-initiated call — TCPA compliant.
- Emergency dispatch texts to technicians: intra-business communication, not regulated under TCPA.
- Future outbound calling (Phase 3 renewal sequences) will require explicit opt-in collection — out of scope for MVP.

**PCI-DSS (Subscription Billing):**
- Stripe handles all payment card data. TradesLine never stores raw card numbers.
- Requirement: payment collection entirely delegated to Stripe Checkout / Stripe Billing. No custom card input forms.

**Data Retention:**
- Call recordings: 30 days, then automatic deletion.
- Call metadata (caller ID, duration, job type, outcome): retained for life of account for analytics.
- Customer information collected during calls (name, address, phone): retained for life of account; visible in call logs.
- Upon account cancellation: 30-day data export window, then deletion.

### Technical Constraints

**Vapi Voice AI:**
- Vapi handles speech-to-text, LLM inference, and text-to-speech. TradesLine provides the assistant configuration (system prompt, call flow scripts, tool definitions).
- Vapi cost: $0.082–$0.129/min fully loaded. Starter plan 150-min limit = max $19.35/month COGS at ceiling.
- Vapi's default voices (ElevenLabs, OpenAI TTS) are acceptable quality for MVP. Custom voice cloning is Phase 2.
- TradesLine must handle Vapi webhook events: call started, call ended, tool call (booking, emergency flag), transcript available.

**Twilio SMS:**
- SMS for owner summaries and customer confirmations.
- Twilio A2P 10DLC registration required for US business SMS (campaign registration ~2 weeks).
- Must complete 10DLC registration before launch to avoid carrier filtering.
- Estimated SMS cost: ~$0.0079/message. At 20 SMS/month per customer = $0.16/month COGS.

**Jobber API:**
- OAuth 2.0 authorization flow. Jobber uses a GraphQL API.
- TradesLine needs: create job, list available time slots, check for existing customer records.
- Jobber API rate limits: 100 requests/minute per OAuth token.
- Jobber's AI Receptionist feature exists but caps at 30 conversations/month — TradesLine is not competing for the same feature slot; it's a separate forwarding number.

**Housecall Pro API:**
- REST API with OAuth 2.0.
- TradesLine needs: create job/appointment, list employees (for dispatch roster), check schedule.
- HCP API stability: more mature than Jobber's, REST endpoints well-documented.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**1. Trades-Specific Emergency Intelligence (Domain AI, Not General AI)**
No horizontal voice AI tool (Vapi assistant, OpenAI Realtime API) ships with built-in trades urgency classification. TradesLine's innovation is not voice quality — it's the domain knowledge layer: a system prompt and call flow tree that understands the semantics of "no heat in January at night with kids" versus "want a quote on a new system." This maps natural language to urgency levels (emergency/urgent/standard/inquiry) that trigger different post-call actions.

**Validation approach:** A/B test AI call resolution rates (calls completed without callback) for trades-trained vs. generic assistant on first 100 calls per new customer.

**Fallback:** If trades-specific scripts underperform generic handling, expand script coverage per trade. The underlying Vapi infrastructure is unchanged.

**2. Dispatch Escalation Cascade (Service Reliability, Not Just Answering)**
Existing AI receptionists stop at "call answered." TradesLine extends to "emergency resolved" via automated cascade: AI answers → classifies emergency → dispatches primary tech → monitors acknowledgment → escalates to backup → escalates to owner. This mirrors human answering service dispatch behavior, automated.

**Novel combination:** Vapi call events + Twilio SMS + stateful timeout logic + Jobber/HCP job creation in a single low-latency pipeline.

**Validation approach:** Track dispatch acknowledgment rates and time-to-acknowledgment in first 50 emergency dispatches. Target: 90% acknowledged within 10 minutes.

**3. FSM-Native Integration Without Zapier**
The market assumption has been that FSM integrations require Zapier (generic automation layer). TradesLine ships Jobber and Housecall Pro as first-class OAuth integrations — job cards created natively, no middleware required. This reduces setup friction and improves reliability (no Zapier subscription, no webhook chaining).

### Market Context & Competitive Landscape

As of December 2026, four independent builders are validating the same thesis on HN and Indie Hackers within the same month: KraftunAI (Czech market, first paying customers), OneClickBuddy (live demo lines), Conduit AI (14-day trial, paying users), Dolfyn AI (dispatch API integrations). Rezora IO (YC Fall 2026) reached $23K MRR with 20% week-over-week growth. This is a market timing moment: the voice AI commodity wave is arriving, but vertical depth + FSM integration is not commoditized.

The defensible moat is not voice quality (Vapi is a commodity) — it is the proprietary call recording dataset built over time and the network of FSM integrations that create switching costs.

### Risk Mitigation

| Innovation Risk | Probability | Mitigation |
|-----------------|-------------|------------|
| Vapi voice quality below expectations | Low | A/B test before launch with real contractors; Vapi's voices are ElevenLabs-grade |
| Avoca expanding downmarket ($49-$149 tier) | Medium | Build FSM stickiness first; Avoca's sales motion is enterprise; unlikely to pivot quickly |
| Jobber shipping native AI with no caps | Medium | Multi-FSM strategy (HCP + ST) reduces single-platform risk |
| Generic AI voice commoditizing completely | High (long-term) | Proprietary call data + emergency triage logic + FSM integrations are not replicable with commodity APIs |
| TCPA compliance for future outbound | Low (MVP) | Outbound calling deferred to Phase 3; inbound-only MVP is compliance-safe |

---

## SaaS B2B Specific Requirements

### Multi-Tenancy

- Each contractor account is a fully isolated tenant.
- Tenant isolation applies to: call recordings, booking calendars, availability slots, FSM OAuth tokens, technician rosters, billing data.
- No cross-tenant data access. No shared phone numbers across tenants.
- Each tenant receives a dedicated Twilio phone number (forwarding target).

### Subscription & Billing

| Tier | Price | Minutes | Key Features |
|------|-------|---------|--------------|
| Starter | $49/month | 150 AI minutes | HVAC scripts, text summaries, basic booking, dashboard |
| Pro | $99/month | 500 AI minutes | + Jobber/HCP webhook, emergency dispatch cascade, plumbing scripts |
| Growth | $149/month | 1,500 AI minutes | + Multi-trade scripts, analytics dashboard, electrical/cleaning |
| LTD | $299 one-time | n/a | Scheduling/dispatch module only (excludes AI call minutes) |

- Overage pricing: $0.15/min over included minutes (Starter and Pro), $0.12/min (Growth).
- 7-day free trial: full Starter feature set, no credit card required, capped at 30 minutes total.
- Trial-to-paid: automatic Stripe Checkout prompt on Day 6 of trial.
- Plan upgrades: instant, prorated. Downgrades: at next billing cycle.
- Cancellation: account active until end of billing period; no prorated refunds.
- Usage metering: Vapi call minutes tracked per tenant per billing period. Dashboard shows real-time minutes remaining.

### Role-Based Access

| Role | Capabilities |
|------|-------------|
| Owner | Full account access; configure call forwarding, scripts, availability, billing, integrations, tech roster |
| Backup Technician | Receives dispatch SMS; no dashboard access; acknowledges via SMS reply |

MVP: owner role only via web dashboard. Backup tech interaction is SMS-only (no login required).

### Onboarding Funnel

1. Enter business name and phone number
2. Select primary trade (HVAC for MVP)
3. Configure availability slots (days/times available for bookings)
4. Get forwarding number — instructions shown for iPhone and Android call forwarding
5. Test: system places a silent test call to verify forwarding works
6. Done — first real call can be handled immediately

Target: 10-minute onboarding with zero support contact required.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the product must generate real revenue from real customers before any Phase 2 investment. The wedge is call answering alone: answer the call, book the job, text the owner. The FSM integration (the sticky feature) is deferred to Phase 2 to avoid complex OAuth plumbing in the MVP.

**Resource Requirements:** 1 technical founder + Vapi + Twilio + Stripe. No dedicated design resource for MVP (simple functional UI acceptable). No human answering service partnership needed.

**MVP Validation Gates (must all pass before Phase 2 investment):**
1. 25 paying customers by end of Month 2
2. Monthly churn below 10% for two consecutive months
3. AI call resolution rate >80%
4. Trial-to-paid conversion >25% for two consecutive weeks
5. 5+ customers confirm "it paid for itself"
6. Gross margin >60% per Starter customer

### MVP Feature Set (Phase 1 — Starter Tier)

**Core User Journeys Supported:**
- Solo contractor, missed call → AI answers → owner text summary → job booked ✓
- Homeowner calls → AI handles → customer confirmation text ✓

**Must-Have Capabilities:**
- Inbound call forwarding reception (Twilio number per tenant)
- Vapi AI assistant with HVAC call flow scripts
- Availability slot configuration (manual calendar input)
- Appointment booking with double-booking prevention
- Owner SMS notification after every call
- Customer confirmation SMS post-booking
- 7-day free trial (capped at 30 minutes)
- Stripe subscription management (Starter plan only)
- Basic usage dashboard (calls, bookings, minutes)
- Call recordings with 30-day retention
- Mandatory call recording disclosure
- 10DLC-registered SMS delivery

### Post-MVP Features (Phase 2 — Months 4–9)

**Pro Tier ($99/month):**
- Jobber OAuth integration (job card creation webhook)
- Housecall Pro webhook integration
- Emergency dispatch escalation cascade (5-minute SMS escalation)
- Backup technician roster configuration
- Plumbing-specific scripts

**Growth Tier ($149/month):**
- Electrical scripts
- Cleaning/janitorial scripts
- Call analytics dashboard
- After-hours scheduling mode (time-based AI activation)
- AppSumo LTD offering (scheduling/dispatch module, $299)

### Post-MVP Features (Phase 3 — Months 12–24)

- ServiceTitan webhook integration
- Outbound maintenance renewal calling (annual HVAC reminders)
- After-job review request automation
- After-job upsell script integration
- SMS intake alongside voice
- Adjacent verticals: pest control, pool service, appliance repair
- UK/Canada/Australia launch

### Risk Mitigation Strategy

**Technical Risks:**
- *Vapi call quality below expectations*: Mitigation — demo number A/B tested with 5 real contractors before launch. Launch blocked if satisfaction <4/5.
- *Jobber API rate limits blocking FSM sync*: Mitigation — async webhook queue with retry logic; Jobber sync happens post-call, not in real-time.
- *10DLC registration delay blocking SMS at launch*: Mitigation — begin registration Week 1 of development; 2-week lead time required.

**Market Risks:**
- *Avoca downmarket expansion*: Mitigation — build FSM stickiness (Jobber/HCP integrations) before Avoca would reach this segment; at least 12 months lead time.
- *Jobber removing conversation cap and offering free unlimited AI*: Mitigation — multi-FSM strategy; Jobber customers are only a portion of target market.

**Resource Risks:**
- *Single founder technical bottleneck*: Mitigation — Vapi handles all voice AI complexity; Twilio handles SMS; Stripe handles billing. MVP core logic is call routing + script config + SMS dispatch, achievable in 3–4 weeks.
- *High Vapi COGS at scale*: Mitigation — 150-min cap on Starter automatically limits exposure. Monitor average usage/customer in first 30 days; adjust cap or pricing if necessary.

---

## Functional Requirements

### Call Reception & Routing

- FR1: System can receive inbound calls forwarded from contractor's business number to a TradesLine-assigned phone number
- FR2: System can configure the number of rings before AI picks up (default 4 rings / ~20 seconds)
- FR3: System can route calls to AI assistant or voicemail based on account status (active, trial, suspended)
- FR4: System can handle concurrent inbound calls per tenant without queuing (Vapi handles concurrency)
- FR5: System can play mandatory recording disclosure at start of every AI-handled call
- FR6: Contractor can configure after-hours-only mode (AI activates only outside specified business hours)

### AI Conversation & Trade Intelligence

- FR7: AI assistant can greet callers with contractor's business name and trade-specific opening
- FR8: AI assistant can classify calls into urgency levels: emergency, urgent repair, standard repair, maintenance, installation inquiry, quote request, existing customer follow-up
- FR9: AI assistant can collect required booking information: caller name, contact number, service address, preferred appointment window
- FR10: AI assistant can present available appointment slots to caller from contractor's configured availability
- FR11: AI assistant can confirm appointment bookings and read back details to caller
- FR12: AI assistant can handle at least 7 HVAC-specific call scenarios (MVP trade)
- FR13: AI assistant can handle at least 5 plumbing-specific call scenarios (Phase 2)
- FR14: AI assistant can handle at least 5 electrical-specific call scenarios (Phase 2)
- FR15: AI assistant can gracefully end calls where caller is unresponsive or hangs up
- FR16: AI assistant can take a callback message if caller prefers not to book immediately

### Appointment & Availability Management

- FR17: Contractor can configure available booking slots (days, times, duration) via web dashboard
- FR18: System can prevent double-booking of the same time slot
- FR19: Contractor can mark time slots as unavailable (blocked time)
- FR20: System can display current week's bookings in a simple calendar view on dashboard
- FR21: Contractor can manually add, edit, or cancel bookings via dashboard

### Notifications & Communications

- FR22: System can send contractor an SMS summary within 60 seconds of every AI-handled call
- FR23: System can send customer a booking confirmation SMS within 60 seconds of appointment booking
- FR24: System can include job type, customer name, booked time, and customer phone number in contractor SMS summary
- FR25: Contractor can view call summaries in chronological order via dashboard

### Emergency Dispatch (Phase 2)

- FR26: System can identify emergency-classified calls and trigger dispatch workflow
- FR27: System can send emergency dispatch SMS to designated primary technician with customer name, address, job description, and customer phone number
- FR28: Technician can acknowledge dispatch by replying "Y" to dispatch SMS
- FR29: System can automatically escalate to backup technician if primary does not acknowledge within 5 minutes
- FR30: System can automatically notify contractor owner if no technician acknowledges within 10 minutes
- FR31: Contractor can configure ordered technician roster (primary, backup 1, backup 2) via dashboard

### FSM Integration (Phase 2)

- FR32: Contractor can connect Jobber account via OAuth 2.0 flow from dashboard
- FR33: System can create Jobber job card upon confirmed booking, including: customer info, job type, urgency classification, appointment time
- FR34: Contractor can connect Housecall Pro account via OAuth 2.0 flow from dashboard
- FR35: System can create Housecall Pro appointment upon confirmed booking with equivalent details
- FR36: System can display FSM sync status (success/failure) for each booking in dashboard
- FR37: System can retry failed FSM webhook pushes up to 3 times before flagging for manual review

### Account, Billing & Onboarding

- FR38: Prospective customer can sign up for 7-day free trial without credit card
- FR39: System can provision a dedicated Twilio phone number per new tenant during signup
- FR40: Contractor can complete onboarding (trade selection, availability setup, call forwarding configuration) in a single guided flow
- FR41: System can send in-app call forwarding instructions for iPhone and Android
- FR42: System can verify call forwarding is working via silent test call during onboarding
- FR43: System can present Stripe Checkout for paid plan upgrade on Day 6 of trial
- FR44: Contractor can upgrade, downgrade, or cancel subscription via dashboard
- FR45: System can track AI minutes used per billing period and display remaining minutes to contractor

### Dashboard & Recording Access

- FR46: Contractor can view total calls answered, jobs booked, and minutes used for the current billing period
- FR47: Contractor can access call recordings for the past 30 days
- FR48: Contractor can read call transcripts for each recorded call
- FR49: System can automatically delete call recordings older than 30 days
- FR50: Contractor can export call log data (CSV) for a specified date range

---

## Non-Functional Requirements

### Performance

- Call answer latency: AI must pick up within 2 seconds of Vapi receiving the forwarded call. No dead air period.
- SMS delivery: Owner summary and customer confirmation texts must be delivered within 60 seconds of call end. P99 target.
- FSM webhook latency: Jobber/HCP job cards must be created within 30 seconds of call end. P95 target.
- Dashboard load time: Primary dashboard page loads within 2 seconds. P95 target.
- Booking confirmation: AI confirms appointment to caller within the same call session (no async confirmation).

### Security

- All call recordings stored in encrypted object storage (AES-256 at rest).
- All API communication over HTTPS/TLS 1.2+. No unencrypted HTTP endpoints.
- Vapi API keys, Twilio credentials, and FSM OAuth tokens stored in environment secrets, not in codebase or database plaintext.
- Tenant isolation: SQL queries must be scoped to tenant ID at application layer. No cross-tenant data accessible via API.
- PCI compliance: payment card data never touches TradesLine infrastructure; all card handling delegated to Stripe.
- FSM OAuth tokens stored encrypted per tenant; refresh token rotation handled automatically.
- Dashboard protected by password authentication + email verification. No unauthenticated access to call data.

### Reliability

- Call answering uptime: 99.5% monthly uptime for the call reception endpoint. Downtime = direct customer revenue loss.
- SMS delivery rate: 99%+ delivery rate for owner summary texts (via 10DLC-registered number).
- FSM integration: Failed webhook pushes automatically retried 3× with exponential backoff before alerting contractor.
- Vapi dependency: If Vapi is unreachable, calls fall through to contractor's original voicemail (call forwarding only activates when Vapi is healthy). Error state must not answer the call and play dead air.

### Scalability

- Initial scale target: 500 concurrent AI call sessions (Vapi handles this natively via their infrastructure).
- Database: designed for 10,000 tenants from day one; no single-tenant-optimized queries.
- SMS volume: Twilio handles scale automatically. No queuing infrastructure needed at MVP scale.
- File storage: call recordings at ~500KB/min × 150 min/customer/month × 200 customers = ~15GB/month. S3 with lifecycle rules handles this at negligible cost.

### Integration Reliability

- Jobber API: GraphQL queries must handle rate limiting (100 req/min per token) with request queuing.
- Housecall Pro API: REST calls must handle 429 responses with retry-after backoff.
- Vapi webhooks: must be idempotent — duplicate webhook events (Vapi guarantee: at-least-once delivery) must not create duplicate bookings or SMS messages.
- Twilio webhooks: same idempotency requirement for dispatch acknowledgment parsing.

### Accessibility

- Web dashboard must meet WCAG 2.1 Level AA for primary contractor-facing pages (onboarding, dashboard, settings).
- MVP: basic accessibility (semantic HTML, keyboard navigation, sufficient color contrast). Screen reader optimization deferred to Phase 2.
- AI call flow: verbal communication is the primary channel; no visual accessibility requirements apply to the voice interface itself.

---

*PRD created: 2026-12-21*
*Source documents: Shortlisted Idea (Score: 90/105), Market Research Report (2026-12-19), Product Brief (2026-12-20)*
*Next step: Create Architecture using /bmad-bmm-create-architecture*
