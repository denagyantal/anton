---
stepsCompleted: [step-01-init, step-02-discovery, step-02b-vision, step-02c-executive-summary, step-03-success, step-04-journeys, step-05-domain, step-06-innovation, step-07-project-type, step-08-scoping, step-09-functional, step-10-nonfunctional, step-11-polish, step-12-complete]
inputDocuments:
  - ideas/shortlisted/dance-studio-management.md
  - _bmad-output/planning-artifacts/product-brief-dance-studio-management.md
  - _bmad-output/planning-artifacts/research/market-dance-studio-management-research-2026-12-21.md
workflowType: 'prd'
lastStep: 12
project_name: 'dance-studio-management'
user_name: 'Root'
date: '2026-12-22'
classification:
  projectType: saas_b2b
  domain: small_business_arts_education
  complexity: medium
  projectContext: greenfield
---

# Product Requirements Document: StudioFlow — Dance Studio Management

**Author:** Root
**Date:** 2026-12-22
**Product:** StudioFlow
**Version:** 1.0

---

## Executive Summary

StudioFlow is a flat-rate dance studio management platform targeting the 20,000–35,000 independent US dance studios that are actively seeking an alternative to Jackrabbit Dance's per-student billing model. The platform replaces unpredictable per-student pricing with a single monthly rate — $79/month for unlimited students — while delivering three capabilities the market explicitly requests but no affordable platform currently provides together: a fully integrated recital module with interactive seat maps, two-way parent messaging included at the base tier, and a dedicated Jackrabbit migration concierge that removes the primary reason studios stay on a platform they dislike.

The core insight driving StudioFlow is that the opportunity is not a feature vacuum but a **marketing and execution gap**: Studio Pro offers flat pricing and recital tooling, yet Jackrabbit owns 95% of brand awareness in Facebook communities and search. The first flat-rate platform to own the "Jackrabbit alternative" positioning — through aggressive community participation, SEO content, and AppSumo launch — acquires the most motivated segment in the market: studios currently paying $129–245/month on Jackrabbit who know they're overpaying and lack a credible switching path.

**Launch sequence:** 20–50 beta studios (Months 1–6) → AppSumo LTD at $79 (Month 7) → SEO/community organic growth (Months 8–18). Target: 300 active studios and $15K MRR by Month 12.

### What Makes This Special

Three compounding advantages separate StudioFlow from the competitive field:

1. **Pricing that rewards growth instead of punishing it.** A studio that grows from 95 to 300 students pays the same $79/month on StudioFlow as it did on day one. On Jackrabbit, that journey triggers two pricing tier jumps costing an additional $80–$166/month. This is a calculable, verifiable saving that closes sales conversations in Facebook communities.

2. **Recital season as a retention moat.** The spring recital is the highest-stakes operational moment for any dance studio — and the moment where every existing platform falls short. Studios that run a full recital season on StudioFlow's integrated seat map, costume tracker, and rehearsal scheduler don't go back. No external tools, no SignUpGenius, no Google Sheets. The first recital season is the product's proof-of-value moment and its strongest retention mechanism.

3. **Migration concierge as an acquisition moat.** Data migration from Jackrabbit is the #1 documented reason studios stay on a platform they dislike. StudioFlow is the only platform in the space to market a branded, human-assisted migration service. This directly removes the stickiest objection and creates a durable competitive advantage that cannot be copied without operational investment.

## Project Classification

- **Project Type:** SaaS B2B (web application + iOS/Android parent app)
- **Domain:** Small Business Operations / Arts Education Studio Management
- **Complexity:** Medium — no regulated compliance requirements, but payment processing (PCI-DSS scope), parent-facing mobile app, and high-stakes recital season reliability create meaningful technical requirements
- **Project Context:** Greenfield — new product with no existing codebase

---

## Success Criteria

### User Success

Studio owners succeed on StudioFlow when their monthly software workflow becomes invisible: billing runs automatically without manual student archiving, parent communications land in one place instead of four, and recital season becomes a module to open in January rather than a multi-tool coordination crisis.

