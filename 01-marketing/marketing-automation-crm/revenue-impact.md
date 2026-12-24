---
title: Marketing Automation and CRM — Revenue Impact
domain: marketing
type: marketing-automation-crm
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [../customer-lifetime-value-unit-economics/standard-assumptions.md, ./metrics.md, ./benchmarks.md, ./playbook.md, ./automation-map.md, ./lead-pipeline.md, ./booking-software-as-crm.md, ../email-sms-marketing/revenue-impact.md, ../booking-funnel/revenue-impact.md, ../lapsed-customer-reactivation/revenue-impact.md, ../retention-loyalty-memberships/revenue-impact.md, ../reviews-reputation/revenue-impact.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact

**Everything here is a hypothetical model.** No study has measured what a CRM or automation earns a grooming business ([benchmarks.md](./benchmarks.md)).

**The short answer.** Clean data and automations matter because rebooking, win-back and reminders do not run without them. Those gains are already counted in other files. What this layer adds *on its own* is small: in the first calendar year, between **about -$700 and +$2,400** for a commission salon, with about **$500** in the middle case, after costs and time.

An earlier version of this page showed $11,000 to $43,000 a year. That was revenue before groomer pay, and most of it repeated gains modeled elsewhere.

## Which file owns which gain

Count each gain once, in the file that owns it.

| Gain | Modeled in | Counted here? |
|---|---|---|
| Due-date rebook prompt, openings list, welcome and second-visit flow, add-on messages | [email-sms-marketing](../email-sms-marketing/revenue-impact.md) | No |
| Rebooking at checkout, lower churn, memberships | [retention-loyalty-memberships](../retention-loyalty-memberships/revenue-impact.md) | No |
| Overdue sequence and one-time win-back campaign | [lapsed-customer-reactivation](../lapsed-customer-reactivation/revenue-impact.md) | No |
| Reminders, confirmations, deposits, waitlist refills, missed-call text-back, faster replies, shorter online booking | [booking-funnel](../booking-funnel/revenue-impact.md) | No |
| More reviews | [reviews-reputation](../reviews-reputation/revenue-impact.md) | No |
| **Following up inquiries that got an answer and did not book** | This file. [05's follow-up model](../../05-lead-conversion/general/follow-up-cadences/revenue-impact.md) covers the same gain in more depth; use one, not both | **Yes** |
| **Hours saved, less hours of upkeep** | This file | **Yes** |

The sibling models also overlap with each other. The email and retention files both move the same clients to shorter cycles, so do not add them either.

### Where clean data shows up

Clean data has no separate dollar line. It raises the *reach* number inside another model. The email model assumes marketing texts reach 65% of clients. Each 10 points more is worth about 6.6 extra visits, or **$222 of contribution a year**, in its 600-client salon: 168 clients x 10% x (50% - 20%) x 1.3 visits x $33.89. Change the 65% there; do not add the $222 here.

## The model shop

The salon from the [booking-funnel model](../booking-funnel/revenue-impact.md): two groomers on 50% commission, 50 new inquiries a month, some open slots. Client values come from the [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md).

| Input | Value | Basis |
|---|---|---|
| Inquiries answered but not booked, after the booking-funnel fixes | about 12 a month | That model's booking rates |
| Of those, worth a follow-up (no clear "no", a dog you accept, and they agreed to it) | 6 a month, 72 a year | Assumption |
| Would come back without a follow-up | 3% | Assumption, as in 05 |
| Come back with a follow-up | 5% / 15% / 25% | 15% is 05's base case, taken from one phone call at dental offices. No grooming figure exists |
| Booked clients who show up | 88% | Assumption |
| Contribution per kept new client | $146 in their first 12 months; $90 by December 31 on average | After groomer pay, payroll tax, supplies and card fees |

## Gain 1: follow up the unbooked

| Case | Extra bookings a year | Extra kept clients | Revenue, their first 12 months | Contribution, their first 12 months | Contribution by December 31 |
|---|---|---|---|---|---|
| Low (5%) | 1.4 | 1.3 | $463 | $185 | $114 |
| Middle (15%) | 8.6 | 7.6 | $2,779 | $1,110 | $684 |
| High (25%) | 15.8 | 13.9 | $5,095 | $2,035 | $1,255 |

The people who would have come anyway are already taken out. **With no open slots, set this line to zero.** The middle case needs about 33 visits over the clients' first 12 months.

## Gain 2: hours saved, less upkeep

Automated confirmations, reminders and review requests replace manual texting. The system also needs work: testing, fixing bad numbers, answering replies. Count the difference.

| Case | Saved | Upkeep | Net a week | Value at $17 an hour, 50 weeks |
|---|---|---|---|---|
| Low | 1 h | 1.5 h | -0.5 h | -$425 |
| Middle | 2 h | 1.5 h | 0.5 h | $425 |
| High | 3.5 h | 1.5 h | 2 h | $1,700 |

All hours are assumptions. This is time, not cash, unless you pay someone less or groom another dog. An owner who fills the time with a groom keeps about $79.64 of an $85 ticket before paying themselves. Count the time or the groom, never both.

## First calendar year

| | Low | Middle | High |
|---|---|---|---|
| Follow-up contribution | $114 | $684 | $1,255 |
| Net time | -$425 | $425 | $1,700 |
| Setup: 12 hours of owner time at $30 | -$360 | -$360 | -$360 |
| [Zapier Professional](https://zapier.com/pricing), if the free tier is too small | $0 | -$240 | -$240 |
| **Left over** | **-$671** | **$509** | **$2,355** |

This is contribution after costs, before rent, other fixed costs and tax. Setup drops out in year two. In the low case, a paper log and the reminders you already pay for are enough.

## Does a higher software plan pay?

The upgrade buys the rebook prompt and review requests, so test it against *those* gains. Use what you keep per extra groom, not the ticket.

| Price step (MoeGo salon, [list prices](https://www.moego.pet/pricing?companyType=1), December 24, 2026) | Commission salon, $33.89 a groom | Owner who grooms, $79.64 a groom |
|---|---|---|
| Growth to Ultimate, +$90 a month | 2.7 extra grooms a month | 1.1 |
| Basic to Ultimate, +$160 a month | 4.7 | 2.0 |

*Extra* means grooms that would not have happened. A regular who books through the prompt instead of calling does not count. If the booking-funnel or email model already includes this software cost, leave it out here.

## By business type

Middle case, follow-up line only, over the new clients' first 12 months.

| | Follow-ups a month | Extra kept clients a year | Contribution | After paying the owner a wage |
|---|---|---|---|---|
| Home-based solo | 1.5 | 1.9 | $606 | $186 |
| Mobile, one van | 3 | 3.8 | $2,041 | $863 |
| Salon | 6 | 7.6 | $1,110 | $1,110 |
| Chain, per location | 8 | 10.1 | $1,308 | $1,308 |

Follow-up counts are assumptions.

## The cost of doing it badly

One text without consent can cost [$500 to $1,500](../legal-compliance/tcpa-sms-and-calls.md) in a US federal claim, more than the middle case earns in a year. A reminder for a dog that has died can lose a household for good. Set up the [stop rules](./automation-map.md#hard-stop-when-a-pet-has-died) before any message goes out.

## Your own version

```
A. Inquiries a month answered but not booked           ____
B. Share worth a follow-up (try 50%)                   ____%
C. Extra share who book (try 12 points)                ____%
D. Contribution per booked new client                  $____   (example $128)
E. Follow-up gain a year = A x B x C x D x 12          $____   (zero if you are full)
F. Net hours a week x 50 x hourly value                $____
G. Setup hours x hourly value + new software a year    $____
H. Result = E + F - G                                  $____
```

D counts a client's first 12 months, so H comes out higher than the calendar-year table.

## How a groomer makes money with this

- **Expect the money in the other files.** Fix the data, then collect through [rebooking](../retention-loyalty-memberships/rebooking-systems.md), [reminders](../booking-funnel/reminders-and-confirmations.md) and [win-back](../lapsed-customer-reactivation/win-back-sequences.md).
- **If you have open slots, start the lead list this week.** It costs nothing and is the only new-client gain on this page.
- **If you are full, skip the follow-ups.** Use the system to save time and to plan a [price increase](../offers-pricing-psychology/price-increase-playbook.md).
- **Do not buy a plan on the ticket price.** Divide the extra monthly cost by what you keep per groom.
- **Write down today's numbers.** Compare after 60 and 180 days with the same weeks a year earlier ([metrics.md](./metrics.md)).
