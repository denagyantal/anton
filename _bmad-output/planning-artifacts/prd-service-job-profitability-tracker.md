---
stepsCompleted: [1, 2, 2b, 2c, 3, 4, 5, 6, 7, 8, 9, 10, 11]
inputDocuments:
  - ideas/shortlisted/service-job-profitability-tracker.md
  - _bmad-output/planning-artifacts/research/market-research-service-job-profitability-tracker.md
  - _bmad-output/planning-artifacts/brief-service-job-profitability-tracker.md
workflowType: 'prd'
lastStep: 11
date: '2027-01-02'
author: Root
classification:
  projectType: mobile_app
  domain: small_business_financial
  complexity: low
  projectContext: greenfield
---

# Product Requirements Document - Service Business Job Profitability Tracker

**Author:** Root
**Date:** 2027-01-02

---

## Executive Summary

Service Business Job Profitability Tracker is a $29/month (or $79 LTD) mobile-first job margin tool for 1–20 person service businesses — cleaning, pressure washing, hauling, pest control, handyman — that answers a single question: *"Did that job actually make money?"*

The product delivers a three-step workflow: create a job card before work starts (estimated time, materials, target margin), track actual time and log materials during the job, then see a real-time margin card the moment the job ends. A weekly summary shows which job types are profitable and which are bleeding margin.

**Target users:** Solo operators and small crew owners (1–20 employees) in the sweaty startup segment — businesses generating $50K–$500K annual revenue that use smartphones exclusively and cannot justify $59–149/month field service management suites.

**Business model:** $29/month subscription or $79 lifetime deal (AppSumo launch). $290/year annual plan. Target: 200 paying users by month 3, $50K MRR by month 12.

**Build decision:** Score 83/105, Tier 1 — Ideafast.pro pain score 82/100 from 143-post r/sweatystartup analysis. Addressable US market: ~1.8M solo and micro-crew service businesses. 0.5% conversion = 9,000 × $29/month = $261K MRR.

### What Makes This Special

The competitive whitespace is specific and verified: no tool under $40/month provides real-time, during-job margin visibility for general service businesses. Every FSM platform with job costing (Jobber Grow at $149/month, Housecall Pro at $59/month, ServiceM8 Premium at $149/month) captures cost data post-job or requires manual export — after the technician has already left the site.

The "during-job course-correction" capability is the core differentiator: when the job is running 45 minutes over estimate, the operator sees it on their phone while the technician is still there. No competitor offers this at entry-tier pricing.

Secondary differentiator: ruthless simplicity. Three fields to create a job card. Three taps to log materials. One margin card on completion. The product does one thing — margin visibility — and cannot be outpaced on price by incumbents who would need to eliminate entire product tiers to compete.

## Project Classification

- **Project Type:** Mobile app (React Native, Android-first + iOS parity within 2 weeks)
- **Domain:** Small business financial management / field service operations
- **Complexity:** Low (no regulated financial instruments, no HIPAA/PCI-DSS, basic user financial data)
- **Project Context:** Greenfield
- **Primary Platform:** Android (Samsung Galaxy S-series — dominant device in trades demographic); iOS at parity
- **Backend:** REST API, PostgreSQL, cloud-hosted

---

## Success Criteria

### User Success

Users succeed when they have enough per-job margin data to make at least one repricing or job-mix decision within 90 days of signup.

**Activation (Week 1):** User logs 3+ jobs in their first 7 days. Users who reach this threshold have dramatically higher 30-day retention than those who don't. Target: 60% of new signups activate by day 7.

**Engagement:** 3+ jobs logged per week for solo operators; 8+ jobs per week for crew owners. Users below 2 jobs/week are at high churn risk.

**Value Realization (Day 90):** 40% of active users report changing a price or de-prioritizing a job type based on in-app data. Measured via single in-app survey question at the 90-day mark.

**Retention:** 60% 30-day retention; 45% 90-day retention for MRR subscribers. LTD buyers target 70%+ 90-day retention (no billing friction to trigger churn).

**Aha Moment:** Seeing the first margin card that reveals a seemingly profitable job ran at 19% margin because it went 1 hour over and required $40 in unbudgeted supplies. The insight is specific, immediate, and actionable — not a 45-day QuickBooks report.

