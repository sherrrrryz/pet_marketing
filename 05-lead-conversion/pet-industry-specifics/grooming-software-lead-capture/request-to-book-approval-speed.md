---
title: Request-to-book approval speed — the second speed-to-lead clock
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-software-lead-capture
angle: request-to-book-approval-speed
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, online-booking-setup.md, lead-and-inquiry-handling.md, ../solo-groomer-hands-busy-problem/_overview.md]
builds_on: [../../general/speed-to-lead/by-channel-targets.md, ../../general/speed-to-lead/measuring-response-time.md, ../../general/online-booking-flow/request-vs-instant-booking.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Request-to-book approval speed

Most shops time how fast they answer a call or a DM. Few time how long an online booking request sits before someone approves it. That wait is a second speed-to-lead clock: it starts when the owner taps "submit" and stops when they receive a confirmed time (or a real alternative). An automatic "got it" does not stop it.

This builds on the Layer 1 [channel targets](../../general/speed-to-lead/by-channel-targets.md) and [request versus instant booking](../../general/online-booking-flow/request-vs-instant-booking.md). Whether to use requests at all is decided there and in [online booking setup](online-booking-setup.md). This file is about running the queue.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Why it matters

MoeGo reports about 1.15 million online booking requests and "almost 1 million" completed bookings in 2024 ([MoeGo year in review](https://www.moego.pet/blog/pawsome-2024)), so about one request in eight did not finish as a completed booking. The vendor does not say why. Declines, duplicates, cancellations and slow replies are all in that gap, so do not read it as the cost of slowness alone. Your own numbers will tell you how much is yours.

## Targets

| Request | Target | Ceiling |
|---|---|---|
| In opening hours | 15 minutes | 1 business hour |
| Overnight or on a closed day | Within 30 minutes of opening | 9 am next open day |
| Requested slot is today or tomorrow | 15 minutes | 30 minutes |
| Needs a photo or a question | Send the question within 15 minutes (2 hours if you groom alone) | Decide within 1 hour of the answer |

These are operating targets `(unsourced estimate)`, set to match the 15-minute and 1-hour figures in the Layer 1 table.

## What to auto-accept, by client and dog

| Who and what | Rule |
|---|---|
| Existing client, same dog, same service, no flags | Auto-accept if the form asks about any change in health, or any bite, since last time and the answer is no; otherwise review |
| Existing client, changed pet or profile details | Review |
| Existing client with a past no-show or unpaid fee | Review; settle the fee and require a deposit, or full prepayment after a second no-show in 12 months |
| New client, small or medium short-coat dog, bath package | Auto-accept only if your software can limit it to this group, no bite, health or overdue-vaccine problem is ticked, and a card is on file; otherwise approve by hand within 15 minutes |
| New client, doodle, double coat, giant breed, senior, puppy, cat, matting, health problem or bite history | Review |
| Mobile, address outside zone or first visit to a new area | Review |

What the software can do differs:

- **MoeGo** (grooming) offers four settings: auto-accept all requests and profile updates; auto-accept only requests without profile updates; move requests to the waitlist if not accepted in 48 hours; or no automation ([MoeGo automation article](https://help.moego.pet/en/articles/13764673-online-booking-automation)). That article describes no filter by client type or breed. So "without profile updates" is not the same as "safe existing client": test what a brand-new client's submission does before you switch it on. The 48-hour waitlist move is a safety net, not a target. An owner who has waited two days has usually moved on `(unsourced estimate)`.
- **DaySmart Pet** has a "Require Approval" setting. Pending requests show as translucent "ghost" appointments that block the slot, with a pop-up alert for each new one ([DaySmart guide](https://help.daysmartpet.com/en/articles/12553378-daysmart-booking-start-guide-new-cloud)).
- **Square** auto-accepts bookings that come through Reserve with Google ([Square help](https://squareup.com/help/us/en/article/6567-reserve-with-google)), so screen those after the fact.

## Set up notifications so someone actually sees it

**MoeGo** ([notification article](https://help.moego.pet/en/articles/11188311-online-booking-notifications)):

1. On desktop, go to Online booking, then Settings, then Notification, and turn on the email alerts to your business email.
2. Go to Settings, then Staff, pick each approver, and turn on "New booking requested" and "New Abandoned bookings".

**DaySmart Pet** (same guide as above): turn on "Always Email Scheduled Employee", add approvers under "Additional Recipients", and consider "Allow Request Approval via Email" so a groomer can accept or reject from the phone.

Then, in any product:

- Name one approver per shift and one backup. "Everyone gets the email" means nobody owns it.
- Set the phone to sound for that one alert, separate from general email.
- Check the queue at opening, midday and before closing even if alerts are on.
- Submit a test request monthly and time how long until a phone buzzes.
- Solo and hands busy: check between dogs. With 60 to 90 minute grooms that misses the 15-minute target, so send the auto-reply with an honest time and see the [hands-busy routine](../solo-groomer-hands-busy-problem/_overview.md).

## Templates

Check the bite, health, age and vaccine answers before you approve a new pet or offer it another time. The two auto-replies go out with nobody watching, so each carries its own vet line.

**Instant auto-reply (in hours)**
> Thanks [Name], we have your request for [Pet] on [day] at [time]. It is not confirmed yet. A groomer will text you by [time] today. If [Pet] is hurt or unwell, call your vet now.

**Instant auto-reply (after hours)**
> Thanks [Name], we have [Pet]'s request. It is not confirmed yet. We open at [time] and will text you by [time]. If [Pet] is hurt or unwell, call your vet or [emergency clinic] now.

**Approved**
> You're confirmed: [Pet], [day date] at [time], [service], from $[X]. Final price depends on coat condition at check-in. Any change in [Pet]'s health, or any bite, before then? Tell us here. If [Pet] is hurt or unwell, call your vet first.

**Need one thing**
> Hi [Name], it's [You] at [Salon]. So I book enough time for [Pet], could you send a side photo showing the coat? If there are sores or swelling, or a mat going round a leg, tail, ear or neck, please call your vet first. I'm holding [day time] until [deadline].

**Counter-offer** (only once the bite, health, age and vaccine answers are read and clear)
> Hi [Name], [requested time] won't give [Pet] enough time. I have [option 1] or [option 2]. Which works? I'm holding both until [deadline]. Tell me too if anything has changed with [Pet]'s health, or any bite. If [Pet] is hurt or unwell, call your vet now.

**Late** (only once the bite, health, age and vaccine answers are read and clear)
> Hi [Name], sorry for the slow reply on [Pet]'s request. I can do [time 1] or [time 2]. Would either work? Tell me too if anything has changed with [Pet]'s health, or any bite. If [Pet] is hurt or unwell, call your vet now.

Dated holds follow the [hold-a-slot policy](../../general/waitlists-and-full-book/hold-a-slot-policy.md). If they do not answer, hand over to the [follow-up cadence](../../general/follow-up-cadences/cadence-playbook.md). Declines go to the [decline and referral scripts](../grooming-scripts-and-templates/decline-and-referral-scripts.md).

## Measure it

For two weeks, log for each new-client request: submitted time, decision time, outcome (booked, declined, no reply, withdrawn). Report the median wait in business minutes, the share inside 1 hour, and the share that became appointments, split by under and over 1 hour. See [measuring response time](../../general/speed-to-lead/measuring-response-time.md).

## Dollar math

Assumptions, all `(unsourced estimate)` unless linked:

- 30 new-client requests a month.
- 90% become appointments when answered within an hour; 75% when answered the next day.
- 90% of those appointments are kept.
- A kept new client is worth about $795 over three years (the [salon model](../groomer-dollar-math/model-salon.md), itself built on estimates).
- First ticket $85.

```
Extra bookings   = 30 x (0.90 - 0.75)     = 4.5 a month
Extra kept       = 4.5 x 0.90             = 4.05 a month
First tickets    = 4.05 x $85             = about $344 a month
Three-year value = 4.05 x $795            = about $3,220 per month of requests
```

The 15-point difference is the whole case, and it is the number to replace with your own log. At 5 points the same shop gets 1.35 extra kept clients and about $1,070 of three-year revenue a month (not profit), still worth ten minutes of queue checks a day.

## How a groomer makes money with this

1. Today: turn on approver alerts and the instant auto-reply, then send yourself a test request.
2. Write the auto-accept table on one page and switch on only the automation your software can restrict safely.
3. Put three queue checks in the calendar.
4. Log waits for two weeks. If under 80% are decided within an hour, move only the types marked auto-accept in the table above to instant booking.
5. Review declined and unanswered requests weekly and text the unanswered ones once more.
