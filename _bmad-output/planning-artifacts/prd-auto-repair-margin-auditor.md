---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/auto-repair-margin-auditor.md
  - _bmad-output/planning-artifacts/research-report-market-auto-repair-margin-auditor.md
  - _bmad-output/planning-artifacts/product-brief-auto-repair-margin-auditor.md
workflowType: 'prd'
classification:
  projectType: saas_web_app
  domain: vertical_software
  complexity: medium
  projectContext: greenfield
date: '2026-12-11'
author: Root
project_name: 'MarginWatch — Auto Repair Shop Margin Auditor'
---

# Product Requirements Document - MarginWatch: Auto Repair Shop Margin Auditor

**Author:** Root
**Date:** 2026-12-11

## Executive Summary

270,000+ independent auto repair shops in the U.S. lose an estimated $40–70K per year to three chronic, invisible profit leaks — parts pricing gaps, unrecovered declined work, and labor efficiency mismatches. Every shop management platform (Tekmetric, Shopmonkey, Mitchell1, AutoLeap) handles invoicing and scheduling but exposes zero analytics on *why* margins are declining. The only standalone margin analysis product (WickedFile) costs $299/month and targets multi-location enterprise groups. No tool exists for the single-shop owner-operator below that price point.

**MarginWatch** is a read-only analytics add-on that connects to a shop's existing SMS via OAuth, pulls 90 days of repair order history, and surfaces the exact dollar amount being left on the table — across parts margin by category, declined work backlog by customer, and labor efficiency by job type — in a weekly email report and live dashboard. It does not replace existing software; it makes the data inside it actionable.

The core ROI story: a shop connects in under 30 minutes, the first weekly report shows real dollar amounts from their own historical data, and the tool pays for itself within the first week. Priced at $29–49/month or $59 LTD — a clear 10x gap below WickedFile and 100x below the cost of the problem it solves.

**Go-to-market:** Beta with 10–20 Tekmetric shops recruited from r/AutoShopOwners and Facebook "Auto Repair Shop Owners" groups, followed by AppSumo/PitchGround LTD launch at $59. PartsTech partnership (their 618-shop survey already validates the problem) provides a warm co-marketing channel at Month 4+.

**Target users:** Single-shop owner-operators (1–5 bays, $700K–$1.1M revenue) on modern cloud SMS platforms who know their margins are declining but lack any tool to show them where and why.

### What Makes This Special

**All-three-pillars coverage at a single-shop price.** No competitor combines parts margin analytics, declined work recovery, and labor efficiency in one product at under $50/month. WickedFile covers only parts at $299/month. Galagu (pilot) covers only declined work. Tekmetric's built-in Shop Index shows 4 aggregate metrics with no drill-down. MarginWatch is the first product to close all three leak vectors for the independent shop market.

**Read-only, no behavior change required.** Connection takes 20 minutes via OAuth. No new data entry, no workflow changes, no SMS replacement risk. The shop owner's existing data — already in Tekmetric or Shopmonkey — becomes the product. This eliminates the primary adoption barrier in the small business software market.

**Week-1 ROI.** The first report after connecting surfaces real leakage from 90 days of historical data already in the SMS. No accumulation period, no learning curve. The dollar amount in the subject line of the first Monday email report is the sales proof that retains the customer.

**LTD viable with immediate payback.** A $59 one-time purchase pays for itself in the first week of use if the shop acts on even one insight. This makes AppSumo the ideal acquisition channel — and means the ROI story is undeniable, not theoretical.

## Project Classification

- **Project Type:** SaaS Web App (browser-first; analytics dashboard + weekly email delivery)
- **Domain:** Vertical software (auto repair shop analytics add-on)
- **Complexity:** Medium — read-only OAuth integrations with two external SMS APIs, calculation engine for margin/efficiency metrics, scheduled email delivery, Stripe billing. No regulated data beyond standard business PII; payment processing via Stripe requires PCI-DSS compliance handling.
- **Project Context:** Greenfield — new standalone product, integrates with existing shop management software via API

## Success Criteria

### User Success

