---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/quickbooks-replacement-small-business.md
workflowType: prd
research_type: prd
research_topic: small-business-accounting
user_name: Root
date: 2026-12-01
---

# Product Requirements Document — TrueBooks

**Author:** Root  
**Date:** 2026-12-01

---

## Executive Summary

TrueBooks is a cloud double-entry accounting platform for US small businesses (1–10 employees, up to $5M annual revenue) that have been priced out, feature-bloated, or algorithmically abused by QuickBooks Online. Where QBO has become a $85–$140/month subscription that escalates 10–15% annually and auto-categorizes transactions with AI that makes confident mistakes, TrueBooks delivers the accounting fundamentals — chart of accounts, bank sync, rule-based categorization, reconciliation, AR/AP tracking, and CPA-ready reports — at $39/month fixed, forever.

**The core market signal:** r/QuickBooks has 500K+ members producing a sustained drumbeat of migration requests since 2024. The May 2026 QBO price hike — the largest single increase in QBO's history — crystallized what had been building for years: Intuit is optimizing for revenue extraction from a captive customer base. TrueBooks captures the defector stream with a QBO data import wizard that removes switching friction, a bookkeeper-tier account that wins the professional channel, and a price guarantee written into the subscription terms.

**Go-to-market:** AppSumo LTD launch at $99/$149 (target: 500 purchases, 4.2+ rating within 60 days) → bookkeeper channel activation (25 bookkeepers by month 6) → subscription conversion at $19–$39/month → $20K MRR by month 12 → acquisition candidate for Gusto, Rippling, or Mercury by year 3–4.

### What Makes This Special

**No AI, by contract.** Every competitor is racing to add AI categorization features. TrueBooks wins the counter-position: rule-based categorization only. Business owners define the rules; TrueBooks applies them consistently every time. No probabilistic guessing, no confident mistakes to clean up, no AI features that cannot be disabled. This is not a temporary gap — it is a structural commitment.

**Price guarantee as enforceable terms.** "Same price forever" is a legal commitment in the subscription agreement, not a tagline. Existing customers are contractually grandfathered when prices change. QBO's core pain is broken price trust; TrueBooks directly attacks that wound with a promise incumbents cannot copy without destroying their revenue model.

**QBO migration as a first-class feature.** The single biggest barrier to switching accounting software is data portability. The TrueBooks QBO → CSV import wizard — tested against 50+ real QBO export files in beta — removes that barrier. "Take your books with you in 10 minutes" is the switching hook that converts browsers into trials.

**Bookkeeper-native from launch.** Free bookkeeper tier (read + adjusting entries access) ships in V1. Bookkeepers control the switching decision for most small business clients. Any accounting tool bookkeepers cannot work in loses by default. TrueBooks wins the bookkeeper before competing for the owner.

## Project Classification

- **Project Type:** SaaS web application (B2B-focused, SMB segment)
- **Domain:** Fintech / Small Business Accounting
- **Complexity:** High — handles financial records, bank connectivity (Plaid), double-entry accounting engine, multi-role access, QBO data import/migration; subject to financial data security requirements and accounting math correctness standards
- **Project Context:** Greenfield — new product with no existing codebase

---

## Success Criteria

### User Success

- **QBO Import Completion Rate:** ≥60% of trial accounts that attempt a QBO CSV import complete it without blocking errors within the first session. This is the primary switching funnel conversion point.
- **Bank Sync Activation:** ≥70% of trial accounts connect at least one bank account via Plaid within 7 days of signup.
- **First Report Success:** ≥50% of trial accounts generate at least one financial report (P&L, Balance Sheet, or Cash Flow) within 14 days. Report generation is the validation moment that confirms the books are correct.
- **Monthly Close Rate:** ≥65% of active paying customers complete a month-end reconciliation at least once per month. This is the North Star metric — it correlates with activation, retention, and genuine value delivery.
- **Time to Monthly Close:** Customers report average monthly close time ≤45 minutes. This establishes a benchmark against QBO; improvements should be trackable by month 6.
- **NPS:** ≥55 at 90 days (industry average for accounting software is ~25). The gap between TrueBooks and category average should be the word-of-mouth signal.
- **Bookkeeper Adoption:** ≥10 bookkeepers actively managing ≥1 client account through TrueBooks by month 6; ≥25 by month 12.

### Business Success

- **AppSumo Launch (Months 1–2):** ≥500 LTD purchases; ≥4.2/5.0 average rating; ≤10% refund rate at 60 days.
- **Subscription Transition (Months 3–12):** ≥25% trial-to-paid conversion; ≤2.5% monthly churn; $20K MRR by month 12.
- **Bookkeeper Channel:** Bookkeeper referrals contributing ≥25% of new customer signups by month 12. This channel has the best LTV because bookkeeper clients churn at near-zero rates.
- **Year 2:** $100K MRR; payroll integration add-on (Gusto/Rippling API) live; SEO organic traffic ≥5,000 monthly visitors on "QBO alternative" keyword cluster.
- **Year 3+:** $500K MRR run rate; acquisition optionality established (Gusto, Rippling, Brex, Mercury as likely acquirers).

### Technical Success

