---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/physical-therapy-practice-management.md
  - _bmad-output/planning-artifacts/product-brief-physical-therapy-practice.md
  - _bmad-output/planning-artifacts/research/market-physical-therapy-practice-research-2026-12-15.md
workflowType: 'prd'
productName: ClearPT
date: '2026-12-16'
author: Root
classification:
  projectType: saas_b2b
  domain: healthcare
  complexity: high
  projectContext: greenfield
---

# Product Requirements Document — ClearPT

**Author:** Root
**Date:** 2026-12-16
**Product:** ClearPT — Physical Therapy Practice Management

---

## Executive Summary

ClearPT is a web-based practice management platform for solo and 1–3 clinician outpatient physical therapy practices. It unifies SOAP documentation, insurance claim submission, and **proactive pre-submission denial prevention** in a single workflow priced under $80/month per clinician — an unoccupied price-and-capability combination in the market.

**The core insight:** the SOAP note is the claim. Every note in ClearPT simultaneously functions as a clinical record and a billing pre-check. As a clinician documents, the platform validates PT-specific billing rules — 8-minute rule unit counts, KX modifier thresholds, Plan of Care certification currency, NCCI edit conflicts, PTA reduction applicability — and surfaces a denial risk score before submission. Denials are caught in the note, not discovered in the ERA.

**Market problem being solved:** Solo PT practices average an 18% claim denial rate, translating to ~$125,000/year in lost or delayed revenue. 86% of these denials are preventable. No tool under $80/month currently addresses this. Enterprise tools (WebPT at $164–307/mo, Prompt at $75–289/mo) price out solo operators. Budget tools (ClinicSource at $79.95/mo, TheraPlatform at <$50/mo) catch denials only after submission — or not at all.

**Target market:** 38,000+ outpatient PT clinics in the US; ~18,000 single-site practices significantly underserved. TAM at $79/clinician/month: ~$170M ARR at full penetration of solo-practice segment.

**Go-to-market:** AppSumo LTD at $99/clinician as first-mover in the PT practice management category; community-led growth via PT Facebook groups and r/physicaltherapy; SEO targeting "WebPT alternatives" and "affordable PT billing software."

### What Makes ClearPT Special

**Proactive, not reactive denial prevention.** Every competitor surfaces denied claims after the ERA arrives. ClearPT surfaces them before the claim leaves the building. This is a structural insight — built into the documentation layer, not bolted on as a post-submission audit tool.

**PT-specific billing intelligence embedded in the note.** The 8-minute rule, KX modifier thresholds, Plan of Care certification tracking, NCCI edits, and PTA reduction rules are not generic billing rules. They are PT-specific. ClearPT encodes them into the SOAP note workflow so clinicians document and validate simultaneously, eliminating the documentation-billing disconnect that causes the majority of preventable denials.

**Solo-practice pricing with enterprise billing depth.** The gap between "affordable tools with no billing intelligence" and "billing-intelligent tools priced for 10+ clinician groups" is ClearPT's market. $79/month all-inclusive with denial analytics has never existed in this category.

**First-mover on AppSumo in PT practice management.** No PT practice management software has launched on AppSumo. The ROI story — one recovered denied claim per week covers the LTD cost forever — is unusually compelling and concrete.

## Project Classification

- **Project Type:** SaaS B2B — web application, multi-tenant, clinician and practice-owner facing
- **Domain:** Healthcare (high complexity) — HIPAA-regulated, PHI handling, insurance claims infrastructure, clearinghouse integration
- **Complexity:** High — HIPAA compliance, 837P/277CA/270/271 EDI transactions, payer-specific billing rules, clearinghouse partner integration
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

**Primary success signal:** Measurable reduction in claim denial rate among active users.

| Metric | Baseline | ClearPT Target | How Measured |
|--------|----------|---------------|--------------|
| Claim denial rate | 13–22% (industry avg) | <6% for 60-day active users | Clearinghouse submission data |
| Preventable denial rate (8-min, KX, POC, NCCI) | 8–12% | <1% | Pre-submission flag resolution rate |
| Billing staff time/week | 15–20 hours | <5 hours | 90-day survey |
| Documentation time/visit | 15–20 minutes | <8 minutes | In-app session timing |
| ERA reconciliation time/batch | 2–4 hours | <30 minutes | ERA module completion tracking |
| First-pass claim acceptance | 78–87% | >95% | Clearinghouse 277CA response |

**User "Aha!" moment:** Clinician documents their first note, sees a real pre-submission denial risk flag for a current patient (e.g., KX modifier threshold 2 visits away), corrects it, submits a clean claim. This event — which occurs within the first 3 visits documented — is the moment ClearPT becomes irreplaceable. It must occur before the trial ends.

**User satisfaction targets:**
- NPS: >50 at 90-day mark (healthcare SaaS benchmark: 30–40)
- CSAT for onboarding: >4.5/5
- Support ticket volume: <1.5 per active user per month, declining trend

### Business Success

**Short-term (Months 1–6):**
- 50+ beta design-partner practices using ClearPT for ≥30 days with active claims before AppSumo launch
- AppSumo LTD generates $50,000–$150,000 gross revenue (500–1,500 LTD purchases)
- 25+ verified Capterra/G2 reviews with specific denial recovery ROI before AppSumo
- <5% refund rate on LTD purchases (gate for full AppSumo campaign)

**Medium-term (Months 6–18):**
- 350 paying clinicians
- $22,000 MRR from SaaS subscriptions by Month 12
- <3% monthly churn
- Page 1 organic ranking for "WebPT alternatives" within 12 months