- **Time to first insight:** 90%+ of new users see populated dashboard data within 30 minutes of OAuth connection
- **Week-1 visible leakage:** 80%+ of beta users report seeing a dollar amount in their first report they did not know before
- **Declined work actioned:** 25%+ of paying subscribers action at least one declined-work customer per week within their first 30 days
- **Report habit formation:** A subscriber who opens at least 3 Monday reports in their first month churns at < 10% in month 3
- **Self-reported margin improvement:** 60%+ of active users at 90 days report a measurable improvement in at least one margin category
- **Aha moment defined:** User sees their parts margin by category with dollar-amount leakage surfaced on first dashboard load, without any configuration beyond OAuth connection

### Business Success

| Milestone | Target | Timing |
|---|---|---|
| Beta subscribers | 20 shops | Month 1–2 |
| AppSumo LTD launch | 100–500 LTD purchases at $59 | Month 3–4 |
| Monthly subscribers | 100 paying | Month 3 |
| MRR | $3,000–$5,000 | Month 3 |
| Monthly subscribers | 500 paying | Month 12 |
| MRR | $14,500–$20,000 | Month 12 |
| NPS | ≥ 50 | Month 6 |
| Monthly churn | < 5% | Month 3+ |
| G2/Capterra reviews | 15+ verified | Month 4 |

**Strategic objectives:**
- Secure Tekmetric API approval and go live before any competitive response
- Establish "auto repair shop margin auditor" and "declined work recovery software" search intent ownership
- Reach product-market fit signal (40%+ very disappointed in Sean Ellis test) by Month 4 with 50+ active users

### Technical Success

- **Dashboard load time:** Core dashboard (profit score + all three module cards) loads in < 3 seconds after OAuth data pull completes
- **Data pull completion:** 90-day historical data pull completes within 15 minutes for 95% of connected shops
- **Nightly sync reliability:** Nightly data refresh succeeds for 99%+ of connected shops without manual intervention
- **Calculation accuracy:** Margin calculations match shop-verified manual calculations within ±2% for 95%+ of validated test shops
- **Email delivery:** Weekly Monday reports deliver within 15 minutes of 8am local time for 99%+ of subscribers
- **Uptime:** 99.5% availability for dashboard and API data pull services
- **OAuth connection success rate:** 90%+ of Tekmetric and Shopmonkey OAuth connection attempts complete successfully on first try

### Measurable Outcomes

| Metric | Month 1 | Month 3 | Month 6 | Month 12 |
|---|---|---|---|---|
| Connected shops | 20 (beta) | 100 | 300 | 500+ |
| Weekly reports sent | 100 | 500 | 1,500 | 2,500+ |
| Avg. leakage surfaced per shop/week | — | $800+ | $1,200+ | $1,500+ |
| MRR | $0 (beta) | $3,000–$5,000 | $8,700–$14,700 | $14,500–$20,000 |
| NPS | — | 40+ | 50+ | 55+ |
| Monthly churn | — | < 5% | < 5% | < 3% |

## Product Scope

### MVP — Minimum Viable Product

The MVP delivers one precise outcome: *connect to your existing SMS → see your real margin leakage in dollars → know what to do this week*. Every feature must serve this outcome. Nothing ships in MVP unless it directly enables a shop owner to find and recover real money from their own data within 30 minutes of connecting.

**Core MVP capabilities:**

1. **SMS Integration (Tekmetric + Shopmonkey)** — Read-only OAuth 2.0 connection to both platforms; 90-day historical repair order pull on first connect; nightly incremental sync; connection health status visible in dashboard

2. **Parts Margin Analyzer** — Actual margin by part category (tires, brakes, oil, filters, belts, etc.) vs. configurable target margin per category; top 5 worst-margin categories with estimated monthly dollar leakage; 90-day trend per category

3. **Declined Work Dashboard** — All declined services from last 90 days with customer name, phone number, service description, estimated value, and days since decline; sorted by recovery value; manual "contacted" / "recovered" status tracking; total unrecovered backlog dollar value

4. **Labor Efficiency Overview** — Labor efficiency ratio for top 20 job types (billed hours vs. labor guide hours); top 5 job types where the shop consistently under-bills; estimated monthly dollar impact per job type

5. **Weekly Email Report** — Every Monday at 8am local time; subject line always includes a dollar amount; top 3 margin leaks of the week across all three vectors; one specific action per leak; direct link back to dashboard; CAN-SPAM compliant

6. **Shop Profit Score Dashboard** — Single-page dashboard with overall shop health score (0–100); three module cards (Parts Margin / Declined Work / Labor Efficiency) each with current status and top action; 90-day trend charts; last-updated timestamp

