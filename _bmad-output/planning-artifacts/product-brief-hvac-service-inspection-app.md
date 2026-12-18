---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/hvac-service-inspection-app.md
  - _bmad-output/planning-artifacts/market-research-hvac-service-inspection-app.md
workflowType: product-brief
lastStep: 6
project_name: hvac-service-inspection-app
user_name: Root
date: 2026-12-18
author: Root
---

# Product Brief: HVAC Service Inspection App

---

## Executive Summary

HVAC service technicians at 1–10 person shops lose $280–$420 in upsell revenue on every service call — not because they don't find problems, but because converting a hand-written inspection note into a follow-up quote requires 15 minutes of re-entry work back at the office. By that point, the homeowner has moved on. The app gets built, the quote gets ignored, and the opportunity dies.

**The HVAC Service Inspection App** is a mobile-first inspection tool that eliminates this gap entirely. A tech arrives on site, selects the system type, taps through a purpose-built HVAC checklist, snaps photos of problem areas, and captures a signature — all in under 5 minutes. The app then auto-generates a branded PDF service report emailed to the homeowner *before the truck leaves the driveway*, and simultaneously creates a follow-up quote for every "needs-attention" item with zero re-entry.

The result is a tool that pays for itself with the first converted upsell, priced as a one-time lifetime deal ($79) that maps directly to how HVAC tradespeople think about tool purchases — not as a subscription rental, but as professional equipment they own.

No current product occupies the intersection of (a) HVAC-specific vocabulary, (b) auto-quote-from-inspection with zero re-entry, and (c) indie pricing ($29/month or $79 LTD). The window is open, the market is large (115,000+ addressable small shops), and the buyer channel is reachable (r/HVAC, AppSumo, HVAC-Talk forums). The 3–5 week MVP scope is validated and tightly bounded: checklist → photo → PDF report → auto-quote → signature → tech dashboard.

---

## Core Vision

### Problem Statement

HVAC service technicians — especially at 1–10 person shops — still run their core field workflow on paper checklists, clipboard notes, and hand-written service reports. When a tech finds a problem during a service call, there is no digital path from "item flagged on checklist" to "follow-up quote in the homeowner's inbox." The tech notes the issue on paper, drives back to the office, manually re-enters the finding into quoting software, and emails a quote — hours or days later. By then, the moment has passed.

The problem is not that techs don't find issues. They find them constantly. The problem is that there is no tool, priced for a small shop, that closes the loop from inspection finding to sent quote while the tech is still on the job site.

### Problem Impact

**For the technician:** 15+ minutes of re-entry work per job. Inspection notes that get lost, left in the truck, or typed up a week later. No searchable job history. No digital trail for warranty disputes.

**For the homeowner:** A hand-written form they can't read. No professional record of what was inspected and what was found. No baseline for the next service call. Verbal upsell recommendations that land as "the tech said something might need replacing" rather than a written quote they can act on.

**For the shop owner:** Revenue that walks out the door on every truck. Quotes that never get generated because the friction of creating them post-visit is too high. No visibility into how many follow-up opportunities each tech is surfacing vs. converting.

**Quantified:** The average HVAC service tech leaves $280–$420 in upsell revenue per call uncollected. At 5 calls per day, 5 days per week, that is over $70,000 per tech per year in recoverable revenue. The only thing between finding the problem and billing for the fix is the right tool at the right moment.

### Why Existing Solutions Fall Short

**Enterprise FSM suites (ServiceTitan, FieldEdge):** Priced at $3,500–5,000/month with $5,000–50,000 implementation fees. Built for 20+ truck operations. Overkill in every dimension for a 1–5 tech shop. The 65% of small HVAC businesses not using any FSM software aren't avoiding software — they're avoiding the wrong software.

**Mid-market FSM (Housecall Pro, Jobber):** Have inspection form modules, but they are generic form builders with no HVAC vocabulary (no refrigerant type, tonnage, AHU location, coil condition). Do not auto-generate quotes from inspection findings — that link still requires re-entry. Priced at $79–329/month, which is above willingness-to-pay for a 1–3 tech shop.

