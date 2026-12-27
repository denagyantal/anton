---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/trades-ar-collections-automation.md
  - _bmad-output/planning-artifacts/market-research-trades-ar-collections.md
  - _bmad-output/planning-artifacts/brief-trades-ar-collections.md
date: 2026-12-27
author: Root
workflowType: prd
idea: trades-ar-collections
classification:
  projectType: saas_b2b
  domain: fintech_payments
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document — ChaseWorks

**Author:** Root
**Date:** 2026-12-27
**Product:** ChaseWorks — Trades AR Collections Automation
**Status:** Ready for Architecture

---

## Executive Summary

ChaseWorks is a collections-first SaaS that automates accounts receivable follow-up for 1–20 employee trades businesses (HVAC, plumbing, electrical, roofing). It connects to QuickBooks Online via OAuth, imports open invoices, and runs escalating SMS + email reminder sequences with Stripe-powered one-click pay links — replacing the owner's weekly manual phone-chasing ritual with a "set it and forget it" system.

**Problem:** 52% of HVAC invoices are paid late; small trades contractors lose an average of $32,000/year to AR gaps; 39% report a single late payment threatened payroll. Field service management platforms (Jobber, HouseCall Pro) send invoices but have no collections system. Dedicated AR tools (Chaser, AR Workflow) charge $259–$495/month — 4–10× above what a 3-truck shop can justify. The factoring industry (charging 3–5% of invoice volume) processes $150B/year because this pain is severe and no affordable automated solution exists.

**Solution:** ChaseWorks delivers SMS + email escalation sequences, early-pay discount automation, one-click Stripe pay links, and a trades-specific AR aging dashboard — connected natively to QuickBooks Online — at $49–$79/month. Users are operational within 15 minutes of connecting a QBO account; most experience their first automated collection within 7 days.

**Target Users:** Solo HVAC/plumbing/electrical/roofing owners (1–5 employees); office managers/bookkeepers at 5–20 person trades shops; growing contractors replacing factoring fees.

**Score:** 93/105 (Tier 1 — Strong Opportunity)
**Tagline:** "Stop chasing. Start collecting."

### What Makes This Special

1. **Collections-first architecture:** Every UI decision flows from "how does a trades owner get paid faster" — not bolted onto an invoicing tool.
2. **Dual-channel SMS + email at sub-$100/mo:** No competing affordable tool offers true SMS + email sequences. SMS achieves 95% open rates vs. 30% for email; B2B SMS payment reminders achieve 45% open-within-5-minutes. This is the single largest feature gap in the affordable segment.
3. **Tone escalation built in:** Sequences automatically shift from friendly → firm → urgent, removing the emotional burden from owners while maintaining client relationships.
4. **Early-pay discount end-to-end automation:** Offer calculation, communication, one-click acceptance, invoice adjustment, and QBO sync require zero manual work from the owner. No competing affordable tool handles the full workflow.
5. **Factoring alternative ROI narrative:** "Pay $49/month instead of 3–5% factoring fees" is verifiable in 30 seconds. A shop factoring $500K/year at 3% saves $14,400/year by switching — a 24× ROI on the monthly subscription.
6. **Trades-specific positioning:** HVAC/plumbing/electrical templates, industry-aware aging dashboards, and community-led distribution (Reddit, Facebook groups) create a moat that generic AR tools cannot replicate.

## Project Classification

- **Project Type:** SaaS B2B — web application with multi-tenant architecture
- **Domain:** Fintech-adjacent (payment processing + financial data management)
- **Complexity:** Medium — payment processing via Stripe Connect, QBO OAuth integration, SMS delivery via Twilio; no direct financial institution connectivity
- **Project Context:** Greenfield — new product, no existing codebase

---

## Success Criteria

### User Success

A ChaseWorks user succeeds when overdue invoices are collected automatically, without the owner having to personally follow up. The primary measurable outcome is **DSO (Days Sales Outstanding) reduction** — the number of days between invoice issue and cash receipt.

| Outcome | Baseline (Target User) | ChaseWorks Goal | Measurement Method |
|---------|----------------------|-----------------|-------------------|
| Days Sales Outstanding | 27–54 days | Reduce ≥25% within 60 days of activation | QBO payment date vs. invoice date, calculated in dashboard |
| Outstanding AR 60+ days | ~$17,700 average | Reduce 60+ day bucket ≥50% within 90 days | AR aging dashboard bucket totals |
| Hours/week chasing payments | ~14 hours | Reduce to <4 hours (auto-handles ≥70% of follow-up) | User survey at 30/60/90 days |
| Invoice write-off rate | ~6% | Reduce to <3% | QBO write-off data vs. total invoiced |
| Early-pay discount adoption | 0% (no system) | ≥15% of invoices offered/accepted within 90 days | App event tracking |

**User activation signal (time-to-value):** Users who connect QBO AND have ≥1 invoice collected within their first 14 days have <5% 90-day churn. This is the north star for onboarding design.

