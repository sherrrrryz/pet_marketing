---
title: A Cat Hour Against a Dog Hour - The Math Before You Swap
domain: ai
type: ai-for-cat-grooming
angle: cat-hour-versus-dog-hour
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, quiet-cat-block.md, cat-booking-and-pricing.md, revenue-impact.md, ../../../02-pet-grooming/cat-grooming/economics.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../ai-profit-from-a-full-book/fundamentals.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# A cat hour against a dog hour

Cats are often sold as "premium". Whether they pay depends on one question: **what would that hour have held instead?**

## Inputs

Cat prices, minutes and supplies are the [02 menu and margin table](../../../02-pet-grooming/cat-grooming/economics.md), which are planning assumptions. Minutes blocked include its 10 minutes of changeover per cat.

Left = price - supplies - 3% card fee - 50% commission x 1.12. The owner column has no commission and is before paying yourself.

| Cat service | Price | Minutes blocked | Left, commission groomer | **Left per hour** | Left per hour, owner grooms |
|---|---|---|---|---|---|
| Short-hair bath | $95 | 70 | $34.95 | **$29.96** | $75.56 |
| Long-hair bath | $135 | 100 | $48.35 | **$29.01** | $74.37 |
| Lion cut with bath | $165 | 110 | $62.65 | **$34.17** | $84.57 |
| Nail trim, alone | $25 | 20 | $9.25 | **$27.75** | $69.75 |
| *Salon dog, 02 comparison* | $75 | 75 | $28 | ***$22.40*** | $56.00 |

The dog row is the 02 cat file's comparison day: six $75 dogs in 450 table minutes. The shared salon model elsewhere ($80, 45% commission) leaves $34. Never mix the two in one comparison.

**On paper a cat hour leaves $5 to $12 more than an average dog hour.** That lead is thin, and a cat day rarely fills every minute. A long-hair bath that takes two hours instead of 90 minutes drops to about $22 an hour, level with the dog. Time decides it.

## The day test

| Day | Sales | Left after groomer pay, supplies, fees |
|---|---|---|
| 6 dogs at $75 | $450 | $168 |
| 5 cats, the ceiling | $655 | $244 |
| 4 cats, the base day | $490 | $181 |
| 3 cats, all completed | $368 | $136 |
| 3 cats, one stopped, helper paid | $270 | $80 |

Four cats beat six dogs by about $13. Three lose by at least $32. So on a day you could fill with dogs, **one empty cat slot already loses money**.

For an owner who grooms, six dogs leave $420 a day and each cat about $114. Three cats fall about $80 short; four come out about $35 ahead.

## What the hour was worth before

| The hour now holds | Extra from one average cat (commission salon) |
|---|---|
| Nothing | **$45** |
| A dog you would have groomed ($42 of dog work per cat slot: $168 / 4) | **$3** |
| A better-than-average dog: bath and de-shed, small regular | Often less than zero. Use your own [per-hour figures](../ai-profit-from-a-full-book/fundamentals.md) |

An hourly groomer changes the picture. If she is paid whether or not a pet is on the table, a cat in an empty hour leaves the full price less supplies and card fee: about $114.

## Run it on your numbers

```
Use code. Two files: cats.csv and dogs.csv, last 6 months, with service,
coat, price before tax and tip, actual start and finish, status.
Commission [50]%, payroll cost [12]% of commission, card fee [3]%,
supplies per pet [cat $5, dog $3]. Changeover [10] minutes per pet.
1. For each cat service and each dog group: count, median minutes blocked,
   average amount left, amount left per hour blocked.
2. Leave out groups with fewer than 5 visits. Say which.
3. Which cat services beat the dog average per hour, and which do not?
4. For each that does not, the price or the minutes that would bring it level.
5. How many cats a day match my average dog day?
Do not predict demand. Do not comment on any animal's health or behaviour.
Do not advise working faster.
```

Check one line by hand before you believe the rest.

## Never close the gap by going faster

If a service falls short, change the price or the plan. Rushing a cat risks a bite, an injury or a frightened animal that does not come back. The minutes in your log are a fact to price around, not a target to beat.

**Price needed** = (hourly target x minutes blocked / 60 + supplies) / share kept. The share kept is 1 - 3% - 56% = 41% with a commission groomer. To leave $30 an hour on a cat that blocks 130 minutes: ($30 x 2.17 + $7) / 0.41 = **about $176**. If the market will not pay that, offer a shorter service or a shorter interval instead.

## Vans and home studios

- **Van:** add the drive. A $135 cat with 90 minutes of work and 30 of driving bills $67.50 an hour, against $125 dog stops that leave about $68 an hour with driving included ([van figure](../ai-profit-from-a-full-book/by-business-type.md)). After supplies, card fee and fuel the cat is behind. Two cats in one home, or a trip fee, fixes it.
- **Home:** the per-cat lead is largest here because no commission is paid. Your limit is hours and permit rules, not rooms.

## How a groomer makes money with this

- Put cats in hours that are empty now. Each is worth about $45 with a commission groomer, against $3 if it replaces a dog.
- Time your next ten cats, then, with 30 to 60 days' notice, reprice whichever service leaves less per hour than your dogs do.
- Lead with short-hair baths and lion cuts. Charge long coats by time.
- Swap a dog day for a cat day only when four or more cats are confirmed for it, week after week.
