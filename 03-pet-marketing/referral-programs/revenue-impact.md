---
title: Referral Program Revenue Impact — Worked Dollar Model
domain: pet-marketing
type: referral-programs
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [benchmarks.md, offer-structures.md, by-business-type.md, tracking-and-tools.md, ../marketing-budget-and-channel-mix/_overview.md, ../paid-ads-for-groomers/_overview.md, ../rebooking-and-retention/_overview.md, ../mobile-route-density-marketing/_overview.md, ../../02-pet-grooming/_taxonomy.md, ../../01-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Referral Program Revenue Impact: Worked Dollar Model

This is a model, not a forecast. Every input is stated so you can replace it with your own number. Inputs marked (unsourced estimate) are the author's planning assumptions; no published grooming-specific referral data was found (see [benchmarks.md](benchmarks.md)).

## The four formulas

1. **First-year revenue per referred client** = first ticket + (share who become regulars × further visits in year one × ticket)
2. **Incremental clients** = tracked referrals × incremental share. The incremental share is the fraction who would *not* have come without the program. Some referred friends would have come anyway through ordinary word of mouth; you still pay their reward.
3. **Net gain** = incremental clients × first-year revenue × contribution margin − rewards paid on *all* tracked referrals − fixed costs
4. **Break-even total reward** = incremental share × first-year revenue per client × contribution margin

Contribution margin here means the share of each grooming dollar left after costs that rise with each extra groom (groomer commission, shampoo, card fees, fuel). Cost structures are covered in [../../02-pet-grooming/_taxonomy.md](../../02-pet-grooming/_taxonomy.md).

## Model A: independent salon

**Fixed assumptions**

| Input | Value | Basis |
|---|---|---|
| Active clients | 400 | Example salon with 2 to 3 groomers (unsourced estimate) |
| Offer | $20 friend / $20 referrer = $40 per tracked referral | [offer-structures.md](offer-structures.md) |
| Contribution margin | 45% | The [shared salon figure](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md), which assumes 45% commission. At 50% commission it is about 39.9% after payroll tax; see below |
| Print | $27 per 500 cards | Planning figure for basic cards from an online printer (unsourced estimate); use your own quote |

**Case assumptions**

| Input | Conservative | Base | Strong | Basis |
|---|---|---|---|---|
| Ticket | $85 | $85 | $95 | $85 is Bark's all-size average ([Bark, 2025, method not stated, via MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)); $95 is the US median advertised large-dog price ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)) |
| Share of referred clients who become regulars | 50% | 60% | 70% | Set 5 points above the 45% / 55% / 65% for all new clients in the [shared LTV file](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) (unsourced estimate), because referred clients retained better in [academic research](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Schmitt-Skiera-vandenBulte-2011-Referral-Programs-Customer-Value.pdf) |
| Further visits in year one, for regulars | 4 | 5 | 6 | Unsourced estimate (8- to 10-week cycle, partial year) |
| Tracked referrals per 100 active clients per year | 5 | 12 | 25 | Unsourced estimate; see targets in [benchmarks.md](benchmarks.md) |
| Incremental share | 40% | 50% | 60% | Unsourced estimate |

**Arithmetic**

| Line | Conservative | Base | Strong |
|---|---|---|---|
| First-year revenue per referred client | $85 + 0.5 × 4 × $85 = **$255** | $85 + 0.6 × 5 × $85 = **$340** | $95 + 0.7 × 6 × $95 = **$494** |
| Tracked referrals (400 clients) | 20 | 48 | 100 |
| Incremental clients | 20 × 0.4 = 8 | 48 × 0.5 = 24 | 100 × 0.6 = 60 |
| Incremental first-year revenue | 8 × $255 = **$2,040** | 24 × $340 = **$8,160** | 60 × $494 = **$29,640** |
| Contribution at 45% | $918 | $3,672 | $13,338 |
| Rewards paid ($40 × tracked) | $800 | $1,920 | $4,000 |
| Cards | $27 | $27 | $54 |
| **Net gain, year one** | $918 − $827 = **$91** | $3,672 − $1,947 = **$1,725** | $13,338 − $4,054 = **$9,284** |
| Contribution per $1 of program cost | $1.11 | $1.89 | $3.29 |

**Reading it**

- In the conservative case the program keeps only $91 in year one. That is the honest floor: few referrals, most of which would have come anyway.
- The year-one view understates the value because clients keep coming. Base case over three years, assuming 75% of regulars are retained each year (unsourced estimate) and 6 visits a year: year two adds 0.6 × 0.75 × 6 × $85 = $229.50 per referred client, year three adds 0.6 × 0.75 × 0.75 × 6 × $85 = $172.13. Three-year revenue per referred client = $340 + $229.50 + $172.13 = **$741.63**. For the 24 incremental clients: $17,799 revenue, $8,010 contribution, less the same $1,947 cost = **$6,063** from one year's cohort.
- **If you pay 50% commission.** At a 39.9% margin ($33.89 of $85) year-one net is **−$14** conservative, **$1,306** base and **$7,764** strong. One friend's first visit leaves $33.89 against $40 of rewards, so you are $6.11 behind until they return. At 45% commission the gap is $1.75.
- **Owner-groomer with open slots.** If the owner does the grooming and the slot would otherwise sit empty, almost all of the ticket is contribution. At 90% margin the base year-one net is $8,160 × 0.9 − $1,947 = **$5,397**.
- **Capacity check.** The strong case adds 100 new clients averaging 5.2 visits each in year one (1 + 0.7 × 6), about 520 grooms or 10 a week. If you do not have that capacity, the strong case is not available to you without hiring.

**Sensitivity to the incremental share (base case, everything else fixed)**

| Incremental share | Incremental clients | Year-one net | Three-year net |
|---|---|---|---|
| 25% | 12 | 12 × $340 × 0.45 − $1,947 = **−$111** | 12 × $741.63 × 0.45 − $1,947 = **$2,058** |
| 50% | 24 | **$1,725** | **$6,063** |
| 75% | 36 | 36 × $340 × 0.45 − $1,947 = **$3,561** | 36 × $741.63 × 0.45 − $1,947 = **$10,067** |

The program pays even when only a quarter of referrals are truly new, as long as you count more than one year. It pays far better when the ask is doing real work, which is why the ask rate in [benchmarks.md](benchmarks.md) is the metric to watch.

**Agreement with the shared model.** The [LTV file](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) uses the same $85 ticket, 45% margin, six visits a year and 75% annual retention. The one difference is the 60% second-visit share here against 55% there. At 55%, first-year revenue per referred client is $85 + 0.55 × 5 × $85 = $318.75, contribution on 24 clients is $3,442.50 and the base net is **$1,496** instead of $1,725. The mobile model below uses a $130 ticket and 8 visits a year against $125 and 7 there; both are assumptions, so use your own.

## Model B: solo mobile groomer

**Fixed assumptions:** 150 active clients; offer $25 / $25 = $50 per tracked referral; contribution margin 85% (owner-operator; fuel, supplies and card fees about 15%; unsourced estimate); cards $27.

| Input | Conservative | Base | Strong | Basis |
|---|---|---|---|---|
| Ticket | $130 | $130 | $145 | Mobile priced above the [$95 to $160 national range (Thumbtack, Oct 2026)](https://thumbtack.com/p/dog-grooming-prices) midpoint; unsourced estimate |
| Share who become regulars | 50% | 65% | 75% | Unsourced estimate |
| Further visits in year one | 5 | 7 | 8 | Unsourced estimate (mobile clients on 4- to 6-week cycles) |
| Tracked referrals per 100 clients | 4 | 10 | 20 | Unsourced estimate |
| Incremental share | 40% | 50% | 60% | Unsourced estimate |

| Line | Conservative | Base | Strong |
|---|---|---|---|
| First-year revenue per referred client | $130 + 0.5 × 5 × $130 = **$455** | $130 + 0.65 × 7 × $130 = **$721.50** | $145 + 0.75 × 8 × $145 = **$1,015** |
| Tracked referrals (150 clients) | 6 | 15 | 30 |
| Incremental clients | 2.4 | 7.5 | 18 |
| Incremental first-year revenue | **$1,092** | **$5,411** | **$18,270** |
| Contribution at 85% | $928 | $4,600 | $15,530 |
| Rewards ($50 × tracked) + cards | $327 | $777 | $1,527 |
| **Net gain, year one** | **$601** | **$3,823** | **$14,003** |

**Route-density bonus (base case).** Suppose 5 of the 15 referred clients are neighbors of existing clients and each saves 20 minutes of driving per visit (unsourced estimate). At 5.55 visits each in year one (1 + 0.65 × 7), that is 5 × 5.55 × 20 = 555 minutes, about 9.25 hours. At 1.5 hours per stop that is room for about 6 extra grooms, worth 6 × $130 × 0.85 = **$663** after costs if you have the demand to fill them. That is why a neighbor bonus of an extra $10 per side ($20 per referral, $100 for five) is cheap. See [../mobile-route-density-marketing/_overview.md](../mobile-route-density-marketing/_overview.md).

## Model C: home-based solo groomer with a capped book

The book is full or nearly full, so the gain is not more clients but (a) keeping every slot filled as clients leave and (b) pricing power.

**Assumptions (all unsourced estimates):** 120 active clients; $75 ticket; a regular slot is worth 8 visits × $75 = $600 a year; about 15% of clients leave each year (moves, pet deaths), so 18 slots need refilling; reward is a free add-on for both dogs costing about $3 of product each = $6 per referral. Supplies and card fees take about 10% of revenue.

| Line | Conservative | Base | Strong |
|---|---|---|---|
| Slot-years that would have sat empty and are filled by the program | 1 | 3 | 6 |
| Revenue kept | $600 | $1,800 | $3,600 |
| Left after 10% costs | $540 | $1,620 | $3,240 |
| Tracked referrals rewarded | 6 | 10 | 15 |
| Reward cost ($6 each) | $36 | $60 | $90 |
| **Net gain** | **$504** | **$1,560** | **$3,150** |

**Pricing power, shown separately because the program enables it but does not cause it:** with a referral waitlist, a $5 increase across 120 clients × 8 visits = 960 visits is **$4,800** a year. See [../price-increases-and-communication/_overview.md](../price-increases-and-communication/_overview.md).

## Break-even reward: how much can you afford to give?

Break-even total reward (both sides) = incremental share × first-year revenue per client × contribution margin.

| Business | Calculation | Break-even total reward | Suggested total (about half) |
|---|---|---|---|
| Salon, base, year-one view | 0.5 × $340 × 0.45 | **$76.50** | $40 |
| Salon, base, three-year view | 0.5 × $741.63 × 0.45 | **$166.87** | still $40 to $50; keep the surplus |
| Owner-groomer salon with open slots | 0.5 × $340 × 0.90 | **$153** | $40 to $60 |
| Mobile, base | 0.5 × $721.50 × 0.85 | **$306.64** | $50 to $60 (incl. neighbor bonus) |

Spending about half of the year-one break-even leaves room for being wrong about the incremental share. There is no evidence that going above the $20 to $25 per side convention produces proportionally more referrals in grooming, so the surplus is better kept than spent.

## Compared with paid acquisition

The reward is only paid on success, so the cost per *tracked* new client is fixed at $40 (salon) or $50 (mobile). The cost per *incremental* client is reward ÷ incremental share: $40 ÷ 0.5 = **$80** in the salon base case. Compare that figure, not $40, with your cost per new client from ads or marketplaces ([../paid-ads-for-groomers/_overview.md](../paid-ads-for-groomers/_overview.md), [../lead-marketplaces-and-directories/_overview.md](../lead-marketplaces-and-directories/_overview.md)), and compare retention too. Budget allocation is covered in [../marketing-budget-and-channel-mix/_overview.md](../marketing-budget-and-channel-mix/_overview.md).

## What the model leaves out

- Your time: about 15 minutes a week of tracking, roughly 13 hours a year ([tracking-and-tools.md](tracking-and-tools.md)).
- Add-on and retail spend by referred clients (upside).
- Second-generation referrals from referred clients (upside).
- Credits that expire unused (reduces cost).
- Discount-seeking friends who never return (already inside the "become regulars" share).

## How a groomer makes money with this

1. **Plug in three of your own numbers:** average ticket, the share of new clients who come back, and visits per year for a regular. Recompute first-year revenue per referred client. For most groomers it lands between $250 and $1,000.
2. **Compute your break-even reward** and set the total reward at about half of it. If you are below the $20-per-side convention, use a free add-on instead of a token discount.
3. **Pick a target from the tracked-referrals row** (5, 12 or 25 per 100 clients for a salon) and work backwards to asks: at 400 clients, 48 referrals a year is 4 a month, which is realistic only if the program is mentioned at nearly every pickup.
4. **Check capacity before chasing the strong case.** Referrals you cannot book within two weeks cost goodwill.
5. **Re-run the model after six months with tracked data.** If referred clients' second-visit rate beats other channels, raise the friend's reward by $5 and cut the weakest paid channel by the same total.