**Aha moment:** User logs in on Day 3–7 and sees a previously-silent overdue invoice marked paid — triggered by a ChaseWorks SMS without the owner lifting a finger.

### Business Success

| Metric | 90-Day Target | 12-Month Target |
|--------|--------------|-----------------|
| Paying subscribers (MRR) | ≥150 | ≥300 |
| MRR | ≥$7,500 | ≥$17,700 ($59/mo avg) |
| AppSumo LTD buyers | 500–1,500 at $79–$149 avg | Closed after MRR transition |
| Monthly churn | <8% | <4% |
| NPS | ≥50 from first 50 paying users | ≥60 |
| G2/Capterra reviews | ≥25 before AppSumo launch | ≥75 at ≥4.6 average |
| Trial-to-paid conversion | ≥20% | ≥25% |
| CAC payback period | ≤3 months | ≤3 months |
| Net Revenue Retention | — | ≥105% (Solo→Pro upgrades) |

**Strategic milestones:**
- Jobber Marketplace integration live by Month 6
- QBO ProAdvisor referral channel generating ≥20% new signups by Month 9
- 3 published case studies showing ≥30% DSO reduction by Month 3

### Technical Success

- QBO OAuth connection completes in <30 seconds; initial invoice sync completes in <60 seconds for accounts with ≤500 open invoices
- Sequence delivery rate: ≥99% of scheduled SMS messages delivered within 5 minutes of trigger time
- Payment link uptime: ≥99.9% (Stripe-hosted, ChaseWorks-dependent on redirect only)
- Zero data loss on payment events: every Stripe webhook processed exactly once with idempotency
- API error rate for QBO sync: <0.5% over rolling 7-day window

### Measurable Outcomes

**Activation KPIs:**
- Time-to-first-sequence-running: <15 minutes from QBO connection (p50)
- Day-7 retention: ≥65% of trial users still active
- Onboarding completion (QBO connected + 1 sequence live): ≥70% of signups

**Engagement KPIs:**
- Weekly AR dashboard visits per active user: ≥3/week
- Sequence automation rate: ≥80% of overdue invoices handled by automated sequences

**Collection Effectiveness KPIs:**
- % of users with ≥1 automated collection in first 7 days: ≥60%
- Average DSO reduction across active users at 60 days: ≥25%
- 90+ day AR bucket reduction at 90 days: ≥40% across active cohort

---

## Product Scope

### MVP — Minimum Viable Product (Phase 1)

The MVP enables a trades business owner to go from zero to running automated collection sequences on existing overdue invoices in <15 minutes. Every scope decision is evaluated against: "Does this enable the core 15-minute time-to-value?"

**Core MVP Features:**

1. **QuickBooks Online Integration** — OAuth connection; read invoices, customers, payment status; real-time webhook on payment receipt; initial sync of all open invoices with days-outstanding calculation; bi-directional sync (payment in QBO stops active sequence)
2. **Automated SMS + Email Reminder Sequences** — Configurable multi-step sequences (default: 3-day friendly, 7-day follow-up, 14-day firm, 30-day urgent); customizable message templates per step; SMS via Twilio, email via SendGrid; per-invoice sequence pause/resume/cancel; delivery status tracking
3. **One-Click Stripe Pay Links** — Stripe-hosted payment page per invoice; no client login required; supports full and partial payment; mobile-optimized; payment confirmation triggers QBO sync and sequence cancellation; Stripe Connect routes funds directly to contractor bank account
4. **AR Aging Dashboard** — 0–30 / 31–60 / 61–90 / 90+ day buckets; per-customer payment history view; "chronic late payer" flag (triggered after 2 invoices go 30+ days overdue); summary cards (total outstanding, total 60+, average DSO); sortable/filterable invoice list
5. **Early-Pay Discount Module** — Configurable discount offer (e.g., 2% if paid within 7 days of invoice date); auto-calculates discount amount; includes offer in first reminder message; one-click acceptance reduces invoice total; QBO updated; dashboard tracks acceptance rate
6. **Onboarding Flow** — Step-by-step QBO OAuth connection; import existing overdue invoices with one-click "start sequences for all overdue" action; industry template selection (HVAC / Plumbing / Electrical / Roofing / Other); Stripe Connect setup wizard; email/SMS preview before first send

**MVP Explicitly Excludes:**
- Jobber / HouseCall Pro integration (Phase 2)
- Multi-user / team access (Phase 2)
- Lien filing assistance (Phase 3)
- Factoring partner integration (Phase 2)
- Customer creditworthiness scoring (Phase 3)
- Text-to-pay from job site (Phase 2)
- Voice AI calls (Phase 3)
- QuickBooks Desktop support
- Xero integration
- Custom branding / white-label (Phase 2)
- Full reporting/data export (basic CSV at launch; full reporting Phase 2)
- Mobile native app (browser-based responsive web only)

