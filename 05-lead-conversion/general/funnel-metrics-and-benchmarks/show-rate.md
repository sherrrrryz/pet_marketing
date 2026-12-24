---
title: Show rate — measuring kept, missed and cancelled first appointments
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: show-rate
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [metric-definitions.md, benchmarks.md, cost-per-booked-appointment.md, ../booked-to-show-conversion/no-show-data.md, ../booked-to-show-conversion/confirmation-and-reminder-sequence.md, ../booked-to-show-conversion/deposits-and-policies-for-new-clients.md, ../lead-qualification-and-bad-fit/red-flags.md, ../../pet-industry-specifics/grooming-booking-policies-at-first-contact/data-and-math.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Show rate

This file owns the *metric*: how to define, count and benchmark show rate, and what a point of it is worth. The tactics for raising it (confirmations, reminders, deposits, onboarding) belong to [../booked-to-show-conversion/_overview.md](../booked-to-show-conversion/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Definitions

Every booked appointment whose date has passed ends in exactly one of five outcomes.

| Outcome | Definition | Counts in "due"? |
|---|---|---|
| **Kept** | Arrived and was served | Yes |
| **No-show** | Did not arrive; no notice before the appointment time | Yes |
| **Late cancel** | Cancelled inside your notice window (48 hours for grooming; other trades often use 24) and did not reschedule | Yes |
| **Early cancel** | Cancelled with enough notice that the slot could be resold, and did not reschedule | No (it is a lost booking, not a missed appointment) |
| **Rescheduled** | Moved to a new date before the appointment time | No; the new date becomes the due date |

```
Show rate        = kept ÷ due
No-show rate     = no-shows ÷ due
Late-cancel rate = late cancels ÷ due
Lost-slot rate   = (no-shows + late cancels) ÷ due = 1 − show rate
Pre-visit drop   = early cancels ÷ booked
```

Choices that must be fixed and written down:

- **What is "late"?** Use your policy's notice period. A cancellation at 7 a.m. for a 9 a.m. slot costs the same as a no-show.
- **Arrived very late and could not be served:** count as a no-show.
- **Same-day reschedule:** if the original slot went unfilled, count the original as a late cancel and the new one as a new booking. Otherwise staff will "reschedule" every no-show to protect the number.
- **Business-initiated cancellations** (staff sick, weather) are excluded from all customer rates and tracked separately.

## Measure first appointments separately

A blended show rate hides the number that matters for lead conversion. New customers have no relationship, often booked days ago on impulse, and may have booked with several businesses. The research evidence is from healthcare, where it is consistent in direction:

- In a US academic clinic, new patients missed 30.5% of appointments against 18.3% for established patients; after adjusting for other factors new-patient status still raised the odds of a no-show by 78% ([Journal of Clinical Sleep Medicine, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7970619/), 2,532 appointments).
- A systematic review of 105 studies found the most commonly reported predictors of no-shows were a long lead time between booking and the appointment and a prior no-show history ([Dantas et al., Health Policy, 2018](https://ideas.repec.org/a/eee/hepoli/v122y2018i4p412-421.html)).

So report three show rates: **first appointments**, **returning clients**, and blended. In the lead tracker, `Showed` on each lead row gives the first-appointment rate directly ([../lead-tracking-crm-pipeline/minimum-viable-tracker.md](../lead-tracking-crm-pipeline/minimum-viable-tracker.md)).

## Benchmarks

| Setting | No-show | Cancellation | Notes | Source |
|---|---|---|---|---|
| Salons | 3% | 8% | Zenoti customers, US and Canada, calendar 2024; all appointments, not only first visits | [Zenoti](https://www.zenoti.com/thecheckin/beauty-wellness-industry-statistics-2025) |
| Barbershops | 4% | 2% | same | same |
| Medspas | 5% | 16% | same | same |
| Membership spas | 1% | 14% | same | same |
| Non-membership spas | 1% | 11% | same | same |
| Dental groups | 3% average; top 10% under 1% | 5% (late cancels); top 10% under 1% | 2026 Catalyst Index | [Henry Schein One](https://www.henryscheinone.com/insights/blogs/dso-dental-practice-no-show-cancellation-rate/) |
| Medical clinics, worldwide | about 23% | — | Average across 105 studies; 13% to 43% by continent | [Dantas et al., 2018](https://ideas.repec.org/a/eee/hepoli/v122y2018i4p412-421.html) |
| US medical groups | — | 19.95% of appointments cancelled (patient- and practice-initiated); only 27.4% of those rescheduled within 30 days | 2024 data | [MGMA, Aug 2026](https://www.mgma.com/mgma-stat/about-1-in-3-medical-groups-see-higher-no-shows-in-2026-as-patients-face-higher-costs) |

How to read these:

- **Paid, elective services run at 1–5% no-shows; medical clinics run several times higher.** A salon-type business belongs with the first group. Blog posts quoting "10–15%" or "up to 30%" for salons do not trace to a dataset I could verify; the Zenoti page itself repeats a 10–15% figure in its FAQ that does not appear in its own data tables.
- **Platform figures flatter.** They come from businesses using modern software with automatic reminders and often card-on-file, and they blend regulars with newcomers. A business taking bookings by phone with no reminders should expect worse.
- **Cancellations are larger than no-shows everywhere.** In salons, 8% against 3%. Measure both; a cancellation that is not rebooked is the same lost customer.
- **No primary benchmark for first-visit show rates in salons or pet services was found.** A working assumption for planning is 85–92% for first appointments without a deposit (unsourced estimate). Your own tracker will replace this within two months.

## How to count it

1. In the booking system or tracker, mark every past first appointment with one of the five outcomes on the day. Do it in the closing check ([../lead-tracking-crm-pipeline/daily-and-weekly-routine.md](../lead-tracking-crm-pipeline/daily-and-weekly-routine.md)).
2. Each week, count kept, no-shows and late cancels for first appointments that were due that week.
3. Report as a rate with counts: "88% (23 of 26)".
4. Cut it three ways once you have about 50 first appointments: by lead source, by days between booking and appointment (0–2, 3–7, 8–14, 15+), and by whether a deposit was taken.

The lead-time cut is usually the most revealing. If first appointments booked more than two weeks out show markedly worse than those inside a week, the fix is to hold near-term slots for new customers; see Layer 2 [../../pet-industry-specifics/lead-times-and-next-opening-problem/new-client-slot-reservation.md](../../pet-industry-specifics/lead-times-and-next-opening-problem/new-client-slot-reservation.md).

## Worked dollar math

Assumptions (unsourced estimates): 30 first appointments booked per month; first ticket $85; 55% of kept first visits become regulars who come six more times in the first year ([standard assumptions](standard-assumptions.md)); a missed slot is refilled at short notice 20% of the time.

### What a missed first appointment costs

- Lost ticket: $85 × (1 − 20% refilled) = $68 of slot revenue
- Lost repeat visits: 55% × 6 × $85 = $280 of expected first-year revenue, unless the person is recovered
- Acquisition cost already spent: about $63 per booking at benchmark ad costs ([cost-per-booked-appointment.md](cost-per-booked-appointment.md))

The empty slot is the smallest part. The lost client is the largest.

### What five points of show rate are worth

| | Show rate 85% | Show rate 90% | Difference |
|---|---|---|---|
| Kept first visits per month | 25.5 | 27.0 | +1.5 |
| First-visit revenue | $2,167.50 | $2,295.00 | +$127.50 |
| New regulars (55%) | 14.0 | 14.9 | +0.8 |
| First-year revenue, first visits included ($365.50 per kept client) | $9,320 | $9,869 | +$548 |

Five points is worth about **$548 of first-year revenue per month of bookings, roughly $6,580 a year**, with no additional leads.

### Recovering a no-show

A no-show is still a lead: marked `No-show`, with a next action. If a same-day call and text recover one in four (unsourced estimate), then at 30 bookings and a 10% no-show rate, that is 3 × 25% = 0.75 recovered customers a month, worth 0.75 × $365.50 = **$274 a month** in first-year revenue. The recovery script is in [../booked-to-show-conversion/templates.md](../booked-to-show-conversion/templates.md).

## Target setting

| First-appointment show rate | Reading | Action |
|---|---|---|
| Under 80% | Something is broken | Check that confirmations and reminders are actually being sent; check lead time; consider deposits for new clients |
| 80–90% | Ordinary without deposits (unsourced estimate) | Tighten the reminder sequence; shorten time to first appointment |
| 90–95% | Good | Maintain; recover the remaining no-shows |
| Over 95% | Excellent, or you are deterring bookings | Check that booking rate did not fall when policies tightened |

The last row matters. A strict deposit raises show rate and may lower booking rate. Judge policy changes on **lead-to-kept rate** (kept ÷ qualified leads), which captures both. Example: without a deposit, 54% booking × 85% show = 45.9% lead-to-kept. With a deposit, 50% booking × 95% show = 47.5%. Slightly better, with far fewer wasted slots. If booking fell to 45%, the result would be 42.8% and the policy would be costing customers. Deposit design: [../booked-to-show-conversion/deposits-and-policies-for-new-clients.md](../booked-to-show-conversion/deposits-and-policies-for-new-clients.md).

## Mistakes

- Reporting only the blended rate, so that reliable regulars hide the first-timer problem.
- Letting "rescheduled" absorb no-shows.
- Calculating on appointments that have not happened yet.
- Counting early cancellations as no-shows, or ignoring them altogether.
- Judging a deposit by show rate alone.
- Closing the record at "no-show" with no recovery attempt.

## How a groomer makes money with this

- Record one of the five outcomes for every first appointment, the same day.
- Report first-appointment show rate separately each week, with counts.
- Once you have 50 first appointments, cut show rate by days-to-appointment and by source; fix the worst cell.
- Treat every no-show as an open lead with a same-day call and text. Ask first whether the pet is all right.
- Evaluate any deposit or policy change on lead-to-kept rate over at least four weeks.
- For grooming-specific no-show data and deposit math, see [../../pet-industry-specifics/grooming-booking-policies-at-first-contact/data-and-math.md](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/data-and-math.md) and [../../../02-pet-grooming/_taxonomy.md](../../../02-pet-grooming/_taxonomy.md) (no-shows and deposits).
