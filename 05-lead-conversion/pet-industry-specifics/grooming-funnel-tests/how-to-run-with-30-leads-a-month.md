---
title: How to run grooming tests with 30 leads a month
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-tests
angle: how-to-run-with-30-leads-a-month
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [test-backlog.md, worked-example.md, ../solo-groomer-hands-busy-problem/daily-routine.md, ../grooming-funnel-benchmarks/wait-time-vs-conversion-data.md, ../groomer-dollar-math/model-home-based.md]
builds_on: [../../general/ab-testing-booking-funnel/small-sample-methods.md, ../../general/ab-testing-booking-funnel/fundamentals.md, ../../general/ab-testing-booking-funnel/test-log-template.md, ../../general/ab-testing-booking-funnel/mistakes.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# How to run grooming tests with 30 leads a month

Thirty new leads a month is a normal number for a solo groomer or one van. Layer 1 says what that allows: one big-change test a quarter, measured on the step nearest the change ([fundamentals](../../general/ab-testing-booking-funnel/fundamentals.md)). The designs and thresholds are in [small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md). General errors are in [mistakes](../../general/ab-testing-booking-funnel/mistakes.md). This file is the grooming routine around them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What 30 leads turn into

Using reach and show rates near those in the models `(unsourced estimates)`:

| Stage | Per month | Time to 60 (30 per version) |
|---|---|---|
| New leads | 30 | 2 months |
| Reached | 24 | 2.5 months |
| Asked about price | 18 | 3.3 months |
| First visits kept | 14 | 4.3 months |
| Doodle leads (about 30%) | 9 | 6.7 months |
| Puppy, cat or anxious-dog leads | 2–4 each | Over a year |

So test on **reached leads, price askers or first pick-ups**. Do not test on one breed. Adopt sensible practice for the rare cases and move on.

Two groups do not depend on lead volume, and small shops forget them:

- **Lapsed clients.** If 70 people have agreed to texts and not visited for four months, you can test two messages in one afternoon by sending each to every other name.
- **All pick-ups.** A rebooking sentence can be tried on regulars without a standing slot as well as first-timers. Log the two groups separately.

## Before you start: three checks

1. **Do you have open slots?** A full solo book needs about eight leads a month to stay full ([capacity-constrained conversion](../groomer-dollar-math/capacity-constrained-conversion.md)). If you have 30 and are full, stop here and look at your price instead (30 to 60 days' notice for existing clients).
2. **Could it plausibly move the number by 15 to 20 points?** If not, just decide.
3. **Can you do B every time, with wet hands?** If B needs a computer, it will not happen at 11 am. A saved reply will.

## The 12-week plan

**Alternate by week, Monday to Saturday.** A in odd weeks, B in even weeks, six of each. Put a colored card on the grooming table so you can see which week it is. For texts, alternate by lead instead: odd entries in the log get A, even get B.

| When | Do | Time |
|---|---|---|
| Before | Fill in sections 1–3 of the [log](../../general/ab-testing-booking-funnel/test-log-template.md). Write B on a card, and save it as a text shortcut | 30 min |
| Daily | One line per lead at closing | 5 min |
| Friday | Check: did I use this week's version? Count only | 5 min |
| Week 6 | **No peek at the winner.** Check only that both versions are being used | 5 min |
| Week 12 | Add up, apply the rule, decide | 30 min |

The daily line has two columns that a general test log leaves out:

```
Date | Version | Name | Dog type (doodle/long, double, smooth, cat) | Days offered |
Asked price? | Booked? | Kept? | Final price inside quote?
```

## The two things that will fool you

**Dog mix.** Say 30% of your leads are doodles and you have 30 leads per version. By pure chance the doodle share will differ between A and B by 10 points or more about **40% of the time**. If doodle owners book at 40% and others at 65%, a 15-point imbalance moves your result by about 4 points with no difference in the script. That is not fatal, but look at it before you decide. If the mix is lopsided, compare doodles with doodles and the rest with the rest. The [worked example](worked-example.md) shows how.

**Your calendar.** If you are four days out in week 1 and three weeks out in week 9, alternating weeks protects you, because both versions meet both conditions. A before-and-after test does not. Keep weeks in A-B pairs: if you lose a week to illness, drop its partner too.

## Weeks to leave out

| Period | Why |
|---|---|
| Thanksgiving to New Year | Regulars fill the book; strangers are desperate and accept anything |
| First hot spell and spring shed | Calls jump, and many are one-off shave-downs |
| The week of a price change | You would be testing the price |
| Any week you are away, ill or without your van | Nobody ran the version |

That leaves room for about three tests a year:

| Months | Test | Why then |
|---|---|---|
| Mid-January to early April | Phone: last-groom question plus range (#2) | Quieter, with open slots |
| May to July | Pick-up: coat reason at first visit (#3) | Many first visits after the spring rush |
| August to mid-November | Held slot plus bridge (#1), or the hands-busy promise (#10) | Lead time grows toward the holidays |

Numbers refer to the [backlog](test-backlog.md). The seasonal pattern is an `(unsourced estimate)`; use last year's calendar to check yours.

## The count card

For a free, reversible change, with A booking **about half** its leads:

| Leads per version | Adopt B if it is ahead by at least | A useless B passes | A true 20-point gain passes |
|---|---|---|---|
| 20 | 3 bookings | 21% of the time | 69% |
| 25 | 3 bookings | 24% | 77% |
| 30 | 4 bookings | 18% | 75% |
| 36 | 4 bookings | 20% | 82% |

For something that costs money or annoys people, ask for 5 more bookings at 25 or 30 per version, and 6 more at 36. (Binomial calculation; the bar matches the 80% and 90% thresholds in Layer 1.)

If B is ahead by less than the bar, keep whichever is easier to say. If B is behind, drop it. Below 20 per version, do not decide on counts at all.

Read the last two columns honestly. Roughly one useless change in five will slip through, and about a quarter of real 20-point winners will be missed. That is the price of 30 leads. It is still better than judging by the last three phone calls.

## When you cannot count enough

- **Read ten threads.** Lay five A and five B conversations side by side. Where does the owner go quiet?
- **Ask five new clients** at pick-up: "What nearly stopped you booking?"
- **Have a friend call twice**, once in each kind of week, and tell you which one made them want to come.
- **Pool with another groomer.** Two solo groomers in different towns running the same card in the same weeks reach 60 price askers in under two months. Compare A with B inside each shop, then add up. Each sets their own prices; do not discuss or match them.

## How a groomer makes money with this

1. Check for open slots, then choose one test from tier 1 for the next quarter.
2. Put a colored card on the table on Monday and log every lead for twelve weeks.
3. Decide once, using the count card, and write one sentence on what you learned.
4. In the [home-based model](../groomer-dollar-math/model-home-based.md) a kept new client is worth $343 in year one. A test that adds one more a month brings in about $4,100 of revenue a year, before costs, for some five minutes a day.