**Long-term (Year 2–3):**
- 600 clinicians → $570K ARR (Year 2)
- 1,500 clinicians → $1.4M ARR (Year 3)
- Net Revenue Retention >110% from multi-clinician upgrades

**Go/No-Go Decision Points:**
- Month 3: 200+ LTD purchases and <5% refund rate → proceed to full AppSumo campaign
- Month 6: Median denial rate reduction ≥40% across beta cohort → invest in SEO and content
- Month 12: NPS >50 and 350 paying clinicians → proceed to OT/SLP expansion
- Exit trigger: <100 paying clinicians at Month 12 or NPS <30 → reassess pricing, channel, or core scrubbing engine

### Technical Success

- Successfully submit and receive ERA for 100+ claims across 10+ beta practices without data loss
- Pre-submission scrubbing catches >80% of flagged denial types in controlled test cases (8-minute rule, KX modifier, POC expiry, NCCI edits)
- HIPAA compliance audit passed before public launch (AWS HIPAA BAA, PHI encrypted at rest and in transit)
- Data migration from WebPT and ClinicSource completed for 10+ beta practices with zero data loss
- 99.9% uptime during business hours (measured by cloud provider SLA)
- SOAP note save-to-claim-submission <5 seconds p95

## Product Scope

### MVP — Minimum Viable Product

**MVP test:** Can a solo PT practice use ClearPT to submit all Medicare and commercial insurance claims for a full month, without external billing software, while preventing their most common denial types?

**Core user journeys supported by MVP:**
- Owner-clinician documents visit, sees pre-submission denial risk flag, corrects note, submits clean claim
- Billing coordinator receives ERA, ERA auto-posts payments, reviews denial queue
- Front desk completes patient digital intake, runs real-time eligibility verification

**Must-Have Capabilities:**

| Feature | Why Essential |
|---------|--------------|
| PT-specific SOAP note templates (eval, daily, discharge) | Starting point for all billing; without PT specificity, denial prevention is impossible |
| 8-minute rule auto-calculation | Most common preventable denial type; must be in the note |
| KX modifier threshold tracker per patient episode | #2 most common Medicare denial; must alert before the threshold, not after |
| Pre-submission denial risk scoring (Green/Yellow/Red) | Core differentiator; without it ClearPT is just another PT EMR |
| NCCI edit, POC certification, PTA reduction checks | Complete the preventable-denial coverage needed to validate the core claim |
| 837P claim generation from SOAP note (no double-entry) | Without claim submission, product is an EMR, not a practice management solution |
| Clearinghouse integration (Availity or Change Healthcare) | Required for Medicare and commercial payer electronic submission |
| 270/271 real-time eligibility verification | Catches 26% of denials that trace to intake errors |
| ERA (835) auto-posting | Recovers 15–20 hours/week of manual billing time; second most cited pain point |
| Denial queue with rework workflow | Actionable response to remaining denials after submission |
| Root-cause denial analytics dashboard (by payer, CPT, reason) | Transforms ClearPT from billing tool to practice intelligence |
| Appointment scheduling (1–3 clinicians) | Must integrate with documentation or note context is lost |
| Digital patient intake forms with HIPAA e-signature | Closes the intake error gap that causes 26% of denials |
| Authorization tracking (visits remaining, auth expiry alerts) | Authorization exhaustion is a top denial reason |
| Multi-clinician access (up to 3 providers) | Serves Jennifer persona from day one |

### Growth Features (Post-MVP, Months 6–12)

- AI ambient scribing (audio → structured SOAP note; compliance-reviewed)
- Remote Therapeutic Monitoring (RTM) billing CPT codes and workflow
- Outcomes tracking and patient-reported outcome measures (PROMs)
- Prior authorization request generation workflow
- Native mobile app for documentation on the go
- Payer-specific intelligence ("Your Cigna denial rate is 3× network average — 3 CPT codes driving it")
- Telehealth/video visit integration
- Benchmarking network averages (enabled at 50+ practices)

### Vision — Year 2+

- OT and SLP billing modules (same engine, 3× TAM)
- RCM-as-a-Service (managed billing at 4–5% of collections)
- Insurance contract analysis (identify below-market payer rates)
- Referral network optimization (which referrers send highest-value patients)
- Multi-location support (10+ clinician group practices)
- Direct payer connections (bypass clearinghouse for top-5 payers)

---

## User Journeys

### Journey 1: Sarah — Owner-Clinician, Denial Rate Crisis

**Who:** Sarah, solo PT practice owner, 10–12 patients/day, majority Medicare + commercial. Currently on WebPT at $200+/month. Discovers 2–3 denials/week she or her coordinator didn't catch.

**Opening scene:** WebPT sends a price increase notice. Sarah posts in "PT Business Owners" Facebook group: "Any WebPT alternatives under $100?" Three peers mention ClearPT; one shares her 2-month ROI data.

**Discovery → Trial:**
Sarah reads ClearPT's blog post "Why 86% of PT Claim Denials Are Avoidable." She watches the 8-minute demo showing pre-submission claim scoring in real time. She calculates: she loses ~$2,500/month to denials. If ClearPT catches 30% of them, that's $750/month recovered. The LTD is $99 once.

She signs up for the 14-day free trial. ClearPT's white-glove migration team imports her last 3 months of patient data from WebPT within 3 business days.

**Critical moment:**
Sarah documents her first 10 patient visits. She sees 3 real-time denial risk flags on existing claims — including one warning that Mrs. Johnson's KX modifier limit is 2 visits away. WebPT never surfaced this. She corrects the upcoming visit plan. She submits a clean claim.

