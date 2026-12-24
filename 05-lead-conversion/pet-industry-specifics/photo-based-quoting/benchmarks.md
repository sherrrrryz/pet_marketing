---
title: Photo-based quoting — benchmarks, measurement and dollar math
domain: lead-conversion
layer: pet-industry-specifics
type: photo-based-quoting
angle: benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [playbook.md, fundamentals.md, ../grooming-funnel-benchmarks/benchmark-table.md, ../groomer-dollar-math/value-of-a-lead.md, ../grooming-price-ranges-that-convert/fundamentals.md, ../grooming-price-ranges-that-convert/range-construction.md]
builds_on: [../../general/text-and-sms-conversion/benchmarks.md, ../../general/pricing-disclosure-and-quotes/ranges-and-starting-at.md, ../../general/funnel-metrics-and-benchmarks/metric-definitions.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Benchmarks for photo-based quoting

## What published data exists

Very little, and it is better to say so than to borrow numbers.

- **No published benchmark was found** for photo-quote reply rates, photo-quote booking rates or photo-quote accuracy in grooming. Searches of trade press (Groomer to Groomer, PETS+), vendor help centers (MoeGo, DaySmart Pet, Gingr, Pawfinity, Groomsoft, PetLinx) and consumer cost guides in December 2026 returned practice descriptions, not measurements. Searches for Reddit and groomer-forum threads on the topic returned nothing retrievable.
- **Evidence that the practice is established:** a Colorado shop's marketplace profile tells customers to text a pet photo for a free quote ([Faux Paws Pet Grooming, Thumbtack](https://www.thumbtack.com/co/fountain/dog-grooming/faux-paws-pet-grooming/service/375033737336127490)); MoeGo provides a pet-image question in online booking and intake ([MoeGo help](https://help.moego.pet/en/articles/12642776-online-booking-questions-setting)); DaySmart Pet stores client photos including pictures of what the client wants ([DaySmart Pet](https://help.daysmartpet.com/en/articles/9312213-quick-start-guide-for-daysmart-pet)).
- **Price context a photo quote sits in:** national average $95–$160, low $66, high $236 ([Thumbtack, October 2026](https://thumbtack.com/p/dog-grooming-prices)); extra-work rates of $15+ to $30 per 15 minutes on published menus ([The Furologist](https://petitepooch.neocities.org/services), [Thumbtack listing, Granite City IL](https://www.thumbtack.com/il/granite-city/dog-grooming/courtney-h-mobile-pet-stylist/service/388590917653807104)); a reported $100 severe-matting surcharge at one national mobile operator ([ThePricer, September 2026](https://www.thepricer.org/how-much-does-professional-pet-grooming-cost/)).

General text-channel benchmarks are in Layer 1 ([text benchmarks](../../general/text-and-sms-conversion/benchmarks.md)); general funnel definitions in [metric definitions](../../general/funnel-metrics-and-benchmarks/metric-definitions.md). Everything below is a **working target** to be replaced by your own numbers.

## The five numbers to track

| Metric | Definition | Starting target `(unsourced estimate)` |
|---|---|---|
| Photo request rate | Photo requests sent ÷ eligible text and DM inquiries (coat-type dogs, new clients) | 90%+ |
| Photo reply rate | Leads who send at least one usable photo ÷ photo requests sent | 55–70% |
| Time to quote | Minutes from photo received to narrowed range sent | Under 15 in opening hours; under 60 worst case (within 2 hours if you groom alone) |
| Photo-quote booking rate | Bookings ÷ photo quotes sent | 55–65%, against 35–45% for a range with no photo |
| Photo-quote accuracy | New dogs whose final price landed inside the narrowed photo range ÷ photo-quoted dogs groomed | 85%+ |

Two supporting numbers: **exception catch rate** (matted-coat cases identified before the appointment ÷ all matted-coat cases among new dogs; aim for two-thirds or more) and **slot overrun** (new-dog appointments running more than 20 minutes over their booked length; should fall once you book from photos).

The booking-rate gap between photo and no-photo leads will flatter the method, because owners who bother to send photos are more motivated to begin with. Treat it as a signal of intent as much as an effect of the photo.

## How to measure with no special software

A tally sheet or a shared spreadsheet, one row per new inquiry:

```
Date | Channel | Dog | Photo asked? | Photo sent? | Min to quote | Range quoted | Booked? | Final $ | In range? | Booked min | Actual min
```

Fill the first eight columns when the conversation ends and the last four after the groom. Thirty rows is enough to see problems; a hundred is enough to trust the rates. With small numbers, look at counts before percentages ([small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md)).

## Dollar math: a mid-market salon

Assumptions `(unsourced estimates)`:

- 40 new inquiries a month; 24 arrive by text or DM for coat-type dogs.
- Without photos: all 24 get a standard range; 40% book = 9.6 bookings.
- With photos: 60% send photos (14.4 leads), of whom 60% book = 8.64; the other 9.6 leads get the standard range and 35% book = 3.36. Total 12.0 bookings.
- Average first ticket for these coat-type dogs $120. With the [canonical salon rates](../groomer-dollar-math/model-salon.md) (88% show, 55% stay, 7 visits), a booked one is worth 0.88 × $120 × 4.3 = $454 of year-one revenue.
- Each photo quote takes 3 minutes of staff time.

Arithmetic:

- Extra bookings: 12.0 − 9.6 = **2.4 a month**.
- First-visit revenue from them: 2.4 × 88% × $120 = **$253 a month**.
- Year-one revenue, first visits included: 2.4 × $454 = **$1,090 from each month of inquiries**, about $13,100 from a year of them.
- Time cost: 14.4 photo quotes × 3 minutes = 43 minutes a month.

Then the pricing side:

- Of 12 new coat-type dogs, suppose 1 in 4 (3 dogs) needs extra work. Without photos, all 3 are discovered at the door; with a quote set at a standard slot, each overruns by about 40 minutes and pushes the day. With photos, 2 of the 3 are identified in advance, quoted in the upper range and booked with the right slot.
- Value of two correctly booked dogs: 2 × 40 minutes = 80 minutes of schedule no longer lost to overruns. At $70 per groomer-hour that is about **$93 a month** of capacity, plus two difficult conversations moved from the pick-up counter to a calm text.

Total: roughly $350 a month in first visits and recovered capacity. Counting repeat visits in year one, about $1,180. The booking part is sales, not profit: at a 42% margin, about $460 of the $1,090 is left. The work is under an hour. If your real booking-rate gap is half the assumed one, halve the first figures; the method still pays.

## Dollar math: a mobile groomer

Assumptions `(unsourced estimates)`: target $120 per working hour including drive time; 10 new clients a month; without photos, one visit a month is a mismatch at the door (severely matted, far larger than described, or unsafe) costing 30 minutes of driving each way plus 30 minutes on site, 1.5 hours in all, sometimes with no payment.

- Cost of one wasted visit: 1.5 × $120 = **$180**, plus the unfilled slot.
- If photo screening prevents two of every three such visits: 0.67 × $180 ≈ **$120 a month**, about $1,450 a year, before any booking-rate gain.
- If photo quotes also lift new-client bookings by one a month at a $130 ticket, the [canonical mobile rates](../groomer-dollar-math/model-mobile.md) give 95% × $130 × (1 + 0.70 × 7) = **$729 of year-one revenue from each month of leads**.

## Reading your results

| You see | Likely cause | Fix |
|---|---|---|
| Photo reply rate under 40% | Request too long, too many photos demanded, or sent with no price | Use the minimal request; give the standard range with it ([photo-request scripts](photo-request-scripts.md)) |
| Good reply rate, low booking rate | Slow quotes, or quotes without two times | Tighten time to quote; follow every quote with the bite, health, age and vaccine questions, then times |
| Accuracy under 80% | Skipping the parted-coat photo; narrowing too far | Ask for photo 2; widen the narrowed range slightly ([range construction](../grooming-price-ranges-that-convert/range-construction.md)) |
| Misses cluster on one breed | Coat density or size is misjudged from photos | Add a weight question for that breed; adjust that row |
| Exceptions still found at the door | Top-coat photos only; old photos | Add "taken this week?"; keep the door check ([limits and disclaimers](limits-and-disclaimers.md)) |
| Staff not asking | Friction | Saved replies on every device; photo request rate on the weekly scorecard |

## Where these numbers go

Add photo request rate, photo-quote booking rate and accuracy to your grooming funnel scorecard ([grooming funnel benchmarks](../grooming-funnel-benchmarks/benchmark-table.md)). The value-per-lead figures used above are developed in [value of a lead](../groomer-dollar-math/value-of-a-lead.md).

## How a groomer makes money with this

1. Start the tally sheet today; without it, none of the targets above can be checked.
2. After 30 rows, compare booking rate with and without photos and compute accuracy.
3. Redo the dollar math with your own inquiry count, ticket and booking rates.
4. Fix the weakest of the five numbers first, using the diagnosis table.
5. Share accuracy with your groomers monthly; they are the ones who can say what the photos missed.