7. **Account Management & Billing** — Email/password or magic-link auth; single-location plan at $29/month or $59 LTD; Stripe integration; cancel anytime

### Growth Features (Phase 2, Months 4–8)

- Supplier-level margin comparison: "NAPA costs you 8% more margin on tires than CarQuest for the same parts"
- Mitchell1 CSV import path for shops on legacy desktop software
- AutoLeap OAuth integration
- Multi-location dashboard (2–4 shops per account; $49–69/month tier)
- Automated markup matrix suggestions: "Based on your last 90 days, here's an updated matrix to recover $1,200/month"
- In-app notification when a margin category crosses a configurable threshold

### Future Vision (Phase 3, Months 9+)

- Anonymous benchmarking: "Your tire margin (18%) is in the bottom quartile for shops your size in Texas"
- Regional and category benchmarks updated monthly from anonymized MarginWatch data
- Peer comparison reports: "Top 25% of similar shops earn 42% parts margin"
- PartsTech partner channel integration: surface MarginWatch recommendations inside PartsTech ordering flow
- Two-way write (not read-only): push updated markup matrices back to Tekmetric directly
- Expansion to fleet maintenance, truck repair, RV repair — same margin leak problem, different verticals
- White-label option for NAPA AutoCare or similar networks

## User Journeys

### Journey 1: Mike — Owner-Operator, First Monday Report

**Opening Scene:** Mike (51) owns a 4-bay shop in suburban Ohio. Revenue ~$920K/year. He's been on Tekmetric for 3 years at $299/month. He checks QuickBooks monthly and his accountant keeps sending the same message: "Net margin is down again — you need to look at parts costs." Mike knows something is off but QuickBooks shows him a lump sum, Tekmetric shows him total invoiced, and neither shows him *where* the bleeding is happening. He runs his markup matrix off a spreadsheet he built in 2021 and hasn't updated since NAPA raised prices twice. A post in the "Auto Repair Shop Owners" Facebook group catches his eye: "Found $2,800 in margin leaks last month using this tool — anyone else tried it?"

**Rising Action:** Mike clicks through to MarginWatch at 9pm. The landing page leads with "Connect to Tekmetric in 20 minutes. First report shows you exactly what you left on the table last week." He signs up with his email, clicks "Connect Tekmetric," and goes through OAuth. The confirmation screen says: "Pulling 90 days of your repair history. We'll email you when your dashboard is ready — usually about 15 minutes." He gets the email at 9:22pm. Opens the dashboard on his phone.

**Climax:** The dashboard shows his Shop Profit Score: 61/100. The Parts Margin module is flagged red: "Tire margin: 17.4% vs. your 35% target. Estimated monthly leakage: $1,890." He taps into the detail: 23 tire repair orders in the last 30 days, all losing 17–19% margin. The module shows his top 5 worst-margin categories — tires is #1, followed by oil (27.2% vs. 35%), filters (22.1% vs. 35%). The Declined Work module shows 47 declined services worth $8,340 in unrecovered value from the last 60 days. He recognizes 8 of the customer names.

That Monday morning — without waiting for the weekly report — Mike calls a customer whose brake job was declined 11 days ago and books them in. Then he opens Tekmetric and updates his tire markup matrix. He texts his accountant a screenshot.

**Resolution:** The following Monday's email arrives: subject line "You left $2,140 on the table last week — here's where." Mike opens it at 7am before his techs arrive. He reads it like a newspaper. By month 3, he's opened every weekly report and his tire margin is 29% — still not at target, but he's recovering $900/month that was invisible to him before.

**Capabilities revealed:** Tekmetric OAuth connection, 90-day historical data pull, parts margin by category vs. target, top 5 worst-margin categories with dollar leakage, declined work backlog with customer names and phone numbers, dashboard on first login, Monday email report with dollar-amount subject line

---

### Journey 2: Sara — Service Advisor, Daily Declined Work Management

**Opening Scene:** Sara (34) manages the front desk at a 3-bay shop where the owner runs the service bay. She's the only customer-facing person. Declined work follow-up is "her job" but in practice it means a sticky note on her monitor that she updates when she remembers. She estimates she tracks maybe 20% of declined services in any consistent way. The owner mentioned MarginWatch at their monthly check-in; he set it up last week and told her "just use the declined work dashboard."

