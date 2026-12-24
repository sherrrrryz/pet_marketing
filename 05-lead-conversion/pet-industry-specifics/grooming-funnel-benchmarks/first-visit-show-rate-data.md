---
title: First-visit show rate — how to measure it, what sample you need, and the nearest data
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-benchmarks
angle: first-visit-show-rate-data
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmark-table.md, measuring-in-grooming-software.md, wait-time-vs-conversion-data.md, ../grooming-booking-policies-at-first-contact/deposit-for-new-clients.md, ../grooming-booking-policies-at-first-contact/data-and-math.md, ../../../02-pet-grooming/no-shows-deposits/benchmarks.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/show-rate.md, ../../general/booked-to-show-conversion/no-show-data.md, ../../general/booked-to-show-conversion/confirmation-and-reminder-sequence.md]
sourcing: mixed
last_updated: 2026-12-24
---

# First-visit show rate

**No published source reports a show rate for first-time grooming clients.** Vendors quote no-show ranges for all appointments, without a sample or a new-client split ([benchmark table](benchmark-table.md)). The 88% in the salon model is an `(unsourced estimate)`. The general method is in Layer 1 [show rate](../../general/funnel-metrics-and-benchmarks/show-rate.md), and the reminder trials are in [no-show data](../../general/booked-to-show-conversion/no-show-data.md). This file covers the grooming definition, the tally and how to read a small sample.

## Define it before you count

A first appointment can end six ways. Decide now where each goes.

| Outcome | Code | Counts as |
|---|---|---|
| Groomed | K | Kept |
| Arrived, but declined or sent home (matting, behavior, no rabies proof) | A | **Kept for show rate**; also log as "not groomed" |
| No-show, no word | NS | Lost |
| Cancelled inside your notice window (48 hours; 72 in holiday weeks) | LC | Lost |
| Cancelled earlier | EC | Leave out of show rate; report separately |
| Moved to another date | R | Leave out; count the new date when it comes |

**Show rate = (K + A) ÷ (K + A + NS + LC)**

Code A is the grooming twist. The owner did turn up, so reminders and deposits did their job. The failure was in intake. Mixing the two leads you to tighten the deposit when you should have asked about mats.

Also report **booked-to-kept** = K ÷ all first bookings, including early cancellations. It is the lower number and the one that pays.

"First appointment" means the household's first. A regular's new puppy is not a first visit.

## The tally

From your appointment export, or by hand, one line per first booking:

```
Booked on | Appt date | Days ahead | How booked (phone/text/online/Google) |
Source | Card held? Y/N | Confirmed? Y/N | Outcome K/A/NS/LC/EC/R | Refilled? Y/N
```

"Days ahead" and "card held" matter most. They are the two factors you can change. If your software shows cancelled bookings as deleted, start a manual list today; past data will look better than it was.

## How many first visits you need

| First bookings | If you see 88% | The true rate is probably between |
|---|---|---|
| 25 | 22 kept | 70% and 96% |
| 50 | 44 kept | 76% and 94% |
| 100 | 88 kept | 80% and 93% |
| 200 | 176 kept | 83% and 92% |

(95% intervals.) **Fifty is the minimum for a number you would write down, and 100 for one you would act on.** A solo groomer with 10 first visits a month should pool a whole year and not look at months.

Three honest cautions:

- **A perfect month proves little.** With 0 no-shows in 20 bookings, the true rate could still be as high as 14%. With 0 in 30, 10%.
- **Comparing two policies takes more.** To detect 88% rising to 95% you need about 90 first bookings in each group, even on the relaxed rule in Layer 1 [small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md), and about 245 on the strict one.
- **Count the events, not the rate.** Two no-shows last month and four this month is noise.

## Nearest data, and how far it carries

| Finding | Source | Carries to grooming? |
|---|---|---|
| New patients missed more visits than established ones, and the gap grew with waiting time, especially beyond 36 days. For same-day visits there was only a slight difference | About 25 million US Veterans Health appointments, 2007–2014 ([Healthcare, 2016](https://www.mdpi.com/2227-9032/4/1/15)) | The direction, yes. The size, no: free or low-cost medical care, not a paid appointment |
| Same-day bookings made up 16% of those appointments; a further 14% were booked 2 to 8 days ahead | Same study | Shows its waits were far longer than most groomers' |
| New-patient odds of a no-show higher after adjustment, one clinic | Layer 1 [no-show data](../../general/booked-to-show-conversion/no-show-data.md) | Direction only |
| Veterinary and salon no-show averages, all clients | [02 no-show benchmarks](../../../02-pet-grooming/no-shows-deposits/benchmarks.md) | A rough ceiling for regulars; no first-visit split |

What can be said fairly: first-timers probably miss more than your regulars, and long waits probably make it worse. How much, in grooming, nobody has published.

## A worked reading

**Invented data, six months, one salon: 64 first bookings.**

| Outcome | Count |
|---|---|
| Kept (K) | 52 |
| No-show (NS) | 5 |
| Late cancel (LC) | 4 |
| Early cancel (EC) | 3 |

- Show rate: 52 ÷ (52 + 5 + 4) = 52 ÷ 61 = **85%** (range 74–92%).
- Booked-to-kept: 52 ÷ 64 = 81%.
- Reading: below the 88% default, but the range includes it. This is not proof of a problem.
- Now look at the nine lost visits one at a time. Suppose seven were booked online, more than 10 days ahead, with no card. That pattern is a better guide than the 85%, and it points to one cheap change.

**Compare the losses, not only the rate.** For each lost visit ask: How far ahead was it booked? Was there a card? Did they confirm? Did we get a reason? Nine answers fit on an index card.

## What a point is worth

In the salon model, 41.6 first appointments are booked a month. One point of show rate is 0.416 more kept first visits a month:

- First tickets: 0.416 × $85 × 12 = **$424 a year**
- Year-one revenue: 0.416 × $365.50 × 12 = **$1,825 a year**

Moving from 85% to 90% is worth about $9,100 of year-one revenue a year with open slots. When you are full, a no-show can be refilled from the short-notice list, so its cost falls to the unfilled ones; that is why the tally has a "Refilled?" column.

## Reading your result

| Show rate, 50+ first bookings | Next step |
|---|---|
| 95% or more | Leave it alone. Check that your deposit is not turning people away: kept visits per 100 leads is the test |
| 88–94% | Add a second reminder and a reply-to-confirm ([sequence](../../general/booked-to-show-conversion/confirmation-and-reminder-sequence.md)) |
| 80–87% | Card on file for new clients, on terms they accept in writing; no fixed fee in Quebec ([deposits for new clients](../grooming-booking-policies-at-first-contact/deposit-for-new-clients.md)) |
| Under 80% | Look at one channel or one long wait before changing the policy for everyone |
| Code A above 1 in 20 | Fix intake questions, not reminders |

Bands are `(unsourced estimate)`.

## How a groomer makes money with this

1. Export the last 12 months, keep each household's first appointment only, and code the six outcomes. An hour's work.
2. If you have fewer than 50, write the count and wait. Do not change a policy on eight bookings.
3. Read every lost first visit from the last six months and look for a shared cause.
4. Change one thing at the shared cause, and recount after the next 50.
5. Text every first-time no-show the same day to ask if they and the pet are all right, and to say: if the pet is hurt or unwell, please call your vet now. Say nothing else that day. No charge for a first miss. A day or two later, if all is well and the intake questions are answered, offer two new times with a deposit to rebook (no deposit in Quebec). The lead is already paid for.