"It flagged that Mrs. Johnson's KX modifier limit was 2 visits away — WebPT never told me that."

**ERA auto-posting:**
Her first ERA auto-posting session reconciles in 20 minutes versus her usual 2-hour manual process. Her billing coordinator says: "I got 4 hours back this week."

**Purchase decision:**
"$99 once versus $225/month. That's paid back in one rework-avoided denial." She buys the LTD plus an additional seat for her billing coordinator.

**Month 2 outcome:**
Denial rate drops from 19% to 6%. She shares results in the Facebook group, generating 3 referrals. She leaves a 5-star Capterra review with specific denial recovery ROI.

**Journey requirements revealed:**
- Pre-submission flag surfaced within the note editor, not in a separate billing module
- KX modifier threshold tracking at the patient-episode level with visit countdown
- ERA auto-posting with clear reconciliation summary
- Data migration tool for WebPT and ClinicSource
- Shareable analytics for social proof (ROI report for Capterra review)

---

### Journey 2: Marcus — New Practice Owner, First-Time Setup

**Who:** Marcus, PT starting his own practice after 5 years at a hospital-employed group. Opening a 1,200 sq ft outpatient clinic. Has never chosen or implemented practice management software. Projecting $180K/year at full capacity (8 patients/day).

**Opening scene:**
Marcus is at the APTA PPS conference. He's evaluating software before his first patient walks in the door. His colleague recommends ClearPT: "It literally teaches you the billing rules as you document."

**Discovery → Onboarding:**
Marcus discovers that the $99 LTD removes the pricing risk entirely during his ramp period. He signs up. The onboarding wizard walks him through payer enrollment, NPI setup, and Medicare MAC credentialing checklist.

**First week:**
Marcus documents his first evaluation. The SOAP template guides him through functional limitation documentation required for Medicare. When he selects evaluation CPT code 97162 and documents 45 minutes of treatment time, the 8-minute rule calculator automatically calculates 5 billable units — something Marcus didn't know how to count manually.

**Critical moment:**
Marcus submits his first claim. It comes back accepted. He sees a 100% first-pass acceptance rate after his first 2 weeks. He realizes he's avoiding the billing errors his hospital-employed colleagues told him were "inevitable for new practices."

"It doesn't let me do the wrong thing. It tells me what's required before I make a mistake."

**90-day outcome:**
Marcus ends his first 90 days with a denial rate of 4% — below the industry benchmark of 13–22% — without hiring a full-time biller.

**Journey requirements revealed:**
- Onboarding wizard: NPI setup, payer enrollment checklist, MAC credentialing guidance
- SOAP template with contextual guidance on Medicare documentation requirements
- 8-minute rule calculation visible inline during documentation
- Clear first-claim submission flow for new users
- Ability to run as a solo practice with no additional staff until revenue supports it

---

### Journey 3: Jennifer — Scaling from Solo to 3 Clinicians

**Who:** Jennifer, PT practice owner growing from solo to small group. Just hired two associate PTs. Billing complexity tripled overnight — multiple provider credentialing, PTA vs. PT billing rules, tracking authorization limits per provider. Currently on ClinicSource; struggling at three providers.

**Opening scene:**
Jennifer's billing coordinator calls: "Mrs. Davis's claim was denied — NCCI edit conflict. We billed 97110 and 97530 together, but it looks like they can't be billed together without modifier 59." Jennifer didn't know ClinicSource was supposed to flag this.

**Discovery → Evaluation:**
Jennifer searches "ClinicSource alternative 3 clinicians" and finds ClearPT. She runs a free trial and immediately notices that the NCCI edit check is built into the claim builder — it flags the exact code combination that caused her denial, with a one-click modifier 59 resolution.

**Setup for 3 clinicians:**
Jennifer adds her two associate PTs in the multi-clinician settings. The KX modifier tracker now shows separate threshold counters per clinician per patient episode. When her PTA associate sees a Medicare patient, the PTA reduction rule (payment at 85% of fee schedule) is auto-applied and documented in the note.

**Critical moment:**
Jennifer opens the denial analytics dashboard. She sees that one associate has a 14% denial rate on CPT 97012 (mechanical traction) — 3× the practice average. She can trace it to documentation: the associate isn't documenting the clinical justification required for mechanical modality reimbursement. Jennifer corrects this in a single team meeting.

"One dashboard shows all three providers. I can see exactly which clinician is causing which denials."

**Month 3 outcome:**
Practice-wide denial rate drops from 17% to 5%. She upgrades from LTD to 3-clinician monthly subscription.

**Journey requirements revealed:**
- Per-clinician denial analytics, not just practice-level
- Multi-clinician KX modifier tracking: separate counters per patient episode per provider
- PTA reduction rule auto-application and documentation flag
- NCCI edit detection with modifier resolution workflow
- Role-based access: associate PTs document, owner reviews analytics

---

### Journey 4: Billing Coordinator — ERA Reconciliation and Denial Queue

**Who:** Maria, part-time billing coordinator for a 2-clinician practice. Works 20 hours/week. Currently spends 15 of those hours on manual billing follow-up: comparing ERA printouts to open claims, writing appeal letters, calling payer provider lines.

**Opening scene:**
Maria arrives Monday morning to find 3 ERAs downloaded overnight from 2 payers. Under the old system, she would spend 2 hours matching each ERA payment to open claims in a spreadsheet. Under ClearPT, the ERA auto-posts while she was away.

**ERA auto-posting workflow:**
Maria opens ClearPT's reconciliation queue. The 3 ERAs have auto-posted: 47 claims reconciled. 3 flags require her attention: 1 underpayment (Aetna paid $12.50 less than contractual rate), 2 denials (CO-97: service not covered by plan type; CO-4: service inconsistent with patient age).

