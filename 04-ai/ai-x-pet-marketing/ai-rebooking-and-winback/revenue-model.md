---
title: Revenue model for rebooking and win-back — visits per year times ticket
domain: ai
type: ai-rebooking-and-winback
angle: revenue-model
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, metrics-and-benchmarks.md, offer-strategy.md, by-business-type.md, ../../cost-and-roi/roi-formulas.md, ../../cost-and-roi/worked-examples-by-business-type.md, ../../ai-x-pet-grooming/ai-booking-and-scheduling/capacity-math.md, ../../../01-marketing/customer-lifetime-value-unit-economics/]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue model

Every number here is arithmetic on stated assumptions. Replace the assumptions with your own figures; the structure holds. Assumed rates are marked (unsourced estimate) because no published grooming-specific benchmark exists for them ([metrics-and-benchmarks.md](metrics-and-benchmarks.md)).

## The base formula

**Annual revenue per pet = (52 / interval in weeks) x average ticket**

| Actual interval | Visits per year | At $70 ticket | At $80 ticket | At $115 ticket (mobile) |
|---|---|---|---|---|
| 4 weeks | 13.0 | $910 | $1,040 | $1,495 |
| 5 weeks | 10.4 | $728 | $832 | $1,196 |
| 6 weeks | 8.7 | $607 | $693 | $997 |
| 8 weeks | 6.5 | $455 | $520 | $748 |
| 10 weeks | 5.2 | $364 | $416 | $598 |
| 12 weeks | 4.3 | $303 | $347 | $498 |

