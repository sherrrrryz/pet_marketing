---
title: Offer math — discount cost, lifetime value and break-even retention
domain: lead-conversion
layer: general
type: first-time-offers-and-risk-reversal
angle: offer-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, offer-types.md, when-not-to-discount.md, guarantee-design.md, ../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md, ../../pet-industry-specifics/groomer-dollar-math/_overview.md, ../../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Offer math

The question is never "did people use the coupon?". It is "did the clients I would not otherwise have had, and who stayed, earn more than the discount cost me across everyone who used it?". This file gives the formula, a lookup table and three worked examples.

## The five numbers you need

| Symbol | Meaning | How to get it |
|---|---|---|
| B | New clients you would book **without** the offer in the period | Last comparable period's new-client count |
| N | New clients who take the offer | Count of coupon code or tag |
| ΔN | Incremental clients = all new clients in the period − B (the same as N − B only if every new client takes the offer) | Subtraction; this is an estimate, so be conservative |
| d | Discount per taker, in dollars | For added-value offers use your cost, not menu price |
| m | Contribution margin on a full-price first visit | Ticket minus the costs that only exist because of that visit |
| V | Contribution from a retained client **after** visit one, over your chosen horizon | Further visits × m |
| r | Share of incremental clients who become regulars | Measured 90–120 days later |

## The formula

Net gain from the offer = **ΔN × r × V − (N × d − ΔN × m)**

- `N × d` is the discount paid to every taker.
- `ΔN × m` is the full-price margin the incremental clients bring on visit one, which offsets part of the discount.
- `ΔN × r × V` is what the incremental clients who stay are worth afterwards.

**Break-even retention** (the share of incremental clients who must stay):

**r\* = (N × d − ΔN × m) ÷ (ΔN × V)**

If r\* is above the retention you actually achieve with new clients, the offer loses money.

## Assumptions used below

All are unsourced estimates for a commissioned grooming salon; replace them with your own.

- Average first ticket: $85.
- Costs caused by one more visit: groomer commission 50% ($42.50), supplies $4, card and booking fees about $2.80. **m = $85 − $49.30 = $35.70**, the 42% margin in [standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md). This pays commission on the full price. If you pay it on the discounted price, the groomer carries about half the discount, so agree that first.
- A regular makes 7 visits in the first year, so 6 more after visit one. **V = 6 × $35.70 = $214.20** (12-month horizon; a longer horizon raises V).
- B = 40 new clients a quarter from 100 inquiries.
- Benchmark for retention: the average salon in Boulevard's dataset kept 45% of first-time visitors for a second appointment, the top decile 70% ([Salon Today, 2023](https://www.salontoday.com/1088748/boulevard-report-reveals-top-performing-salons-retain-56-more-first-time-visitor)). That is hair and beauty, not grooming, and "second visit" is a looser test than "becomes a regular", so it flatters r.

## Example 1: 20% off the first visit ($17)

Suppose the offer lifts bookings from 40 to 46.

- N × d = 46 × $17 = $782
- ΔN × m = 6 × $35.70 = $214
- First-visit shortfall = $782 − $214 = **$568**
- r\* = $568 ÷ (6 × $214.20) = $568 ÷ $1,285 = **44%**

| If r is | Later contribution | Net |
|---|---|---|
| 30% | 6 × 0.30 × $214.20 = $386 | **−$182** |
| 45% | 6 × 0.45 × $214.20 = $578 | **+$11** |
| 60% | 6 × 0.60 × $214.20 = $771 | **+$203** |

A 15% lift in bookings from a 20% discount barely breaks even at average retention. And incremental clients are, by definition, the ones who needed a discount to come, so their retention is more likely to be below your average than above it (see the evidence in [when-not-to-discount.md](when-not-to-discount.md)).

## Example 2: 50% off ($42.50), deal-site style

Suppose bookings jump from 40 to 55.

- Each first visit now has a contribution of $35.70 − $42.50 = **−$6.80**. You lose money on every taker before anyone returns.
- N × d = 55 × $42.50 = $2,337.50; ΔN × m = 15 × $35.70 = $535.50; shortfall = **$1,802**
- r\* = $1,802 ÷ (15 × $214.20) = **56%**

