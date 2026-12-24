---
title: "Setting Up the Automations That Matter"
domain: pet-marketing
type: grooming-marketing-software-stack
angle: automation-setup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, automation-names-by-vendor.md, ../reminders-email-sms-winback/reminder-sequences.md, ../reminders-email-sms-winback/rebook-nudge-templates.md, ../reviews-and-reputation/review-request-system.md, ../marketing-compliance-and-legal/sms-tcpa.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Setting up the automations that matter

Six messages, in build order, for any system. What each vendor calls them, and where they sit, is in [automation names by vendor](automation-names-by-vendor.md). Fuller wording is in the linked template files; the short texts here are safe defaults. Timings are working defaults (unsourced estimates) unless a sibling file sources them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Before you switch anything on (about two hours)

1. **Fix intervals.** Sort clients by last visit and correct the interval on the 60 most regular dogs. A nudge built on the default is wrong for most coats ([interval table](../reminders-email-sms-winback/rebook-nudge-templates.md)).
2. **Check two-dog homes.** If the system stores one interval per client, use the shorter of the two and note the other dog.
3. **Split consent in two.** Appointment messages and marketing messages need separate fields, with a date and a source. A mobile number on file is not permission for marketing texts ([texting rules](../marketing-compliance-and-legal/sms-tcpa.md)).
4. **Pick one sender.** Turn off reminders in any other tool.
5. **Set sending hours:** marketing 9 a.m. to 8 p.m. in the client's time zone, from noon on Sundays.
6. **Name the inbox owner.** Every message below invites a reply.
7. **Add yourself as a test client** with a test dog, a six-week interval and marketing consent.

## Which messages need marketing consent

| Message | Treat as | Who gets it by text | Everyone else |
|---|---|---|---|
| Confirmation, reminder, ready for pickup | Appointment message | Clients who gave a number for appointments | Email or call |
| Review request | Marketing, to be safe | Clients with marketing consent | Same request by email or printed card |
| Rebook nudge, win-back | Marketing | Clients with marketing consent | Email with an unsubscribe link, or a personal call |