Each denial has a one-click rework queue entry with the CARC/RARC code translated to plain English, the original claim attached, and a note field for her appeal letter.

**Appeal workflow:**
Maria resolves both denials in 25 minutes total. She escalates the Aetna underpayment to the practice owner. Total billing time this Monday: 40 minutes, versus her old 4+ hours.

**Journey requirements revealed:**
- ERA auto-posting fires overnight or on receipt, not requiring manual trigger
- Reconciliation queue surfaces only exceptions (denials, underpayments, unmatched payments)
- CARC/RARC codes translated to actionable plain-English descriptions
- One-click rework workflow with original claim data pre-populated
- Underpayment variance flagging against expected contractual amounts

---

### Journey 5: Practice Owner — Monthly Financial Review

**Who:** Sarah (same solo PT from Journey 1), 6 months after switching to ClearPT.

**Opening scene:**
Sarah opens ClearPT's analytics dashboard on the first of the month. She's doing her monthly financial review before her accountant call.

**Dashboard review:**
- Denial rate: 5.2% (industry avg: 18%)
- Recovery rate: 94% of denied claims reworked successfully
- Top denial driver this month: PR-2 (patient responsibility, deductible) — not a scrubbing issue, but a patient communication opportunity
- ERA reconciliation: $0 unreconciled balance
- Payer breakdown: Blue Cross denial rate dropped from 11% to 2% after she fixed her functional limitation documentation format

**Actionable insight:**
The dashboard flags that her denial rate for CPT 97535 (self-care management training) is 8% — above the ClearPT network average of 3% for practices in her state. She clicks through to see the most common denial reason: "insufficient documentation of patient education provided." She adds a documentation reminder to her daily note template for 97535.

**Journey requirements revealed:**
- Monthly denial rate trend chart with payer-level and CPT-level breakdowns
- Recovery rate tracking (% of denied claims successfully reworked)
- Network benchmark comparison (requires 50+ practices; shown when available)
- Actionable insight surface: when a CPT code's denial rate exceeds network average, the system explains the most common reason
- Template customization: clinician can add documentation reminders to specific CPT codes in their note template

### Journey Requirements Summary

Capabilities revealed across all journeys:

| Capability Area | Journeys | Priority |
|----------------|----------|----------|
| Pre-submission denial risk scoring (embedded in SOAP editor) | 1, 2, 3 | MVP |
| PT-specific billing rule validation (8-min, KX, NCCI, PTA, POC) | 1, 2, 3 | MVP |
| ERA auto-posting and reconciliation queue | 1, 4 | MVP |
| Multi-clinician per-provider analytics | 3, 5 | MVP |
| Digital patient intake + eligibility verification | 2 | MVP |
| Appointment scheduling with auth tracking | 2, 3 | MVP |
| Data migration (WebPT, ClinicSource) | 1 | MVP |
| Onboarding wizard for new practices | 2 | MVP |
| Template customization per CPT code | 5 | Growth |
| Network benchmarking | 5 | Growth |

---

## Domain-Specific Requirements

### Compliance & Regulatory

**HIPAA Privacy and Security Rule (45 CFR Parts 160 and 164):**
- All Protected Health Information (PHI) encrypted at rest (AES-256) and in transit (TLS 1.3+)
- Business Associate Agreements (BAA) required with all subprocessors handling PHI (AWS, clearinghouse partner, email provider)
- Role-based access control (RBAC): clinicians access only their own patient records by default; practice owners access all records within their practice; no cross-practice data access
- Minimum Necessary standard enforced: staff roles access only PHI required for their function
- Audit logging: all PHI access, modification, and export events logged with user, timestamp, and IP; logs immutable and retained for 6 years
- Breach notification protocol: procedures for detecting and reporting breaches within HIPAA 60-day window
- MFA required for all user accounts
- Session timeout: auto-logout after 30 minutes of inactivity on PHI-containing pages

**Medicare and Medicaid Billing Compliance:**
- 8-minute rule (CMS Pub. 100-02, Ch. 15, §230) enforced on all timed therapeutic CPT codes — system prevents submission of incorrect unit counts
- KX modifier application rules for Medicare therapy caps (CMS Claims Processing Manual, Ch. 5, §10.2) — system auto-tracks per-beneficiary therapy cap and auto-applies KX when threshold met
- Plan of Care certification requirements (CMS Conditions of Participation, §484.60) — system tracks POC expiry dates and blocks claim submission when POC requires renewal
- PTA/OTA Reduction Rule (CY2020 PFS Final Rule, §50.1) — 85% payment reduction auto-applied and documented when PTA provides services to Medicare beneficiaries
- Functional Limitation Reporting (G-codes) deprecated as of 2019; system must NOT generate G-codes for post-2019 claims

**Electronic Data Interchange (EDI) Standards:**
- 837P Professional claim format (ASC X12 v5010A1) for outbound claim submission
- 277CA Claim Acknowledgment processing for claim status tracking
- 835 Electronic Remittance Advice processing for ERA auto-posting
- 270/271 Eligibility Inquiry/Response for real-time insurance verification
- Clearinghouse partner must hold current CMS trading partner status and CAQH EnrollHub integration for payer enrollment

**NCCI (National Correct Coding Initiative) Edit Compliance:**
- Procedure-to-procedure edit pairs updated quarterly per CMS release schedule
- Medically Unlikely Edits (MUEs) validated before submission
- Modifier 59 / XE / XP / XS / XU application guidance provided when NCCI edit conflict detected

