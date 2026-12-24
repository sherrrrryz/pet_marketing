---
title: Revenue Impact of Better Inquiry Conversion — Worked Dollar Model
domain: pet-marketing
type: inquiry-and-phone-conversion
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, metrics.md, missed-call-and-after-hours.md, waitlist-management.md, ../rebooking-and-retention/_overview.md, ../paid-ads-for-groomers/_overview.md, ../price-increases-and-communication/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md, ../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact of Better Inquiry Conversion

A worked model for three business types, each with conservative, base and strong cases. Every input is stated so you can replace it with your own number from the two-week log in [metrics.md](metrics.md). The arithmetic is shown in full.

## The formula

```
Extra first-year revenue per year
  = monthly new-client inquiries
  × (new booked rate − current booked rate)
  × show rate
  × first-year value per new client
  × 12
```

and

```
First-year value per new client
  = average ticket × (1 + second-visit rate × further visits in the first 12 months)
```

The per-client values below differ from two others in this library. The shared reference in [../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) works out at about $319 for a salon, $319 for home-based and $613 for mobile, using a different mix of regular share and visits and, for mobile, a $125 ticket. This model gives $315, $278 and $510, so home-based and mobile are cautious here. The [lead-conversion model](../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/fundamentals.md) uses $365.50 for a salon client who shows up. Pick one set and stay with it.

This counts revenue only in each client's first 12 months. Clients who stay for years are worth more; lifetime value methods are in [../../01-marketing/customer-lifetime-value-unit-economics](../../01-marketing/customer-lifetime-value-unit-economics).

## Assumptions and where they come from

