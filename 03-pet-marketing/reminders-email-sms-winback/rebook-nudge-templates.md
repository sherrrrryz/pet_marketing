---
title: Rebook nudge timing and templates (the "time to book" message)
domain: pet-marketing
type: reminders-email-sms-winback
angle: rebook-nudge-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, reminder-sequences.md, win-back-campaigns.md, ../rebooking-and-retention/_overview.md, ../grooming-offers/_overview.md, ../messaging-and-copy-bank/_overview.md, ../customer-segments-and-high-value-clients/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Rebook nudge timing and templates

A rebook nudge goes to a client who is **not lapsed yet**: the dog is coming due and nothing is on the calendar. It is the safety net under checkout rebooking (covered in `../rebooking-and-retention/_overview.md`), not a replacement for it. Franpos puts a healthy rebook-at-checkout rate at 60 to 70% and says that under 40% the checkout conversation needs fixing before any messaging will help ([Franpos](https://franpos.com/pet-grooming-marketing-campaigns)).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## When to send

| Nudge | Timing | Who | Expected result |
|---|---|---|---|
| A. Post-visit | 24 hours after pickup | Left without a next appointment | 20 to 35% book within three days, per [Franpos](https://franpos.com/pet-grooming-marketing-campaigns) (vendor estimate, no method given) |
| B. Pre-due | 7 to 14 days before the due date | Still nothing booked | Catches people while good slots exist |
| C. Due date | On the due date | Still nothing booked | Franpos calls this interval reminder the highest-volume filler |
| D. Overdue | Due date + 7 days | Still nothing booked | Last nudge before the client moves to [win-back](win-back-campaigns.md) |

Software notes: MoeGo's rebook reminder can fire on the expected date, 1 to 7 days before, or 2 to 4 weeks before, and skips anyone with an upcoming appointment. Once a client passes the date unbooked, MoeGo marks them lapsed and **stops automatic reminders**; you must resend manually or build a workflow ([MoeGo help center](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)). Check how your own system handles the hand-off, because this is the exact point where clients fall through.

How far ahead to send B depends on how full you are:

| Your lead time for a Saturday slot | Send nudge B |
|---|---|
| Under 1 week | 7 days before due |
| 2 to 3 weeks | 2 to 3 weeks before due |
| 4+ weeks (fully booked) | At checkout only; tell clients plainly that unbooked dogs wait 4+ weeks |

## Set intervals properly first

A nudge is only as good as the due date behind it. Suggested defaults (unsourced estimate; adjust per dog after the second visit):

| Coat / service | Default interval |
|---|---|
| Doodles, poodles, bichons, other curly or continuously growing coats | 4 to 6 weeks (matches [groomer guidance](https://iheartdogs.com/ask-a-groomer-how-often-should-i-groom-my-dog/)) |
| Drop coats in a longer trim (shih tzu, yorkie, maltese) | 4 to 6 weeks |
| Short pet trims on the above | 6 to 8 weeks |
| Double coats (golden, husky, aussie) bath and deshed | 6 to 10 weeks, 4 in shedding season |
| Short coats, bath and nails | 8 to 12 weeks |
| Nail-only clients | 3 to 4 weeks |

## Message rules

From the Franpos guide and tested practice: dog's name, one ask, two specific times, under 160 characters where you can (the business name and opt-out line push most templates below to two or three billed segments; trim the greeting first, never the safety line or the opt-out), midweek late morning, no discount up front ([Franpos](https://franpos.com/pet-grooming-marketing-campaigns)). Send between 9 a.m. and 8 p.m. recipient time, from noon on Sundays ([why](compliance-pointer.md)); 10 a.m. to 2 p.m. Tuesday to Thursday is the default window.

These messages ask for a booking, so treat them as marketing texts and send only to clients with marketing consent ([compliance-pointer.md](compliance-pointer.md)).

**Canada:** a nudge by text or email needs express consent or a paid visit in the last two years, plus your contact details in the message ([CASL summary](compliance-pointer.md#canada-casl)).

## SMS templates

After an injury, a health finding or a complaint, turn these off for that client until you have spoken to them. A cheerful automatic text the next morning makes it worse.

**A. Post-visit, +24h**
> [Salon Name]: Hi [Owner Name]! [Pet Name] was a star yesterday. To keep that coat in shape, [he/she] is due back around [Due Date]. Any bite, or any health change, since your visit? If not, reply 1 for [Option 1] or 2 for [Option 2]. If [he/she] is hurt or unwell, please call your vet or an emergency vet now. Reply STOP to opt out.

**A2. Post-visit with link**
> [Salon Name]: [Pet Name] looked great leaving us! Next groom is due about [Due Date]. Pick your time here before the good slots go: [Booking Link] If [Pet Name] is hurt or unwell, please call your vet or an emergency vet now. Reply STOP to opt out.

**B. Pre-due, 7 to 14 days out**
> [Salon Name]: [Pet Name] is due for a groom the week of [Due Week]. Any change in [his/her] health, or any bite, since last time? If not, I have [Day] at [Time] or [Day] at [Time] with [Groomer Name]. Reply 1 or 2 to grab one. Reply STOP to opt out.

**C. Due date**
> [Salon Name]: It's been [X] weeks since [Pet Name]'s last groom, right on schedule for the next one. Book here: [Booking Link] or reply with a day that works, and tell us about any illness, injury or bite since last time. Reply STOP to opt out.

**D. Overdue +7 days**
> [Salon Name]: Hi [Owner Name], [Pet Name] is a week past due. Coats like [his/hers] start to tangle around now. Any sores, illness or bite since last time? If not, can I hold [Day] at [Time]? Reply YES or send a better day. Reply STOP to opt out.

**Coat-specific (doodle / curly)**
> [Salon Name]: Doodle check-in: [Pet Name] is at [X] weeks. Past 6 weeks is when mats set in behind the ears and legs. If you see sores, swelling or a mat right round a leg, tail, ear or neck, or notice a bad smell, please see your vet first. Any illness or bite since last time? If not, I have [Day] at [Time]. Want it? Reply STOP to opt out.

**Nail-only**
> [Salon Name]: [Pet Name]'s nails are due (it's been [X] weeks). Walk-in nail trims are [Days/Times], or reply for a quick appointment. Tell us first about any illness, sore paw or bite. Reply STOP to opt out.

**Standing appointment offer (to a client who has rebooked by nudge twice)**
> [Salon Name]: You've booked [Pet Name] every ~[X] weeks all year. Want me to make it a standing [Day] [Time] slot so you never have to think about it? Any change in [his/her] health, or any bite, since last time? If not, reply YES. Reply STOP to opt out.

**Holiday pre-book (send early October)**
> [Salon Name]: December usually fills by [Month, only if true for you]. Want me to lock in [Pet Name]'s holiday groom now? Any change in [his/her] health, or any bite, since last time? If not, I have [Date] or [Date]. Reply 1 or 2. Reply STOP to opt out.

Groomer to Groomer has long advised starting holiday booking in September or earlier ([Groomer to Groomer, 2015](https://www.groomertogroomer.com/pre-booking/)).

**Multi-pet household**
> [Salon Name]: [Pet Name 1] and [Pet Name 2] are both due around [Due Date]. Want back-to-back spots on [Day] at [Time]? Any change in their health, or any bite, since last time? If not, reply YES and I'll hold them. Reply STOP to opt out.

**Mobile, route-based**
> [Salon Name]: I'll be in [Neighborhood] on [Day]. [Pet Name] is due, and I have a [Time Window] stop open on your street. Any change in [his/her] health, or any bite, since last time? If not, want it? Reply YES. Reply STOP to opt out.

Route-based nudges also help density; see `../mobile-route-density-marketing/_overview.md`.

## Email versions

End each one with a footer: business name, postal address, phone and an unsubscribe link ([footer](../marketing-compliance-and-legal/email-can-spam-casl.md#footer-template)).

**Pre-due email**
> Subject: [Pet Name] is due for a groom the week of [Due Week]
>
> Hi [Owner Name],
>
> It has been [X] weeks since [Pet Name]'s last visit, and [he/she] is due around [Due Date].
>
> Any change in [his/her] health, or any bite, since last time? If not, here are two openings with [Groomer Name]:
> - [Day], [Date] at [Time]
> - [Day], [Date] at [Time]
>
> [Book [Pet Name]'s spot] (button)
>
> Or just reply to this email with a day that suits you.
>
> [Signature]
>
> [Business Name], [postal address] · [Unsubscribe link]

**Overdue email (with photo)**
> Subject: Is [Pet Name] getting shaggy?
>
> Hi [Owner Name],
>
> Here's [Pet Name] after the last groom on [Last Visit Date]. (photo)
>
> [He/She] is now about [X] weeks out. If you'd like to get back to that look, here are this week's openings: [Booking Link]. If you see sores, swelling or a mat right round a leg, tail, ear or neck, or notice a bad smell, please see your vet first.
>
> [Signature]
>
> [Business Name], [postal address] · [Unsubscribe link]

Using the dog's own after-photo is the strongest element available to a groomer; nobody else can send it.

## Handling replies

| Reply | Response |
|---|---|
| "1" / "YES" | Book it, send the standard confirmation from [reminder-sequences.md](reminder-sequences.md) |
| Yes to the health or bite question | [Owner or manager] phones before any time is given. Ill or hurt: vet first, no dates. A bite: take the details, then decide |
| "Not yet" / "next month" | "No problem. I'll check back around [Date]." Push the due date; do not keep nudging |
| "Too expensive right now" | Offer a lower-cost maintenance visit (bath and tidy, face-feet-fanny) rather than a discount. See `../add-ons-and-upsells/_overview.md` |
| "We moved" / "[Pet Name] passed away" | Reply personally with condolences or good wishes, then mark inactive immediately so no further automation fires |
| "STOP" | Opt out of marketing texts at once; keep appointment reminders only if your system separates them |

The pet-loss case is the reason every automated nudge needs an "inactive" switch staff actually use.

## Measuring

Track weekly: nudges sent, replies, bookings within 7 days, and the count of active clients past their due date. Target (unsourced estimate): 15 to 30% of nudged clients book within 7 days; the overdue count should fall month over month for the first three months.

## How a groomer makes money with this

- Turn on nudge A for every opted-in client who leaves with no next appointment. On 100 such checkouts a month, a 20% response at $90 is 20 bookings, $1,800 of revenue that arrives weeks earlier than it otherwise would and some that would never have arrived.
- Turn on nudge B and C automatically for opted-in clients, with real due dates per dog.
- Close the lapsed gap: make sure someone works the overdue list weekly if your software stops automating at the due date.
- Convert repeat nudge-bookers to standing appointments with the template above.
- Start holiday pre-book nudges in early October.
- Dollar model: [revenue-impact.md](revenue-impact.md).
