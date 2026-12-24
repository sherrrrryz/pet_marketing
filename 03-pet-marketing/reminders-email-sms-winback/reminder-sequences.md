---
title: Appointment reminder and confirmation sequences that cut grooming no-shows
domain: pet-marketing
type: reminders-email-sms-winback
angle: reminder-sequences
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [fundamentals.md, rebook-nudge-templates.md, benchmarks.md, compliance-pointer.md, ../policies-and-client-communication/_overview.md, ../inquiry-and-phone-conversion/_overview.md, ../rebooking-and-retention/_overview.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Appointment reminder and confirmation sequences

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What the evidence says

- Grooming vendors report 8 to 15% no-shows without systems and under 5% with reminders plus policies ([MoeGo, 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)); a second MoeGo post gives 5 to 15% as the normal range ([MoeGo, 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)). No source or method is given for either.
- Randomized healthcare trials: notifications cut no-shows by about a quarter (15% versus 21%), and the authors note more than one notification may help further ([BMJ Open meta-analysis 2016](https://pubmed.ncbi.nlm.nih.gov/27798006/)). A Cochrane review found text reminders work about as well as phone calls and cost less ([Cochrane, via PubMed](https://pubmed.ncbi.nlm.nih.gov/24310741/)).
- One veterinary case study: a hospital went from 13% to 8% no-shows with reminders two days ahead plus a same-day reminder, and still phoned unconfirmed clients the night before ([PetDesk case study](https://petdesk.com/resources/digital-appointment-reminders-to-decrease-no-shows)). Single practice, vendor-reported.
- Reminders alone do not remove the incentive to skip. Deposits or card-on-file fees do the rest; see `../policies-and-client-communication/_overview.md`.

Practical reading: expect reminders to remove roughly a quarter to a half of no-shows, not all of them. Getting under 5% takes reminders plus a confirmation step plus a deposit or fee policy.

## The standard sequence (salon and home-based)

| # | When | Channel | Purpose | Notes |
|---|---|---|---|---|
| 0 | At booking | SMS + email | Confirmation with date, time, address, policy line and one question: any illness, injury or bite since last time? If yes, phone before the visit; the vet may come first | Add an "add to calendar" link in the email |
| 1 | 72 hours before (48h if your cancel window is 24h) | SMS | Ask for a confirm reply | Timed so a "can't make it" still leaves time to refill the slot |
| 2 | 24 hours before | SMS | Reminder with prep instructions | Only if not yet confirmed, or to everyone with drop-off details |
| 3 | No confirmation by 5 pm the day before | Phone call or personal text | Human follow-up | This is where the PetDesk case clinic still called unconfirmed clients |
| 4 | Morning of (optional) | SMS | "See you at 10:30" | Useful for first-time clients and known repeat offenders |
| 5 | Ready for pickup | SMS | Pickup time, total due | Reduces lobby crowding and phone calls. After any nick or injury, phone the owner instead, before pickup |
| 6 | 30 to 90 minutes after pickup | SMS or email | Thank-you, photo or report card, rebook link, review ask | Links and review ask by SMS only to marketing opt-ins; email or card for the rest. Hold it after an injury, health finding or complaint until you have spoken to the owner. See `../reviews-and-reputation/_overview.md` and `../client-experience-as-marketing/_overview.md` |

MoeGo's own FAQ recommends 24 hours plus same day as the minimum ([MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). The 72-hour confirm step is the addition that pays, because a reminder that arrives after the cancellation window only tells you about a hole you can no longer fill.

**Rule: reminder 1 must land before your cancellation deadline, with enough hours left to call the waitlist.**

## Mobile groomer variant

| When | Message |
|---|---|
| 72h before | Confirm request with arrival window (not exact time), parking/water/power needs |
| Evening before | Arrival window reminder, "please have [Pet Name] inside and ready" |
| On the way | "I'm about 20 minutes away" (most mobile software sends this from the route screen) |
| Done | "All finished, [Pet Name] is back inside and looking great" + photo (+ rebook link for marketing opt-ins only) |

A no-show for a van costs drive time as well as the slot, and MoeGo's illustration uses a $159 average mobile ticket ([MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). Mobile operators should require an explicit confirm reply and treat silence as unconfirmed.

## Segment the sequence by risk

Not every client needs four messages. Over-reminding reliable regulars is an annoyance; under-reminding new clients is expensive.

| Segment | Sequence | Why |
|---|---|---|
| Standing-appointment regulars, 6+ visits, no history of no-shows | Reminder 2 only (24h) | They know the drill |
| Normal clients | 0, 1, 2 | Default |
| New clients (first visit) | 0, 1, 2, 4 plus deposit | Vendors and operators consistently report first-timers skip more often (unsourced estimate of roughly double) |
| One prior no-show | 0, 1, 2, 3, 4, deposit required | Flag the client record |
| Holiday-week appointments | 0, plus a reminder 7 days out, then 1, 2 | Slots are irreplaceable in December |

## Copy-paste templates

Most of these texts run past 160 characters, so they bill as two or three segments. Keep the safety line when you trim. Replace bracketed placeholders.

**0. Booking confirmation (SMS)**
> [Salon Name]: [Pet Name] is booked for [Day], [Date] at [Time]. Anything new since last time: illness, injury, a bite? Tell us before the visit. Need to change it? Reply here or call [Phone] at least 48h ahead. Reply STOP to opt out.

**1. Confirm request, 72h (SMS)**
> Hi [Owner Name], [Pet Name]'s groom is [Day] at [Time] at [Salon Name]. Reply C to confirm or R to reschedule. Any illness, injury or bite since last time? Tell us first. Thanks!

**1b. Auto-reply to C**
> Confirmed. See you and [Pet Name] [Day] at [Time]. Please arrive with [Pet Name] on a leash and pottied.

**1c. Auto-reply to R**
> No problem. If [Pet Name] is ill or hurt, please call your vet or an emergency vet now: no fee, and we can rebook once [he/she] is well. Otherwise, if there's been no bite since last time, we have [Option 1] or [Option 2]. Reply 1 or 2, or call [Phone].

**2. 24-hour reminder (SMS)**
> Reminder: [Pet Name] sees us tomorrow at [Time]. Drop-off takes 5 min; pickup around [Pickup Time]. Changes inside 48h are subject to our [fee/deposit] policy, but never if [Pet Name] is ill or hurt. Tell us first about any illness, injury or bite.

**3. Unconfirmed, evening before (personal text or call script)**
> Hi [Owner Name], it's [Groomer Name] at [Salon Name]. I haven't heard back about [Pet Name]'s [Time] appointment tomorrow. Is [he/she] all right? If so, can you reply YES so I hold the spot? If I don't hear by 8 tonight I'll need to offer it to the waitlist.

Only send the waitlist line if you will actually do it and your policy says so.

**4. Morning-of (SMS)**
> Good morning! [Pet Name] is on the books for [Time] today. If [he/she] is ill, hurt or has bitten anyone, call us before you come. See you soon. [Salon Name], [Address]

**Mobile: on the way**
> [Groomer Name] from [Business Name] here. I'm about 20 min from you. Please have [Pet Name] ready and a spot for the van near [driveway/curb]. If [he/she] is ill, hurt or has bitten anyone, call me before I arrive.

**5. Ready for pickup**
> [Pet Name] is all done and looking sharp! Ready for pickup any time before [Close Time]. Total today: $[Amount].

**6. After visit (SMS; marketing consent only)**
> [Salon Name]: Thanks for bringing [Pet Name] in today! Next groom is due around [Due Date]. Grab your spot: [Booking Link] If [Pet Name] is hurt or unwell, please call your vet or an emergency vet now. Reply STOP to opt out.

**Reminder email (backup for clients with no mobile or no SMS consent)**
> Subject: [Pet Name]'s grooming appointment, [Day] at [Time]
>
> Hi [Owner Name],
>
> This is a reminder that [Pet Name] is booked with [Groomer Name] on [Day], [Date] at [Time].
>
> - Address: [Address] (parking: [note])
> - Please bring: current rabies certificate if we don't have it on file
> - Please tell us before the visit about any illness, injury or bite since last time
> - Need to move it? Reply to this email or call [Phone] by [Cancel Deadline].
>
> See you then,
> [Salon Name]

## Rules that keep reminders "informational"

A reminder that only states appointment facts is treated as informational in the US; adding an offer ("book your next groom for 20% off") turns it into marketing, which needs the higher written-consent standard ([SimpleTexting compliance guide](https://simpletexting.com/in-depth-guide/sms-compliance-guide/transactional-vs-promotional-texts/)). Keep promotions out of messages 0 to 5. Message 6 contains a booking link, so send it only to clients with marketing consent, or drop the link. See [compliance-pointer.md](compliance-pointer.md).

## Set-up checklist

1. Write the cancellation window (48h is common; unsourced estimate) and put it in message 0 and 2.
2. Enable two-way texting so "C" and "R" replies are captured. If your plan is one-way only, use a confirm link.
3. Set reminder 1 at cancel window + 24h.
4. Create an "unconfirmed tomorrow" view and assign who calls at 5 pm.
5. Flag first-time and prior-no-show clients for deposit and the extended sequence.
6. Build a short-notice list (clients who said "call me if anything opens") so a cancel at 72h gets refilled. See `../inquiry-and-phone-conversion/_overview.md` for waitlist handling.
7. Track monthly: no-show rate, late-cancel rate, confirm-reply rate, refilled-slot count.

## How a groomer makes money with this

- Move from one reminder to the 72h confirm + 24h reminder pair. If that takes a 320-appointment salon from 10% to 6% no-shows at a $90 ticket, it recovers about 13 appointments, roughly $1,150 a month in sales with no new clients. About $520 of it is left after commission and supplies; an hourly or owner-run shop keeps more, because the labor is already paid.
- Add the 5 pm unconfirmed call list. Ten minutes a day protects tomorrow's highest-risk slots.
- Refill what the confirm step surfaces: every "R" reply at 72h is a slot you can still sell to the short-notice list.
- Require deposits from first-timers and prior no-shows so reminders have teeth.
- Full model: [revenue-impact.md](revenue-impact.md).