**Canada:** the last column does not hold. Rebook and win-back emails need consent as well. A paid visit in the last two years counts as consent; phone anyone older who has not said yes ([Canadian rules](../marketing-compliance-and-legal/canada-marketing-rules.md#texts-and-emails)).

MoeGo sorts them the same way: its help page puts rebook reminders, review requests and birthdays under marketing, which needs the client's authorization ([MoeGo help](https://help.moego.pet/en/articles/12913600-how-notifications-are-categorized-service-related-vs-marketing), checked 2026-12-24).

## 1. Booking confirmation

- **Trigger:** appointment created or moved. **Send:** at once. **Who:** everyone.
- **Must contain:** dog, date, time, address or arrival window, change deadline.
- **Leave out:** offers and add-on prices, which turn it into marketing.
- **Test:** book, move and cancel your test dog. You should get three different messages, not one or five.

> [Business]: [Dog] is booked [day, date, time]. To change it, reply here at least [24] hours ahead. If [he/she] is ill or hurt, or has bitten anyone, tell us first. Reply STOP to opt out.

## 2. Reminder with a reply to confirm

- **Trigger:** 48 hours before if your change deadline is 24 hours, 72 if it is 48; again at 24 hours if the system allows two.
- **Only one reminder available?** Choose three days. It leaves time to refill the slot.
- **Stop when:** the client confirms (except the 24-hour note, if you want it for all).
- **Human step:** a 5 p.m. list of tomorrow's unconfirmed dogs, with a name beside it.
- **Test:** reply with the confirm word, then with "yes please, see you then". Many systems accept only the bare keyword, so read replies.

Risk-based versions for new clients and past no-shows: [reminder sequences](../reminders-email-sms-winback/reminder-sequences.md).

## 3. Review request to every client

- **Trigger:** checkout completed. **Send:** 30 to 90 minutes later, or that evening if it goes out with a report card ([system](../reviews-and-reputation/review-request-system.md)).
- **Who:** every client after a completed visit, at most once every six months. Apply the six-month rule by date only. Never hold a request back because a visit went badly, or because you expect three stars.
- **Must contain:** the public review link in the first message, plus a way to reply privately. No star question first, no reward, no suggested wording.
- **Leave Yelp out.** It asks businesses not to request reviews ([Yelp](https://trust.yelp.com/recommendation-software/)).
- **Test:** if your tool asks for a rating, answer 1. If the Google link does not arrive, the tool filters. Turn it off and put the link in an ordinary post-visit message ([gating audit](../../04-ai/ai-x-marketing/ai-review-management/review-gating-audit-of-grooming-software.md)).

> [Business]: thanks for bringing [Dog] in today. An honest review helps other owners find us: [link]. Something not right? Reply here and I'll read it. If [Dog] is hurt or unwell, please call your vet or an emergency vet now. Reply STOP to opt out.

## 4. Rebook nudge

- **Trigger:** due date minus 7 to 14 days, with no future booking. **Repeat:** once, 7 days after the due date.
- **Exclude:** no marketing consent, open complaint or injury, dogs known to be ill, dogs already booked, dogs marked deceased, clients you have declined.
- **Stop when:** a booking is made or the client answers "not now". Log a new date if they give one.
- **Test:** give your test dog a last visit five weeks ago. Then add a booking and confirm that the second nudge does not go.
- **Danger point:** many systems go quiet once the dog is overdue. Write down what yours does on day 1 after the due date.

> [Business]: [Dog] is due the week of [date]. Any change in [his/her] health, or any bite, since last time? If not, I have [day, time] or [day, time]. Reply 1 or 2. Reply STOP to opt out.

## 5. Lapsed win-back

- **Trigger:** 25% past the interval (a six-week dog at seven and a half weeks), and at least seven days after the last nudge. If the tool counts only days, use 60 days for four- to six-week coats and 120 for the rest ([win-back](../reminders-email-sms-winback/win-back-campaigns.md)).
- **Pattern:** message 1 with no offer; message 2 with two real times, five days later if message 1 was an email and seven if it was a text; stop.
- **Later:** one more at twice the interval, with an add-on instead of a discount.
- **Exclude:** open complaints (call them), pets known to be ill or hurt (call and ask how they are), moved away, deceased, no consent.
- **Prepaid clients first.** Anyone with unused paid visits hears the balance, never a deadline: value they paid for does not expire.

> [Business]: hi [name], [Dog] was last in on [date]. Any change in [his/her] health, or any bite, since last time? If not, would [day, time] or [day, time] suit? If [he/she] is ill or hurt, please see your vet first. If you've found someone else, tell me and I'll close the file. Reply STOP to opt out.

> [Business]: [Dog] still has [2] paid grooms on file. They don't expire. Any change in [his/her] health, or any bite, since last time? If not, want one of them on [day]? Reply STOP to opt out.

**A "yes" to the health or bite question:** [named person] phones that client the same day. No time is held until it is settled; a hurt or unwell pet goes to a vet now. Set the tool to hand any free-text reply to that person, not to book it.

## 6. Missed-call reply

- **Trigger:** call unanswered. **Send:** within a minute, answering only what they asked for, and always ending "If your pet is hurt or unwell, please call your vet or an emergency vet now."
- Setup and wording: [missed calls](../../05-lead-conversion/general/missed-calls-and-after-hours/_overview.md).

## Rules that stop them colliding

1. No more than one marketing text per client in seven days.
2. A review request and a rebook nudge never go on the same day. If the client left without a booking, send the review request first and let the nudge wait for the due date.
3. STOP to any marketing text ends all marketing. Test it monthly ([STOP test](../marketing-compliance-and-legal/sms-tcpa.md)).
4. A client who opts out of texts still gets reminders by email or a call.
5. While a complaint or injury is open, pause that client's nudges and win-back and have a person call. The review request may wait until it is resolved, then goes out like everyone else's, whatever the outcome.

## Four-week rollout

| Week | Turn on | Watch | Do not go on until |
|---|---|---|---|
| 1 | Confirmation, reminder | Failed messages, confirm replies | Every booking this week got one |
| 2 | Review request | Replies, link clicks if shown | Your 1-star test showed the public link |
| 3 | Rebook nudge, regulars only | Bookings, opt-outs | No booked dog was nudged |
| 4 | Win-back, 20 dogs at a time | Replies, returns | You can answer replies the same day |

Turn off and check any automation that produces more than 2 opt-outs per 100 messages (unsourced threshold).

## Weekly ten minutes

- [ ] Failed and undelivered messages: fix the number or switch to email
- [ ] Replies with no answer
- [ ] Dogs past due with nothing booked, and who is contacting them
- [ ] Review requests sent against completed visits (gaps mean someone is choosing who gets asked)
- [ ] New opt-outs: any one message causing them?

## What it is worth, one example

A three-groomer salon with 300 active dogs switches on message 4. If it adds one visit a year for 30 of them, that is 30 × $38.25 = $1,148 of contribution ([inputs](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md); effect assumed). Message 5 on a list of 60 lapsed dogs, with a 10% return brings back six dogs. If half would have come anyway, that is three extra dogs at three visits each: 9 × $38.25 = $344.

## How a groomer makes money with this

1. Do the two hours of preparation first; wrong intervals waste every later step.
2. Build in the order above and run each test on your own phone.
3. Put the overdue list on one person's Monday. Software rarely covers the weeks after a dog goes past due.
