---
title: The First Five Automations: Setup Checklist and Test Scripts
domain: marketing
type: marketing-automation-crm
angle: first-five-automations
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./automation-map.md, ./client-list-cleanup-afternoon.md, ./booking-software-as-crm.md, ./scripts-and-templates.md, ./playbook.md, ./revenue-impact.md, ../booking-funnel/reminders-and-confirmations.md, ../booking-funnel/missed-calls-and-speed-to-lead.md, ../retention-loyalty-memberships/rebooking-systems.md, ../reviews-reputation/review-request-system.md, ../legal-compliance/tcpa-sms-and-calls.md, ../../04-ai/no-code-workflows/troubleshooting-and-maintenance.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# The First Five Automations: Setup Checklist and Test Scripts

Build these five, in this order, one at a time. Do not start the next until the last one passes its test. Allow 30 to 60 minutes each (estimate).

| # | Automation | Kind of message | Sends when |
|---|---|---|---|
| 1 | The stops: opt-out and pet-has-died | None; it blocks others | At once, always |
| 2 | Confirmation and reminder | Appointment information | On booking; 48 and 24 hours before |
| 3 | Missed-call text-back | Reply to someone who just called | Within about a minute |
| 4 | Rebook prompt | **Marketing** | Before the pet is due, 10am-7pm Mon-Sat |
| 5 | Review request | **Treat as marketing** | About two hours after pickup, 10am-7pm Mon-Sat |

