---
title: Revenue Impact of Paid Ads — Worked Dollar Model
domain: pet-marketing
type: paid-ads-for-groomers
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, cost-benchmarks.md, budget-by-stage.md, tracking-and-attribution.md, fundamentals.md, ../rebooking-and-retention/_overview.md, ../marketing-metrics-and-benchmarks/_overview.md, ../price-increases-and-communication/_overview.md, ../add-ons-and-upsells/_overview.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact of Paid Ads — Worked Dollar Model

This file models what one month of ad spend returns over the following 12 months for three business types, in conservative, base and strong cases. Every input is stated. Sourced inputs are linked; the rest are assumptions to replace with your own numbers.

## How the model works

For one month of spend:

1. **Leads** = ad spend ÷ cost per lead.
2. **New clients** = leads × booking rate (share of leads who book and show).
3. **Cost per new client (CAC)** = cost per lead ÷ booking rate.
4. **12-month revenue per new client** = ticket + (regular rate × (visits per year − 1) × ticket). Everyone pays for the first visit; only those who become regulars pay for the rest.
5. **12-month contribution** = revenue × contribution margin (what is left after the costs that rise with each extra groom: groomer commission or wages, supplies, card fees, fuel).
6. **Net return** = contribution − ad spend.

The model assumes open capacity. If the book is full, added leads return nothing; see [budget-by-stage.md](budget-by-stage.md).

## Inputs

