---
title: First-visit KPIs — what to count between visit one and a standing appointment
domain: lead-conversion
layer: pet-industry-specifics
type: first-visit-to-standing-appointment
angle: first-visit-kpis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, by-business-type.md, checkout-rebook-playbook.md, revenue-math.md, ../grooming-funnel-benchmarks/scorecard.md, ../grooming-funnel-benchmarks/measuring-in-grooming-software.md, ../first-visit-disputes-and-recovery/_overview.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/metric-definitions.md, ../../general/funnel-metrics-and-benchmarks/scorecard-template.md, ../../general/front-desk-training-and-accountability/incentives-and-scorecards.md]
sourcing: mixed
last_updated: 2026-12-24
---

# First-visit KPIs

The whole-funnel [grooming scorecard](../grooming-funnel-benchmarks/scorecard.md) has two lines for this stage: first-visit rebook rate and second-visit rate. When one of them is low, those lines do not tell you why. This file breaks the stage into seven numbers that do. General rules for defining a metric are in Layer 1 ([metric definitions](../../general/funnel-metrics-and-benchmarks/metric-definitions.md)).

Count **first-time clients only**. Mixing in regulars makes every number look healthy.

## The seven numbers

Targets are working figures (unsourced estimates). No published grooming benchmark was found.

| # | KPI | Formula | Target | What a miss tells you |
|---|---|---|---|---|
| 1 | **Ask rate** | First-timers given a specific date ÷ first-timers served | 95% | Nobody is recommending. Fix this before anything else |
| 2 | **First-visit rebook rate** | Left with a date ÷ served | 50% salon, 60% solo or mobile | The recommendation is weak, or your calendar is full |
| 3 | **Rebook kept rate** | Kept visit two ÷ left with a date | 80% | The booking was made to be polite; reminders are poor |
| 4 | **Rescue rate** | Came back within 12 weeks ÷ left without a date | 25% | Follow-up messages are missing or dull. Text only clients who agreed in writing to marketing texts |
| 5 | **Second-visit rate** | (Kept rebooks + rescues) ÷ served | 55% salon, 65% solo or mobile | The overall result of 2, 3 and 4 |
| 6 | **Interval gap** | Actual weeks to visit two − weeks recommended | Under 1 week | Openings do not match the advice |
| 7 | **Standing rate** | Clients with 3 or more future dates ÷ those who kept visit two | 40% | You are not offering the standing slot at visit two |

Hitting targets 2, 3 and 4 exactly gives a second-visit rate of 52.5% for a salon (50% × 80% + 50% × 25%) and 58% for solo or mobile (60% × 80% + 40% × 25%). The 55% and 65% in line 5 are stretch goals: to reach them you must beat at least one of the other three.

Two of these are measured at once (1 and 2). The rest lag by weeks, so judge them by **cohort**: everyone whose first visit fell in the same month, looked at 12 weeks after the month ends.

## A worked example

A salon served 40 first-timers in September. In late December it looks back:

| Step | Count | Rate |
|---|---|---|
| Served | 40 | |
| Given a specific date | 32 | Ask rate 80% |
| Left with a date | 18 | Rebook rate 45% |
| Of those, kept visit two | 14 | Kept rate 78% |
| Left without a date | 22 | |
| Of those, came back | 5 | Rescue rate 23% |
| **Visit two in total** | **19** | **Second-visit rate 47.5%** |

How to read it: eight people were never asked. Among those who were, 18 of 32, or 56%, said yes. Asking all 40 at the same success rate would give 22.5 rebooks in place of 18. At a 78% kept rate that is about 3.5 more second visits, less the one or so who would have returned anyway. The cheapest fix here is the ask, not the wording.

## Which number to fix first

Work from the top and stop at the first "no":

1. Ask rate above 90%? If not, use the [checkout playbook](checkout-rebook-playbook.md) and pre-select two dates before every pickup, except for a pet that was hurt or unwell or that you will not see again.
2. Rebook rate on target? If not, listen to three handovers. Was there an observation, an interval and a reason? See [scripts](scripts.md).
3. Kept rate above 75%? If not, tighten the confirmation and reminders in [post-visit follow-up](post-visit-follow-up.md).
4. Rescue rate above 20%? If not, check that the messages actually go out, but only to clients who agreed in writing to marketing texts. Each one needs your business name, a way to stop ("Reply STOP to opt out") and permitted hours: 10 am–7 pm their time, Monday to Saturday, is a safe habit.
5. Interval gap under a week? If not, hold time for second visits ([slot reservation](../lead-times-and-next-opening-problem/new-client-slot-reservation.md)).

