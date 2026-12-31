---
name: Drayage / Port-Specific Trucking Dispatch
description: Dispatch software for small drayage fleets (1–10 trucks) near major US ports — port appointment scheduling, per-diem alerts, container tracking, chassis management at $99–299/mo vs $3,000–10,000+/mo incumbent tools; first identified 2026-12-31 at 81/105
type: project
---

# Drayage / Port-Specific Trucking Dispatch — Score: 81/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-31
**Decision Status**: NEW

## One-Line Pitch

Purpose-built dispatch tool for small drayage fleets (1–10 trucks) near major US ports — port appointment windows, per-diem fee alerts, container tracking, driver app for gate-in/gate-out — at $99–299/mo vs $3,000–10,000+/mo enterprise incumbents.

## Problem

LA port drayage dispatcher with a small fleet explicitly states: *"I've been wishing for a good software to use, but none of them could really satisfy my need. AND THEY ARE EXPENSIVE!!! I think it's a joke, how can any trucking company afford a software that's more than $5000 per month???"*

Drayage has unique workflows that generic TMS and FSM tools miss entirely:
- **Port appointment windows**: containers must be picked up and returned within tight deadlines or per-diem fees accumulate
- **Container tracking by number**: which container is on which truck, at which terminal, returning to which destination
- **Chassis pool management**: which chassis belongs to which pool; availability varies daily
- **Per-diem alert system**: missed appointments cost $50–200+/day per container; a few missed alerts/week = thousands in losses
- **Driver app for gate-in/gate-out confirmation**: drivers entering and exiting port terminals need to log timestamps and reference numbers

Generic tools (Turvo, project44, Cargowise) are enterprise-priced at $3,000–$10,000+/mo and built for large 3PLs, not 1–10 truck independent drayage operations near US ports.

## Market Evidence

- Reddit r/TruckDispatchers: explicit complaint from LA port dispatcher with strong community response (5 upvotes + comments with others describing identical situations)
- 650,000+ small carriers in the US; major ports (LA/Long Beach, NJ/NY, Houston, Savannah, Seattle) each have dozens to hundreds of small drayage operations
- Per-diem and demurrage costs at US ports have increased significantly post-COVID; small operators are most exposed
- Numeo.ai State of Carrier Technology 2026 report: technology adoption in small drayage fleets is lowest in trucking
- Source: https://www.reddit.com/r/TruckDispatchers/comments/1knml9h/any_good_software_for_los_angeles_port_dispatching/

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | Explicit complaint; 650K+ small carriers; per-diem = quantifiable recurring loss |
| Competitor Weakness | 5/5 | 2x | 10 | Enterprise tools $3K–$10K+/mo; no affordable option exists |
| LTD Viability | 3/5 | 2x | 6 | Recurring SaaS is natural; dispatch board core could do LTD |
| No Free Tier | 5/5 | 1x | 5 | No free or affordable tool exists for this workflow |
| Channel Access | 3/5 | 2x | 6 | r/TruckDispatchers, LinkedIn port/drayage communities, port carrier Facebook groups |
| Content Potential | 3/5 | 1x | 3 | "drayage software", "port trucking dispatch software", "LA port TMS" |
| AppSumo Fit | 2/5 | 2x | 4 | Niche B2B; logistics buyers not typical AppSumo audience |
| Review Potential | 4/5 | 1x | 4 | Dispatcher community is vocal when pain is real |
| MRR Path | 5/5 | 3x | 15 | $99–299/mo; immediate ROI from per-diem savings; no annual contract = easy to trial |
| Build Feasibility | 3/5 | 2x | 6 | Port appointment + chassis tracking = moderate complexity |
| Boring Business Bonus | 5/5 | 2x | 10 | Container trucking/port dispatch = deeply unglamorous |

**Total Weighted Score: 81/105**

## Must-Have Filters
- [x] Problem is real (explicit Reddit complaint + community validation + quantifiable per-diem losses)
- [x] Can build without deep domain expertise (dispatch board + container/chassis tracking = known patterns)
- [x] No dominant affordable player (enterprise tools only at $3K–$10K+/mo)
- [x] Revenue potential > $10K MRR within 12 months (100 small fleets × $99–199/mo = $10K–$20K/mo)