| Input | Value used | Basis |
|---|---|---|
| Salon average ticket | $85 | Between the US median advertised prices of $65.50 for a small dog and $95 for a large one ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)). It also equals Bark's all-size average ([Bark, 2025, method not stated, via MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)). Thumbtack's national range is higher, $95 to $160 ([Thumbtack, Oct 2026](https://thumbtack.com/p/dog-grooming-prices)), so $85 is conservative |
| Home-based ticket | $75 | Unsourced estimate, set below the salon figure |
| Mobile ticket | $120 | Unsourced estimate; Thumbtack notes mobile can cost more than salon ([Thumbtack](https://thumbtack.com/p/dog-grooming-prices)) |
| Second-visit rate | 60% salon and home-based, 65% mobile | Unsourced estimates; measure your own with [../rebooking-and-retention/metrics.md](../rebooking-and-retention/metrics.md) |
| Further visits in first year, for clients who return | 4.5 salon and home-based, 5 mobile | Unsourced estimate, equal to roughly an 8-week average cycle after the first visit |
| New-client show rate | 90% | Unsourced estimate, assumes reminders and a deposit or card on file |
| Current inquiry-to-booked rate | 35% to 40% | Unsourced estimate for a shop with voicemail only and no script. For context, 47% of small-business calls go unanswered ([Quo, 2026](https://www.quo.com/blog/business-call-answer-rate/)) and 31% of missed calls get a callback ([Quo, 2026](https://www.quo.com/blog/small-business-callback-statistics/)) |
| Monthly inquiries | 20 / 60 / 45 by business type | Unsourced estimates; replace with your log |

First-year value per new client:

| Business type | Calculation | First-year value |
|---|---|---|
| Salon | $85 × (1 + 0.60 × 4.5) = $85 × 3.7 | $314.50, rounded to **$315** |
| Home-based solo | $75 × (1 + 0.60 × 4.5) = $75 × 3.7 | $277.50, rounded to **$278** |
| Mobile | $120 × (1 + 0.65 × 5) = $120 × 4.25 | **$510** |

## Model 1: three-groomer salon

60 new-client inquiries a month (about 35 calls, 15 texts and DMs, 10 web forms and booking requests). Current booked rate 35%, or 21 bookings a month.

| Case | What changes | New booked rate | Extra bookings / month | Extra shows / year | Extra first-year revenue per year |
|---|---|---|---|---|---|
| Conservative | Text-back and callback blocks only | 42% | 60 × 0.07 = 4.2 | 4.2 × 12 × 0.9 = 45.4 | 45.36 × $315 = **$14,288** |
| Base | Plus scripts, two-option close, follow-ups | 50% | 60 × 0.15 = 9.0 | 9 × 12 × 0.9 = 97.2 | 97.2 × $315 = **$30,618** |
| Strong | Plus waitlist discipline, photo quotes, front-desk or AI coverage at peaks | 60% | 60 × 0.25 = 15.0 | 15 × 12 × 0.9 = 162 | 162 × $315 = **$51,030** |

**Cost side (base case).** Text-back or messaging feature: $0 to $100 a month, depending on what your software includes (unsourced range; coverage options and prices are in [../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md](../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md)). Callback time: 30 minutes a day × 22 days = 11 hours a month; at a $25 loaded hourly cost that is $275. Total about $375 a month, $4,500 a year, against $30,618. Grooming labor and supplies on the extra visits still apply; margin structure is in [../../02-pet-grooming/unit-economics/salon-pnl-model.md](../../02-pet-grooming/unit-economics/salon-pnl-model.md).

**Capacity check.** Base case adds 97 new clients a year, each making 3.7 visits in the first year, or about 360 extra grooms, roughly 7 a week. A three-groomer salon with any open slots absorbs that. If the salon is already full, see "If you are already full" below.

## Model 2: home-based solo groomer

20 new-client inquiries a month. Current booked rate 40% (solo groomers often convert a little better per reached inquiry because the owner is the one answering; unsourced). 8 bookings a month.

| Case | New booked rate | Extra bookings / month | Extra shows / year | Extra first-year revenue per year |
|---|---|---|---|---|
| Conservative | 45% | 20 × 0.05 = 1.0 | 1 × 12 × 0.9 = 10.8 | 10.8 × $278 = **$3,002** |
| Base | 52% | 20 × 0.12 = 2.4 | 2.4 × 12 × 0.9 = 25.9 | 25.92 × $278 = **$7,206** |
| Strong | 60% | 20 × 0.20 = 4.0 | 4 × 12 × 0.9 = 43.2 | 43.2 × $278 = **$12,010** |

**Capacity check.** A solo groomer doing five dogs a day, five days a week, has about 1,250 slots a year (5 × 5 × 50). The strong case adds 43 clients × 3.7 visits = about 160 grooms, 13% of capacity. If the book is already near full, the same conversion skill should be spent differently: accept only dogs that fit a standing schedule, and raise prices.

**Cost side.** Often $0 if the booking software includes auto-text; otherwise a low-cost business line. The time cost is the three callback blocks.

## Model 3: mobile groomer, two vans

45 inquiries a month, of which 20% are outside the service area: 45 × 0.8 = 36 qualified inquiries. Current booked rate on qualified inquiries 40%, or 14.4 bookings a month.

| Case | New booked rate | Extra bookings / month | Extra shows / year | Extra first-year revenue per year |
|---|---|---|---|---|
| Conservative | 47% | 36 × 0.07 = 2.52 | 2.52 × 12 × 0.9 = 27.2 | 27.216 × $510 = **$13,880** |
| Base | 55% | 36 × 0.15 = 5.4 | 5.4 × 12 × 0.9 = 58.3 | 58.32 × $510 = **$29,743** |
| Strong | 65% | 36 × 0.25 = 9.0 | 9 × 12 × 0.9 = 97.2 | 97.2 × $510 = **$49,572** |

Mobile has a second gain not in the table: time. Nine out-of-area inquiries a month at 5 minutes each is 45 minutes of conversation that a ZIP-first auto-reply removes. One mobile grooming franchisee reported that screening out-of-area callers automatically was a main benefit of an AI receptionist and estimated lead conversion improved by at least 50% ([Quo customer story, Woofie's North Atlanta](https://www.quo.com/customers/woofies); vendor case study, owner's estimate). A 50% relative lift on a 40% base would be 60%, between the base and strong cases here.

Van economics: [../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md](../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md).

## Multi-location shortcut

Apply Model 1 per location. A four-location group at the base case: 4 × $30,618 = $122,472 a year in extra first-year revenue. Groups also gain from closing the gap between sites: if the best site books 55% and the worst 35% on 60 inquiries each, bringing the worst up to the best is worth 60 × 0.20 × 12 × 0.9 × $315 = $40,824 a year at that one site.

## Sensitivity: which input matters most

Base salon case ($30,618), changing one input at a time:

| Change | Result | Difference |
|---|---|---|
| Ticket $100 instead of $85 (first-year value $370) | 97.2 × $370 = $35,964 | +$5,346 |
| Second-visit rate 75% instead of 60% (value $85 × 4.375 = $371.88) | 97.2 × $371.88 = $36,146 | +$5,528 |
| Inquiries 40 a month instead of 60 | 40 × 0.15 × 12 × 0.9 × $315 = $20,412 | −$10,206 |
| Show rate 80% instead of 90% | 60 × 0.15 × 12 × 0.8 × $315 = $27,216 | −$3,402 |
| Lift of 10 points instead of 15 | 60 × 0.10 × 12 × 0.9 × $315 = $20,412 | −$10,206 |

Inquiry volume and the size of the lift dominate. Retention multiplies everything, which is why conversion work pairs with [../rebooking-and-retention/_overview.md](../rebooking-and-retention/_overview.md).

## Effect on advertising cost

Same ad budget, more clients. With $600 a month producing 30 inquiries:

| Booked rate | Booked clients | Cost per booked client | First-year revenue from those clients (× 0.9 show × $315) |
|---|---|---|---|
| 35% | 10.5 | $57.14 | $2,977 |
| 50% | 15.0 | $40.00 | $4,253 |
| 60% | 18.0 | $33.33 | $5,103 |

Channel benchmarks: [../paid-ads-for-groomers/_overview.md](../paid-ads-for-groomers/_overview.md).

## If you are already full

Extra bookings have no value if there is nowhere to put them. Conversion skill still pays, in three ways:

1. **Refilling holes.** Two refilled cancellations a week at $85 is 2 × $85 × 52 = $8,840 a year ([waitlist-management.md](waitlist-management.md)).
2. **Choosing better clients.** Replacing 20 twice-a-year clients ($170 a year each) with 20 six-week clients ($85 × 8.7 = $740 a year each) adds 20 × $570 = $11,400 a year in sales, but only if you have about 134 more open slots a year. In a truly full book, the same 40 slots hold four or five six-week clients and bring the same $3,400; the gain there is a steadier calendar, not more money.
3. **Pricing.** A standing waitlist supports an increase. On $250,000 of grooming revenue, 5% is up to $12,500 a year, before commission and any clients who leave ([../price-increases-and-communication/_overview.md](../price-increases-and-communication/_overview.md)).

## Limits of this model

- The current and target booked rates are estimates; no published grooming benchmark was found. Your log replaces them.
- First-year value depends on retention figures that are also estimates.
- Revenue is not profit. Apply your contribution margin from the unit-economics files to get the profit effect.
- Vendor claims of specific monthly "recovered revenue" seen during research were not verifiable and are not used.

## How a groomer makes money with this

- Run the two-week log, then put your own inquiries, booked rate, ticket and second-visit rate into the formula. It takes ten minutes and gives a dollar figure for the leak.
- Start with the conservative case actions (text-back and callback blocks). They cost little and bring about $3,000 a year in sales to a solo groomer and about $14,000 to a three-groomer salon or two-van mobile business in this model. That is before groomer pay and supplies, and only if you have open slots.
- Add scripts, the two-option close and follow-ups to reach the base case, roughly $30,000 a year in sales for the salon and the mobile business.
- If you are full, spend the same effort on the waitlist, client selection and a price increase instead of on booking more dogs.
