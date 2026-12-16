---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - ideas/shortlisted/physical-therapy-practice-management.md (embedded in prompt context)
  - _bmad-output/planning-artifacts/research/market-physical-therapy-practice-research-2026-12-15.md (embedded in prompt context)
workflowType: 'product-brief'
lastStep: 6
date: '2026-12-16'
author: Root
productName: ClearPT
---

# Product Brief: ClearPT — Physical Therapy Practice Management

---

## Executive Summary

ClearPT is an affordable, all-in-one practice management platform built specifically for solo and 1–3 clinician outpatient physical therapy practices. It combines clean SOAP note documentation, insurance claim submission, and **proactive claim denial prevention analytics** — all at under $80/month per clinician.

The core insight is financial: a solo PT practice averages an 18% claim denial rate, translating to roughly $125,000 per year in lost or delayed revenue. 86% of these denials are avoidable. Yet every existing solution either ignores this problem (Jane App, TheraPlatform), solves it only at enterprise pricing (WebPT at $164–307/month), or is creeping toward unaffordable pricing while lacking denial analytics depth (SPRY PT at $79–200/month).

ClearPT occupies a confirmed white space: the only PT practice management tool under $80/month that flags likely-to-be-denied claims before submission, surfaces root-cause denial analytics by payer and CPT code, and automates ERA posting to eliminate 15–20 hours/week of manual billing work.

Go-to-market strategy centers on a $99/clinician Lifetime Deal (LTD) on AppSumo — unprecedented in this category — anchored on a compelling ROI story: one recovered denied claim per week pays for the product forever.

**Market opportunity:** 38,000+ outpatient PT clinics in the US; ~18,000 single-site practices significantly underserved by current software. At 5% penetration of single-site clinics: $500K–$750K ARR. PT software market growing at 9%+ CAGR toward $3.8B by 2034.

---

## Core Vision

### Problem Statement

Solo and small outpatient physical therapy practices in the US are losing an estimated $125,000 per year to preventable insurance claim denials — and their existing software is making it worse, not better.

The problem has three compounding layers:

1. **The billing complexity layer:** PT billing is uniquely rule-dense. The 8-minute rule governs how timed therapeutic units are counted. KX modifiers must be applied before Medicare caps are breached. Plan of Care certifications expire and must be tracked per episode. NCCI edits prohibit certain CPT code combinations. PTA reduction rules require precise tracking of treatment delivery. No other therapy specialty has this density of billing-specific clinical documentation requirements.

2. **The solo-practice pricing layer:** The two incumbent players with real denial management (WebPT with Therabill, Prompt) are priced for 10+ clinician operations — $164–307/provider/month. For a solo PT seeing 10 patients per day generating $200–250K in annual collections, spending $300–500/month on software (with add-ons) is unjustifiable. The result: solo practices use budget tools that don't catch denials, or outsource billing at 4–7% of collections (costing more than the software).

3. **The documentation-billing disconnect layer:** When clinical notes and billing exist in separate systems — or when a billing system validates that fields are populated but not whether the claim is clinically defensible — denials are discovered only after submission. By then, the rework costs $43–57 per claim and 1 in 4 denied claims is never recovered.

The net result: a solo PT practice loses $125,000/year that better software would recover, while spending 15–20 hours/week on billing management work.

### Problem Impact

**Financial impact per practice:**
- Average denial rate: 13–22% (industry benchmark, 2026); growing, not shrinking
- Revenue lost per practice from preventable denials: ~$125,000/year
- Revenue lost specifically from intake/verification failures: ~$47,000/year (recoverable with better intake software)
- Cost to rework each denial: $43–57 in administrative time
- 1 in 4 denied claims is never reworked — permanent revenue loss

**Operational impact:**
- 15–20 hours/week of staff time on billing follow-up and denial management
- 15–20 minutes of documentation time per patient (vs. 5–8 minutes optimal)
- 91% of PTs cite administrative burden as a burnout contributor (APTA 2025)
- 57% of practices have dropped at least one payer network due to administrative complexity

