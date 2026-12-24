---
title: Route metrics — what to measure, how to collect it and what good looks like
domain: ai
type: mobile-route-optimization
angle: metrics
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, drive-time-economics.md, playbook.md, mistakes-and-failure-modes.md, prompts-and-templates.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../../cost-and-roi/_overview.md, ../../../02-pet-grooming/capacity-scheduling/metrics.md, ../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Route metrics

Nine numbers, a five-minute daily log and a fifteen-minute Friday review. Without them you cannot tell whether zone days or a routing subscription did anything. Capacity metrics that are not about driving (utilization, rebooking rate) are in [`02-pet-grooming/capacity-scheduling/metrics.md`](../../../02-pet-grooming/capacity-scheduling/metrics.md).

Benchmarks for mobile-grooming routes barely exist in public. The few figures I found are from business blogs and one vendor case study; the targets below are therefore mostly my estimates and are marked. Your own baseline is the benchmark that matters.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The nine metrics

| # | Metric | Formula | Target, suburban solo van | Basis |
|---|---|---|---|---|
| 1 | **Average between-stop leg** | Drive minutes between stops / (stops - 1) | Under 15 min; under 12 is excellent | Advice aimed at mobile groomers cites 10-15 minutes as the goal and 30+ when routing is loose ([Pulse RevOps](https://pulserevops.com/knowledge/q9566), business blog) |
| 2 | **Drive minutes per day** | Sum of all legs, including home legs | Under 110 | Same source estimates 60-90 minutes a day for a solo groomer; I allow more for the home legs |
| 3 | **Drive share of day** | Drive minutes / door-to-door minutes | Under 18% | Unsourced estimate |
| 4 | **Miles per dog** | Day's miles / dogs groomed | Under 8 | Unsourced estimate; one groomer quoted in a start-up guide reported 25-50 miles a day (not verified), which at 5-6 dogs is roughly 4-10 |
| 5 | **Revenue per route hour** | Day's revenue / door-to-door hours | $65+ at a $110 ticket | Arithmetic from [drive-time-economics.md](drive-time-economics.md) |
| 6 | **Stops and dogs per day** | Count | 6 dogs, moving to 7 on dense days | One guide calls 4-6 workable for a solo van, so 6 is the top of the range ([drive-time-economics.md](drive-time-economics.md)) |
| 7 | **Zone compliance** | Appointments on their zone day / all appointments | 90%+ | Unsourced estimate |
| 8 | **Zone fill** | Booked slots / available slots, per zone day | 85%+ | Unsourced estimate |
| 9 | **On-time arrival** | Arrivals inside the promised window / stops | 90%+ | Unsourced estimate |

Supporting numbers worth a glance each month: travel-fee revenue, out-of-area inquiries by zip, longest leg of the week and who caused it, fuel spend per dog.

For comparison, the one published before-and-after I found is a vendor's: 52% lower average drive time and 15% more appointments per groomer at a 10-van operation ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/), self-reported, no method given).

## How to collect the data

| Source | Gives you | Effort | Caveat |
|---|---|---|---|
| Grooming software drive-time display | Planned minutes and miles between appointments. MoeGo shows these on Growth and Ultimate plans ([MoeGo help](https://help.moego.pet/en/articles/13979235-mobile-grooming-display-driving-time-distance)) | None | Planned, not actual |
| Odometer photo at start and end of day | Actual miles | 10 seconds | Also serves as a mileage record for taxes; ask your accountant what log format they want |
| Notes or voice memo at each arrival ("arrived Bella 10:12") | Actual legs and on-time arrival | 5 seconds a stop | Easy to forget; pair it with the "I'm here" text you already send |
| Phone location history (Google Maps Timeline or similar) | Actual legs after the fact | None, if enabled | Settings and availability have changed in recent years; check that it is still recording on your phone (unverified) |
| Route app export | Planned vs actual, if the app tracks completion | Low | Depends on the tool |
| Booking system export | Dogs, revenue, zone per appointment | Low | — |

Minimum viable log: two odometer photos and one arrival timestamp per stop. That is enough for metrics 1-6 and 9.

## Daily log (copy into a spreadsheet)

| Date | Zone | Leave home | Arrive 1 | ... | Arrive home | Odo start | Odo end | Dogs | Revenue | Stops on time | Out-of-zone stops |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 12/15 | West | 7:35 | 8:02 | | 5:48 | 48,210 | 48,254 | 6 | $675 | 6/6 | 0 |

Spreadsheet formulas, assuming one row per day:

```
Door-to-door minutes  = (ArriveHome - LeaveHome) * 1440
Grooming minutes      = sum of service minutes from the booking export
Drive minutes         = Door-to-door - Grooming - Overhead (lunch, dump)
Miles                 = OdoEnd - OdoStart
Miles per dog         = Miles / Dogs
Revenue per route hr  = Revenue / (Door-to-door minutes / 60)
Drive share           = Drive minutes / Door-to-door minutes
```

If you log each arrival and departure, compute legs directly instead of by subtraction; it is more accurate, because "grooming minutes" from the booking system are planned, not actual.

## Weekly scorecard

| Metric | Baseline wk | This wk | Target | Status |
|---|---|---|---|---|
| Avg between-stop leg | 22 | 14 | <15 | OK |
| Drive min/day | 170 | 118 | <110 | Close |
| Miles/dog | 11.8 | 7.9 | <8 | OK |
| Rev/route hr | $59 | $65 | $65+ | OK |
| Zone compliance | 45% | 82% | 90% | Migrating |
| Zone fill (lowest zone) | — | 67% South | 85% | Market South |
| On-time arrival | 80% | 93% | 90% | OK |
| Days with 7 dogs | 0 | 1 | 3 | Building |

Figures are illustrative.

## Friday review, 15 minutes

1. Fill the scorecard.
2. Name the three longest legs and the client at the end of each. Same names as last week? Act: move day, fee or release.
3. Lowest zone fill: that zone gets next week's neighbour asks and posts.
4. Any late arrivals: was it drive time or a dog that ran over? If the dog, fix the service-time estimate, not the route.
5. Paste the week into the route-audit prompt in [prompts-and-templates.md](prompts-and-templates.md) for a second opinion. An LLM summarizing your own logged numbers is a reasonable use; reporting patterns are in [`ai-marketing-analytics-and-reporting`](../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md).

## Turning metrics into dollars

| Change in metric | Dollar meaning on the reference van |
|---|---|
| Drive minutes down 10 a day | 40 hours a year. Worth $0 in revenue until it adds up to a sellable block |
| Drive minutes down 85 a day and one more dog on 3 days of 5 | About $14,400 a year net |
| Miles per dog down by 1 | 6 miles a day x 240 x $0.44 = about $630 a year |
| Revenue per route hour up $1 | About $2,400 a year of revenue at 10 route hours x 240 days |
| Zone fill up 10 points on one zone day | 0.6 slots a week x 48 x $110 = about $3,200 a year of revenue, $2,900 net |
| On-time arrival up, one fewer missed-window no-answer a month | $1,320 a year of revenue, $1,200 net |

Revenue per route hour is the best single number, because it rises whether you add a dog, shorten the day or raise price. It also lets a mobile groomer compare honestly with a salon chair; see [`revenue-per-groomer-per-day.md`](../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md).

## Measuring whether a tool paid for itself

Run this at day 90 after adopting software or zone days:

```
Annual gain = (added dogs per week x net revenue per dog x 48)
            + (miles saved per day x cost per mile x 240)
            + travel fees collected per year
Annual cost = subscription x 12 + (your setup hours x your hourly rate, year 1 only)
Payback     = Annual cost / (Annual gain / 12) months
```

Example: MoeGo Growth over Basic is $600 a year more (prices in [tools-and-vendors.md](tools-and-vendors.md)); 8 setup hours at $66 is $528. Gain: 1.5 added dogs a week x $100 net x 48 = $7,200, plus 25 miles a day x $0.44 x 240 = $2,640, plus $900 in fees = $10,740. Payback is about 1.3 months. If the added dogs are zero, the gain is $3,540 and payback about 4 months. If drive minutes did not fall at all, cancel the upgrade.

Attribution caution: seasonality moves dogs per day on its own (spring and pre-holiday peaks). Compare the same weeks year on year where you can, and lean on the drive metrics (1-4), which season affects less.

## Fleet additions

| Metric | Why |
|---|---|
| All nine, per van and per groomer | Finds the bad territory or the groomer who needs help |
| Spread between best and worst van on revenue per route hour | Over 15% suggests unbalanced zones (unsourced threshold) |
| Cross-van reassignments per week | More than 2 means territories need redrawing or a fleet optimizer is justified |
| Planned vs actual drive minutes | Large gaps mean bad service-time estimates or bad traffic assumptions |
| Groomer finish-time variance | A fairness and retention signal |

## How a groomer makes money with this

1. Start the two-photo, one-timestamp log on Monday. One week gives you a baseline.
2. Watch revenue per route hour above all. If it is under $60 at a $110 ticket, the route has room.
3. Each Friday, act on the single longest recurring leg: move, fee (after 30-60 days' notice and their written agreement) or release that client.
4. Use zone fill to aim marketing; ten points of fill on one zone day is about $3,200 a year of revenue, $2,900 net.
5. At day 90, run the payback formula. Keep tools that returned at least 3x their cost, give one 30-day fix at 1-3x, and cancel below 1x.
