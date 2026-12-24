---
title: "Shorten the slot: turning saved minutes into a sold groom"
domain: ai
type: ai-profit-from-a-full-book
angle: shorten-the-slot
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, ../ai-booking-and-scheduling/appointment-duration-estimation.md, ../ai-booking-and-scheduling/duration-analysis-worked-example.md, ../../../02-pet-grooming/daily-operations-sops/speed-techniques.md, ../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Shorten the slot

Time saved has no value on its own. It pays only when enough of it lands together to hold another paid dog. This file finds the minutes, then moves them next to each other.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Where the minutes hide

| Leak | How AI finds it | Fix |
|---|---|---|
| Slots padded for safety years ago | Actual minutes well under booked, visit after visit | Book the dog's own usual time plus a few spare minutes |
| Gaps of 15 to 40 minutes | Gap count by weekday | Restack start times |
| Phone and door interruptions | Overruns cluster at certain hours | Quiet hours, with the phone answered another way |
| Overgrown coats | Overrun rises with days since last visit | Shorter interval, or longer slot at a higher price |
| Drying | Stage times, if you log them | Equipment or order of work |
| Consultation at drop-off | First visits overrun | Send questions the day before |

How to estimate durations properly is in [appointment duration estimation](../ai-booking-and-scheduling/appointment-duration-estimation.md). Faster technique belongs to [speed techniques](../../../02-pet-grooming/daily-operations-sops/speed-techniques.md). Never let a target rush a frightened, old or struggling dog.

## The arithmetic, with the catch

In the [worked book](fundamentals.md#a-worked-book), 250 doodle grooms finish 15 minutes sooner. That frees 62.5 hours a year.

- **Best case:** every hour resold at the book's average, $49.14: **$3,071**.
- **Realistic case:** doodles come about one a day, so each day gains a stray 15 minutes. No service fits in it. Gain: **$0**, plus an earlier finish.
- **What makes it pay:** two doodles on the same day free 30 minutes. Add a 20-minute gap and a smooth-coat bath fits (50 minutes, $47.00 left). Doing that once a week for 46 weeks leaves **$2,162**.

So the money is in the restacking.

## The restacking prompt

```
Use code. Here is one normal week: groomer, day, start, end, dog type,
standing client yes/no. And here is minutes by dog type: [table].
Goal: create as many open blocks of [50] minutes or more as possible.
Rules:
- Never move a standing client by more than [30] minutes, or to another day,
  without marking it "ask client".
- No groomer gets more than [2] large or hard dogs a day.
- Keep a [30]-minute lunch and [10] minutes between dogs.
- Leave one [20]-minute buffer after midday.
Show the week before and after, blocks created, and the fewest client
messages needed. If a block cannot be made, say so.
```

Expect mistakes. Assistants can break a rule while claiming to follow it, so check each day against your calendar before texting anyone.

## Sell the new block

Offer the opening to what fits it, in this order:

1. A regular's bath or de-shed between full grooms.
2. A small dog from the waitlist.
3. A nail or face-tidy cluster, if you sell several back to back.

Example text to a client who has agreed to marketing texts and has not opted out, sent 10 am to 7 pm, Monday to Saturday, never on a legal holiday ([why](../../risks-and-compliance/appointment-texts-state-by-state.md)):

> Hi [First], it's [Your name] at [Business]. We've opened a 50-minute bath and brush spot on [day] at [time], $[50]. It would keep [Pet]'s coat easy until the groom on [date]. Want it? Reply YES, and tell me any change in health, or any bite, since last time. Reply STOP to opt out.

## When not to shorten

- Your redo rate goes up. One free redo uses more time than a month of trimming.
- The saved time was your only break. Hands and backs are the asset ([groomer health](../../../02-pet-grooming/groomer-health-career/_overview.md)).
- Commission staff would do more dogs without a say in it. Agree it first.

## How a groomer makes money with this

- Time every dog for three weeks. Correct the ten worst-booked regulars.
- Pick one weekday and restack only that day. Sell the block for four weeks, then decide on the next day.
- If the block does not sell, take the early finish and stop optimizing.