| Input | Conservative | Base | Strong | Basis |
|---|---|---|---|---|
| Cost per lead, Search-led (salon, home) | $45 | $31.50 | $22 | Base is the 2026 Animals & Pets search benchmark ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)); conservative and strong sit inside an agency's $25-to-$60 and $15-to-$25 ranges ([Valley Marketing Group](https://thevalleymarketinggroup.com/blog/dog-grooming-google-ads-cost-per-lead-2026/)) |
| Cost per lead, LSA-led (mobile) | $35 | $21.72 | $15 | Base is the 5-account mobile grooming sample ([99 Calls, 2026](https://99calls.com/blog/mobile-service-businesses-getting-more-leads)); others bracket the $10-to-$30 range in the [MoeGo write-up](https://www.moego.pet/blog/good-boi-marketing) |
| Booking rate | 50% | 60% | 70% | Unsourced estimate |
| Share of new clients who become regulars | 40% salon; 50% mobile and home | 50%; 60% | 60%; 70% | Unsourced estimate; solo and mobile operators assumed to retain better |
| Visits per year for a regular | 6 | 7 | 8 | Unsourced planning assumption |
| Salon ticket | $78 | $78 | $78 | Assumption near Bark's 2025 estimate of $77 for a medium dog ([reported by MoeGo, 2026](https://www.moego.pet/blog/how-much-is-dog-grooming)) |
| Mobile ticket | $115 | $115 | $115 | Assumption inside MoeGo's $89-to-$130+ mobile starting range (same source) |
| Home-based ticket | $70 | $70 | $70 | Assumption |
| Contribution margin, salon with commissioned groomers | 45% | 45% | 45% | Unsourced estimate: 45% commission with payroll cost, supplies and card fees, rounded up. At 50% commission use about 40% |
| Contribution margin, solo mobile owner-operator | 80% | 80% | 80% | Unsourced estimate: fuel, supplies, card fees; owner's time treated as already available |
| Contribution margin, home-based solo | 85% | 85% | 85% | Unsourced estimate |

**Compared with the domain's reference model.** [ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) gives first-year contribution of $143 (salon), $521 (mobile) and $287 (home-based) per new client; the base cases here give $140, $423 and $274. The gaps come from lower tickets here ($78, $115, $70) and, for mobile, an 80% margin and 60% regular rate against 85% and 65%. This file is therefore the more cautious of the two, especially for vans.

Staffing and cost structures are covered in the [pet grooming domain](../../02-pet-grooming/_taxonomy.md).

## Business type 1: independent salon, $600 a month on Search and LSA

| Line | Conservative | Base | Strong |
|---|---|---|---|
| Ad spend | $600 | $600 | $600 |
| Cost per lead | $45 | $31.50 | $22 |
| Leads | 13.3 | 19.0 | 27.3 |
| Booking rate | 50% | 60% | 70% |
| New clients | 6.7 | 11.4 | 19.1 |
| Cost per new client | $90.00 | $52.50 | $31.43 |
| 12-month revenue per new client | $78 + 0.40 × 5 × $78 = $234 | $78 + 0.50 × 6 × $78 = $312 | $78 + 0.60 × 7 × $78 = $405.60 |
| 12-month revenue from the month's clients | $1,560 | $3,566 | $7,743 |
| Contribution at 45% | $702 | $1,605 | $3,484 |
| Net after ad spend | +$102 | +$1,005 | +$2,884 |
| Revenue per ad dollar | $2.60 | $5.94 | $12.91 |
| Break-even CAC (contribution per new client) | $105 | $140 | $183 |

Reading it:

- In the conservative case the salon keeps only $102 after ad spend. That case is a business with slow phone response and weak rebooking, which is the argument for fixing those first.
- Base-case first visits do not repay the ad: first-visit contribution is $78 × 45% = $35.10 against a $52.50 cost per client. Payback arrives around the second visit, about week 6 to 8: $35.10 + (0.50 × $35.10) = $52.65. That is 15 cents of room: at 50% commission (about 40%), payback moves to the third visit.
- Run for the 6 months it takes to fill a new groomer's column, the base case costs $3,600 and returns about $21,400 of revenue and $9,630 of contribution over each cohort's first 12 months, a net of roughly $6,030, before any revenue in year two.

## Business type 2: solo mobile groomer, $400 a month, LSA-led

| Line | Conservative | Base | Strong |
|---|---|---|---|
| Ad spend | $400 | $400 | $400 |
| Cost per lead | $35 | $21.72 | $15 |
| Leads | 11.4 | 18.4 | 26.7 |
| Booking rate | 50% | 60% | 70% |
| New clients | 5.7 | 11.0 | 18.7 |
| Cost per new client | $70.00 | $36.20 | $21.43 |
| 12-month revenue per new client | $115 + 0.50 × 5 × $115 = $402.50 | $115 + 0.60 × 6 × $115 = $529 | $115 + 0.70 × 7 × $115 = $678.50 |
| 12-month revenue from the month's clients | $2,300 | $5,845 | $12,665 |
| Contribution at 80% | $1,840 | $4,676 | $10,132 |
| Net after ad spend | +$1,440 | +$4,276 | +$9,732 |
| Revenue per ad dollar | $5.75 | $14.61 | $31.66 |
| Break-even CAC | $322 | $423 | $543 |

**Canada:** do not use this LSA-led case, because the category is not offered there ([details](google-local-services-ads.md)). Set your ceiling from the [mobile example in Canadian dollars](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md#ontario-mobile-van-in-canadian-dollars).

Reading it:

- The first visit pays back the ad in every case: $115 × 80% = $92 of contribution against a cost per client of $21 to $70.
- The returns look large because an owner-operator's empty slot has almost no added cost. They are only real while the van has open slots. A solo van doing 5 to 6 dogs a day (unsourced estimate) is full at roughly 150 to 200 regulars; at 11 new clients a month and a 60% regular rate, ads add about 80 regulars in a year, about half a van. If referrals bring the rest, expect to run ads for 9 to 15 months from launch and then stop.
- The strong case would overfill a single van within months. Its practical use is to show what a second van's launch could look like.
- Off-route leads are the hidden cost. A client 25 minutes out of zone costs a slot's worth of drive time; restrict ZIPs ([mobile route density](../mobile-route-density-marketing/_overview.md)).

## Business type 3: home-based solo groomer, $150 a month on Search

| Line | Conservative | Base | Strong |
|---|---|---|---|
| Ad spend | $150 | $150 | $150 |
| Cost per lead | $45 | $31.50 | $22 |
| Leads | 3.3 | 4.8 | 6.8 |
| New clients | 1.7 | 2.9 | 4.8 |
| Cost per new client | $90.00 | $52.50 | $31.43 |
| 12-month revenue per new client | $70 + 0.50 × 5 × $70 = $245 | $70 + 0.60 × 6 × $70 = $322 | $70 + 0.70 × 7 × $70 = $413 |
| 12-month revenue from the month's clients | $408 | $920 | $1,971 |
| Contribution at 85% | $347 | $782 | $1,675 |
| Net after ad spend | +$197 | +$632 | +$1,525 |

A home-based groomer doing 3 to 5 dogs a day (unsourced estimate) needs only around 100 regulars. Six months at $150 a month in the base case adds about 17 new clients and 10 regulars. Ads are a short bridge here; referrals and [neighborhood channels](../nextdoor-and-neighborhood-groups/_overview.md) carry the rest.

## Multi-location operators

Apply the salon table per location, to locations with open capacity only. Two adjustments: add any agency or staff management cost to ad spend before computing cost per client, and expect a lower regular rate where clients see rotating groomers (unsourced). A 5-location group with two under-filled shops spending $1,000 a month each in the base case: 2 × ($1,000 ÷ $52.50) = 38 new clients a month, 38 × $312 = $11,886 of 12-month revenue per month of spend, $5,349 contribution, $3,349 net of the $2,000.

## Sensitivity: what moves the result most

Salon base case, changing one input at a time:

| Change | 12-month net on $600 | Difference vs base (+$1,005) |
|---|---|---|
| Base | +$1,005 | n/a |
| Booking rate 60% → 70% | +$1,272 | +$267 |
| Booking rate 60% → 45% | +$603 | −$402 |
| Regular rate 50% → 65% | +$1,366 | +$361 |
| Regular rate 50% → 35% | +$644 | −$361 |
| Ticket $78 → $86 (10% price increase) | +$1,169 | +$164 |
| Cost per lead $31.50 → $25 | +$1,422 | +$417 |
| Cost per lead $31.50 → $40 | +$664 | −$341 |

Arithmetic for the first row: 19.05 leads × 70% = 13.33 clients × $312 × 45% = $1,872 − $600 = $1,272. The others follow the same steps.

Three of the four largest levers (booking rate, regular rate, ticket) are inside the shop, not inside the ad account. Improving booking rate to 70% and regular rate to 65% together takes the base case from +$1,005 to about +$1,693 on the same $600.

## Maximum you should pay for a new client

Break-even CAC is the 12-month contribution per new client. A safer working ceiling is half of it, which leaves margin for error and for overhead.

| Business | Break-even CAC (base) | Working ceiling (50%) | Benchmark CAC (base) |
|---|---|---|---|
| Salon, commissioned groomers | $140 | $70 | $52.50 |
| Solo mobile | $423 | $210 | $36.20 |
| Home-based solo | $274 | $137 | $52.50 |

If your measured cost per new client is under the working ceiling and you have open slots, keep spending. If it is between the ceiling and break-even, fix booking and rebooking. Above break-even, stop.

## What the model leaves out

- Year-two revenue from clients who stay (upside).
- Referrals from ad-acquired clients (upside; see [referral programs](../referral-programs/_overview.md)).
- Add-on and retail revenue (upside; see [add-ons and upsells](../add-ons-and-upsells/_overview.md)).
- Owner time to manage ads, 1 to 2 hours a month (cost).
- No-shows on first appointments (cost; folded into booking rate if you count only clients who showed).
- Fixed overhead. Contribution is not profit, though filling otherwise empty slots adds little overhead.
- Canadian figures. Inputs are US dollars from US data; redo the table in local currency with your own ticket.

## How a groomer makes money with this

- Rebuild the table for your business with five numbers from your own records: ticket, visits per year, share of new clients who become regulars, contribution margin, booking rate. It takes 20 minutes in a spreadsheet.
- Set your working CAC ceiling (half of break-even) and write it on the scorecard in [tracking-and-attribution.md](tracking-and-attribution.md).
- Salons: expect payback at the second visit (the third at 50% commission), so rebook every ad-sourced client at checkout. One extra rebook in ten new clients is worth more than a 10% cheaper click.
- Solo mobile and home-based groomers: the return per ad dollar is high while slots are empty, so advertise hard early, then stop when full and raise prices ([price increases](../price-increases-and-communication/_overview.md)).
- Recheck the model each quarter. When cost per new client drifts above the ceiling, the usual causes are a filling book, missed calls or a new competitor bidding; the monthly audit in [mistakes.md](mistakes.md) finds which.