### Business Success

| Milestone | Target |
|-----------|--------|
| Month 3 | 200 paying users (LTD + MRR); $3,000–5,000 MRR; 20+ AppSumo reviews at 4.5+ stars |
| Month 6 | 750 paying users; $12,000–18,000 MRR; community seeding driving organic referrals |
| Month 12 | 2,000+ paying users; $40,000–58,000 MRR ($480K–$696K ARR) |
| Month 24 | $500K+ ARR; 4,000+ users; team expansion features shipped |

**North Star Metric:** Total jobs logged per week across all users. A job logged = a user engaged = value delivered.

### Technical Success

- Job timer state survives app termination and device restarts with zero data loss
- App is usable offline (no network required for job creation, time tracking, or materials logging)
- Margin card renders within 1 second of job completion
- Push notification (Monday weekly summary) delivered within 30 minutes of scheduled time
- No job data loss under any conditions (network outage, app crash, OS kill of background process)

### Measurable Outcomes

| KPI | Month 3 | Month 12 | Measurement |
|-----|---------|---------|-------------|
| Paying users | 200 | 2,000 | Database count |
| MRR | $5,000 | $50,000 | Stripe |
| AppSumo units sold | 300 | — | AppSumo dashboard |
| Activation rate (3 jobs in 7 days) | 55% | 65% | In-app event tracking |
| 30-day retention | 55% | 65% | Cohort analysis |
| Weekly jobs / active user | 3 | 4 | In-app event tracking |
| Monthly churn rate | <8% | <5% | MRR tracking |
| Community mentions/month | 5 | 30 | Manual tracking |

---

## Product Scope

### MVP — Minimum Viable Product

The MVP proves the core loop: job card creation → live time + materials tracking → instant margin card → weekly job-type summary. No feature additions until this loop works reliably on Android and iOS.

**Must-ship for MVP:**
1. Job card creation (job name/type, estimated time, estimated materials, target margin) — under 30 seconds
2. Saved job types (user saves templates with default estimates)
3. Live timer with background persistence (survives lock screen and app backgrounding)
4. Optional drive time timer (separate from job timer)
5. Materials log (tap "Add Materials" → amount → optional description → Done; 3 taps max)
6. Margin card on job completion (actual vs. estimated time, materials, labor cost, margin %)
7. Weekly job-type summary with Monday push notification
8. Account setup (hourly labor rate, default target margin %, currency/time format)
9. Android app (primary) + iOS app (within 2 weeks of Android launch)

**Explicitly excluded from MVP:**
Customer CRM, invoice generation, scheduling/dispatch, payroll, photo/receipt OCR, QuickBooks/Xero integration, GPS drive time auto-detection, benchmark comparisons, multi-user/team features, Jobber/Housecall Pro import, AI pricing suggestions, web/desktop interface.

**MVP success gates (all 6 required to green-light Phase 2):**
1. 60% activation rate (3 jobs in 7 days)
2. 55% 30-day retention
3. 200 paying users within 60 days of AppSumo launch
4. 20+ AppSumo reviews at 4.5+ stars
5. 5+ organic community mentions/month without promotional activity
6. 10+ user-reported examples of repricing a job type based on in-app data

### Growth Features (Phase 2 — Months 4–12)

- Multi-user/team features: add crew members to jobs, split labor cost by person and rate, technician-level margin analytics
- Photo receipt capture with OCR (snap receipt → extract total → pre-fill materials log)
- GPS drive time auto-detection (replaces manual drive timer)
- Jobber/Housecall Pro integration: import jobs from Core/Connect plans (which have no job costing) — position as margin analytics layer for existing FSM tools
- Annual plan + small team pricing

### Vision (Phase 3 — Months 12–24+)

- Industry benchmarks: "Your gutter cleaning jobs average 48% margin. The benchmark for your region is 42%."
- AI pricing suggestions: "Based on your last 15 similar jobs, this estimate looks 12% under your typical margin."
- Vertical integrations: GorillaDesk (pest control), Clean Smarts (janitorial), DripJobs (pressure washing)
- Voice logging: "Hey [app], I just spent $40 on bleach" → logged without unlocking phone
- Customer lifetime margin: track which customers generate the best margin over time

