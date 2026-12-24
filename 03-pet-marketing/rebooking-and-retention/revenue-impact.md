---
title: Revenue Impact of Rebooking and Retention — Worked Model
domain: pet-marketing
type: rebooking-and-retention
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, metrics.md, by-business-type.md, visit-frequency-programs.md, ../marketing-metrics-and-benchmarks/_overview.md, ../price-increases-and-communication/_overview.md, ../memberships-and-subscriptions/_overview.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact of Rebooking and Retention — Worked Model

This is a model, not a forecast. Every input is stated so you can replace it with your own. Where an input comes from a published source it is linked; everything else is my assumption and is labeled.

The base inputs differ slightly from the shared reference in [ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) (salon 6 visits and 75% retention; mobile $125 and 7 visits; home 6 visits). That file describes a business already running well; the baselines here are the "before" picture, so visits and retention start lower. The salon ticket is the same $85.

## The model

```
Annual grooming revenue = active pets × visits per pet per year × average ticket
```

Rebooking and retention change two inputs:

1. **Visits per pet**, through the checkout rebook rate and standing appointments.
2. **Active pets**, through annual retention.

### Linking rebook rate to visits per pet

Assumption (unsourced estimate): a client who leaves with a next appointment returns on about a 6.5-week average (8.0 visits a year, after reschedules). A client who leaves without one returns on about a 12-week average (4.33 visits a year).

```
Visits per pet = r × 8.0 + (1 − r) × 4.33     where r = rebook rate
```

| Rebook rate r | Visits per pet per year |
|---|---|
| 18% | 4.99 |
| 32% | 5.50 |
| 45% | 5.98 |
| 60% | 6.53 |
| 75% | 7.08 |