**Generic inspection tools (GoFormz, iAuditor):** Priced for enterprise compliance teams, not field technicians. Require custom template building. Have no HVAC logic built in. The cheapest GoFormz tier is $499/month.

**Photo tools (CompanyCam):** Excellent photo documentation and PDF generation, but no inspection logic, no checklist, no auto-quote. Photos without findings don't create quotes.

**DocMyHVAC (free):** The closest to the right idea — HVAC-specific documentation built by a field tech. But no auto-quote from findings, limited checklist logic, and no business model signal (which means no development investment). The free tier is both its strength and its ceiling.

**The gap:** No tool at an indie price point converts inspection line items into a quote automatically, in HVAC-specific vocabulary, with zero re-entry. That is the product.

### Proposed Solution

A mobile-first HVAC inspection app with five tightly integrated flows:

1. **Arrive & select** — Tech opens the app, starts a new job, selects system type (AC, furnace, heat pump, mini-split, new install walkthrough). The appropriate pre-built HVAC checklist loads automatically.

2. **Inspect & document** — Tech taps through checklist items in HVAC vocabulary (refrigerant type, system age, tonnage, AHU location, filter MERV rating, coil condition, electrical connections, thermostat calibration, airflow readings). Each item is marked pass / fail / needs-attention with optional photo attachment.

3. **Sign & send** — Homeowner signs the completed report on the tech's phone. The app generates a branded PDF service report and emails it to the homeowner before the tech leaves the driveway.

4. **Auto-quote** — Every "needs-attention" item automatically becomes a line item in a draft follow-up quote with suggested pricing. The tech reviews and sends in one tap. No re-entry. No office step.

5. **Tech dashboard** — Weekly view of jobs completed, PDF reports sent, quotes generated, and quotes accepted. Shop owner view across all techs.

The design constraint is 5 minutes from first tap to report sent. If it is slower than paper for the inspection flow, it fails.

### Key Differentiators

**Auto-quote-from-inspection with zero re-entry.** This is the core mechanism no affordable competitor has. The link from "item flagged" to "quote in homeowner's inbox" is automatic. It converts the inspection step from administrative overhead into active revenue generation.

**Purpose-built HVAC vocabulary.** Pre-built checklists for 5 service call types with HVAC-specific field names, measurement inputs, and condition ratings. Techs are not configuring a generic form builder — they are picking a system type and tapping through a checklist designed for their trade.

**Priced for the trade buyer mental model.** HVAC techs buy tools the way they buy drills: one-time, durable, dependable. The $79 lifetime deal is not a software subscription — it is a professional tool purchase with a 60-day money-back guarantee. This is the wedge that opens the door with buyers who have rejected every monthly subscription they have ever seen.

**Mobile-first, offline-capable.** The app must work at full functionality with zero cell coverage. Job sites frequently have no signal. Offline-first is a non-negotiable design requirement, not a nice-to-have.

**Speed as the primary UX principle.** Every design decision is measured against "is this faster than paper?" If the app slows a tech down, it fails on the first job and never gets used again.

---

## Target Users

### Primary Users

**Persona 1: Marcus — Solo HVAC Tech / Owner-Operator**

Marcus runs a one-man HVAC shop in a mid-sized Sun Belt city. He has been in the trade for 12 years and bought out his old employer's route two years ago. He does 6–8 service calls per day in summer, mostly residential AC maintenance and emergency calls. He handles everything — scheduling, service, invoicing, and customer communication — from his phone.

Marcus currently uses a paper multi-part form for service reports: one copy for the customer, one for his records. He photographs the form with his phone after each job. His follow-up quoting is entirely informal — he texts homeowners estimates for things he noticed, and roughly half of them respond. He has no idea what his quote conversion rate is.

His pain: The paper workflow takes 10 minutes per job just in report-writing. He loses half his follow-up opportunities because he forgets to send the estimate, or sends it too late. He has considered Jobber and Housecall Pro but cannot stomach a $79/month charge when he is already covering truck payments, insurance, and refrigerant costs.

