---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments:
  - ideas/shortlisted/auto-repair-margin-auditor.md
  - _bmad-output/planning-artifacts/research-report-market-auto-repair-margin-auditor.md
date: 2026-12-11
author: Root
workflowType: product-brief
research_topic: auto-repair-margin-auditor
---

# Product Brief: MarginWatch — Auto Repair Shop Margin Auditor

---

## Executive Summary

MarginWatch is a standalone margin analytics add-on for independent auto repair shops. It connects to a shop's existing shop management system (Tekmetric or Shopmonkey) via read-only OAuth, then surfaces the $40–70K per year in avoidable profit leakage hiding across three vectors — parts pricing gaps, declined work backlogs, and labor efficiency mismatches — without asking shops to change their workflow or replace their existing software.

The core insight: every tool in the auto repair software stack (Tekmetric, Shopmonkey, Mitchell1, AutoLeap) handles invoicing, scheduling, and parts ordering. None of them tell the shop owner *why their margins are declining* or *how much money they left on the table last month*. MarginWatch fills that gap. It is the first standalone, affordable ($29–49/month or $59 LTD) margin auditing tool designed specifically for single-location independent shops — a market of 270,000+ businesses in the U.S. with zero adequate options below $299/month.

The business case sells itself: a shop connects in under 30 minutes, the first weekly report shows real dollar amounts from their own data, and the tool pays for itself within the first week of use. ROI is immediate, tangible, and undeniable.

---

## Core Vision

### Problem Statement

Independent auto repair shops bleed $40–70K per year from three chronic profit leaks — and no existing tool shows them where it's happening:

1. **Parts margin erosion**: Shops buy from multiple suppliers (PartsTech, NAPA, CarQuest) but have no visibility into margin by part category or supplier. A shop might consistently lose 8–12% margin on tires versus 35% on brakes without ever knowing it. Markup matrices get set once and never updated as supplier costs shift. A PartsTech survey of 618 shops confirmed 67% miss significant profit from insufficient markup practices — $40–70K/year per shop on average.

2. **Declined work backlog**: 30–40% of recommended repairs are declined at every visit. The average shop declines 40–80 services per month at $400–600 per ticket. Without systematic follow-up, shops recover less than 11% of this backlog. The annual recoverable opportunity is $16–54K per shop — and it sits in a spreadsheet, forgotten.

3. **Labor efficiency gaps**: Shops using flat-rate pricing lose money on jobs where flagged hours versus actual labor guide rates are mismatched. No tool shows "here are the 10 job types where you consistently under-bill versus your labor guide."

The existing tools don't surface this:
- **Tekmetric**: Invoicing + repair orders. Shop Index shows 4 aggregate metrics — no drill-down into why margins are off.
- **Shopmonkey**: Scheduling + invoicing. Basic revenue tracking, no profitability layer.
- **Mitchell1**: Estimating focus, no shop-wide margin view, no API.
- **WickedFile**: AP reconciliation for multi-location groups at $299/month — priced out of single-shop operators.

The gap is a fully open market segment: single-shop owner-operators who know their margins are declining but have no tool at their price point to show them why.

### Problem Impact

- **Financial**: $40–70K/year in avoidable leakage per shop. At 270K independent shops, the aggregate is tens of billions in annual lost margin industry-wide.
- **Operational**: Shop owners check QuickBooks monthly and notice declining net margins, but can't drill down to part category, supplier, job type, or specific declined customer — the data lives in the SMS but is never surfaced analytically.
- **Emotional**: Shop owners feel the problem but can't act on it. "I know we're leaving money on the table, I just don't know where" is the universal shop-owner experience.
- **Market**: 60–65% of shops are on modern cloud SMS (Tekmetric, Shopmonkey, AutoLeap) with API access — approximately 160,000 shops are addressable today with no adequate analytics tool below $299/month.

### Why Existing Solutions Fall Short