---

## User Journeys

### Journey 1: Marcus — Solo Pressure Washer (Primary User, Success Path)

Marcus runs a solo pressure washing operation, 4–6 jobs per week across residential driveways, decks, and house washes. He quotes from memory, invoices in Joist, and checks his bank account to gauge whether the month was good. He doesn't know which job types make him the most money.

**Opening Scene:** Marcus just finished a month where revenue was up 15% but his bank account barely moved. He posts to r/sweatystartup: "Busiest month ever, can't explain where the money went." Someone replies with a link to the app.

**Rising Action:** Marcus signs up, sets his hourly rate at $75, sets a 40% target margin. He creates his first job card in 27 seconds — "Residential House Wash" — enters 3h estimated time, $25 estimated materials, 40% target. He taps "Start Job" when he arrives. Midway through, he buys a $35 bottle of specialty chemical at the supply store. He taps "Add Materials," enters $35, taps "Done." Three taps.

**Climax:** Marcus finishes the job — 3h 45min actual, $35 materials vs. $25 estimated. The margin card shows: actual labor cost $281.25, actual materials $35, total cost $316.25, margin 19.5% vs. 40% target. The verdict: "Over budget." He stares at it. He's been pricing residential house washes too low by $80–100 per job for two years.

**Resolution:** Over 30 days, Marcus logs 47 jobs. His weekly summary shows residential driveways at 48% margin and house washes at 22% margin. He raises his house wash minimum by $95. His effective hourly rate increases $14 without working more hours. He posts about it on r/pressurewashing — 34 upvotes, 7 people ask what app he's using.

**Journey requirements revealed:** Job card creation, single-tap timer start/stop, materials log, margin card, weekly job-type summary, community-shareable output.

---

### Journey 2: Diana — 3-Person Cleaning Service (Primary User, Crew Context)

Diana runs a cleaning business with herself and two part-time cleaners. She uses Jobber Core ($29/month) for scheduling. She wants job costing but upgrading to Jobber Grow costs $120/month more. She has one client who always takes longer than estimated and uses extra cleaning supplies.

**Opening Scene:** Diana's bookkeeper tells her Q3 net income was $4,200 lower than Q2 despite similar revenue. She knows in her gut it's the large-house clients but has no data to prove it.

**Rising Action:** Diana downloads the app, sets her own rate at $45/hour and both cleaners at $28/hour. She creates job types for her three service tiers. On Monday she sets up the "Thornhill residence" job card: 3.5h estimated, $40 materials, 35% target margin. She hands the phone to her lead cleaner — the timer runs in the background for 4h 22min. The cleaner logs $67 in cleaning supplies. Diana reviews it on the drive home.

**Climax:** Margin card: 4h 22min actual vs. 3.5h estimated, $67 materials vs. $40 budgeted. Total labor cost: $195 (1h Diana at $45 + 3.4h cleaner at $28). Total cost: $262. At her current $275 price, margin is 4.7%. She has been losing money on this client for 8 months.

**Resolution:** Diana raises the Thornhill residence minimum by $55 and adds a $20 materials surcharge. After 3 months of data across all clients, she identifies her small-apartment cleans at 47% margin and her large-house cleans at 19% average. She raises large-house minimums systematically. Net income increases $1,100/month with the same crew.

**Journey requirements revealed:** Multiple hourly rates (owner + helpers), job card with crew context, background timer that can be used by crew members, materials log during job, historical job data per client type.

---

### Journey 3: Kevin — 8-Person Pest Control (Secondary User, Growing Business)

Kevin runs a regional pest control business with 3 technicians. He's on Housecall Pro ($59/month) which technically has job costing, but nobody fills in the post-job cost fields. His field techs are on Samsung phones. He gets quarterly financials from his accountant 45 days after quarter-end.

**Opening Scene:** Kevin's accountant sends him Q2 results showing his residential termite treatment margin dropped from 34% to 19% year-over-year. Kevin has no idea why — he doesn't know if it's materials costs, technician efficiency, or pricing.