His goal: A tool that makes the inspection step faster than paper and handles the quote automatically — so he is sending professional quotes to homeowners while still in the driveway, not three days later.

**First value moment:** Marcus completes his first inspection, the PDF report auto-emails to the homeowner, and the follow-up quote is in the homeowner's inbox before Marcus starts the truck. The homeowner approves the capacitor replacement that afternoon. Marcus made $280 he would not have made otherwise.

---

**Persona 2: Dana — Shop Owner with 3 Techs**

Dana owns a residential HVAC company with 3 field techs and an office admin. Annual revenue is about $1.2M. She uses Jobber for scheduling and invoicing but nothing specifically for field inspections — her techs use a mix of paper forms and their phones. Service reports go into a shared Google Drive folder nobody actually reads.

Her pain: She has no visibility into what her techs are finding on jobs. Follow-up quotes are inconsistent — one tech sends them same-day, another forgets half the time, and the third free-hands a text message estimate. She cannot track her upsell conversion rate and suspects it is low. Customer-facing professionalism is inconsistent across techs.

Her goal: Standardized inspection documentation across all three techs, automatic report delivery to homeowners, and a single dashboard showing which follow-up quotes are open vs. accepted vs. ignored.

**First value moment:** At the end of the first week, Dana pulls up the tech dashboard and sees that her team completed 23 inspections, sent 23 PDF reports, and generated $4,100 in follow-up quotes — $2,600 of which were already accepted. She can see which tech has the best quote conversion rate and use it to coach the others.

---

### Secondary Users

**Shop Admins:** The office person at a 5–10 tech shop who currently spends 2–3 hours per day pulling information from paper forms, re-entering data, and chasing techs for missing reports. The app reduces this to near-zero by making report delivery automatic and creating a digital trail for every job.

**Homeowners (recipients, not users):** Homeowners receive the PDF report and follow-up quote but do not interact with the app directly. Their experience of the product is a professional branded PDF in their inbox before the tech drives away. The report is the customer-facing output; it must look professional enough to justify premium service pricing.

### User Journey

**Discovery:**
Marcus hits a painful trigger event — he loses a $650 filter system upsell because he forgot to follow up for a week and the homeowner had moved on. He posts on r/HVAC asking "what are you guys using for service reports?" Multiple techs mention the app. He Googles it, reads the pricing page (transparent, no call required), watches a 90-second demo video of a tech completing an inspection in real-time.

**Evaluation (< 48 hours):**
Marcus looks at the AppSumo listing. 60-day refund, no credit card for the trial. He reads 4–5 reviews from other HVAC techs. The reviews mention two things: "faster than my paper form" and "got a quote approved while still on the job." He buys the LTD.

**Onboarding (< 30 minutes):**
Marcus opens the app, enters his company name and logo, selects "AC Maintenance" as his default checklist, adds his standard pricing for 10 common repair line items. First inspection is on a residential AC maintenance call the next morning.

**First Value Moment (Job 1):**
Marcus completes the inspection in 4 minutes (vs. his usual 7-minute paper process). The PDF report auto-emails to the homeowner. The follow-up quote for a failing capacitor ($240 installed) goes to the homeowner's inbox with one tap. The homeowner approves it by text before Marcus reaches his next job.

**Activation (Week 1):**
Marcus completes 8 inspections, sends 8 PDF reports, and generates $1,840 in follow-up quotes. He converts 3 of them ($680) in the first week. The app paid for itself 8x over.

**Advocacy:**
Marcus posts in r/HVAC: "Changed from paper to [app] last week. Generated $680 in upsells I would have missed. Worth every dollar." He tags two techs in his network.

---

## Success Metrics

### User Success Metrics

**Activation (the signal that users are getting value):**
- Tech completes first inspection and sends first PDF report within 72 hours of signup → target 60% activation rate within 72 hours
- Time-to-first-inspection: target ≤ 15 minutes from account creation to first completed report
- Inspection completion time: target ≤ 5 minutes per inspection (the "faster than paper" threshold)