### Growth Features — Phase 2 (Months 2–4)

- Jobber native integration (webhook: job completed → invoice created → sequence starts)
- HouseCall Pro integration
- Team plan: 5 users, shared AR dashboard, role-based access
- Text-to-pay from job site: tech sends pay link via SMS as job wraps
- Custom branding for bookkeeper/accountant reseller channel
- Bookkeeper portal: multi-client AR dashboard under one login
- Full CSV/PDF reporting and data export

### Vision — Phase 3 (Months 5–12+)

- Factoring integration: one-click submit to partner for 60+ day invoices (referral fee model)
- Customer payment risk scoring: flag high-risk customers at job creation
- Mechanic's lien filing workflow: guided state-specific preparation
- Voice AI follow-up calls for 45+ day invoices
- QuickBooks Desktop connector
- White-label offering for FSM platforms
- General contractor / subcontractor market expansion (net-30/60/90 commercial terms)

---

## User Journeys

### Journey 1: Mike — Solo HVAC Owner, First-Time Automated Collection

**Persona:** Mike, 2-tech HVAC shop, suburban Ohio. $650K annual revenue, 30–50 jobs/month. Uses QBO + Jobber. Keeps overdue invoices in his head; calls clients personally on Friday afternoons. Currently holds $22K in outstanding receivables.

**Opening Scene:** Mike's bookkeeper sends him a QBO aging report on a Thursday. $22,400 outstanding — $8,200 is 45+ days. He recognizes three customer names he's been meaning to call "this week" for the past month. He Googles "invoice collection software HVAC" and lands on ChaseWorks.

**Rising Action:**
1. Mike reads the homepage: "Connect QuickBooks in 5 minutes." He sees a screenshot of an AR dashboard that looks like his actual aging report.
2. He starts a 14-day free trial, clicks "Connect QuickBooks," and completes the OAuth flow in 90 seconds.
3. The import screen populates: "You have 14 open invoices totaling $22,400. 6 are overdue 30+ days."
4. He clicks "Start sequences for all overdue invoices." Selects the HVAC industry template. Reviews the first message ("Hi [Customer], this is a quick reminder that invoice #1047 for $1,200 is 3 days past due…") — it sounds like something he'd write himself.
5. He sets up Stripe Connect in 3 minutes (connects his existing business checking account).

**Climax:** Day 6 of the trial. Mike gets a push notification: "Invoice #1047 — $1,200 paid via ChaseWorks pay link." He logs in to confirm. The invoice is marked paid in QBO automatically. He checks the sequence log: ChaseWorks sent an SMS on Day 3 with a pay link. The client clicked it and paid in 2 minutes. Mike didn't do anything after the initial setup.

**Resolution:** Mike's $8,200 in 45+ day AR drops to $3,100 by end of trial. He converts to the $49/mo Solo plan. He posts in the HVAC Business Owners Facebook group: "Anyone else using ChaseWorks? Cleared $5K in overdue AR without making a single call."

**Journey Reveals Requirements:** QBO OAuth + invoice import, sequence auto-start for overdue invoices, SMS delivery, Stripe pay link, QBO payment sync, mobile-optimized pay page, push notifications, sequence activity log.

---

### Journey 2: Sarah — Office Manager, Systematic AR Workflow

**Persona:** Sarah manages billing for a 6-tech plumbing shop, Pacific Northwest. ~$1.6M revenue. Uses QBO + Jobber daily. AR follow-up is 20% of her week — manual email reminders from QBO when she remembers. Owner asks for AR status monthly; she pulls QBO reports but can't identify chronic late payers without digging.

**Opening Scene:** The owner asks Sarah why $34,000 of receivables are sitting over 60 days. She opens QBO aging report — three customers account for $28K, all repeat late payers. She's emailed all three in the past month. No responses.

**Rising Action:**
1. Sarah starts ChaseWorks trial. During onboarding, she selects "5+ users" and books a 15-minute setup call (Phase 2 for multi-user; MVP: single-user, she proceeds as sole operator).
2. She reviews the sequence templates — the "Firm" (14-day) and "Urgent" (30-day) messages feel professional, not aggressive. She edits the company name and phone number into the templates.
3. She runs ChaseWorks on the three chronic-late-payer accounts. All three receive firm notices with pay links. She also activates sequences for the remaining $6K in 30–60 day invoices.
4. She sets up an early-pay discount: 1.5% off if paid within 5 days (she checks with the owner first).

**Climax:** Week 2. One of the three chronic late payers — a property management company — replies to the email: "I didn't realize this had been outstanding. We'll process by Friday." They pay $11,400 via the Stripe pay link four days later. The other two have requested payment plans; Sarah approves a 3-installment schedule in ChaseWorks (Phase 2 feature — MVP: she notes this via manual follow-up).