**Industry-level impact:**
- CMS 2024 data: PT in private practice had a 15.8% improper payment rate — $659.2M in projected improper payments nationally
- Denial rates in PT are rising (18% in 2024 → projected 22% in 2026)

### Why Existing Solutions Fall Short

| Competitor | Core Gap | Why It Matters |
|------------|----------|----------------|
| **WebPT** ($164–307/mo) | Priced for enterprise; $300–500+/mo with add-ons; recurring outage complaints | Solo practices can't justify the cost; "biggest A/R in 16 years after switching" (Capterra review) |
| **Jane App** ($100–150/mo effective US cost) | Beautiful UX; catastrophically weak US insurance billing; no PT-specific code validation | The best UX in the category is useless if claims fail Medicare and commercial payer rules |
| **SPRY PT** ($79–200/mo, rising) | Modern AI scribe; pricing creeping toward $200/mo; denial analytics underdeveloped | The closest competitor, but their pricing escalation and lack of denial depth is ClearPT's opening |
| **Therabill** ($149/mo) | Billing specialist with no SOAP documentation; now subsumed into WebPT platform | Forces double-entry; creates the documentation-billing disconnect that causes denials |
| **ClinicSource** ($79.95/mo) | Most affordable PT-specific tool; aging UX; no proactive denial analytics | Good entry price but no prevention intelligence — catches problems after they're already denials |
| **Prompt** ($75–289/mo) | Strong RCM; enterprise complexity; not designed for solo practice workflows | Excellent for 20-clinician groups; overwhelming and over-priced for solo PTs |
| **TheraPlatform / Noterro** (<$50/mo) | Built for cash-pay; no meaningful US insurance billing depth | Fine for self-pay PT; functionally useless for insurance-based practices |

**The confirmed white space:** No tool under $80/month offers real-time denial risk scoring on SOAP notes before submission. This is the unoccupied bottom-right quadrant of the competitive map: low price + strong denial prevention.

### Proposed Solution

ClearPT is a web-based PT practice management platform that integrates clinical documentation, insurance billing, and proactive denial prevention into a single workflow designed for solo and 1–3 clinician practices.

The core insight that makes ClearPT different: **the note is the claim**. Every SOAP note in ClearPT is simultaneously a clinical record and a billing pre-check. As a clinician documents a visit, ClearPT is validating:
- Are the timed units consistent with the documented treatment time (8-minute rule)?
- Has the KX modifier threshold been approached or exceeded?
- Is the Plan of Care certification still current?
- Does the CPT code combination violate NCCI edit pairs?
- Has the PTA reduction rule been triggered for this episode?

Before the claim is submitted, ClearPT scores it for denial risk with specific, actionable remediation steps. After submission, ERA auto-posting eliminates the manual reconciliation that consumes 15–20 hours/week. The denial analytics dashboard shows root-cause analysis: which payer, which CPT code, which documentation pattern is driving the practice's denial rate.

**Core product pillars:**
1. **PT-Specific SOAP Documentation** — templated for PT evaluation, daily notes, and discharge; units auto-calculated from documented time
2. **Pre-Submission Claim Intelligence** — real-time denial risk scoring before every claim leaves the building
3. **ERA Auto-Posting** — automated remittance reconciliation; eliminate manual billing follow-up
4. **Root-Cause Denial Analytics** — payer-specific and CPT-specific denial rate dashboard
5. **Scheduling + Patient Intake** — digital intake forms that catch the 26% of denials caused by intake errors

**Pricing:**
- $59/month base (scheduling + SOAP documentation)
- $79/month full (adds proactive denial analytics + ERA auto-posting)
- $99/clinician LTD on AppSumo (full feature set)

### Key Differentiators

**1. Proactive, not reactive denial prevention**
Every competitor catches denials after they happen. ClearPT catches them before the claim is submitted. This is the structural insight that no budget-tier competitor has implemented.