**Engagement (the signal that users are retaining value):**
- Monthly Active Techs (MAT): techs who complete at least 1 inspection per month → target 70% of paying users by Month 3
- Inspections per active tech per week: target ≥ 10 (consistent with a 5-call/day field schedule)
- PDF reports sent per inspection: target 95% (every inspection should produce a sent report)

**Outcome (the signal that the product is creating real-world value):**
- Auto-quotes generated per inspection: target 1.2 average (most inspections should surface at least one follow-up item)
- Quote-to-approval rate: target ≥ 30% of auto-generated quotes accepted by homeowner within 48 hours
- Self-reported upsell revenue lift: tracked via optional survey at 30 days — target $500+ lift per active tech per week

### Business Objectives

**Month 3 (AppSumo launch window):**
- 200 LTD buyers (baseline), 500 (target), 1,000 (stretch)
- Activation rate ≥ 60% (users who send first PDF report within 72 hours)
- Refund rate < 10% at 60-day mark
- LTD revenue: $20K–$80K gross

**Month 12 (subscription steady state):**
- Monthly recurring revenue: $3K–$9K MRR (100–300 paying subscribers at $29/tech/month for new buyers post-AppSumo)
- Net revenue retention: > 100% (expansion from solo tech to team tier drives negative churn)
- User-generated reviews on G2/AppSumo: ≥ 25 reviews with 4.5+ average

**Long-term strategic objective:**
- Become the recognized category name for HVAC inspection apps among the 1–10 tech shop segment
- Use inspection-layer retention to expand into equipment tracking, then maintenance agreement module — doubling ARPU at each layer

### Key Performance Indicators

| KPI | Target | Measurement Method |
|-----|--------|-------------------|
| LTD buyers (Month 3) | 500 | AppSumo dashboard |
| Activation rate (72h) | 60% | In-app first-report event |
| Inspection time | ≤ 5 min | App timing on checklist flow |
| PDF delivery rate | 95% | Email send success events |
| Auto-quotes per inspection | 1.2 avg | Quote creation events |
| Quote approval rate | ≥ 30% | Quote status updates |
| Monthly Active Techs | 70% of paying | Monthly active event |
| AppSumo refund rate | < 10% | AppSumo partner dashboard |
| MRR (Month 12) | $5K | Subscription revenue |
| G2/AppSumo reviews | 25+ at 4.5+ | Review platform |

---

## MVP Scope

### Core Features

The MVP scope is tightly bounded to a single complete flow: **arrive → inspect → report → quote**. Every feature decision is filtered against two tests: (1) does it make the inspection faster than paper, and (2) does it reduce the gap between finding a problem and generating a quote?

**Feature 1: System Type Selector + Pre-Built Checklist Engine**
- Tech selects system type from a home screen: AC Maintenance, Furnace Maintenance, Heat Pump Service, Mini-Split Inspection, New Install Walkthrough
- Each system type loads a pre-built HVAC-vocabulary checklist with 20–35 line items
- Each line item has three states: Pass / Fail / Needs Attention
- Optional text note per item (pre-populated suggestions based on item type)
- Optional photo attachment per item (opens native camera; photo attached inline)
- HVAC-specific measurement inputs where relevant: refrigerant type, system age, tonnage, delta-T reading, filter MERV rating, coil condition scale

**Feature 2: Branded PDF Report Generation**
- On inspection completion, generates a branded PDF with: company name/logo, tech name, homeowner name and address, inspection date, system details, all checklist items with status, photos inline, tech signature field, homeowner signature field
- PDF emailed to homeowner directly from app (no office step required)
- PDF stored in job history accessible to tech and shop owner

**Feature 3: Auto-Quote from Inspection Findings**
- Every "needs-attention" item automatically becomes a quote line item
- Pre-configured pricing table: tech enters standard prices for 15–25 common repair/replacement items during setup (e.g., capacitor replacement: $240, contactor: $180, refrigerant charge: $350)
- Auto-quote populates from the pricing table based on flagged items
- Tech reviews the auto-quote (can edit quantities, prices, add notes) and sends with one tap
- Quote sent as a formatted email to homeowner with an "approve" link (simple yes/no; no portal login required for homeowner)

