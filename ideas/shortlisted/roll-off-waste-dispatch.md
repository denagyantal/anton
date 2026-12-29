---
name: Roll-Off Waste Hauler Dispatch Software
description: Dispatch + container tracking for 5-20 truck roll-off waste haulers — currently dispatching on Excel/WhatsApp for 18-22 jobs/day; McLeod/Trimble $5K+/mo but nothing at $99-199/mo for small fleets; first identified 2026-12-18 at 84/105
type: project
---

# Roll-Off Waste Hauler Dispatch Software — Score: 84/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-18
**Decision Status**: NEW

## One-Line Pitch

Dispatch and container tracking for 5-20 truck roll-off waste haulers — replacing Excel, WhatsApp, and a whiteboard at $99-199/mo, filling the gap between spreadsheets and enterprise McLeod/Trimble at $5,000+/mo.

## Problem

Roll-off waste haulers with 5-20 trucks are dispatching 18-22 jobs/day using Excel spreadsheets, WhatsApp, and a whiteboard. When 2-3 same-day orders come in simultaneously, the improvised system breaks down.

Direct from r/TruckDispatchers:
*"I had days where the same truck got 3 different updated times for the same customer because I forgot to change something in the spreadsheet."*

The specific pain points:
- 60-70 containers in rotation across 3 different landfills — tracking container location and status manually
- Same-day order changes cascade through a fragile manual system
- Invoice reconciliation takes 40 minutes every evening (pulling info from texts, spreadsheets, and memory)
- Enterprise alternatives: McLeod, Trimble — $5,000+/mo — a joke for a 7-truck shop

**CurbWaste** exists but serves larger fleets. The $99-299/mo range for 1-10 trucks is unserved.

## Market Evidence

- r/TruckDispatchers: multiple threads confirming identical pain; BID score 9/10
- 650,000+ small carriers in the US; roll-off waste hauling is a dense sub-niche
- LA port dispatchers explicitly stating nothing exists under $5k/mo
- CurbWaste in market confirms demand but serves larger operations
- McLeod/Trimble enterprise pricing creates obvious pricing gap at small fleet level

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | BID 9/10; multiple r/TruckDispatchers threads; 650K+ small carriers; CurbWaste confirms demand |
| Competitor Weakness | 5/5 | 2x | 10 | McLeod/Trimble $5K+/mo vs nothing at $100-300; 7-truck shop has zero options at their price |
| LTD Viability | 4/5 | 2x | 8 | Niche but dense market; sticky recurring dispatch workflow; LTD at $299-499 |
| No Free Tier | 4/5 | 1x | 4 | No free dispatch tool for roll-off haulers |
| Channel Access | 4/5 | 2x | 8 | r/TruckDispatchers, LinkedIn, trucking/waste hauling Facebook groups, NWRA (National Waste & Recycling Association) |
| Content Potential | 3/5 | 1x | 3 | "roll off dispatch software", "waste hauler scheduling software" — niche but clear |
| AppSumo Fit | 3/5 | 2x | 6 | Niche audience may not be AppSumo users; direct outreach via forums better |
| Review Potential | 3/5 | 1x | 3 | Moderate — trucking owners review on G2 |
| MRR Path | 4/5 | 3x | 12 | Dispatch = core daily tool; container tracking = high retention; difficult to leave once operational |
| Build Feasibility | 4/5 | 2x | 8 | Job board + drag-drop schedule + container tracking + driver app + invoice gen = 5-7 weeks |
| Boring Business Bonus | 5/5 | 2x | 10 | Waste hauling = maximum boring |

**Total Weighted Score: 84/105**

## Must-Have Filters
- [x] Problem is real (direct Reddit quotes; dispatch system collapses at scale; CurbWaste validates demand)
- [x] Can build without deep domain expertise (dispatch board + container tracking + mobile app = known stack)
- [x] No dominant affordable player ($99-299/mo range is empty; CurbWaste targets larger fleets)
- [x] Revenue potential > $10K MRR within 12 months (100 small fleets × $99/mo = $9,900/mo)

## Boring Business Fit Check
- ✅ VCs don't invest in roll-off dispatch software for 7-truck shops
- ✅ Roll-off haulers are non-technical dispatchers; they need "it just works, no training"
- ✅ McLeod/Trimble explicitly overpriced for small fleets
- ✅ Real budgets: 7-truck roll-off operations do $500K-$3M revenue; $99-199/mo is trivial
- ✅ Once container tracking history and customer list are in, switching costs are very high

## Product Concept: "RollDispatch" (or "HaulDesk" / "ContainerTrack")

**Pricing**: $99/mo (1-5 trucks, unlimited jobs) / $199/mo (6-20 trucks, all features)
**LTD**: $299 (1-5 trucks, lifetime) / $499 (6-20 trucks)

