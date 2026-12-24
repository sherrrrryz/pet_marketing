---
title: Rebooking Systems
domain: marketing
type: retention-loyalty-memberships
angle: rebooking-systems
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [standing-appointments.md, scripts-and-templates.md, playbook.md, metrics.md, no-show-and-cancellation-policy.md, ../booking-funnel/reminders-and-confirmations.md, ../booking-funnel/online-booking-ux.md, ../booking-funnel/waitlist-and-gap-filling.md, ../email-sms-marketing/core-automated-flows.md, ../sales-phone-scripts/front-desk-training.md, ../upsell-cross-sell-average-ticket/frequency-upsell.md, ../lapsed-customer-reactivation/win-back-sequences.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Rebooking Systems

A rebooking system is three nets stacked under every completed appointment. Each catches what the one above missed.

| Net | When | Catches | Channel |
|---|---|---|---|
| 1. Checkout prebook | At pickup / end of mobile visit | The client in front of you | In person |
| 2. Same-day follow-up | Within hours | "I need to check my calendar" | Text with link |
| 3. Due-date reminder | Interval minus 7-14 days | Everyone still unbooked | Automated text/email, then personal |

After net 3 fails, the client passes to [`../lapsed-customer-reactivation/win-back-sequences.md`](../lapsed-customer-reactivation/win-back-sequences.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Net 1: Prebook at checkout

### What good looks like

- **Asked 100% of the time.** In human salons the median business rebooks only 10% of clients within 24 hours while the top decile rebooks 30%, and recurring-cycle formats such as waxing reach 39-59% ([Zenoti](https://www.zenoti.com/thecheckin/beauty-wellness-industry-statistics-2025)). Part of the gap is process and part is the type of service; the data does not separate them.
- **A specific date is proposed,** already checked for availability before the client arrives.
- **The interval is justified by the dog,** not by your revenue: "His coat mats at about seven weeks, so six keeps him comfortable and keeps you out of dematting fees."
- **The same slot is offered** (weekday and time) to build the habit.

### The mechanics

1. During the groom, the groomer notes the recommended interval on the ticket or report card.
2. Before pickup, whoever handles checkout opens the calendar to that date and finds the matching slot.
3. At pickup, sequence matters: **reveal the dog, give one compliment and one care note, then rebook, then take payment.** Asking after the card has gone through loses the moment.
4. Book it, and hand over or text an appointment card.
5. Record the outcome: booked / soft hold / declined + reason.

### Handling the four common answers

| Client says | Do |
|---|---|
| "Sure" | Book the same slot; offer to make it recurring after the third visit |
| "I don't know my schedule" | Soft hold: "I'll pencil you in for the 14th at 9 and text you a week before; you can move it with one tap." |
| "I'll call when he needs it" | Explain the constraint honestly if true: "We're booking about three weeks out, so calling when he's shaggy usually means waiting. Want me to hold one just in case?" |
| "That's too soon / too expensive" | Offer the cheaper in-between: bath and tidy, or stretch one week. Do not argue the interval |

Word-for-word versions are in [scripts-and-templates.md](scripts-and-templates.md).

### Who asks

- **Solo / mobile:** you do, at the door, before you load the van.
- **Salon with front desk:** the desk asks, but the groomer sets the interval on the ticket. Train and measure per person ([`../sales-phone-scripts/front-desk-training.md`](../sales-phone-scripts/front-desk-training.md)).
- **Contactless pickup / curbside:** for clients with written marketing consent, send the proposed next appointment in a separate text after the "ready for pickup" one, ending "Reply STOP to opt out" (phone the rest): "It's [shop]. I've held Tue Mar 14, 9am for Bella's next groom. Reply Y to keep it. We'll check in about her health before the day. Reply STOP to opt out."

## Net 2: Same-day follow-up

For every "soft hold" or "declined", send within 2-4 hours while the dog still looks great, only to clients with written marketing consent (phone or email the rest):

> "Thanks for bringing Bella in to [shop] today! Here's her after photo. To grab her next spot (we suggest around Mar 14): [link]. It asks about her health, and any bite, before we confirm. Reply STOP to opt out."

Pair it with the photo or grooming report card; vendors report report cards double as a rebooking prompt ([MoeGo](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming), no data given). The booking link should land on a page with the pet and service pre-filled ([`../booking-funnel/online-booking-ux.md`](../booking-funnel/online-booking-ux.md)).

## Net 3: Due-date reminders

Driven by each pet's recommended interval. These are marketing texts: send them only to clients with written marketing consent and end each with "Reply STOP to opt out." Email or phone the rest. A default cadence:

| Timing (relative to due date) | Message | Sender |
|---|---|---|
| -10 days | "It's [shop]. Bella is due for her groom around [date]. Openings: [link]. Any change in health, or any bite, since last time? We'll confirm once you answer. Reply STOP to opt out." | Automation |
| -3 days | "It's [shop]. A couple of spots left near Bella's due date: [link]. Want one? Reply with any change in health, or any bite, since last time, and we'll confirm. Reply STOP to opt out." (Only if true) | Automation |
| +7 days | Personal: "Hi Sam, it's Jo from [shop]. Bella's about a week past her usual. Want me to fit her in Thursday at 10? Any change in health, or any bite, since last time? I'll confirm once you reply. Reply STOP to opt out." | Human |
| +21 days | Hand off to lapsed flow | — |

Rules:

- Suppress reminders for anyone with a future appointment. Double-messaging booked clients is the fastest way to get opt-outs.
- Before confirming any slot, ask "Any change in Bella's health, or any bite, since last time?" The booking link must ask it too. A worrying answer goes to a named person.
- Offer a specific slot in the personal message. "Want to book?" gets ignored; "Thursday at 10?" gets a yes or a counter-offer.
- SMS requires consent and opt-out handling; see [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md) and flow setup in [`../email-sms-marketing/core-automated-flows.md`](../email-sms-marketing/core-automated-flows.md).

## Standing (recurring) appointments

The strongest form of rebooking: the series runs until someone ends it. Offer it to clients with 3+ visits at a regular interval, keep at least three visits booked ahead, and confirm each one at 72 hours. Rules, scripts, forfeiture and price increases are in [standing-appointments.md](standing-appointments.md).

## Prebooking in a mobile route

Mobile adds geography. Rebook clients into the **same route day** so the van does not criss-cross town: "I'm in Oak Hills every other Wednesday; your next one would be the 22nd, same morning window." Route density is itself a retention benefit to pitch: neighbors on the same day get priority.

## Measuring

- **Kept rate** = prebooked visits that happened / prebooked visits due. Watch first-time rebookers: in Zenoti's 2025 salon data most first rebooks were cancelled ([benchmarks.md](benchmarks.md)).
- **Prebook rate** = appointments leaving with a future booking / completed appointments. Weekly, per staff member.
- **Net 2 and 3 recovery** = bookings made within 14 days of a decline / declines.
- **Booked-ahead ratio** = active clients with a future appointment / active clients. A single number for the health of the whole system; check it every Monday.

## How a groomer makes money with this

- Tomorrow: pre-select the next date for each dog on the schedule before the day starts. That one habit removes the "let me look" pause that kills most rebook asks.
- Explain the interval in terms of the dog's comfort and the owner's cost (avoiding matting fees), never as a sales target.
- Offer standing slots to your 20 best clients this month. Twenty clients on a 6-week cycle at $85 is $14,700 a year of revenue that is on the calendar before the year begins.
- Check the booked-ahead ratio weekly. Hypothetical: 400 clients at 35% booked-ahead moved to 60% means 100 more clients whose next visit no longer depends on them remembering.
