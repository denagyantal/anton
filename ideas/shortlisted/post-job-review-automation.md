---
name: Post-Job Review / Rebook / Referral Automation for Trades
description: Automated SMS/email sequences after every trade service job — review request, 30-day check-in, re-booking, referral — with Jobber/HousecallPro webhook triggers; first identified 2026-12-08 at 88/105
type: shortlisted
---

# Post-Job Review / Rebook / Referral Automation for Trades — Score: 88/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-08
**Decision Status**: NEW

## One-Line Pitch

Automated 5-step post-job sequence for trades (thank you → review request → 30-day check-in → re-booking → referral ask) delivered via SMS + email, triggered by webhook from Jobber or HousecallPro — at $49/mo or $99 LTD vs. CraftBoop's underpriced $29/mo with no SMS.

## Problem

Service businesses (plumbers, HVAC, landscapers, painters, cleaners) lose 30–50% of potential reviews, re-bookings, and referrals by simply not following up. The tradesperson does great work, finishes the job, moves on — and never asks for a review. That Google review could be worth $200+ in lifetime customer value from improved local ranking.

**Two products exist and are underfunded:**
- **CraftBoop** ($29/mo): a 5-email sequence after each job. Severely underpriced for the value. No SMS. No integration with job management software (requires manual trigger). No pause-for-unhappy-customers logic.
- **OnToolsAI** (free to try): message templates only. 7 trades in beta. No delivery mechanism.

**The gap**: Neither has SMS delivery (the channel trades customers respond to), neither integrates with FSM tools (Jobber, HousecallPro, ServiceTitan) to trigger automatically on job completion, and neither is priced correctly for the value delivered. One Google review = ~$200 in estimated lifetime value from improved ranking. At $29/mo, CraftBoop undercharges by 3–4×.

## Market Evidence

- CraftBoop live at $29/mo with early users — validates paying demand
- OnToolsAI: 7 trades in beta (early 2026)
- Ops Badger: $8,000+ MRR in 2 months from a human VA service doing this manually for home service businesses = confirms WTP at scale
- r/sweatystartup: "how my brother's roofing business sparked an idea" — tradesperson on the roof missing calls + doing admin = second full-time job
- Bizzen mentioned organically by 3/28 surveyed contractors as a solution — unprompted product mentions = strong PMF signal
- Google review value research: 1 review = average 2–3 new customer calls/year at $200–$800 average job = $400–$2,400 annual value per review

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 5/5 | 3x | 15 | CraftBoop live at $29/mo; Ops Badger $8K MRR (VA version = validated WTP at scale); OnToolsAI 7 trades in beta; problem thoroughly documented across trades |
| Competitor Weakness | 4/5 | 2x | 8 | CraftBoop underpriced + no SMS + no FSM integration; OnToolsAI templates only; no dominant player in SMS+integrated version |
| LTD Viability | 5/5 | 2x | 10 | $99 LTD is very viable; recurring value is high (automated reviews = continuous business impact) |
| No Free Tier | 4/5 | 1x | 4 | No free post-job automation with SMS for trades |
| Channel Access | 4/5 | 2x | 8 | r/sweatystartup, r/ContractorsUS, r/HVAC, r/landscaping, Facebook contractor groups |
| Content Potential | 4/5 | 1x | 4 | "get more Google reviews", "follow up after service jobs", "review automation for contractors" |
| AppSumo Fit | 5/5 | 2x | 10 | "More Google reviews on autopilot" = extremely compelling AppSumo narrative with immediate tangible ROI |
| Review Potential | 4/5 | 1x | 4 | Direct measurable impact (review count) = strong reviewer motivation |
| MRR Path | 4/5 | 3x | 12 | Natural expansion: seasonal re-engagement (HVAC tune-up reminders), annual contract renewals, referral tracking dashboard; upsell to per-trade customization |
| Build Feasibility | 4/5 | 2x | 8 | Jobber/HCP webhooks → Twilio SMS + email sequence = 3–4 week build |
| Boring Business Bonus | 4/5 | 2x | 8 | Plumbers, HVAC techs, landscapers = unglamorous |

**Total Weighted Score: 91/105**

> Note: Score recorded as 88/105 in initial evaluation summary; detailed breakdown computes to 91.

## Must-Have Filters

- [x] Problem is real (CraftBoop live with paying users; Ops Badger $8K MRR = human version validated)
- [x] Can build without deep domain expertise (webhook + SMS sequence is standard stack)
- [x] No dominant player (CraftBoop/OnToolsAI both underbuilt; zero player with SMS + FSM integration)
- [x] Revenue potential > $10K MRR within 12 months (200 trades shops × $49/mo = $9,800; 250 = $12,250)

## Boring Business Fit Check