**2. The 8-minute rule and KX modifier intelligence built into the note, not bolted on**
PT billing rules are not generic; they are PT-specific. ClearPT's documentation layer validates clinical-to-billing coherence in real time, not as a post-hoc billing audit.

**3. Solo-practice pricing with enterprise billing intelligence**
The pricing gap between "cheap tools with no billing depth" and "expensive tools with billing depth" is ClearPT's market. $79/month all-inclusive with denial analytics has never existed in this category.

**4. First-mover on AppSumo in PT practice management**
No PT practice management software has launched on AppSumo. This is a first-mover opportunity in a category where healthcare practitioners are known LTD buyers.

**5. Transparent, all-inclusive pricing**
Every competitor has opaque pricing (quote-required, add-on complexity). ClearPT's simple, transparent pricing is itself a differentiator in a market exhausted by "everything is a tack-on charge" (recurring WebPT Capterra complaint).

---

## Target Users

### Primary Users

**Persona 1: Sarah, the Owner-Clinician (Solo PT)**

- **Role:** Physical therapist and practice owner, solo operator
- **Context:** 7 years post-graduation; left a large PT group to open her own practice 3 years ago. Sees 10–12 patients/day. Has one part-time front desk/billing coordinator working 20 hours/week.
- **Revenue:** ~$320,000/year collections; majority Medicare + commercial (Cigna, Aetna, BCBS)
- **Current software:** WebPT (inherited from before she opened solo; hates the price, afraid to switch because of data migration)
- **Day:** Sees patients back-to-back 8am–4pm. Spends 5pm–7pm finishing notes and reviewing billing exceptions. Discovers 2–3 denials per week that her coordinator didn't catch. Spends 30–45 minutes reworking each one.
- **Pain:** "I'm losing $2,000–3,000 per month to denials that shouldn't have happened. WebPT costs me $200/month and doesn't prevent a single one of them."
- **Goal:** Reduce denial rework to <30 minutes/week. Get to billing reconciliation done by Friday afternoon, not Tuesday of the following week.
- **Motivation to switch:** A peer in her Facebook PT group posts that ClearPT recovered 23 denied claims in its first month. The LTD is $99 — less than one reworked denial.
- **Success moment:** First claim cycle where zero claims are denied for the 8-minute rule or KX modifier violations. "It actually flagged the error before I hit submit."

**Persona 2: Marcus, the New Practice Owner (Startup PT)**

- **Role:** PT starting his own practice after 5 years at a hospital-employed group
- **Context:** Opening a 1,200 sq ft outpatient clinic; has never chosen or implemented practice management software. His hospital used a large enterprise system that he never learned the billing side of.
- **Revenue:** Projecting $180,000/year at full capacity (8 patients/day)
- **Current software:** None — evaluating options before opening
- **Pain:** "I don't know what I don't know about PT billing. I need software that teaches me what to do, not software that lets me do the wrong thing and then denies my claims."
- **Goal:** Launch with a system that prevents billing mistakes from day one. Keep overhead manageable at under $100/month while revenue ramps.
- **Motivation to try:** Discovers ClearPT at the APTA PPS conference; $99 LTD removes pricing risk entirely.
- **Success moment:** Ends his first 90 days with a denial rate under 5% — below the industry benchmark — without hiring a full-time biller.

**Persona 3: Jennifer, the Practice Owner Scaling to 3 Clinicians**

- **Role:** PT practice owner growing from solo to small group
- **Context:** 5 years in practice; just hired two associate PTs. Billing complexity tripled overnight — multiple provider credentialing, PTA vs. PT billing rules, tracking authorization limits per provider.
- **Revenue:** $650,000/year projected with 3 clinicians
- **Current software:** ClinicSource — works for one provider, struggling at three
- **Pain:** "I can't track KX modifier thresholds across three different clinicians seeing the same Medicare patient. The billing errors are multiplying."
- **Goal:** A system that scales to 3 providers without tripling her administrative burden. Under $200/month total (sub-$80/clinician).
- **Motivation to switch:** ClinicSource's support takes 5 days to respond; the multi-clinician billing rules are not enforced automatically.
- **Success moment:** One centralized denial analytics dashboard shows all three providers' denial rates; she can see that one associate is triggering NCCI edit denials and correct it in a single team meeting.