**Resolution:** At the 30-day mark, Sarah runs the AR aging report in ChaseWorks. The 60+ day bucket is down from $34,000 to $9,800. She shows the owner, who approves the $79/mo Pro plan. Sarah's AR follow-up time drops from ~3 hours/week to ~45 minutes (reviewing dashboard, approving escalations).

**Journey Reveals Requirements:** Per-customer sequence management, message template editing, early-pay discount setup, AR aging dashboard with bucket filtering, email reply handling (out-of-band; the system logs delivery, not replies — replies go to company email), invoice-level sequence audit log, sequence escalation controls.

---

### Journey 3: Tom — Growing Electrical Contractor, Factoring Replacement

**Persona:** Tom, 12-tech electrical shop, $3.2M revenue. Commercial/residential mix. Net-30 and net-60 terms on commercial accounts. Currently on HouseCall Pro + QBO. Has paid $4,200 in factoring fees over the last 6 months on slow commercial invoices. Personally called a GC about a $14,000 invoice outstanding for 75 days last week.

**Opening Scene:** Tom's accountant sends a mid-year P&L. Despite $1.6M revenue in H1, cash on hand is tight. Factoring fees are $4,200. The accountant asks: "Have you looked at AR automation? You're essentially paying a 3% fee for cash you're already owed." Tom Googles and finds ChaseWorks.

**Rising Action:**
1. Tom connects QBO. 23 open invoices, $87,000 outstanding. 8 invoices totaling $34,000 are 60+ days overdue.
2. He sets up sequences for all overdue invoices. For the $14K GC invoice at 75 days, he uses the "Urgent" template immediately (skipping earlier steps for invoices already overdue).
3. He sets up early-pay discounts for new invoices going forward: 2% if paid within 10 days of issue.
4. Tom calculates: At $79/mo, ChaseWorks costs $948/year. His factoring fees were $8,400/year annualized. Even if ChaseWorks only eliminates half his factoring need, he saves $3,250/year.

**Climax:** Day 10. The $14K GC invoice is paid via ChaseWorks pay link (the GC received an urgent reminder with a one-click pay option, easier than processing via their AP system). Two more commercial invoices totaling $9,200 are paid by Day 14. Tom's $34K in 60+ day AR drops to $12,600.

**Resolution:** Month 2. Tom's DSO drops from 52 days to 36 days (31% reduction). He pays zero factoring fees in Month 2. He upgrades to the Growth plan ($129/mo) when the Jobber integration launches — automating sequence starts the moment HCP marks a job complete. He posts about the factoring savings in the Electricians Business Talk Facebook group, generating 3 ChaseWorks signups in a week.

**Journey Reveals Requirements:** Manual sequence step selection (start at "Urgent" for existing overdue invoices), per-invoice sequence step override, early-pay discount on new invoices, ROI calculator (optional dashboard widget showing factoring fee equivalent saved), Jobber integration trigger (Phase 2), upgrade path from Solo→Growth.

---

### Journey 4: Lisa — Bookkeeper, Multi-Client AR Management

**Persona:** Lisa is a QuickBooks ProAdvisor managing 18 trades business clients (8 HVAC, 4 plumbing, 3 electrical, 3 roofing). She spends 2 hours/week across all clients manually checking AR aging and nudging each client to follow up with overdue invoices. She'd love a tool she could recommend to clients — and earn something for the referral.

**Opening Scene:** Lisa's HVAC client Mike tells her about ChaseWorks. She logs into his account to see it working. She immediately recognizes the value for her other clients — especially her 3 roofing clients who always have 60+ day AR problems in January after the busy fall season.

**Rising Action:**
1. Lisa contacts ChaseWorks about a ProAdvisor/referral program. She learns that Phase 2 includes a bookkeeper portal with multi-client view and a $50/referral commission (or free license after 5 referrals).
2. She recommends ChaseWorks to her 5 most AR-challenged clients. 4 sign up for the 14-day trial. She helps each one through the QBO connection during their monthly QBO session.
3. For her plumbing client, she sets up the sequences herself during the monthly bookkeeping session — the client only needs to review the AR dashboard on his own.

**Resolution:** 3 of 4 clients convert to paid plans. Lisa earns $150 in referral credits. Her AR-chasing conversation with clients drops from 20 minutes/session to 5 minutes ("anything unusual in the dashboard this month?"). She's now a ChaseWorks ProAdvisor referral partner.

