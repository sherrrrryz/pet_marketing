---
title: Monthly Marketing Review Template and Decision Rules
domain: marketing
type: marketing-analytics-attribution
angle: monthly-marketing-review-template
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [one-page-tracking-setup.md, kpi-dashboard.md, scripts-and-templates.md, metrics.md, revenue-impact.md, ../experimentation-testing/small-sample-testing.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../../03-pet-marketing/marketing-metrics-and-benchmarks/monthly-scorecard.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Monthly Marketing Review Template

Thirty minutes, first Monday of the month. It decides one thing: where next month's marketing money goes. For the whole business (utilization, retention, reviews), use the [monthly scorecard](../../03-pet-marketing/marketing-metrics-and-benchmarks/monthly-scorecard.md). The formulas that fill this page are in [kpi-dashboard.md](kpi-dashboard.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Fill in

```
MONTH: __________      REVIEWED BY: __________

1. CAN I TRUST THE DATA?
   New clients with a source        ____ of ____  (want 90%+)
   My list matches booking software  Y / N
   If either fails: fix that, skip step 4.

2. DO I HAVE ROOM?
   Next open slot is ____ days out
   Over 21 days: stop buying leads, go to price.

3. LAST 3 MONTHS BY CHANNEL
   Channel | Spend | New clients | Cost each | Came back
   ________|$______|____________|$__________|_____ of ____
   ________|$______|____________|$__________|_____ of ____
   ________|$______|____________|$__________|_____ of ____
   Most I will pay for a new client: $______

4. ONE DECISION
   Stop / Shrink / Hold / Grow: __________  Channel: __________
   Rule used: ____   Dollars moved: $______ from ____ to ____
   I will check again on: __________

5. LAST DECISION
   What I expected: __________   What happened: __________

6. THANK THIS WEEK
   __________   __________   __________
```

Use three months, not one. "Most I will pay" comes from [allowable-acquisition-cost.md](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md). The hypothetical salon in this library uses $90.

## Decision rules

Work down and use the first that fits. Dollar steps are unsourced working rules.

| # | If | Then |
|---|---|---|
| 1 | Under 90% of clients have a source | Fix the question. Move no money |
| 2 | Next open slot is over 3 weeks out | Cut paid channels to a minimum. Look at price |
| 3 | A channel sends leads but few book | Fix the phone or booking step before judging it |
| 4 | Spend has reached 3 times your allowable cost, with no new client | Stop it |
| 5 | Cost is above your allowable **and** the count check below agrees | Stop it, or halve it if it is large |
| 6 | Cost is above your allowable, but the count check is unclear | Hold for another month, or shrink it if cheap to restart |
| 7 | Cost is under half your allowable, clients come back, slots are open | Add 20% to 30%. Look again in 90 days |
| 8 | Anything else | Hold |

**Why three times in rule 4?** At exactly your allowable cost, that spend should have brought three clients. Getting none would happen by luck about 5% of the time.

A change that is cheap to undo needs less proof than a year-long contract.

## How many clients before I trust a difference?

### Two channels with the same spend

If one channel brought the number on the left, the other needs at least the number on the right before luck becomes an unlikely explanation (own calculation, 5% two-sided binomial test).

| Weaker channel | Stronger channel needs |
|---|---|
| 0 | 6 |
| 1 | 8 |
| 2 | 10 |
| 3 | 12 |
| 5 | 15 |
| 10 | 23 |
| 20 | 36 |

So 3 against 7 means nothing yet.

### Two channels with different spend

Put the weaker channel's clients in `B2` and spend in `C2`, and the comparison's clients in `B3` and spend in `C3`:

```
=MIN(1,2*BINOM.DIST(B2,B2+B3,C2/(C2+C3),TRUE))
```

Use it only when the weaker channel has the higher cost per client. The answer is roughly how often luck alone gives a gap that large.

- **Under 0.05:** believable, if you chose the two channels before looking.
- **Under 0.02:** ask for this if you picked the worst of five or six. One in a list always looks bad.

Example from [revenue-impact.md](revenue-impact.md), over 90 days: postcards brought 9 clients for $1,200, and everything else 75 for $4,200. The formula gives 0.010. Yelp's 6 for $900 against 78 for $4,500 gives 0.018. Both pass.

### Do clients from one channel come back more often?

This takes far more clients. From the [sample-size rule](../experimentation-testing/small-sample-testing.md), around a 60% return rate:

| Gap you want to detect | New clients needed from **each** channel |
|---|---|
| 10 points | 384 |
| 20 points | 96 |
| 30 points | 43 |

A channel bringing 10 clients a month needs about 10 months to show a 20-point gap. Until then, treat it as a hint.

### Does pausing a channel prove anything?

Only for a big one. New clients bounce around: a shop averaging 30 a month will see roughly 20 to 41 in ordinary months. This is the share of **all** new clients a channel must supply before pausing it reliably shows (own calculation; 5% one-sided, 80% power, steady season, known average).

| Average new clients a month | 1-month pause | 2 months | 3 months |
|---|---|---|---|
| 10 | 70% | 50% | 43% |
| 15 | 57% | 43% | 36% |
| 30 | 43% | 30% | 25% |
| 60 | 30% | 22% | 18% |

If you pause a channel worth 2 clients a month and the total holds, you have learned almost nothing. Use its own count and cost instead.

## A filled-in review (hypothetical)

```
1. Source filled: 81 of 88 (92%). List matches: Y
2. Next open slot: 5 days. Room: yes
3. Google Ads       | $1,800 | 30 | $60  | 17 of 30
   Local Services   |   $900 | 27 | $33  | 15 of 27
   Postcards        | $1,200 |  9 | $133 |  4 of 9
   Most I will pay: $90
4. STOP postcards. Rule 5 (count check 0.010).
   Move $300 a month to Local Services. Check in 90 days.
   Return rates look alike. Too few clients to say more.
5. Last decision: fixed the missed-call text. Bookings up from 24 to 27.
   Could be luck.
6. Thank: Mrs. Ortiz, Oak Vet, the Lees
```

## Common traps

- **Deciding on one good month.** Use three.
- **Counting regulars.** A regular who clicks an ad is not a new client.
- **Using the platform's number.** Use your own list ([attribution-models-and-limits.md](attribution-models-and-limits.md)).
- **Looking every week until something wins.** Set the check date when you decide.
- **Crediting one change for a busy season.** Compare with the same months last year.

## How a groomer makes money with this

- Hold the review on a fixed day and leave with one written decision, even if it is "hold".
- Cancel anything that has cost three times your allowable figure without a single client.
- Move money in steps of 20% to 30%, only while you have open slots.
- Stop paying for tests your shop is too small to read, and spend that effort on answering calls and rebooking.