## What ten points are worth

In the canonical model, moving the regular rate by ten points changes year-one value by 0.10 × 6 further visits × $85 = **$51 per first-time client** ([standard assumptions](../../general/funnel-metrics-and-benchmarks/standard-assumptions.md)). For a salon with 36.6 kept first visits a month that is about $1,867 for each month's cohort, or $22,400 for twelve of them. The second-visit rate is only a stand-in for the regular rate, since some people come twice and vanish, so treat this as the most you could gain. It is revenue, before groomer pay and other costs.

## How many clients before you believe it?

Small shops see wild swings. For a true rate near 50%, chance alone moves the measured rate by roughly this much (95% range):

| First-timers counted | Plus or minus |
|---|---|
| 10 | 31 points |
| 20 | 22 points |
| 40 | 15 points |
| 60 | 13 points |
| 120 | 9 points |

A solo groomer with ten new dogs a month should look at a rolling six months. Going from 50% to 40% in one month is one dog. General methods: [small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md).

## Collecting it without a report

Most grooming software shows new clients and future appointments, but not all of it links them; what each system can export is in [measuring in grooming software](../grooming-funnel-benchmarks/measuring-in-grooming-software.md). A paper tally works. One line per first-timer:

| Date | Dog | Groomer | Weeks advised | Date offered? | Booked? | Reason if not | Visit two kept |
|---|---|---|---|---|---|---|---|
| 9/3 | Milo | Dana | 6 | Y | Y, 10/15 | | Y, 10/15 |
| 9/3 | Coco | Sam | 6 | Y | N | Checking work | |

The "reason if not" column is worth more than any percentage. Read all of them once a month.

## Exclusions, decided in advance

Leave out of the denominator, and count separately:

- One-off visits by nature: a boarding guest, a visitor from out of town.
- Dogs you declined to see again.
- Pets hurt or unwell on the day. Nobody should be pitching a next date to hit a target.
- Dogs who died or moved away ([list hygiene](../pet-loss-and-sensitive-replies/list-hygiene.md)).
- Puppy intros and hello visits, which need their own line because the next step is different.

Do **not** exclude "price shoppers" or "people who were never coming back". That is how a bad rate is made to look good.

## Looking at it by groomer

By-groomer figures help coaching and mislead rankings. A groomer who takes the matted and frightened dogs will rebook fewer. Compare each person with their own last quarter, and use at least 40 first-timers. If you pay a bonus, check the wage and overtime rules first, and pay it on **visit two kept**, not on visit two booked. A booking that nobody meant to keep costs you a slot. Bonus design: [incentives and scorecards](../../general/front-desk-training-and-accountability/incentives-and-scorecards.md).

One outside warning about soft bookings: in Zenoti's hair-salon data, clients rebooked once cancelled that booking 72% of the time, against 4% for clients rebooked twice or more ([Zenoti](https://www.zenoti.com/thecheckin/salon-trends-2026)). That is one vendor's data from another trade, but it is a good reason to watch KPI 3 as closely as KPI 2.

## Monthly routine: 15 minutes

1. Fill in KPIs 1 and 2 for last month.
2. Fill in KPIs 3 to 7 for the cohort from four months ago, so the last clients have had their full 12 weeks.
3. Read every "reason if not".
4. Choose one number to work on, and write down the single change you will make.
5. Check two complaints or refunds from first visits ([first-visit disputes](../first-visit-disputes-and-recovery/_overview.md)); they explain more losses than their number suggests.

## How a groomer makes money with this

- Start the one-line tally tomorrow. In a month you will know your ask rate, which is usually the first surprise.
- Get the ask rate to 95% before you change prices, offers or software.
- Pay any rebook bonus on kept second visits, after the wage and overtime check.
- Judge changes over at least 40 first-timers, or six months if you are solo.
