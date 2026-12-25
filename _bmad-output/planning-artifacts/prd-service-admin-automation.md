---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
inputDocuments:
  - ideas/shortlisted/service-admin-automation.md
  - _bmad-output/planning-artifacts/product-brief-service-admin-automation.md
workflowType: 'prd'
classification:
  projectType: saas_b2b
  domain: field_service_smb
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document - Service Business Admin Automation

**Author:** Root
**Date:** 2026-12-25

---

## Executive Summary

Solo and micro-team service business owners (1-5 people: cleaners, landscapers, pressure washers, pest control, haulers, handymen) lose 1-3 hours per day and 5-15% of annual revenue to a broken four-step admin cycle they were never prepared to manage: quoting from memory, invoicing manually after the job, chasing customers for payment, and never knowing which jobs actually made money. This is not a niche frustration — an analysis of 143 r/sweatystartup Reddit posts ranked service admin automation as the second-highest pain point (pain score 86/100) across all operating concerns for service business owners.

This product is a mobile-first, AI-native admin assistant that closes the full quote-to-payment loop without requiring the owner to touch a keyboard between jobs. The owner opens the app, photographs the completed work, dictates a brief note, and receives a professional invoice within 60 seconds — which is then sent to the customer by SMS with a pay link. If unpaid, a three-stage graduated reminder sequence (friendly → firm → final) runs automatically. A per-job profitability dashboard surfaces which job types lose money so owners can reprice intelligently.

The competitive gap is real and time-bounded. Jobber ($167M ARR) and Housecall Pro ($614M revenue) validate massive willingness to pay in this market, but both products are architecturally built for 5-15 person dispatch operations — overkill, overpriced, and overwhelming for the solo operator. Emerging AI quoting tools solve one piece of the workflow but stop there. No product combines photo/voice AI quoting + automatic invoicing + graduated multi-channel reminders + per-job profitability at a price accessible to a one-person cleaning business. This is that product.

**Target market:** 2.1 million 1-5 person service businesses in the United States generating $80K–$500K/year revenue.
**Entry pricing:** $39/month (Solo) | $79/month (Team) | $79 LTD (AppSumo launch).
**Evaluator verdict:** BUILD — Score 89/105, Tier 1 (Strong Opportunity). Competitive window: 12-18 months before Jobber/HCP add AI quoting to entry plans.

### What Makes This Special

**The full quote-to-payment cycle in one mobile-native product** — the only solution that integrates AI photo/voice quoting, automatic invoicing, graduated multi-channel payment reminders, and per-job profitability at a price point the target customer will actually pay.

**Photo + voice as primary interface** — not a form-filling product. The primary input is a photo of the completed job and a voice note, designed for operators who are dirty-handed after finishing work and cannot type. The product works at the job site, not at a desk.

**Relationship-aware reminder sequencing** — the three-stage graduated sequence (friendly → firm → final) with multi-channel delivery (SMS + email) is designed around the specific relationship dynamics of service businesses, where the owner knows their customers personally and cannot afford to alienate them by sending aggressive payment demands.

**AI timing advantage** — the existing AI quoting tools solve one piece of the workflow and stop there. The integration of photo/voice → invoice → automated collection in a single product with LTD pricing is what creates a defensible first-mover position in the sub-$39/month segment incumbents cannot serve profitably today.

## Project Classification

- **Project Type:** SaaS B2B (mobile-first, targeting micro/SMB operators)
- **Domain:** Field Service Management / SMB Business Operations
- **Complexity:** Medium (Stripe payment processing, Twilio SMS, AI image + voice analysis, payment data handling)
- **Project Context:** Greenfield — no existing codebase

---

## Success Criteria

### User Success

**Quote-to-send time:** Median time from opening app → customer receives invoice text ≤ 5 minutes. This is the primary magic moment metric. If users cannot quote faster than their existing Notes-app workflow, the product has failed on its core promise.

**Invoice collection rate within 14 days:** ≥ 75% of invoices paid within the full three-stage reminder cycle. Baseline for new users assumed at ~55% paid within 14 days without automated follow-up. The 20-point improvement is the core value proof of the reminder system.

**AI quote accuracy:** ≥ 85% of AI-generated quotes require fewer than 2 manual edits before sending. If the AI output requires as much work as starting from scratch, it is not useful.

**Monthly active usage:** ≥ 80% of paid subscribers send at least 4 invoices per month. Inactive paid subscribers signal the product is not replacing their existing workflow.