At the 19.9% full-price return rate found in the Rice daily-deal survey ([Rice release, 2011](https://www.eurekalert.org/news-releases/575826)): 15 × 0.199 × $214.20 = $639, net **−$1,163** over the next 12 months from that quarter's offer. This excludes any cut taken by a deal platform, which makes it worse.

## Example 3: $15 off the second visit, booked at checkout

No first-visit discount. Baseline: 45% of 40 new clients rebook (18). Suppose the bonus lifts that to 55% (22).

- Cost = 22 × $15 = **$330** (paid only to people who came back)
- Incremental regulars = 4; value = 4 × $214.20 = **$857**
- Net = **+$527** if all four become full regulars. If only 55% do and the rest come once more, net is about **$206**

Break-even: x extra regulars must satisfy x × $214.20 ≥ (18 + x) × $15, so x ≥ 1.36. The offer pays if it lifts rebooking from 45% to about 48%, or about 51% on the cautious case. That is a much lower bar than either first-visit discount, which is why [offer-types.md](offer-types.md) ranks it above them.

## Break-even retention lookup (commissioned salon, B = 40, m = $35.70, V = $214.20)

Read across from the discount to the number of extra clients you believe the offer brings. The cell is the share of those extra clients who must become regulars.

| Discount | +2 clients | +4 clients | +8 clients | +12 clients |
|---|---|---|---|---|
| $10 | 81% | 35% | 11% | 4% |
| $17 (20%) | never | 71% | 31% | 18% |
| $25 | never | never | 53% | 34% |
| $42.50 (50%) | never | never | never | 69% |

"Never" means the required rate is over 100%. Two things stand out: a $10 discount can pay with a modest lift, and large discounts need a very large lift *and* good retention, which is the opposite of what deep discounts tend to deliver.

## Owner-operators and spare capacity

If you do the work yourself and the slot would otherwise sit empty, the cost caused by one more visit is only supplies and card fees (add fuel and drive time if you are mobile), so m ≈ $78.20 and V ≈ $469. Example 1 becomes r\* = ($782 − $469) ÷ (6 × $469) = **11%**. An offer that fails for a commissioned salon can pay for a solo operator with an empty Tuesday.

The reverse also holds: if the slot would have sold anyway at full price, the true cost of a discounted client is the full-price client they displaced. A booked-out operator's break-even is effectively "never". See [waitlists-and-full-book](../waitlists-and-full-book/capacity-signals-to-raise-price.md).

## Added-value offers

Use your cost as d. A free add-on with a $12 menu price that costs you $3 of product and five minutes: d ≈ $5.50 at $30 an hour. With the same lift as Example 1 (46 takers, 6 incremental): shortfall = 46 × $5.50 − $214 = $39; r\* = $39 ÷ $1,285 = **3%**. The client sees a $12 gift; you carry a $5.50 cost. The equal lift is an assumption: a small gift may bring fewer extra clients than 20% off.

## How to measure it honestly

1. **Estimate ΔN conservatively.** Compare to the same period last year or the prior quarter, adjusted for lead volume. If inquiries rose 10% anyway, raise B by 10% first (40 becomes 44), then subtract. In Example 1 that leaves 2 extra clients, not 6, and the offer loses money.
2. **Tag every taker** in your booking software.
3. **Check at 120 days**: how many tagged clients have completed two or more further visits or hold a future booking? That is r for the whole cohort. V assumes six further visits, so if yours make fewer, use the real number. You cannot observe r for incrementals alone, so if cohort r is below your normal new-client retention, assume the incrementals are dragging it down.
4. **Compare cost per retained incremental client** = shortfall ÷ (ΔN × r) against what you pay to get a client from ads or referrals ([funnel-metrics-and-benchmarks](../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md)).

## How a groomer makes money with this

1. Fill in B, m and V for your own shop. For a solo groomer m is close to the ticket; for a commissioned salon it is under half.
2. Before launching any offer, find your row in the lookup table and ask whether the required lift and retention are believable.
3. Prefer structures with a low r\*: second-visit bonuses and added value.
4. Before launch, set an end date, a cap on takers and the loss at which you stop. Run at most one offer per quarter, measure at 120 days, and keep a one-line record: offer, takers, estimated incrementals, retained, net dollars. After a year you will know which offer works for your market instead of guessing.