Ticket check against public price data: Bark's 2025 US figures average $85 a groom ($62 small, $77 medium, $95 large) ([Bark](https://www.bark.com/en/us/pet-grooming/dog-grooming-price-guide-us)), and Thumbtack's typical range is $95-$160 ([Thumbtack](https://thumbtack.com/p/dog-grooming-prices)). The $80 salon and $115 mobile tickets used here sit inside those ranges.

**What one week of drift costs.** A 6-week dog that slips to 7 weeks goes from 8.67 to 7.43 visits: 1.24 visits, $99 a year in sales at $80, $42 kept. Across 200 such dogs that is about $19,800 a year in sales, or $8,400 kept after groomer pay and supplies, from a single week.

## Three sources of money

1. **Tighter cycles** among clients who keep coming (prebook and due reminders).
2. **Fewer clients lost** each year (overdue check-ins and the 8-week nudge catch them before they are gone).
3. **Backlog recovered** once (the database win-back), plus a trickle afterward.

They are kept separate below to avoid counting the same visit twice.

Sales are not what you keep. Each example converts extra grooms at what is left after the costs that move with them: **$34** of an $80 salon groom (after commission with payroll cost, supplies and card fee), about **$99** of a $115 van stop (after fuel, supplies and card fee) and about **$65** of a $70 home groom. Van and home figures are before paying yourself.

## Worked example A: independent salon

Assumptions: 400 active pets; $80 average ticket; 250 of them are hair-coat dogs (curly, drop, wire) whose recommended interval is 5-7 weeks but whose actual average is 8.5 weeks; current revenue from these 400 pets about $196,000 a year (400 x 6.12 visits x $80).

**1. Tighter cycles.** Prebooking and due reminders move the 250 hair-coat dogs from 8.5 to 7.5 weeks on average (unsourced estimate; a one-week gain, not full compliance).

- Before: 52 / 8.5 = 6.12 visits. After: 52 / 7.5 = 6.93 visits. Gain: 0.82 visits per dog.
- 0.82 x $80 = $65.25 per dog per year.
- 250 dogs x $65.25 = $16,300 in sales; 204 grooms x $34 = **$6,900 kept**

**2. Fewer clients lost.** Assume 30% of active pets go inactive in a year (unsourced estimate) = 120 pets. Assume the overdue check-in and 8-week nudge keep 20% of those who would have drifted away (unsourced estimate) = 24 pets, each worth 6 visits over the next 12 months.

- 24 x 6 x $80 = $11,520 in sales; 144 grooms x $34 = **$4,900 kept**

**3. Backlog win-back, one time.** Lapsed list: 60 clients at 8-11 weeks, 80 at 12-25 weeks, 150 at 26+ weeks. Assumed return rates 20%, 10% and 4% (unsourced estimate; for scale, e-commerce win-back flows convert about 2-5% of recipients per [eightx](https://eightx.co/blog/average-win-back-reactivation-rate-benchmarks), and a local service with a personal relationship should do better on recent lapses).

- 12 + 8 + 6 = 26 clients return.
- First visits alone: 26 x $80 = $2,080.
- Assume each then makes 4 visits in the following 12 months (returners are less regular): 26 x 4 x $80 = $8,320 in sales; 104 grooms x $34 = **$3,500 kept**

**Year-one total: $6,900 + $4,900 + $3,500 = about $15,400 kept**, on $36,100 of extra sales (an 18% lift on $196,000). Halve the total and it is still about $7,700.

**Capacity check.** That is roughly 205 + 144 + 104 = 453 extra grooms a year, about 9 a week. If your tables are already full, you cannot serve them; see "If you are fully booked" below.

**Costs, year one (unsourced estimates except where linked):**

| Item | Cost |
|---|---|
| Texts: about 2,600 a year at $0.05 (Pawfinity's published pay-per-use rate, [pricing page](https://www.pawfinity.com/pricing/)); often inside your plan's allowance | $130 |
| LLM assistant, $20/mo ([Yahoo Tech roundup, Nov 2026](https://tech.yahoo.com/ai/articles/upgrading-ai-chatbot-heres-much-090003350.html)) | $240 |
| Owner or front-desk time: setup 10 hours + 25 minutes a week, at $25/hour | $790 |
| Value-add and bounce-back offers redeemed | $130 |
| **Total** | **about $1,290** |

**Net: $15,400 less $1,290 = about $14,100 in year one**, only if the 453 slots are open. The rates count clients who would not have come back unprompted; check that with a holdout.

## Worked example B: one mobile van

Assumptions: 180 active pets; $115 average ticket; 120 hair-coat dogs at 8.5 weeks actual.

1. Tighter cycles, 8.5 to 7.5 weeks: 0.82 x $115 = $93.80 per dog x 120 = $11,260 in sales; 98 stops x $99 = **$9,700 kept**
2. Fewer lost: 25% annual lapse = 45 pets; keep 20% = 9 pets x 6 visits x $115 = $6,210 in sales; 54 stops x $99 = **$5,300 kept**
3. Backlog: 25, 35 and 60 lapsed clients at 20%, 10%, 4% = 5 + 3 + 2 = 10 clients x 4 visits x $115 = $4,600 in sales; 40 stops x $99 = **$4,000 kept**

**Total about $19,000 kept** before paying yourself ($22,100 in sales), on a base of roughly $127,000 (180 x 6.12 x $115). Extra stops: about 192 a year, under 4 a week.

Mobile has a second gain that the formula misses: clients on fixed cycles can be grouped by neighborhood and day, which cuts drive time. See [../../ai-x-pet-grooming/mobile-route-optimization/](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md).

## Worked example C: home-based solo groomer

Assumptions: 120 active pets; $70 ticket; 80 hair-coat dogs at 8.5 weeks actual.

1. Tighter cycles: 0.82 x $70 = $57.10 x 80 = $4,570 in sales; 65 grooms x $65 = **$4,200 kept**
2. Fewer lost: 25% of 120 = 30; keep 20% = 6 x 6 x $70 = $2,520 in sales; **$2,300 kept**
3. Backlog: 15, 20, 40 lapsed at 20%, 10%, 4% = 3 + 2 + 1 = 6 x 4 x $70 = $1,680 in sales; **$1,600 kept**

**Total about $8,100 kept** a year ($8,770 in sales), with no commission to pay out, if you have the open slots. Extra grooms: about 125 a year, 2-3 a week. Cost is a free spreadsheet and ten minutes of texting a week.

## The value of one prebooked client

A client who always leaves with the next date at a 6-week cycle makes 8.7 visits. A client who books "when I get around to it" and averages 9 weeks makes 5.8. Difference: 2.9 visits, **$231 a year in sales at $80, about $98 kept**. Converting 50 clients from the second kind to the first is worth about $4,900 a year kept ($11,500 in sales). That is why the checkout script matters more than any win-back message.

## The value of one lost regular

A doodle on a 6-week cycle at $95 (large-dog pricing) is 8.7 x $95 = $823 a year. Over a typical remaining relationship of 3 years (unsourced estimate) that is about $2,470 in sales, or $1,060 kept in a commission salon, before add-ons and referrals. A two-minute call at week 12 is worth making.

## If you are fully booked

Then extra visits cannot be served and the money is not "found". Use the same system differently:

- **Hold cycles, raise price.** Demand that exceeds capacity supports a price increase, with 30-60 days' notice to existing clients. A 5% increase on $196,000 is $9,800 with no extra dogs, about $6,000 of it kept after commission and card fees if nobody leaves.
- **Give the slots to your best clients.** Standing appointments for on-cycle regulars; lapsed clients wait.
- **Stop the win-back offers** entirely. See [offer-strategy.md](offer-strategy.md).
- **Use midpoint visits** (bath, tidy, nails) with a bather to add revenue without groomer hours.

## Sensitivity: which assumption matters most

For the salon example, changing one assumption at a time:

| Change | Effect on the $15,400 kept in year one |
|---|---|
| Cycle tightens by 0.5 week instead of 1 | -$3,700 (source 1 falls to about $3,250) |
| Cycle tightens by 2 weeks (8.5 to 6.5) | +$9,100 (source 1 rises to about $16,000) |
| Retained-client share 10% instead of 20% | -$2,450 |
| Backlog return rates halved | -$1,750 |
| Ticket $90 instead of $80 | +$1,900 |

The cycle interval dominates. Win-back, the part owners think of first, is the smallest piece.

## Fill in your own

```
Active pets:                      [A]
Average ticket:                   $[T]
Hair-coat pets off-cycle:         [H]
Their actual average interval:    [W1] weeks
Realistic target interval:        [W2] weeks
Source 1 = H x (52/W2 - 52/W1) x T

Pets lost per year:               [L]
Share you can keep:               [K]%
Visits per kept pet per year:     [V]
Source 2 = L x K x V x T

Lapsed backlog (8-11 / 12-25 / 26+ weeks):  [B1] [B2] [B3]
Return rates:                     [R1]% [R2]% [R3]%
Visits per returner in year one:  [V2]
Source 3 = (B1xR1 + B2xR2 + B3xR3) x V2 x T

Kept = (Source 1 + 2 + 3) x share of a ticket you keep  [salon about 43%, van about 86%, home about 93%]
```

Paste that into an LLM with your numbers and ask it to compute each source, show its working, and run a half-case and a double-case.

## How a groomer makes money with this

1. Calculate your actual average interval for hair-coat dogs. It is one number from your appointment export, and it sizes the whole opportunity.
2. Set a one-week improvement as the first-year goal. It is achievable with a checkout script and one reminder, and for a 400-pet salon with open slots it is worth about $6,900 a year after groomer pay and supplies.
3. Check capacity before running win-back. If you cannot take 9 more dogs a week, prioritize regulars and raise prices instead.
4. Put a dollar value on each stage in your weekly list (pets in stage x ticket) so the 20 minutes feels like what it is: the highest-paid admin work in the shop.
5. Re-run the model at 90 days with real numbers and compare with a holdout group if you kept one.
