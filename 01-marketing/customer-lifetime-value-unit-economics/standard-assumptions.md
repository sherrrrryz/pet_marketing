---
title: Standard Assumptions: The Reference Example Salon
domain: marketing
type: customer-lifetime-value-unit-economics
angle: standard-assumptions
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [worked-models.md, model-spreadsheet.csv.md, sensitivity-and-scenarios.md, clv-calculation.md, contribution-margin.md, ../marketing-analytics-attribution/revenue-impact.md, ../../05-lead-conversion/general/funnel-metrics-and-benchmarks/standard-assumptions.md, ../../02-pet-grooming/unit-economics/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Standard assumptions: the example salon

One made-up salon is used for dollar examples across `01-marketing/`, so that figures in different files can be compared.

**These are assumptions, not benchmarks.** They were chosen to be plausible and easy to check. No published source measures how many grooming clients become regulars. Never quote them as industry data. Use your own numbers for any real decision.

## The numbers to borrow

| Line | Value | Type of dollar |
|---|---|---|
| Average ticket, before tip | **$85** | Revenue |
| Kept new clients who become regulars | **55%** | |
| A regular's visits in the first 12 months, first visit included | **7** | |
| First-year revenue per kept new client | **$365.50** = $85 × (1 + 0.55 × 6) | Revenue |
| Contribution per visit, groomer on 50% commission | **$33.89** (39.9% of ticket) | Contribution |
| First-year contribution per kept new client | **$146** = $33.89 × 4.3 visits | Contribution |
| Regulars who stay from one year to the next | 75% | |
| Lifetime contribution, one regular | $949 | Contribution |
| Lifetime contribution, one new client | **$537** | Contribution |
| Most to pay for a new client while slots are open | **$90** | Cost ceiling |

"Contribution" is what is left after the costs that visit caused. It is not profit: rent and other fixed costs still come out of it.

**Why the first-year formula has a 6 in it.** Everyone kept gives you one visit. The 55% who become regulars give you six more. The average is 1 + 0.55 × 6 = 4.3 visits.

## Where $33.89 comes from

| | Amount | Basis |
|---|---|---|
| Ticket | $85.00 | Assumption. Advertised medians are $65.50 for a small dog and $95 for a large one ([Groomer Locator, Dec 2026](../../08-industry-data/prices-and-inflation/groomer-locator-prices.md)) |
| Groomer commission, 50% | −$42.50 | The most common offer in [job ads](../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md); no survey exists |
| Employer payroll tax, 7.65% of that | −$3.25 | 6.2% Social Security + 1.45% Medicare ([IRS](https://www.irs.gov/taxtopics/tc751)) |
| Supplies | −$3.00 | Unsourced estimate |
| Card fee, 2.6% + 15¢ | −$2.36 | [Square](https://squareup.com/us/en/payments/our-fees), tapped card, free plan |
| **Contribution** | **$33.89** | |

It leaves out payroll tax on tips, state unemployment tax and workers' compensation. At a fuller 12% load on wages it is $32.04.

### Why 05-lead-conversion shows 42%

[05's standard assumptions](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/standard-assumptions.md) use the same ticket, 55% and 7 visits, so the $365.50 matches. Its margin is rounded: 50% groomer pay plus 8% supplies and card fees leaves 42%, or $35.70. This page adds payroll tax (3.8% of ticket) and uses slightly lower supplies and card fees (6.3%), which leaves 39.9%. The gap is $1.81 a visit, or $8 on a first-year client ($154 against $146). Neither is wrong. **Inside `01-marketing/`, use $33.89.**

## Kept, booked or lead?

A *kept* client had a dog groomed and paid. A *booked* client may still not show up.

| Unit | First-year revenue | First-year contribution |
|---|---|---|
| Kept new client | $365.50 | $146 |
| Booked new client, at 88% show rate (assumption) | $322 | $128 |

Say which one you mean. Count acquisition cost per kept client. If you start from bookings, use the lower row, and do not take no-shows off twice.

## A client gained in June is not worth a full year by December

$365.50 is earned over the client's own first 12 months. A calendar year cuts that short. With visits spread evenly (about every 7½ weeks), this is what one kept client brings by December 31:

| First visit at the start of | Follow-up visits a regular fits in | Revenue by Dec 31 | Contribution by Dec 31 |
|---|---|---|---|
| January | 6 | $365.50 | $146 |
| March | 5 | $319 | $127 |
| June | 4 | $272 | $108 |
| July | 3 | $225 | $90 |
| September | 2 | $179 | $71 |
| October | 1 | $132 | $53 |
| December | 0 | $85 | $34 |
| **Average, clients arriving evenly all year** | **3** | **$225** | **$90** |

**Example.** Ads bring 10 kept clients a month, 120 in the year. Revenue inside that year is 120 × $225 = $27,000, not 120 × $365.50 = $43,860. The other $16,860 arrives next year.

- "What is this client worth?" Use $365.50.
- "What will this add to this year's sales?" Use $225, or the row for your start month.

## Variants

Same method, different inputs. All are assumptions unless linked.

| | Reference salon | Mobile van, owner-run | Home-based, owner-run | Chain location |
|---|---|---|---|---|
| Ticket | $85 | **$107** | $70 | $82 |
| Become regulars | 55% | 70% | 65% | 50% |
| First-year visits, regular | 7 | 8 | 7 | 6.5 |
| First-year revenue, kept client | $365.50 | $631.30 | $343 | $307.50 |
| Contribution per visit | $33.89 | $90.95 | $65.03 | $34.51 |
| Same, after paying the owner a wage | $33.89 | **$38.45** | **$20.03** | $34.51 |
| First-year contribution, kept client | $146 | $537 | $319 | $129 |
| Same, after owner's wage | $146 | $227 | $98 | $129 |
| Yearly retention of regulars | 75% | 80% | 80% | 70% |

The share-of-regulars, visits and retention figures match [05's four models](../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/value-of-a-lead.md).

**Mobile.** $107 is the average price per pet reported by 354 mobile groomers in a [2023 survey](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md). A higher ticket is reasonable if you say why: prices have risen since 2023, many stops have two pets, or your area is expensive. 02 and 05 use $125 for a well-priced van. Do not use $130 as a survey average; its publisher shows no basis for it. The owner's wage here is 1.5 hours a stop, drive included, at $35.

**Home-based.** The owner's wage is 1.5 hours at $30.

**Solo salon owner, no staff.** Cash contribution is $85 − $3 − $2.36 = **$79.64** a visit, because no commission leaves the business. Use it to decide whether to fill an empty hour. To judge whether the business is worth your time, charge yourself what a replacement would cost and use $33.89.

**Hourly groomers.** The wage is paid whether or not the table is full, so there are two right answers. Assume $24.20 an hour, the average in [job ads](../../08-industry-data/wages-and-labor/indeed-pet-groomer-pay.md), plus 7.65% tax, over an 8-hour day ($208):

| Question | Contribution per groom |
|---|---|
| One more dog in a slot that would be empty | **$79.64**; the groomer is already paid |
| Average, 6 dogs a day | $44.90 (labor $34.74 a dog) |
| Average, 4.8 dogs a day (80% full) | $36.22 (labor $43.42 a dog) |

An empty slot costs an hourly shop more than twice what it costs a commission shop ($79.64 against $33.89). Filling gaps matters more there. For yearly planning use the average, not $79.64.

## Fill in your own

| Line | Input | Example | Yours | Where to find it |
|---|---|---|---|---|
| T | Average ticket before tip | $85 | ____ | Sales report ÷ completed grooms |
| p | Kept new clients who become regulars | 55% | ____ | New clients from 6 to 18 months ago with 3 or more visits ÷ all of them |
| V | First-year visits for a regular, first included | 7 | ____ | Visit history |
| S | First appointments kept | 88% | ____ | Appointment export |
| C | Contribution per visit | $33.89 | ____ | [Contribution margin](contribution-margin.md) |
| n | Average visits = 1 + p × (V − 1) | 4.3 | ____ | |
| | First-year revenue, kept = T × n | $365.50 | ____ | |
| | First-year contribution, kept = C × n | $146 | ____ | |
| | First-year contribution, booked = S × C × n | $128 | ____ | |

The [spreadsheet version](model-spreadsheet.csv.md) does this for you and adds lifetime value.

## When a file may use different numbers

A model may differ when it has a reason, states it next to the number, and says how far the result moves. Good reasons:

- **A different business type.** Use the variants above.
- **A different client group.** Coupon clients return less; referred clients may return more; doodles come more often.
- **A different question.** One empty slot, one calendar year, or five years.
- **A real, sourced local figure**, or a deliberately cautious case.

Not good reasons: a rounder number, or a result that looks better.

**To rescale a revenue figure from another file:** multiply by your first-year value ÷ theirs. A model built on $410 per client becomes × 365.50 ÷ 410 = 0.89.

**Checks before you publish or act on a number**

1. Is it revenue or contribution?
2. Is groomer pay taken off, including on price increases? At 50% commission the salon keeps about 44¢ of each extra $1.
3. Is the first visit counted once?
4. Are there open slots? A full shop gains nothing from an extra client at today's prices ([capacity economics](capacity-and-utilization-economics.md)).
5. Do two gains use the same slots or the same clients? Then do not add them.

## How a groomer makes money with this

- Fill in the table this week. It takes about 30 minutes with one appointment export.
- Write your first-year contribution per kept client on the wall. It is the most you should pay for a client and still break even within a year. The $90 ceiling is lower because it asks for the money back in six months.
- When a salesperson says a client is worth thousands, ask whether that is revenue or contribution, and over how many years.
- For this year's budget, use the calendar-year row for the month your campaign starts.