### Technical Constraints

**Data Sovereignty and Storage:**
- All PHI stored exclusively on US-based servers (AWS us-east-1 or us-west-2)
- No PHI transmitted to or processed by systems outside US jurisdiction
- Clearinghouse partner must attest to HIPAA-compliant infrastructure and US data residency

**Encryption Requirements:**
- PHI at rest: AES-256 encryption minimum
- PHI in transit: TLS 1.3+ for all connections; TLS 1.0 and 1.1 disabled
- Database credentials and API keys stored in AWS Secrets Manager, not application code or environment files
- Encryption key rotation: annual minimum, with documented key management procedure

**Audit and Access Logging:**
- Application-level audit log: all CRUD operations on PHI records with user ID, timestamp, IP, action type, and affected record ID
- Authentication log: login, logout, failed login, MFA events
- Clearinghouse transaction log: all 837P, 277CA, 835, 270/271 messages with timestamps and reference numbers
- Log retention: 6 years minimum per HIPAA requirement
- Logs must be write-once, tamper-evident

### Integration Requirements

**Clearinghouse Integration (Primary):**
- Availity or Change Healthcare (Optum) as primary clearinghouse partner
- Integration via clearinghouse API (not file upload) for real-time transaction processing
- 837P submission → 277CA acknowledgment turnaround: <2 hours for most payers
- ERA (835) auto-retrieval: polling interval ≤4 hours during business hours

**Insurance Eligibility:**
- Real-time 270/271 eligibility check against 500+ payers via clearinghouse
- Response time: <30 seconds for eligibility confirmation
- Eligibility verification stores result in patient record with timestamp and coverage details

**Data Migration:**
- WebPT export: patient demographics, insurance, appointment history, SOAP note history, claims history
- ClinicSource export: patient demographics, insurance, appointment history, SOAP note history
- Migration tool: web-based import wizard with field mapping and validation preview
- Migration SLA: white-glove migration completed within 3 business days for practices ≤500 active patients

### Risk Mitigations

**Payer rule library maintenance:**
- CMS billing rule updates (quarterly) tracked and applied within 30 days of CMS effective date
- NCCI edit table updates (quarterly) auto-applied on release date
- Clearinghouse rejection codes mapped to actionable plain-English guidance; mapping table updated monthly
- Payer-specific LCD (Local Coverage Determination) reference documentation linked where applicable

**HIPAA breach risk mitigation:**
- Penetration test: annual third-party pentest with findings remediated before public launch
- SOC 2 Type II audit: target within 18 months of launch
- Employee training: all employees with PHI access complete HIPAA training annually with signed acknowledgment
- Incident response plan: documented breach detection, containment, and notification procedure

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**The note-as-claim paradigm.**
Every PT practice management tool separates documentation from billing. Clinicians document in one workflow; billing staff process claims in another. The result is systematic disconnect: clinical notes are written for clinical purposes, and billing validity is assessed only after the fact — when errors are expensive to fix.

ClearPT inverts this. The note editor is simultaneously a billing pre-flight check. Every CPT code selection triggers real-time rule validation. The clinician does not finish documenting until billing validity is confirmed. This is not a feature; it is an architectural decision that reorders the entire workflow.

No existing product at any price point has built this bidirectional integration at the note level for outpatient PT. WebPT and Prompt validate claims in a billing module after documentation is complete. ClinicSource validates format, not clinical-to-billing coherence. SPRY PT is the closest but lacks the depth of PT-specific rule coverage.

**Network denial intelligence as a moat.**
Every practice's claim submission and denial outcome is an anonymized data point in a growing dataset. At 50+ practices, ClearPT can surface benchmarks: "Your CPT 97110 denial rate is 2× the network average for Cigna." At 500+ practices, the network's aggregate denial-rate-by-payer-by-CPT-code dataset becomes the most comprehensive independent-practice denial intelligence corpus in PT. No single practice, no enterprise vendor, and no payer advisory organization has this data at the independent-practice level. This is a durable moat that strengthens with every new practice that joins.

### Validation Approach

**Beta cohort validation (before AppSumo launch):**
- 10–15 beta practices using ClearPT for ≥60 days with active claims
- Primary metric: median denial rate reduction ≥40% vs. self-reported baseline
- Secondary metric: pre-submission flag resolution rate >80% (flags reviewed and resolved before claim submission)
- Go/no-go: if beta cohort does not show ≥20% denial rate reduction, halt AppSumo launch and redesign scrubbing engine

**Scrubbing engine accuracy validation:**
- 100 test cases per denial category (8-minute rule, KX modifier, POC expiry, NCCI edits)
- Target: >80% true-positive rate (correctly flags claims that would have been denied)
- Target: <5% false-positive rate (flags clean claims incorrectly, causing unnecessary friction)

### Risk Mitigation

**Payer rule staleness risk:** Billing rules change quarterly. A stale rule library creates false confidence — the scrubbing engine passes claims that will be denied. Mitigation: dedicated payer rule library maintenance role; quarterly CMS release calendar; automated regression testing against known-denied-claim test cases after every rule update.

**False positive friction risk:** Too many false flags will train clinicians to dismiss alerts without reading them. Mitigation: track flag dismissal rate by alert type; if any alert type exceeds 30% dismissal rate without correction, review accuracy and either improve specificity or suppress the alert.

---

## SaaS B2B Specific Requirements

### Multi-Tenancy and Data Isolation