**Journey Reveals Requirements:** ProAdvisor referral program (Phase 2), bookkeeper portal multi-client view (Phase 2), delegated account setup (MVP: bookkeeper can operate under client's login), clean QBO data for month-end reconciliation, shareable dashboard report (for monthly client reviews).

---

### Journey Requirements Summary

| Capability Area | Revealed By Journey |
|----------------|-------------------|
| QBO OAuth + initial invoice import | Mike J1, Sarah J2, Tom J3 |
| Sequence auto-start for overdue invoices | Mike J1 |
| Sequence step selection / manual override | Tom J3 |
| SMS delivery (Twilio) | Mike J1, Tom J3 |
| Email delivery (SendGrid) | Sarah J2, Tom J3 |
| Stripe-hosted pay link per invoice | Mike J1, Tom J3 |
| Payment confirmation → QBO sync + sequence stop | Mike J1, Tom J3 |
| AR aging dashboard (bucket view) | Sarah J2, Tom J3 |
| Per-customer payment history + chronic late flag | Sarah J2 |
| Early-pay discount configuration + automation | Sarah J2, Tom J3 |
| Message template editing | Sarah J2 |
| Sequence audit log (sent/delivered/clicked) | Mike J1, Sarah J2 |
| Escalation controls (pause/resume/cancel) | Sarah J2 |
| ProAdvisor referral program | Lisa J4 (Phase 2) |
| Multi-client bookkeeper portal | Lisa J4 (Phase 2) |
| Upgrade path Solo→Pro→Growth | Tom J3 |

---

## Domain-Specific Requirements

ChaseWorks operates at the intersection of financial data management and B2B payment processing. While Stripe handles PCI-DSS compliance for card data, ChaseWorks must address the following domain requirements:

### Payment Processing Compliance

- **Stripe Connect:** Use Stripe Connect (Express or Standard) for all payment collection. ChaseWorks never stores card data; all PCI scope is delegated to Stripe. Contractor bank account onboarding must comply with Stripe's KYC requirements (business verification, TIN matching).
- **B2B SMS Consent (TCPA):** Commercial SMS reminders to business clients require documented consent. ChaseWorks must capture consent at sequence start (invoice owner confirms they have permission to contact the client via SMS) and store consent records with timestamp and method. SMS opt-out ("STOP") must be honored immediately and permanently per 10DLC carrier requirements.
- **10DLC Registration:** Twilio SMS must be sent from a registered 10DLC campaign. ChaseWorks registers a single A2P (Application-to-Person) campaign for collections messaging. All phone numbers must be registered under the campaign before production SMS delivery.
- **Financial Data Retention:** Invoice amounts, customer PII (name, email, phone), and payment records must be retained for 7 years per standard business records requirements. Soft-delete only; hard-delete requires explicit account closure + retention period expiry.

### Data Security

- All data at rest encrypted using AES-256 (database encryption, file storage).
- All data in transit encrypted via TLS 1.2+ (API endpoints, webhooks, email/SMS provider communication).
- QBO OAuth tokens stored encrypted; refresh tokens rotated per QBO's recommended refresh cycle.
- Stripe webhook signatures verified using Stripe-Signature header on every webhook event.
- PII access logged: any read of customer name, email, or phone generates an audit log entry.

### Integration Security

- **QBO OAuth:** Use OAuth 2.0 Authorization Code flow. Store access + refresh tokens per contractor account. Handle token expiry gracefully (auto-refresh before expiry; notify user if refresh fails and re-auth is needed).
- **Webhook idempotency:** All Stripe and QBO webhook handlers must be idempotent. Use event ID-based deduplication with 72-hour dedup window to handle duplicate delivery.
- **QBO API rate limits:** QuickBooks Online enforces 500 API calls per minute per realm. Implement exponential backoff with jitter; queue-based sync for bulk imports; never retry more than 3× on 429 responses before surfacing error to user.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

1. **Dual-channel SMS + email sequences at sub-$100/mo for trades SMBs:** No competing tool in the $0–$100/mo segment offers true combined SMS + email sequences for AR collections. InvoiceSherpa ($49+) is email-only. Paidnice ($69+) has no native SMS. Chaser ($259+) has SMS but at an unaffordable price for a 3-truck shop. ChaseWorks is the first to combine both channels at an accessible price point for this market.

2. **Early-pay discount end-to-end automation:** Existing tools require manual discount negotiation, manual invoice adjustment, and manual communication. ChaseWorks automates the entire workflow: configuration once → auto-offer in every first reminder → one-click acceptance → automatic invoice reduction → QBO sync. No competing affordable tool handles the full pipeline.

3. **Collections-first product design for trades SMBs:** Generic AR tools are built for accounting teams managing many client relationships. ChaseWorks is built for a trades owner with 30–50 jobs/month who wants zero cognitive overhead. Every design decision (industry templates, "start sequences for all overdue" one-click, AR aging dashboard with contractor-relevant terminology) is trades-specific — a moat generic tools cannot replicate without a full product rewrite.

### Market Context & Competitive Landscape

- **Factoring industry proxy:** The existence of a $150B/year factoring industry (3–5% fees) in construction/trades is direct evidence that this pain is severe and that contractors will pay substantial amounts to solve it. ChaseWorks undercuts factoring by 90%+ for typical volumes.
- **Indie Hacker validation (2026-12-27):** An Indie Hackers post explicitly named payment-reminder SaaS for trades at $14K/MRR as one of the "top 5 disruption opportunities in SMB SaaS" — third-party validation of revenue potential.
- **Community signal convergence:** The same pain point ("chasing money already earned") appears as a top-3 topic across 4 subreddits and 2 B2B platforms over 12 months of monitoring.

### Validation Approach

- **Beta validation (Month 1–2):** 50–100 beta users from HVAC/plumbing Facebook groups, free 90-day access in exchange for usage data and G2 reviews. Validate that ≥60% experience an automated collection within 14 days (primary product hypothesis).
- **Fallback if SMS adoption is low:** If <30% of users activate SMS sequences, pivot messaging to email-first with SMS as optional add-on. Pricing unaffected; feature still included.
- **Fallback if early-pay discounts don't drive adoption:** If <10% of users configure early-pay discounts, simplify configuration to a single-click enable (preset 2% discount terms), reducing friction.

### Risk Mitigation

- **Jobber adds collections (primary competitive risk):** Jobber has the invoice data and customer base. Mitigation: aggressive launch timeline (target first paying users within 60 days); community-led brand loyalty before Jobber reacts; focus on features Jobber won't build quickly (SMS, early-pay discounts, factoring alternative narrative).
- **Relationship concerns (owners prefer to call clients):** Some owners may resist automation for key accounts. Mitigation: "VIP exclusion" feature (mark specific customers as "do not automate" — owner handles manually); tone escalation templates that feel personal, not robotic.
- **10DLC registration delays:** Twilio 10DLC registration can take 2–4 weeks. Mitigation: begin registration on Day 1 of development; launch email-only sequences first; SMS enabled on a per-user basis as 10DLC registration is confirmed.

---

## SaaS B2B Specific Requirements

### Multi-Tenancy Architecture

- Strict data isolation: each contractor account (tenant) has complete data isolation. Cross-tenant data access is architecturally impossible (row-level security or separate schema per tenant).
- Tenant provisioning: account creation → QBO OAuth → Stripe Connect setup is a single atomic flow. Incomplete onboarding is recoverable (user can resume at the last completed step).
- Account deletion: soft-delete with 30-day grace period. Hard-delete removes all PII but retains anonymized usage data for product analytics.

### Integration Architecture

| Integration | Purpose | Auth Method | Critical Path |
|-------------|---------|------------|---------------|
| QuickBooks Online API | Invoice/payment sync | OAuth 2.0 | Yes — core value |
| Stripe Connect | Payment collection | Stripe Connect OAuth | Yes — core value |
| Twilio (SMS) | Reminder delivery | API Key | Yes — core value |
| SendGrid (Email) | Reminder delivery | API Key | Yes — core value |
| Jobber (Phase 2) | Job completion trigger | OAuth 2.0 | No — Phase 2 |
| HouseCall Pro (Phase 2) | Job completion trigger | OAuth 2.0 | No — Phase 2 |

### Permission Model (MVP)

MVP targets single-user accounts. All actions are available to the account owner. Phase 2 introduces role-based access:
- **Owner:** Full access — configure sequences, approve escalations, manage billing
- **Bookkeeper/Admin:** Sequence management, dashboard view, sequence pause/resume — no billing access
- **Read-only:** Dashboard view only

### Subscription & Billing

| Plan | Monthly Price | AppSumo LTD | Limits |
|------|-------------|-------------|--------|
| Solo | $49/mo | $79 | 1 user, ≤100 active invoices, QBO only |
| Pro | $79/mo | $149 | 5 users, unlimited invoices, QBO + Jobber (Phase 2), early-pay |
| Growth | $129/mo | $249 | Unlimited users, all integrations, bookkeeper portal (Phase 2) |

- Billing via Stripe Billing (subscriptions + usage metering for SMS at scale)
- 14-day free trial, no credit card required
- LTD buyers receive lifetime access to their purchased tier with no future price increases

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue MVP — the product must collect money for users in its first week of use. Not a "build and learn" experiment but a proven-pain solution with a clear monetization path.

**MVP Boundaries:** A user who can complete "connect QBO → see overdue invoices → start sequence → receive first payment via pay link" has experienced the full value proposition. Everything else is optimization.

**Resource Requirements:** 1 full-stack developer (or 2-person team: backend + frontend); 6-week build timeline. Tech stack informed by integration requirements: Node.js/Python backend, React frontend, PostgreSQL, Redis (job queue), hosted on AWS/Railway.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Mike's journey: solo owner, QBO only, automated sequences, Stripe pay links
- Sarah's partial journey: single-user, QBO, manual sequence management
- Tom's partial journey: manual sequence step selection for already-overdue invoices

**Must-Have Capabilities:**
1. QuickBooks Online OAuth + invoice import + payment webhook
2. Sequence engine: configurable multi-step SMS + email sequences with tone escalation
3. Stripe Connect integration + hosted pay link generation per invoice
4. AR aging dashboard (0–30/31–60/61–90/90+ buckets)
5. Early-pay discount configuration and automation
6. Onboarding flow (QBO connect → invoice import → sequence start → Stripe setup)
7. Sequence audit log (sent/delivered/clicked per message)
8. Per-invoice sequence controls (pause/resume/cancel)
9. Chronic late payer flagging (≥2 invoices 30+ days overdue)

### Post-MVP Features

**Phase 2 (Months 2–4):**
- Jobber + HouseCall Pro integrations
- Multi-user team plan with RBAC
- Text-to-pay from job site
- Bookkeeper portal (multi-client view)
- ProAdvisor referral program ($50/referral)
- Full CSV/PDF reporting

**Phase 3 (Months 5–12):**
- Factoring partner referral integration
- Customer payment risk scoring
- Lien filing workflow
- Voice AI follow-up calls
- QuickBooks Desktop connector

### Risk Mitigation Strategy

**Technical Risks:**
- **QBO API complexity:** Mitigate with thorough sandbox testing + QBO Developer Support engagement before launch
- **Twilio 10DLC registration delays:** Begin registration Week 1; launch with email-only sequences; SMS enabled progressively as registration clears
- **Stripe Connect KYC delays for contractors:** Provide in-app status tracker; allow pay link generation while Stripe Connect is pending (funds held, released on KYC completion)

**Market Risks:**
- **Low trial-to-paid conversion:** If <15% by Day 30, run user interviews to identify friction before investing further; primary hypothesis: conversion blocks at Stripe Connect setup (simplify) or sequence result visibility (improve dashboard)
- **Jobber competitive response:** Community-first moat; prioritize G2 reviews and Facebook group presence before Jobber can react

**Resource Risks:**
- **Solo developer scenario:** If single developer, MVP scope reduces to: QBO integration + email-only sequences + Stripe pay links (SMS as add-on in Week 7–8)
- **Runway constraint:** AppSumo LTD revenue funds Phase 2 development; target launch before MRR growth is needed to sustain team

---

## Functional Requirements

### QuickBooks Integration & Data Sync

- FR1: Contractor can connect their QuickBooks Online account via OAuth 2.0 in a guided 3-step flow
- FR2: System imports all open invoices from connected QBO account within 60 seconds of connection
- FR3: System calculates and displays days-outstanding for each imported invoice
- FR4: System receives real-time webhook notifications when invoices are paid or voided in QBO
- FR5: System updates invoice status and stops active collection sequences within 60 seconds of QBO payment webhook receipt
- FR6: Contractor can manually trigger a QBO sync to refresh invoice status at any time
- FR7: System surfaces QBO sync errors with actionable guidance for reconnection

### Collection Sequence Automation

- FR8: Contractor can create multi-step collection sequences with configurable delay intervals between steps (minimum 1 day, maximum 90 days per step)
- FR9: System provides pre-built industry-specific sequence templates for HVAC, Plumbing, Electrical, Roofing, and General
- FR10: Contractor can customize message content for each sequence step (SMS text, email subject, email body)
- FR11: Contractor can apply a sequence to individual invoices or to all overdue invoices in bulk
- FR12: Contractor can override the starting step for invoices already overdue (e.g., start at Step 3 "Firm" for invoices 30+ days overdue)
- FR13: Contractor can pause, resume, or cancel a sequence on any individual invoice at any time
- FR14: System automatically stops a sequence when an invoice is paid, partially paid to full amount, or voided
- FR15: Contractor can view the full sequence history for each invoice (step sent, timestamp, delivery status, action taken)

### SMS & Email Communication

- FR16: System delivers SMS reminder messages to customer phone numbers on file in QBO via Twilio
- FR17: System delivers email reminder messages to customer email addresses on file in QBO via SendGrid
- FR18: Each SMS and email message includes a unique, invoice-specific one-click pay link
- FR19: System tracks delivery status for each message: sent, delivered (SMS), bounced (email), opened (email), link clicked
- FR20: Contractor can preview the exact SMS text and email content before activating a sequence
- FR21: System honors SMS opt-out ("STOP") replies immediately and permanently; contractor is notified of opt-outs
- FR22: Contractor can configure a custom sender name for email messages (default: business name from QBO)

### Payment Collection

- FR23: System generates a unique Stripe-hosted payment page for each invoice containing job summary, amount due, and payment options
- FR24: Client can pay any invoice amount (full or partial) via credit card, debit card, or ACH bank transfer on the payment page without creating an account
- FR25: Payment page is mobile-optimized and loads in <3 seconds on a 4G connection
- FR26: Contractor receives payment confirmation within 60 seconds of client payment completion
- FR27: System records partial payment against the invoice and continues the collection sequence for the remaining balance
- FR28: Contractor can view all payments received through ChaseWorks with associated invoice and sequence context

### AR Intelligence & Dashboard

- FR29: Dashboard displays all open invoices grouped into aging buckets: 0–30 / 31–60 / 61–90 / 90+ days overdue
- FR30: Dashboard shows summary cards: total outstanding balance, total 60+ day balance, calculated average DSO
- FR31: Contractor can sort and filter the invoice list by customer, amount, days overdue, and sequence status
- FR32: System flags customers as "chronic late payers" when ≥2 invoices from the same customer reach 30+ days overdue
- FR33: Contractor can view full payment history for any customer, including average days-to-pay and historical DSO trend
- FR34: System displays sequence status for each invoice: not started / active (which step) / completed (paid) / paused / cancelled

### Early-Pay Discount Management

- FR35: Contractor can configure an early-pay discount offer: percentage discount and payment-within window (e.g., 2% if paid within 7 days of invoice date)
- FR36: System automatically includes the early-pay discount offer and calculated discount amount in the first sequence message for eligible invoices
- FR37: Client can accept the early-pay discount via the payment page; system applies the discount and processes the reduced amount
- FR38: System updates the QBO invoice amount to reflect the accepted discount after payment
- FR39: Dashboard displays early-pay discount acceptance rate and total discount amount granted

### Onboarding & Account Management

- FR40: New contractor can complete the full onboarding flow (account creation → QBO connect → invoice import → Stripe Connect setup) in <15 minutes
- FR41: Onboarding wizard displays real invoice data from QBO during setup (not sample data) so the contractor sees immediate value
- FR42: Contractor can select their trade type during onboarding to load appropriate sequence templates
- FR43: System presents a one-click action to start sequences on all currently overdue invoices at the end of onboarding
- FR44: Contractor can manage subscription plan (view, upgrade, downgrade, cancel) from account settings
- FR45: Contractor can view and download a summary of all ChaseWorks activity for any date range

---

## Non-Functional Requirements

### Performance

- The system shall display the AR aging dashboard with current invoice data in <2 seconds for accounts with ≤500 open invoices, as measured by browser navigation timing in production
- The QBO initial sync shall complete and display imported invoices in <60 seconds for accounts with ≤500 open invoices
- The Stripe-hosted payment page shall load in <3 seconds on a 4G mobile connection (as measured by Lighthouse performance score ≥80 for the payment page)
- Sequence step processing (SMS/email dispatch) shall execute within 5 minutes of the scheduled trigger time for 99th percentile under normal load
- API endpoints used by the web app shall respond in <500ms at the 95th percentile under normal load (measured via APM)

### Security & Compliance

- All customer PII (name, email, phone, invoice amounts) shall be encrypted at rest using AES-256
- All API communication shall be encrypted via TLS 1.2 or higher; TLS 1.0/1.1 connections shall be rejected
- QBO OAuth access tokens and refresh tokens shall be stored encrypted; tokens shall never appear in logs or error messages
- Stripe webhook payloads shall be verified using the `Stripe-Signature` header on 100% of incoming webhook events; unverified events shall be rejected with HTTP 400
- SMS consent records (timestamp, method, customer identifier) shall be stored and retained for the duration of the contractor's account plus 7 years
- SMS opt-out ("STOP") commands shall be processed within 60 seconds of receipt and respected permanently for that contractor–customer phone pair
- Failed login attempts shall trigger account lockout after 10 consecutive failures within 60 minutes; lockout duration is 30 minutes
- All contractor-facing API endpoints shall require a valid session token; unauthenticated requests shall return HTTP 401

### Scalability

- The system shall support 1,000 concurrent active contractor accounts at launch with <10% performance degradation from baseline
- The sequence processing engine shall scale horizontally to handle 50,000 scheduled message events per hour without queue lag exceeding 10 minutes
- QBO sync jobs shall be queued and processed via a persistent job queue (e.g., Bull/BullMQ) that survives application restarts without data loss
- The database shall support addition of 10,000 new invoices per day without schema changes or manual intervention

### Reliability

- The sequence dispatch pipeline shall achieve ≥99.5% delivery attempt success rate (message handed to Twilio/SendGrid successfully), as measured over rolling 7-day windows
- The system shall implement idempotent webhook handlers for both Stripe and QBO events, using event ID deduplication with a 72-hour window to prevent duplicate processing
- Application errors shall be captured by an error monitoring service (e.g., Sentry) with alerting for error rate spikes >0.5% within 5 minutes
- Database backups shall run daily with point-in-time recovery capability for the preceding 30 days

### Integration Reliability

- QBO API calls shall implement exponential backoff with jitter for 429 (rate limit) and 5xx responses; maximum 3 retries before marking sync as failed and notifying the contractor
- Twilio delivery failures (e.g., invalid number, carrier rejection) shall be surfaced in the sequence audit log within 30 minutes of the failure event
- SendGrid bounce and spam report events shall update the invoice contact record within 60 minutes of the event and suppress future emails to that address
- Stripe Connect onboarding interruptions (contractor leaves the Stripe flow mid-way) shall allow resumption from the last completed step without data loss

---

*PRD prepared: 2026-12-27 | Based on: Shortlisted idea (93/105, Tier 1) + Market Research + Product Brief | Ready for: Architecture*