**Payment reminder opt-outs:** < 5% of end customers opt out of the reminder sequence. Higher opt-out rates signal reminder tone is too aggressive for service business customer relationships.

**Onboarding completion:** ≥ 75% of new signups complete account setup (logo, service templates, payment connection) within 24 hours of registration.

### Business Success

**Month 3 (AppSumo LTD Launch):**
- 500 LTD buyers at $79 → $39,500 gross
- 50 monthly subscribers at $39 → $1,950 MRR
- Net Promoter Score baseline ≥ 40
- 20+ beta user testimonials with specific outcome data (time saved, invoices collected, revenue recovered)

**Month 9 (MRR Traction):**
- 300 MRR subscribers → $11,700 MRR ($140K ARR)
- Monthly churn < 5%
- Top 5 Google ranking for 2+ target keywords
- 50+ reviews on G2/Capterra at 4.5+ average rating

**Month 18 (Scale):**
- 1,000 MRR subscribers → $39,000 MRR ($468K ARR)
- LTD-to-MRR upgrade conversion ≥ 15%
- Monthly churn < 3%
- 150+ reviews on G2/Capterra

**Leading indicator (most important):** Invoice collection rate improvement. Users who get paid faster without chasing will never leave.

### Technical Success

- Mobile app renders and functions correctly on iOS 16+ and Android 12+ without crashes or data loss
- AI quote generation completes within 10 seconds of photo + note submission
- SMS/email delivery confirmation available to owner for every invoice and reminder sent
- Payment processing via Stripe completes without errors for 99.5%+ of attempted transactions
- Zero data loss on job records, invoices, or payment history
- Uptime ≥ 99.5% for core invoice send and payment collection flows

### Measurable Outcomes

| KPI | Month 3 | Month 9 | Month 18 |
|-----|---------|---------|---------|
| LTD buyers (AppSumo) | 500 | 1,000 | 1,000 (closed) |
| MRR subscribers | 50 | 300 | 1,000 |
| MRR | $1,950 | $11,700 | $39,000 |
| Monthly churn | — | < 5% | < 3% |
| Avg quote-to-send time | Tracked | ≤ 5 min | ≤ 5 min |
| Invoice collection rate (14-day) | Tracked | ≥ 75% | ≥ 80% |
| NPS | Baseline | ≥ 50 | ≥ 60 |
| G2/Capterra reviews | 20 | 50 | 150+ |
| Active users / paid subscribers | Tracked | ≥ 80% | ≥ 85% |

## Product Scope

### MVP — Minimum Viable Product

The MVP must deliver the complete quote-to-payment cycle with AI assistance. If any of the five core capabilities below is missing, the product cannot replace the owner's existing workflow and will not achieve the aha moment.

**Five core MVP capabilities:**

1. **Photo + Voice → AI Quote/Invoice Generation** — Owner takes 1-5 job photos, dictates or types a brief note (job type, duration, materials), AI generates an itemized professional invoice using the owner's saved pricing templates, editable before sending.

2. **Customer Delivery via Text/Email + Payment Link** — One-tap sends the invoice to the customer via SMS and/or email. Customer receives a branded mobile-optimized page with a "Pay Now" button. Supports card payments (Stripe) and ACH. No customer account creation required.

3. **Graduated 3-Stage Payment Reminder Sequence** — Day 3 friendly, Day 7 firm, Day 14 final. Auto-sent email + SMS at each stage. Owner can pause or cancel the sequence for any invoice. All sends logged with delivery status.

4. **Per-Job Profitability Tracking** — Owner logs estimated hours + materials per job. Dashboard shows revenue, labor cost, materials cost, and gross margin per job. Sortable by job type, date, and profitability to identify money-losing categories.

5. **Service Pricing Templates** — Owner sets up templates for common job types that auto-populate when job type is detected from voice note or photo. Templates are the core of AI quote accuracy — the AI applies the owner's own pricing logic.

**MVP go/no-go criteria (60-day beta, 20+ active users):** At least 3 of the following must be true: quote-to-send ≤ 5 min for ≥ 70% of invoices; 14-day collection rate ≥ 70%; ≥ 80% of beta users send ≥ 4 invoices in first month; NPS ≥ 40; ≥ 3 testimonials with specific outcome data; AI accuracy ≥ 80% (fewer than 2 edits per quote).

### Growth Features (Post-MVP)