- Strict tenant isolation: no practice accesses another practice's patient, claim, or financial data under any circumstances
- Each practice is a separate tenant with isolated database schemas or logical partitions
- Tenant provisioning: new practice activated within 30 seconds of account creation
- Tenant deactivation: data retained for 7 years post-deactivation per HIPAA retention requirements; export available during retention period

### Role and Permission Model

| Role | Capabilities |
|------|-------------|
| Practice Owner | Full access to all patients, claims, analytics, billing, settings; can add/remove users |
| Associate Clinician | Access to own patient records; cannot view other clinicians' patients unless shared; no billing analytics; no settings |
| Billing Coordinator | Access to all claims, ERA queue, denial queue; read-only on clinical notes; no settings |
| Front Desk | Appointment scheduling, patient intake, eligibility verification; no clinical notes; no billing |

Role assignment is per practice; a user can have different roles in different practices (e.g., an associate PT who also owns a second practice).

### Subscription and Billing Model

- **Base plan:** $59/month — scheduling + SOAP documentation (no insurance billing)
- **Full plan:** $79/month — adds denial analytics, ERA auto-posting, pre-submission scrubbing
- **LTD:** $99/clinician one-time (AppSumo) — full features for 1 year, then standard pricing
- **Additional clinicians:** $79/month per additional clinician (Full plan pricing)
- Billing cycle: monthly, annual discount available (2 months free equivalent)
- Payment: Stripe; practices billed per active clinician (users who have documented at least 1 note in the billing period)

### Onboarding Requirements

**New practice onboarding wizard (must complete before first claim submission):**
1. Practice NPI and Tax ID entry
2. Rendering provider NPI(s) and credentials
3. Payer enrollment: clearinghouse enrollment for Medicare Part B MAC and top 3 commercial payers
4. Fee schedule upload or standard fee schedule selection
5. HIPAA BAA e-signature
6. Test claim submission to sandbox payer (validates clearinghouse connection before live submission)

**Estimated onboarding time target:** <60 minutes for a practice with an existing clearinghouse enrollment; <2 hours for a practice starting from scratch.

### Technical Architecture Considerations

**Technology choices driven by domain constraints:**
- Cloud: AWS (HIPAA-eligible services, US data residency, existing HIPAA BAA program)
- Database: PostgreSQL with column-level encryption for PHI fields
- Authentication: Auth0 or AWS Cognito with MFA enforcement
- Clearinghouse: Availity CAQH EnrollHub API or Change Healthcare API
- Background jobs: separate from web tier for ERA polling, claim status checks, and denial analytics processing
- SOAP note editor: browser-based, not a native app (desktop-primary workflow)

**Availability target:** 99.9% uptime during 7am–8pm local time Monday–Friday (clinical hours); 99.5% uptime outside clinical hours.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the product must be capable of handling a complete billing month for a solo practice, with the pre-submission scrubbing engine functional for the 5 highest-volume denial categories (8-minute rule, KX modifier, POC expiry, NCCI edits, prior authorization currency). The MVP is not feature-complete; it is denial-prevention-complete for the most common failure modes.

**Resource Requirements:** 2 full-stack engineers + 1 healthcare billing domain expert (can be part-time consultant or advisory role); 6–8 weeks to working beta.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo PT owner-clinician: document → scrub → submit → ERA auto-post → review analytics
- Billing coordinator: ERA queue → deny queue → rework → resubmit
- Front desk: schedule → intake → eligibility verify

**Must-Have Capabilities:**
- PT SOAP note templates (evaluation, daily note, discharge summary)
- 8-minute rule auto-calculation
- KX modifier threshold tracker per episode
- Pre-submission denial risk scoring (5 denial categories minimum: 8-min, KX, POC, NCCI, auth)
- 837P claim generation from note data
- Clearinghouse integration (Availity or Change Healthcare)
- 270/271 real-time eligibility verification
- ERA (835) auto-posting
- Denial work queue with rework workflow
- Denial analytics dashboard (by payer, CPT, reason code)
- Appointment scheduling (1–3 clinicians)
- Digital patient intake with HIPAA e-signature
- Authorization tracking (visits remaining, expiry alerts)
- Data migration tool (WebPT, ClinicSource)
- Multi-clinician access with RBAC
- HIPAA-compliant infrastructure (AWS BAA, PHI encryption)

### Post-MVP Features (Phase 2 — Months 6–12)

- AI ambient scribing
- RTM (Remote Therapeutic Monitoring) billing CPT codes and workflow
- Patient-reported outcome measures (PROMs)
- Prior authorization request generation
- Mobile app (iOS, Android) for documentation
- Payer-specific intelligence insights
- Telehealth/video visit integration
- Network benchmarking dashboard (at 50+ practices)
- Template customization per CPT code

### Post-MVP Features (Phase 3 — Year 2+)

- OT/SLP billing modules
- RCM-as-a-Service managed billing
- Insurance contract analysis
- Multi-location support (10+ clinician group practices)
- Direct payer connections
- Referral network optimization analytics

### Risk Mitigation Strategy

**Technical Risks:**
- Clearinghouse integration complexity: start with a single clearinghouse partner (Availity or Change Healthcare) and their sandbox environment during beta; do not attempt multi-clearinghouse support in MVP.
- HIPAA compliance: engage a HIPAA compliance consultant before writing the first line of production code; compliance review is a gate on beta launch.
- Payer rule library accuracy: seed with 3 payers (Medicare, Cigna, Blue Cross) for beta; expand payer-specific rules post-beta based on user distribution.

