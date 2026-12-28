# AI Missed-Call Receptionist + Dispatch for Trades — Score: 88/105

**Verdict**: BUILD
**Tier**: 1 (Strong Opportunity)
**Evaluation Date**: 2026-12-16
**Decision Status**: NEW

## One-Line Pitch

AI answers your HVAC/plumbing/electrical calls 24/7, books the job, dispatches to your existing software, and follows up — start at $49/mo for call answering alone, grow to full unified ops.

## Problem

Small HVAC, plumbing, electrical, and cleaning owners are "still juggling calls, scheduling, dispatch, customer notes, follow-up, and estimates across multiple tools or just texts/spreadsheets." When they're on a job site — in a crawl space, on a roof, under a sink — they miss calls. Missed calls = lost jobs. 80% of callers won't leave voicemail; they call competitors.

A 22-comment Reddit thread on r/smallbusiness: "How are you currently handling this? Do you use one system for everything, or separate tools for phone, CRM, scheduling, dispatch, invoices, and follow-up?" — no consensus answer.

The gap: Jobber has no call answering. Housecall Pro has no AI receptionist. Avoca AI is voice-only and priced for $500K+ revenue companies. No single tool at $49-149/mo handles: AI call answering + scheduling + dispatch + follow-up + invoicing.

Avoca AI's $1B unicorn valuation proves the market. The opening is the affordable version.

## Market Evidence

- Avoca AI raised $125M at $1B valuation (Kleiner Perkins) — proves demand at the high end
- Multiple independent builders validating the same thesis: Conduit AI (HN, paying users), Dolfyn AI (HN), KraftunAI (Czech market), CloseReply
- sweatystartup operational management pain scores 86/100 (ideafast.pro)
- Reddit: 22-comment thread with no satisfying answer — still unsolved for sub-$200/mo operators
- $300-800 MRR per client proven by AI voice agency operators (IH post)

## Scoring Breakdown

| Criterion | Score | Weight | Weighted | Notes |
|-----------|-------|--------|----------|-------|
| Market Validation | 4/5 | 3x | 12 | Avoca $1B; multiple IH/HN builders validating; Reddit 22-comment thread no consensus |
| Competitor Weakness | 4/5 | 2x | 8 | No affordable unified package: AI call answering + scheduling + dispatch exists under $200/mo |
| LTD Viability | 3/5 | 2x | 6 | AI call answering has per-minute costs — pure LTD hard; core scheduling/dispatch at $299 LTD viable |
| No Free Tier | 4/5 | 1x | 4 | No free AI receptionist tools for trades |
| Channel Access | 5/5 | 2x | 10 | r/smallbusiness, r/sweatystartup, r/HVAC, every trade subreddit |
| Content Potential | 4/5 | 1x | 4 | "AI receptionist for HVAC", "missed call recovery for plumbers" |
| AppSumo Fit | 4/5 | 2x | 8 | "Never lose a job to voicemail again" = strong AppSumo hook |
| Review Potential | 3/5 | 1x | 3 | Moderate |
| MRR Path | 5/5 | 3x | 15 | High-retention subscription (missed calls = lost jobs = owners feel pain daily) |
| Build Feasibility | 4/5 | 2x | 8 | Vapi/Twilio + scheduling logic = achievable in 3-4 weeks; wedge at call answering alone first |
| Boring Business Bonus | 5/5 | 2x | 10 | HVAC/plumbing/electrical = deeply boring |

**Total: 88/105**

## Must-Have Filters

- [x] Problem is real (Avoca $1B validates; multiple independent builders; Reddit thread confirms no affordable solution)
- [x] Can build without deep domain expertise (Vapi for voice AI; Twilio for SMS; calendar APIs for scheduling)
- [x] No dominant player at the SMB price point (Avoca is $500K+/yr revenue target)
- [x] Revenue potential > $10K MRR within 12 months (100 clients × $99-149/mo = $9,900-14,900 MRR)

## Boring Business Fit Check