**Specific user success states:**

- Studio owner completes full monthly billing cycle (invoices generated, payments collected, delinquencies flagged) without opening a support ticket or manually editing student count
- Studio owner runs a complete spring recital — seat assignments, costume tracking, rehearsal reminders — without touching SignUpGenius, Google Sheets, or WhatsApp
- Studio owner migrates from Jackrabbit and goes live within 3 weeks, with all student records, families, and enrollment history intact
- Dance parent receives enrollment confirmation, invoice, recital seat selection link, and costume measurement request all through a single app login — no channel-switching

**Emotional success markers:**

- "I stopped dreading enrollment season" — billing anxiety eliminated
- "Parents actually read announcements now" — communication consolidation
- "Recital setup took me one afternoon, not three weekends" — operational transformation

### Business Success

| Goal | Target |
|------|--------|
| Active studios (Month 6) | 50 |
| Active studios (Month 12) | 300 |
| MRR (Month 12) | $15,000 |
| AppSumo LTDs sold (first 30 days) | 500+ |
| Jackrabbit-to-StudioFlow conversions (Year 1) | 100+ |

**Leading indicators that predict long-term retention:**

- Parent app activation >60% by Day 30 of studio onboarding
- Studio completes first billing cycle without support contact
- Studio opens recital module before January (indicates readiness for spring)
- Studio refers at least one peer within 90 days

**Channel dominance indicator:** StudioFlow appears as a top-3 mention when studio owners ask "Jackrabbit alternatives" in Dance Studio Owners Association Facebook group (16,000+ members) by Month 9.

### Technical Success

- Zero data integrity failures during Jackrabbit migrations (all student records, families, enrollment history intact post-migration)
- Zero critical recital failures during the first spring season (no data loss, no seat assignment errors, no payment failures)
- Stripe integration processes recurring billing without manual intervention for 100% of studios in first billing cycle
- Parent app achieves <3-second load time on 4G connections for core screens (class schedule, announcements, invoice)
- System handles recital seat selection concurrency (up to 500 parents selecting seats simultaneously during peak enrollment windows) without race conditions or double-booking

### Measurable Outcomes

| Metric | Month 6 | Month 12 |
|--------|---------|---------|
| Parent app activation rate | >60% | >80% |
| Recital module adoption | — | >70% of active studios |
| Post-recital season NPS | — | >40 |
| Monthly studio churn | <5% | <3% |
| Migration completion rate | >80% | >85% |
| Support CSAT | >85% | >90% |
| Capterra rating | — | 4.4+ |

---

## Product Scope

### MVP — Minimum Viable Product

The 5–6 week MVP delivers the three switching triggers in one platform:

**Module 1: Student & Class Management**
- Student enrollment with family/parent account linking
- Class scheduling with calendar view (recurring classes, one-off events)
- Attendance tracking per class session
- Student status management (active, archived, graduated)
- Multi-student family accounts (siblings across different classes)

**Module 2: Flat-Rate Billing**
- Subscription billing (monthly/annual) at a single unlimited-student rate
- Invoice generation and automatic payment collection via Stripe
- Tuition scheduling (recurring, semester, drop-in)
- Payment history and outstanding balance tracking per family
- Basic financial reporting (revenue by month, outstanding invoices)

**Module 3: Recital Management**
- Recital event setup (name, venue, date, performance count)
- Student-to-dance assignments (which students appear in which dances, in what order)
- Interactive seat map with parent self-selection (configurable venue grid)
- Costume tracking: per-student assignments, size collection via parent form, vendor notes
- Rehearsal scheduling integrated with class calendar, with automated parent reminders
- Digital running order (auto-generated from student-dance assignments)
- Quick-change conflict detection (back-to-back dance flag)

**Module 4: Parent Communication & App**
- In-platform two-way messaging (parent-to-studio and broadcast announcements)
- Automated notifications: enrollment confirmations, invoice reminders, class cancellations, recital reminders
- Parent web portal and mobile app (iOS + Android) included at base price — no paywall
- Parent self-service: class schedules, invoice history, costume measurement submission, recital seat selection