**Core MVP (5–7 weeks):**
1. **Daily job board** — drag-and-drop schedule by truck; color-coded by status (pending/en-route/delivered/picked-up)
2. **Container tracking** — 60-70 containers: each has an ID, current status, current location (customer address or landfill), last activity
3. **Same-day order management** — new order comes in → system shows available trucks → auto-suggests optimal truck based on proximity and current schedule
4. **Driver mobile app** — simple: see today's route, tap "arrived," tap "dropped," take photo of delivery confirmation
5. **Customer portal** — customer can place new order, request pickup, see container status
6. **Daily invoice generation** — end of day: auto-generate invoices from delivery confirmations; pull tonnage from driver notes

**Phase 2 (MRR upsells):**
- Landfill weight ticket capture — driver photos of landfill weight tickets; auto-entry into P&L
- Route optimization — suggest optimal order of stops to minimize fuel cost
- Multi-landfill tracking — different dump fees by landfill; auto-calculates margin per load
- QuickBooks sync for accounting

**Key Differentiators:**
1. **Container-centric data model** — each container has its own history card (not just a job entry); knows where every container is at all times
2. **Same-day chaos handling** — built for the specific scenario where 3 orders come in simultaneously
3. **Dead-simple driver app** — dispatchers can't train drivers on complex software; this needs to work in 10 minutes
4. **Roll-off specific** — not a generic dispatch tool; understands dumpster/roll-off vocabulary, workflows, and billing patterns

## Target Channels
- r/TruckDispatchers, r/smallbusiness
- LinkedIn: waste hauling, roll-off rental, dumpster business owners
- Facebook: "Roll Off Dumpster Business Owners," "Waste Hauler Business" groups
- NWRA (National Waste & Recycling Association) member community
- Dumpster forum communities (dumpsterforum.com)

## Top Risks
1. CurbWaste could add pricing tier for small fleets (they know this gap exists)
2. Roll-off hauling is regional — need to validate that pain is consistent across regions
3. Driver app adoption friction — truck drivers may resist new tech
4. Market may be smaller than estimated (roll-off is a sub-niche)

## Key Source Links
- https://www.reddit.com/r/TruckDispatchers/comments/1r0wc5m/who_else_is_still_dispatching_roll_off_trucks/
- https://www.reddit.com/r/TruckDispatchers/comments/1m9bqi1/small_dispatch_software/
- https://www.reddit.com/r/TruckDispatchers/comments/1knml9h/any_good_software_for_los_angeles_port_dispatching/

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-18 | 84/105 | reddit-2026-12-18 | First identified — r/TruckDispatchers multiple threads: "same truck got 3 different updated times because I forgot to change something in the spreadsheet"; 18-22 jobs/day on Excel/WhatsApp/whiteboard; 60-70 containers across 3 landfills = tracking collapse; 40-minute evening invoice reconciliation; McLeod/Trimble $5K+/mo = obvious pricing gap; CurbWaste exists but serves larger fleets; BID score 9/10; 650K+ small US carriers; LA port dispatchers saying nothing under $5K/mo; MVP: job board + container tracking + driver app + customer portal + auto-invoice; $99-199/mo for 1-20 trucks; $299-499 LTD; Sources: reddit.com/r/TruckDispatchers/comments/1r0wc5m, reddit.com/r/TruckDispatchers/comments/1m9bqi1, reddit.com/r/TruckDispatchers/comments/1knml9h |
| 2026-12-26 | 84/105 | reddit-2026-12-26 | Stable: SINGLE-source — Reddit: RECONFIRMED verbatim pain from r/TruckDispatchers — 7 roll-off trucks (18-22 jobs/day) on Excel + WhatsApp + whiteboard, same-day orders cause chaos, truck got 3 different updated times from spreadsheet errors; hazmat dispatcher (4 trucks) on "simple calendar" and "getting bad"; LA drayage dispatcher specifically: "enterprise TMS costs more than $5,000/month — how can any trucking company afford that???"; 60-70 containers in rotation + 3 landfills = tracking collapse confirmed; CurbWaste closest comp at higher price point; $99-199/mo for 2-20 truck fleets confirmed as pricing gap; score stable 84/105; Sources: reddit.com/r/TruckDispatchers/comments/1r0wc5m/, reddit.com/r/TruckDispatchers/comments/1m9bqi1/ |
| 2026-12-29 | 86/105 | reddit-2026-12-29 | UP2: SINGLE-source -- Reddit: BID 9/10 (highest possible) confirms same pain -- 7+ trucks dispatching 18-22 jobs/day on Excel/WhatsApp/whiteboard; LA port dispatchers asking separately (national signal, not just one market); only CurbWaste in affordable mid-market; enterprise tools $5K+/mo; MVP scope: mobile-first dispatch board + drag-drop reshuffling + container tracking + auto-invoice from delivery tickets; <$500/mo for 20 trucks; score 84 to 86/105; Sources: reddit.com/r/TruckDispatchers/comments/1r0wc5m/, reddit.com/r/TruckDispatchers/comments/1m9bqi1/, reddit.com/r/TruckDispatchers/comments/1knml9h/ |