| Tool | Category | Why It Fails Shop Owners |
|---|---|---|
| Tekmetric Shop Index | Built-in analytics | 4 aggregate metrics only; no category drill-down, no declined work, no supplier comparison |
| Shopmonkey | Built-in analytics | Basic invoice tracking; no margin analytics layer at all |
| WickedFile | AP reconciliation | $299/month; enterprise-focused; complex; not designed for single-shop operators |
| Galagu | Declined work only | Pilot phase; covers only one of three margin leak vectors; no parts or labor analytics |
| QuickBooks | Accounting | General ledger; no shop-specific drill-down by part category, job type, or customer |
| PartsTech | Parts ordering | Ordering catalog; has markup matrix guidance but doesn't surface which categories are eroding margin |

No existing tool combines all three leak vectors (parts + declined work + labor) in a single standalone product at $29–49/month for a single-shop operator.

### Proposed Solution

MarginWatch connects to the shop's existing SMS via read-only OAuth (no new data entry, no workflow change, no SMS replacement). It pulls 90 days of jobs, parts, and labor data, runs three calculations, and delivers the results as:

1. **A weekly email report**: "Your top 3 margin leaks this week" — specific dollar amounts, specific categories, specific customers to call.
2. **A live dashboard**: Overall shop profit score + drill-down into parts margin by category, declined work backlog with recovery value, and labor efficiency by job type.
3. **Actionable outputs**: Not just charts — specific actions. "Your tire margin is 18% vs. a healthy 35%; here's the fix." "Here are 6 customers who declined service in the last 30 days worth $3,200 — their phone numbers are listed below."

The shop owner sees real money the first time they log in. The tool pays for itself in its first week.

### Key Differentiators

1. **Standalone add-on** — doesn't disrupt or replace existing SMS; connects to what shops already use
2. **All-three-pillars coverage** — parts margin + declined work + labor efficiency in one product; no competitor covers all three at this price point
3. **Single-shop pricing** — $29–49/month vs. $299/month (WickedFile) or free surface-level (Tekmetric Shop Index); a clear pricing gap no one occupies
4. **Week-1 ROI** — first report after connecting surfaces real leakage from the shop's own historical data; no learning curve or data accumulation required
5. **Consumer-grade UX** — built for shop owners, not accountants; one number per category, one list per week, one action per insight
6. **LTD viability** — $59 one-time pays for itself in the first week of data; ideal AppSumo fit with immediate and quantifiable ROI story

---

## Target Users

### Primary Users

**Persona 1: "Mike" — Single-Shop Owner-Operator**

- **Profile**: 45–55 years old; owns one shop with 3–5 bays; built the business from the ground up over 15–20 years; annual revenue $700K–$1.1M. Currently on Tekmetric at $299/month. Total monthly software spend: $500–$700/month.
- **Day-to-day**: Splits time between service advisor desk and managing techs. Checks QuickBooks once a month, usually after his accountant calls. Knows the margins "feel lower than they used to" but can't pinpoint why. Gets to the shop at 7am, leaves at 6pm. Checks email after 7pm.
- **Current workarounds**: Runs a rough mental model of which jobs make money. Has a spreadsheet for declined services that his service advisor updates inconsistently. Sets his markup matrix once a year and forgets about it.
- **Pain**: "I know we're losing money somewhere on tires. NAPA's prices keep going up and I keep forgetting to update my matrix. But I don't have time to audit every invoice."
- **Success vision**: Opens Monday morning email and sees: "Last week you left $1,400 on the table on tires vs. your target margin. Here's how to fix it." Acts on it immediately. Calls the first three declined-service customers from the list. Gets one to come in.
- **What would make him say "this is exactly what I needed"**: The first report shows him a real dollar amount from his own shop data, with names and phone numbers, and one thing to fix this week.
- **Buying trigger**: Bad month, accountant flags declining net margin, or peer in a Facebook group says "I found $2,000 in one week using this."