**Module 5: Jackrabbit Migration Concierge**
- Jackrabbit CSV export parser (maps Jackrabbit fields to StudioFlow data model)
- Automated student record import with family account linking
- Class and enrollment history import
- Migration checklist with one human-assisted review session per migrating studio
- Parent account invitation flow post-migration

### Growth Features (Post-MVP, Months 7–18)

- Multi-location tier ($129–179/month): centralized billing across locations, consolidated family accounts, location manager roles
- Competition team module: specialized scheduling, fee tracking, travel coordination
- Advanced parent communication: enrollment re-enrollment campaigns, waitlist management, lapsed-student win-back
- Costume vendor integrations (Weissman, Discount Dance Supply)
- Advanced financial reporting: year-over-year comparison, revenue by class type

### Vision (Year 2–3)

- Adjacent market expansion: gymnastics studios, swim schools, cheer studios, martial arts studios
- AI-assisted recital lineup optimization: auto-detect quick-change conflicts, suggest optimal running order
- Recital streaming integration: remote parent viewing with branded ticket storefront
- Annual conference/competition ticket marketplace
- Mobile-first attendance and class management for teachers on-the-go

---

## User Journeys

### Journey 1: Sarah — The Established Owner Switching from Jackrabbit

**Persona:** Sarah M., 42. Suburban Ohio dance studio, 180 active students, 8 years on Jackrabbit.

**Opening Scene — The Trigger:**
October. Sarah's Jackrabbit bill arrives: $129/month. She hit the 251-student tier during August enrollment when summer camp students were still active, then dropped back after archiving them. She's done this dance before — manually archiving students before billing, re-activating after. She opens the Dance Studio Owners Association Facebook group and types: "Anyone found a good Jackrabbit alternative with flat pricing?"

**Rising Action — Discovery:**
A community member replies with StudioFlow's savings calculator link. Sarah enters 180 students; the calculator shows $129/mo (Jackrabbit) vs. $79/mo (StudioFlow) = $600/year savings. She watches a 12-minute YouTube walkthrough of the recital seat map module. "Wait — parents pick their own seats? No more SignUpGenius?" She books a 30-minute live demo.

**Climax — The Migration Decision:**
During the demo, the presenter shows the Jackrabbit CSV import. "You export your students from Jackrabbit, we do the rest — one review session, go live within two weeks." That's the moment. The #1 reason Sarah hasn't switched in two years was "my student data." That objection just evaporated.

**Resolution — The New Reality:**
August (pre-fall enrollment). StudioFlow imports her 180 students, families receive new login invites, classes are configured. September billing cycle runs: 180 invoices sent, 170 auto-paid, 10 follow-up emails sent automatically. She didn't touch it. February: recital module open. Seat map set up for her 300-seat venue. Parents receive a link to self-select seats. March: first recital with no SignUpGenius. Sarah posts in the Facebook group. "Switched from Jackrabbit 6 months ago. Saving $600/year and my recital coordination went from 3 tools to 1."

**Journey reveals requirements for:** Jackrabbit migration concierge, billing automation, recital seat map with parent self-selection, automated notifications, parent app onboarding flow.

---

### Journey 2: Deja — The New Studio Owner Starting Clean

**Persona:** Deja K., 29. Atlanta dance studio, 55 students, opened 8 months ago. First studio; former dance teacher.

**Opening Scene — The Research Moment:**
Deja signs up for Jackrabbit because "that's what everyone uses." She's paying $49/month for her 55 students. Everything works. But she can count: 100 students triggers $89/month. She's growing fast. And next spring is her first recital season — she's heard the horror stories in Facebook groups about seat assignment chaos.

**Rising Action — The Realization:**
Googling "best dance studio software for growth." StudioFlow comparison article: "best for flat-rate pricing." She reads the pricing page: $79/month, unlimited students. She screenshots it. "So I pay the same at 500 students as I do now?" She signs up for the trial. Imports her 55 students manually — takes 45 minutes. First announcement sent to all parents via in-app messaging in week one. Her parents actually respond.