- **Accounting Math Accuracy:** Zero P0 accounting math bugs in production. P&L and Balance Sheet must balance on all test datasets before each release. CPA review sign-off required before major report logic changes.
- **QBO Import Reliability:** ≥90% of QBO CSV export files import without blocking errors. Import validation must surface errors with actionable remediation before committing.
- **Bank Sync Reliability:** ≥95% of Plaid bank connections remain active without requiring manual re-authentication over a 30-day period.
- **Performance:** Transaction categorization rule application completes in <2 seconds for up to 500 transactions. Report generation (full-year P&L) completes in <10 seconds.
- **Uptime:** 99.9% uptime during US business hours (8am–8pm ET, Monday–Saturday). Scheduled maintenance windows communicated 48 hours in advance.
- **Support Resolution:** ≥90% of support tickets resolved within 1 business day. Support staff must have bookkeeping knowledge — script-readers are a product failure mode.

### Measurable Outcomes

| Metric | Month 3 | Month 6 | Month 12 |
|--------|---------|---------|---------|
| AppSumo LTD purchases | 500 | — | — |
| AppSumo avg rating | 4.2+ | — | — |
| Active paying accounts | 300 | 600 | 1,200 |
| MRR | $0 (LTD phase) | $5,000 | $20,000 |
| Active bookkeepers on platform | 5 | 25 | 50 |
| QBO import success rate | 85%+ | 90%+ | 95%+ |
| Monthly churn (subscription) | — | <3% | <2.5% |
| Monthly close rate (active users) | 55%+ | 62%+ | 65%+ |
| NPS | 45+ | 52+ | 55+ |
| Support resolution <24hrs | 85%+ | 90%+ | 92%+ |

---

## Product Scope

### MVP — Minimum Viable Product

The MVP must solve the complete switching journey end-to-end: import books from QBO → sync bank → categorize transactions → reconcile → run reports → share with accountant. Any feature not on this critical path is deferred.

**1. Chart of Accounts**
Standard templates (service business, retail, freelancer) with full customization. Standard account types: asset, liability, equity, income, expense, with sub-account support. Archive/restore accounts without data loss.

**2. QBO Data Import**
CSV export from QBO → TrueBooks mapping wizard. Imports chart of accounts and transaction history (up to 2 years). Opening balance entry for migrated accounts. Import validation report with errors flagged before commit. Concierge migration option for first 100 customers.

**3. Bank Feed Sync via Plaid**
Connect US bank accounts and credit cards (Plaid integration, 8,000+ institutions). Automatic daily transaction import. Duplicate detection and prevention. Manual disconnect/reconnect without data loss.

**4. Rule-Based Transaction Categorization**
User-defined rules: IF payee contains X, categorize as Y. Rules apply in priority order; last-match or first-match configurable per account. Bulk categorization of imported transactions. Manual categorization fallback for unmatched transactions. Zero probabilistic AI categorization — no guessing engine of any kind.

**5. Bank Reconciliation**
Statement import (CSV or manual balance entry). Match/clear/unmatch transaction workflow. Reconciliation lock (prevent editing reconciled transactions). Reconciliation report export. Beginning/ending balance validation before close.

**6. Invoice and Bill Tracking**
Create, send, and track invoices (accounts receivable). Record bills and payment dates (accounts payable). Basic invoice templates (PDF-ready). Payment recording and application to open invoices/bills.

**7. Financial Reports**
Profit & Loss (monthly, quarterly, annual, custom date range). Balance Sheet (as-of date). Cash Flow Statement (direct method). General Ledger (filterable by account, date, amount). All reports CPA-reviewed for accuracy before launch; exports as PDF and CSV.

**8. Multi-User Access with Role-Based Permissions**
Owner role: full read/write. Bookkeeper role: full read/write (all accounts). Accountant role: read + adjusting journal entries. Each user logs in with individual credentials. Free bookkeeper tier for professionals managing client accounts.

**9. Mobile-Responsive Web App (PWA)**
Responsive design for iOS Safari and Android Chrome. Approve invoices from mobile. View dashboard and recent transactions. Create expense entries from mobile. Performance target: zero-freeze on routine tasks.

**10. Human Support Infrastructure**
Email support with 4 business-hour response target. Phone support staffed weekdays 9am–6pm ET. Help center with accounting-specific documentation. Support staff must have bookkeeping knowledge — this is a product requirement, not an HR one.

### Growth Features (Post-MVP, Months 5–9)

- Payroll integration add-on via Gusto and/or Rippling API ($15/month add-on)
- Estimates and proposals (convert to invoice)
- Recurring invoices and subscription billing
- Project/job costing (track income/expense by project — high value for HVAC, cleaning, construction)
- Inventory management (basic: item count, COGS tracking)
- Multi-currency support (Phase 2 for US businesses with international clients)
- Document/receipt attachment to transactions
- Mileage tracking at IRS standard rate

### Vision (Months 10–18+)

- Multi-entity support (multiple LLCs/businesses under one login)
- 1099-NEC generation and e-filing for contractors
- Estimated quarterly tax calculations (Schedule C prep export)
- API for third-party integrations (POS, e-commerce, payroll)
- Automated accounts payable (bill pay via ACH)
- Bookkeeper practice management portal (CRM for bookkeeping firms managing 10+ TrueBooks clients)
- Acquisition surface for fintech or payroll platforms (Gusto, Rippling, Brex, Mercury)

**Permanently out of scope (by design):**
- AI-powered auto-categorization
- Dynamic/tiered pricing that resets for existing customers
- Payroll processing as a core (always an add-on or integration)

---

## User Journeys

### Journey 1: Sandra the Reluctant Bookkeeper (Primary — QBO Defector, Success Path)