- **Quote-before-job approval workflow** — Customer receives quote, taps Approve, job gets scheduled
- **Recurring job auto-invoicing** — Weekly/biweekly maintenance contracts that invoice on completion
- **QuickBooks + Wave sync** — Two-way sync for jobs, payments, expenses
- **Review request automation** — Post-payment "How'd we do?" text with Google review link
- **Late fee automation** — Configurable late fee applied at Day 7 or Day 14
- **WhatsApp invoice delivery** — Integration for segment that communicates via WhatsApp
- **Multi-user team management** — Distinct technician vs. admin roles within an account

### Vision (Future)

- **Branded payment processing** — Issuing a Jobber Payments-style layer generating 2.5-3% per transaction on top of subscription. At $200K average business revenue with 60% card payments, this yields ~$3,000/year per customer in payment revenue — dwarfing the subscription fee.
- **Voice-first interface** — "Hey [App], invoice the Thompson job for 3 hours lawn care" — full hands-free invoicing
- **Job costing from supplier invoices** — Photo or forward a supplier receipt → AI categorizes it as a job expense, deducted from job profitability automatically
- **Vertical-specific expansion** — Deep templates for HVAC, pool service, handyman, with per-unit and time-and-materials pricing logic
- **Acquisition target** — At 5,000-10,000 customers, strategic acquisition target for Jobber (at $167M ARR), Housecall Pro, or private equity roll-up

---

## User Journeys

### Journey 1: Maria, Solo Cleaning Business Owner — Core Invoice Flow (Happy Path)

Maria runs a 1-person residential cleaning business in suburban Phoenix. She services 18-22 homes per week at $120-$280 per clean. Admin is done from her Notes app and Square, usually at night when the kids are asleep. She has 4-5 outstanding invoices at any time and dreads chasing them — the texts feel awkward with clients she's known for years.

**Opening scene:** Maria finishes a 3-bedroom home clean at 2:40 PM. She's standing by her van in the client's driveway, supplies packed. She pulls out her phone.

**Rising action:** She opens the app, taps "New Job," and takes three photos — the sparkling kitchen, the scrubbed bathroom tiles, the vacuumed living room. She holds the microphone button and says: "Three bedroom home clean, two and a half hours, used extra product on the tile grout." She taps "Generate Invoice." The app shows a professional invoice in 8 seconds: "Residential Home Clean — 3BR, $175. Deep grout treatment — $15. Total: $190." She bumps the total to $195 (the client has a large dog, extra pet hair) and taps "Send to Sarah."

**Climax:** Sarah gets a text at 2:43 PM: "Hi Sarah — here's the invoice from Maria's Cleaning for today's visit. [View & Pay - $195]." Sarah opens the link on her phone and pays with her saved card while Maria is still in the driveway.

**Resolution:** Maria gets a push notification at 2:44 PM: "Sarah paid $195." She drives to her next job. No follow-up needed. No awkward text. No forgotten invoice. The whole admin cycle for that job took 4 minutes.

**What this journey reveals:** AI photo/voice invoice generation, one-tap SMS delivery, Stripe card payment, payment push notification, branded customer-facing payment page.

---

### Journey 2: Derek, Pressure Washer — Quote from Job Site (Edge Case: Prospective Customer)

Derek runs a pressure washing business in Atlanta doing driveways, house washing, and commercial lots. Revenue is $200K-$280K/year. He loses jobs because his quote turnaround is 24-48 hours — he has to go home, open his laptop, and calculate pricing manually. A competitor who quotes same-day is stealing his closes.

**Opening scene:** Derek's on-site doing a job. The neighbor walks over: "Hey, how much to do my driveway and sidewalk?" Derek has never met him before. This is a $400+ job if he closes it in the next five minutes.

**Rising action:** Derek says "Let me walk it and send you a quote right now." He paces the driveway (about 2,200 sq ft), takes three photos including the cracked section at the apron, and dictates: "Driveway pressure wash, approximately 2,200 square feet concrete, oil stain at the apron, two steps." The app generates: "Driveway Pressure Wash — 2,200 sq ft @ $0.08: $176. Oil stain treatment: $45. Step cleaning (2): $30. Total: $251." Derek bumps to $260 (he noticed heavy mildew on the side), edits the customer name and phone number, and taps "Send Quote."

**Climax:** The neighbor gets a text with a quote link while Derek is still standing next to him. The link shows a professional branded quote with his logo, line items, and an "Accept Quote" button. The neighbor says "Done, when can you come?" and taps Accept.

