---
title: Prompts, scripts and templates for route and zone work
domain: ai
type: mobile-route-optimization
angle: prompts-and-templates
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, zone-day-scheduling.md, ai-assisted-territory-planning.md, playbook.md, metrics.md, ../../prompt-library/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../ai-client-communication-and-records/_overview.md, ../../../02-pet-grooming/capacity-scheduling/scripts-and-templates.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md, ../../../03-pet-marketing/referral-programs/scripts-and-cards.md, ../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts, scripts and templates for route and zone work

Copy-paste material for the steps in [playbook.md](playbook.md). Prompts work in ChatGPT, Claude or Gemini. Replace anything in [brackets]. The zone-table, outlier-scoring and thin-zone marketing prompts are in [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md) and are not repeated here. The master collection is [`prompt-library`](../../prompt-library/_overview.md).

Two rules for every prompt on this page:

1. Give the model your numbers. Never let it supply drive times, distances or which areas are adjacent.
2. Strip names, phones and street addresses before pasting client data.

Texting rule in two lines: messages about a visit already booked are generally informational. An offer, an open slot or an invitation to book is marketing, even to an existing client: written marketing consent, your business name, "Reply STOP to opt out", 10 am to 7 pm, Monday to Saturday, no legal holidays. Detail by state: [`tcpa-and-ai-calls-texts.md`](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Prompt 1: weekly route audit

```
I am a mobile dog groomer. Below is one week of route data, one row per
leg: day, leg number, from (zone or "home"), to (client ID and zone),
drive minutes, miles. Also each day's dogs groomed, revenue, and
door-to-door minutes.

[paste table]

Using only these numbers:
1. Per day: total drive minutes, average between-stop leg (exclude the
   first and last leg), miles per dog, revenue per route hour.
2. The 5 longest between-stop legs and the client ID at the far end.
3. Any client appearing at the end of a long leg on more than one day
   this month (I will paste earlier weeks if you ask).
4. One sentence per day: was the problem sequence (legs double back),
   day assignment (a stop far from all others), or territory (a stop
   far from home with nothing near it)?
5. The three changes that would save the most minutes, ranked, with the
   minutes each would save based on the legs shown.
Show arithmetic. If data is missing, say so; do not fill gaps.
```

## Prompt 2: sequence check for tomorrow (small days only)

Use when you have no optimizer. You do the Google Maps lookups; the model does the comparing.

```
Tomorrow I have these stops with promised arrival windows and service
minutes: [A: 9:00-9:30, 75 min; B: ...]. Start and end at home.
Here are drive minutes between every pair, from Google Maps:
[home-A 22, home-B 25, A-B 8, ...].
List every order that keeps all windows (arrive within the window,
allowing me to wait if early). For each, give total drive minutes and
finish time. Recommend the shortest. If your tool can run code, use
code to enumerate the orders instead of reasoning by hand.
```

With six stops that is 21 pair lookups, about ten minutes. Honest note: looking at the pins and dragging stops in Google Maps is usually faster. This prompt earns its place when windows are tight.

## Prompt 3: build the travel-fee table

```
My road time is worth $[1.11] a minute and my van costs $[0.44] a mile.
Average speed [25] mph. Build a travel-fee table for round-trip detours
of 5, 10, 15, 20, 30 and 40 minutes: extra miles, cost by formula
(minutes * rate + miles * cost), and a rounded client-facing fee in $5
steps. Then write a 2-sentence explanation of the fee for my website
that is plain and not apologetic, and a one-line version for a text.
```

## Prompt 4: instructions block for an AI receptionist or chat agent

Paste the output into your agent's knowledge or instructions; see [`ai-receptionist-and-phone`](../ai-receptionist-and-phone/_overview.md).

```
Write a booking-rules block for an AI booking assistant for a mobile
grooming business. Rules:
- Say you are an AI assistant in the first sentence and, on a recorded or
  transcribed call, say it is recorded.
- Emergency signs (trouble breathing, collapse, seizure, cannot stand, pale or blue gums,
  swollen belly, overheating, bleeding, eye injury, sudden lameness): tell
  the caller to call a vet or emergency clinic now, and alert [Groomer].
- A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or
  maggots: say a vet should see the pet first, offer no time, alert [Groomer].
- Ask for the service zip code before offering any time.
- Zone table: [zip list -> day]. Offer only that day.
- Zips on the travel-fee list: [zip -> fee]. State the fee before
  offering a time.
- Zips not on either list: do not book. Log the zip. Ask whether they
  want to hear from us if we open that area; take a name and contact
  only if they say yes.
- Never offer exact arrival times; offer windows of [30-60] minutes from
  the calendar.
- New client or new pet: ask about bites, health, age and vaccines before
  offering a time. The booking is a request until [Groomer] has read the
  answers and confirmed it.
- Any other hurt or unwell pet: tell the caller to call their vet now, offer no
  time, alert [Groomer].
- Regular client: ask "Any change in health, or any bite, since last time?"
  before offering a time. Any yes goes to [Groomer]; do not book.
- Bite history, a health problem, missing vaccines, or a dog the owner calls badly matted: take a
  message for [Groomer] to call back; do not book.
- If the caller cannot do the zone day, offer the flex block [Fri 1-5]
  once; if that fails, offer the waitlist for the zone day.
Write it as short imperative rules, then 4 example exchanges.
```

## Client scripts

### A. Moving a client to their zone day (in person at rebooking)

> "I'm reorganizing my routes so I'm in your neighbourhood every [Thursday]. It means I'm never stuck in traffic across town before I get to [Bella], and I can give you a tighter arrival window. Can I put you on Thursdays going forward? I have [10 to 10:45] open on the [14th]. We'll check in about health before the day."

If they hesitate: "I also keep [Friday afternoons] for people who can't do their area's day. Would that work better?"

### B. Same message by text (existing client, moving a visit already booked)

> Hi [Name], it's [Groomer] from [Business]. Starting [month] I'll be in [area] every [Thursday], which means shorter arrival windows for you. [Bella]'s next groom would be Thu [date], arriving [10:00-10:45]. Any change in her health, or any bite, since last time? If not, reply YES to confirm, or tell me a Thursday that suits better.

No reply is not a yes: keep the original booking until they answer.

If the next visit is not booked yet, this is an invitation to book: follow the marketing rule above and add the opt-out line.

### C. Introducing a travel fee

> Hi [Name], it's [Groomer] from [Business]. From [date, at least 30 days and two visits ahead] I'm adding a $[25] travel fee for homes outside my regular route areas; yours is one of them. If you'd rather avoid it, I'm near you every other [Wednesday] and there's no fee on that day. Which would you prefer for [Max]'s next visit?

Charge the fee only once the client has agreed to it in writing; a reply to this text counts, silence does not. Give the no-fee option in the same message. Most clients take the day (unsourced estimate), which is the outcome you wanted.

### D. Releasing an out-of-territory client

> Hi [Name], it's [Groomer] from [Business]. I've loved grooming [Daisy]. I'm tightening my service area so I can keep appointments on time, and from [date] I won't be covering [town]. [Daisy]'s visit on [date] will be my last one out your way. [Other Groomer] at [Business] covers your area and does lovely work with [breed]; I'm happy to send them [Daisy]'s notes if you'd like.

Send notes only with the client's say-so.

### E. New inquiry, in zone

> Thanks for reaching out! If your pet is hurt or unwell, please call your vet now, don't wait for me. I'm in [area] on [Thursdays]. A first groom for a [breed] is usually $[X]-$[Y]. Before I offer a time: how old is [dog], any health problems, has [he/she] ever nipped or bitten, are vaccines up to date, and any mats?

Read the answers yourself. If all is well:

> Thank you, that all sounds fine. My next opening is Thu [date], arriving [12:00-12:45]. Want me to hold it?

### F. New inquiry, out of area

> Thanks for asking! If your pet is hurt or unwell, please call your vet now. I don't currently cover [zip]. I'm keeping a list of requests by area and will reach out if I add a route there. Would you like to be on it?

Only add them to the list, and only contact them later, if they say yes.

### G. Neighbour referral ask (existing client)

> I'm on your street every other [Thursday]. If a neighbour books and I can do you both on the same stop, you each get $[20] off that visit. Here's a card for them.

Offer design and tracking: [`03-pet-marketing/referral-programs/scripts-and-cards.md`](../../../03-pet-marketing/referral-programs/scripts-and-cards.md). A $20 credit each ($40 total) against $220 of revenue with no leg between the two stops still beats a single dog with a 25-minute leg on revenue per minute ([drive-time-economics.md](drive-time-economics.md)).

### H. Open slot to the zone waitlist

H and I are marketing. Before sending, check that each person agreed to marketing texts and has not opted out, and keep to 10 am to 7 pm, Monday to Saturday, no legal holidays. Leave out new clients until you have read their answers on bites, health, age and vaccines, and any pet that has died. When someone says yes, ask "any change in health, or any bite, since last time?" before you confirm.

> Hi [Name], [Groomer] from [Business]. A spot opened in [area] this [Thursday], arriving [2:00-2:45]. Want it for [Coco]? Reply with any change in health, or any bite, since last time. First reply that's clear to book gets it. If unwell, call your vet instead. Reply STOP to opt out.

Send to waitlisted people in that zone only, three at a time, not the whole list.

### I. Pull-forward for a neighbour

> Hi [Name], [Groomer] from [Business]. I'll be on your street this [Thursday] with a gap at [1:00-1:45]. [Milo] is due the following week; want me to do him then instead? Reply with any change in health, or any bite, since last time, and I'll confirm. If he's unwell, call your vet instead. Reply STOP to opt out.

Do not say whose house you are at.

### J. Running late

> Hi [Name], [Groomer] from [Business]. The stop before [Bella] needed extra time. My new arrival window is [11:15-11:45]. Sorry for the shift. Reply if that no longer works and I'll find another time.

## Arrival-window confirmation template

> [Business]: [Bella]'s groom is [Thu, date]. I'll arrive between [10:00 and 10:45] and text when I'm 15 minutes away. Please have [Bella] indoors and the driveway clear. Any change in her health, or any bite, since last time? Tell me here. Reply C to confirm.

## Website and Google Business Profile wording

Service-area section:

> **Where and when we come to you**
> North [City] (zips ...): Mondays
> West [City] (zips ...): Tuesdays
> ...
> Outside these areas? Ask; a travel fee of $15-$45 may apply, or we may be able to add you to an alternate-week route.

Publishing the days pre-qualifies inquiries and cuts back-and-forth. Prompt to generate it:

```
Turn this zone table into a short service-area section for my website
and a 300-character Google Business Profile post: [table]. Plain tone,
no exclamation marks, name the neighbourhoods residents actually use
(I will list them: [names]).
```

## Fleet template: daily route card

| Field | Example |
|---|---|
| Van / groomer | Van 2 / Jess |
| Zone | West |
| Start / end | Yard, 7:30 / Yard by 5:45 |
| Stops in order | ID, pet, window, service minutes, fee flags |
| Dump/refill | After stop 4, [location] |
| Planned drive minutes / miles | 95 / 40 |
| Actual (groomer fills in) | ___ / ___ |
| Notes | Parking, behaviour flags. Keep gate and alarm codes in the booking app, not on the card |

## How a groomer makes money with this

1. Use scripts A and B at every rebooking for one cycle; that migration is where the roughly 85 minutes a day comes from.
2. Send script C to your orange list: each client either pays $15-$45 a visit or moves to a day when you are nearby anyway.
3. Load Prompt 4's rules into whatever answers your phone and DMs, so new bookings stop breaking the route.
4. Use G, H and I every week in your thinnest zone (H and I to opted-in clients only). Two same-street pairs a week saves roughly 20-30 minutes of driving (unsourced estimate) and fills gaps.
5. Run Prompt 1 every Friday; act on the top change it finds.