**Persona 2: "Sara" — Service Advisor / Shop Manager (at a single-shop)**

- **Profile**: 30–40 years old; runs the front desk at a 3–5 bay shop where the owner is semi-retired or working as lead tech. Handles all customer interactions, invoices, and declined work follow-up (manually). Responsible for ARO and CSI metrics.
- **Pain**: Tracks declined work in a spreadsheet that gets out of date immediately. Has to manually call customers from memory or notes. Gets no visibility into which part categories or suppliers are hurting shop margin.
- **Success vision**: Dashboard shows her the week's declined work sorted by recovery value, with customer name and phone number ready to click. No manual spreadsheet maintenance.
- **Role in purchase**: May be the one who discovers MarginWatch and brings it to the owner; or the owner sets it up and she becomes the daily user.

### Secondary Users

**Persona 3: "Carlos" — Multi-Shop Operator (2–4 locations)**

- **Profile**: 40–50 years old; owns 2–4 locations, all on Tekmetric. Annual revenue $3M–$8M. Has an office manager layer but personally reviews financials weekly. Currently has WickedFile for AP reconciliation but wants a simpler margin summary across all locations.
- **Pain**: Inconsistent margins across locations. Can't quickly see "which shop is leaking margin on tires this week."
- **Value from MarginWatch**: Multi-location dashboard (Post-MVP); consolidated weekly report across all shops.
- **Role**: Upgrade path target; willing to pay $49–69/month for up to 3 locations.

**Persona 4: "RepairShopr Refugee"**

- **Profile**: Currently migrating from RepairShopr/Syncro to Tekmetric or Shopmonkey after Syncro acquisition stalled development. Actively re-evaluating their entire software stack. High openness to new add-on tools during migration window.
- **Pain**: Software stack in flux; looking for tools that work with their new SMS.
- **Value from MarginWatch**: Low-friction add-on that works with their new SMS from day one. High conversion rate because they're already in buying mode.

### User Journey

**Discovery → Onboarding → Value → Retention**

**Discovery:**
- Mike sees a post in "Auto Repair Shop Owners" Facebook group: "Found $2,800 in margin leaks last month using this tool — anyone else tried it?"
- Or: Google search for "why is my parts margin declining auto repair" → MarginWatch blog post → landing page
- Or: AppSumo listing with 50+ reviews and an ROI story ("pays for itself in one week")
- Or: Tekmetric community forum or partner channel recommendation

**Onboarding (Target: < 30 minutes to first insight):**
1. Sign up → Choose SMS (Tekmetric or Shopmonkey)
2. OAuth authorization (read-only; no data entry required)
3. Data pull triggers automatically (90 days of repair orders, parts, labor)
4. First dashboard loads within 15 minutes
5. First insight shown immediately: "Your tire margin last month: 19.3%. Healthy benchmark: 35%. Estimated leakage: $1,240."

**Core Usage:**
- Weekly email report every Monday morning (8am local time)
- Dashboard reviewed 1–2x per week for declined work backlog management
- Monthly review of parts margin trends to decide when to update markup matrix

**Success Moment ("Aha! moment"):**
- First report shows a specific dollar amount from their own shop data
- First declined-service customer called from the dashboard comes back for the repair
- First time markup matrix updated based on MarginWatch data and margin improves next month

**Long-term Retention:**
- Weekly report becomes a habit (Monday morning ritual before the shop opens)
- Margin improves measurably over first 90 days → becomes "proof of ROI" for continued subscription
- Shop owner refers a peer → referral flywheel in Facebook groups and Reddit

---

## Success Metrics

### User Success Metrics

The defining question for user success: **Does the shop owner find and recover real money?**