- ✅ VCs are going upmarket (Avoca, Broccoli) — $49-149/mo micro-tier wide open
- ✅ Non-technical buyers — HVAC/plumbing owners on job sites, not tech-savvy
- ✅ Existing solutions either don't exist (sub-$200/mo) or are enterprise-priced
- ✅ Real budgets — a single recovered job/week pays the subscription 10×
- ✅ Daily anxiety (missed calls = lost revenue) = high retention

## Product Concept

**Wedge: AI Call Answering at $49/mo**

Start with the smallest piece that delivers immediate ROI:
- AI answers missed calls 24/7 with trade-specific scripts ("Thanks for calling [Company] HVAC — are you calling about a repair, maintenance, or new installation?")
- Captures lead info, books appointment to available slot, texts confirmation to customer
- Texts owner summary of every call answered
- No CRM required to start — text summary is enough for a 1-person shop

**Expand: Unified Ops at $99-149/mo**
- AI scheduling → job dispatch → follow-up text → invoice generation
- Webhook integration with Jobber, Housecall Pro, ServiceTitan for shops that already have FSM
- HVAC-specific scripts: maintenance plan renewal language, emergency call triage

**LTD Option**: $299 one-time for core scheduling/dispatch (excludes per-minute AI call handling)

## Target Channels

- r/smallbusiness, r/sweatystartup, r/HVAC, r/electricians, r/Plumbing
- Facebook: "HVAC Business Owners", "Sweaty Startup Community"
- YouTube: target channels where trades owners discuss operations
- AppSumo: scheduling/dispatch portion at $299 LTD

## Risks

1. **Usage costs** — AI call answering has real per-minute Vapi/Twilio costs; must price to include adequate minutes
2. **Funded competition** — Avoca ($125M), Conduit, Dolfyn all in market; vertical depth is the differentiator
3. **Trade-specific scripts** — HVAC booking flows are different from cleaning; must build per-vertical; start with one trade

## Key Source Links

- https://www.reddit.com/r/smallbusiness/comments/1t346dm/how_do_small_service_businesses_handle_missed/
- https://www.indiehackers.com/post/how-i-built-an-ai-phone-receptionist-for-czech-tradespeople-first-paying-customers-MSythQu01p7HfU7QyKGE
- https://news.ycombinator.com/item?id=47138087 (Conduit AI)
- https://news.ycombinator.com/item?id=48580402 (Dolfyn AI)
- https://www.indiehackers.com/post/building-a-profitable-ai-voice-saas-agency-300-800-mrr-per-client-frAbgO1yQMfHOFFtY3gE
- https://www.ideafast.pro/pains/sweatystartup

## Signal History

