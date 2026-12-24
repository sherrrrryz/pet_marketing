---
title: Revenue impact of organic social media for groomers
domain: pet-marketing
type: social-media-content
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./from-followers-to-bookings.md, ./benchmarks.md, ./content-pillars-and-calendar.md, ./fundamentals.md, ../rebooking-and-retention/revenue-impact.md, ../marketing-budget-and-channel-mix/_overview.md, ../paid-ads-for-groomers/cost-benchmarks.md, ../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../02-pet-grooming/pricing/us-canada-price-benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact of organic social media: a worked model

Organic social has no media cost, so owners call it free. It is paid for in hours. This model prices those hours, estimates new clients through a funnel, and shows when social pays and when it does not. The honest headline: for a typical salon the base case roughly breaks even in year one on new-client acquisition alone, and pays in year two; for an owner-operator with open slots it pays sooner.

**How this differs from the shared client-value model.** [LTV and CAC examples](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) uses a $85 salon ticket at 45% margin with 3.75 first-year visits ($143), and a $125 mobile ticket at 85% with 4.90 ($521). This file uses $144.50 and $431.20. The salon figures almost match; on the shared inputs the salon base case nets $942 instead of $988. The mobile figure here is lower because it uses a $110 ticket and 80% margin; on the shared inputs the mobile base case would net about $2,184 instead of $735. The home-based case uses a $70 ticket and 3.4 visits, which is more cautious than the shared $75 and 4.25.

No published conversion data for grooming social media was found (see [benchmarks.md](./benchmarks.md)). Every rate below is an unsourced estimate unless linked. Replace them with your own numbers from the scorecard in [from-followers-to-bookings.md](./from-followers-to-bookings.md).

## The model

```
New clients per year = monthly local accounts reached
                       × profile-visit rate
                       × inquiry rate (booking taps + DMs per profile visit)
                       × booking rate (inquiries that become a first visit)
                       × 12

First-12-month revenue per new client = average ticket × expected visits in 12 months

Contribution = revenue × contribution margin

Net = contribution − (hours per week × 50 weeks × value of an hour) − tools
```

A second, smaller mechanism is added for the salon: people who found you elsewhere and check your social before booking. SOCi's 2026 survey reports 43% of consumers preview a local business on social before visiting ([SOCi via a SOCi-sponsored MarTech article](https://martech.org/ai-usage-surges-6x-for-local-search-fragmenting-the-digital-ecosystem/)).

## Shared assumptions

| Assumption | Salon | Mobile solo | Basis |
|---|---|---|---|
| Average ticket | $85 | $110 | Within published ranges: median advertised full groom $65.50 small and $95 large ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)); mobile starting prices $89-$130+ ([price benchmarks](../../02-pet-grooming/pricing/us-canada-price-benchmarks.md)) |
| Share of first-timers who become regulars | 60% | 65% | Unsourced estimate |
| Visits in first 12 months, regulars | 5 | 7 | 5 matches the baseline in [rebooking revenue impact](../rebooking-and-retention/revenue-impact.md); 7 is an unsourced estimate for mobile |
| Visits, one-timers | 1 | 1 | |
| Expected visits per new client | 0.60 × 5 + 0.40 × 1 = **3.4** | 0.65 × 7 + 0.35 × 1 = **4.9** | Arithmetic |
| First-12-month revenue per new client | 3.4 × $85 = **$289** | 4.9 × $110 = **$539** | Arithmetic |
| Contribution margin on an added groom | 50% (groomer commission plus supplies and card fees) | 80% (owner does the groom; fuel, supplies, fees) | Unsourced estimates; see [salon P&L](../../02-pet-grooming/unit-economics/salon-pnl-model.md), [mobile van P&L](../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md) |
| Contribution per new client, first 12 months | $289 × 0.50 = **$144.50** | $539 × 0.80 = **$431.20** | Arithmetic |
| Value of an hour of the person doing social | $40 | $50 | Unsourced estimate; use what that hour would earn grooming, or the wage of whoever does it |
| Capacity | Open slots exist | Open slots exist | If the book is full, added demand is worth only what it lets you raise prices or upgrade the client mix |

## Case 1: independent salon (2 groomers)

### Funnel

| Input | Conservative | Base | Strong |
|---|---|---|---|
| Local accounts reached per month | 3,000 | 8,000 | 12,000 |
| Profile-visit rate | 2.0% | 3.0% | 3.5% |
| Profile visits | 60 | 240 | 420 |
| Inquiry rate | 4% | 5% | 6% |
| Inquiries per month | 2.4 | 12.0 | 25.2 |
| Booking rate | 25% | 30% | 33% |
| New clients per month | 0.6 | 3.6 | 8.3 |
| **New clients per year** | **7.2** | **43.2** | **99.8** |