**Market Risks:**
- If AppSumo LTD buyers do not convert to SaaS at Month 18, the LTD cohort does not fund growth. Mitigation: design expansion revenue hooks (additional clinicians, RTM add-on) that naturally trigger at the 6-month mark.
- If WebPT or SPRY PT launches a matching feature set at a comparable price, ClearPT's window narrows. Mitigation: network denial data moat grows with scale; first-mover AppSumo community lock-in.

**Resource Risks:**
- Payer rule maintenance requires ongoing domain expertise. Mitigation: automate quarterly CMS rule update ingestion where possible; hire 1 part-time PT billing consultant for rule validation.

---

## Functional Requirements

### Patient and Episode Management

- FR1: Clinicians can create, view, and edit patient demographic records including contact information, date of birth, and emergency contacts
- FR2: Front desk staff can capture insurance information (primary and secondary) for each patient during intake
- FR3: Clinicians can create and manage care episodes per patient, with episode-level tracking of diagnosis codes, Plan of Care dates, and treating provider
- FR4: Clinicians can track authorization details per episode: authorized visits, visits remaining, authorization number, effective dates, and expiry alerts
- FR5: The system sends automated alerts when authorization visits remaining reach a configurable threshold (default: 2 visits)
- FR6: The system sends automated alerts when Plan of Care certification is due for renewal before the renewal date
- FR7: Practice owners can search patients by name, date of birth, or insurance ID across all episodes
- FR8: Billing coordinators can view complete claim and payment history per patient episode

### Clinical Documentation

- FR9: Clinicians can create SOAP notes using PT-specific templates: initial evaluation, daily treatment note, re-evaluation, and discharge summary
- FR10: Clinicians can select CPT codes for each visit from a filtered list of PT-relevant codes; the system auto-suggests based on visit type
- FR11: Clinicians can enter treatment time per CPT code; the system auto-calculates billable units using the 8-minute rule and displays the calculated units inline
- FR12: Clinicians can apply digital signature to completed notes; signed notes are locked from editing and timestamped
- FR13: Clinicians can dictate notes and have dictation transcribed to text (voice-to-text, non-AI) as an input option
- FR14: Notes are auto-saved every 30 seconds; unsaved notes are recoverable after session interruption
- FR15: Clinicians can link SOAP notes to scheduled appointments; note context (patient, provider, date) pre-populates from appointment
- FR16: Practice owners can configure custom documentation reminder fields per CPT code that appear during note creation for that code

### Billing Intelligence and Claim Scrubbing

- FR17: The system evaluates each claim for denial risk in real time as the clinician completes the SOAP note, displaying a risk score (Green/Yellow/Red) before submission
- FR18: The system checks each claim for 8-minute rule unit count consistency between documented treatment time and selected billable units, and flags discrepancies with specific corrective guidance
- FR19: The system tracks Medicare therapy cap utilization per patient per episode, alerts when the KX modifier threshold is approaching (configurable; default: 2 visits before threshold), and auto-applies the KX modifier when the threshold is exceeded
- FR20: The system checks all claim CPT code combinations against the current NCCI procedure-to-procedure edit table and flags conflicts with the applicable modifier resolution option (Modifier 59/XE/XP/XS/XU)
- FR21: The system validates that the Plan of Care certification date is current for the claim date of service, and blocks submission when POC requires renewal
- FR22: The system auto-applies and documents the PTA/OTA 85% reduction rule when a PTA or OTA is the rendering provider for Medicare services
- FR23: The system checks prior authorization currency against the episode's authorization record and flags claims where service date exceeds authorization expiry
- FR24: Each denial risk flag includes: the specific rule violated, plain-English explanation of the denial risk, and a one-click navigation path to the note field requiring correction
- FR25: Clinicians can override a Yellow or Red risk flag with a documented clinical justification; the override is logged with timestamp and justification text

### Insurance Claim Submission

- FR26: Clinicians can submit individual claims or batch-submit all ready claims for a date range to the clearinghouse
- FR27: The system generates 837P Professional claims from SOAP note and patient insurance data without requiring double-entry of clinical or demographic information
- FR28: The system receives and displays 277CA claim acknowledgment status for each submitted claim within 4 hours of submission
- FR29: Billing coordinators can view submission status for all claims: pending, accepted, rejected, denied
- FR30: The system supports claims with up to 6 CPT codes per visit date
- FR31: The system supports coordination of benefits (COB) claim submission when primary and secondary insurance are both present
- FR32: The system performs real-time eligibility verification (270/271) on demand for any patient; front desk staff can run eligibility checks at intake and before each visit

### Payment Reconciliation (ERA)

- FR33: The system automatically retrieves and processes 835 ERA files from the clearinghouse at minimum every 4 hours during business hours
- FR34: The system auto-posts ERA payments to their corresponding claims without requiring manual matching; claims are reconciled and marked paid in the A/R ledger
- FR35: The system flags ERA line items that require attention: denied claims, underpayments (payment below contractual amount), and unmatched payments
- FR36: Billing coordinators receive a reconciliation summary after each ERA auto-post: total posted, total denied, total flagged for review
- FR37: Denied claims surfaced in the ERA are automatically added to the denial work queue with the CARC and RARC codes translated to plain-English denial reasons
- FR38: Billing coordinators can initiate a claim rework workflow from the denial queue: original claim data pre-populated, free-text appeal note field, and resubmission action

### Denial Analytics and Reporting