| Metric | Target | Measurement |
|---|---|---|
| Time to first insight (onboarding → first dashboard data) | < 30 minutes | App telemetry: OAuth complete → first dashboard load |
| Week-1 visible leakage surfaced | > $500/shop | Calculated from first report data |
| Shops that act on first declined-work list | > 25% within 7 days | Follow-up email click tracking + outcome survey |
| Monthly active report opens | > 80% of paying customers | Email open rate + dashboard session data |
| Self-reported margin improvement at 90 days | > 60% of active users | In-app NPS survey at day 90 |
| NPS score | > 50 | Quarterly in-app survey |

**Leading indicator of retention:** A shop that opens at least 3 weekly reports in their first month churns at < 10% in month 3. A shop that never opens the second report churns at > 60%.

### Business Objectives

**3-Month Targets (MVP + AppSumo Launch):**
- 100+ paying subscribers (LTD or monthly)
- $3,000–$5,000 MRR (or $6,000–$10,000 from LTD sales)
- Tekmetric API approval secured and integration live
- Shopmonkey integration live
- 15+ verified customer reviews (G2 or Capterra)

**12-Month Targets:**
- 500+ paying subscribers
- $14,500–$20,000 MRR ($175K–$240K ARR)
- Multi-location plan live (2–4 shops)
- PartsTech partnership or co-marketing active
- Net Revenue Churn < 5%/month

**24-Month Vision:**
- 2,000–5,000 paying subscribers
- $58,000–$145,000 MRR ($700K–$1.75M ARR)
- Benchmarking data network effect active (anonymized shop-to-shop comparisons)
- AppSumo alumni upsell to monthly subscription pipeline active

### Key Performance Indicators

**Acquisition KPIs:**
- Monthly new signups: 50+/month by Month 3; 150+/month by Month 12
- CAC: < $50 (community-driven; Facebook/Reddit organic + AppSumo launch)
- Conversion rate (free trial → paid): > 25%
- LTD-to-monthly upsell rate: > 15% within 6 months of LTD purchase

**Engagement KPIs:**
- Weekly report open rate: > 50%
- Dashboard MAU (monthly active users): > 70% of paid subscribers
- Core action completion rate (declined work list actioned): > 25%/week

**Financial KPIs:**
- MRR growth: 20%+ month-over-month in first 6 months
- Net Revenue Churn: < 5%/month
- LTV:CAC ratio: > 10:1 at 12 months
- Payback period: < 2 months

**Product/Market Fit Signal:**
- When > 40% of users say "I would be very disappointed if I could no longer use MarginWatch" (Sean Ellis test), product-market fit is confirmed.
- Target: Reach this threshold by Month 4 with early cohort of 50+ users.

---

## MVP Scope

### Core Features

The MVP must enable this precise user journey: *connect to existing SMS → see real dollar leakage from own data → know what to do about it* — in under 30 minutes, with no behavior change required.

**Feature 1: SMS Integration (Tekmetric + Shopmonkey)**
- Read-only OAuth 2.0 connection to Tekmetric API
- Read-only OAuth 2.0 connection to Shopmonkey API
- Automatic 90-day historical data pull on first connection
- Ongoing nightly sync (new repair orders, parts line items, labor records)
- Connection health status visible in dashboard
- *What it enables: everything downstream depends on this*

**Feature 2: Parts Margin Analyzer**
- Calculate actual parts margin by category (tires, brakes, oil, filters, belts, etc.)
- Compare vs. configurable target margin by category (shop sets their own targets)
- Surface top 5 worst-margin categories with estimated monthly leakage in dollars
- Trend: margin by category over last 90 days (is it getting worse?)
- *What it enables: "Your tire margin is 18% vs. your 35% target — you're leaving $1,240/month on the table"*

**Feature 3: Declined Work Dashboard**
- List of all declined services from last 90 days with: customer name, phone number, declined service description, estimated value, days since decline
- Sort by recovery value (highest first)
- Filter by recency (last 30/60/90 days)
- Mark as "contacted" or "recovered" (manual status update)
- Recovery value total: "You have $8,400 in unrecovered declined work from the last 60 days"
- *What it enables: specific customer names and phone numbers to call; measurable recovery*

