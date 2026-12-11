---
name: Contractor Change Order Capture
description: Standalone mobile app for on-site contractor estimate signing and change order capture — customer signs on screen, PDF emailed to both parties, invoice triggered automatically; first identified 2026-12-09 at 87/105
type: shortlisted
---

# Contractor Change Order Capture — Score: 87/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-09
**Decision Status**: NEW

## One-Line Pitch

Stop losing $500/job on verbal "while you're here" work — the customer types a price, signs on your screen, gets a PDF instantly, and an invoice is triggered before you leave the job site.

## Problem

Contractors lose thousands of dollars monthly on verbal change orders. The pattern:
- Customer says "while you're here, can you fix this?"
- Work gets done
- Billing gets forgotten or the customer disputes it ("I didn't agree to that price")
- Contractor backs down to avoid confrontation and eats the cost

On-site estimates sent later go cold — leads drop off within 24 hours if the customer doesn't sign something immediately.

Existing FSM tools (Jobber, ServiceTitan, Housecall Pro) don't have fast on-site capture as their UX focus — it's buried under 5+ screens. The workflow is: open app → navigate to customer → create new job → add line items → send estimate → wait for signature. By the time the tech finishes this, the moment is lost.

**Validation**: One builder built this exact MVP in 3 weeks — customer types price, signs on screen, gets PDF. First revenue at $49 from cold outreach. DonePacket launched on Android 2026 targeting the same exact workflow. Multiple concurrent builders validating the same angle.

## Market Evidence

- Millions of solo contractors and small trade firms in the US doing "while you're here" work daily
- Builder validated MVP concept with paying customers in 3 weeks (r/microsaas)
- DonePacket: Android app for signed job packets and PDF proof, launched 2026
- Tech4LocalBusiness (IH post): lightweight field trade contractor tool built for on-site signing — getting feedback
- Universal pain: every contractor who does change order work loses money on it
- Very easy to find customers via r/Contractor, r/sweatystartup, local Facebook contractor groups

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | First revenue in 3 weeks; DonePacket launched — multi-builder signal |
| Competitor Weakness | 4/5 | 2x | 8 | FSM tools bury signing 5 screens deep; DonePacket is very early stage |
| LTD Viability | 5/5 | 2x | 10 | $59 LTD = "stop losing $500/job on verbal agreements" sells itself |
| No Free Tier | 4/5 | 1x | 4 | No free change order signing tools |
| Channel Access | 4/5 | 2x | 8 | r/Contractor, r/sweatystartup, r/microsaas, local trade FB groups |
| Content Potential | 3/5 | 1x | 3 | "change order app", "contractor estimate signing", "on-site contract" |
| AppSumo Fit | 4/5 | 2x | 8 | ROI story is immediate; "pays for itself on first job" = strong AppSumo pitch |
| Review Potential | 4/5 | 1x | 4 | Contractors are vocal reviewers when tool saves them real money |
| MRR Path | 4/5 | 3x | 12 | QBO connect + Stripe integration = natural monthly stickiness; feature additions justify ongoing |
| Build Feasibility | 5/5 | 2x | 10 | MVP is narrow: line items + signature + PDF + email = 1–2 weeks to working prototype |
| Boring Business Bonus | 4/5 | 2x | 8 | Contracting = boring |

**Total: 87/105**

## Must-Have Filters

- [x] Problem is real (every contractor who does change-order work loses money on it)
- [x] Can build without deep domain expertise (mobile form + e-signature + PDF = standard patterns)
- [x] Market is not dominated by a single unbeatable player (DonePacket is early; FSM tools don't focus here)
- [x] Revenue potential > $10K MRR within 12 months (millions of contractors at $19/mo)

## Boring Business Fit Check

- VCs ignore standalone change-order tools (too small for them) — good
- Non-technical customers — good
- Existing software doesn't solve this specifically — good
- Contractors have real budgets ($500/month on tools already) — good
- Churn low once a contractor has their first dispute resolved — sticky

## Product Concept

**MVP (1–2 weeks):**
1. Open app → "New Change Order"
2. Add line items (voice or typed)
3. Customer signs on phone/tablet screen
4. PDF generated → emailed to both customer and contractor
5. Invoice triggered in Stripe (or manual "collect now" button)
6. Works offline (syncs when back on signal)

**Post-MVP additions:**
- QBO integration (auto-create invoice in QuickBooks)
- Change order history by customer
- Photo evidence attachment
- Customer portal to view signed documents

**Pricing:**
- LTD: $59 (solo) / $89 (up to 5 users)
- Subscription: $19/mo per contractor

## Key Differentiators

1. **Zero learning curve** — the whole app is "New Change Order → line items → customer signs → done"
2. **Offline mode** — works in basements and rural sites without signal
3. **Positioned as "stop losing money"** — not "another tool to manage"
4. **Standalone** — not buried inside a full FSM; can use alongside any existing tools

## Target Channels

- r/Contractor, r/sweatystartup, r/ContractorsUS, r/microsaas
- Facebook groups: contractor and trades groups (100K+ combined)
- Cold DM to contractors who post about lost change orders
- AppSumo (ROI story = strong AppSumo category)

## Top 3 Risks

1. Full FSM tools (Jobber, ServiceTitan) will add this feature — narrow moat unless deep QBO/Stripe integration
2. DonePacket is a direct early-stage competitor — race to PMF and distribution
3. Low ACV ($19/mo) requires 500+ customers for meaningful MRR — volume play

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-09 | 87/105 | reddit | First identified — builder validated MVP with real revenue in 3 weeks; DonePacket Android launch = multi-player signal; highest build feasibility score (5/5) of any Tier 1 idea today |
| 2026-12-11 | 88/105 | reddit-2026-12-11, hn-indiehackers-2026-12-11 | ↑1: DUAL-source — Reddit: contractor change order and unapproved scope pain reconfirmed across r/Contractor, r/sweatystartup; HN/IH: builder doing change order capture as standalone tool = multi-player signal strengthened; PRD already completed (BMAD pipeline active); DonePacket confirmed as main direct-stage competitor; score ↑1 to 88/105; NOTE: BMAD pipeline active — PRD at _bmad-output/planning-artifacts/prd-contractor-change-order-capture.md |