**Persona:** Sandra, 41, owns a 3-person residential cleaning company in Indianapolis. Started on QBO at $25/month five years ago on her accountant's recommendation. Now pays $85/month for QBO Plus after two forced tier upgrades. Books on Sunday evenings after the kids are in bed.

**Opening Scene:** Sandra's QBO subscription increased $20/month in May 2026 — the same month the AI categorization started miscategorizing her supply purchases as "meals and entertainment." She didn't notice for six weeks. Her quarterly P&L was wrong. Her CPA found the errors and charged $400 to fix them. She spent two hours on hold with QBO support before giving up. She posts in r/QuickBooks: "I'm done. What do I move to?" Six replies mention TrueBooks.

**Rising Action:** She Googles "TrueBooks accounting review," reads the QBO comparison page, and watches the 3-minute "import from QBO" walkthrough video. The pricing page says $39/month, same price forever. She signs up for the 14-day free trial without a credit card.

**Onboarding — Aha Moment 1:** She exports her QBO data, starts the import wizard. The chart of accounts maps automatically. Transaction history appears in 11 minutes. No mapping errors on her main accounts — Supplies, Cleaning Services Revenue, Vehicle Expenses.

**Onboarding — Aha Moment 2:** She links her Chase business checking account via Plaid. Transactions sync. She sets up 4 categorization rules: "Costco → Supplies," "Shell → Vehicle Expenses," "Amazon → Supplies," "Capital One → Office." Three months of transactions categorize correctly without touching them.

**Climax:** Sandra closes January books on a Sunday evening in 38 minutes. App works on her iPhone without freezing. She runs the P&L — numbers match what her CPA expects.

**Resolution:** Her CPA logs into TrueBooks through the accountant portal, pulls the year-end reports, and bills her $400 less for tax prep because the books were clean. Sandra is paying $468/year vs. $1,020/year. She posts in r/QuickBooks six months later when someone asks for alternatives: "switched to TrueBooks, no regrets."

**Journey Requirements Revealed:** QBO CSV import wizard, chart of accounts mapping, Plaid bank connection, rule-based categorization with payee matching, iOS mobile PWA, monthly reconciliation workflow, P&L report generation, accountant portal with read-only + adjusting entry access, AppSumo license redemption, 14-day free trial without credit card.

---

### Journey 2: Marcus + Diane (Micro-Business with Bookkeeper — B2B Channel)

**Persona:** Marcus, 44, runs a 7-person HVAC company in Atlanta. Part-time bookkeeper Diane manages QBO. He's paying $140/month for QBO Advanced because Diane said they needed the reporting. His $1,680/year QBO bill just renewed. Marcus didn't know the price had increased; he saw it on his credit card statement.

**Opening Scene:** Diane sees TrueBooks discussed in the Bookkeeping Professionals Facebook group. The thread title: "Anyone moved clients from QBO to TrueBooks? Looking for a full double-entry option." 23 replies, mostly positive. She opens the bookkeeper portal demo page.

**Rising Action:** Diane evaluates TrueBooks's bookkeeper portal: multi-client dashboard, adjusting entries, standard CoA mapping, clean reconciliation workflow. She runs the demo account through a month-end close — it takes her 20% less time than QBO because there are no AI mis-categorizations to fix. She calls Marcus: "It's cleaner than QBO and costs $100 a month less."

**Decision:** Marcus runs the price comparison — $39/month vs. $140/month. That's $1,212/year saved. He approves the switch.