## Boring Business Fit Check
- ✅ VCs don't invest in drayage dispatch software for 5-truck fleets
- ✅ Port trucking operators are non-technical; they want something that just works
- ✅ Existing software is enterprise-only or non-existent at this tier
- ✅ Small drayage fleets have real budgets; per-diem fee savings justify cost immediately
- ✅ Once container tracking + per-diem alerts are live, switching costs are high (data, processes)

## Product Concept: "PortDispatch" (or "DrayDesk" / "ContainerRun")

**Pricing**: $99/mo (1–3 trucks, up to 50 jobs/week) / $199/mo (up to 10 trucks, unlimited jobs)
**LTD Option**: $349 single fleet (lifetime, up to 5 trucks)

**Core MVP (4–6 weeks):**
1. **Job board** — create drayage job: pickup location (port terminal), delivery address, container number, chassis number, appointment window, driver assignment
2. **Container tracking** — which container is at what stage: en route to port / at terminal / loaded / in transit / delivered / chassis returned
3. **Port appointment calendar** — time-window scheduler with color-coded urgency (green = on time, yellow = tight, red = per-diem risk)
4. **Per-diem alert system** — push notification to dispatcher + driver if container not picked up / returned within window
5. **Driver app** (iOS/Android) — gate-in/gate-out timestamp with photo, container seal number, chassis swap logging
6. **Daily manifest PDF** — printable schedule per driver for the day

**Phase 2 (MRR upsells):**
- Chassis pool integration (port-specific chassis pools: DCLI, Triton, etc.)
- Port authority API integration (appointment booking through web scraper + automation)
- Automated per-diem claim filing assistance
- Invoice generation from completed jobs (detention billing to shippers)
- Multi-fleet owner dashboard

**Key Differentiators:**
1. Built specifically for port drayage (not a generic TMS with "drayage mode")
2. Per-diem alert system = quantifiable ROI from day 1
3. Month-to-month pricing ($99/mo) vs $3,000–$10,000+/mo enterprise tools
4. Driver app designed for port entry/exit workflow

## Target Channels
- r/TruckDispatchers (small but highly targeted)
- LinkedIn: port logistics managers, drayage fleet owners near LA/Long Beach, NJ/NY, Houston, Savannah
- Facebook Groups: "Drayage Carriers USA", port-specific carrier groups
- YouTube: trucking channels serving owner-operators
- Port authority carrier networks and associations (PMSA, TCA)

## Top Risks
1. Very niche community — total addressable accounts may be smaller than expected
2. Port-specific workflows (chassis pools, appointment booking via port systems) require ongoing maintenance as ports update systems
3. Sales cycle into trucking companies is relationship-driven; cold outreach may be slow
4. Per-diem alert accuracy depends on real-time data from ports (some are API-accessible, some require scraping)

## Key Source Links
- https://www.reddit.com/r/TruckDispatchers/comments/1knml9h/any_good_software_for_los_angeles_port_dispatching/ (original complaint, LA port dispatcher)
- https://businessideasdb.com/reddit-business-ideas/TruckDispatchers
- https://numeo.ai/blog/state-of-carrier-technology-2026

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-31 | 81/105 | reddit-2026-12-31 | First identified — LA port drayage dispatcher explicit complaint on r/TruckDispatchers: "I've been wishing for good software...they are expensive...how can any trucking company afford software that's more than $5000 per month?"; drayage-specific workflows (port appointment windows, container tracking, chassis pool, per-diem alerts) completely missed by enterprise tools (Turvo, project44, Cargowise $3K–$10K+/mo); 1–10 truck fleets near major US ports are unserved; $99–299/mo vs $5,000+/mo incumbents = clear pricing arbitrage; per-diem savings = immediate quantifiable ROI; Sources: reddit.com/r/TruckDispatchers/comments/1knml9h, numeo.ai/blog/state-of-carrier-technology-2026 |
