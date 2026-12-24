---
title: Booking Funnel Revenue Impact Estimate
domain: marketing
type: booking-funnel
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./benchmarks.md, ./metrics.md, ./funnel-map-and-leak-audit.md, ./examples.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/contribution-margin.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../customer-lifetime-value-unit-economics/worked-models.md, ../growth-strategy-frameworks/growth-levers-equation.md, ../marketing-budgeting-planning/roi-and-payback-rules.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Booking Funnel Revenue Impact Estimate

A model you can re-run with your own numbers. The shop is **hypothetical**. Every figure is labelled as revenue or as **owner contribution**, meaning what is left after groomer pay, supplies and card fees but before rent.

## The model shop

A two-groomer salon with some open slots.

| Input | Value | Basis |
|---|---|---|
| Average ticket | $85 | Assumption. Advertised full grooms run from a $65.50 median for small dogs to $95 for large ([price comparison](../../08-industry-data/prices-and-inflation/grooming-price-comparison.md)) |
| Capacity | 320 slots a month | Assumption: 2 groomers x 8 dogs x 20 days |
| Scheduled | 280 a month, so 40 slots are open | Assumption |
| New-client inquiries | 50 a month: 30 calls, 14 online booking starts, 6 texts or DMs | Assumption |
| Value of a **kept** new client, year one | $365.50 revenue | [Standard assumptions](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/standard-assumptions.md): 55% become regulars at 7 visits in the first year |
| Owner contribution, commission groomer | 42% of the ticket, $35.70 a groom | Same source |
| Owner contribution, slot already paid for | about $80 a groom | $85 less about $5 of supplies and fees. Use it if you groom yourself or pay by the hour whether or not the dog comes |
| Lost slots (no-shows plus late cancels) | 6%, about 17 a month | **Placeholder. Put in your own rate** |