### Secondary Users

**Billing Coordinator / Front Desk Staff**

- Part-time or full-time administrative staff who handle scheduling, insurance verification, and billing follow-up
- Primary interaction with ClearPT: patient intake forms, ERA reconciliation, denial log
- Key need: Clear work queues showing what requires attention — denied claims, upcoming auth expirations, pending ERA batches
- Success metric: "I can see everything that needs attention in one screen without digging through multiple reports"

**ClearPT Customer Success (Internal)**

- Not a buyer, but a critical user segment for product design
- Needs to onboard practices efficiently, provide training on billing rules, and monitor for high-denial-rate patterns that indicate misuse or misconfiguration
- Product implication: admin dashboard for account health, onboarding checklists, usage monitoring

**Referral Network PT (Future)**

- PTs who don't purchase but recommend ClearPT to peers in Facebook groups and Reddit
- Key engagement: free trial access, case study participation, referral program
- Product implication: referral tracking, shareable ROI reports

### User Journey

**Sarah's Journey (Primary Persona — Owner-Clinician)**

```
DISCOVERY (Pain Trigger)
└── WebPT sends price increase notice: $225/month starting January
    └── Posts in "PT Business Owners" Facebook group: "Any WebPT alternatives under $100?"
    └── Receives 3 responses mentioning ClearPT; one peer shares their 2-month ROI results

CONSIDERATION (Research)
└── Reads ClearPT blog post: "Why 86% of PT Claim Denials Are Avoidable"
    └── Checks Capterra/G2 for ClearPT reviews (finds founding member reviews)
    └── Watches 8-minute demo video showing pre-submission claim scoring in real time
    └── Calculates: "I lose ~2,500/month to denials. If ClearPT catches even 30% of them..."

EVALUATION (Trial)
└── Signs up for 14-day free trial
    └── Imports last 3 months of patient data from WebPT (white-glove migration offer)
    └── Documents first 10 patient visits; sees 3 real-time denial risk flags on existing claims
    └── First ERA auto-posting: reconciled in 20 minutes vs. her usual 2-hour manual process
    └── KEY MOMENT: "It flagged that Mrs. Johnson's KX modifier limit was 2 visits away — WebPT never told me that."

DECISION (Purchase)
└── LTD consideration: "$99 once vs. $225/month. That's paid back in 1 recovered denial."
    └── Checks AppSumo deal terms: 1-year full feature access, then standard pricing
    └── Buys $99 LTD + $39 for her billing coordinator's access

ONBOARDING (First 30 Days)
└── Live data migration completed in 3 business days
    └── ClearPT team onboarding call: 45-minute walkthrough of denial prevention rules
    └── First full claim cycle: 2 pre-submission flags caught → 0 preventable denials
    └── Billing coordinator learns ERA auto-posting: "I got 4 hours back this week"

RETENTION (Months 2–12)
└── Monthly denial analytics report: denial rate dropped from 19% → 6%
    └── Shares results in PT Business Owners Facebook group → 3 referrals
    └── Upgrades to 3-clinician tier when she hires an associate ($79 × 3/month)
    └── ADVOCACY MOMENT: Leaves 5-star Capterra review with specific denial recovery ROI
```

---

## Success Metrics

### User Success Metrics

The fundamental user success metric for ClearPT is simple: **reduced claim denial rate and recovered revenue**. Everything else is a leading indicator pointing toward or away from this outcome.

**Primary User Success Metrics:**

