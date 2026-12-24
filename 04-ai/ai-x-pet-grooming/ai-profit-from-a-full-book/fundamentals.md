---
title: "Contribution per table hour: the number that matters when you are full"
domain: ai
type: ai-profit-from-a-full-book
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, client-mix-scorecard.md, ../ai-booking-and-scheduling/capacity-math.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../../02-pet-grooming/pricing/price-per-hour-method.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Contribution per table hour

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The formula

```
contribution per table hour =
  (price - commission - card fee - supplies - fuel for that stop)
  / (hours the dog really blocks, including changeover and overrun)
```

Leave out rent, insurance and software. They do not change when you swap one dog for another. For an owner who grooms, the answer is before paying yourself.

Shares to use if you have not worked out your own, from the [unit economics models](../../../02-pet-grooming/unit-economics/_overview.md): a commission salon keeps about 43% of a groom, a van 87%, a home studio 94%.

**A dog going home to an empty table is a different problem.** This number only guides you when another dog would take the time. If you have open slots, take almost any safe, paying dog and work on demand instead.

## Are you really full?

Three tests. All should be true, outside the holiday and spring rushes:

1. New clients have waited more than three weeks for two months running ([where that threshold comes from](../../../05-lead-conversion/general/waitlists-and-full-book/capacity-signals-to-raise-price.md)).
2. A cancelled slot refills most of the time.
3. The day is full of booked minutes, not only of names. Six dogs with 25-minute holes between them is a scheduling problem.

Ask AI to check the third from your export:

```
Use code. File: appointments.csv with date, groomer, start, end, status.
For completed visits in the last 8 weeks, for each groomer and weekday, show:
shift minutes, booked minutes, percent booked, number of gaps of 15-44
minutes, number of gaps of 45+ minutes. Shift hours are [list].
List rows you could not use. Do not estimate missing times.
```

## A worked book

A home-based groomer doing 1,150 grooms and $86,250 a year. The totals match the shared home model; the split between dogs is my assumption, for illustration.

| Dogs | Grooms | Price | Minutes blocked | Revenue | Left per groom (94%) | **Left per hour** |
|---|---|---|---|---|---|---|
| Small, drop or curly coat | 500 | $70 | 85 | $35,000 | $65.80 | **$46.45** |
| Smooth coat, bath and tidy | 200 | $50 | 50 | $10,000 | $47.00 | **$56.40** |
| Medium doodle | 250 | $105 | 130 | $26,250 | $98.70 | **$45.55** |
| Double coat, bath and de-shed | 200 | $75 | 70 | $15,000 | $70.50 | **$60.43** |
| **Whole book** | 1,150 | $75 | 86 | $86,250 | $70.50 | **$49.14** |

Three things to notice:

- The $50 bath beats the $105 doodle per hour. Priced by the dog, it looks like the poorest work in the shop.
- The doodle would need to be about **$113** to match the book's average hour. That is a small, explainable step.
- The spread is $46 to $60, not $20 to $100. Real gains here come from many small corrections, so distrust any AI summary that promises to double your income.

Minutes start from the [time standards table](../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md) plus 10 for changeover. Yours will differ. Time 20 dogs before you act.

## Hours are not all equal

- **Physical load.** Two giants back to back may earn well and cost you the next day. Set a personal cap and tell the AI it is a hard limit.
- **Time of week.** A Saturday hour with a queue is worth more than a Tuesday hour with none.
- **Reliability.** Multiply by the share of visits that happen. A $60-an-hour client who misses one visit in five earns $48 an hour, if the missed slots stay empty.

## What AI adds, and what it does not

| Task | AI | You |
|---|---|---|
| Work out the figure for 400 clients | Good, when it runs code on your export | Check five by hand |
| Read groomer notes for "ran long", "two-person dog" | Good, with quotes from the note | Decide what the note means |
| Judge whether a dog is safe or well enough to groom | Never | Always, with the vet when needed |
| Decide who leaves | Never | Always |

## How a groomer makes money with this

- Work out the figure for your four commonest dogs tonight. It takes ten minutes and a calculator.
- Bring the lowest group up to your average hour first: price it at `average hour x hours blocked / share you keep`.
- Promote the highest-earning group to existing clients, at pickup or by text to those who agreed to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name and STOP line). In the example, that is de-sheds and baths.