**Climax — The First Recital:**
January. StudioFlow's in-app recital setup wizard guides her through her first recital setup step by step: create event, assign students to dances, upload venue layout, configure parent seat selection. She's done in an afternoon. Parents receive seat selection links via the app. No texts asking "where do I sign up for seats?" — zero. First spring recital runs. She counts the difference from last year's stories: she used exactly one tool for recital coordination.

**Resolution — The Growth Moment:**
Month 7. Deja hits 85 students. She looks at her StudioFlow bill: $79/month. Same as month one. She logs the savings in her head. "I'd be paying $89 on Jackrabbit right now, and I'll be paying $129 by spring." She posts a TikTok: "If you're starting a dance studio, here's the software decision I wish I'd known about."

**Journey reveals requirements for:** Self-service trial signup, manual student import, in-app parent messaging, recital setup wizard/guided flow, pricing calculator, mobile-first parent app.

---

### Journey 3: Marcus — The Dance Parent (Recital Season)

**Persona:** Marcus T., 38. Father of two girls enrolled in dance. Receives a lot of texts from the studio.

**Opening Scene — The Old Way:**
March. Marcus's daughters are in the spring recital. He gets a text: "Go to SignUpGenius to pick your seats." He creates a SignUpGenius account (he doesn't have one). The seat grid is a confusing table. He guesses at which seats are where. Gets a separate email about costume measurements. Logs a third-party vendor site. Texts the studio asking if he has the right size. Gets a reply two days later.

**Rising Action — The New Way:**
March, one year later. The studio is on StudioFlow. Marcus's parent app sends a push notification: "Seat selection is now open for the Spring Recital." He taps the notification. Opens an interactive map of the theater — his wife's preferred section is highlighted. He picks two adjacent seats in Row G. Done in 90 seconds. A second notification arrives a week later: "Costume measurements needed for Lily's jazz costume." He taps it, sees a form with the costume photo, enters her measurements, submits. Done.

**Climax — Recital Night:**
Marcus gets his e-ticket in the app. He knows exactly where his seats are. His daughters' running order is in the app — he knows when to be ready with the camera. He receives a "thank you" broadcast message from the studio owner post-show. He screenshots it and sends it to his wife.

**Resolution — The Advocate:**
Marcus mentions StudioFlow to two other dance parents at pickup. "Their studio is so much more organized this year. They send everything through the app — I never miss anything." Word-of-mouth to other parents that this studio is well-run.

**Journey reveals requirements for:** Parent app push notifications, interactive seat map (parent-facing), costume measurement submission form, e-ticket delivery, recital running order visible in parent app, broadcast messaging.

---

### Journey 4: Studio Administrator (Staff)

**Persona:** Kelsey, 24. Part-time studio admin, 20 hours/week. Manages enrollment inquiries and billing follow-ups.

**Opening Scene — The Billing Week:**
First Monday of the month. Kelsey opens StudioFlow. The billing dashboard shows 180 invoices sent, 162 auto-paid (auto-pay enabled), 18 outstanding. She clicks "outstanding" — StudioFlow has already sent one automated reminder to each family. She reviews the list, identifies 3 families with unusual circumstances (medical, one-off credit), marks them for manual follow-up, sends a batch reminder to the remaining 15. Done in 25 minutes.

**Rising Action — Enrollment Season:**
August. New fall enrollment open. Kelsey uses the enrollment workflow to: create new class sessions, enable online registration via parent portal, process 42 new enrollments as they come in, automatically link siblings to existing family accounts. She fields 12 parent questions via in-app messaging — all answered within the platform.

**Climax — Recital Chaos Avoided:**
February. Kelsey builds the recital in StudioFlow. Assigns 300 students to their dances, sets the running order, uploads the venue layout. The quick-change conflict checker flags 4 students with back-to-back costume changes. She fixes them before they become a recital-night crisis.