| Metric | Baseline (industry avg) | ClearPT Target | Measurement Method |
|--------|------------------------|----------------|--------------------|
| Claim denial rate | 13–22% | <6% for active users | Clearinghouse submission data |
| Preventable denial rate (8-min rule, KX modifier, POC expiry) | 8–12% | <1% | Pre-submission flag resolution rate |
| Time spent on billing follow-up per week | 15–20 hours | <5 hours | Onboarding survey + 90-day check-in survey |
| Documentation time per patient visit | 15–20 minutes | <8 minutes | In-app session timing (with consent) |
| ERA reconciliation time per remittance batch | 2–4 hours | <30 minutes | ERA module time-to-complete tracking |
| First-pass claim acceptance rate | 78–87% | >95% | Clearinghouse response data |
| Revenue recovered from previously denied claims | $0 (baseline new users) | >$10,000 in first 6 months | A/R dashboard tracking |

**Leading Indicators (Weekly Active Use Signals):**

- Clinician logs at least one SOAP note per active patient day (engagement)
- Pre-submission denial alerts reviewed and resolved before claim submission (adoption)
- ERA auto-posting enabled and reconciling within 24 hours of receipt (feature adoption)
- Denial analytics dashboard viewed at least 2× per month (outcome awareness)

**User "Aha!" Moment:**
The product's defining success moment is when a clinician sees their first pre-submission denial risk flag for a real patient, investigates it, corrects the documentation or billing code, and submits a clean claim. This event — which typically happens within the first 3 visits documented — is the moment ClearPT becomes irreplaceable.

**User Satisfaction Targets:**
- NPS: >50 at 90-day mark (healthcare SaaS benchmark: 30–40)
- CSAT for onboarding: >4.5/5
- Support ticket volume: <1.5 tickets/active user/month (target: declining trend)

### Business Objectives

**Short-term (Month 1–6): Validate and Seed**

- Launch AppSumo LTD and generate $50,000–$150,000 gross revenue from 500–1,500 LTD purchases
- Acquire 50+ beta/design-partner practices before AppSumo launch for review seeding and product feedback
- Achieve 25+ verified Capterra/G2 reviews with specific denial recovery ROI stories within 3 months of AppSumo launch
- Establish community presence: 1,000+ email subscribers from PT Facebook groups and r/physicaltherapy before launch

**Medium-term (Month 6–18): SaaS Transition and Growth**

- Convert 15–20% of LTD buyers to monthly SaaS plans by Month 18 (expanded clinician tiers or add-ons)
- Reach $200K ARR from SaaS subscriptions by Month 18 (~250 paying clinicians at $79/month average)
- Achieve Page 1 organic search ranking for "WebPT alternatives" and "affordable PT billing software" within 12 months
- Churn rate: <3%/month (healthcare SaaS benchmark: 1–2% when product delivers measurable ROI)

**Long-term (Year 2–3): Scale**

- 600 paying clinicians → $570K ARR (Year 2)
- 1,500 paying clinicians → $1.4M ARR (Year 3)
- OT/SLP expansion: same billing engine, +3× addressable market
- Net Revenue Retention >110% from multi-clinician upgrades and add-on modules (ERA premium, RTM billing)

### Key Performance Indicators

**Product KPIs:**

| KPI | Target | Measurement Frequency |
|-----|--------|-----------------------|
| Claim denial rate reduction (median across active users) | >50% reduction vs. baseline | Monthly |
| Pre-submission alert resolution rate | >80% of flags resolved before submission | Weekly |
| Feature adoption: ERA auto-posting | >70% of paying users enabled within 60 days | Monthly |
| Feature adoption: denial analytics dashboard | >60% of paying users view 2×/month | Monthly |
| Average documentation time per note | <8 minutes | Quarterly survey |
| Data migration completion rate | >90% of trials complete data migration | Per cohort |

**Business KPIs:**

| KPI | Month 6 Target | Month 12 Target | Month 18 Target |
|-----|---------------|-----------------|-----------------|
| Total paying clinicians | 150 | 350 | 600 |
| MRR (SaaS only) | $7,500 | $22,000 | $47,000 |
| LTD gross revenue | $75,000 | $150,000 | Closed |
| Monthly churn rate | <4% | <3% | <2% |
| CAC (blended) | <$300 | <$200 | <$150 |
| LTV:CAC ratio | >3:1 | >5:1 | >8:1 |
| Capterra reviews | 25+ | 75+ | 150+ |
| NPS (90-day) | >40 | >50 | >55 |
| Organic traffic (PT-related keywords) | 2,000/mo | 8,000/mo | 20,000/mo |

