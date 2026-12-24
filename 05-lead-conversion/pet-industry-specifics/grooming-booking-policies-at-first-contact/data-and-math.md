---
title: No-show and deposit data, and the deposit break-even math
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-booking-policies-at-first-contact
angle: data-and-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [deposit-for-new-clients.md, fundamentals.md, ../groomer-dollar-math/value-of-a-lead.md, ../grooming-funnel-benchmarks/benchmark-table.md, ../../../02-pet-grooming/_taxonomy.md]
builds_on: [../../general/booked-to-show-conversion/no-show-data.md, ../../general/online-booking-flow/deposits-and-card-on-file.md, ../../general/booked-to-show-conversion/deposits-and-policies-for-new-clients.md]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show and deposit data, and the deposit break-even math

Cross-industry no-show evidence is in the Layer 1 file [no-show data](../../general/booked-to-show-conversion/no-show-data.md). This file collects what exists for grooming, says how far to trust it, and then gives a calculation any groomer can run with their own numbers: how many bookings can a deposit cost before it stops paying for itself?

## What data exists

There is no independent, published study of grooming no-show rates that I could find. Everything below comes from software vendors, who sell reminder and deposit features, and none publishes a sample size or method. Use the figures as a plausible range, not a benchmark.

| Claim | Figure | Source and caveat |
|---|---|---|
| No-show rate, grooming businesses without reminder and policy systems | 8–15% | [MoeGo blog](https://www.moego.pet/blog/reduce-no-shows-pet-grooming); no dataset cited |
| No-show rate with automated reminders and policies | below 5% | Same MoeGo post |
| "Industry-common" grooming no-show rate | 15–20% | [Franpos](https://franpos.com/reduce-grooming-no-shows-deposits-reminders-policies); unattributed, and higher than MoeGo's range |
| No-show rate with deposit, reminders and written policy together | below 5% | Same Franpos post |
| Typical deposit size | 20–25% of the service | [DaySmart Pet](https://www.daysmart.com/pet/blog/the-benefits-of-using-deposits-at-your-pet-care-business/); no data on effect |
| Deposit and fee norms | $15–$25 flat or 25–50%; no-show fee $25–$35; 24- or 48-hour cutoff | Franpos, as above |
| Hair and beauty salons: cancellations plus no-shows | about 1 in 10 appointments | [Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/), from its own customer data; sample not stated |
| Hair and beauty salons taking 100% deposits | 29% fewer cancelled or no-show appointments than salons taking none | Same Kitomba post; a comparison between salons, not a controlled test |
| New versus established clients | 30.5% versus 18.3% no-show; adjusted odds 1.78 times higher for new | [Sleep clinic study, 2,532 visits, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7970619/); healthcare, so use only the direction |

Two gaps matter:

- **No reliable figure for how many leads a deposit deters.** Vendor blog posts give contradictory claims (some say a few percent, some say no real effect) with no data behind either; Kitomba says only that deposits may deter some clients. You have to measure this yourself.
- **No grooming-specific new-client no-show rate.** A reasonable working assumption is that new clients miss at 1.5 to 2 times your overall rate (unsourced estimate, based on the direction in the clinic study).

## The break-even formula

Let:

- `n0` = new-client no-show rate with no deposit
- `n1` = new-client no-show rate with a deposit
- `L` = share of would-be bookers who walk away because of the deposit

Kept first visits per 100 would-be bookers are `100 × (1 − n0)` without a deposit and `100 × (1 − L) × (1 − n1)` with one. They are equal when:

**L\* = 1 − (1 − n0) / (1 − n1)**

If the deposit deters fewer than L\* of bookers, you end up with more kept first visits than before, and fewer wasted slots as well.

| No-show rate without deposit (n0) | With deposit (n1) | Break-even loss of bookers (L\*) |
|---|---|---|
| 8% | 3% | 5.2% |
| 10% | 3% | 7.2% |
| 15% | 4% | 11.5% |
| 20% | 5% | 15.8% |
| 25% | 5% | 21.1% |
| 30% | 5% | 26.3% |

Reading the table: if one in five of your new clients no-shows today, a deposit can turn away almost one in six would-be bookers and you still keep as many first visits. If your new-client no-show rate is already 8%, a deposit has to lose almost nobody to be worth it on this measure.

## The formula understates the deposit's value in three ways

1. **Wasted slots.** A lost booker costs nothing if someone else takes the slot. A no-show always costs the slot. If your book is full, compare slots, not clients.
2. **Forfeited deposits** partly pay for the no-shows that still happen. (Not under our [house rule](house-rules-at-a-glance.md) for a first miss, which moves the deposit once. If you follow it, leave forfeits out of the examples below.)
3. **Who is deterred.** People who refuse a small credited deposit are, on average, less committed. Losing them costs less than losing an average lead (plausible, but I found no data).

And overstates it in one way: when your book has empty slots anyway, a deterred lead is pure loss of first-visit revenue and of everything that client would have spent later.

The examples below count sales, not profit. About 42% of a groom's price is left after groomer pay and supplies ([standard assumptions](../../general/funnel-metrics-and-benchmarks/standard-assumptions.md)), so judge the deposit on that share.

## Worked example 1: salon with open capacity

Assumptions (unsourced estimates unless stated): 40 would-be new-client bookings a month; first ticket $85; new-client no-show 18% without deposit, 5% with; $25 flat deposit; deposit deters 8%; each kept new client is worth $365.50 of year-one revenue, first visit included ([canonical salon model](../groomer-dollar-math/model-salon.md)). The 18% no-show rate is higher than the canonical 12%, to show a salon where new clients miss often.

| | No deposit | $25 deposit |
|---|---|---|
| Bookings made | 40 | 40 × 0.92 = 36.8 |
| No-shows | 40 × 0.18 = 7.2 | 36.8 × 0.05 = 1.84 |
| Kept first visits | 32.8 | 34.96 |
| First-visit revenue | 32.8 × $85 = $2,788 | 34.96 × $85 = $2,972 |
| Forfeited deposits | $0 | 1.84 × $25 = $46 |
| **Month's first-visit income** | **$2,788** | **$3,018** |
| New regulars (55%) | 18.0 | 19.2 |
| Year-one revenue of that cohort | 32.8 × $365.50 = $11,988 | 34.96 × $365.50 = $12,778 |
| Wasted 2-hour slots | 7.2 | 1.84 |

The deposit wins by about $230 a month in first-visit income and about $790 in year-one revenue per monthly cohort (which includes the first visits), and frees 5 slots a month. The break-even deterrence here is 1 − 0.82/0.95 = 13.7%. If the deposit actually deterred 20% of bookers, kept visits would fall to 30.4 and it would lose.

## Worked example 2: booked-out salon

Same salon, but the book is full and every slot a new client does not take goes to a waitlisted or existing client at $85.

- Without deposit: 7.2 no-show slots a month are lost outright, because a morning no-show cannot be refilled: 7.2 × $85 = $612 lost.
- With deposit: 1.84 no-show slots lost = $156, offset by $46 of forfeits. Net $110.
- The 3.2 bookers deterred by the deposit cost nothing, because their slots were taken by others.

Gain: about $500 a month in sales, around $6,000 a year, with no downside from lost leads. At a 42% margin, and with first misses moved rather than kept, about $190 a month is left. This is why a deposit is close to automatic for a full book.

## Worked example 3: mobile

Assumptions (unsourced estimates): ticket $125; 20 new-client bookings a month; no-show 12% without, 3% with a $50 deposit; a no-show costs the ticket plus about $15 of drive time and fuel; deposit deters 6%.

- Without: 2.4 no-shows × ($125 + $15) = $336 lost a month.
- With: 18.8 bookings; 0.56 no-shows × $140 = $79 lost, less $28 forfeits = $51. Lost bookers: 1.2 × $125 = $150 of first-visit revenue if the route had space, $0 if the route was full.
- Net gain: $135 a month with route space, $285 a month with a full route.

## Run it on your own numbers

1. **Baseline (30–60 days).** Count new-client bookings and new-client no-shows. Compute `n0`.
2. **Compute L\*** with a target `n1` of 3–5%.
3. **Switch on the deposit** (or card on file) for new clients only.
4. **Measure for 60 days:** inquiries, bookings, kept visits. Bookings per inquiry before and after gives a rough `L`. With 30–40 new clients a month the estimate will be noisy; look for a large change, not a small one. Small-sample cautions are in [small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md).
5. **Decide.** `L` clearly below `L*`: keep. Near or above, and book not full: step down to card on file.

## Card on file as the middle option

Card on file with a disclosed fee asks for less up front than a deposit and, if the fee is actually charged, recovers part of each no-show. No grooming data compares the two models. A reasonable assumption is that it deters fewer bookers and prevents fewer no-shows than a paid deposit (unsourced estimate). If your `n0` is 8–12%, start there.

## How a groomer makes money with this

- Find `n0` from your own last 50 new-client bookings. Without it, every vendor benchmark is a guess about someone else's salon.
- Look up your break-even in the table. If your book is full, skip the table and turn the deposit on, with terms the client accepts in writing before paying (not in Quebec, where you may not keep it).
- Run the 60-day before-and-after count.
- Put the result into your annual numbers: each prevented new-client no-show is worth one ticket today plus about half a regular client.
- Revisit when your book fills or empties; the right answer changes with capacity.