**Feature 4: Signature Capture**
- Homeowner signs directly on tech's phone screen to acknowledge the inspection report
- Signature embedded in the final PDF
- Required before PDF is sent (enforces signed report delivery as standard practice)

**Feature 5: Tech Dashboard**
- Weekly view: inspections completed, PDF reports sent, quotes generated, quotes approved, estimated quote value open vs. closed
- Job history: list of all past inspections with status, searchable by address
- Shop owner view (if multi-tech tier): same dashboard across all techs, with per-tech breakdown

**Feature 6: Company Setup**
- Company name, logo upload, tech name(s)
- Pricing table configuration (the 15–25 standard line items and their prices)
- Email settings (from name, reply-to address, email footer text)
- Setup target: < 30 minutes from account creation to first usable configuration

### Out of Scope for MVP

The following are explicitly deferred to prevent scope creep. These are good features; they are not MVP features.

| Feature | Why Deferred |
|---------|-------------|
| Scheduling / dispatch | Jobber and HCP already own this; adding it to MVP doubles build time and blurs product identity |
| Invoicing / payment collection | Out of scope; the job is to generate and send the quote, not collect payment |
| Equipment serial number and warranty tracking | High value; deferred to Phase 2 |
| Maintenance agreement module | High value; deferred to Phase 3 |
| Integration with Jobber/HCP/QuickBooks | Zapier webhook in Phase 2; native integrations in Phase 3 |
| Customer portal / homeowner login | Homeowner approves quotes via email link only; no portal in MVP |
| Parts ordering / supplier integration | Phase 3+ |
| GPS / route optimization | Out of scope for this product category |
| AI-generated report summaries | 1-week add-on; deferred to post-launch |
| Multi-trade support (plumbing, electrical) | HVAC-only is the product; other trades are expansion markets |
| Web app | Mobile-first; iOS and Android only in MVP |

### MVP Success Criteria

The MVP is validated and ready for subscription launch (Phase 2) when:

1. **Activation:** ≥ 60% of AppSumo LTD buyers send their first PDF report within 72 hours of signup
2. **Retention:** ≥ 70% of activated buyers complete at least 1 inspection per week at the 30-day mark
3. **Core value proof:** ≥ 30% of auto-generated quotes are approved by homeowners within 48 hours (across the beta cohort)
4. **Speed validation:** Median inspection completion time ≤ 5 minutes (measured in-app)
5. **Market signal:** 200+ LTD buyers in the first 60 days on AppSumo
6. **NPS / satisfaction:** Net Promoter Score ≥ 40 from 30-day survey

If these gates are met, proceed to Phase 2 (equipment tracking + subscription launch). If activation or retention misses, run user interviews before adding features.

### Future Vision

**Phase 2 — Equipment History (Months 4–12):**
Every piece of HVAC equipment at every job site gets a persistent digital record: serial number, model, installation date, warranty status, service history, and readings from past inspections. When a tech arrives for a second visit, they see the system's full history. When a part approaches end-of-life based on age and service readings, the app surfaces a proactive recommendation. Equipment history creates switching costs: the more jobs logged, the more valuable the app becomes and the harder it is to leave.

**Phase 3 — Maintenance Agreement Module (Months 12–24):**
HVAC companies with strong maintenance agreement penetration generate 2x the annual revenue per customer. The inspection app is the natural upsell gateway: a completed inspection with flagged items becomes the pitch for a maintenance plan. The module handles agreement creation, homeowner enrollment, recurring billing reminders, and scheduled service reminders. ARPU doubles: the $29/month inspection layer becomes the entry to a $499/year maintenance agreement management tier.

**Phase 4 — Full Mini-FSM (Months 24–36):**
Schedule → Inspect → Invoice in a single workflow. The natural evolution for a 1–5 tech shop that has outgrown Jobber's basic plan. At this stage, the app competes directly for the bottom 20% of Housecall Pro's customer base — shops that want HVAC-specific tooling at a price that makes sense for their size. This positions the product as a potential acquisition target for a larger FSM player seeking HVAC-specific market share.