**Go/No-Go Decision Points:**

- **Month 3 gate:** 200+ LTD purchases and <5% refund rate → proceed to full AppSumo campaign
- **Month 6 gate:** 50+ Capterra reviews averaging >4.3/5 and denial rate reduction validated in cohort data → invest in SEO and content
- **Month 12 gate:** 350 paying clinicians and NPS >50 → proceed to OT/SLP expansion and RCM add-on
- **Exit / Pivot trigger:** <100 paying clinicians at Month 12 or NPS <30 → reassess pricing, channel, or core feature set

---

## MVP Scope

### Core Features

The ClearPT MVP is defined by a single test: "Can a solo PT practice use this tool to submit all Medicare and commercial insurance claims for a full month, without any external billing software, while preventing their most common denial types?"

Every MVP feature either enables this primary workflow or directly prevents the most prevalent denial categories.

**Feature 1: PT-Specific SOAP Note Documentation**

*Why essential:* Documentation is the starting point for the entire billing workflow. Without PT-specific templates, users will revert to generic notes that miss the clinical-to-billing coherence that enables denial prevention.

- Initial evaluation template: Diagnosis codes (ICD-10), functional limitation documentation, plan of care fields
- Daily note template: Treatment time by CPT code, response to treatment, progress toward goals
- Discharge summary template: Outcomes, goal achievement, discharge recommendation
- **8-minute rule auto-calculation:** System calculates billable units from documented treatment time per CPT code in real time — no manual unit counting
- **KX modifier threshold tracker:** Patient-level Medicare therapy cap tracker; alerts when approaching threshold and auto-applies KX modifier when appropriate
- Digital signature (HIPAA-compliant)

**Feature 2: Pre-Submission Claim Scrubbing and Denial Risk Scoring**

*Why essential:* This is ClearPT's core differentiator. Without it, ClearPT is just another PT EMR at a competitive price — not a category-defining product.

- Real-time denial risk flag on each claim before submission
- Checks for: 8-minute rule violations, KX modifier applicability, POC certification currency, NCCI edit conflicts, PTA reduction rule applicability, prior authorization currency
- Each flag includes: denial reason, specific fix, and documentation required
- Risk score: Green (clean), Yellow (review recommended), Red (likely denial — fix before submission)
- One-click path from flag to the relevant note field requiring correction

**Feature 3: Insurance Claim Submission via Clearinghouse Integration**

*Why essential:* Without claim submission, the product is an EMR, not a practice management solution. Without clearinghouse integration, solo PTs cannot submit electronically to Medicare and commercial payers.

- Integration with Availity or Change Healthcare/Optum clearinghouse partner (via partner program, not direct payer connections)
- 837P claim generation from SOAP note data (no double-entry)
- 277CA claim status inquiry support
- ERA (835) receipt and routing
- Eligibility verification (270/271) for active patient insurance

**Feature 4: ERA Auto-Posting**

*Why essential:* ERA auto-posting is the feature that recovers the 15–20 hours/week of manual billing time. This is the second-most-cited pain point (after denial rate) in the target market.

- Automatic remittance posting from ERA (835) files
- Payment reconciliation against expected amounts
- Variance flagging: auto-identifies underpayments and contractual adjustments
- Denial log auto-population from ERA denial codes (CARC/RARC)
- Actionable denial queue: each denied claim has a one-click rework workflow

**Feature 5: Root-Cause Denial Analytics Dashboard**

*Why essential:* Without this, the product is reactive — it shows denials but doesn't help the practice understand why their denial rate is high. The analytics dashboard is what transforms ClearPT from "billing software" to "practice intelligence."