**Rising Action:** Kevin sets up the app, enters all three technicians' rates. Each tech gets a simple instruction: tap Start when you arrive, log any chemicals used, tap Stop when done. The app runs in the background. Kevin checks his weekly summary every Monday.

**Climax:** After 6 weeks, Kevin's weekly summary shows: Technician A's jobs average 38% margin. Technician B's jobs average 19% margin. Same job types, same pricing. Kevin digs into Technician B's job records — consistently 30–40% over on materials per job. Not a pricing problem. A training problem.

**Resolution:** Kevin runs targeted materials-efficiency training with Technician B. Over 8 weeks B's average margin improves to 33%. Kevin also discovers that his annual rodent prevention contracts are 41% margin — his most profitable job type — and shifts marketing spend toward them.

**Journey requirements revealed:** Per-technician data tracking, job records filterable by technician, weekly summary by both job type and technician, minimal extra steps for field techs.

---

### Journey 4: New User Onboarding (Setup Path)

**Opening Scene:** Someone clicks through from a Reddit comment or AppSumo listing. They've never heard of this product before.

**Rising Action:** Landing page shows the three-step workflow. They tap "Try Free." Sign up with email. The onboarding flow asks 3 questions only: What's your hourly rate? What's your target margin %? What city are you in (optional, for future benchmarks)?

**Climax:** The product immediately shows them a demo job card and walks them through tapping Start → logging materials → tapping Stop → seeing the margin card. The whole demo takes 90 seconds. They create their first real job for tomorrow.

**Resolution:** They wake up, create the job card in 25 seconds, track the job, see their first margin card. The value is immediate and concrete.

**Journey requirements revealed:** Frictionless signup (3 fields), guided onboarding with practice job, immediate demo of core workflow, no complex setup before first value.

### Journey Requirements Summary

| Capability Needed | Revealed By |
|-------------------|-------------|
| 30-second job card creation | Marcus, Diana, Onboarding |
| Background timer (lock screen safe) | Marcus, Diana, Kevin |
| Materials log (3 taps) | Marcus, Diana, Kevin |
| Instant margin card on completion | Marcus, Diana |
| Weekly job-type summary | Marcus, Kevin |
| Monday push notification | Marcus |
| Multiple labor rates (owner + helpers) | Diana |
| Job type templates with saved estimates | Diana, Marcus |
| Historical job records by job type | Diana, Kevin |
| Technician-level filtering (Phase 2) | Kevin |
| Guided onboarding with demo job | Onboarding |
| Community-shareable margin card | Marcus |

---

## Innovation & Novel Patterns

### Detected Innovation: Real-Time During-Job Margin Visibility

The product's core innovation is not the job costing calculation itself — that's solved technology. The innovation is **the moment of delivery**: showing margin trajectory while the technician is still on site and can still make decisions.

Every existing solution (Jobber Grow, Housecall Pro, ServiceM8, Service Autopilot) captures job cost data post-job or requires manual back-office entry. The decision window — when labor costs can still be managed, when a supervisor can be called, when additional charges can be negotiated — closes before any data is available.

This product keeps the decision window open. At 2.5 hours into a 2-hour job, the operator sees the over-budget signal on their phone. They have options: charge more, leave earlier, renegotiate scope. That option does not exist in any sub-$40/month tool.

### Market Context

MicroGaps independent research (2026) confirms: "Solo Contractors Still Estimate Jobs on Paper. The Cheapest Software That Tracks Profit Is $39/mo." Ideafast.pro analysis of 143 r/sweatystartup posts assigns pain score 82/100. The "during-job" visibility specifically is unaddressed — competitors acknowledge job cost but all post-job.

### Validation Approach

Activation validation (Week 1–4 post-launch): do users tap "Start Job" on the same day they create a job card? If yes, the real-time tracking value proposition is landing. If users create job cards but never start timers, the product is being used as an estimating tool only — a different (and weaker) value proposition.

Pricing validation (Day 30–90): do users report changing a price or job mix based on data? This is the proof that the real-time insight translates to financial decisions, not just interesting information.

### Risk Mitigation