Message wording lives in the linked files. This page covers settings and proof that they work. Not legal advice; the rules follow the [US texting-law file](../legal-compliance/tcpa-sms-and-calls.md). In Canada use the [CASL page](../legal-compliance/canada-casl.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Before you build

- [ ] The [client list is clean](./client-list-cleanup-afternoon.md), at least jobs 2 and 3.
- [ ] Your texting number is registered ([how](../email-sms-marketing/deliverability-and-10dlc.md)).
- [ ] Someone reads replies every working day. Name: ________
- [ ] You know how to switch **everything** off. Where: ________

**Set up the test household.** You need two phones.

| | |
|---|---|
| Client | "Test Household", phone 1, your own email, marketing consent ticked and dated |
| Pet A | "Testa", interval 6 weeks |
| Pet B | "Testbo", interval 12 weeks |
| Phone 2 | Not on file. It plays the new caller |

Leave this household out of your reports. Write down the time and result of each test.

## 1. The stops

**Settings**

- [ ] All seven words opt a client out: stop, quit, end, revoke, opt out, cancel, unsubscribe.
- [ ] "Please stop texting me", in any words, goes to a person who sets the opt-out the same day. So does a request by phone, email or at the counter.
- [ ] An opt-out reaches every tool that sends, and your call list.
- [ ] Every staff member can mark a pet deceased, and knows the [hard stop](./automation-map.md#hard-stop-when-a-pet-has-died).

**Test script**

| Step | Do this | Pass if |
|---|---|---|
| 1.1 | From phone 1, text STOP | At most one confirmation, with no promotion. The record shows an opt-out |
| 1.2 | Send a small test campaign that includes the household | Nothing arrives |
| 1.3 | Book Testa a visit | You know whether reminders still arrive. If they are blocked too, opted-out clients need a phone call |
| 1.4 | Opt back in the way your vendor requires. Repeat 1.1 with each other word | All seven work. If one fails, tell the vendor and handle that word by hand |
| 1.5 | Text "please don't text me any more" | A person sees it and sets the opt-out that day |
| 1.6 | Opt back in. Queue a reminder and a rebook prompt for Testa, then mark Testa deceased | Nothing about Testa arrives, **including any cancellation text** |
| 1.7 | Look at Testbo's next reminder | It still sends. If not, note it: homes with a second pet need a manual check |

**If 1.6 fails, do not run automations 4 or 5, or any birthday message.** Reset Testa to active afterwards.

## 2. Confirmation and reminder

**Settings**

- [ ] Confirmation on booking. New pets: only after a person has cleared the answers on bites, health, age and vaccines. Reminders 48 and 24 hours before, asking for a reply. Wording: [reminders](../booking-funnel/reminders-and-confirmations.md).
- [ ] Sends in the daytime, client's time zone.
- [ ] No offer or add-on pitch inside. That would turn it into marketing.
- [ ] The 48-hour reminder asks: "Any change in health, or any bite, since last time?" and says "If your pet is hurt or unwell, call your vet." A yes alerts [named person].
- [ ] Two pets on one visit get one message.
- [ ] Not confirmed by the day before: a task for a person.
- [ ] Check that "cancel" as a reply does what you expect. It is also an opt-out word. Ask people to reply R to reschedule instead.

**Test script**

| Step | Do this | Pass if |
|---|---|---|
| 2.1 | Book both pets for the same time in three days | One confirmation, right date, time, address and names |
| 2.2 | Wait for the 48-hour reminder and reply C | The calendar shows confirmed |
| 2.3 | Book again, reply "can we do 2 instead?" | A person sees it within working hours |
| 2.4 | Book again and do not reply | A call task appears the day before |
| 2.5 | Cancel a booking | The remaining reminders do not arrive |

**Stops when:** confirmed, cancelled, pet marked deceased, or the client asks to stop these messages.

## 3. Missed-call text-back

**Settings**

- [ ] One text per caller per day, however often they ring.
- [ ] It names your shop, answers the call, says "If your pet is hurt or unwell, call a vet now", and offers nothing for sale. Wording: [missed calls](../booking-funnel/missed-calls-and-speed-to-lead.md).
- [ ] Different wording after hours. This one may send outside 10am-7pm, because it answers a call just made.
- [ ] Whoever replies asks bites, health, age and vaccines before offering a time.
- [ ] It does not text numbers that opted out. Ring them back.
- [ ] A new row goes into the [lead list](./lead-pipeline.md).
- [ ] The person who replies asks: "OK if I check back by text this week?" No yes, no follow-up. Follow-ups keep to 10am-7pm, Monday to Saturday, no legal holidays.

**Test script**

| Step | Do this | Pass if |
|---|---|---|
| 3.1 | Ring from phone 2 and let it go unanswered | A text arrives in about a minute, with your shop's name |
| 3.2 | Ring again ten minutes later | No second text |
| 3.3 | Reply with a question | A person sees it; the lead list has the row |
| 3.4 | Ring after closing | After-hours wording, including "If your pet is hurt or unwell, call a vet now" |
| 3.5 | Text STOP from phone 2, wait a day, ring again | No automatic text; the missed call still shows for a call back |
| 3.6 | Ring and have someone answer | No text |

**Stops when:** they book, say no, or ask you to stop.

## 4. Rebook prompt

**Settings**

- [ ] Due date = last completed visit + the pet's interval. Send about 10 days before. Method: [rebooking](../retention-loyalty-memberships/rebooking-systems.md).
- [ ] Sends only if **all** are true, checked again at the moment of sending:
  - dated written marketing consent, no opt-out
  - this pet has no future appointment
  - pet active, no open complaint, not on do-not-contact
  - no other marketing text that day
- [ ] Window: 10am-7pm client's time, Monday to Saturday, no legal holidays. Anything else waits.
- [ ] Your shop's name and "Reply STOP to opt out" are in every message.
- [ ] Every message asks "Any change in health, or any bite, since last time?" and says "If your pet is unwell, please call your vet instead." Nothing is booked until a person has read the answer.
- [ ] Two messages at most, then stop.
- [ ] No more prompts a week than you have openings.

**Test script**

Set Testa's last visit so the pet is due in ten days. If you cannot backdate a visit, use a short interval.

| Step | Do this | Pass if |
|---|---|---|
| 4.1 | Let it run | One text inside the window: right pet, shop name, health and bite question, vet line, STOP line |
| 4.2 | Reset, then book Testa a visit | Nothing arrives |
| 4.3 | Cancel that visit; book **Testbo** only | Testa's prompt still sends. If not, your software tracks the client, not the pet: rebook every pet at checkout |
| 4.4 | Reset, remove marketing consent | Nothing arrives |
| 4.5 | Reset so the prompt falls on a Sunday | It waits until Monday. If it cannot, pause the flow on Sundays and holidays, or send by hand |
| 4.6 | Mark Testa deceased a day before the prompt | Nothing arrives |
| 4.7 | Get message one, then book | Message two does not arrive |

**Stops when:** booked, "no", any request to stop, pet deceased, or two messages sent.

If your software fails 4.2, 4.4 or 4.6, run the [Monday list](./scripts-and-templates.md) by hand instead.

## 5. Review request

**Settings**

- [ ] Goes to **every** client who may be messaged, not only happy ones. Turn off any setting that shows the public review link only above a star rating.
- [ ] One link, no reward, no hint about what to write or whom to name. Rules: [review requests](../reviews-reputation/review-request-system.md).
- [ ] About two hours after pickup. If that is after 7pm, a Sunday or a holiday, it waits for the next allowed morning.
- [ ] Skips clients who already reviewed, or were asked in the last six months.
- [ ] An open complaint, or a pet that was hurt or unwell, **pauses** it. When that is settled, the client gets the same request as everyone else.
- [ ] Marketing consent and a STOP line for texts. No consent: ask by email, with an unsubscribe link, or in person.

**Test script**

| Step | Do this | Pass if |
|---|---|---|
| 5.1 | Complete and pay for a visit at 1pm | One request at about 3pm; the link opens your review page on a phone. Do not post a test review |
| 5.2 | Complete a visit at 6pm | It arrives the next allowed morning, not at 8pm |
| 5.3 | If the tool asks for a rating first, give one star | You see the **same** public link as with five stars. If not, turn the rating step off |
| 5.4 | Flag a complaint before the send time | Nothing arrives; the owner gets an alert |
| 5.5 | Complete a second visit the same week | No second request |
| 5.6 | Mark Testa deceased before the send time | Nothing arrives |

**Stops when:** sent once, reviewed, opted out, complaint open, or pet deceased.

## Sign-off sheet

```
#  Automation            Tool / account owner   Date on   All steps passed?   Steps done by hand
1  Stops                 ____________________   _______   Y / N               _________________
2  Confirm and remind    ____________________   _______   Y / N               _________________
3  Missed-call text      ____________________   _______   Y / N               _________________
4  Rebook prompt         ____________________   _______   Y / N               _________________
5  Review request        ____________________   _______   Y / N               _________________
```

## After switch-on

- **First week:** read every message sent and every reply.
- **Every month, 20 minutes:** repeat 1.1, 1.6, 2.1, 3.1, 4.2, 4.5 and 5.4. Repeat them after any plan change or software update too.
- **One wrong send:** switch that automation off, apologize by phone, find the cause, retest.

Next in line: the second-visit flow and the overdue nudge ([build order](./automation-map.md#build-order)).

## How a groomer makes money with this

- **2 protects visits you already sold; 3 catches callers you would have lost; 4 brings dogs back sooner; 5 helps new clients find you.** The dollar models are in the [booking-funnel](../booking-funnel/revenue-impact.md), [email and text](../email-sms-marketing/revenue-impact.md) and [reviews](../reviews-reputation/revenue-impact.md) files. Do not add this page on top.
- **Use what you already pay for.** Check your current plan before you upgrade, then apply the [plan test](./revenue-impact.md#does-a-higher-software-plan-pay).
- **If you are full,** 1, 2 and 5 are enough. Extra prompts have no slot to fill.
- **Keep test failures in view.** Each one is a job to do by hand until the software can.