### Proof effect on other channels

The salon receives 20 new-client inquiries a month from Google, referrals and walk-ins (assumption), or 240 a year. 43% check social first: 103.2. An active, recent profile lifts their booking rate by 5 points in the base case and 10 in the strong case; zero in the conservative case.

- Base: 103.2 × 0.05 = 5.2 extra clients
- Strong: 103.2 × 0.10 = 10.3 extra clients

### Result, first 12 months

| Line | Conservative | Base | Strong |
|---|---|---|---|
| New clients from discovery | 7.2 | 43.2 | 99.8 |
| Extra clients from proof effect | 0 | 5.2 | 10.3 |
| Total new clients | 7.2 | 48.4 | 110.1 |
| Revenue at $289 each | $2,081 | $13,976 | $31,822 |
| Contribution at 50% | $1,040 | $6,988 | $15,911 |
| Hours per week | 2 | 3 | 5 |
| Time cost (hours × 50 × $40) | $4,000 | $6,000 | $10,000 |
| **Net after time cost** | **−$2,960** | **+$988** | **+$5,911** |
| Net if the hours were otherwise idle | +$1,040 | +$6,988 | +$15,911 |

Arithmetic check, base: 43.2 × $289 = $12,485; 5.16 × $289 = $1,491; total $13,976; × 0.50 = $6,988; minus $6,000 = $988.

Capacity check, strong case: 110 new clients × 3.4 visits = 374 visits, about 12% of a two-groomer capacity of 3,000 visits a year (2 groomers × 6 dogs × 5 days × 50 weeks). Feasible only with open slots or a third groomer.

### Year two

Regulars who stay keep paying without new marketing hours. With 75% annual retention of regulars (unsourced estimate): 0.60 × 0.75 × 5 visits × $85 = **$191** of year-two revenue per original new client, or $96 of contribution.

- Base: 48.4 × $96 = $4,646 of additional contribution in year two from year one's cohort.
- So the base case's two-year net on the first cohort is $988 + $4,646 = **$5,634**, while year two's own social effort produces its own new cohort.

### Break-even

Clients needed per year to cover time cost = time cost ÷ contribution per client.

- At 3 hours a week: $6,000 ÷ $144.50 = **41.5 new clients a year, about 3.5 a month.**
- At 1 hour a week (minimum plan): $2,000 ÷ $144.50 = 13.8 a year, a little over 1 a month.

## Case 2: solo mobile groomer

### Funnel

| Input | Conservative | Base | Strong |
|---|---|---|---|
| Local accounts reached per month | 1,500 | 3,000 | 5,000 |
| Profile-visit rate | 2.0% | 3.0% | 3.5% |
| Profile visits | 30 | 90 | 175 |
| Inquiry rate | 5% | 5% | 6% |
| Inquiries per month | 1.5 | 4.5 | 10.5 |
| Booking rate | 25% | 30% | 30% |
| New clients per month | 0.375 | 1.35 | 3.15 |
| **New clients per year** | **4.5** | **16.2** | **37.8** |

### Result, first 12 months

| Line | Conservative | Base | Strong |
|---|---|---|---|
| Revenue at $539 each | $2,426 | $8,732 | $20,374 |
| Contribution at 80% | $1,940 | $6,985 | $16,299 |
| Hours per week | 1.5 | 2.5 | 4 |
| Time cost (hours × 50 × $50) | $3,750 | $6,250 | $10,000 |
| **Net after time cost** | **−$1,810** | **+$735** | **+$6,299** |
| Net if the hours were otherwise idle | +$1,940 | +$6,985 | +$16,299 |

Year two per original client: 0.65 × 0.75 × 7 × $110 = $375 revenue, $300 contribution. Base: 16.2 × $300 = $4,860.

Break-even at 2.5 hours a week: $6,250 ÷ $431.20 = **14.5 new clients a year, about 1.2 a month.**

Mobile-specific points:

- Capacity is the ceiling. 37.8 new clients × 4.9 visits = 185 visits, about 15% of a solo van's year at 5 dogs a day × 5 days × 50 weeks = 1,250. A mobile groomer with a full book and a waitlist gains little from discovery; the use of social then is to replace far-flung clients with clustered ones and support a price increase.
- Route density changes the margin. A new client on an existing route day adds no drive time; one 25 minutes away costs a slot. Aim posts at the neighborhoods you already serve: [mobile route density marketing](../mobile-route-density-marketing/_overview.md).