- Denial rate by payer (which insurance company denies you most)
- Denial rate by CPT code (which procedure code is your top denial driver)
- Denial rate by denial reason (CO-97, CO-4, CO-11, PR-2, etc.)
- Trend chart: denial rate over 12 months
- Recovery rate: % of denied claims successfully reworked and paid
- Comparison to ClearPT network averages (anonymized benchmark — requires 50+ practices to enable)

**Feature 6: Appointment Scheduling**

*Why essential:* Scheduling and clinical documentation must be integrated or the workflow breaks. If the practice uses a separate scheduling tool, notes won't auto-populate with patient/visit context, and billing will require manual matching.

- Weekly/daily calendar view for 1–3 clinicians
- Appointment types: Evaluation, Follow-up, Re-evaluation, Discharge
- Patient search and schedule-from-record
- Basic recurring appointment support
- Authorization units tracking: visits remaining, auth expiry date, alert at threshold
- SMS/email appointment reminders (reduces no-shows; no-shows = lost revenue)

**Feature 7: Patient Intake Forms and Insurance Verification**

*Why essential:* 26% of PT claim denials trace to intake errors — wrong policy number, missing secondary insurance, outdated subscriber information. Digital intake eliminates this category of denials.

- Digital patient intake form: demographics, insurance information, referring diagnosis, emergency contacts
- HIPAA-compliant e-signature on intake forms
- Insurance card photo capture
- Real-time eligibility verification (270/271) on intake completion — confirms active insurance before the first visit
- Prior authorization intake: captures auth number, authorized visits, auth dates from intake call

### Out of Scope for MVP

The following features are explicitly deferred from MVP, with rationale:

| Feature | Why Deferred | When to Add |
|---------|-------------|-------------|
| AI ambient scribing | Increases compliance complexity; requires audio capture and storage; "table stakes" trend but not denial-prevention-critical | Post-MVP, Month 6–9 |
| Direct payer connections (bypassing clearinghouse) | Requires individual payer credentialing; months of setup per payer; clearinghouse partner solves this for MVP | Year 2 |
| RTM (Remote Therapeutic Monitoring) billing | High-value add-on but adds CPT codes and monitoring workflow complexity; best as upsell after core billing works | Month 9–12 |
| Outcomes tracking / patient-reported outcomes | High value for clinical quality; not denial-prevention-critical | Month 6–9 |
| Multi-location support | Beyond 1–3 clinician scope; different access control model needed | Month 12+ |
| OT / SLP billing modules | Same billing engine; expands TAM; not needed for PT validation | Year 2 |
| RCM-as-a-Service (managed billing add-on) | High-margin but requires human operations team; not viable until product is stable | Year 2 |
| Native mobile app | Clinicians document primarily at desktop; mobile is secondary workflow | Month 9–12 |
| Telehealth/video visits | Important for some practices; not core to denial prevention use case | Month 6+ |
| Advanced reporting / custom report builder | Denial analytics dashboard covers essential reporting | Year 2 |
| Practice benchmarking network | Requires 50+ practices in the platform; enable once scale achieved | Month 6 (enable automatically) |

### MVP Success Criteria

**Technical / Product:**
- Successfully submit and receive ERA for 100+ claims across 10+ beta practices without data loss
- Pre-submission scrubbing catches >80% of flagged denial types in controlled test cases (8-minute rule, KX modifier, POC expiry, NCCI edits)
- HIPAA compliance audit passed before public launch (AWS HIPAA BAA, encrypted at rest and in transit, BAA templates with covered entities)
- Data migration from WebPT and ClinicSource completed for 10+ beta practices

**Market Validation:**
- 10–15 beta design-partner practices using the product for ≥30 days with active claims
- Median denial rate reduction of ≥40% across beta cohort vs. their self-reported baseline
- Net Promoter Score ≥40 at 60-day mark among beta users
- At least 15 verified Capterra/G2 reviews before AppSumo launch

**Business:**
- AppSumo LTD application submitted and approved (requires product to be live and usable)
- 500+ email list subscribers from community channels before AppSumo launch
- 100+ LTD purchases in first 2 weeks of AppSumo campaign