**Feature 4: Labor Efficiency Overview**
- Calculate labor efficiency ratio: billed hours vs. labor guide hours for top 20 job types
- Surface top 5 job types where the shop consistently under-bills vs. labor guide
- Display as "you billed X hours on average for [job type] vs. labor guide of Y hours" with estimated monthly dollar impact
- *What it enables: "You under-bill oil changes by 0.3 hours on average — $900/month in lost labor revenue"*

**Feature 5: Weekly Email Report**
- Sent every Monday morning at 8am local time
- Subject line always includes a dollar amount: "You left $2,140 on the table last week — here's where"
- Contains: top 3 margin leaks by dollar amount (across all three categories), one specific action per leak, link back to dashboard
- Unsubscribe link (CAN-SPAM compliance)
- *What it enables: async-friendly for busy shop owners; becomes a Monday ritual*

**Feature 6: Shop Profit Score Dashboard**
- Single-page dashboard: overall shop profit health score (0–100) based on all three vectors
- Three module cards: Parts Margin / Declined Work / Labor Efficiency — each with current status and top action
- 90-day trend charts for each module
- Last updated timestamp
- *What it enables: at-a-glance health check; entry point for drill-down*

**Feature 7: Account Management + Billing**
- Email/password auth (or magic link)
- Single-location plan: $29/month or $59 LTD
- Stripe integration for subscription and one-time payment
- Cancel anytime (no contracts)
- *What it enables: revenue; also critical for trust — no annual contract is a top shop-owner requirement*

### Out of Scope for MVP

The following are explicitly deferred to prevent scope creep and maintain a 2–3 week build timeline:

| Feature | Reason Deferred |
|---|---|
| Mitchell1 integration | No public API; requires CSV export path (Phase 2) |
| AutoLeap integration | Lower priority; Tekmetric + Shopmonkey cover ~65% of cloud SMS market |
| QuickBooks reconciliation | High complexity; WickedFile's core value prop; not needed for Week-1 ROI story |
| Supplier-level margin comparison | Requires PartsTech API or manual supplier price input; Phase 2 |
| Anonymous shop benchmarking | Requires sufficient data volume; Phase 2 (once 200+ shops connected) |
| Automated declined work follow-up sequences | Competing with Galagu/TenthGear; keeps MarginWatch as analytics tool, not CRM |
| Multi-location dashboard | Phase 2; single-shop validation first |
| Mobile app | Web-first; shop owners check email and dashboards on desktop |
| Customer segmentation/RFM | Out of scope; MarginWatch is a margin auditor, not a CRM |
| Inventory management | Out of scope entirely |

### MVP Success Criteria

The MVP is validated when:

1. **Connection works reliably**: 90% of Tekmetric/Shopmonkey connections complete successfully within 30 minutes
2. **Data accuracy confirmed**: 3+ beta shops manually verify that MarginWatch's calculated margins match what they can confirm in their own records
3. **Week-1 ROI story is real**: > 80% of beta users report seeing a dollar amount in their first report that they didn't know before
4. **Conversion rate**: > 25% of free-trial users convert to paid within 14 days
5. **No churn in first 30 days**: 0 cancellations among shops that open their first 3 weekly reports
6. **NPS > 40**: After 30 days, net promoter score from beta cohort is positive and high enough to validate go-to-market

**Go/No-Go Decision Point**: After 30 beta shops have used MarginWatch for 30 days, evaluate the above criteria. If 4 of 6 are met, proceed to AppSumo launch. If fewer than 3 are met, run a one-week discovery sprint with churned users.

### Future Vision

**Phase 2 (Months 4–8): Deeper Insights + More Integrations**
- Supplier-level margin comparison: "NAPA costs you 8% more margin on tires than CarQuest for the same parts"
- Mitchell1 CSV import path (for the ~160K shops on legacy desktop software)
- AutoLeap integration
- Multi-location dashboard (2–4 shops per account; $49–69/month tier)
- Automated markup matrix suggestions: "Based on your last 90 days, here's an updated matrix to recover $1,200/month"