**Resolution:** Derek books the job on-site in 7 minutes. He would have lost this job in his old workflow — the neighbor would have called someone else before Derek got home. His close rate on prospective-customer encounters goes from ~30% to ~60% once he can quote from the site.

**What this journey reveals:** Quote mode (pre-job) vs. invoice mode (post-job), quote acceptance flow (V2 MVP consideration — accept button on quote page), job template + per-square-foot pricing logic, same-flow SMS delivery for quotes.

---

### Journey 3: Tom, Landscaping Operation — Profitability Discovery (Admin Power User)

Tom has been in landscaping for 22 years with 2 employees and 90 weekly accounts. Revenue is $380K/year. He has never known which jobs made money. At year-end, his accountant told him his project jobs (mulching, cleanups) made far less than expected — but he has no data to identify the problem jobs.

**Opening scene:** Tom opens the app's profitability dashboard on a Sunday morning to review the past 60 days of jobs. He has been logging estimated hours + materials on every job since he joined the beta.

**Rising action:** The dashboard shows his job types sorted by gross margin. Lawn maintenance (weekly mowing): 54% margin. Mulch installation: 23% margin. Spring cleanup: 61% margin. Bed edging and planting: 18% margin. Tom clicks into mulch installation — 12 jobs over 60 days. The jobs where the customer provided the mulch: 41% margin. The jobs where Tom supplied mulch: 19% margin. The differential is entirely in his mulch markup being eaten by supplier price fluctuations.

**Climax:** Tom realizes he's been quoting mulch-supply jobs at a flat $65/yard when his delivered cost is now $51/yard — leaving him 20% margin before labor. He needs $80/yard to hit his target. He updates his mulch template from $65 to $82/yard.

**Resolution:** On his next mulch quote (sent from the job site), the new template applies automatically. He sends a $1,850 quote for a mulch installation job that would have been $1,420 two months ago. The customer accepts. Tom realizes he's been leaving $4,000-$6,000/year on the table from mulch pricing alone.

**What this journey reveals:** Per-job profitability dashboard, job type filtering, materials cost tracking, template price update propagation, historical job data view.

---

### Journey 4: Sarah, the Customer — Receiving and Paying an Invoice (End Customer)

Sarah is Maria's cleaning client. She's a homeowner, busy professional. She pays for services on her phone. She never creates accounts for vendors if she can avoid it.

**Opening scene:** Sarah gets a text from an unknown short code at 2:43 PM. The message reads: "Hi Sarah — here's your invoice from Maria's Cleaning for today's service. [View & Pay — $195 — tap to pay]"

**Rising action:** Sarah taps the link. It opens a mobile page — Maria's logo at the top, clean line-item breakdown, payment button at the bottom. No app download prompt. No "Create account to pay." She sees: "Home Clean — 3BR: $175 | Deep grout treatment: $15 | Total: $195." She taps "Pay Now." A Stripe-powered card input appears — or her saved Apple Pay/Google Pay. One tap.

**Climax:** Payment confirmed. She gets a receipt text immediately. Maria gets a push notification simultaneously.

**Resolution:** Sarah thinks: "Maria has really upped her game. That was easier than paying my electric bill." She's more likely to respond to future reminders because the first payment experience was frictionless.

**What this journey reveals:** Branded mobile-optimized payment page, no-account-required customer experience, Apple Pay / Google Pay support, dual receipt (customer text + owner push notification), customer trust signals (logo, line items, clean design).

---

### Journey 5: Overdue Invoice — Graduated Reminder Sequence (System Flow)

Marcus runs a hauling business. He completed a $450 garage cleanout for a new customer (referral) 10 days ago. The invoice was sent on day one. The customer hasn't paid and Marcus hasn't reached out because he doesn't want to seem pushy with a referral.

**Day 3 (friendly — auto-sent):** "Hi Mike, just wanted to make sure you got the invoice for the garage cleanout — here's the link again if you need it: [pay link]. Thanks for the business! — Marcus"

**Day 7 (firm — auto-sent):** "Hi Mike, your invoice of $450 from Marcus Hauling is now overdue. If you have any questions about the job, please reach out. Otherwise, please pay by Friday: [pay link]. — Marcus Hauling"

**Day 10 (view only — Marcus checks dashboard):** Marcus logs in and sees the invoice is still unpaid. He can see the Day 7 reminder was delivered (green checkmark) and opened (orange eye icon). He taps "Send manual follow-up" and customizes a message.