## Case 3: home-based solo (short form)

| Line | Conservative | Base | Strong |
|---|---|---|---|
| New clients per year | 4 | 12 | 24 |
| Revenue per new client (3.4 visits × $70) | $238 | $238 | $238 |
| Revenue | $952 | $2,856 | $5,712 |
| Contribution at 85% | $809 | $2,428 | $4,855 |
| Hours per week | 1 | 1.5 | 2 |
| Time cost at $35 an hour | $1,750 | $2,625 | $3,500 |
| **Net after time cost** | **−$941** | **−$197** | **+$1,355** |
| Net if hours otherwise idle | +$809 | +$2,428 | +$4,855 |

A home-based groomer's book is small (often 150-250 active pets, unsourced estimate), so the right framing is: how many clients do I need to be full, and can referrals and a Facebook group presence supply them in one hour a week? Usually yes. See [home-based groomer marketing](../home-based-groomer-marketing/_overview.md).

## Case 4: multi-location (how to adapt)

Per location, use the salon case. Central costs change the math: a part-time social coordinator at 15 hours a week and $25 an hour costs 15 × 50 × $25 = $18,750 a year. Across 5 locations that is $3,750 each, less than the $6,000 owner-time cost in the single-salon base case, for more consistent output. At the salon base-case contribution of $6,988 per location, net is 5 × $6,988 − $18,750 = **$16,190**, before payroll tax and workers' compensation on the coordinator's wage. The risk is generic brand content that is not local; each location still needs its own location tags, staff faces and client pets. See [multi-location and franchise marketing](../multi-location-and-franchise-marketing/_overview.md).

## What the model says

1. **Social is not free and not automatically profitable.** In all three conservative cases it loses money once time is priced. The inputs that separate conservative from base are local reach and the profile's conversion, not posting volume.
2. **Hours are the lever you control.** The minimum plan (about 1 hour a week) needs only about 1 new salon client a month to break even. Start there and add hours only when the scorecard shows returns.
3. **Margin structure matters more than reach.** A mobile owner-operator earns about $431 of first-year contribution per new client against a commission salon's $145, so the same social effort is worth about three times as much.
4. **The proof effect is real but modest:** about 5 extra clients a year in the base case. It still justifies keeping a profile current even if discovery is weak.
5. **Retention multiplies everything.** Moving the regular-conversion share from 60% to 70% raises salon expected visits from 3.4 to 3.8 and revenue per new client from $289 to $323. Fix [rebooking](../rebooking-and-retention/_overview.md) before buying or earning more traffic.
6. **Compare with alternatives.** If paid search or Local Services Ads can deliver a new client for less than the roughly $124 in time that the salon base case spends per client ($6,000 ÷ 48.4), move hours or dollars there. Cost benchmarks: [paid ads cost benchmarks](../paid-ads-for-groomers/cost-benchmarks.md). Allowable acquisition cost method: [allowable acquisition cost](../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md).

## What is left out

- Referral and word-of-mouth from client posts (probably the largest uncounted benefit; see [ugc-and-client-reposts.md](./ugc-and-client-reposts.md)).
- Faster rebooking by existing clients who follow you, and gap-filling through availability Stories. One filled cancellation a week at $85 is $4,250 a year in revenue (50 weeks), about $2,125 in salon contribution, which alone covers the minimum plan.
- Recruiting value of an attractive employer feed.
- Add-on sales driven by education content.
- Downside risk from a post that goes wrong ([mistakes.md](./mistakes.md)).

## Fill in your own

| Your number | Value |
|---|---|
| Hours per week on social × 50 × value of your hour | $____ |
| New clients last 90 days naming social × 4 | ____ a year |
| Average ticket × expected visits in 12 months | $____ |
| Contribution margin | ____% |
| Net = clients × revenue × margin − time cost | $____ |

## How a groomer makes money with this

- Calculate your break-even client count today: annual time cost ÷ first-year contribution per client. Write it on the scorecard.
- Start at the one-hour minimum plan; scale hours only after 90 days show you are above break-even.
- Use availability Stories to fill cancellations. One a week pays for the whole minimum plan.
- Owner-operators with open slots should weight social more heavily than commission salons, because each new client is worth about three times as much in contribution.
- Spend the first improvement effort on profile conversion and rebooking, which raise the return on every view you already get, before producing more content.