**Phase 3 (Months 9–18): Data Network Effect + Benchmarking**
- Anonymous benchmarking: "Your tire margin (18%) is in the bottom quartile for shops your size in Texas"
- Regional and category benchmarks updated monthly from anonymized MarginWatch data
- Peer comparison reports: "Top 25% of similar shops earn 42% parts margin — here's what they do differently"
- PartsTech partner channel integration: surface MarginWatch recommendations inside PartsTech ordering flow

**Phase 4 (Months 18+): Platform + Ecosystem**
- Tekmetric or Shopmonkey official partner listing
- Two-way write (not just read-only): push updated markup matrices directly back to Tekmetric
- API for third-party integrations (accounting software, insurance)
- White-label option for NAPA AutoCare or similar networks to offer MarginWatch to their shop members
- Expansion to fleet maintenance shops, truck repair, RV repair — same margin leak problem, different verticals

**Long-term moat:** The benchmarking data network effect is the durable moat. As more shops connect, MarginWatch's anonymized shop-performance database becomes increasingly valuable — and uncopiable by any single-shop tool. By the time Tekmetric or WickedFile considers competing with a simplified standalone version, MarginWatch will have 1,000+ shops of benchmark data that no new entrant can replicate.

---

## Competitive Positioning Summary

| Dimension | MarginWatch | WickedFile | Galagu | Tekmetric Built-in |
|---|---|---|---|---|
| Target customer | Single-shop operators | Multi-location groups (4–20+) | Single shops (pilot) | All Tekmetric shops |
| Price | $29–49/mo or $59 LTD | $299/mo | Unknown (pilot) | Free (surface only) |
| Parts margin by category | ✅ | ✅ | ❌ | ❌ |
| Declined work dashboard | ✅ | ❌ | ✅ | ❌ |
| Labor efficiency by job type | ✅ | ❌ | ❌ | ❌ |
| Supplier margin comparison | Phase 2 | Partial | ❌ | ❌ |
| Read-only add-on (no SMS switch) | ✅ | ✅ | ✅ | N/A |
| Week-1 ROI visible | ✅ | ✅ | ✅ | Partial |
| LTD viable | ✅ | ❌ | Unknown | N/A |
| AppSumo fit | HIGH | ❌ | Unknown | N/A |

**Positioning statement**: MarginWatch is the only standalone margin auditing tool built for single-shop auto repair owner-operators — combining parts pricing, declined work, and labor efficiency in one dashboard for a fraction of the cost of enterprise alternatives, without replacing existing software.

---

## Go-To-Market Strategy

**Launch sequence:**

1. **Beta (Weeks 1–6)**: 10–20 Tekmetric shops recruited from r/AutoShopOwners and Facebook "Auto Repair Shop Owners" group. Manual outreach. Free beta in exchange for detailed feedback and reviews.

2. **AppSumo/PitchGround launch (Weeks 7–12)**: $59 LTD. Lead with ROI story: "Connect to your Tekmetric in 20 minutes. First report shows you exactly what you left on the table last week." Target: 500–2,000 LTD customers. Use reviews from beta shops in the launch.

3. **Community content (Ongoing)**: Weekly posts in r/AutoShopOwners, Facebook groups with real anonymized data ("The average shop in this community has $3,200 in unrecovered declined work right now — do you know your number?"). No spam; only value-first.

4. **PartsTech partnership (Month 4+)**: Approach PartsTech about co-marketing. Their 618-shop survey data already validates the problem. Position MarginWatch as the action layer for shops that read their parts markup guides.

5. **Tekmetric partner channel (Month 6+)**: Apply for Tekmetric's partner marketplace. Official listing = warm inbound from shops already looking for analytics add-ons.

---

*Product Brief complete. Ready for PRD creation.*
