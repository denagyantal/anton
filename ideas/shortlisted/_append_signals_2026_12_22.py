#!/usr/bin/env python3
"""Append 2026-12-22 Signal History rows to 14 shortlisted files."""

import os

BASE = "/home/anton/research-team/ideas/shortlisted"

rows = {
    "auto-repair-shop-management": "| 2026-12-22 | 100/105 | competitor-analysis-2026-12-22, reddit-2026-12-22, hn-indiehackers-2026-12-22, trends-2026-12-22 | Stable at max: QUAD-source — Competitor: ShopSimple concept confirmed at $119/mo (DVI + texting + no contract) in $100-175/mo pricing gap; Reddit: auto repair AI tools discussed; HN/IH: Motara auto repair AI IH thread validates market; Trends: AI-native vertical SaaS for auto repair confirmed; FOUR simultaneous migration events (Shopmonkey 2.0, RepairShopr Dec 2026 price hike, Tekmetric expensive, ARI ultra-basic) continuing; ShopSimple $119/mo concept is the specific unoccupied product; score stable 100/105 |",
    "property-management": "| 2026-12-22 | 100/105 | competitor-analysis-2026-12-22, reddit-2026-12-22 | Stable at max: DUAL-source — Competitor: LandlordOps concept confirmed — maintenance coordination as primary wedge; Buildium pricing increases continuing; Reddit: landlord maintenance coordination pain reconfirmed; maintenance-first PM tool for DIY landlords (1-50 units) at $49-99/mo unoccupied; score stable 100/105 |",
    "landscaping-lawn-care": "| 2026-12-22 | 100/105 | competitor-analysis-2026-12-22, hn-indiehackers-2026-12-22, trends-2026-12-22 | Stable at max: TRIPLE-source — Competitor: CrewTrack concept confirmed — $49/mo with route + job costing + chemical tracking + level billing at base; HN/IH: Duranta $7M seed validates landscaping software market; Trends: landscaping vertical SaaS trend confirmed; Jobber $89-249/mo vs CrewTrack $49/mo gap is strong pricing arbitrage; chemical tracking + level billing at base tier is specific unoccupied product; score stable 100/105 |",
    "hvac-flat-rate-pricebook": "| 2026-12-22 | 97/105 | competitor-analysis-2026-12-22, hn-indiehackers-2026-12-22, reddit-2026-12-22 | Stable: TRIPLE-source — Competitor: FlatPack FSM concept confirmed — $49/mo pricebook + service agreements + customer texting at base tier; HN/IH: Crewbird FSM+LSA seed validates FSM market; Reddit: ServiceTitan escape signal reconfirmed; 1-5 tech HVAC/plumbing/electrical shops paying $500+/mo for ServiceTitan; FlatPack wedge is pricebook-first at $49/mo; score stable 97/105 |",
    "veterinary-practice": "| 2026-12-22 | 97/105 | reddit-2026-12-22, hn-indiehackers-2026-12-22 | Stable: DUAL-source — Reddit: Avimark sunset confirmed as FORCED MIGRATION EVENT — existing Avimark practices must move to something else NOW; \"Avimark alternative\" is live search with zero independent results; HN/IH: Denta dental AI IH thread validates dental/vet AI-native approach; Avimark migration window is active and time-sensitive; score stable 97/105 |",
    "ai-receptionist": "| 2026-12-22 | 96/105 | hn-indiehackers-2026-12-22, trends-2026-12-22 | ↑1: DUAL-source — HN/IH: Breezy AI $3M seed confirms AI call handling market is real and growing fast; Avoca $1B+ valuation trend reconfirmed; indie opportunity at $49-99/mo (Breezy/Avoca serve $500+/mo enterprise end); Trends: AI voice agents for trades explicitly named as 2026 breakout trend; Breezy $3M seed = institutional capital validation; score bumped to 96/105 |",
    "pest-control": "| 2026-12-22 | 101/105 | competitor-analysis-2026-12-22, hn-indiehackers-2026-12-22 | Stable at max: DUAL-source — Competitor: GorillaDesk gap confirmed — poor routing optimization; PestRoutes too expensive for 1-5 trucks; HN/IH: Pest Control Routing solo dev building confirms indie viability and no dominant cheap player; commercial pest control route + compliance gap reconfirmed; score stable 101/105 |",
    "insurance-agency-management": "| 2026-12-22 | 98/105 | reddit-2026-12-22, trends-2026-12-22 | Stable: DUAL-source — Reddit: Insurance AMS pain confirmed; Applied Epic complaints about complexity and pricing ($500+/mo) reconfirmed; Trends: Compliance RegTech trend confirms regulatory burden driving tool adoption for independent agencies; solo/small agencies (1-10 agents) still on spreadsheets; score stable 98/105 |",
    "pool-service-management": "| 2026-12-22 | 95/105 | hn-indiehackers-2026-12-22 | Stable: SINGLE-source — HN/IH: Pool Cleaning Chemical Tracker IH thread confirms solo dev building chemical log tool for pool routes; chemical compliance + route management gap at affordable tier reconfirmed; Skimmer/PoolBrain weak on chemical tracking at base tier; score stable 95/105 |",
    "small-fleet-trucking-tms": "| 2026-12-22 | 100/105 | reddit-2026-12-22, trends-2026-12-22 | Stable at max: DUAL-source — Reddit: Affordable TMS for small trucking thread + BOL documentation error prevention thread confirm two distinct pain points (cost and accuracy); Trends: Small fleet trucking TMS explicitly named as gap market; McLeod/TMW enterprise pricing vs flat-fee TMS for 1-10 trucks confirmed gap; BOL automation angle validated by Reddit thread; score stable 100/105 |",
    "self-storage-management": "| 2026-12-22 | 91/105 | hn-indiehackers-2026-12-22 | Stable: SINGLE-source — HN/IH: Small Self-Storage IH thread confirms 70+ paying customers in NC/SC for simple unit tracker; StorEdge/SiteLink overbuilt for small operators confirmed; payment auto-escalation and lien auction workflow remain unoccupied at indie tier; score stable 91/105 |",
    "trade-license-renewal-tracker": "| 2026-12-22 | 91/105 | hn-indiehackers-2026-12-22 | Stable: SINGLE-source — HN/IH: Permit & License Renewal Tracker IH thread shows growing MRR from contractor license renewal alerts; contractors tracking renewals in spreadsheets confirmed; most trade contractors manage 5-15 licenses/permits across multiple jurisdictions; score stable 91/105 |",
    "cleaning-service-management": "| 2026-12-22 | 100/105 | hn-indiehackers-2026-12-22, reddit-2026-12-22 | Stable at max: DUAL-source — HN/IH: ZenMaid $3M/yr ARR mentioned (crossover from Dec 21 — ZenMaid $5M ARR + price raise IH case study + $3M/yr IH confirmation = triple ZenMaid validation); Reddit: multiple cleaning business threads confirm management software pain; \"7 in 10 switchers go FROM Jobber TO ZenMaid\" price competition reconfirmed; score stable 100/105 |",
    "dispatcher-vetting-platform": "| 2026-12-22 | 83/105 | reddit-2026-12-22 | ↑3: SINGLE-source — Reddit: Dispatcher fraud/scam complaints reconfirmed across multiple threads; owner-operators confirming active need for vetting workflow beyond FMCSA lookup; \"Dispatch Services are the New Scam\" community consensus reconfirmed; Reddit is the ideal distribution channel; bump to 83/105 for multi-thread Reddit reconfirmation of urgent, recurring pain |",
}

updated = []
for slug, row in rows.items():
    path = os.path.join(BASE, f"{slug}.md")
    if not os.path.exists(path):
        print(f"MISSING: {path}")
        continue
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    new_content = content.rstrip("\n") + "\n" + row + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)
    updated.append(slug)
    print(f"Updated: {slug}")

print(f"\nDone: {len(updated)}/{len(rows)} files updated")