**Rising Action:** Sara opens MarginWatch on her desktop Monday morning. The Declined Work module shows 31 customers with declined services in the last 30 days, sorted by value. The top declined customer declined a $1,100 transmission flush 18 days ago. His phone number is right there. She calls him during a quiet 20 minutes at 10am. He books in for Thursday.

She works through 6 customers over the morning — calls 4 (2 no-answer), gets 2 bookings. She marks each as "contacted" in the dashboard. She sets a personal goal: call 5 customers per week from the list.

**Climax:** End of month. She shows the owner: 8 recovered services this month totaling $4,200, all from customers in the declined work list. She hasn't changed anything else about how she works — she just has the list in a usable form with phone numbers, sorted by what's worth calling first.

**Resolution:** The owner sends a referral to a peer: "My service advisor recovered $4,200 in one month just from having the declined work list organized. Total effort: 20 minutes a day."

**Capabilities revealed:** Declined work dashboard (sorted by recovery value, customer name, phone, service, days since decline), manual "contacted" and "recovered" status tracking, 30/60/90 day filter, total unrecovered value display

---

### Journey 3: Mike — Edge Case, Verifying Data Accuracy

**Opening Scene:** Mike's first MarginWatch dashboard shows his overall Shop Profit Score at 61/100. The parts margin calculation shows tire margin at 17.4%. This is different from the number Mike calculated manually last quarter (he estimated ~25%). He's skeptical. If the data is wrong, the whole tool is worthless.

**Rising Action:** Mike goes into the Parts Margin detail view and finds the breakdown: 23 tire repair orders, $8,340 in parts cost, $9,792 in parts revenue, 17.4% margin. He opens Tekmetric and spot-checks 5 of those orders manually. The math matches — but he realizes the discrepancy with his earlier mental estimate was because he was calculating off suggested retail price, not actual cost. His NAPA account has a commercial discount structure that reduces his actual purchase cost but his matrix never accounted for it correctly.

He emails MarginWatch support: "Can you show me how the margin is calculated?" Response arrives in 2 hours with a brief explanation and a link to the calculation methodology in the help docs. His concern is resolved and his trust in the data increases — the tool caught something his mental math had wrong for 2 years.

**Resolution:** Mike goes from skeptic to advocate. At the next Facebook group thread: "The numbers looked weird at first but they're more accurate than what I was calculating in my head. It caught a markup matrix error I'd been carrying for 2 years."

**Capabilities revealed:** Drill-down from module card to individual repair order level, calculation methodology transparency, human email support with < 4-hour response time, help documentation for margin calculation methodology

---

### Journey 4: Carlos — Multi-Shop Operator, Upgrade Path

**Opening Scene:** Carlos (47) owns 3 Tekmetric shops. He has an office manager who reviews financials weekly, but she works from QuickBooks and has no visibility into which shop is leaking margin on which category. Carlos sets up MarginWatch after seeing Mike's Facebook post. He tries to connect all 3 shops but the signup only allows one location.

**Rising Action:** Carlos connects his highest-revenue shop and within a week is using the Monday report to identify patterns. He emails support asking about multi-location support. Response: "Multi-location support is on our roadmap for Q2 — if you're interested in the beta, reply here." He replies.

**Climax:** The consolidated view in Phase 2 shows Carlos that Shop #2 has tire margin 8 points lower than shops #1 and #3 — a supplier pricing issue he wouldn't have caught otherwise. Shop #1's declined work backlog is 60% higher than the other two, suggesting a service advisor follow-up problem.

**Resolution:** Carlos becomes the prototype for the multi-location plan at $49–69/month, paying $49/month for 3 locations and crediting MarginWatch with identifying a supplier pricing discrepancy worth $2,200/month.

**Capabilities revealed:** Single-location MVP limitation acknowledged, multi-location interest-capture flow for waitlist, upgrade path to Phase 2 multi-location dashboard

---

### Journey Requirements Summary

| Journey | Key Capabilities Revealed |
|---|---|
| Mike (owner, first report) | Tekmetric OAuth, 90-day data pull, parts margin by category, declined work list with phone numbers, Monday email report |
| Sara (service advisor, daily use) | Declined work dashboard with sorting/filtering, manual status tracking (contacted/recovered), recovery value totals |
| Mike (edge case, data trust) | Drill-down to RO level, calculation transparency, human support, help documentation |
| Carlos (multi-shop, upgrade path) | Single-location limitation, waitlist capture, Phase 2 multi-location roadmap |