**Day 14 (final — auto-sent):** "Final notice: Invoice #1042 for $450 remains unpaid. Please pay immediately or contact us to discuss payment arrangements. [Pay Now] [Flag for Collections] — Marcus Hauling"

**Resolution:** Mike pays immediately after the Day 14 notice — he had been traveling and forgotten. Marcus receives $450 he might have written off. The sequence ran without Marcus thinking about it once after sending the original invoice.

**What this journey reveals:** 3-stage auto-reminder system, delivery + open tracking for reminders, manual follow-up option, "Flag for collections" action on Day 14, reminder pause/cancel by owner, reminder send log.

### Journey Requirements Summary

| Journey | Key Capabilities Revealed |
|---------|--------------------------|
| Maria — core invoice flow | AI photo/voice → invoice, SMS delivery, Stripe payment, push notification, branded payment page |
| Derek — quote from site | Quote mode, SMS quote delivery, service pricing templates, per-unit pricing |
| Tom — profitability discovery | Per-job margin dashboard, job type filtering, materials cost tracking, template updates |
| Sarah — customer payer | No-account payment page, Apple Pay / Google Pay, dual receipt |
| Marcus — reminder sequence | 3-stage auto reminders, delivery tracking, manual override, collections flag |

---

## Domain-Specific Requirements

### Payment Processing & Financial Data

The product collects and routes payment data for a large volume of small transactions. This creates specific constraints:

- **PCI-DSS compliance:** Card data must never be stored or transmitted directly through the application server. All card entry must be handled via Stripe-hosted payment elements (Stripe.js / Stripe Elements). The application stores only Stripe payment intent IDs and customer IDs, not raw card data.
- **ACH and bank transfer:** ACH payments via Stripe require micro-deposit verification for new bank accounts. The UX must gracefully communicate 1-3 day verification wait times to customers.
- **Payout timing:** Owners expect funds to arrive within 2-3 business days of customer payment. Standard Stripe payout timing applies. The dashboard must display payout status separately from invoice paid status.
- **Stripe Connect or direct:** Decision required pre-build — Stripe Connect (platform model, app takes a fee) vs. direct Stripe integration (each business owner has their own Stripe account). Connect allows the platform to earn payment revenue in V3; direct is simpler for MVP. MVP defaults to direct Stripe account per owner.

### SMS Delivery Compliance

- **TCPA compliance:** Customers must have given consent to receive SMS messages from the business. The invoice delivery text constitutes commercial messaging. The opt-in method for the MVP: the customer's phone number is entered by the owner at invoice send time; delivery of the invoice text constitutes implicit consent for invoice-related communication. Reminder messages must include an opt-out mechanism ("Reply STOP to stop reminders").
- **Carrier filtering:** Messages containing "payment," "invoice," and links are frequently filtered by carrier spam detection. SMS must be sent via an A2P 10DLC registered number (Twilio or similar) to minimize filtering. The business owner's business name must appear in the message body, not just the sender ID.
- **10DLC registration:** The platform must register its messaging use case with 10DLC prior to launch. This takes 2-4 weeks and must be factored into launch timeline.

### AI Processing

- **Photo input:** AI image analysis must handle varied lighting, photo angles, and photo quality typical of a phone camera at a job site. The AI extracts job type signals (cleaning supplies visible, pressure washer, garden tools, etc.) to suggest the correct pricing template.
- **Voice note transcription:** Voice notes are transcribed (Whisper or equivalent), then parsed for job type, duration mentions ("two and a half hours"), material mentions ("extra product," "one bag of debris"), and contextual modifiers that affect pricing.
- **Template grounding:** AI-generated quotes must be grounded in the owner's saved templates — the AI applies the owner's pricing logic, not a generic estimate. This is non-negotiable: hallucinated pricing destroys trust in the first use.
- **Offline resilience:** Job site conditions include poor cellular connectivity. The app must allow photo capture and note recording offline, queuing the AI generation request until connectivity is restored.

---

## Innovation & Novel Patterns

### Detected Innovation Areas

**AI photo/voice → professional invoice in under 60 seconds** is a genuine first for the micro-operator market. The pattern — multi-modal input (photos + voice) → structured business document (invoice) using owner-grounded pricing templates — has not been productized for this segment. QuoteIQ, OptimizeIt, and CostSnap solve AI quoting only, not the full invoice → collect cycle, and none use voice + photo combined.