**Long-term expansion opportunities:**
- AI-generated plain-English summaries of inspection findings for homeowners (1-week build; $5–10/month premium add-on)
- Regional HVAC distributor partnerships (Ferguson, Winsupply, Johnstone Supply) for bundled distribution
- Multi-trade expansion: plumbing and electrical inspections using the same underlying engine
- Potential acquisition target for Housecall Pro, CompanyCam, or FieldPulse seeking HVAC-specific market share

---

## Go-To-Market Strategy

### Launch Sequence

**Pre-Launch (Weeks 6–8 of build):**
- Recruit 20–50 beta testers from r/HVAC with the hook: "I built an HVAC inspection app — looking for techs to use it on real jobs and tell me what's broken"
- Beta goal: 20+ techs completing real inspections, sending real PDF reports to real homeowners
- Use beta feedback for final UX polish before AppSumo application

**AppSumo Launch (Month 3):**
- Tier 1: $79 LTD — single tech, unlimited inspections
- Tier 2: $149 LTD — up to 5 techs, team dashboard, shop owner view
- Hook: "Replace your paper service reports in 30 minutes"
- Collateral: 90-second demo video showing real inspection-to-quote flow
- Target: 200–500 LTD buyers in first 60 days

**Community Launch (simultaneous with AppSumo):**
- r/HVAC (220K members): Show-HN-style post, "I built this to replace our paper checklists — here's the first month of data from beta users"
- Facebook "HVAC Business Help" (40K+ members): Demo video post with ROI story
- HVAC-Talk forums: Thread participation + tool mention with real data from beta

**SEO (Month 3 onward):**
- Target: "HVAC inspection app", "HVAC service report software", "HVAC tech checklist app", "HVAC field service inspection software"
- Content: "Free HVAC service checklist templates" as top-of-funnel; "Replace your HVAC paper service reports" as conversion content

### Positioning Statement

**For** HVAC service technicians and owner-operators at 1–10 tech shops **who** are losing upsell revenue because converting inspection findings into quotes requires re-entry work that never happens on-site, **the HVAC Service Inspection App** is a mobile-first inspection tool that **automatically generates a branded PDF service report and a follow-up quote from every inspection finding — delivered to the homeowner before the tech drives away.** Unlike generic inspection tools (GoFormz, iAuditor) or expensive FSM suites (Jobber, Housecall Pro), our app is purpose-built for HVAC with HVAC vocabulary, priced as a tool rather than a subscription.

---

## Risks and Mitigations

| Risk | Severity | Mitigation |
|------|----------|-----------|
| Inspection flow slower than paper | Critical | 90-second prototype test with real techs pre-launch; 5-minute design constraint enforced at every UX review |
| Scope creep toward FSM | High | This brief is the scope contract; scheduling/invoicing/dispatch are explicitly deferred and tracked |
| DocMyHVAC adds auto-quote | High | Move fast; LTD launch before they pivot; building brand/community moat |
| Competitor adds HVAC inspection (Jobber, HCP) | Medium | HVAC vocabulary moat + LTD pricing creates switching cost; they can't go below $79/mo |
| AppSumo launch underperforms | Medium | Warm community (beta users, r/HVAC post) before AppSumo launch; real data in listing |
| Offline reliability failure | High | Offline-first architecture is a Day 1 requirement; all checklist and photo functions must work with zero connectivity |

---

## Technical Constraints

**Non-negotiable architecture requirements:**
- **Offline-first:** Full inspection flow (checklist, photos, notes, signature) must work with no connectivity. Data syncs when connection is restored.
- **Mobile-only MVP:** iOS and Android. No web app in MVP.
- **Email delivery:** PDF report delivery via email must be reliable and branded (from the company's email name, not a generic SaaS domain)
- **Photo performance:** Photo capture and attachment must be seamless within the checklist flow — no context-switching to camera app
- **Build timeline:** 3–5 weeks for the full MVP scope as defined above

---

*Product Brief completed: 2026-12-18*
*Status: Ready for PRD*
*Next step: Run `create-prd` workflow using this brief as foundation*