**Resolution — The Relief:**
Post-recital. Kelsey runs the recital financial summary in StudioFlow: ticket revenue, costume payment collection. One report, no spreadsheet assembly. The studio owner reviews it on her phone in 5 minutes.

**Journey reveals requirements for:** Admin billing dashboard, automated payment reminders, batch operations, enrollment workflow, in-app staff messaging, quick-change conflict detection, recital financial reporting.

---

### Journey Requirements Summary

| Journey | Capabilities Revealed |
|---------|----------------------|
| Sarah (Jackrabbit migrator) | Migration concierge, billing automation, recital seat map, automated notifications, parent app onboarding |
| Deja (new owner) | Trial signup, manual import, in-app messaging, recital setup wizard, pricing calculator |
| Marcus (parent) | Parent app push notifications, interactive seat map, costume measurement form, e-ticket, running order view |
| Kelsey (admin) | Billing dashboard, automated reminders, batch operations, enrollment workflow, conflict detection, recital reporting |

---

## SaaS B2B Specific Requirements

### Project-Type Overview

StudioFlow is a multi-tenant SaaS B2B platform serving dance studio businesses as tenants. Each studio is a fully isolated tenant with its own student records, billing data, parent accounts, and recital content. Studio staff and owners access a web dashboard; dance parents access a branded web portal and iOS/Android mobile app. The platform is a revenue-critical tool for studio operations — billing runs on it, recitals depend on it.

### Technical Architecture Considerations

**Multi-Tenancy Model:**
- Tenant isolation at the data layer: each studio's records are logically isolated (shared database with tenant ID partitioning is acceptable for MVP; row-level security enforced)
- Studio admins cannot access data from other studios; no cross-tenant data leakage is permissible
- Each studio gets a subdomain or unique URL for their parent portal (e.g., `studio-name.studioflow.app`)

**Authentication & Authorization:**
- Role-based access control with three roles at MVP: Studio Owner (full access), Staff (operational access, no billing settings), Parent (read-only own family data + recital interactions)
- Studio owners can invite staff and manage role assignments
- Parents authenticate via email magic link or email/password; OAuth (Google) is a V2 addition
- JWT-based session management with appropriate expiry

**Tenant Model:**
- Single-studio subscription at MVP ($79/month, unlimited students)
- Studio account has one or more owner-admins, multiple staff users, unlimited parent accounts
- Parent accounts linked to one studio at MVP; multi-studio parent accounts (sibling enrolled at different studios) are V2

**Permission Matrix:**

| Action | Studio Owner | Staff | Parent |
|--------|-------------|-------|--------|
| Manage billing | ✅ | ❌ | ❌ |
| Manage students | ✅ | ✅ | ❌ |
| View class schedules | ✅ | ✅ | ✅ (own children) |
| Mark attendance | ✅ | ✅ | ❌ |
| Send announcements | ✅ | ✅ | ❌ |
| Reply to messages | ✅ | ✅ | ✅ |
| Manage recital | ✅ | ✅ | ❌ |
| Select recital seats | ❌ | ❌ | ✅ |
| Submit costume measurements | ❌ | ❌ | ✅ |
| View own invoices | ✅ | ❌ | ✅ |

**Stripe Integration:**
- Stripe Billing for recurring subscription management (studio subscriptions)
- Stripe Payment Intents for parent tuition and recital ticket payments
- Webhook handling for payment events (success, failure, dispute)
- PCI-DSS compliance achieved via Stripe Elements (no raw card data touches StudioFlow servers)

### Implementation Considerations

**Mobile App (iOS + Android):**
- React Native or Flutter for cross-platform parent app (parent app is the deliverable, not a studio management app)
- Push notifications required (enrollment confirmations, payment reminders, recital seat selection open, costume deadline reminders)
- Offline-capable class schedule viewing (parents may check schedules without connectivity)
- App Store / Google Play publishing pipeline required at MVP launch