**Onboarding:** Diane exports QBO data for the HVAC company, imports to TrueBooks. Maps chart of accounts — 3 accounts need manual mapping (Marcus had customized QBO's COA). Sets up Plaid connections for Marcus's two bank accounts and one credit card. Total migration: 3 hours. All transaction history intact.

**Core Usage:** Month-end close takes Diane 10% less time than QBO. No AI mis-categorizations. Marcus approves three invoices from a job site on his Android without crashes. At annual renewal, TrueBooks bill is $468. QBO would have been $1,680+.

**Resolution:** Diane migrates two more of her clients to TrueBooks over the following quarter. She earns referral credit. Marcus tells his CPA what he switched to — the CPA logs in through the accountant portal, runs year-end without requesting additional files from Marcus.

**Journey Requirements Revealed:** Bookkeeper portal with multi-client dashboard, bookkeeper role with full read/write, free bookkeeper tier (no per-client seat fee), chart of accounts manual mapping in import wizard, Android mobile PWA, invoice approval from mobile, referral credit system, accountant read + adjusting entry access.

---

### Journey 3: Tom the Desktop Refugee (Alternative Trigger — QBO Desktop Abandonment)

**Persona:** Tom, 58, runs a 2-person auto repair shop in Cincinnati. Has used QuickBooks Desktop Pro since 2007. Intuit raised Desktop Pro Plus to $1,149/year in February 2026. Tom refuses to pay more than his CPA for accounting software.

**Opening Scene:** Tom gets the Desktop renewal notice. $1,149. He types "QuickBooks Desktop alternative" into Google. He tries QBO Online — it's confusing, over-featured, and $85/month. He tries Wave — it's free but the bank import fails on his credit union. He finds TrueBooks through a Reddit thread comparing simple accounting tools.

**Rising Action:** Tom's concern: will TrueBooks have proper double-entry — journal entries, manual transaction entry, reconciliation by statement? He watches the reconciliation workflow demo. It looks like Desktop. He signs up for the trial.

**Migration:** Tom exports his Desktop transaction history via CSV. The TrueBooks import wizard accepts the format. He spends a Saturday afternoon mapping accounts, reviewing 3 months of transactions. The reconciliation workflow mirrors what he knew from Desktop — he completes January in one session.

**Core Usage:** Tom logs in twice a month. He manually enters cash transactions from the shop register, reconciles the bank statement on the 5th of the following month, runs a P&L quarterly. The workflow is familiar. His accountant logs in at year-end, runs the reports, and says "this works fine."

**Resolution:** Tom's annual accounting cost drops from $1,149/year to $468/year ($39/month). He texts his accountant: "switched to something simpler — same numbers."

**Journey Requirements Revealed:** Manual journal entry and manual transaction entry as first-class features (not just bank sync), CSV import accepting non-QBO formats, reconciliation by statement workflow matching Desktop conventions, accountant year-end access, annual billing option.

---

### Journey 4: Diane the Bookkeeper (Secondary — Professional Channel Decision-Maker)

**Persona:** Diane, 36, manages books for 12 small business clients — a mix of QBO, Xero, and one Wave user. She charges $400–800/month per client. She is the hidden decision-maker for every tool switch. If she can't work in a product, her clients don't use it.

**Opening Scene:** Diane has 5 clients who have complained about QBO price increases. Three have asked her to find an alternative. She's cautious: switching requires her to learn a new workflow and her clients trust her judgment. She needs to see the product work before recommending it.

**Evaluation:** Diane creates a TrueBooks trial account. She imports a sample QBO export she keeps for testing. She completes a mock month-end close using the TrueBooks reconciliation workflow. It takes her 25 minutes — she estimates it would have been 35 minutes in QBO because of AI mis-categorizations. She opens the bookkeeper portal, connects a second test client account, and confirms the multi-client dashboard works.

**Decision:** Diane recommends TrueBooks to her 3 most price-sensitive clients. She migrates them over 3 weeks. Each migration takes 2–3 hours.

**Ongoing Use:** Diane logs into the bookkeeper portal, switches between client accounts in one click, completes month-end for all 3 clients in a half-day. She refers 2 more clients to TrueBooks and earns referral credit applied to her own account fees.

**Journey Requirements Revealed:** Bookkeeper portal with zero-friction multi-client switching, free bookkeeper tier (critical — if Diane pays per client she won't recommend it), consistent reconciliation workflow across clients, referral program with credit mechanism, bookkeeper-to-client invitation flow.

---

### Journey 5: Error Recovery — Failed QBO Import (Primary User, Edge Case)

**Persona:** A QBO Plus customer with 3 years of transaction history, custom chart of accounts, and two sub-accounts that QBO exports in a non-standard format.

**Opening Scene:** User attempts QBO CSV import. The validation step flags 3 errors: 2 account types don't map to TrueBooks standard types; 47 transactions reference a deleted account. The import blocks on commit.

**Recovery Path:** The import validation report shows each error with an explanation and a suggested fix: "Account 'Miscellaneous Expense (Other)' — select the matching TrueBooks account type below" (dropdown provided). "47 transactions reference deleted account 'Old Vendor' — assign a replacement account or create a new one" (dropdown + create option). User resolves all 3 errors in the UI without leaving the import wizard.

**Resolution:** Import completes. Transaction history correct. User did not need to contact support. Validation surfaced errors with actionable remediation rather than a generic failure.

**Journey Requirements Revealed:** Import validation report with per-error explanation and inline remediation UI, non-blocking error state that allows fix-and-resubmit, deleted account handling in import, duplicate account detection, import progress indicator.

---

### Journey Requirements Summary

| Capability Area | Journeys That Require It |
|----------------|--------------------------|
| QBO CSV import wizard with validation | Sandra, Tom, Diane, Error Recovery |
| Plaid bank connection | Sandra, Marcus |
| Rule-based transaction categorization | Sandra, Marcus |
| Bank reconciliation (statement-based) | Sandra, Marcus, Tom, Diane |
| Multi-user roles (Owner, Bookkeeper, Accountant) | Sandra (accountant), Marcus + Diane (bookkeeper) |
| Free bookkeeper tier / multi-client portal | Diane, Marcus |
| Mobile PWA (iOS + Android) | Sandra (iPhone), Marcus (Android) |
| Financial reports (P&L, Balance Sheet, GL) | Sandra, Marcus, Tom, CPAs |
| Manual journal entry and transaction entry | Tom |
| Invoice creation and tracking | Sandra |
| Import validation with inline error remediation | Error Recovery |
| Referral program | Diane |
| Annual billing option | Tom |

---

## Domain-Specific Requirements

This product operates in the fintech / SMB accounting domain. The following domain constraints are non-negotiable.

### Accounting Correctness (Critical)

The double-entry accounting engine must be mathematically correct. This is a stricter requirement than typical SaaS correctness because accounting errors cause real financial harm — incorrect tax filings, misstated financial positions, audit failures.

- Every transaction must maintain the fundamental accounting equation: Assets = Liabilities + Equity
- Debits must equal credits for every journal entry; the system must reject entries that don't balance
- Rounding must follow standard accounting conventions (e.g., banker's rounding for half-cent amounts)
- Reclassifications, voids, and reversals must follow double-entry conventions — never direct database edits that bypass the journal
- P&L and Balance Sheet totals must reconcile against each other; discrepancy between the two is a P0 bug
- CPA review of all report logic required before each major release

### Financial Data Security

- All financial data encrypted at rest (AES-256) and in transit (TLS 1.3)
- Plaid credentials and tokens never stored in TrueBooks database — Plaid manages authentication; TrueBooks stores only access tokens and account identifiers
- PCI-DSS SAQ A scope if accepting card payments via invoice payment links; payments processed entirely through Stripe, no raw card data touches TrueBooks servers
- Multi-tenant data isolation: one company's financial data must be physically or logically segregated from another's at the database query level (row-level security or separate schema)
- Audit log for all financial data changes: who changed what, when, previous value, new value. Audit log is immutable — entries cannot be edited or deleted, only appended
- SOC 2 Type I certification targeted by month 18 (bookkeeper and CPA channel requires it)

### Bank Connectivity Compliance

- Plaid integration must comply with Plaid's terms of service and data use agreements
- Bank credential data never stored by TrueBooks; Plaid Link handles all credential flows
- Users must explicitly grant permission for each bank account connection; no silent automatic re-connection after token expiry
- Transaction data retention per user agreement; default retention 7 years (US IRS requirement for business records)
- Plaid disconnection must trigger notification to account owner within 24 hours

### Accounting Data Retention

- Financial records must be retained for 7 years minimum to comply with IRS record-keeping requirements for businesses
- Deleted/archived accounts must retain associated transaction history (soft delete only)
- Reconciled periods must be locked — the system prevents editing transactions in reconciled periods; override requires explicit "break reconciliation" action by Owner role only
- Annual close process (optional) freezes the prior year; adjustments in a closed year require a formal reopening action with audit log entry

### Compliance Considerations (Phase 2+)

- 1099-NEC generation requires IRS compliance (Phase 3)
- Estimated tax calculation requires IRS quarterly deadlines awareness (Phase 3)
- Multi-state payroll, if added, requires state-specific payroll tax rules (Gusto/Rippling API handles this — TrueBooks passes through)

---

## SaaS B2B Specific Requirements

### Multi-Tenancy

- Each company account is a fully isolated tenant. Financial data, chart of accounts, categorization rules, users, and reports are scoped to the tenant.
- Bookkeeper accounts are cross-tenant: a bookkeeper can access multiple company accounts via the bookkeeper portal with a single login. Bookkeeper access is explicitly granted by the company Owner per company.
- An accountant can be granted access to one or more company accounts. Access is invitation-based.
- No tenant can see, query, or affect another tenant's data — this is enforced at the application and database layer.

### Role-Based Access Control

| Role | Capabilities |
|------|-------------|
| Owner | Full read/write; manage users; billing; settings; break reconciliation lock; close annual period |
| Bookkeeper | Full read/write for financial data (transactions, CoA, reconciliation, invoices, bills, reports); cannot manage billing or other users |
| Accountant | Read all financial data; create adjusting journal entries; export reports; cannot categorize transactions or send invoices |
| Bookkeeper (Free Tier) | Same as Bookkeeper role; associated with the bookkeeper's professional account, not billed per client |

### Subscription and Billing

- Sole Proprietor tier: $19/month or $190/year — 1 user + accountant portal; 1 bank account; full core features
- Small Business tier: $39/month or $390/year — unlimited users (Owner + Bookkeeper + Accountant); unlimited bank accounts; full core features
- LTD AppSumo tier: $99 (Sole Proprietor) / $149 (Small Business) — lifetime access, grandfathered at current feature set
- Price guarantee: existing paid subscribers pay their original rate if prices increase; this is enforced in Stripe subscription logic (plan price locked at subscription creation)
- 14-day free trial, no credit card required; trial converts to paid or expires
- Stripe handles all billing, subscription management, and invoicing to customers

### Integration Architecture

- **Plaid** (bank connectivity): Plaid Link for authentication; Plaid Transactions API for daily sync; Plaid Balance API for real-time balance validation; webhook for account disconnection events
- **Stripe** (payment processing for TrueBooks subscription billing and customer invoice payment links): Stripe Checkout for LTD purchase; Stripe Subscriptions for monthly/annual billing; Stripe Payment Links or Stripe-hosted pages for customer invoice payments
- **Email delivery** (transactional): SendGrid or Postmark for invoice delivery, support notifications, and system alerts; email delivery rate target ≥98%
- **PDF generation**: Server-side report and invoice PDF generation (Puppeteer/Playwright or equivalent); no client-side PDF generation
- **Future:** Gusto/Rippling payroll API (Phase 2 add-on), QuickBooks API (not needed for MVP since CSV import covers the use case)

### SaaS Technical Architecture Considerations

- **Stack guidance:** Postgres for accounting data (relational integrity requirements rule out NoSQL for financial records); row-level security for multi-tenant isolation preferred over separate schemas at MVP scale; Redis or similar for session management and job queuing
- **Job queue:** Plaid sync jobs, PDF generation, and import processing run asynchronously in a job queue — not synchronous HTTP request handlers
- **Background sync:** Plaid transaction sync runs daily at 3am–5am ET to avoid user-visible latency; webhook-triggered sync on account reconnection
- **Soft deletes:** All financial records use soft delete (deleted_at timestamp) — hard deletion forbidden for transaction data
- **Audit log:** Append-only audit table; writes triggered by application-layer hooks on all financial data mutations; never bypassed

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP. The goal is not to match QBO feature-for-feature — it is to solve the complete switching journey for a frustrated QBO subscriber in Weeks 1–16. Every scope decision is filtered through: "Does this feature appear in Sandra's or Marcus's journey?" If not, it's Phase 2.

**Resource Requirements:** 2 full-stack engineers + 1 part-time CPA reviewer. The CPA reviewer is a product requirement: accounting math correctness cannot be validated by engineers alone.

**Build Timeline:** 14–16 weeks for MVP. The double-entry accounting engine and QBO import wizard are the highest-risk technical components; these should be spiked in Week 1–2 before committing to full build.

### MVP Feature Set (Phase 1 — Weeks 1–16)

**Core User Journeys Supported:**
- QBO defector switching journey (Sandra, Marcus)
- Bookkeeper channel discovery and migration (Diane)
- Desktop refugee migration (Tom)

**Must-Have Capabilities:**
- Double-entry accounting engine with journal entry validation
- Chart of accounts (templates + full customization)
- QBO CSV import wizard with inline error remediation
- Plaid bank feed sync (connect, daily import, duplicate detection)
- Rule-based transaction categorization (no AI)
- Bank reconciliation (statement-based, with lock)
- Invoice and bill tracking (AR/AP)
- P&L, Balance Sheet, Cash Flow, General Ledger reports (CPA-reviewed)
- Multi-user roles: Owner, Bookkeeper, Accountant
- Free bookkeeper tier with multi-client portal
- Mobile-responsive PWA (iOS Safari + Android Chrome)
- Email + phone human support

**MVP Go/No-Go Gates (must pass before AppSumo submission):**
1. Zero P0 accounting math bugs in CPA review
2. ≥90% QBO import success rate on 50-file test set
3. Plaid bank connection works for top 20 US banks (by account volume)
4. ≥25% trial-to-paid conversion in private beta (50 users)
5. P&L and Balance Sheet balance on all test datasets
6. ≤10% bookkeeper rejection rate in bookkeeper beta (10 professional bookkeepers)

### Post-MVP Features (Phase 2 — Months 5–9)

- Payroll integration add-on (Gusto/Rippling API, $15/month)
- Estimates and proposals → invoice conversion
- Recurring invoices
- Job costing / project tracking
- Receipt attachment to transactions
- Mileage tracking
- Multiple bank account aggregated P&L
- Stripe ACH on customer invoice payment links

### Expansion (Phase 3 — Months 10–18)

- Multi-entity (multiple companies under one login)
- 1099-NEC generation and e-filing
- Schedule C prep export (CPA-ready)
- Quarterly estimated tax calculator
- API for third-party POS/e-commerce integrations
- Bookkeeper practice management CRM (for firms with 10+ TrueBooks clients)

### Risk Mitigation Strategy

**Technical Risks:**
- *Accounting math errors:* Mitigated by CPA review before each release and an automated test suite for all accounting calculations. The test suite runs against 100+ synthetic dataset scenarios and 10+ real-world imported datasets. P0 bug policy: accounting math errors block release.
- *QBO import edge cases:* Mitigated by testing against 50+ real QBO CSV export files in beta; concierge migration for first 100 customers provides a safety net.
- *Plaid reliability:* Mitigated by graceful disconnection handling, user notification within 24 hours of disconnection, and fallback to CSV manual import.

**Market Risks:**
- *Wave's free tier creates pricing ceiling:* Addressed by explicit Wave comparison marketing and by positioning at $19/month for sole proprietors (wave's paid features plus human support). Wave's June 2024 removal of free bank import removed the strongest "free is enough" objection.
- *QBO improves:* Unlikely at scale; Intuit's incentive is revenue extraction, not product quality improvement. The price guarantee is a commitment QBO cannot match without destroying its revenue model.

**Resource Risks:**
- *Build timeline overrun:* Mitigated by strictly limiting Phase 1 to the critical path features above. Payroll, inventory, and estimates are confirmed Phase 2 regardless of pressure.
- *CPA reviewer availability:* CPA reviewer relationship and engagement fee ($2–5K) must be established before Week 1 of development, not after.

---

## Functional Requirements

### Account and Organization Management

- FR1: Owner can create a company account with business name, entity type (sole proprietor, LLC, S-Corp, C-Corp, partnership), and fiscal year settings
- FR2: Owner can invite Bookkeeper and Accountant users by email, assigning them the appropriate role
- FR3: Owner can revoke access for any user at any time, effective immediately
- FR4: Bookkeeper can create a free bookkeeper professional account and connect it to multiple client company accounts
- FR5: Bookkeeper can switch between client accounts in the bookkeeper portal without logging out
- FR6: Owner can view a log of all user access events (login, data export, settings change) for the company account
- FR7: System sends email notification to Owner when a new user accepts an invitation or when a user's access is revoked

### Chart of Accounts

- FR8: Owner and Bookkeeper can create a chart of accounts from a standard template (service business, retail, freelancer) or start with an empty chart
- FR9: Owner and Bookkeeper can add, edit, and archive accounts; archived accounts retain associated transaction history
- FR10: Owner and Bookkeeper can create sub-accounts nested up to 3 levels under a parent account
- FR11: System enforces standard account types (Asset, Liability, Equity, Income, Expense, Cost of Goods Sold, Other Income, Other Expense) and prevents assignment of a transaction to an account of incompatible type
- FR12: Owner and Bookkeeper can view a full chart of accounts list with balances, filterable by account type and active/archived status

### Data Import and Migration

- FR13: Owner can import a QuickBooks Online data export (CSV format) using a step-by-step mapping wizard that imports chart of accounts and transaction history
- FR14: Import wizard validates the import file before commit and displays a report of errors with per-error explanation and inline remediation UI
- FR15: Import wizard handles deleted and custom accounts in the QBO export by prompting for account mapping before commit
- FR16: Owner can import transaction history from a generic CSV file (non-QBO) with a column-mapping step
- FR17: Owner can set opening balances for all accounts as of a specified date (used for mid-year migration)
- FR18: System prevents duplicate import of the same date range for the same bank account; warns user and requires confirmation to proceed

### Bank Connectivity

- FR19: Owner and Bookkeeper can connect a US bank account or credit card using Plaid; the connection flow is handled by Plaid Link without TrueBooks storing bank credentials
- FR20: System imports transactions from connected accounts automatically on a daily schedule (nightly)
- FR21: System detects and suppresses duplicate transactions; duplicates are flagged for user review rather than silently dropped
- FR22: Owner and Bookkeeper can manually disconnect a bank account; transaction history imported prior to disconnection is retained
- FR23: System notifies Owner and Bookkeeper via email when a bank connection requires re-authentication (Plaid token expiry or institution change)
- FR24: Owner and Bookkeeper can manually import transactions from a bank-exported CSV file for institutions not supported by Plaid or for connection gaps

### Transaction Categorization

- FR25: Owner and Bookkeeper can create categorization rules specifying: IF payee name contains [text] OR payee name equals [text], THEN categorize as [account], assign [description]
- FR26: Rules apply to all newly imported transactions matching the condition; rules can be applied retroactively to existing uncategorized transactions with user confirmation
- FR27: Owner and Bookkeeper can view all uncategorized transactions in a prioritized queue with one-click categorization
- FR28: Owner and Bookkeeper can manually categorize any transaction by selecting an account from the chart of accounts
- FR29: Owner and Bookkeeper can split a transaction across multiple accounts (e.g., a purchase that is 60% supplies and 40% meals)
- FR30: System applies no AI, probabilistic, or machine-learning categorization; all categorization is rule-based or manual
- FR31: Owner and Bookkeeper can edit the category of any uncategorized or categorized transaction; editing a reconciled transaction triggers a warning before allowing the change

### Bank Reconciliation

- FR32: Owner and Bookkeeper can initiate a bank reconciliation for any connected or manually-entered account by entering the statement ending date and ending balance
- FR33: Reconciliation interface displays all uncleared transactions for the account with match/clear/unmatch workflow
- FR34: System calculates and displays the reconciliation difference (statement balance minus cleared balance) in real time as transactions are cleared
- FR35: System prevents closing a reconciliation with a non-zero difference; reconciliation can be saved as in-progress and resumed
- FR36: Owner can lock reconciled periods; locked transactions cannot be edited without explicit "break reconciliation" action
- FR37: Owner can generate a reconciliation report for any completed reconciliation, exportable as PDF

### Invoicing and Accounts Receivable

- FR38: Owner and Bookkeeper can create an invoice with client name, client email, line items (description, quantity, rate), due date, notes, and optional tax line
- FR39: Owner and Bookkeeper can send an invoice by email directly from TrueBooks; the email includes a PDF attachment and a payment link (Stripe-hosted)
- FR40: Clients can pay invoices via card through the Stripe-hosted payment page; payment confirmation records the receipt automatically in TrueBooks
- FR41: Owner and Bookkeeper can track invoice status (Draft, Sent, Viewed, Partially Paid, Paid, Overdue) in an AR dashboard
- FR42: Owner and Bookkeeper can record manual payments (check, cash, ACH) against an open invoice
- FR43: Owner and Bookkeeper can void or write off an invoice with an explanation note

### Bills and Accounts Payable

- FR44: Owner and Bookkeeper can record a bill (vendor name, amount, due date, expense account) in the AP tracker
- FR45: Owner and Bookkeeper can mark a bill as paid with a payment date and payment method; payment is recorded as a transaction in the specified account
- FR46: Owner and Bookkeeper can view an AP aging report (open bills grouped by days outstanding: current, 1–30, 31–60, 61–90, 90+)

### Financial Reporting

- FR47: Owner, Bookkeeper, and Accountant can generate a Profit & Loss report for any date range (monthly, quarterly, annual, custom); report shows revenue, expenses, and net income by account
- FR48: Owner, Bookkeeper, and Accountant can generate a Balance Sheet as-of any date; report shows assets, liabilities, and equity with totals that balance
- FR49: Owner, Bookkeeper, and Accountant can generate a Cash Flow Statement for any date range
- FR50: Owner, Bookkeeper, and Accountant can generate a General Ledger for any date range, filterable by account
- FR51: All reports can be exported as PDF and as CSV
- FR52: Owner can share a report link with a third party (e.g., bank or investor) that provides read-only access to that specific report without requiring the third party to create an account
- FR53: System validates P&L and Balance Sheet totals on generation; if totals do not reconcile, report displays a reconciliation warning to the user

### Mobile and Accessibility

- FR54: Owner and Bookkeeper can review and categorize transactions from a mobile browser (iOS Safari, Android Chrome) without installing an app
- FR55: Owner and Bookkeeper can approve (send) a pending invoice from a mobile browser
- FR56: Owner can view the account dashboard (income, expenses, cash balances, outstanding invoices) from a mobile browser
- FR57: Owner and Bookkeeper can create a manual expense entry from a mobile browser

### Support and Help

- FR58: Users can submit a support request via in-app form with optional screenshot attachment; request is routed to a support queue with email confirmation
- FR59: Users can browse a help center with accounting-specific documentation organized by task (e.g., "How to reconcile a bank account," "How to import from QuickBooks")
- FR60: Owner can access a migration guide specific to their previous accounting tool (QBO, QBO Desktop, Xero, Wave) from the onboarding flow

---

## Non-Functional Requirements

### Performance

- **Transaction categorization rule processing:** Applying categorization rules to a batch of up to 500 transactions completes in <2 seconds (server-side, synchronous response).
- **Report generation:** P&L, Balance Sheet, and Cash Flow reports for a full year (up to 10,000 transactions) generate and display in <10 seconds.
- **Plaid sync:** Daily bank sync completes within 60 seconds for accounts with up to 500 new transactions. Sync runs in background; user is not blocked.
- **Page load:** Core application pages (dashboard, transaction list, reconciliation) load in <2 seconds on a standard broadband connection (50 Mbps).
- **QBO import:** A 2-year QBO import of up to 5,000 transactions completes the validation step in <30 seconds.
- **Invoice PDF generation:** PDF generation for a single invoice completes in <3 seconds.

### Security

- **Encryption at rest:** All financial data encrypted at rest using AES-256. Encryption applies to database fields containing transaction amounts, account balances, and personally identifiable information.
- **Encryption in transit:** All data in transit uses TLS 1.3. HTTP is not permitted; all HTTP traffic redirected to HTTPS.
- **Authentication:** Password-based authentication with bcrypt (cost factor ≥12) or Argon2id. TOTP-based multi-factor authentication available as opt-in for all users; required for Bookkeeper role.
- **Session management:** Sessions expire after 8 hours of inactivity. Session tokens stored in HTTP-only, Secure cookies — not in localStorage.
- **Multi-tenant isolation:** Row-level security (or equivalent application-layer tenant ID enforcement) ensures one company's queries cannot return another company's data. This is verified by an automated test suite that attempts cross-tenant data access across all major query paths.
- **Audit log:** All mutations to financial data (transaction create/edit/delete, account create/archive, reconciliation lock/break, role changes) written to an append-only audit table with: user ID, action type, affected record ID, timestamp, previous value, new value.
- **Plaid credential handling:** No bank credentials or raw Plaid tokens stored in TrueBooks database. Only Plaid access tokens and account identifiers stored; Plaid manages all credential storage.
- **PCI-DSS:** TrueBooks targets SAQ A scope. Card payment processing for customer invoices is handled entirely by Stripe-hosted pages; no raw card data touches TrueBooks servers or logs.
- **Vulnerability disclosure:** Public responsible disclosure policy; CVE patches applied within 72 hours for critical severity.

### Reliability and Data Integrity

- **Uptime:** 99.9% uptime during US business hours (8am–8pm ET, Monday–Saturday). Monthly downtime budget: <43 minutes.
- **Data durability:** Financial data stored with ≥99.999999999% (11 nines) durability — achieved via managed database service with automated daily backups and point-in-time recovery to any point in the last 30 days.
- **Accounting math correctness:** System enforces double-entry invariants at the database transaction level (not just application level). An INSERT to the transactions table that creates an unbalanced journal entry is rejected by a database constraint.
- **No data loss on payment failure:** If a Stripe webhook for invoice payment fails to deliver, the system retries with exponential backoff for 72 hours before alerting support. Payment receipt is never silently lost.
- **Background job reliability:** Failed Plaid sync jobs are retried up to 3 times with exponential backoff. Failed jobs after 3 attempts alert the support queue.

### Scalability

- **Initial scale:** System designed to support 5,000 active company accounts and 50,000 monthly transactions at MVP launch without performance degradation.
- **Growth target:** Architecture supports 10x growth (50,000 accounts, 500,000 monthly transactions) through vertical scaling and read replicas, without major re-architecture.
- **Plaid cost management:** Plaid pricing scales with connected accounts; monitor per-unit Plaid cost monthly. If Plaid cost exceeds $4/month per active connected account, evaluate multi-provider bank feed strategy (MX, Finicity) in Phase 2.

### Accessibility

- **WCAG 2.1 AA compliance** for all core user flows (account creation, bank connection, transaction categorization, reconciliation, report generation, invoice creation). This baseline covers bookkeeper accessibility requirements and reduces risk of ADA claims.
- **Keyboard navigation:** All interactive elements in core flows are reachable and operable via keyboard.
- **Screen reader compatibility:** Core flows tested with NVDA (Windows) and VoiceOver (macOS/iOS).
- **Color contrast:** Minimum 4.5:1 ratio for body text; 3:1 for large text and UI components.

### Integration Reliability

- **Plaid:** Graceful degradation when Plaid API is unavailable — existing transaction data remains accessible; sync resumes automatically when Plaid recovers. User notification within 2 hours of a Plaid outage affecting their account.
- **Stripe:** Payment failures (card decline, network error) surface to the invoice-paying client with an actionable error message. Webhook processing is idempotent — duplicate webhook delivery does not create duplicate payment records.
- **Email delivery:** Transactional email (invoice delivery, invitation emails, support confirmations) uses a provider with ≥99% delivery rate (SendGrid or Postmark). Bounce and complaint rates monitored weekly; bounce rate >2% triggers immediate investigation.