## Innovation & Novel Patterns

### Detected Innovation Areas

**1. First standalone margin auditor for the independent auto repair market**
No product exists that combines parts margin analytics, declined work recovery, and labor efficiency in a standalone add-on at a single-shop price point. The concept of "read-only analytics as a service on top of existing vertical SMS" is novel in this market. Tekmetric, Shopmonkey, and WickedFile all require their own data silos. MarginWatch is the first to treat the shop's existing data as a product asset — without requiring them to switch software.

**2. Week-1 ROI from historical data**
Most SaaS tools require an accumulation period before showing value ("come back in 30 days"). MarginWatch surfaces dollar amounts from the first day using 90 days of data already in the SMS. The historical data pull is the core innovation in the onboarding: the value isn't in the tool's future behavior, it's in the shop's existing data being analyzed for the first time.

**3. Anonymized benchmarking as a Phase 3 network effect moat**
Once 200+ shops connect, the aggregate anonymized dataset becomes a benchmarking asset that no single-shop tool or first-mover competitor can replicate quickly. "Your tire margin is in the bottom quartile for shops your size in Texas" is a Phase 3 feature — but its value depends on data volume that must be accumulated during Phase 1 and 2. This creates a compounding moat that strengthens with every new shop connection.

### Market Context

The adjacent proof of concept: Galagu (declined work only, pilot stage) validated that shop owners will pay for a single-vector decline recovery tool. MarginWatch covers all three vectors. PartsTech's own published survey data (618 shops, 2026) confirms the problem: $40–70K/year in avoidable margin leakage per independent shop. The market is validated; the product gap is validated; no well-funded competitor has moved to close it.

### Validation Approach

- 3+ beta shops manually verify that MarginWatch's calculated margins match what they can confirm in their own records before AppSumo launch
- Week-1 ROI story validated by beta cohort self-reporting a dollar amount found that they did not know before
- Product-market fit validated via Sean Ellis test at 50+ users by Month 4

### Risk Mitigation

- **Tekmetric API access risk:** If Tekmetric API approval is delayed or restricted, Shopmonkey integration launches first; a CSV import path for Tekmetric is built as fallback for shops that can export manually
- **Competitive response:** Tekmetric could add margin analytics natively; mitigate by moving fast (AppSumo launch within 90 days), building community trust before competitive response, and deepening the multi-vector analytics before Tekmetric responds with a single-vector feature

## SaaS Web App Specific Requirements

### Platform and Access

- Browser-first application with full functionality on Chrome, Firefox, Safari, and Edge (latest 2 versions)
- Responsive layout for desktop-primary use (shop owners check dashboards on desktop or laptop; mobile is secondary)
- No native mobile app in MVP — responsive web sufficient; shop owners review weekly reports primarily on desktop
- Dashboard and email report both render correctly on mobile viewport for email-driven access patterns

### Authentication & Accounts

- Email/password authentication with magic-link alternative (no password required option)
- Google OAuth as optional login for shop owners
- Single-shop account: one MarginWatch account connects to one SMS shop account in MVP
- One user per account in MVP (owner-only access); service advisor access is Phase 2
- Password reset via email link

### SMS OAuth Integration Architecture

- Tekmetric OAuth 2.0: read-only scope; connects to Tekmetric API v3; pulls repair orders, parts line items, and labor records
- Shopmonkey OAuth 2.0: read-only scope; pulls equivalent repair order, parts, and labor data
- OAuth tokens stored encrypted; refresh tokens handled automatically to prevent connection expiry
- Connection status displayed in dashboard header: "Connected to Tekmetric · Last synced 2 hours ago"
- Manual re-sync trigger available from dashboard if automatic nightly sync missed

### Onboarding Flow