**Deployment:**
- Cloud deployment (AWS, GCP, or Vercel/Railway for MVP simplicity)
- Managed PostgreSQL database with daily backups
- CDN for static assets (seat map images, costume photos)
- Environment separation: staging + production

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Revenue-MVP — the product must process real payments and run a real recital before it can be considered validated. A trial-only MVP misses the two moments that build retention: the first billing cycle and the first recital season.

**Resource Requirements:** 1–2 full-stack developers + 1 mobile developer (or React Native generalist covering both) + product/design support. 5–6 week build timeline is achievable if scope is held to the five modules defined above.

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Studio owner onboarding (account creation, studio setup, class configuration)
- Student enrollment and family account management
- Monthly billing cycle (invoice generation, automatic collection, delinquency reminders)
- Recital setup through execution (seat map, costume tracking, rehearsal scheduling, running order)
- Parent app activation and ongoing engagement (class schedules, announcements, invoice payment, recital interactions)
- Jackrabbit migration concierge (CSV import, human-assisted review, go-live)

**Must-Have Capabilities:**
- Student/class management with attendance
- Flat-rate billing via Stripe
- Recital module (seat map with parent self-selection, costume tracking, rehearsal calendar)
- In-platform parent messaging (two-way + broadcasts)
- Parent web portal + iOS/Android app
- Jackrabbit CSV import with family linking
- Role-based access (owner, staff, parent)
- Automated notifications (enrollment, invoice, recital)

### Post-MVP Features

**Phase 2 (Post-MVP, Months 7–18):**
- Multi-location management (centralized billing, location manager role)
- Competition team module
- Advanced enrollment workflows (waitlist management, automated re-enrollment)
- Costume vendor integrations (Weissman, Discount Dance Supply)
- Advanced financial reporting

**Phase 3 (Expansion, Year 2–3):**
- Adjacent market modules (gymnastics, cheer, swim, martial arts)
- AI-assisted recital lineup optimization
- Recital livestream integration
- Consumer marketplace (public class discovery and booking)
- Annual conference / competition ticket marketplace

### Risk Mitigation Strategy

**Technical Risks:**
- *Recital seat map concurrency:* Use optimistic locking or reservation hold pattern to prevent double-booking during peak parent seat-selection windows. Load-test before first studio recital season.
- *Mobile app distribution timeline:* App Store review cycles (Apple: 1–3 days, Google: hours) must be factored into MVP launch schedule. Submit for review 2 weeks before planned beta launch.
- *Stripe webhook reliability:* Implement idempotent webhook handling; store raw webhook payloads for replay. Never update billing state without webhook confirmation.

**Market Risks:**
- *Studio Pro awareness:* StudioFlow's primary risk is that its actual competitor (Studio Pro) already has flat pricing and recital tooling. Mitigation: own the "Jackrabbit alternative" SEO/community positioning before Studio Pro does; migration concierge is unique and cannot be copied quickly.
- *Jackrabbit response:* Low probability (Jackrabbit has shown no flat-rate pricing intent), but AppSumo launch pre-commits LTD buyers and builds a community moat before any competitive response.

**Resource Risks:**
- *5–6 week timeline pressure:* If build runs long, cut recital module to basic running order management (defer seat map to Week 8–10). Billing + student management + parent messaging is a viable minimum; recital is the differentiator but can follow a beta release.
- *Migration concierge capacity:* At scale, manual migrations are a bottleneck. Build the CSV parser automation to handle 90% of migration work automatically; human review is for data anomaly resolution only.

---

## Functional Requirements

### Student & Class Management

- FR1: Studio owner can create and configure classes with recurring schedule, capacity, and age/level assignments
- FR2: Studio staff can enroll students in classes with automatic family account linking
- FR3: Studio staff can record class attendance per student per session
- FR4: Studio owner can manage student status transitions (active, archived, graduated, waitlisted)
- FR5: Studio staff can view a student's complete enrollment history, attendance record, and outstanding balance from a single profile
- FR6: Studio staff can create family accounts that link multiple enrolled siblings under a single parent login
- FR7: Studio owner can configure class types, pricing schedules, and recurring billing amounts per class

