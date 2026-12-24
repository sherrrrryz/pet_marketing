---
title: Backfill workflow — refilling a slot within minutes of it opening
domain: ai
type: no-show-prediction-and-prevention
angle: backfill-workflow
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./no-show-economics.md, ./reminder-sequences.md, ./risk-scoring-methods.md, ./tools-and-vendors.md, ./prompts-and-templates.md, ../ai-booking-and-scheduling/, ../mobile-route-optimization/, ../../ai-x-pet-marketing/ai-rebooking-and-winback/, ../../no-code-workflows/, ../../../01-marketing/email-sms-marketing/, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../../05-lead-conversion/general/waitlists-and-full-book/cancellation-backfill.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Backfill workflow

Prevention will never reach zero. Dogs get sick, cars break down, and a good policy encourages people to cancel early, which means more openings arriving with notice. Backfill is the routine that turns those openings back into revenue. The economics are simple: every refilled slot brings back a full ticket ($80 salon, $115 mobile in this folder's examples; a commission salon keeps about $34 of its $80), and the only inputs are a list and ten minutes.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The three ingredients

1. **Early warning.** Reply-to-cancel reminders sent before the policy window closes ([reminder-sequences.md](./reminder-sequences.md)), so openings arrive 48-72 hours out, not at 8 am on the day.
2. **A standing short-notice list.** People who have said, in advance, "text me if something opens".
3. **A fixed routine** that anyone on the team can run in under 15 minutes.

## Building the short-notice list

Aim for 20-40 names per groomer for a salon, and 8-15 per service zone for mobile (unsourced estimates; the point is to have several candidates for any given opening). Sources:

- **Ask at booking.** When someone takes a date three weeks out: "Would you like an earlier spot if one opens? I'll text you and ask about any health change or bite; the first reply that's clear to book gets it." Get the yes to marketing texts in writing (a ticked box on their form or a texted reply), then add the tag. No written yes means you phone instead.
- **Online booking waitlist.** Turn on the waitlist request in your booking flow if your software has one.
- **Overdue regulars, if they agreed to marketing texts or asked for early openings.** Clients past their usual interval (a 6-week dog now at week 8). These are the easiest yeses; the list comes from your rebooking report (see [`../../ai-x-pet-marketing/ai-rebooking-and-winback/`](../../ai-x-pet-marketing/ai-rebooking-and-winback/)).
- **Flexible people.** Retirees, people who work from home, clients within five minutes of the shop. Tag them "short-notice OK" once they agree in writing to texts about openings.
- **Quick services.** Bath-and-tidy and nail clients can fill a slot too short for a full groom.

New clients join the list only after a named person has read their answers on bites, health, age and vaccines. Regulars can be offered times if their vaccines are current; when one says yes, ask "Any change in health, or any bite, since last time?" and have a person review a yes before you confirm.

For each person record: pet, size, usual service and duration, usual groomer, days/times they can do, zone (mobile), and the date they were added. Prune every quarter.

## The routine when a slot opens

**Minute 0: define the opening.** Day, start time, length, groomer, and for mobile the stop before and after. A 90-minute gap fits a small-breed full groom or two baths, not a standard poodle.

**Minute 2: rank candidates.** Filter the list by fit, in this order:
1. Fits the time available (service duration at or under the gap).
2. Groomer match (dogs that need a specific groomer first).
3. For mobile: closest to the route. A fill that adds 30 minutes of driving can cost more than it earns.
4. Most overdue, then highest ticket, then longest on the list.

**Minute 5: wave 1.** Text the top three to five, individually (not a group text). An offer of a slot is marketing: send it only to people who agreed to such texts and have not opted out (check again before each wave), 10 am-7 pm Monday to Saturday, not on legal holidays. Outside those hours, phone instead. First reply wins.

```
[SALON]: Hi [FIRST NAME], a spot just opened for [PET] with [GROOMER] on
[DAY] at [TIME]. Want it? Reply with any change in health, or any bite, since last time. First reply that's clear to book gets it. If unwell, call your vet instead.
Reply STOP to opt out.
```

**Minute 20: wave 2.** No taker: text the next five to ten. For same-day or next-day openings, shorten the wait to 10 minutes.

**Minute 40: wave 3, wider net.** Post to an Instagram or Facebook story ("One opening tomorrow at 2 pm, small or medium dog, text us. We ask a few health and safety questions before we confirm"; ask anyone new about bites, health, age and vaccines, and read the answers before you give them the slot), and text overdue clients not on the list. Keep it to people who have agreed to texts from you; a blast to your whole client list is marketing and carries the stricter consent rules described in [`../../risks-and-compliance/`](../../risks-and-compliance/).

**If a reply says the pet is hurt or ill,** phone at once, send them to a vet and offer no slot. If the pet has died, stop every message.

**On a yes.** Ask "Any change in health, or any bite, since last time?" and check that vaccines are current. If the answer is yes or vaccines have lapsed, a person decides before you book. Otherwise book it, reply to confirm, and send a short note to anyone else who answers afterwards:

```
Thanks [FIRST NAME]! That one was snapped up a minute ago. I'll text you
about the next opening too. I also have [NEXT AVAILABLE]: any change in
[PET]'s health, or any bite, since last time? If [PET] is unwell, please call your vet instead.
```

That last line converts a near-miss into a normal booking surprisingly often (unsourced judgment).

**If nothing fills.** Use the time: move a later dog earlier and release the end of the day, offer an upgrade (de-shed, teeth brushing) to a dog already in the salon, or do the admin you would otherwise do at night. For mobile, re-run the route.

## Should a last-minute slot be discounted?

Generally no. A discount trains clients to wait for cancellations. Offer convenience (an earlier date) as the reward. If you want a sweetener, make it a small add-on, such as a free nail grind, costing you three minutes and not $15 of price. Do not charge the cancelling client a fee if you refill their slot ([deposit-and-policy-automation.md](./deposit-and-policy-automation.md)).

## What the software does for you (checked December 2026)

| Platform | Waitlist behavior | Source |
|---|---|---|
| **MoeGo** | "Intelligent waitlist" on Growth plans and up. When a slot opens, it highlights matching requests and shows up to four recommended requests per slot. Salons are ranked first-come-first-served; mobile is ranked by shortest driving distance and time, with drive estimates shown. The help article describes staff-side recommendations; I found no statement that clients are texted automatically, so assume you press send. | [MoeGo help: waitlist](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist); [MoeGo pricing](https://www.moego.pet/pricing) |
| **Square Appointments** | Waitlist on Plus or Premium. A setting under Online Booking > Settings notifies clients automatically when a cancellation, reschedule or no-show creates an opening that matches their stated availability; booking through the link removes them from the list. Limits: no client is notified more than once in six hours, and same-day openings may not notify if you require advance booking. Community posts report cases of notifications not firing, so test it. | [Square help: waitlist](https://squareup.com/help/us/en/article/7923-waitlist-with-square-appointments) |
| **Vagaro** | Waitlist with several fill modes, including business-picks and first-in-line/instant-book styles. | Described in Vagaro's learning articles; mode details not verified |
| **Gingr** | Staff are alerted when a cancellation fits a waitlisted client and confirm the booking themselves. Not mentioned on the [pricing page](https://www.gingrapp.com/pricing), so ask which plan includes it. | [Gingr blog](https://www.gingrapp.com/blog/how-gingrs-waitlist-feature-keeps-you-fully-booked) — vendor description, not tested |
| **DaySmart Pet** | Waitlist in the new cloud site, not Cloud Classic: drag an entry onto the calendar and convert it. No automatic client notice is described, so you text or call. Steps in [platform-setup-walkthroughs.md](./platform-setup-walkthroughs.md). | [DaySmart Pet help](https://help.daysmartpet.com/en/articles/9301907-waitlist-management) |

Automatic notification is convenient but blunt: it cannot tell that a 90-minute gap will not fit a matted doodle, or that a mobile fill is 25 minutes off-route. For grooming, software-suggested candidates with a human pressing send is usually the better setup.

## Where an LLM helps

If your software has no waitlist, or its matching ignores dog size and duration, keep the short-notice list in a spreadsheet and paste it into a chat assistant with the opening. It will rank candidates against your rules and draft the personalized texts in seconds (prompt in [prompts-and-templates.md](./prompts-and-templates.md)). Use client IDs and pet details, not names; leave names and phone numbers in your own system.

A step further is a no-code automation: when an appointment's status changes to cancelled, a workflow looks up matching waitlist rows and prepares draft texts for your approval. That build is covered in [`../../no-code-workflows/`](../../no-code-workflows/). Keep a person approving the sends.

## Mobile-specific rules

- Keep the short-notice list by zone and by day ("Tuesdays I'm in Northside").
- A cancellation in the middle of a route is best filled by a neighbor of the stop before or after. Ask regulars if they know someone on the street; a two-dog stop at one address is the ideal fill.
- If the gap cannot be filled near the route, pull the later stops earlier (text them first) and finish early or add an end-of-day stop near home.
- See [`../mobile-route-optimization/`](../mobile-route-optimization/).

## Worked example

Three-groomer salon after prevention is in place: 16 slots open a month (4% of 396).
- No routine: perhaps 2 refill by luck (unsourced estimate). Recovered: $160.
- With the routine at a 35% fill rate: 5.6 refilled x $80 = $448 a month. The gain over luck is $288 a month, about $3,500 a year of revenue or $1,500 kept after groomer pay, for roughly 16 x 10 minutes = under 3 hours of front-desk time a month. That is about $45 kept per hour of effort.

The list itself is covered in [waitlists and filling the gaps](../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md) and [cancellation backfill](../../../05-lead-conversion/general/waitlists-and-full-book/cancellation-backfill.md).

## How a groomer makes money with this

1. Start the list this week: ask every client who books more than two weeks out whether they want an earlier slot if one opens. Get a written yes to texts, then tag them.
2. Add overdue regulars who agreed to marketing texts as a second source and refresh it every Monday, taking off anyone who has opted out.
3. Print the wave routine and the two texts above; put them at the front desk.
4. Check what your software's waitlist actually does before any client is on it: add yourself, cancel a test appointment and see what you are sent.
5. Log every opened slot and whether it was refilled. Backfill rate is one of the seven numbers in [metrics-and-mistakes.md](./metrics-and-mistakes.md).
