---
title: Budget and Bidding for Grooming Paid Search
domain: marketing
type: paid-search
angle: budget-and-bidding
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [frameworks.md, benchmarks.md, revenue-impact.md, conversion-tracking.md, by-stage.md, ../marketing-budgeting-planning/budget-sizing.md, ../marketing-budgeting-planning/channel-allocation.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../seasonal-promotional-calendar/demand-seasonality.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Budget and Bidding

Two decisions: how much to spend in total, and how to let the platform bid. A groomer should make the first from open chair hours and the second from how many conversions the account records each month.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Sizing the budget from capacity

Start from slots, not from a percentage of revenue.

1. **Open slots per month** you want filled by new clients. Example: a new groomer starts with 60 open grooms a month; you want half filled by new clients within 8 weeks, so about 30 new clients over two months, 15 a month.
2. **Divide by lead-to-kept-appointment rate.** At 50% (unsourced assumption; measure yours), 15 new clients need 30 leads.
3. **Multiply by cost per lead.** At the pet-category benchmark of $31.50 ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)), 30 leads cost about $945 a month, or $31 a day.
4. **Sanity-check against search volume.** If Keyword Planner shows your core terms cannot supply about 230 clicks a month in your radius, the budget will not spend usefully; cap lower and use other channels ([channel allocation](../marketing-budgeting-planning/channel-allocation.md)).

| Situation (hypothetical) | New clients wanted / month | Leads needed | Monthly budget at $31.50 CPL | Daily |
|---|---|---|---|---|
| Home-based solo, a few gaps | 4 | 8 | $250 | $8 |
| Salon, steady top-up | 10 | 20 | $630 | $21 |
| Salon, new groomer's book | 15 | 30 | $945 | $31 |
| Mobile, second van launch | 25 | 50 | $1,575 | $52 |

**Minimum worth running:** about $10 a day. Below that, a campaign gets two or three clicks a day and takes months to produce enough data to judge (unsourced rule of thumb).

## How Google spends a daily budget

- Spend on any single day can run up to twice the average daily budget, but the month is capped at the daily budget times 30.4 ([Google Ads Help](https://support.google.com/google-ads/answer/10486637?hl=en)). A $20 daily budget means at most $608 in a month and up to $40 on a busy Saturday.
- Changing a budget mid-month resets the math for the remaining days (model knowledge).
- Pay-per-lead campaigns now use daily average budgets too; legacy weekly Local Services budgets were converted by dividing by seven ([Google](https://support.google.com/google-ads/answer/17213585)). **They have no 2x daily limit.** Only the monthly cap applies ([Google](https://support.google.com/google-ads/answer/10486637?hl=en)), so a pay-per-lead campaign can spend several days' budget at once.

## Bid strategy by conversion volume

| Conversions in last 30 days | Strategy | Notes |
|---|---|---|
| 0-15 (launch) | **Maximize clicks with a max CPC cap** of about $5-$6, or manual CPC | Buys traffic at a known price while tracking proves itself. Cap near 1.3-1.5x the benchmark $4.06 CPC (unsourced rule) |
| 15-30 | **Maximize conversions** (no target) | The 15 is this folder's caution, not a Google rule (see below) |
| 30+ | **Maximize conversions with a target CPA** | Google suggests judging results on at least 30 conversions ([Google](https://support.google.com/google-ads/answer/6268632?hl=en)). Start the target at your actual last-30-day CPA, then lower 10% at a time |
| 30+ with dollar values on conversions | Maximize conversion value / target ROAS | Rarely needed for a single shop |

**What Google says.** Its target CPA page states that you can start with no conversion history ([Google](https://support.google.com/google-ads/answer/6268632?hl=en)). The "15 conversions in 30 days" rule often quoted for Search appears in its target ROAS and Display guidance, not on the target CPA page ([Google](https://support.google.com/google-ads/answer/10285843?hl=en)). The table is stricter on purpose: with five conversions a month there is little to learn from, and uncapped bidding can pay $15 for a click (unsourced observation).

**Name change.** Since June 2026 Google has been relabeling "Maximize conversions with a target CPA" as simply "Target CPA". Bidding behavior is unchanged ([same page](https://support.google.com/google-ads/answer/6268632?hl=en)).

Rules while on automated bidding:

- Change one thing at a time and wait two weeks. Each change restarts a learning period (model knowledge).
- Never set a target CPA far below what you have actually achieved; the campaign simply stops serving.
- Smart Bidding only sees conversions you track. If phone calls are not tracked, it will bid away from callers.

For pay-per-lead campaigns Google recommends leaving Maximize Conversions on and considering a target only above 15 leads a month; manual bidding is no longer offered ([Google](https://support.google.com/google-ads/answer/17326561?hl=en)).

## Bid adjustments and schedule

- **Schedule:** run during answering hours. If online booking converts, also run evenings, when owners plan appointments (unsourced).
- **Device:** grooming searches are mostly mobile (unsourced). Check the device report after 30 days; if desktop converts worse, lower it 20-30% (manual/max-clicks strategies only; Smart Bidding sets this itself).
- **Location:** if you bid by radius, add a +20% adjustment on the inner 3 miles where clients are most loyal (unsourced heuristic).

## Pacing through the year

Grooming demand is seasonal: spring shed-outs, summer shave-downs and the weeks before Thanksgiving and Christmas are heavy; January-February is slow in many markets (unsourced generalization; see [demand seasonality](../seasonal-promotional-calendar/demand-seasonality.md)). Counter-intuitively, spend more in the slow weeks when you have empty slots, and cut in December when you are turning people away.

Weekly rule from the capacity gate in [frameworks.md](frameworks.md):

| Book-out time | Budget |
|---|---|
| Under 1 week | 100% |
| 1-3 weeks | 50-70%, steer to the gaps |
| Over 3 weeks | Brand only, or pause |

Pausing is free. A paused campaign keeps its history; after long pauses expect a few days of relearning (model knowledge).

## Splitting budget across products

Hypothetical $900 a month, salon, eligible for pay-per-lead:

| Product | Share | Amount | Why |
|---|---|---|---|
| Pay-per-lead / Local Services | 45% | $405 | Charged per lead |
| Google Search non-brand | 48% | $432 | Service-specific searches pay-per-lead cannot target by keyword |
| Google Search brand | 3% | $27 | Defense |
| Microsoft Search | 4% | $36 | Copy of Google. Bing has 10.3% of US search on all devices but only 2.47% on phones ([measures compared](benchmarks.md)) |

After 60 days move share toward whichever line has the lower cost per kept first appointment.

## When to raise, hold, or cut

- **Raise** 20% at a time when cost per new client is under your allowable figure, impression share lost to budget is above about 20%, and you have open slots.
- **Hold** when cost per new client is within 10% of allowable.
- **Cut** when cost per new client is above allowable for two consecutive weeks after negatives and landing page are fixed, or when the book is full.

## How a groomer makes money with this

- Compute your budget from the slots you need filled, using the four-step method, and write down the expected leads and new clients so you can check reality against it.
- Launch on maximize clicks with a $5-$6 cap; switch to maximize conversions after 15 real conversions in 30 days; add a target after 30.
- Remember the 2x daily rule and do not panic on a $40 Saturday when your Search budget is $20. Pay-per-lead campaigns have no daily limit, only a monthly cap, so set that cap to what you can afford.
- Turn spend up in January and down in December. An ad dollar is worth most when a slot would otherwise sit empty.
- Review the split between pay-per-lead, Search and Microsoft every 60 days and feed the winner.
