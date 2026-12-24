---
title: Shared Calls and Overflow for 2 to 5 Shops - Rules, Scripts, Log and Stop Rules
domain: ai
type: ai-multi-location-and-franchise-ops
angle: shared-calls-for-small-groups
applies_to: [multi-location]
revenue_lever: acquisition
related: [_overview.md, centralized-ai-contact-center.md, central-person-cost.md, weekly-table-for-2-to-5-shops.md, playbook.md, ../ai-receptionist-and-phone/vendor-comparison.md, ../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/routing-and-overflow.md, ../../risks-and-compliance/call-recording-consent.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Shared calls for 2 to 5 shops

You do not need a call center to help each other's phones. You need a ring order, a rule for who may be offered another shop, and a shared list of openings. Start with people. Add AI to the calls that people still miss.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Three stages

| Stage | Set-up | Move on when |
|---|---|---|
| **1. People only** | Unanswered calls roll from the shop to its sister shop, then voicemail. Shared openings sheet | You have two weeks of counts and calls still go unanswered |
| **2. AI after hours, one shop** | AI answers when closed, at the shop missing the most calls that has open slots | 50 calls heard, no wrong price or wrong shop |
| **3. AI as last ring** | Shop, then sister shop, then AI. One shop at a time | Four clean weeks per shop |

Many groups of two or three can stop at stage 1 or 2.

## Ring order

| Time | First | Then | Last |
|---|---|---|---|
| Open hours | The shop dialed, 4 rings | Sister shop's front desk, 3 rings | AI or voicemail with a text back |
| Both desks at peak (8-10, 3-5) | The shop dialed, 3 rings | AI or voicemail | |
| Closed | AI or voicemail; both give the nearest emergency vet's number | | Morning callback list (never for a hurt or sick pet) |

Skip the sister ring at peak. Two busy desks just double the ringing. Call forwarding must show **which shop was dialed**, or the person answering will greet with the wrong name. Test this with your phone provider first.

## Who may be offered another shop

| Caller | Rule |
|---|---|
| New client, home shop opens within 7 days | Ask about bites, health, age, vaccines and mats. If clear, book the home shop. Say nothing about others |
| New client, longer wait | Offer the sister shop **once** |
| Existing client | Ask "any change in health, or any bite, since last time?" If clear, usual shop and groomer first. Mention the other shop only if they ask for something sooner |
| Medical note, bite history, very nervous, or a cat | Do not move. The home shop's manager calls back |
| Complaint, injury, refund | Home shop's manager, at once. Pet hurt or unwell: tell them to call a vet now, first |
| Asked for a groomer by name | That groomer's next date, or a waitlist |

This page is for shops with **one owner**.

**Different owners?** You are separate businesses. Keep it to passing on calls and messages: "We're full this week. Here is another groomer's number." Do not agree prices, and do not divide clients or areas between you. Agreements like that between competitors can raise antitrust problems (general knowledge, not legal advice). The caller chooses where to go, and either shop may serve them later. Do not share the openings sheet or client records, and ask a lawyer before you set up more than simple referrals ([referral wording](../../../05-lead-conversion/pet-industry-specifics/less-typical-grooming-businesses/table-and-booth-renters.md)).

**Franchisees?** Follow your franchise agreement and ask the franchisor. Do not make side deals with other franchisees about clients or areas ([ownership and consent](../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/franchise-lead-ownership-and-consent.md)).

## The openings sheet

If your software shows every shop's calendar, use that. If not, each manager updates one row at 8:00 and 1:00:

| Shop | Next small-dog opening | Next large or doodle | Can take today | Not taking | Updated |
|---|---|---|---|---|---|
| Northgate | Jan 14 | Jan 20 | 0 | Cats | 8:02 |
| Eastfield | Jan 6 | Jan 9 | 0 | Cats | 8:05 |
| Lakeview | Dec 29 | Dec 30 | 2 baths | Over 90 lb | 7:58 |

A row older than one working day must not be offered. The person or bot says "I'll have Lakeview confirm by text" instead.

## Words

**Answering a sister shop's call**
> "Thanks for calling [Eastfield], this is [Jo]. I'm helping their desk while they're with a dog. Is this for a dog we already know?"

**Offering the other shop, once** (after you have asked a new client about bites, health, age and vaccines)
> "Before I give you a time: any bites or snapping, health problems, how old, vaccines up to date, any mats?" *If all clear:* "Eastfield's first opening is [Wednesday the 6th]. Our Lakeview shop, about [15] minutes away, has [Tuesday the 29th]. Same prices. Which would you prefer?"

Say "same prices" only if it is true. If they hesitate, book the first shop.

**Handing back**
> "[Eastfield]'s manager looks after Biscuit's notes, so I'd like her to call you by [3 pm]. What's the best number?"

**Text after an unanswered call** (reply to their call, no offer in it)
> Hi, it's [Salon] Eastfield. Sorry we missed you. What can we help with? Reply here or we'll call by [time]. If your pet is hurt or ill, please call a vet now.

## Instructions for an AI agent

```
You answer for [GROUP]. Shops: [NAMES]. You will be told which was dialed.
1. Greet with that shop's name, say you are an automated assistant and, if
   calls are recorded or transcribed, say so.
2. Ask: new or existing client? What is it about?
3. Existing client: ask "any change in health, or any bite, since last time?" If yes,
   offer no date; the manager calls. If no, offer their usual shop only.
4. New client: first ask the pet's age, whether vaccines are up to date, any
   bites, and any health problems. Then offer the dialed shop. If its next opening is more than 7
   days away, offer ONE other shop, once, with its driving time from the
   sheet. If they hesitate, go back to the dialed shop. Say the manager will
   check the answers and confirm. Puppy or missing vaccines: offer no date,
   take a message for the manager.
5. Never move to another shop: any medical note, bite, nervous dog, cat,
   or request for a named groomer. Take a message for the manager.
6. Hurt or sick pet: first say "Please call your vet or an emergency vet now."
   Offer no time. Then connect to [MANAGER MOBILE]. Complaint: connect there too.
   A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or
   maggots: say "Please have a vet see this first." Offer no time; tell the manager.
7. Read prices and openings only from the sheet. If a row is missing or
   older than one working day, say the shop will confirm by text.
8. If a pet has died, say you are sorry, offer nothing, and tell the manager so
   messages stop.
9. Before ending, repeat the shop name, street, date and time.
```

Line 8 prevents the most expensive mistake: a client standing at the wrong door.

## The log

Every call answered away from its own shop gets one line.

| Time | Dialed | Answered by | New? | Outcome | Booked at | Next step, who |
|---|---|---|---|---|---|---|
| 9:12 | Eastfield | Lakeview desk | Yes | Booked Dec 29 | Lakeview | None |
| 9:40 | Eastfield | AI | No | Asked for Dana | Waitlist | Eastfield calls by noon |
| 10:05 | Northgate | Lakeview desk | Yes | Wanted Northgate, 16 days | Northgate | None |

Count on Fridays: calls rolled over, booked, booked at another shop, callbacks missed.

## What it is worth

Use your own counts in this line:

**Missed calls x 30% want to book x 50% would not have called back x share you book x $74.80**

At five missed calls a day, 300 days and an AI that books 33%, that is about 74 bookings and **$5,550 a shop a year**, before cost and only with open slots. The [central person file](central-person-cost.md) sets this against the price of AI and of staff. Moving an existing client from one shop to another adds nothing, so do not count it.

## Before you buy a phone agent

Published prices for small plans are in the [vendor comparison](../ai-receptionist-and-phone/vendor-comparison.md). Ask each vendor, and test it on a trial:

1. Can one account answer several numbers and know which was dialed?
2. Is the price per number, per shop or per minute?
3. Can it see two calendars, or only one? If only one, it takes requests and a person books.
4. Can I turn off one shop without the others?
5. Where do recordings live, and for how long? ([consent rules](../../risks-and-compliance/call-recording-consent.md))

## Stop rules

| If this happens | Do this |
|---|---|
| A client goes to the wrong shop | Turn off cross-shop offers that day. Restart after ten clean test calls |
| A wrong price is quoted | Correct the sheet, call the client, honor the quote if reasonable |
| An urgent call reached nobody | AI off until the transfer works, tested twice |
| More than one callback in ten is late in a week | Stop adding shops. Fix the callback duty |
| The sister desk's own answer rate drops 5 points | Remove the sister ring at that time of day |
| Recovered bookings leave less than the tool costs for two months | Cancel |

## How a groomer makes money with this

- Roll missed calls to your quieter desk this week. It costs little and shows how many calls you really miss.
- Offer the sister shop to new clients only, once, when the wait is over a week.
- Add AI after hours at one shop before paying for all of them.
- Read the log on Friday. Late callbacks lose more money than a poor script.