**Relationship-aware graduated payment reminders** — most AR automation tools use generic tone escalation. The three-stage sequence (friendly → firm → final) with specific cadence (Day 3/7/14) is designed around the interpersonal dynamics of service businesses: owners know their customers, cannot afford to alienate referral sources, but also cannot afford to write off 10-15% of annual revenue. The tone, timing, and channel combination (SMS + email) for this specific segment is novel in the market.

### Validation Approach

The critical assumption to validate in beta: **does the AI produce invoices accurate enough that owners send them without significant edits?** If owners spend more than 2 minutes editing the AI output, the magic is broken. Beta metric: % of invoices sent with 0-1 edits. Target: ≥ 80%.

Secondary validation: **does the reminder sequence collect meaningfully more revenue than self-managed reminders?** This requires comparing collection rates pre/post for beta users who have history with manual follow-up.

### Risk Mitigation

**AI quality risk:** Mitigate by grounding all AI output in owner-defined pricing templates. The AI fills in a template, not a blank invoice. Even if AI image classification is imperfect, the owner's template structure limits the blast radius of errors.

**SMS deliverability risk:** Mitigate by pre-registering for 10DLC A2P messaging and designing messages to pass carrier filters (no link-only messages, business name included, opt-out present).

**Competitive response risk (Jobber/HCP):** The 12-18 month competitive window is real but bounded. The mitigation is building brand loyalty and switching costs (job history, profitability data, payment data) in the micro-operator segment before incumbents add AI quoting to entry plans.

---

## SaaS B2B Specific Requirements

### Multi-Tenancy

- Each service business owner (account) operates in complete isolation — job records, customer contacts, invoice history, and payment data are strictly scoped per account.
- Up to 3 users per Team plan account (MVP). All users on an account share the same job and customer data, but activity is logged per user (sent by: Maria / sent by: employee).
- No cross-account data visibility under any circumstances.

### Authentication

- Mobile-first auth: phone number OTP or email magic link on first login. No password required for MVP (reduces friction for non-technical users).
- Persistent session on mobile device — owners should not need to log in repeatedly.
- Account recovery via email or phone number.

### Subscription & Billing

- Stripe Billing for subscription management (Solo $39/month, Team $79/month).
- LTD (Lifetime Deal) plan type: one-time payment, permanent access to Solo feature set. LTD buyers have a flag in account metadata; they never receive subscription billing.
- Job volume limits enforced by plan (Solo: 50 jobs/month, Team: 150 jobs/month). At limit, owner receives in-app warning and upgrade prompt. Jobs are not silently dropped.
- Stripe Customer Portal for self-service plan changes, payment method updates, and cancellation.

### Integration Requirements

**MVP integrations (required):**
- **Stripe** — payment processing, subscription billing, payout management
- **Twilio (or equivalent)** — SMS delivery for invoices and reminders, 10DLC registration
- **SendGrid (or equivalent)** — Email delivery for invoices and reminders
- **OpenAI / Whisper** — Voice note transcription
- **Vision AI (OpenAI Vision or Google Vision)** — Job type detection from photos

**Post-MVP integrations:**
- QuickBooks Online — job and payment sync
- Wave Accounting — CSV export (MVP stop-gap)
- Google Calendar — job scheduling hooks (V2)
- WhatsApp Business API — invoice delivery channel (V2)

### RBAC

MVP has two roles:
- **Owner** — full access to all features, billing, account settings, template management
- **Team Member** — can create jobs, send invoices, view own job history. Cannot access billing, cannot delete records, cannot change templates.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Workflow replacement MVP — the product must replace the owner's entire existing admin workflow (Notes app + Square/Invoice2go + reminder texts) in a single session. If it requires running any existing tool alongside it, it has not achieved the aha moment.

**Resource Requirements:** 1-2 engineers (full-stack), 1 designer (mobile-first), API integrations budget (Stripe, Twilio, OpenAI). Target MVP build time: 10-14 weeks.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Job completion → AI invoice → SMS send → customer pays (Maria journey)
- Overdue invoice → auto-reminder sequence (Marcus journey)
- Dashboard → profitability review → template update (Tom journey)