### Flat-Rate Billing & Payments

- FR8: Studio owner can configure a studio subscription at a flat monthly or annual rate covering unlimited students
- FR9: System can automatically generate invoices for enrolled families on a configured billing cycle (monthly, semester, drop-in)
- FR10: Parents can pay invoices via credit/debit card through the parent portal using stored payment methods
- FR11: System can automatically retry failed payments and send delinquency notifications to families after configurable intervals
- FR12: Studio owner can view a billing dashboard showing total revenue, outstanding balances, and payment collection rate for any period
- FR13: Studio owner can manually apply credits, discounts, or adjustments to individual family accounts
- FR14: System can generate payment receipts and send them automatically to families upon successful payment

### Recital Management

- FR15: Studio owner can create a recital event with venue details, performance dates, and multiple show configurations
- FR16: Studio staff can assign students to individual dances within a recital and define the running order per dance
- FR17: System can generate a digital running order document from student-dance assignments with quick-change conflict detection
- FR18: Studio staff can configure a venue seat map with customizable rows, sections, and seat labels
- FR19: Parents can self-select recital seats through the parent portal using the interactive venue seat map
- FR20: System enforces seat availability in real time, preventing double-booking during concurrent parent seat selection
- FR21: Studio staff can track costume assignments per student, including size, color, vendor, and ordering status
- FR22: Parents can submit costume measurements through the parent portal in response to a studio-sent measurement request
- FR23: Studio staff can schedule rehearsals linked to the class calendar and send automated rehearsal reminder notifications to enrolled families
- FR24: Studio owner can view recital financial summary (ticket revenue, costume payment collection, outstanding balances) in a single report

### Parent Communication & App

- FR25: Studio owner and staff can send broadcast announcements to all studio families, a specific class, or individual families via in-platform messaging
- FR26: Parents can reply to studio messages and receive responses within the parent portal and mobile app
- FR27: System can send automated push notifications and email notifications for enrollment confirmations, invoice reminders, class cancellations, and recital milestones
- FR28: Parents can access their child's class schedule, attendance history, and upcoming events through the parent portal
- FR29: Parents can view and pay outstanding invoices through the parent portal and mobile app
- FR30: Parents can receive recital e-tickets and view their confirmed seat assignments in the mobile app
- FR31: Parents can configure notification preferences (email, push, in-app) for each notification type

### Jackrabbit Migration Concierge

- FR32: Studio owner can upload a Jackrabbit CSV export and receive an automated import preview mapping Jackrabbit fields to StudioFlow data model
- FR33: System can automatically link imported student records to family accounts based on shared parent contact information
- FR34: Studio owner can review a migration checklist before go-live, with data validation results and anomaly flags
- FR35: Studio owner can invite existing parents to create StudioFlow accounts post-migration via a bulk invitation with personalized links
- FR36: Studio owner can access a migration support session (human-assisted review) through a scheduled booking flow

### Studio Administration

- FR37: Studio owner can invite staff members and assign them role-based access (owner, admin, staff)
- FR38: Studio owner can configure studio profile details (name, logo, contact information, timezone) reflected in parent-facing communications and portal
- FR39: Studio owner can view a studio-level dashboard showing enrollment count, upcoming classes, revenue summary, and pending action items
- FR40: Studio staff can search students, families, and classes by name, enrollment status, or class assignment
- FR41: System can generate and export class roster reports, attendance summaries, and billing reconciliation reports in CSV format

---

## Non-Functional Requirements

### Performance

- Parent app core screens (class schedule, announcements, invoice) must load within 3 seconds on a 4G connection (25 Mbps simulated throughput)
- Recital seat map must render and reflect real-time seat availability within 2 seconds for venues up to 1,000 seats
- Billing cycle invoice generation must complete within 5 minutes for a studio with up to 500 enrolled students
- System must support concurrent seat selection from up to 500 parents without race conditions or double-booking (enforced at the database layer with optimistic locking)