The 18% row lands on about five visits a year, which matches the "nearly five times per year" average for US professional grooming users in a [2018 GlobalPETS article](https://globalpetindustry.com/article/pet-grooming-booming/) (no source given there, and dated) and sits above the roughly four in [2020 APPA survey data in Frontiers](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full). That is the baseline; if your export shows more, start from the matching row.

Each point of rebook rate adds 8.0 − 4.33 = 3.67 visits per 100 pets per year.

**Caveat on causation.** Clients who agree to rebook were already your more committed clients. Not all of the 3.67-visit gap is caused by asking. If you want a prudent figure, cut every gain below by one third.

### Linking retention to active pets

Steady-state simplification: if you start the year with N pets and annual retention rises by p points, you end with N × p more pets than you otherwise would, assuming new-client intake is unchanged. The model credits those pets with a full year of visits; in the first year the real figure is about half, and the full amount arrives in year two.

## Case 1: Independent salon, two groomers

**Baseline inputs**

| Input | Value | Basis |
|---|---|---|
| Active pets | 400 | Assumption |
| Average ticket | $85 | Bark's 2025 national average, [as reported by MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming) |
| Checkout rebook rate | 18% | Assumption, consistent with about 5 visits a year |
| Visits per pet | 5.0 | From the formula |
| Annual retention | 70% | Assumption; within the 60 to 80% range cited by [Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-customer-retention) (no method given; a sister page says 60 to 70%) |
| Capacity | 2 groomers × 6 dogs × 5 days × 50 weeks = 3,000 visits | Assumption |

Baseline revenue: 400 × 5.0 × $85 = **$170,000** (2,000 visits, 67% of capacity).

**Scenarios**

| | Conservative | Base | Strong |
|---|---|---|---|
| Rebook rate | 18% → 32% | 18% → 45% | 18% → 60% |
| Visits per pet | 5.5 | 6.0 | 6.5 |
| Annual retention | 70% → 72.5% | 70% → 75% | 70% → 78% |
| Extra pets kept (400 × points) | 10 | 20 | 32 |
| Active pets | 410 | 420 | 432 |
| Visits | 410 × 5.5 = 2,255 | 420 × 6.0 = 2,520 | 432 × 6.5 = 2,808 |
| Revenue | $191,675 | $214,200 | $238,680 |
| **Gain over $170,000** | **+$21,675 (+12.8%)** | **+$44,200 (+26.0%)** | **+$68,680 (+40.4%)** |
| Capacity used | 75% | 84% | 94% |

**Where the base gain comes from**

- Frequency only (400 pets × 1.0 extra visit × $85): $34,000
- Retention only (20 pets × 5.0 visits × $85): $8,500
- Both together (20 pets × 1.0 extra visit × $85): $1,700
- Total: $44,200

Frequency is about four times the size of retention in year one. Retention's payoff grows in later years because each kept client keeps paying; see lifetime value below.

**Costs**

| Item | Conservative | Base | Strong |
|---|---|---|---|
| Perk for pre-booked visits at $2 product cost (rebook rate × visits × $2) | 722 × $2 = $1,443 | 1,134 × $2 = $2,268 | 1,685 × $2 = $3,370 |
| Team rebook bonus | $1,500 | $1,500 | $1,500 |
| Software | $0 extra if your platform already does recurring bookings | | |
| **Net gain before labor** | **$18,732** | **$40,432** | **$63,810** |

**Labor.** If groomers are paid 50% commission (a common arrangement; pay structures are covered in [../../02-pet-grooming/_taxonomy.md](../../02-pet-grooming/_taxonomy.md)), the owner keeps roughly half of the added revenue before other variable costs: about $9,000, $20,000 and $32,000. An owner-operator with unused hours keeps nearly all of it.

**Value of one point.** One point of rebook rate = 400 × 0.0367 × $85 = **$1,247 a year**. One point of retention = 4 pets × 6 visits × $85 = **$2,040 a year** at base frequency.

## Case 2: Mobile groomer, one van

Mobile is capacity-limited, so the gain is capped by open slots and then comes from route quality.

**Baseline inputs**

| Input | Value | Basis |
|---|---|---|
| Active pets | 180 | Assumption |
| Average ticket | $120 | Unsourced estimate. For reference, a 2019 trade article cited an average US mobile rate of $76.25 per grooming hour ([Groomer to Groomer, 2019](https://www.groomertogroomer.com/7-keys-to-mobile-grooming-success/)) |
| Visits per pet | 6.0 | Assumption (mobile clients skew recurring) |
| Capacity | 5 dogs × 5 days × 48 weeks = 1,200 visits | Assumption |

Baseline: 180 × 6.0 = 1,080 visits × $120 = **$129,600** (90% of capacity; 120 open slots a year).

| | Conservative | Base | Strong |
|---|---|---|---|
| What changes | Standing slots fill 50 of the 120 open slots | All 120 open slots filled by existing clients on tighter intervals | Full book, plus one extra dog a week from tighter zone-day routes |
| Added visits | 50 | 120 | 120 + 48 = 168 |
| Added revenue | 50 × $120 = $6,000 | 120 × $120 = $14,400 | 168 × $120 = $20,160 |
| Marketing avoided | n/a | n/a | 18 fewer replacement clients × $60 acquisition cost (unsourced estimate) = $1,080 |
| **Gain** | **+$6,000 (+4.6%)** | **+$14,400 (+11.1%)** | **+$21,240 (+16.4%)** |

The strong case assumes churn falls from 30% to 20% (54 down to 36 replacements a year) and that route density from standing zone days frees about one grooming slot a week. Once the van is full, further gains come from price, not volume: a $10 increase across 1,200 visits is $12,000, and a full pre-booked calendar with a waitlist is what makes that increase safe. See [../price-increases-and-communication/_overview.md](../price-increases-and-communication/_overview.md) and [../mobile-route-density-marketing/_overview.md](../mobile-route-density-marketing/_overview.md).

A solo mobile owner-operator keeps most of the added revenue; fuel and supplies per extra dog are small relative to a $120 ticket (unsourced estimate: $8 to $12).

## Case 3: Home-based solo groomer

| Input | Value | Basis |
|---|---|---|
| Active pets | 120 | Assumption |
| Average ticket | $75 | Assumption |
| Visits per pet | 5.5 | Assumption |
| Capacity | 4 dogs × 4 days × 48 weeks = 768 visits | Assumption |

Baseline: 120 × 5.5 = 660 visits × $75 = **$49,500** (86% of capacity; 108 open slots).

| | Conservative | Base | Strong |
|---|---|---|---|
| Added visits from standing book and tighter intervals | 40 | 80 | 108 (full) |
| **Gain** | **+$3,000 (+6.1%)** | **+$6,000 (+12.1%)** | **+$8,100 (+16.4%)** |

With no staff and no rent, almost all of this is yours before supplies, card fees and tax. As with mobile, the larger prize after filling the book is price: $8 more on 768 visits is $6,144.

## Case 4: Four-location group

Four salons, each matching Case 1 (400 pets, $170,000 grooming revenue): baseline **$680,000**.

| | Conservative | Base | Strong |
|---|---|---|---|
| Gain per location | $21,675 | $44,200 | $68,680 |
| **Gain, four locations** | **+$86,700** | **+$176,800** | **+$274,720** |

For a group, the realistic first target is closing the gap between locations. If the best site rebooks at 55% and the worst at 25%, bringing the worst up to the average is worth 15 points × $1,247 = about $18,700 a year at that site alone. Adding memberships changes the math further: see [../memberships-and-subscriptions/_overview.md](../memberships-and-subscriptions/_overview.md).

## Lifetime value effect

Year-one gains understate retention. Using the lifetime formula in [fundamentals.md](fundamentals.md) with the base case's 6 visits at $85 ($510 a year):

**Do not set an ad budget from this table.** It is revenue, not profit, and covers only clients who become regulars. The [shared reference](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) allows for first-timers who never return: about $402 of contribution over five years per new salon client.

| Annual retention | Expected years | Lifetime revenue per regular |
|---|---|---|
| 70% | 3.3 | $1,700 |
| 75% | 4.0 | $2,040 |
| 78% | 4.5 | $2,318 |

A salon that gains 150 new regulars a year creates 150 × ($2,040 − $1,700) = $51,000 more lifetime revenue from each year's intake at 75% than at 70%.

## Sensitivity: what if the assumptions are wrong?

| Change | Effect on salon base gain of $44,200 |
|---|---|
| Unbooked clients return every 10 weeks, not 12 (5.2 visits) | Gap falls to 2.8 visits; frequency gain drops by about a quarter |
| Apply the one-third causation haircut | About $29,500 |
| Ticket is $70 | $36,400 |
| Ticket is $100 | $52,000 |
| Only half the retention gain shows in year one | $39,100 |
| Rebook rate rises only 10 points | About $12,500 from frequency |

These are revenue. After 50% commission a salon keeps about half, so the weakest case is worth about $6,000 a year, with no ad spend.

## Fill in your own

Enter percentages as decimals (45% = 0.45). Lines H and I together cannot exceed F × B: you cannot sell slots you do not have.

| Line | Your number |
|---|---|
| A. Active pets | |
| B. Average ticket | |
| C. Current checkout rebook rate | |
| D. Target rebook rate | |
| E. Added visits per pet = (D − C) × 3.67 | |
| F. Open slots per year (capacity − current visits) | |
| G. Added visits = lesser of A × E and F | |
| H. Added revenue = G × B | |
| I. Retention points gained × A × current visits per pet × B | |
| J. Total added revenue = H + I | |
| K. What you keep = J − groomer pay, supplies and card fees on the added visits, and any perk or team bonus | |

## How a groomer makes money with this

- Fill in lines A to K today. Line K is your annual prize; divide by 52 to see what each week of delay costs.
- If line F is the binding limit (mobile and home-based usually), your plan is: fill the open slots with standing clients, then raise prices. If your prices have not moved in two years, do not wait for a full book ([rule](../price-increases-and-communication/how-much-and-when.md)).
- If line F is large (most salons under 80% capacity), your plan is the checkout routine and standing slots; every point of rebook rate is worth the figure on line E × A × B ÷ points.
- Put the per-point dollar value on the staff scorecard ([metrics.md](metrics.md)).
- Re-run the model each quarter with actual numbers and adjust the 8.0 and 4.33 assumptions to what your own data shows.