**Habit change risk:** Operators must log in real time during jobs. Mitigation: the workflow must be faster than any alternative (under 5 actions per job), and the first margin card must visibly surprise the user (reveal something they didn't know). If the first experience is "this confirmed what I already thought," churn risk is high.

**Data quality risk:** Margin data is only as good as what users log. If they forget to tap Start, or forget to log materials, the margin card is wrong. Mitigation: the app prompts with "Job started — tap to track materials?" via notification when a job card is active but no materials have been logged after 30 minutes.

---

## Mobile App Specific Requirements

### Project-Type Overview

This is a mobile-first productivity app targeting field workers. The core workflow must function without any network connectivity. The app is the only interface — no web dashboard for MVP. Primary device: Samsung Galaxy S-series (Android). Secondary: iPhone 12+ (iOS).

### Technical Architecture Considerations

**Offline-First Architecture:** All job creation, timer state, and materials logging must work without network access. Data syncs to cloud when connectivity is restored. SQLite local database for Android/iOS. Cloud sync via REST API with conflict resolution using last-write-wins on a per-field basis.

**Background Timer Architecture:** The timer must survive:
- App backgrounded (user switches to another app)
- Device screen locked
- OS low-memory app termination (Android OOM killer)
- Device restart

Implementation approach: Record job start timestamp in persistent storage (SQLite) at the moment "Start Job" is tapped. On timer display, calculate elapsed = current time - start timestamp. The timer is never "running" — it's a delta calculation that always works regardless of app state.

**Push Notification Architecture:** Monday weekly summary sent at 8:00 AM user local time. Requires OS-level notification permissions. Uses Firebase Cloud Messaging (FCM) for Android, APNs for iOS. Weekly summary computed server-side, stored, and pushed on schedule.

### Platform Requirements

| Requirement | Android | iOS |
|-------------|---------|-----|
| Minimum OS | Android 8.0 (API 26) — covers 95%+ of Android devices | iOS 14 — covers 95%+ of iOS devices |
| Target devices | Samsung Galaxy S-series (S10+), mid-range devices | iPhone 12+ |
| App size | Under 25MB installed | Under 25MB installed |
| Launch sequence | Primary (launch first) | Within 2 weeks of Android launch |

### Device Permissions Required

| Permission | Purpose | When Requested |
|-----------|---------|---------------|
| Notifications | Weekly summary push, in-job prompts | Onboarding, before first job |
| Background app refresh | Timer state check on resume | On first job start |

**Permissions NOT required for MVP:** Location/GPS, camera, microphone, contacts, calendar.

### Implementation Considerations

**React Native (Expo-managed workflow):** Single codebase for Android and iOS. Expo's `expo-background-fetch` and `expo-task-manager` for background processes. SQLite via `expo-sqlite` for local data. `expo-notifications` for push.

**State Management:** Job timer state stored in SQLite, not in-memory React state. This prevents any state loss from component unmounting or app lifecycle events.

**Offline Sync Strategy:** All mutations are queued locally in SQLite with a `synced` boolean flag. Background sync process processes the queue when network is available. No user-facing sync UI needed for MVP — sync is invisible.

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP. The goal is not a polished product — it is a working proof that the core loop (create job card → track in real time → see margin card → get weekly summary) changes financial behavior for service business owners.

**Resource Requirements:** 1 developer (React Native + backend), 3–4 weeks to ship Android + iOS MVP. No designer required for MVP — functional UI using React Native Paper or similar component library sufficient.

**Build sequence:**
1. Account setup + auth (days 1–3)
2. Job card creation + job type templates (days 4–7)
3. Background timer + materials log (days 8–12)
4. Margin card calculation + display (days 13–16)
5. Weekly summary + push notifications (days 17–21)
6. Onboarding flow + polish (days 22–25)
7. TestFlight/Play Store review + AppSumo submission (days 26–28)

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Solo operator full job lifecycle (create → track → margin card)
- Small crew owner with multiple labor rates
- New user onboarding to first job in under 10 minutes

**Must-Have Capabilities:**
- Job card creation with saved job type templates
- Single-tap background timer (lock-screen safe)
- Drive time optional timer
- Materials log (3 taps)
- Real-time margin card on job completion
- Weekly job-type summary with Monday push notification
- Account setup (hourly rates, target margin %, currency)
- Fully offline-capable (no network needed for core workflow)
- Email/password authentication with password reset

### Post-MVP Features

**Phase 2 (Months 4–12):**
- Multi-user/team features (crew assignment, technician rates, technician analytics)
- Photo receipt OCR for materials logging
- GPS drive time auto-detection
- Jobber/Housecall Pro integration (import jobs, add margin layer)
- Annual subscription plan
- Job export (CSV) for accountant handoff

**Phase 3 (Months 12–24+):**
- Industry benchmarks by job type and region
- AI pricing suggestions based on job history
- Vertical FSM integrations (GorillaDesk, Clean Smarts, DripJobs)
- Voice materials logging
- Customer lifetime margin tracking
- Web dashboard for crew owners

### Risk Mitigation Strategy

**Technical Risks:** Background timer reliability across Android OEM variants (Samsung's aggressive battery optimization). Mitigation: use timestamp-delta approach (not a running timer in memory), test on physical Samsung Galaxy S10/S21 devices specifically, include battery optimization exemption prompt in onboarding.

**Market Risks:** Users download but don't log jobs consistently (habit formation failure). Mitigation: onboarding must demonstrate value with a practice job before first real job; Day 1, Day 3, Day 7 activation nudge notifications if no jobs logged.

**Resource Risks:** 4-week MVP timeline is aggressive. Contingency: if timeline slips, ship Android only and delay iOS to week 6. Do not cut core loop features (job card → timer → materials → margin card → weekly summary) — these are the minimum viable product.

---

## Functional Requirements

### Job Management

- **FR1:** Users can create a job card by entering job name/type, estimated time (hours + minutes), estimated materials cost, and target margin percentage.
- **FR2:** Users can save a job type as a template with default estimated time, estimated materials, and target margin for reuse on future jobs.
- **FR3:** Users can create a new job card from a saved template, pre-populated with its default values.
- **FR4:** Users can view a list of all jobs organized by status: pending, in progress, and completed.
- **FR5:** Users can edit job card fields on a pending or in-progress job before the job is marked complete.
- **FR6:** Users can delete a pending job card.

### Time Tracking

- **FR7:** Users can start a job timer with a single tap that begins tracking elapsed job time.
- **FR8:** The active job timer continues accumulating time when the app is backgrounded, the screen is locked, or the app is terminated by the OS.
- **FR9:** Users can stop the active job timer with a single tap, recording the final elapsed duration.
- **FR10:** Users can manually adjust the job start time or stop time to correct a missed tap.
- **FR11:** Users can enable an optional drive time timer for a job that tracks travel time separately from job time and includes drive time cost in the job's total labor cost.
- **FR12:** Users can view the currently elapsed time for an active job from the job's in-progress screen.

### Materials Logging

- **FR13:** Users can log a materials expense (dollar amount plus optional text description) during an active job in 3 taps or fewer.
- **FR14:** Users can log multiple materials expenses on a single job at different points during the job.
- **FR15:** Users can view the running total of materials cost logged for the current active job in real time during the job.
- **FR16:** Users can edit or delete a materials entry before the job is marked complete.

### Margin Card

- **FR17:** On job completion, users immediately see a margin card displaying: actual time vs. estimated time, actual materials cost vs. estimated materials cost, calculated labor cost (actual time × hourly rate), total job cost, margin percentage, and target margin percentage.
- **FR18:** The margin card displays a plain-language verdict based on margin vs. target: "On target" (within 5 points of target), "Over budget" (more than 5 points below target), or "Well under budget" (more than 5 points above target).
- **FR19:** Users can share the margin card as an image (PNG screenshot with app branding) via the device's native share sheet.
- **FR20:** Users can navigate to any completed job's margin card from the job history list.

### Analytics & Reporting

- **FR21:** Users receive an automatically generated weekly job-type summary each Monday showing average margin per job type for jobs completed in the prior week.
- **FR22:** The weekly summary identifies up to 3 highest-margin job types and up to 3 lowest-margin job types with plain-language explanations ("Your best job type: gutter cleaning, avg 48% margin").
- **FR23:** Users receive a push notification each Monday morning delivering the weekly summary and linking directly to the in-app report.
- **FR24:** Users can view a historical list of all completed jobs with job name, date, actual time, actual materials, and final margin percentage.
- **FR25:** Users can filter historical job records by job type to see aggregated stats (average margin, average actual time, number of jobs) for that job type.

### Account Setup & Configuration

- **FR26:** Users can set a primary hourly labor rate that applies to their own time on all jobs.
- **FR27:** Users can set one or more additional hourly labor rates for crew members or helpers with different rates.
- **FR28:** Users can set a default target margin percentage that pre-fills on all new job cards.
- **FR29:** Users can configure their preferred currency symbol and time format (12h/24h).
- **FR30:** On first launch, users are guided through setting hourly rate, target margin %, and optionally completing a demo job before creating their first real job.

### Authentication & Account

- **FR31:** Users can create an account using an email address and password.
- **FR32:** Users can log in to an existing account using email and password.
- **FR33:** Users can request a password reset link sent to their registered email address.
- **FR34:** Users can log out of the app, clearing session credentials from the device.
- **FR35:** All job data, settings, and job history persist across app sessions, app updates, and device restarts.
- **FR36:** All user data syncs to the cloud server and is accessible if the user reinstalls the app or switches devices.

---

## Non-Functional Requirements

### Performance

- The app launches to the job creation screen in under 2 seconds on mid-range Android devices (Samsung Galaxy S10 equivalent or newer) as measured on cold start.
- Job timer start and stop actions complete within 200ms of user tap, with no visible lag before the timer state updates.
- The margin card renders within 1 second of the user stopping the job timer.
- Materials log entry completes and updates the running total within 500ms of the user tapping "Done."
- Historical job list with up to 500 entries loads within 1.5 seconds.
- Push notifications for weekly summaries are delivered within 30 minutes of the scheduled 8:00 AM local time send.

### Reliability

- Active job timer state must be durable: if the OS terminates the app, the timer elapsed time is recoverable from persistent device storage with zero data loss.
- All job creation, time tracking, and materials logging must function without any network connectivity. Jobs are stored locally and synced to the cloud when connectivity is restored.
- Data sync to cloud occurs within 30 seconds of network restoration after an offline period, with no user action required.
- Cloud-hosted backend targets 99.9% monthly uptime (measured by provider SLA). Downtime during a user's active job is tolerable as long as local storage prevents data loss.
- Background timer accuracy: ±5 seconds over a 4-hour job (using OS timestamp delta, not in-memory counter).

### Security

- All user financial and job data is encrypted at rest on the device (using OS-level encryption: Android Keystore, iOS Data Protection Class).
- All API traffic uses HTTPS/TLS 1.2+ with certificate pinning.
- User passwords are hashed using bcrypt (minimum cost factor 12) with per-user salt; plaintext passwords are never stored or logged.
- Session tokens expire after 30 days of inactivity; users are prompted to reauthenticate.
- User data is logically isolated: no cross-account data access is possible via API.

### Scalability

- The backend API supports 10,000 concurrent active users with API response times under 500ms at the 95th percentile under normal load, as measured by application performance monitoring.
- The database design supports 5M+ job records without query degradation on the primary job history query (user's jobs sorted by date, filtered by job type).
- Weekly summary computation is pre-computed server-side and cached — not computed on-demand at read time — so it scales independently of concurrent user load.

### Accessibility

- All interactive elements have minimum touch target size of 44×44 dp (Android Material Design specification).
- All interactive elements provide accessibility labels compatible with Android TalkBack and iOS VoiceOver screen readers.
- Text content scales with the device's system font size setting without layout breakage at up to 150% system font scale.
- App passes Android Accessibility Scanner with no critical errors on primary user flows (job card creation, timer start/stop, materials log, margin card).

---

*PRD completed: 2027-01-02*
*Based on: Product Brief (2027-01-02), Market Research (2027-01-01), 143-post r/sweatystartup analysis (Ideafast.pro, pain score 82/100)*
*Decision: BUILD — Score 83/105, Tier 1*