**Must-Have Capabilities:**
- Photo + voice input → AI invoice generation (using owner pricing templates)
- Invoice send via SMS + email with Stripe payment link
- Branded mobile payment page (no customer account required)
- Apple Pay / Google Pay on payment page
- 3-stage graduated reminder sequence (Day 3/7/14, SMS + email)
- Reminder pause/cancel per invoice
- Reminder delivery status (sent/delivered/opened)
- Per-job profitability dashboard (revenue, labor cost, materials cost, gross margin)
- Service pricing templates (up to 10 per account for MVP)
- Business profile setup (logo, name, default service area)
- Stripe account connection for payout
- Plan management (Solo, Team, LTD) via Stripe Billing
- Push notifications for payment received

### Post-MVP Features (Phase 2 — Growth)

- Quote-before-job approval workflow (customer Accept/Decline on quote)
- Recurring job auto-invoicing (weekly/biweekly maintenance contracts)
- QuickBooks sync
- Review request automation (post-payment text with Google review link)
- Late fee automation (configurable, Day 7 or Day 14)
- WhatsApp invoice delivery
- Multi-user role separation (Owner vs. Team Member)
- Advanced job search and filtering

### Phase 3 — Expansion

- Stripe Connect (platform-level payment revenue, 2.5-3% per transaction)
- Voice-first interface ("Hey [App], invoice the Thompson job...")
- Job costing from supplier receipt photos
- Vertical-specific deep templates (HVAC, pool service, handyman)
- API access for third-party integrations

### Risk Mitigation Strategy

**Technical Risks:** AI quote quality is the highest technical risk. Mitigation: template-grounding means the AI fills in a structured template, not a free-form invoice. Fallback: if AI confidence is below threshold, pre-fill template with defaults and prompt owner to edit — still faster than starting from scratch.

**Market Risks:** Biggest market risk is adoption friction for non-technical solo operators. Mitigation: onboarding must complete in < 10 minutes with zero technical knowledge required. Phone number OTP auth (no passwords). Pre-built templates for 5 common service types at signup.

**Resource Risks:** If timeline compresses, the profitability dashboard is the least critical MVP feature — it can launch 4 weeks after core invoice/reminder features with a simple list view instead of full dashboard. Never compromise AI quote quality or reminder automation — these are the core differentiators.

---

## Functional Requirements

### Job Management

- FR1: Owner can create a new job record by capturing 1-5 photos from their phone camera or photo library
- FR2: Owner can record a voice note (up to 60 seconds) or type a text note describing a job
- FR3: System can generate an itemized draft invoice from job photos + note using the owner's pricing templates
- FR4: Owner can edit any line item, quantity, unit price, or total on a generated draft invoice before sending
- FR5: Owner can manually create a job and invoice without photos or voice input
- FR6: Owner can view a list of all jobs sorted by date, status (draft, sent, paid, overdue), and customer
- FR7: Owner can search and filter jobs by customer name, job type, date range, and payment status
- FR8: Owner can mark a job as paid manually (for cash or check payments received outside the app)

### Quoting & Invoicing

- FR9: Owner can send a generated invoice to a customer via SMS, email, or both simultaneously
- FR10: Owner can preview exactly what the customer will see before sending
- FR11: Customer can view a branded invoice page on their mobile browser without creating an account
- FR12: Customer can pay an invoice using credit card, debit card, ACH bank transfer, Apple Pay, or Google Pay
- FR13: Both owner and customer receive confirmation when payment is completed (push notification to owner, SMS receipt to customer)
- FR14: Owner can resend an invoice link manually at any time
- FR15: Owner can void or cancel an invoice that has not yet been paid
- FR16: Owner can apply a discount (dollar amount or percentage) to any invoice line item or total

### Payment Reminder Automation

- FR17: System automatically sends a Day 3 friendly reminder for every unpaid invoice
- FR18: System automatically sends a Day 7 firm reminder for every unpaid invoice not paid after the Day 3 reminder
- FR19: System automatically sends a Day 14 final notice for every unpaid invoice not paid after the Day 7 reminder
- FR20: Owner can pause or cancel the auto-reminder sequence for any individual invoice at any time
- FR21: Owner can view the status of each reminder (scheduled, sent, delivered, opened, failed) per invoice
- FR22: Owner can manually send a custom follow-up message for any invoice at any time
- FR23: Owner can set a customer as "do not remind" to suppress automatic reminders for that customer
- FR24: Day 14 final notice includes a "Flag for Collections" action that marks the invoice and notifies the owner for manual follow-up

### Profitability Tracking