- FR39: Practice owners can view a denial rate dashboard showing: overall practice denial rate, denial rate by payer, denial rate by CPT code, and denial rate by CARC code, across selectable date ranges
- FR40: The dashboard displays denial rate trend over 12 months with period-over-period comparison
- FR41: The dashboard displays claim recovery rate: percentage of denied claims reworked and subsequently paid
- FR42: The dashboard shows the top 5 denial drivers (payer × CPT code combinations) ranked by denial count and dollar impact
- FR43: Practice owners can drill down from any summary metric to the underlying list of affected claims
- FR44: When a practice has ≥50 benchmark practices in the network, the dashboard shows anonymized network average denial rates alongside the practice's own rates
- FR45: Practice owners can export the denial analytics summary as a PDF report for accountant or business review meetings

### Appointment Scheduling

- FR46: Front desk staff and clinicians can view a weekly/daily calendar for 1–3 clinicians in a single practice
- FR47: Staff can create, edit, reschedule, and cancel appointments from the calendar view
- FR48: Appointment types include: Initial Evaluation, Follow-up Treatment, Re-evaluation, and Discharge
- FR49: The scheduling calendar displays authorization status for each appointment: visits remaining and authorization expiry date
- FR50: The system sends automated appointment reminders to patients via email and/or SMS, configurable by the practice at 24 hours and 2 hours before appointment
- FR51: Clinicians can initiate a SOAP note directly from a scheduled appointment, with patient, visit type, and date pre-populated

### Patient Intake and Insurance Verification

- FR52: Practices can send digital patient intake forms via email link; patients complete demographics, insurance information, and consent forms on their own device
- FR53: Intake forms include HIPAA Notice of Privacy Practices acknowledgment with HIPAA-compliant e-signature
- FR54: Patients can capture and upload insurance card images (front and back) during digital intake
- FR55: Upon intake form completion, the system automatically runs a real-time 270/271 eligibility verification and displays coverage details: active/inactive status, deductible, copay/coinsurance, therapy benefit details
- FR56: The intake form captures prior authorization number, authorized visit count, authorization dates, and referring provider information

### Practice Administration

- FR57: Practice owners can add, deactivate, and assign roles to users (associate clinician, billing coordinator, front desk)
- FR58: Practice owners can configure the practice's NPI, Tax ID, service locations, and fee schedule in the settings
- FR59: Practice owners can initiate the payer enrollment workflow for clearinghouse enrollment with new payers
- FR60: The system logs all user access to PHI records with user ID, timestamp, action, and affected record; this audit log is accessible to the practice owner and downloadable for compliance review
- FR61: Practice owners can initiate a data export of all patient records, notes, and claims in a structured format for practice continuity or migration purposes

---

## Non-Functional Requirements

### Performance

- The SOAP note editor saves a note within 1 second of the save action (p95, under normal load)
- Pre-submission denial risk score for a completed note renders within 2 seconds of note save (p95)
- Appointment calendar loads within 2 seconds for a 2-week view (p95)
- Denial analytics dashboard renders within 3 seconds for a 12-month date range (p95)
- ERA auto-posting processes 100 ERA line items within 60 seconds (measured from ERA file receipt to reconciliation queue update)
- Real-time 270/271 eligibility response displays within 10 seconds of initiation (p95; subject to clearinghouse SLA)

### Security

- All PHI at rest is encrypted using AES-256; encryption applies at the column level for PHI fields
- All PHI in transit is encrypted using TLS 1.3+; TLS 1.0 and 1.1 are disabled
- MFA is required for all user accounts and enforced at login; MFA bypass is not supported
- Sessions expire after 30 minutes of inactivity on pages containing PHI; session tokens are invalidated on logout
- Password policy: minimum 12 characters, must include uppercase, lowercase, number, and special character
- API access requires bearer token authentication; tokens expire after 24 hours; refresh token rotation enforced
- All infrastructure provisioned in AWS HIPAA-eligible services with an active BAA from AWS
- Annual third-party penetration test; critical and high findings remediated within 30 days of report
- SOC 2 Type II audit initiated within 12 months of public launch

### Reliability

- System uptime: 99.9% during clinical hours (7am–8pm local time, Monday–Friday); measured by cloud provider health checks
- Scheduled maintenance windows communicated to users ≥48 hours in advance and performed outside clinical hours
- Database point-in-time recovery (PITR) with 15-minute RPO; 1-hour RTO for database tier
- ERA auto-posting resilience: if clearinghouse connection is unavailable, the system queues ERA retrieval and retries every 15 minutes; processes ERAs in order upon restoration; no ERA data is lost
- SOAP note auto-save at 30-second intervals; in-progress notes recoverable for up to 72 hours after session interruption

### Scalability

- System supports up to 500 concurrent authenticated users (beta target) scaling to 5,000 by Month 18 without architecture changes
- Clearinghouse integration handles up to 10,000 claim transactions per day (target capacity at Year 2 scale)
- Denial analytics queries for a single practice support up to 50,000 historical claims without pagination performance degradation

### Accessibility

- Web application achieves WCAG 2.1 Level AA compliance for SOAP note editor and scheduling calendar (the primary clinical workflows)
- Forms and input fields include ARIA labels; screen reader compatibility for core workflows
- Color is not the sole indicator of denial risk status; denial risk indicators include icon, text label, and color

### Integration

- Clearinghouse API integration supports ANSI X12 v5010A1 transaction sets (837P, 835, 277CA, 270/271)
- Clearinghouse retry logic: failed claim submissions automatically retried 3 times with exponential backoff before surfacing as an error requiring manual intervention
- Data import accepts WebPT and ClinicSource export formats; import validator surfaces mapping errors before commit
- Outbound webhook support: practice owners can configure a webhook URL to receive claim status change events (accepted, denied, paid) for integration with external accounting systems

---

*Product Requirements Document — ClearPT*
*Date: 2026-12-16 | Author: Root | Workflow: create-prd | Steps Completed: All*