| Date | Score | Sources | Notes |
|------|-------|---------|-------|
| 2026-12-17 | 88/105 | reddit-2026-12-17, hn-indiehackers-2026-12-17, trends-2026-12-17 | Stable: TRIPLE-source — Reddit: "What's your system for responding to leads fast?" reconfirmed as universal pain for landscaping/HVAC/cleaning/pest; Runivo Field launched Dec 16 2026 specifically for missed-call-to-text for landscaping = direct competition signal confirms PMF; HN/IH: Conduit AI reconfirmed (80% of callers won't leave voicemail, go to competitor instead); Dolfyn.ai "last mile" post-call workflow automation = key differentiator after answering; NextPhone 4,000+ solopreneurs, Rezora IO (YC 2026), Estera (AI receptionist MCP server) = market now crowded at basic call-answering; Trends: AI voice agents entering commoditization phase; ServiceAgent launched Dec 2026 with free CRM tier; vertical depth + pre-built FSM integrations (Jobber/HCP webhooks) = only defensible moat as generic voice AI commoditizes; score stable 88/105; Sources: reddit.com/r/sweatystartup/comments/1oex952, news.ycombinator.com/item?id=47138087, businesswire.com/serviceagent-launches-free-ai-crm |
| 2026-12-18 | 90/105 | hn-indiehackers-2026-12-18, trends-2026-12-18, reddit-2026-12-18 | ↑2: TRIPLE-source — HN/IH: FOUR concurrent builders (KraftunAI first paying customers Czech, OneClickBuddy live HVAC/plumbing demo lines, Conduit AI live 14-day trial, Dolfyn real dispatch API integrations) + Rezora IO YC launch $23K MRR (20% WoW growth) + Clairvo $1M ARR (power dialer for HVAC/plumbing/roofing) = strongest multi-builder validation event; bootstrapped AI voice startup $979K TTM revenue/$360K profit (Oct 2026) = profitability confirmed; Trends: "crowded at HVAC/plumbing/roofing" but pest control/pool service/appliance repair "zero competition" = adjacent opportunity; 27% calls unanswered; 40% bookings happen after hours = market timing; $199-589/mo per shop with 110% net dollar retention confirmed; vertical training data = only defensible moat; Reddit: 22-comment r/smallbusiness thread + £24K/year missed call cost ROI story reconfirmed; Sources: ycombinator.com/launches/Xi8-rezora-io, linkedin.com/posts/nick-saraev_clairvo, indiehackers.com voice receptionist posts, reddit.com/r/smallbusiness/comments/1t346dm, massivelyuseful.ai/blog/ai-voice-agents-inbound-service-calls |
| 2026-12-16 | 88/105 | reddit-2026-12-16, hn-indiehackers-2026-12-16 | First identified — Reddit: 22-comment r/smallbusiness thread on missed-call handling with no consensus answer; sweatystartup 86/100 operational management pain; HN/IH: multiple independent builders (Conduit AI paying users, Dolfyn AI HN, KraftunAI Czech market, AI voice agency model $300-800 MRR/client) all validating same thesis; Avoca AI $1B unicorn (Kleiner Perkins) proves demand at high end; affordable wedge at $49/mo call answering; HVAC-specific scripts as differentiator; Sources: reddit.com/r/smallbusiness/comments/1t346dm, indiehackers.com voice receptionist posts, news.ycombinator.com/item?id=47138087 |
| 2026-12-20 | 90/105 | reddit-2026-12-20, hn-indiehackers-2026-12-20, trends-2026-12-20 | Stable: TRIPLE-source INDUSTRY WAVE CONFIRMATION — Reddit: Runivo Field (missed-call auto-text) launched Dec 16-17 2026 by former landscaping business owner; 3 tools launching this month (DialCatch $29/mo solo-only, Answrr $99+/mo, Runivo Field); 62% of calls to small service businesses go unanswered; 85% of those callers never call back; each missed call = $200+ LTV; HN/IH: Crewbird FSM + Google LSA = adjacent AI for trades; Operator $15K MRR (1 founder, 12 months) for home service growth platform; Trends: AI OS for trades wave FULLY VALIDATED — Avoca $1B unicorn; Broccoli AI $60M ARR from zero in 2 years (YC W22); Rezora IO (YC) $23K MRR 20% WoW; Drillbit (YC S24) $4.4M seed $95M GMV; Cactus (YC) started at $500/mo for missed calls; $49-149/mo micro-tier for small shops unoccupied by all funded players; score stable 90/105; Sources: reddit-2026-12-20, hn-indiehackers-2026-12-20, trends-2026-12-20, openpr.com/news/4718142/allen-landscaping-business-owner-launches-runivo-field-for-home, fortune.com/2026/04/27/avoca-ai-agents-missed-calls-hvac-plumbing-roofing-kleiner-perkins |
| 2026-12-28 | 92/105 | reddit-2026-12-28, hn-indiehackers-2026-12-28, trends-2026-12-28 | ↑2: TRIPLE-source AVOCA $1B VALIDATION — Trends: Avoca AI raised $125M at $1B valuation (Kleiner Perkins) = unicorn status confirmed for AI voice for home services; highest-ever funding event in category validates PMF at the top; Reddit: AI receptionist pain confirmed across r/HVAC, r/sweatystartup, r/ContractorsUS — 62% of calls to small service businesses go unanswered; HN/IH: Conduit AI reconfirmed (80% of callers won't leave voicemail, go to competitor instead); vertical training data (trade-specific call scripts) + pre-built FSM integrations (Jobber/HCP webhooks) = only defensible moat as generic voice AI commoditizes; affordable tier ($49-149/mo) structurally unoccupied vs Avoca/Broccoli AI enterprise pricing; score ↑2 to 92/105 on Avoca $1B unicorn validation = strongest possible category-level signal |
