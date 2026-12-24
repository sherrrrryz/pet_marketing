---
title: What the bot says when you are fully booked
domain: ai
type: ai-lead-capture-chat-and-dm
angle: demand-capture-when-fully-booked
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related:
  - conversation-design-and-scripts.md
  - handoff-and-lead-qualification.md
  - revenue-impact.md
  - chat-transcript-mining.md
  - ../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/price-increase-modeling.md
  - ../../ai-x-pet-grooming/ai-booking-and-scheduling/waitlist-and-gap-filling.md
  - ../../no-code-workflows/no-show-backfill-waitlist.md
  - ../../../05-lead-conversion/general/waitlists-and-full-book/waitlist-playbook.md
  - ../../../05-lead-conversion/general/waitlists-and-full-book/capacity-signals-to-raise-price.md
  - ../../../05-lead-conversion/general/lead-qualification-and-bad-fit/referral-out.md
  - ../../../05-lead-conversion/pet-industry-specifics/lead-times-and-next-opening-problem/_overview.md
  - ../../../03-pet-marketing/price-increases-and-communication/_overview.md
sourcing: mixed
last_updated: 2026-12-24
---

# What the bot says when you are fully booked

A full book does not make inquiries worthless. Each one is a chance to fill a cancellation, replace a low-value client, build goodwill with another groomer, or prove that your price is too low. An agent set to "book now" wastes all four. This file is the agent setup for a full book. The list mechanics are in [waitlist-playbook](../../../05-lead-conversion/general/waitlists-and-full-book/waitlist-playbook.md), and filling a cancelled slot is in [waitlist-and-gap-filling](../../ai-x-pet-grooming/ai-booking-and-scheduling/waitlist-and-gap-filling.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Pick your setting

| Your calendar | Agent's job | Opening line |
|---|---|---|
| Next opening within 2 weeks | Book | Normal scripts |
| 3 to 6 weeks out | Book the first real opening, then add to the cancellation list | "Our first opening is around [DATE]. Before I ask for it: any bites or health problems, how old is your dog, and are vaccines current?" |
| Regulars fill everything, a few new clients a month | Qualify, then new-client list | "We take a few new clients each month from our list." |
| Closed to new clients | Refer out, count it | "We're not taking new clients right now. Here are two groomers we trust." |

**Screen first.** Before a held date or booking link, ask about bites, health, age and vaccines; a named person checks the answers.

**Then prefer a booked date to a waitlist place.** Someone with an appointment in five weeks is a client. Someone on a list is still shopping.

## What the bot says

**Booked out, but dates exist**

```
Thanks for asking about [DOG]! I'm [SALON]'s AI assistant. A full groom for
a [SIZE] [BREED] is usually $[X–Y]. Our first new-client opening is around
[DATE RANGE]. Before I send the booking link: how old is [DOG], are vaccines
current, and has there been any bite or health problem? I can add you to the
cancellation list as well, in case something opens sooner.
```

**Joining the list**

```
Happy to. Three quick things: which days and times work, how short a notice
you can take (same day, next day, or 3+ days), and is it OK if we text you
at this number when a spot opens? Also: [DOG]'s age, are vaccines current, and
any bites or health problems? We text a few people who fit; the first YES gets
it once we've checked nothing has changed. Reply STOP any time to come off the list.
```

**Confirmation**

```
You're on the list for [DOG]: [BREED], [SIZE], [DAYS], [NOTICE]. I can't
promise a date. [We usually have about X openings a month.] If you haven't
heard from us by [DATE], we'll check whether you still want to be on it.
```

**Closed, refer out**

```
I'm sorry, we aren't taking new clients at the moment, and I'd rather tell
you now than keep you waiting. [GROOMER 1, PHONE] and [GROOMER 2, PHONE] are
both good with [breed / size]. Please mention we sent you.
```

**Overdue or matted coat, no opening soon**

```
Thanks, that helps. I've sent this to [OWNER],
who'll message you by [TIME] about whether we can do a shorter visit sooner
or suggest someone who can see him this week. If you see sores, swelling or a
bad smell, or a mat is tight around a leg, tail, ear or neck, please see your vet
first, today if you can.
```

Never let the agent say "we're full" and stop, invent scarcity, promise a place in line it cannot see, or give a number like "half of people get in early" unless you have counted it. Consent to text about openings is not consent to receive promotions; see [texting rules](sms-text-back-and-google-profile-messaging.md). Not legal advice.

## Instructions to paste into the agent

```
MODE: FULL BOOK (reviewed [DATE]; next new-client opening is about [DATE]).
- Answer the question and give the price range first. Then state the wait.
- Before any booking link, ask about bites, health, age and vaccines.
  Any flag goes to [OWNER], with no link.
- Offer the booking link before the cancellation list.
- For the list, collect: dog's breed, size, last groom, days and times,
  shortest notice, mobile number, permission to text about openings,
  bites, health problems, age and vaccines.
  [Mobile business: ZIP code first.]
- Tag PRIORITY if: coat needs regular grooming AND the owner can do weekdays
  [AND ZIP is on an existing route day]. Do not tell the customer about tags.
- Never promise a slot, a position in line or a date you were not given.
- Bleeding, collapse, seizure, trouble breathing, cannot stand, a hurt eye: say to call a vet or
  [EMERGENCY VET, PHONE] now, then alert [OWNER].
- A mat tight round a leg, tail, ear or neck, sores, swelling, a bad smell, a new
  lump, a limp or not eating: say to see their vet first, then hand to [OWNER].
- Other severe matting or health issue, bite history: hand to [OWNER].
- Outside our area, size limit or services: use the referral list.
- Record every conversation with one outcome: BOOKED, WAITLIST, REFERRED,
  LEFT-WAIT (said the wait is too long), LEFT-PRICE, NOT-A-FIT, QUIET.
```

Change the date line every Monday. A bot quoting last month's wait is worse than one that gives none.

Priority tags should depend on the dog, the service, the schedule and the route, never on who the person is.

## Which list entries to call first

| Entry | Why |
|---|---|
| Curly or long coat, last groomed within 8 weeks, weekday-flexible | Up to 8 or 9 visits a year, predictable time |
| Puppy of a high-maintenance breed | Long future as a client |
| Two dogs in one home | One booking, two tickets |
| Can come the same day | Fills cancellations |
| One-time bath, Saturday only | Last |

Clean the list monthly. Text once: "[SALON]: Still want an earlier spot for [DOG]? Reply KEEP and we'll keep you on, or STOP to opt out." Remove people who do not answer, and keep every STOP on your do-not-text list.

## Partner referrals

Pick two or three groomers you would trust with your own dog, including one mobile if you are a salon, and one who takes giant breeds or cats if you do not. Call them:

> "We're booked out and I'd like to send people your way. Can you take new clients, and is there anything you don't do? And when you're full, or get a [doodle / cat / giant breed] you don't want, would you send them to us?"

Talk only about who can take which dog, never about prices or dividing up areas or clients. Give the customer the groomer's number. Do not give the groomer the customer's details unless the customer agrees. Tally what you send and what comes back; after three months, drop a partner who has gone quiet or drawn complaints. The vetting checklist is in [referral-out](../../../05-lead-conversion/general/lead-qualification-and-bad-fit/referral-out.md).

## Turn the count into a price decision

Most owners say "we turn away loads of people." A number is better. Count only **qualified** turn-aways: right breed, size and area, heard your price range, and could not be served in reasonable time. Remove duplicates and anyone who objected to the price.

```
MONTH: ____
New-client inquiries: __
Booked: __   Waitlist: __   Referred: __
Left because of the wait (after hearing the price): __
Left because of price: __   Not a fit: __
QUALIFIED TURN-AWAYS (waitlist not served + referred + left for wait): __
Weeks to next opening: __
```

Eight weeks of steady turn-aways plus a wait of three weeks or more is a good case for raising the price. The other signals, and published rules of thumb, are in [capacity-signals-to-raise-price](../../../05-lead-conversion/general/waitlists-and-full-book/capacity-signals-to-raise-price.md). A December rush alone does not count.

### Worked math: two-groomer salon (assumptions, not data)

240 grooms a month at $80. Groomers earn 50% commission; card fees are 3%; supplies $3 a dog. Owner keeps $80 − $40 − $2.40 − $3 = **$34.60** a groom.

Raise 10%, to $88. Owner keeps $88 − $44 − $2.64 − $3 = **$38.36**, or $3.76 more.

| Outcome | Grooms | Owner's margin | Change |
|---|---|---|---|
| Today | 240 | $8,304 | |
| Nobody leaves | 240 | $9,206 | +$902 a month |
| Lose 5%, not replaced | 228 | $8,746 | +$442 a month |
| Break-even | about 216 | about $8,304 | $0, with 24 fewer dogs to groom |

The salon can lose about 9.8% of its grooms before the owner is worse off. This is where the turn-away count matters. Losing 12 grooms a month is about 17 clients on a six-week cycle. If the log shows 18 qualified turn-aways a month, and a third would accept $88, that is 6 new clients a month, and the gap refills in about three months. Without the log, that is a hope. With it, it is an estimate you can check.

Your groomers benefit too: $4 more on every dog.

### Worked math: solo mobile van (assumptions)

110 stops a month at $115. A 10% increase is $11.50 a stop, or $11.16 after card fees. If every client stays, that is about **$1,227 a month** for the same driving. She turns away 9 qualified people a month. Losing five of her regulars would not leave the van empty for long, and she can replace them with clients on existing route days.

Test the new price on new clients first. They have never seen the old one. Then follow the notice steps in [price-increases-and-communication](../../../03-pet-marketing/price-increases-and-communication/_overview.md), and build your own model with [price-increase-modeling](../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/price-increase-modeling.md).

## The smaller win: filled cancellations

The same salon has 8 late cancellations a month and refills 2. With a list that records shortest notice, suppose it refills 5. Three more grooms is $240 in revenue and about $104 for the owner. That pays for a $39 tool, but it is an eighth of the possible gain from the price change. Do both, and expect most of the money to come from price.

If you are still full after a price increase, the same log is evidence for a hire or a second van.

## How a groomer makes money with this

1. Switch the agent to full-book mode today: price range first, screening questions second, first real date third, cancellation list last.
2. Record one outcome for every new inquiry for eight weeks, and count only qualified turn-aways.
3. If turn-aways are steady and the wait is three weeks or more, quote new clients 10% more for six weeks and watch how many still say yes.
4. Work out your break-even loss before announcing anything to regulars.
5. Agree on referrals with two groomers this week, so a "no" still helps the customer and may come back as the dogs you want.