- FR25: Owner can log estimated labor hours and materials cost for each job at time of creation or any time before job completion
- FR26: Owner can start and stop a simple in-app timer during job execution to record actual hours
- FR27: System calculates gross margin per job (revenue − labor cost − materials cost)
- FR28: Owner can view a profitability dashboard showing all jobs sorted by gross margin, filterable by job type, date range, and customer
- FR29: Owner can view aggregate profitability metrics by job type (average margin, best-performing types, worst-performing types)
- FR30: Owner can view a monthly summary of revenue, costs, and gross profit

### Service Pricing Templates

- FR31: Owner can create a pricing template for a job type, specifying a base price, line items, and optional per-unit pricing (e.g., $0.08/sq ft above 1,500 sq ft)
- FR32: Owner can edit any template at any time; changes apply to future invoices only, not past invoices
- FR33: System automatically suggests the most likely template when a job is created, based on photo and voice note analysis
- FR34: Owner can override the suggested template and select any saved template before generating the invoice
- FR35: Owner can duplicate a template to create a variation without affecting the original

### Business Profile & Settings

- FR36: Owner can set up business profile including business name, logo (image upload), and default service area/city
- FR37: Owner can connect a Stripe account to enable payment collection and payouts
- FR38: Owner can configure their default invoice payment terms (due on receipt, Net 7, Net 15, Net 30)
- FR39: Owner can configure their default reminder schedule (enable/disable each stage, adjust Day 3/7/14 timing)
- FR40: Owner can add up to 3 team members (Team plan) who can create jobs and send invoices under the same account

### Customer Management

- FR41: Owner can save customer contact information (name, phone, email, address) for quick reuse across jobs
- FR42: System automatically creates or updates a customer record when an invoice is sent to a new contact
- FR43: Owner can view a customer's full invoice and payment history from the customer profile
- FR44: Customer can opt out of SMS reminders by replying STOP, which is logged and suppresses future reminders for that customer

### Reporting & Export

- FR45: Owner can export job and payment history as a CSV for a specified date range
- FR46: Owner can view a real-time summary of outstanding invoices (total amount owed, number of invoices, oldest invoice age)

---

## Non-Functional Requirements

### Performance

- AI invoice generation (photo + voice → draft invoice) completes within 10 seconds for a standard 3-photo + 60-second voice note submission under normal network conditions
- Invoice SMS delivery initiates within 5 seconds of owner tapping Send
- Payment page loads in < 3 seconds on a 4G connection (the target customer pays from their phone)
- Dashboard and job list views render within 2 seconds for accounts with up to 500 jobs
- App launch to first interactive screen in < 2 seconds on a 2-year-old mid-range Android device

### Security

- All card payment data handled exclusively through Stripe-hosted elements; no raw card data ever touches the application server
- All data transmitted over TLS 1.2+; all data at rest encrypted (AES-256 or platform equivalent)
- Authentication tokens expire after 30 days of inactivity; re-authentication required
- Multi-tenant isolation enforced at the database query layer — no row-level data accessible across accounts
- Payout and billing actions require owner authentication; team members cannot access financial settings
- Payment attempt logs and reminder send logs are immutable (write-once)
- GDPR compliance for EU users: data deletion on account cancellation within 30 days; data export available on request

### Scalability

- MVP infrastructure must support 0-1,000 concurrent active accounts without architecture changes
- Reminder queue system must process up to 10,000 scheduled reminders per day without backlog
- Photo upload pipeline must handle 5MB+ images without timeout (compress client-side before upload)
- Architecture must support adding new regions (EU, UK, AUS) for Stripe and phone number provisioning without core refactor

### Reliability

- Invoice send and payment collection flows: 99.5% uptime target
- Reminder sends must be idempotent — duplicate sends for the same invoice/stage must be prevented even if the queue processes a task twice
- All failed SMS/email deliveries must be surfaced to the owner in the reminder status view
- Job records and invoice data must be durable — no data loss on server restart or failed request

### Accessibility

- Payment page (customer-facing) must meet WCAG 2.1 AA standards — this serves the general public, including users with visual impairments
- Mobile app must support system font size settings (iOS Dynamic Type, Android text size) for owner-facing screens
- Color palette must pass WCAG contrast minimums for both light and dark system themes

### Integration Reliability

- Stripe payment processing failures must surface a clear, specific error to both the customer (on payment page) and the owner (push notification + dashboard flag)
- SMS delivery failures (carrier rejection, invalid number) must be surfaced to the owner within 60 seconds of send attempt
- OpenAI API failures must degrade gracefully: if AI generation fails, the app pre-fills the invoice with the most likely template and prompts the owner to complete manually — no blank invoice shown