**Go/No-Go Trigger:**
If beta practices show <20% denial rate reduction after 60 days of active use, halt AppSumo launch and redesign the pre-submission scrubbing engine. This is the product's core value proposition — if it doesn't deliver measurable denial reduction, the positioning fails.

### Future Vision

**12–18 Month Vision: The Practice Intelligence Platform**

ClearPT becomes the financial intelligence layer for independent PT practices — not just billing software that catches errors, but a system that proactively surfaces opportunities and threats to practice revenue.

- **Payer-specific intelligence:** "Your Cigna denial rate is 24% — 3× the ClearPT network average for Cigna. Here are the 3 CPT codes driving it." Practice-level payer strategy recommendations.
- **AI ambient scribing:** Clinician documents verbally in the room; ClearPT transcribes, structures into SOAP note, runs pre-submission check — all before the patient leaves.
- **RTM billing automation:** Auto-identifies qualifying patients for Remote Therapeutic Monitoring billing; generates RTM claims automatically; $75–150/patient/month in additional revenue per qualifying practice.
- **Prior authorization management:** Tracks all active authorizations across all payers; alerts 2 visits before expiry; one-click re-auth request generation.
- **OT and SLP billing modules:** Same denial prevention engine, same price point, 3× the addressable market.

**Year 2–3 Vision: The Independent Therapy Practice OS**

ClearPT becomes the operating system for the 40,000+ independent outpatient therapy practices that private equity rollups cannot profitably serve.

- **RCM-as-a-Service:** Practices that want to fully outsource billing can enable the managed RCM add-on at 4–5% of collections. ClearPT's AI handles claim submission, ERA posting, and denial management; the practice simply reviews the revenue dashboard.
- **Benchmarking network:** With 1,000+ practices on the platform, ClearPT has the most comprehensive denial-rate-by-payer-by-CPT-code dataset in independent PT. This becomes a moat — the intelligence improves with every practice that joins.
- **Insurance contract analysis:** Given the network's aggregate negotiated rate data, ClearPT can identify practices that are significantly below-market in their payer contracts and recommend renegotiation targets.
- **Referral network optimization:** Which referring physicians (orthopedic surgeons, PCPs, sports medicine) send the highest-value, lowest-denial-rate patients? ClearPT surfaces this, turning referral management into a data-driven activity.
- **Expansion to adjacent verticals:** Chiropractic, occupational therapy, speech-language pathology — all share the same timed-unit billing complexity and the same unsolved denial problem. ClearPT's billing engine is a platform, not a PT-only product.

**The long-term moat:** Network effects from anonymized denial data. Every practice on ClearPT improves the payer-specific denial prevention rules for every other practice. This data asset — the largest independent-practice denial rate database in PT — is the durable competitive advantage that no single-practice or enterprise tool can replicate.

---

## Competitive Positioning Summary

**ClearPT's positioning statement:**

> "ClearPT is the only PT practice management software built for solo practices — not a scaled-down enterprise tool — that prevents insurance claim denials before they happen. For less than $80/month, solo PTs recover the $125,000/year they're losing to preventable billing errors."

**Strategic positioning map:**

```
                    HIGH PRICE
                        |
         WebPT          |          Prompt
      ($164-307/mo)     |       ($75-289/mo)
                        |
  ----------------------+----------------------
  WEAK DENIAL           |    STRONG DENIAL
  PREVENTION            |    PREVENTION
                        |
   Jane App             |
  (100-150 US)          |
  ClinicSource          |     ★ CLEARPT TARGET
  ($79.95/mo)           |     (<$80/mo, full denial
  SPRY ($79-200/mo)     |      prevention analytics)
                        |
                    LOW PRICE
```

**The unoccupied quadrant:** Low price + strong denial prevention. ClearPT is the only product that can credibly occupy this space, and the first to build there owns the solo-practice PT market.

---

*Product Brief: ClearPT — Physical Therapy Practice Management*
*Date: 2026-12-16 | Author: Root | Workflow: create-product-brief | Steps Completed: 1–6*
