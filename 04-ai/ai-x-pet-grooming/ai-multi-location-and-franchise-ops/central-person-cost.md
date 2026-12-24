---
title: Central Staff for 2 to 5 Shops - What One Person Saves, Costs and Must Replace
domain: ai
type: ai-multi-location-and-franchise-ops
angle: central-person-cost
applies_to: [multi-location]
revenue_lever: capacity
related: [_overview.md, shared-calls-for-small-groups.md, centralized-ai-contact-center.md, revenue-impact.md, ../../../02-pet-grooming/unit-economics/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/central-vs-local-booking.md, ../ai-receptionist-and-phone/vendor-comparison.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# What a central person saves or costs

With two or three shops, someone always suggests hiring one person to answer for everyone. Usually it does not pay on recovered calls alone. It pays when desk hours leave the payroll somewhere else.

A larger, six-salon version is in [central versus local booking](../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/central-vs-local-booking.md).

## Inputs (all assumptions unless linked)

| Input | Value |
|---|---|
| Missed calls | 5 a shop a day, 300 days |
| Want to book; would not have called back | 30%; 50%. So 225 lost bookings a shop a year |
| Value of a recovered booking | $74.80 (40% new at $136, 60% existing at $34) |
| Part-time central person | 25 hours a week, $17 an hour, 12% payroll cost, 50 weeks |
| Of the lost calls, the person is on shift for | 60%, and books 50% of them |
| AI phone agent | Always on, books 33%. $150 a month and $300 set-up a shop |
| Listening to calls and fixing facts | 1 hour a week at $40, whatever the number of shops |

Person: 25 x $17 x 1.12 x 50 = **$23,800 a year**. Recovers 67.5 bookings a shop, worth **$5,049**.

AI: recovers 74.25 bookings a shop, worth **$5,554**. Costs $2,100 a shop in year one plus $2,000 for listening. The $150 matches small plans in the [vendor comparison](../ai-receptionist-and-phone/vendor-comparison.md). A true multi-shop plan costs more: the [five-salon model](revenue-impact.md) uses $24,000 a year, which cuts the five-shop result to about $1,770 after listening time.

## Year one, by number of shops

| Shops | Person: recovered | **Person: net** | AI: recovered | **AI: net** | AI net if only half the bookings appear |
|---|---|---|---|---|---|
| 2 | $10,100 | **-$13,700** | $11,110 | **$4,910** | -$650 |
| 3 | $15,150 | **-$8,650** | $16,660 | **$8,360** | about $30 |
| 4 | $20,200 | **-$3,600** | $22,220 | **$11,820** | $710 |
| 5 | $25,250 | **$1,450** | $27,770 | **$15,270** | $1,390 |

Every line needs open slots. With full books, recovered calls are worth close to nothing and both options lose their whole cost.

The last column is the one to plan on. At small sizes AI roughly pays for itself, and a new hire does not.

## When the person does pay

The result changes if the central person **replaces** paid hours. Say each shop stops paying five desk hours a week: 5 x $17 x 1.12 x 50 = $4,760 a shop a year.

| Shops | Net on recovered calls | Hours removed | **Net with hours removed** |
|---|---|---|---|
| 2 | -$13,700 | $9,520 | **-$4,180** |
| 3 | -$8,650 | $14,280 | **$5,630** |
| 4 | -$3,600 | $19,040 | **$15,440** |
| 5 | $1,450 | $23,800 | **$25,250** |

Three tests before you believe this table:

1. **Do the hours leave the schedule?** A calmer receptionist on the same rota saves $0.
2. **Who greets the dogs?** Someone must still take a leash at 8:15. Hours at drop-off and pickup are rarely removable.
3. **Whose hour is freed?** If a groomer used to answer, count it only if she grooms another dog that was waiting: $34, not her wage.

## Cheaper ways to get the same help

| Option | Yearly cost | Best when |
|---|---|---|
| Quietest shop's desk takes the others' overflow | About $0 if hours are truly idle | 2-3 shops, uneven phones |
| AI after hours and as last ring | About $2,000 a shop plus listening | Calls missed at peak and at night, open slots exist |
| Existing receptionist gets 8 extra paid hours for callbacks and rebooking | 8 x $17 x 1.12 x 50 = $7,616 | You have a good one and a callback list |
| New 25-hour central person | $23,800 | 3 or more shops **and** 15 or more desk hours a week leave the shops |
| Full-time central person | $38,080 at 40 hours | Rarely below six shops |

## What to give a central person besides the phone

Calls come in bursts. Between them the person can do work that is done badly in every shop:

- Same-day callbacks from the [shared log](shared-calls-for-small-groups.md).
- Rebooking texts to clients who left without a date, only if they agreed to marketing texts and have not opted out (check on the day; 10am-7pm Mon-Sat, no legal holidays, business name and STOP line in the text).
- The Monday [weekly table](weekly-table-for-2-to-5-shops.md).
- Checking AI calls and updating the openings sheet.

An assistant can draft the texts, sort the callback list (any hurt or ill pet at the top, phoned at once and sent to a vet) and fill the table. It should not decide refunds, comment on a pet's health or send notes to staff on its own. Do not add extra dollars for these jobs until you have counted visits that came from them.

## Prompt: run it on your group

```
Use code. My inputs: shops [ ], missed calls per shop per day [ ], open
slots per shop per week [ ], open days a year [ ], value kept per dog $[ ],
first-year value of a new client $[ ], share of recovered callers who are
new [ ]%, wage $[ ], payroll cost [ ]%, hours a week [ ], desk hours that
will truly leave each shop's schedule [ ], AI price per shop per month $[ ].
Assume 30% of missed calls want to book and half would have called back.
Person books 50% of calls during 60% of open time. AI books 33% of all.
1. Cap recovered bookings at the open slots per shop.
2. Show yearly value, cost and net for: person, AI, both.
   For "both", give the AI only the calls the person did not cover.
3. Repeat with half the bookings.
4. Give the number of removed desk hours at which the person breaks even.
Show negative results as they are.
```

For three shops the break-even is about three removed hours a week in each shop: $8,650 / ($17 x 1.12 x 50 weeks x 3 shops) = 3.0.

## Stop rules

- Review after 60 and 120 days. If the promised desk hours are still on the shop schedules at day 120, end the role or cut the shops' hours that month.
- On calls alone the person needs about 27 recovered bookings a month to cover $23,800. The model above expects only about 17 from three shops. If you are under your own target at day 60, check answer times, then open slots.
- A groomer or manager is again answering at peak after a month: coverage is at the wrong times. Move the hours before adding more.

Plan the change with the people whose hours move, and check notice and scheduling rules in your state or province.

## How a groomer makes money with this

- Do not hire a central person for missed calls alone with fewer than five shops. In this model it loses $3,600 to $13,700 a year.
- Hire one only when you can name the desk hours that will leave each shop.
- Try the free version first: let the quietest desk take overflow for a month and count.
- Use AI for nights and last ring, and judge it on half the bookings you hope for.