### Security

- All data transmitted between client and server encrypted via TLS 1.2+; no plaintext HTTP allowed
- Payment card data never touches StudioFlow servers; Stripe Elements handles card capture directly (PCI-DSS SAQ A scope only)
- Student records and family PII (name, email, phone, address) encrypted at rest in the database
- Role-based access control enforced server-side on every API endpoint; no client-side permission enforcement relied upon
- Multi-tenant data isolation enforced at the database query layer; row-level security or equivalent tenant partitioning prevents cross-studio data access
- Password reset flows use time-limited, single-use tokens; magic link sessions expire after 15 minutes
- All authentication events, permission changes, and billing actions logged in an immutable audit trail

### Scalability

- Platform must support 1,000 active studio tenants within the same infrastructure deployment without architectural changes
- Each studio may have up to 2,000 enrolled students and 5,000 parent accounts without per-studio performance degradation
- Recital seat map must handle 500 concurrent parents accessing the same event's seat selection without data corruption
- Background jobs (billing cycle processing, bulk notifications) must be queued and processed asynchronously without blocking web request handling

### Reliability

- Platform must achieve 99.5% uptime measured monthly (excluding scheduled maintenance windows communicated 48 hours in advance)
- Recital season (February–May) is designated a zero-planned-downtime window; no deployments during peak recital hours (6–10 PM local studio time) without explicit rollback capability
- Stripe webhook processing must be idempotent; failed webhooks must be retried automatically for up to 72 hours before alerting
- Database backups must run daily with point-in-time recovery capability; maximum data loss of 24 hours in a catastrophic failure scenario

### Integration

- Stripe: subscription billing (studio MRR) and payment intents (parent tuition/recital tickets); webhook integration for payment lifecycle events
- iOS App Store and Google Play: parent app distributed through native app stores; push notification delivery via APNs (Apple) and FCM (Google)
- Email delivery: transactional email via SendGrid or equivalent with SPF/DKIM authentication; delivery rate >98% for studio domain sends
- Jackrabbit CSV export: parser must handle Jackrabbit's current export format (as of 2026) for student records, family contacts, enrollment history, and billing notes

---

## Appendix: Research Foundation

This PRD is grounded in the following market research and community signals:

- **Market size:** 14,600–52,600 US dance studios (various methodologies); global software market USD 343–633M at 8–10% CAGR
- **Competitor pricing (verified December 2026):**
  - Jackrabbit Dance: $49–$245+/month per active student tier
  - Studio Pro: $49–$79/month flat (most credible existing flat-rate alternative)
  - Akada: $60/month flat but no recital module depth
  - The Studio Director: $39–$169/month per tier
- **Community channels:** Dance Studio Owners Association Facebook group (16,000+ members), Dance Business Network, r/DanceTeacher
- **Migration barrier:** Data migration from Jackrabbit cited as #1 reason studios stay on platform despite dissatisfaction
- **Recital pain documented across:** Capterra reviews, Reddit, Facebook community posts — studios universally using 3–5 external tools for recital coordination
- **LTD viability:** At 200 students, Jackrabbit costs $129–169/month. StudioFlow at $79 LTD pays back in under 1 month — exceptionally strong AppSumo value proposition

**Primary sources:**
- Jackrabbit pricing: capterra.com/p/93349/Jackrabbit-Dance/pricing/
- Studio Pro: capterra.com/p/131996/DanceStudio-Pro/
- Market sizing: verifiedmarketreports.com (USD 343M, 9.8% CAGR)
- Studio count: companydata.com/usa/dance-studios/
- Switching context: usepresently.com/switching-from-jackrabbit
- Competitor analysis: swyvel.io/blog/best-jackrabbit-dance-alternative-in-2026-why-studios-are-switching/

---

**PRD completed:** 2026-12-22
**Next step:** Create Architecture (`create-architecture`) — this PRD provides the foundation for technical stack decisions, data model design, and API specifications.
