---
title: Capacity and Scheduling Metrics, with Revenue Impact Estimate
domain: pet-grooming
type: capacity-scheduling
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [capacity-math-dogs-per-day.md, waitlists-and-fill-the-gaps.md, rebooking-cadence-and-standing-appointments.md, overbooking-and-buffer-rules.md, ../unit-economics/kpi-dashboard.md, ../unit-economics/revenue-per-groomer-per-day.md, ../unit-economics/levers-ranked-by-profit-impact.md, ../no-shows-deposits/benchmarks.md, ../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../software-booking-systems/roi.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Capacity and Scheduling Metrics

Ten numbers tell you whether the schedule is making or losing money. Five are weekly; five are monthly. All can be pulled from booking software or kept on one sheet of paper. The business-wide dashboard is in [`../unit-economics/kpi-dashboard.md`](../unit-economics/kpi-dashboard.md); this file covers only the capacity measures.

A caution on targets: published grooming benchmarks for these metrics barely exist. Software vendors name the metrics without giving target values; MoeGo, for instance, lists percentage of recurring appointments and weeks booked out as the things to watch ([MoeGo, May 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)). The targets below are unsourced estimates unless linked. Your own trend matters more than any target.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Weekly five

| # | Metric | Formula | Target | What it tells you |
|---|---|---|---|---|
| 1 | **Utilisation** | Units completed / units available | 85-92% | Under 80%: demand or no-show problem. Over 95%: no buffer; overruns and injuries coming |
| 2 | **Revenue per table hour** | Service revenue / table hours worked | Your price-per-hour target ([`../pricing/price-per-hour-method.md`](../pricing/price-per-hour-method.md)) | The single best measure; combines speed, mix and price |
| 3 | **Dogs per groomer per day** | Dogs completed / groomer days | 4-6 alone; 7-8 sharing a bather; up to 10 with one support person each ([source for the top figure](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/)) | Only meaningful alongside #2 |
| 4 | **Holes and fill rate** | Slots lost to cancel/no-show; share refilled | Refill 50%+ same-day, 80%+ with 24 h notice | Whether the waitlist routine works |
| 5 | **Schedule variance** | Actual minutes - booked minutes, per dog | Average within +/- 10 min; no dog over +30 twice | Whether your time standards are true |

Mobile adds two: **average drive minutes per leg** (target under 15, unsourced; a vendor case study shows 25 falling to 12, [Upper](https://www.upperinc.com/success-stories/paws-and-suds/)) and **revenue per route hour** (day's revenue / door-to-door hours).

## Monthly five

| # | Metric | Formula | Target | Action when off |
|---|---|---|---|---|
| 6 | **Weeks booked out** | First date with a 3-unit opening, per groomer | 2-3 weeks | Under 1: marketing ([`../../03-pet-marketing/`](../../03-pet-marketing/)). 4 or more for new clients: raise prices, then add capacity |
| 7 | **Standing share** | Units held by recurring appointments / units sold | 60-75% | [`rebooking-cadence-and-standing-appointments.md`](rebooking-cadence-and-standing-appointments.md) |
| 8 | **Average cycle (coated breeds)** | Mean weeks between visits | 6 or less | Shorter cycles mean fewer clients needed per chair |
| 9 | **No-show + late-cancel rate** | Lost appointments / booked appointments | Under 5% as a goal. The often-quoted 5-15% range is a vendor's estimate, no data shown ([MoeGo](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)); measure your own | [`../no-shows-deposits/`](../no-shows-deposits/policy-design.md) |
| 10 | **Revenue per unit by service** | Revenue of a service / units it consumes | No service under 80% of shop average | Reprice or cap low-yield services ([`capacity-math-dogs-per-day.md`](capacity-math-dogs-per-day.md)) |

Team shops add **bather throughput** (dogs bathed per bather day against the bather's unit cap) and **overtime hours**; multi-location adds every metric by site, side by side.

## How to collect them without software

A one-page daily log per groomer:

| Dog | Service | Units booked | In | Done | Units actual | $ | Hole? (C/NS) | Filled? |
|---|---|---|---|---|---|---|---|---|

Friday, total the columns. Fifteen minutes a week. The in/done timing is the same three-visit method recommended in the trade press for setting slot lengths ([Groomer to Groomer, Aug 2025](https://digital.groomertogroomer.com/issue/august-2025/boost-grooming-efficiency-client-satisfaction-by-scheduling-smarter/)). Most grooming platforms report utilisation, no-shows and recurring share directly; what to expect from each is in [`../software-booking-systems/vendor-comparison.md`](../software-booking-systems/vendor-comparison.md).

## Reading the numbers together

| Pattern | Diagnosis | Fix |
|---|---|---|
| High utilisation, low revenue per hour | Underpriced or slow mix | Price by time; cap low-yield units |
| Low utilisation, long weeks booked out | Holes inside a "full" book: no-shows, bad slot sizes | Waitlist routine; deposits; re-time dogs |
| High dogs per day, high variance, complaints | Overbooked; quality slipping | Restore buffer; see [`overbooking-and-buffer-rules.md`](overbooking-and-buffer-rules.md) |
| Low standing share, lumpy weeks | Call-in book | Offer owned slots at checkout |
| One groomer at 95%, another at 65% | Client preference or front-desk habit | Route new clients to the open groomer; differential pricing by stylist level |
| Mobile: good stops per day, low revenue per route hour | Long first and last legs, or cheap small stops | Re-zone; minimum stop charge |

## Example month, solo salon groomer

| Metric | Before | After 90 days | How |
|---|---|---|---|
| Units available per week | 75 | 75 | |
| Units completed per week | 57 (76%) | 66 (88%) | Short-notice list, float released at 1 pm |
| Revenue per unit | $27 | $30 | Repriced doodles and overdue coats |
| Weekly revenue | $1,539 | $1,980 | |
| No-show + late cancel | 11% | 5% | Card on file and reminders (see sibling type) |
| Average cycle | 8.5 weeks | 6.5 weeks | Owned slots |

Annualised over 48 weeks: $73,900 to $95,000, about $21,000 more in **sales**, not profit, with no added table hours. Groomer pay, supplies and card fees come out of it. This is a constructed illustration, not a case study.

## Revenue impact estimate

What the levers in this folder are worth for one groomer at an illustrative $75 average ticket and 240 working days. Each line is arithmetic on stated assumptions and shows revenue, not profit, unless marked net. They overlap, so do not add them all.

| Lever | Assumption | Annual impact |
|---|---|---|
| Refill half of lost slots | 3 holes a week, half recovered | +$5,400 |
| One elastic 1-unit service per day beyond cap | $35, 200 days | +$7,000 |
| Time standards corrected, half an hour a day recovered | 0.4 more dogs a day | +$7,200 |
| Shorter cycles (8.5 to 6.5 weeks) on 120 clients | +1.9 visits per client per year, capacity permitting | +$17,100 of demand |
| Bather for an owner-groomer | +3 to 4 dogs a day less $134 loaded wage and supplies (see [`assistant-bather-leverage.md`](assistant-bather-leverage.md)) | +$18,000 to $35,000 net |
| Mobile: drive time 25 to 12 minutes per leg | +0.8 dogs a day at $125 (the van P&L's assumption); $107 is what groomers reported in [a 2023 survey](https://wagntails.com/breaking-down-mobile-dog-grooming-prices/) | +$24,000; $20,500 at $107 |
| Front desk frees groomers (4-groomer shop) | +1 to 2 dogs per groomer per day ([Groomer to Groomer, 2018](https://www.groomertogroomer.com/more-pets-more-profit-getting-your-employees-to-pull-their-own-weight/)) less 45% loaded commission, supplies and about $160 a day for the desk | -$7,500 to +$23,400 net |

A realistic combined expectation for a groomer who has never managed the schedule deliberately is 10% to 20% more revenue from the same hours in the first year. That is an unsourced estimate. A vendor's marketing page claims the same 10% to 20% but shows no data, so it is not confirmation ([MoeGo](https://www.moego.pet/staff-management-roi)). After that, capacity is largely spent and price becomes the lever ([`../unit-economics/levers-ranked-by-profit-impact.md`](../unit-economics/levers-ranked-by-profit-impact.md)).

## Review rhythm

- **Daily (2 min):** did the day finish on time; any hole unfilled; any dog over by 30+ minutes.
- **Weekly (15 min):** the weekly five; update unit values for dogs that overran.
- **Monthly (30 min):** the monthly five; decide one change.
- **Quarterly:** if utilisation is above 85% and weeks booked out above 4 for the whole quarter, raise prices with 30 to 60 days' notice, memberships 15 to 20 days in the US and 30 to 60 in British Columbia ([`../pricing/price-increase-playbook.md`](../pricing/price-increase-playbook.md)).

## How a groomer makes money with this

1. Start the daily log tomorrow; you need two weeks of data before any target means anything.
2. Calculate revenue per table hour for last week. Compare it with what you need to earn per hour; the gap is your agenda.
3. Pick the worst of the weekly five and work only on that for 30 days.
4. Share dogs per day and revenue per hour with employed groomers weekly; pair it with the quality check, and tie no bonus to speed or dog count ([`../hiring-training-retention/performance-management.md`](../hiring-training-retention/performance-management.md)).
5. Use the quarterly rule to decide on price increases by number rather than by mood. A person still sets the rise and sends the notice.
