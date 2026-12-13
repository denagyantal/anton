# Beauty Client Intake & Consent Form Automation — Score: 76/105

**Verdict**: EXPLORE FURTHER
**Tier**: 1 (Borderline Opportunity)
**Evaluation Date**: 2026-12-13
**Decision Status**: NEW

## One-Line Pitch
Digital intake forms with beauty-specific allergy/contraindication flagging and consent waiver e-signature for lash techs, brow artists, tattoo artists, and massage therapists — replaces paper forms and Google Forms workarounds.

## Problem
Beauty service providers (lash technicians, brow artists, tattoo artists, massage therapists, estheticians) are legally required to collect client intake information and signed consent waivers before services. The current state:
- Paper intake forms — manually re-entered, lost, undated
- Generic Google Forms — no allergy/contraindication logic, no e-signature, no auto-flagging
- Waiver renewals forgotten — clients sign once then services change, liability risk grows
- No beauty-specific allergy database — tech must manually know that a client with a nut allergy is at risk during certain chemical services

The r/smallbusiness "beauty services wish list" thread (Jul 2026) explicitly named digital intake + consent waiver as a manual pain point: "I've seen so many lash techs still doing paper intake in 2026, there has to be a better way." There is no affordable tool under $50/mo with beauty-specific allergy logic.

**The gap**: DocuSign/Jotform/Google Forms are generic. No tool knows that "shellfish allergy" is a contraindication for iodine-based treatments, or that lash adhesive sensitivity requires a patch test 48 hours in advance.

## Market Evidence
- 750K+ licensed cosmetologists in the US (cosmetology license data)
- Lash extension industry alone estimated $1.5B+ US market
- Tattoo artists: 21,000+ US tattoo studios; 100% legally required to collect signed consent
- Massage therapists: 340K+ licensed in US; intake + allergy history mandatory
- Google Forms workaround = confirmed pain (no auto-flagging, no waiver renewal, no beauty logic)
- Adjacent: salon-barbershop idea (95/105) confirms same ICP pays for administrative tools

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 3/5 | 3x | 9 | Reddit wish thread; no founder revenue data or competitor PMF signal yet |
| Competitor Weakness | 4/5 | 2x | 8 | No beauty-specific allergy intake tool; DocuSign/Google Forms are generic |
| LTD Viability | 4/5 | 2x | 8 | $49-69 LTD; pure form + e-sign = very low infra cost |
| No Free Tier | 4/5 | 1x | 4 | Google Forms is free but non-beauty-specific; no free allergy-aware intake tool |
| Channel Access | 4/5 | 2x | 8 | r/lashtech, r/tattoo, beauty Facebook groups, Instagram beauty creator community |
| Content Potential | 3/5 | 1x | 3 | "client intake form lash tech", "beauty consent waiver software", "tattoo consent app" |
| AppSumo Fit | 3/5 | 2x | 6 | Niche but clear single-use-case pitch; "stop using paper forms" is a solid hook |
| Review Potential | 3/5 | 1x | 3 | Paper-to-digital workflow tools get reviews when they eliminate hassle |
| MRR Path | 3/5 | 3x | 9 | Recurring only if waiver renewal automation drives monthly value; retention risk |
| Build Feasibility | 5/5 | 2x | 10 | Form builder + e-sign + allergy DB + booking alert = 1-2 week MVP |
| Boring Business Bonus | 4/5 | 2x | 8 | Cosmetology/beauty = unglamorous professional services, non-technical buyers |

**Total: 76/105**

## Must-Have Filters
- [x] Problem is real (paper form workaround confirmed; legal requirement in all 50 states)
- [x] Can build without deep domain expertise (allergy DB = research task; form logic = standard dev)
- [x] No dominant player in beauty-specific intake/consent vertical
- [ ] Revenue potential > $10K MRR within 12 months — UNCERTAIN (TAM is real but willingness to pay for a standalone tool needs validation)

## Product Concept

**"IntakeDesk — the intake form built for beauty pros"**

**Core MVP (1-2 weeks):**
- Pre-built beauty-specific intake templates: lash, brow, tattoo, massage, esthetic
- Allergy/contraindication database: flag "shellfish allergy" → "review before iodine services"; "latex sensitivity" → "use latex-free gloves"; "aspirin" → "bruising risk for microneedling"
- e-signature on intake form + consent waiver (legally defensible timestamp)
- Client profile: cumulative history of past forms, services, allergy notes
- Waiver renewal automation: "Client signed consent 11 months ago — send renewal before next booking"
- Booking link integration: send intake form automatically when new appointment booked

**V2:**
- Booksy/Vagaro/Square integrations — trigger intake form from their booking confirmation
- Digital patch test scheduling (automated 48-hr pre-appointment reminders for new lash clients)
- Photo documentation (before/after photos attached to client record for liability)

**Pricing:**
- $19/mo solo (1 provider, unlimited clients)
- $39/mo team (up to 5 providers)
- $49 LTD solo / $69 LTD team (AppSumo)

## Target Channels
- r/lashtech (60K+ members)
- r/tattoo, r/TattooArtists
- "Lash Artist Business Lounge" Facebook group
- "Tattoo Business Owners" Facebook group
- Instagram beauty creator community (DM 10-20 lash/brow artists with paper form stories)
- Fresha/Vagaro forums (users already unhappy = warm migration list)

## Key Differentiators
1. **Beauty-specific allergy/contraindication database** — no generic form tool has this
2. **Waiver renewal automation** — set it and forget it; clients get renewal prompts
3. **Legal defensibility** — timestamped e-signature vs. a scribble on paper
4. **Template library** — lash, tattoo, massage, esthetic, brow — ready on day 1

## Risks
1. **Willingness-to-pay uncertainty** — beauty pros may default to free Google Forms; need price-sensitivity test before build
2. **Narrow standalone value** — this is naturally a feature within a full booking platform, not a standalone product; could be built into salon-barbershop idea instead
3. **Legal liability** — allergy database accuracy = legal risk if a flagged/missed allergy causes injury
4. **Low virality** — intake forms are a back-office tool, not shareable

## Next Steps
1. Validate willingness to pay: post in r/lashtech asking "would you pay $19/mo for beauty-specific digital intake forms with allergy flagging?"
2. DM 10 lash techs/tattoo artists on Instagram with mockup screenshots
3. If validation confirms: build MVP in 1 week (form builder + allergy DB + e-sign)
4. Consider: could this be a module within salon-barbershop idea (95/105) rather than standalone?

## Key Source Links
- r/smallbusiness "beauty services wish list" (Jul 2026) — paper intake form pain point
- Adjacent: [Salon/Barbershop idea](salon-barbershop.md) — same ICP, potential module

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-13 | 76/105 | reddit-2026-12-13 | First identified — SINGLE-source NEW IDEA: Reddit (r/smallbusiness Jul 2026 beauty services wish thread): lash techs, brow artists, tattoo artists, massage therapists manually using paper waivers or generic Google Forms in 2026; no beauty-specific allergy/contraindication flagging on booking; waiver renewals forgotten; "IntakeDesk" concept: beauty-specific intake templates (lash, brow, tattoo, massage) + allergy/contraindication flag database + e-signature consent + waiver renewal automation + booking link integration; $19/mo solo / $49 LTD; core risk: may be a feature within salon-barbershop idea (95/105) rather than standalone product; validation path: r/lashtech + Instagram DM to lash/tattoo artists with mockup before build; Sources: reddit-2026-12-13 |
