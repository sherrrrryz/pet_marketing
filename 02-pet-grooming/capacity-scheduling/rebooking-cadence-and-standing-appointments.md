---
title: Rebooking Cadence and Standing Appointments — The Capacity Side
domain: pet-grooming
type: capacity-scheduling
angle: rebooking-cadence-and-standing-appointments
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [capacity-math-dogs-per-day.md, waitlists-and-fill-the-gaps.md, metrics.md, scripts-and-templates.md, ../recurring-revenue-programs/prebooking-system.md, ../recurring-revenue-programs/standing-appointments.md, ../recurring-revenue-programs/maintenance-schedule-by-coat.md, ../recurring-revenue-programs/pricing-the-frequency-discount.md, ../no-shows-deposits/policy-design.md, ../seasonality/holiday-rush-playbook.md, ../customer-types-expectations/client-lifetime-value.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Rebooking Cadence and Standing Appointments — The Capacity Side

Scope note: how to sell prebooking, design memberships and price frequency discounts belongs to [`../recurring-revenue-programs/`](../recurring-revenue-programs/prebooking-system.md). This file covers what cadence does to the calendar: how many slots a client base consumes, how much of the book to pre-commit, and how to lay cycles out so the week is level.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Why cadence is a capacity tool

A book built from one-off calls is lumpy: slammed before holidays, hollow in February. A book built from fixed cycles is known weeks ahead, so you can see holes early enough to sell them. Practitioners in the trade press go as far as making a recurring schedule mandatory: established clients stay on a 4-, 5- or 6-week cycle set by the dog's needs, and those who miss go to the back of the line ([Groomer to Groomer, July 2023](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/)).

Recurring dogs are also faster dogs. A coat seen every 4 weeks is in maintained condition and hits its time standard; the same coat at 12 weeks needs up to an extra unit ([`time-standards-by-breed.md`](time-standards-by-breed.md)). Shorter cycles raise both visits per year and units completed per hour.

## Cycle length by coat (capacity view)

| Coat / service | Practical cycle | Visits per year |
|---|---|---|
| Drop coats and curly coats kept in length (Shih Tzu, Poodle, doodle) | 4 weeks | 13 |
| Same coats in a short trim | 6 weeks | 8-9 |
| Wire and sporting trims | 6-8 weeks | 6-8 |
| Double coats, bath and de-shed | 8-12 weeks | 4-6 |
| Short coats, bath and nails | 8-12 weeks, nails every 4 | 4-6 plus nail visits |
| Bath-between-grooms for long trims | 2 weeks | alternating with full grooms |

The 4-to-6-week range for coated breeds matches the cycle used by the practitioners cited above; all other rows are unsourced estimates. The Kennel Club's grooming page, sometimes cited for an 8-to-12-week double-coat interval, gives no professional interval. The coat-by-coat reasoning is in [`../recurring-revenue-programs/maintenance-schedule-by-coat.md`](../recurring-revenue-programs/maintenance-schedule-by-coat.md).

## How many clients fill one groomer

```
active clients needed = (units per week) / (average units per visit / average weeks between visits)
```

Easier as a table. One groomer selling 65 units a week (13 a day, 5 days), average visit 2.6 units including changeover, so 25 dogs a week, or 5 a day (the reference groomer in the pay files does 6, which needs 20% more clients):

| Average cycle | Active dogs needed to stay full |
|---|---|
| 4 weeks | 100 |
| 5 weeks | 125 |
| 6 weeks | 150 |
| 8 weeks | 200 |
| 10 weeks (typical of an unmanaged book; unsourced estimate) | 250 |

This is the most useful number in the file. A groomer whose clients average 10 weeks needs 250 active dogs and constant marketing to stay full. Moving the same base to a 6-week average means the same chair is filled by 150 dogs, and the other 100 become a waitlist, a second groomer's starter book or the justification for a price rise. It also tells a new groomer when to stop taking clients: at roughly 150 dogs on 6-week cycles, close the book.

Revenue effect per client (arithmetic at an illustrative $75): 10-week cycle is 5.2 visits and $390 a year; 6-week is 8.7 visits and $650; 4-week is 13 visits and $975.

## How much of the book to pre-commit

| Share of units held by standing appointments | Effect |
|---|---|
| Under 40% | Daily scramble; income swings with the phone |
| 60-75% | Stable, with room for new clients, add-on time and waitlist moves |
| Over 90% | No way in for new clients or a sick-day reschedule; price is too low |

Targets are unsourced estimates. There is no published grooming benchmark for rebooking rate that I could find; MoeGo lists "% recurring appointments" and "weeks booked out" as the stability metrics to track but gives no target values ([MoeGo, May 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)). For orientation only, a UK hair-salon software vendor puts the average hair salon's rebooking rate, counted as booked within 24 hours of the last visit, at around 45% and argues for at least 60% ([SalonIQ](https://www.saloniq.com/article/increase-your-salon-bookings/); no method shown). That is hair, not grooming.

Reserve by rule: keep 2 to 3 units per groomer per day unbookable until 7 days out. They absorb new clients, reschedules from sick days (a sick pet only once its vet agrees) and move-ups; released a week ahead, they go to the waitlist.

## Slot ownership: same day, same time, same groomer

A standing appointment is a slot the client owns: "every fourth Tuesday at 9:00 with Maria".

- **Capacity benefit**: the day is pre-sequenced. You know the 9:00 dog is a 3-unit Shih Tzu in maintained coat, every time.
- **Mobile benefit**: fixed weekday equals fixed zone ([`route-planning-for-mobile.md`](route-planning-for-mobile.md)).
- **Rule**: the slot is kept as long as it is used. Miss without notice and it is released; the practitioner standard cited above is back of the line on the first miss and off the list on the second, except real emergencies such as an ill pet. Policy wording, deposits and enforcement are in [`../no-shows-deposits/policy-design.md`](../no-shows-deposits/policy-design.md).
- **Before you book ahead:** the client must say yes to the dates. Charge no no-show fee on a date they have not confirmed. Tell them the price on the day of the visit applies, unless you have locked a price in writing.
- **Year-ahead booking**: set all 13 (4-week) or 9 (6-week) appointments each November for the next year. Holiday weeks are then allocated to regulars first, which is the fairest and most profitable way to ration December ([`../seasonality/holiday-rush-playbook.md`](../seasonality/holiday-rush-playbook.md)).

## Levelling the week

Cycles cause collisions: a 4-week and a 6-week client who share a Tuesday will clash every 12 weeks. Practical rules:

1. **Name the weeks.** Label weeks A, B, C, D (4-week clients) and 1 to 6 (6-week clients). Every standing client belongs to a week label and a weekday.
2. **Cap by unit, per day, per label.** For example, no more than 9 of 13 units on any day are standing; the rest stays flexible.
3. **Spread the heavy dogs.** Maximum one dog of 5+ units per groomer per day unless a bather is in ([`scheduling-models.md`](scheduling-models.md)).
4. **Fill weak days first.** New standing clients are offered Tuesday to Thursday mid-day before Saturday. Saturday is the slot everyone wants; give it to clients on the shortest cycles.
5. **Plan around closures.** When a holiday or your vacation hits a client's week, move them earlier, not later, so coats do not arrive overgrown.

## Rebooking at checkout: the minimum mechanics

The selling technique is covered in [`../recurring-revenue-programs/prebooking-system.md`](../recurring-revenue-programs/prebooking-system.md). For capacity purposes three mechanics matter:

- **Screen first.** Before you offer a time to a new client, ask about hurt or ill now, bites, health, medicines, age and vaccines, and have a named person check the answers. A hurt or ill pet goes to a vet, not into the book. Before each standing visit ask: any change in health, or any bite, since last time?
- Offer a specific slot, not a question: the same weekday and time, N weeks out (script in [`scripts-and-templates.md`](scripts-and-templates.md)).
- If the client will not commit, ask to pencil in a tentative date and confirm by text a week ahead. If they do not confirm, release it and charge nothing. A penciled slot can be released; an empty one cannot be reclaimed.
- Record the reason for every "I'll call you". Three reasons (schedule unknown, price, dissatisfaction) need three different fixes.

## Measuring it

| Metric | Formula | Target |
|---|---|---|
| Rebook-at-checkout rate | Visits leaving with a future appointment / visits | 70%+ (unsourced estimate) |
| Standing share | Standing units / total units sold | 60-75% (unsourced estimate) |
| Average cycle | Mean weeks between visits, active coated-breed clients | 6 or under |
| Weeks booked out | First date with a 3-unit opening, per groomer | 2-3; 4 or more for new clients means raise prices, then add capacity (unsourced estimate) |

Definitions and dashboard: [`metrics.md`](metrics.md) and [`../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md`](../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md).

## How a groomer makes money with this

1. Calculate your average cycle from last year's visits. Then use the table to see how many active dogs your chair really needs.
2. Give every coated-breed client a week label and offer them an owned slot at their next visit.
3. Hold 2 to 3 units a day back until 7 days out for new clients and move-ups.
4. In November, offer standing clients dates for the full next year, holidays first, and book the ones they accept.
5. Once standing share passes 75% and you are 4+ weeks out, close the book to new clients below your target ticket and raise prices with 30 to 60 days' notice ([`../pricing/price-increase-playbook.md`](../pricing/price-increase-playbook.md)).
