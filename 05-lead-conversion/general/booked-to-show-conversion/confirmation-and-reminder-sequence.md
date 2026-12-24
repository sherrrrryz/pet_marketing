---
title: Confirmation and Reminder Sequence for First-Time Clients
domain: lead-conversion
layer: general
type: booked-to-show-conversion
angle: confirmation-and-reminder-sequence
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, no-show-data.md, templates.md, pre-visit-onboarding.md, deposits-and-policies-for-new-clients.md, ../calling-texting-compliance/tcpa-and-consent.md, ../conversion-automation-and-ai/automation-map.md, ../waitlists-and-full-book/cancellation-backfill.md, ../../../01-marketing/booking-funnel/reminders-and-confirmations.md, ../../../02-pet-grooming/no-shows-deposits/reminder-cadence.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Confirmation and Reminder Sequence for First-Time Clients

This file gives the timed sequence from the moment a new client books until they walk in. Message wording is in [templates.md](templates.md); the evidence is summarized in [no-show-data.md](no-show-data.md). Reminder cadence for established grooming clients is in [02-pet-grooming/no-shows-deposits](../../../02-pet-grooming/no-shows-deposits/reminder-cadence.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What the evidence supports

| Design choice | Evidence | Strength |
|---|---|---|
| Send text reminders at all | Attendance up versus no reminder, RR 1.14 (95% CI 1.03–1.26), 7 randomized trials, 5,841 participants ([Cochrane, 2013](https://www.cochrane.org/CD007458)) | Moderate-quality trial evidence, healthcare |
| Text instead of phone calls | No difference in attendance, RR 0.99, 3 trials; texts cost less ([Cochrane, 2013](https://www.cochrane.org/CD007458)) | Moderate |
| Two reminders, not one | Missed visits 4.4% with reminders at 3 days and 1 day, versus 5.8% (3-day only) and 5.3% (1-day only); 54,066 primary-care visits, randomized ([AJMC, 2018](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial)) | Strong for healthcare; one health system |
| If only one reminder, send it the day before | Same trial: 1-day (5.3%) did slightly better than 3-day (5.8%) | Suggestive |
| Extra effort on high-risk bookings | In the top risk quartile, two reminders cut missed visits to 20.5% from about 25%; the authors note such patients may also need staff outreach ([AJMC, 2018](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial)) | Strong for healthcare |
| Wording that states the cost of a missed slot | A UK hospital trial reported missed appointments falling from 11.1% to 8.4% when the reminder stated what a missed appointment costs the health service ([PLOS ONE trial, PMC4569397](https://pmc.ncbi.nlm.nih.gov/articles/PMC4569397/); a second trial repeated the result) | One setting; transfer to salons untested |
| Same-day "see you soon" message, reply-to-confirm, personal welcome | No trial evidence found; common practice | Operator judgment |

First-time clients are likely to be a higher-risk group in a service business too (my inference), so the finding to act on is that high-risk bookings gained most from a second reminder and may still need a call.

## The sequence

`T` is the appointment time.

| # | When | Channel | Purpose | Notes |
|---|---|---|---|---|
| 1 | Within 1 minute of booking | Text + email | Confirmation: day, date, time, address, service, price range, calendar link, how to change | Automated. New pet booked online: confirm only once the bite, health, age and vaccine answers are in and clear |
| 2 | Within 1 business hour | Text from a named person | Welcome; one easy question that invites a reply | Hand-sent or semi-automated; see [pre-visit-onboarding.md](pre-visit-onboarding.md) |
| 3 | Right after #2, or 5–7 days before T if booked far ahead | Text or email link | Intake form, any required documents | A completed form is a commitment signal |
| 4 | T − 3 days (72 h) | Text | Reminder 1 with reply-to-confirm and an easy reschedule option | Gives you three days to refill |
| 5 | T − 1 day (24 h), sent mid-afternoon | Text | Reminder 2: time, address, what to bring, parking | If #4 was confirmed, this is a courtesy note; if not, it asks again |
| 6 | T − 1 day, by 5 p.m. | Phone call by a person | Only for first-timers who have not confirmed | Voicemail plus text if no answer |
| 7 | T − 2 hours (optional), not before 9 a.m. | Text | "See you at 10:00. Park in the lot behind the building." | Skip it for early slots. Useful for mobile groomers as an arrival-window update |
| 8 | T + 5–10 minutes if absent; call at 15 | Text, then call | "We're ready for Milo. Is everything all right? If he's hurt or unwell, please call your vet now. If not, are you on your way?" | Many are just late or lost |
| 9 | Next open day after a no-show, 10 a.m. or later | Text | No-blame reschedule offer | Then days 3 and 7: [no-show recovery](no-show-recovery-and-rebooking.md) |

### Adjust for lead time

| Booked this far ahead | Use touches |
|---|---|
| Same day or next day | 1, 2 (combined with what to bring), 7 |
| 2–3 days | 1, 2, 3, 5, 6 if unconfirmed |
| 4–14 days | Full sequence |
| More than 14 days | Full sequence plus a check-in at T − 7 days: "Still good for next Thursday? Any change in health, or any bite, since we last spoke? We have a waitlist, so tell us if anything changed." |

### Adjust by business type

- **Mobile groomer.** Reminder 2 includes the arrival window and parking or power needs; touch 7 becomes "On our way, about 20 minutes". A no-show wastes drive time as well as the slot, so the unconfirmed-call step (6) is not optional.
- **Home-based solo.** You cannot make calls mid-groom. Batch step 6 at one fixed time (for example 4:30 p.m.) and let automation carry 1, 4, 5.
- **Multi-location.** Every message names the location and its address; wrong-location arrivals are a real share of "no-shows" (unsourced observation). Centralize step 6 with one person.

## The unconfirmed protocol

A first-timer who has not replied to either reminder by 5 p.m. the day before is the clearest warning you have that tomorrow's slot is at risk.

1. Call once. If they answer: confirm, answer questions, done.
2. No answer: leave a voicemail and send the "please confirm" text ([templates.md](templates.md)).
3. If your stated policy says unconfirmed new-client appointments may be released, alert your short-notice list that a slot "may open" tomorrow, and release at the time your policy states (for example 8 a.m. on the day).
4. If no release policy, keep the slot, and note the outcome. Three months of notes tell you whether a release rule is worth adding.

Tell people at booking if a release rule exists. Releasing a slot nobody was warned about creates a bad review from a client who did show.

## Timing and content rules

- Send confirmations and reminders between 9 a.m. and 8 p.m. recipient time (the instant confirmation of a booking they just made can go any time); mid-afternoon the day before gets read before evening plans are made (unsourced).
- One message, one job. Do not mix a reminder with an upsell; besides the consent problem ([compliance](../calling-texting-compliance/tcpa-and-consent.md)), it buries the time and address.
- Always include: business name, pet or client name, day and date, time, address, and a reply or link to change.
- Use "Reply C to confirm, R to reschedule". Ask in the same text: "Any change in health, or any bite, since we last spoke?" A person reads the answer before the visit. Single-letter replies get far more responses than links (unsourced).
- Stop reminders once the client has confirmed twice; over-messaging produces opt-outs that kill future reminders.
- Email is a backup, not a substitute. Use it for the long items: forms, directions, policy.

## Setting it up

1. In your booking software, enable confirmation on booking and two reminders at 72 and 24 hours. Edit the default text; defaults are usually cold and missing the address.
2. Turn on two-way replies so "C" and "R" are captured, and route "R" and free-text replies to a person. If a reply says the pet is hurt or ill, send them to a vet now and move the visit free.
3. Create a daily 4:30 p.m. task: "Call unconfirmed new clients for tomorrow."
4. Add a "new client" tag so first-timers get touches 2, 3 and 6 while regulars get a lighter sequence.
5. Check your texting number is registered ([10DLC](../calling-texting-compliance/ten-dlc-and-carrier-rules.md)); a blocked reminder is worse than none because you think it was sent.

## Worked math

Assumptions (unsourced estimates): 25 first-timers a month; baseline no-show plus late cancel 16% with a single generic reminder; the full sequence brings it to 9%; half of early cancellations are refilled from the short-notice list.

- Slots saved: 25 × (16% − 9%) = 1.75 a month.
- First tickets: 1.75 × $85 ≈ $149 a month.
- First-year client revenue, first visit included: 1.75 × $365.50 = $640 a month ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)).
- Staff time: welcome texts 25 × 1 min, unconfirmed calls about 6 × 2 min ≈ 37 minutes a month.

## How a groomer makes money with this

- Turn on the second reminder today. It is the one change with randomized-trial support and no cost.
- Add reply-to-confirm and the 4:30 p.m. unconfirmed call for new clients; use your human time there.
- Use the T − 3 day reminder as your refill trigger: every "R" reply goes straight to the short-notice list.
- Review the first-timer show rate after 90 days and decide on a deposit or card on file with data, not a hunch ([deposits](deposits-and-policies-for-new-clients.md)).