**Why 6%, and why you must replace it.** Nobody has published a measured no-show rate for grooming. The "8-15% without systems" figure repeated across the trade is [a vendor's estimate, no data shown](https://www.moego.pet/blog/reduce-no-shows-pet-grooming), and that page's own three example shops work out at about 3.5% to 6% (my arithmetic, assuming 26 working days). Hair, nail and barber businesses on one large platform recorded 1% to 4% no-shows in 2025, before late cancels ([Zenoti](https://www.zenoti.com/thecheckin/no-show-revenue-calculator)). Count your last 200 appointments.

## Baseline funnel (new clients, per month)

| Step | Calls | Online | Text/DM | Total |
|---|---|---|---|---|
| Inquiries | 30 | 14 | 6 | 50 |
| Reached | 18.4 (15.9 answered at 53%, plus 18% of the 14.1 missed who call again) | 14 | 6 | |
| Booked | 11.1 (60%) | 6.3 (45%) | 2.4 (40%) | **19.8** |
| Kept (88%) | | | | **17.4** |

The 53% answer rate and the 18% who call again are from [Quo's call data](https://www.quo.com/blog/business-call-answer-rate/), which covers all inbound calls to its customers, not new clients of groomers. The other rates are assumptions.

## Part A: more new clients (needs open slots)

| Lever | Change (all assumed) | Extra kept first visits a month |
|---|---|---|
| 1. Missed-call text-back | 40% of the 11.6 callers never reached reply, and 60% of those book | 2.4 |
| 2. Faster text and DM replies | Booking rate 40% to 55% on 6 inquiries | 0.8 |
| 3. Shorter online booking | Completion 45% to 60% on 14 starts | 1.8 |
| **Total** | | **about 5** |

- **Year-one revenue from each month's five clients:** 5.08 x $365.50 = about $1,860. That already includes the first visit, so do not add it again.
- **Owner contribution:** 42% of that, about **$780**, earned over the following twelve months.
- **Capacity check:** a year of this adds about 22 visits a month by month twelve, and the shop has 40 open. It fits. In a full shop the same five clients are worth close to nothing unless you raise prices or add a groomer.
- **Overlap:** some people who abandon online booking then call, so levers 1 and 3 partly count the same person.

## Part B: fewer empty slots (works in any shop)

Each step acts on what the step before it left. Starting point: 16.8 lost slots a month.

| Lever | Working | Slots a month | Revenue | Owner contribution: commission groomer | Owner contribution: slot already paid for |
|---|---|---|---|---|---|
| 4a. Text reminders, **if you send none now** | 25% fewer, the no-show reduction pooled in a review of clinic trials ([BMJ Open 2016](https://bmjopen.bmj.com/content/6/10/e012116.full)) | 4.2 | $357 | $150 | $336 |
| 4b. Reply-to-confirm, plus deposits for new clients | A further 20% (assumed; no controlled test exists) | 2.5 | $214 | $90 | $202 |
| 5. Waitlist refill | See below | 2.2 | $188 | $79 | $177 |
| **Total** | | **8.9** | **$759** | **$319** | **$714** |

**Lever 5 working.** 12 early cancellations a month, refill rate up from 20% to 40%, is 2.4 slots. Half of the 10.1 slots still lost come with some notice, and refilling 40% of those is 2.0. Half of these 4.4 fills are a regular moving forward from a later date, which only shifts revenue, so count 2.2. In a full shop that also refills the vacated date, count more.

**Lever 6, fees kept.** Suppose 2.5 of the remaining no-shows are chargeable at $42.50: about $105 a month. The fee should not exceed your real loss, and a forfeited deposit counts toward it: [deposits, cancellation fees and unclaimed property](../legal-compliance/deposits-cancellation-fees-and-unclaimed-property.md).

## Summary for the first calendar year

Clients won in December have had one visit by year end, so repeat visits are counted at half.

| | Commission groomers | Slots already paid for (hourly, or you groom) |
|---|---|---|
| Part A, owner contribution | $5,770 | $12,930 |
| Part B, owner contribution | $3,825 | $8,570 |
| Fees kept | $1,275 | $1,275 |
| **Total if every assumption holds** | **$10,870** | **$22,775** |
| Plan on half | $5,435 | $11,390 |
| Less tools, about $100 a month extra | -$1,200 | -$1,200 |
| Less 30 minutes a day of someone's time, 120 hours at $17 | -$2,040 | -$2,040 |
| **Planning figure, before tax** | **about $2,200** | **about $8,150** |

Read this as three separate findings:

1. **How you pay groomers changes the answer nearly fourfold.** On commission, most of the recovered ticket goes to the groomer. They gain too, which helps you keep them.
2. **The new-client levers depend on open slots.** If you are full, only Part B and fees apply: about $5,100 a year on commission, half of that as a plan. That does not cover the tools and time above. Use the features you already pay for and put your effort into price.
3. **Reminders you already send are not a new gain.** Set lever 4a to zero if they are on.

## Cost side

| Item | Monthly cost guide |
|---|---|
| Step from a basic to a mid plan (waitlist, abandoned-booking list) | $70 on MoeGo salon, $79 to $149 ([tools-and-vendors.md](./tools-and-vendors.md)) |
| Business phone with automatic replies to missed calls | $19 to $33 a user on [Quo](https://www.quo.com/pricing) |
| Card processing on deposits and fees | Normal online rate, higher than in person |
| Time: message blocks, calls to the unconfirmed, waitlist texts | 30 minutes a day |

## By business type (hypothetical)

Lost slots cut by two points, for example from 6% to 4%. No new clients counted.

| Type | Volume and ticket | Slots saved | Revenue a month | Owner contribution a month |
|---|---|---|---|---|
| Home-based solo | 70 x $75 | 1.4 | $105 | about $98 (your own labour not deducted) |
| Salon, 2 commission groomers | 280 x $85 | 5.6 | $476 | about $200 |
| Mobile, 1 van, owner-operated | 110 x $107 | 2.2 | $235 | about $205 at an 87% margin, plus drive time |
| 3 locations, commission | 1,800 x $90 | 36 | $3,240 | about $1,300 at 40% |

## Your own calculator

```
A. Appointments scheduled a month             = ____
B. Average ticket before tip                  = $____
M. Your share of one more groom               = ____%   (42% if groomers are on commission;
                                                          about 94% if the slot is already paid for)
C. Current lost-slot rate (count it)          = ____%
D. Target lost-slot rate                      = ____%
   Kept-slot gain = A x (C - D) x B x M       = $____ a month

E. New-client calls missed and never reached  = ____ a month
F. Share who reply to a text-back (try 40%)   = ____%
G. Booking rate once reached (try 60%)        = ____%
H. Year-one revenue per BOOKED new client     = $____   (canonical $322; includes the first visit)
   Text-back gain = E x F x G x H x M         = $____ per month's callers, earned over a year
   Set this to zero if you have no open slots.

J. Early cancellations a month                = ____
K. Extra share refilled (try 20 points)       = ____%
   Refill gain = J x K x B x M x 50%          = $____ a month
```

Halve the total for planning, then compare it with tool and time costs using your payback rule ([roi-and-payback-rules](../marketing-budgeting-planning/roi-and-payback-rules.md)).

## Where this sits among growth levers

In the equation *revenue = clients x visits per client x ticket* ([growth-levers-equation](../growth-strategy-frameworks/growth-levers-equation.md)), the funnel raises **clients** and **visits actually delivered** without touching price. A better funnel also makes each dollar of [SEO](../local-seo-google-business-profile/), [ads](../paid-search/) and [referral](../referrals-word-of-mouth/) effort go further, as long as there are slots to sell. Do not count that as a separate gain: it is Part A seen from another side.

## How a groomer makes money with this

- **Count first.** Go through your last 200 appointments and mark no-shows and late cancels. Your rate replaces the 6% above, and at 2% most of Part B disappears.
- **Pick the right column.** Commission shops judge a fix by $35.70 a slot, owner-groomers by about $80.
- **Check for open slots before chasing new clients.** If you are booked solid, skip Part A and move to a price rise ([price-increase-playbook](../offers-pricing-psychology/price-increase-playbook.md)).
- **Turn on free features first.** Reminders, reply-to-confirm and the voicemail greeting cost nothing extra on most systems.
- **Plan on half, measure for 90 days, then update the sheet.**