- Step 1: Sign up (email or Google OAuth)
- Step 2: Select SMS platform (Tekmetric or Shopmonkey)
- Step 3: OAuth authorization (opens SMS provider's auth page, user grants read-only access)
- Step 4: Confirmation screen with estimated data pull time ("~15 minutes")
- Step 5: Email notification when dashboard is ready ("Your first MarginWatch report is ready")
- No additional configuration required before first insight — target margin percentages default to industry benchmarks and are configurable after first login

### Billing & Subscription

- Stripe Checkout for both subscription ($29/month, $49/month multi-location Phase 2) and one-time LTD ($59)
- LTD customers: lifetime access to single-location plan features; excludes multi-location Phase 2 features unless purchased separately
- 14-day free trial for subscription plan (no credit card required during trial)
- Cancel anytime from account settings; access continues until end of paid period
- Plan limits enforced: trial expires after 14 days or 3 weekly reports (whichever first)

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**Approach:** Revenue MVP with immediate, undeniable ROI. The shop must see real dollar amounts from their own data before they evaluate any other aspect of the product. The dashboard is not the product — the first Monday morning email report subject line ("You left $2,140 on the table last week") is the product. Everything in MVP exists to make that moment happen reliably for every new subscriber within 30 minutes of connecting.

**Resource profile:** Small team (1–2 developers). React/Next.js frontend, Node.js or Python backend, PostgreSQL, Stripe for billing, SendGrid for email delivery, Tekmetric API and Shopmonkey API for data. Build timeline: 2–3 weeks MVP, 4–5 weeks to AppSumo launch readiness.

### MVP Feature Set (Phase 1)

**Core user journey supported:**
- Shop owner: Connect SMS via OAuth → 90-day data pull → View dashboard → Receive Monday report → Call declined customer or update markup matrix

**Must-have capabilities:**
1. Tekmetric read-only OAuth connection and 90-day historical data pull
2. Shopmonkey read-only OAuth connection and 90-day historical data pull
3. Nightly incremental sync for all connected shops
4. Parts margin calculation by category vs. configurable target margin
5. Top 5 worst-margin categories with estimated monthly dollar leakage
6. 90-day trend chart per parts category
7. Declined work list (last 90 days) with customer name, phone, service, value, days since decline
8. Declined work sorted by recovery value; filterable by 30/60/90-day window
9. Manual "contacted" / "recovered" status per declined service
10. Unrecovered backlog total dollar value
11. Labor efficiency ratio for top 20 job types vs. labor guide benchmarks
12. Top 5 under-billed job types with estimated monthly dollar impact
13. Shop Profit Score (0–100) aggregating all three vectors
14. Three module cards on dashboard (Parts Margin, Declined Work, Labor Efficiency)
15. Weekly Monday report email with dollar-amount subject line and top 3 leaks
16. Email/password auth with magic-link alternative
17. Google OAuth login
18. Stripe billing (monthly subscription + LTD one-time)
19. 14-day free trial (no credit card required)
20. Account settings: target margin per category (configurable), SMS connection management, billing

### Post-MVP Features (Phase 2, Months 4–8)

- Supplier-level margin comparison (requires PartsTech API or manual supplier price upload)
- Mitchell1 CSV import path for legacy desktop software shops
- AutoLeap OAuth integration
- Multi-location dashboard (2–4 shops per account; $49–69/month tier)
- Service advisor sub-account (read-only declined work dashboard access)
- Automated markup matrix suggestions with one-click apply
- In-app alert when margin category crosses configurable threshold
- Monthly margin trend report (longer time window analysis)

### Phase 3 (Months 9+)

- Anonymous shop benchmarking by region, shop size, and category
- Peer comparison reports ("Top 25% of shops your size earn 42% parts margin")
- PartsTech partner channel integration
- Two-way write: push updated markup matrices back to Tekmetric
- Expansion to fleet maintenance, truck repair, RV repair verticals
- White-label offering for buying groups (NAPA AutoCare, etc.)

### Risk Mitigation

**API access risk:** Tekmetric and Shopmonkey API access requires approval. Mitigate by applying immediately on project start, building against sandbox/test accounts, and having a CSV import fallback path that ships in MVP for shops that can export repair order data manually.

**Data accuracy risk:** Shops will reject the product if calculations don't match their own records. Mitigate with a 3-shop manual verification sprint before AppSumo launch, transparent calculation methodology documentation, and RO-level drill-down so users can verify any number.

**Adoption risk:** Shop owners are skeptical of "another software." Mitigate with strict read-only positioning (no data entry, no SMS replacement), free trial with no credit card, and beta testimonials with real dollar amounts in AppSumo launch copy.

**Market risk:** Tekmetric or Shopmonkey could add margin analytics. Mitigate with speed (AppSumo launch within 90 days), multi-platform coverage (Tekmetric + Shopmonkey simultaneously), and Phase 3 benchmarking moat that requires data volume they don't have.

## Functional Requirements

### SMS Integration & Data Sync

- FR1: Users can connect their Tekmetric account via read-only OAuth 2.0 authorization from within MarginWatch
- FR2: Users can connect their Shopmonkey account via read-only OAuth 2.0 authorization from within MarginWatch
- FR3: The system automatically pulls 90 days of repair orders, parts line items, and labor records upon first successful OAuth connection
- FR4: The system performs a nightly incremental sync to pull new repair orders, parts, and labor data added since the last sync
- FR5: Users can view the connection status of their SMS integration including platform name, last sync timestamp, and sync health indicator
- FR6: Users can manually trigger a data re-sync from the dashboard if the automatic nightly sync failed
- FR7: The system sends an email notification to the user when the initial 90-day data pull completes and the dashboard is ready
- FR8: Users can disconnect their SMS integration from account settings, which removes stored OAuth tokens and stops future syncs
- FR9: Users can reconnect a disconnected SMS integration without losing historical calculation data already stored in MarginWatch

### Parts Margin Analysis

- FR10: The system calculates actual gross margin percentage per parts category (tires, brakes, oil, filters, belts, electrical, cooling, steering, and "other") from repair order parts line items
- FR11: Users can set a target margin percentage per parts category; defaults pre-populated with industry benchmarks (35% for most categories) on first login
- FR12: The system displays the top 5 worst-performing parts categories ranked by monthly dollar leakage (gap between actual margin and target margin applied to actual sales volume)
- FR13: The system displays the estimated monthly dollar leakage for each parts category as (target margin - actual margin) × monthly parts revenue for that category
- FR14: Users can view a 90-day trend chart showing actual margin percentage per week for each parts category
- FR15: Users can drill down from a parts category into the individual repair orders contributing to that category's margin calculation
- FR16: The system displays the number of repair orders and total parts revenue used in each category calculation
- FR17: Users can update target margin percentages for any category and the dashboard recalculates leakage estimates immediately using the new targets

### Declined Work Dashboard

- FR18: The system maintains a list of all declined recommended services from repair orders in the last 90 days
- FR19: The declined work list displays: customer name, customer phone number, declined service description, estimated service value, date of decline, and days elapsed since decline
- FR20: Users can sort the declined work list by estimated service value (highest first), date of decline (most recent first), or days elapsed
- FR21: Users can filter the declined work list to show declines from the last 30, 60, or 90 days
- FR22: Users can mark any declined service as "contacted" with a timestamp recorded
- FR23: Users can mark any declined service as "recovered" with a timestamp recorded; recovered services are removed from the active backlog count
- FR24: The dashboard displays the total unrecovered declined work backlog value (sum of all estimated values for services not marked recovered)
- FR25: Users can search the declined work list by customer name or phone number
- FR26: The system displays how many declined service entries exist per customer to identify repeat decliners

### Labor Efficiency Analysis

- FR27: The system calculates average billed hours per job type for the top 20 job types by frequency in the shop's repair order history
- FR28: The system compares each job type's average billed hours against labor guide benchmarks for that operation
- FR29: The system displays the top 5 job types where the shop consistently bills fewer hours than the labor guide benchmark, ranked by estimated monthly dollar impact
- FR30: The estimated monthly dollar impact for each under-billed job type is calculated as (labor guide hours - actual billed hours) × shop labor rate × monthly job frequency
- FR31: Users can view the number of repair orders, average billed hours, labor guide hours, and estimated monthly impact for each of the top 20 job types
- FR32: Users can view the shop's labor rate used in labor efficiency calculations and update it from account settings if it differs from the SMS record

### Shop Profit Score & Dashboard

- FR33: The system calculates a Shop Profit Score (0–100) as a weighted composite of parts margin performance, declined work recovery rate, and labor efficiency ratio
- FR34: The dashboard displays the Shop Profit Score prominently with a color-coded indicator (red < 50, yellow 50–74, green 75+)
- FR35: The dashboard presents three module cards — Parts Margin, Declined Work, Labor Efficiency — each showing current status, the top action item, and the estimated monthly dollar impact of that action
- FR36: Each module card links to the full detail view for that analysis vector
- FR37: The dashboard displays a "last updated" timestamp showing when the most recent data sync completed
- FR38: The dashboard displays a 90-day trend chart for the overall Shop Profit Score

### Weekly Email Report

- FR39: The system sends a weekly email report to each paying subscriber every Monday at 8am local time (based on shop's configured timezone)
- FR40: Every weekly report subject line includes a dollar amount in the format: "You left $[X] on the table last week — here's where"
- FR41: The weekly report body contains the top 3 margin leaks by estimated dollar impact for the past 7 days, one specific recommended action per leak, and a link to the full dashboard
- FR42: The weekly report identifies which of the three vectors (parts margin, declined work, labor efficiency) each leak belongs to
- FR43: Users can configure the email address(es) that receive the weekly report (supports one primary email and one additional email, e.g., service advisor)
- FR44: The weekly report email includes an unsubscribe link that disables email delivery without cancelling the subscription
- FR45: Users can re-enable weekly email delivery from account settings after unsubscribing

### Account Management & Billing

- FR46: Users can sign up with an email address and password
- FR47: Users can sign up or log in using Google OAuth
- FR48: Users can request a magic link (passwordless login) sent to their email address
- FR49: The system enforces a 14-day free trial period with full access to all MVP features; no credit card required during trial
- FR50: Users can subscribe to the monthly plan ($29/month for one location) via Stripe Checkout
- FR51: Users can purchase the lifetime deal ($59 one-time) via Stripe Checkout
- FR52: Users can view their current plan, billing status, next renewal date, and payment method from account settings
- FR53: Users can cancel their subscription from account settings; access continues until the end of the current paid period
- FR54: Users can configure their shop's timezone, used for weekly report scheduling and date calculations
- FR55: Users can configure their shop's default labor rate used in labor efficiency calculations
- FR56: Users can configure target margin percentages per parts category from account settings
- FR57: The system sends a trial expiration email 3 days before the free trial ends, prompting conversion to paid plan

## Non-Functional Requirements

### Performance

- Dashboard initial load (all three module cards populated): < 3 seconds for 95th percentile on standard broadband after first data pull completes
- 90-day historical data pull duration: < 15 minutes for 95% of shops (up to 10,000 repair orders)
- Nightly incremental sync: < 5 minutes per shop for shops with up to 50 new repair orders per day
- Declined work list load with up to 500 entries: < 1 second
- Weekly report email delivered within 15 minutes of 8am local time for 99% of subscribers
- Dashboard recalculation after target margin update: < 2 seconds

### Security

- OAuth tokens stored encrypted at rest using AES-256
- All data transmission over HTTPS/TLS 1.2+
- No repair order financial data stored in browser local storage or cookies; session tokens only
- Stripe handles all payment data; MarginWatch stores no raw card numbers or bank details (PCI-DSS SAQ A compliance via Stripe)
- API keys and OAuth client secrets stored in environment variables, never in codebase
- User passwords hashed using bcrypt with cost factor ≥ 12
- Magic link tokens expire after 15 minutes of generation
- Rate limiting on login and magic link endpoints: max 10 attempts per IP per hour

### Reliability

- 99.5% monthly uptime for dashboard and API endpoints, measured by third-party uptime monitoring
- Nightly sync failures trigger an internal alert within 1 hour; retried automatically before the next scheduled sync
- If nightly sync fails for a shop for 3 consecutive nights, the shop owner receives an email notification with instructions to reconnect
- Weekly report delivery failures retried up to 3 times before logging as a permanent failure; failed deliveries surfaced in internal monitoring dashboard

### Scalability

- Architecture supports up to 5,000 connected shops without infrastructure changes (horizontal scaling via containerization)
- Nightly sync jobs processed in a queue to handle concurrent shop syncs without API rate limit collisions on Tekmetric or Shopmonkey
- Database queries for dashboard calculations use indexed repair order and parts tables capable of handling 500,000+ repair orders per shop without query degradation

### Integration Reliability

- Tekmetric API: requests retried up to 3 times with exponential backoff on 5xx errors; Tekmetric API rate limits respected with per-shop token bucket management
- Shopmonkey API: same retry and rate limit policy as Tekmetric
- Stripe webhooks: idempotency keys used for all subscription events; duplicate webhook delivery handled gracefully
- SendGrid email delivery: webhook-based delivery tracking for open/click rates; bounced email addresses flagged to prevent repeated failed delivery attempts