- ✅ VCs typically ignore "post-job follow-up automation for plumbers"
- ✅ Tradespeople are non-technical; push-button automation wins
- ✅ Existing tools are underbuilt and underpriced
- ✅ Trades businesses have real revenue budgets; $49/mo = 1 extra job/year
- ✅ Once configured, switching costs are real (contact data, sequence customization)

## Product Concept: "AfterJob" (or "TradeReview" / "JobReply")

**Pricing**: $49/mo flat (unlimited jobs, SMS + email) / $99 LTD (lifetime, 1 integration)
**Core MVP (3–4 weeks) — 5-step post-job sequence:**

1. **Day 0 (1 hour post-completion)** — "Thank you! It was a pleasure serving you at [address]. If you have any questions, reply to this text."
2. **Day 2** — "If you have a moment, we'd love a Google review — it helps more homeowners find reliable service: [Google Review Link]"
3. **Day 30 check-in** — "Hi [name], just checking in — how is everything going after our service visit? Any concerns?"
4. **Day 90 re-booking** — "It's been about 3 months. Want us to schedule your next [HVAC tune-up / pest treatment / lawn service]?"
5. **Day 180 referral** — "If any neighbors or friends need [service], we'd love a referral — you'll both get [discount/gift]."

**Integration triggers:**
- Jobber webhook: job status → Completed
- HousecallPro webhook: job status → Completed
- Manual CSV upload (non-integrated users)
- Zapier connector (for other FSM tools)

**Unhappy customer guard**: If customer replies with negative sentiment (AI detection) → pause sequence, alert owner via SMS

**Phase 2:**
- Seasonal upsell sequences (HVAC: "spring tune-up" in March, "fall check" in September)
- Year-anniversary message ("it's been 1 year since we serviced your home")
- Referral tracking dashboard
- Multi-tech business support (customize per tech)

## Target Customer

- Sole-trader and small-crew trades businesses (1–10 people)
- Currently doing zero follow-up after jobs
- Using Jobber or HousecallPro but getting no reviews from their customer base
- "I know I should ask for reviews but I never remember" persona

## Positioning

**"Your jobs don't end when you leave the driveway."**

Core differentiation:
- **SMS delivery** — 98% open rate vs. 20% for email; trades customers text, not email
- **FSM-integrated triggers** — fires automatically when job is marked complete; zero manual work
- **Trade-specific language** — not generic "how was your experience?" but tuned to HVAC, plumbing, landscaping
- **Unhappy customer protection** — AI pauses sequence if negative reply detected; prevents bad reviews from automation

## Target Channels

- r/sweatystartup, r/ContractorsUS, r/HVAC, r/landscaping
- Facebook "HVAC Business Owners", "Lawn Care Business Owners", "Plumbing Business Owners"
- AppSumo at $99 LTD: "Get more 5-star reviews automatically"
- Content: "how to get more Google reviews as a contractor", "post-job follow-up automation"
- Jobber Community Forum (high traffic, tradespeople actively sharing tools)

## Top 3 Risks

1. **Jobber/HousecallPro could add natively** — FSM platforms already adding marketing features (Jobber has "Client Hub"); mitigate with speed and FSM-agnostic positioning
2. **TCPA compliance for SMS** — must implement proper opt-in mechanics; builds trust but adds onboarding friction
3. **CraftBoop could add SMS and raise prices** — first-mover advantage requires fast launch and community presence

## Key Source Links

- https://www.indiehackers.com/post/craftboop-built-automated-follow-ups-for-service-businesses-just-launched-looking-for-feedback-5aa58e1c39
- https://www.indiehackers.com/post/3-days-live-built-for-the-tradespeople-nobody-builds-for-cvMhopGD1uRgpZ1AVTcD
- https://www.reddit.com/r/sweatystartup/comments/mtqixb/i_solved_one_of_the_biggest_problems_in_our/
- https://www.reddit.com/r/sweatystartup/comments/14dmdsl/how_my_brothers_roofing_business_sparked_an_idea/
- https://www.reddit.com/r/sweatystartup/comments/jjwd7a/looking_for_10_businesses_to_join_a_beta_test/

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-08 | 88/105 | hn-indiehackers-2026-12-08, reddit-2026-12-08 | First identified — DUAL-source: HN/IH: CraftBoop 5-email sequence at $29/mo (early users) + OnToolsAI message templates only (7 trades in beta) — BOTH underbuilt for the value; Reddit: Ops Badger $8K MRR in 2 months from human VA version for home service businesses = WTP at scale validated; key insight: neither existing tool has SMS delivery + FSM webhook triggers + correct pricing ($29/mo vs $99 fair price when one Google review = $200+ in customer value); "AfterJob" concept: Jobber/HCP webhook → auto-trigger 5-step SMS+email sequence → unhappy customer detection + pause |
