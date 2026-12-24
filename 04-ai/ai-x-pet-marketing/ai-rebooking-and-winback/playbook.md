---
title: Rebooking and win-back playbook — 14-day setup and weekly routine
domain: ai
type: ai-rebooking-and-winback
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, rebooking-cadence-by-coat-type.md, ai-timed-triggers.md, tools-and-vendors.md, winback-sequences.md, message-templates.md, metrics-and-benchmarks.md, ../../adoption-roadmap/first-week-quick-wins.md, ../../no-code-workflows/rebooking-reminder.md, ../../risks-and-compliance/compliance-checklist.md, ../../ai-x-pet-grooming/ai-client-communication-and-records/report-cards-and-post-groom-messages.md, ../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Playbook: 14 days to a working rebooking system

The order matters. Checkout first, due reminders second, win-back third. Total owner time is about 8-10 hours across two weeks, then 20-30 minutes a week.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Days 1-2: baseline and cleanup

1. **Export** completed appointments for the last 18 months and your client list ([ai-timed-triggers.md](ai-timed-triggers.md), step 1).
2. **Count four numbers** and write them down with today's date:
   - Active pets (at least one visit in the last 6 months)
   - Share of last month's visits that left with a next appointment booked (prebook rate)
   - Pets currently overdue, lapsed and lost
   - Average ticket
3. **Flag do-not-contact.** Go through the lapsed and lost lists by eye. Mark anyone you know has moved, lost their pet, was let go as a client, or left after a complaint. Ask your groomers; they remember.
4. **Check consent.** Confirm how each client agreed to texts and emails and whether that covers marketing messages, not only appointment reminders. If you cannot show it, or they have since opted out, do not text that client a rebook or win-back message. Call in person or ask for consent at their next visit; email is an option in the US with an unsubscribe link and postal address, but Canada needs consent for email too. Details: [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). State rules differ; check locally. Not legal advice.

## Days 3-4: assign intervals

5. Give every active pet a single recommended interval in weeks using [rebooking-cadence-by-coat-type.md](rebooking-cadence-by-coat-type.md). Bulk-assign with the LLM prompt in that file, then correct by hand.
6. Enter it in your software's frequency field if one exists (MoeGo: Client Profile > Settings > Service Preference). Otherwise keep it in the spreadsheet.

## Days 5-7: fix checkout (layer 1)

7. **Pick the default script** and have everyone use the same one:

   > "[PET] did great today. To keep this length without matting, I'd like to see [HIM/HER] again in [N] weeks. That's the week of [DATE]. I have [DAY] at [TIME] or [DAY] at [TIME]. Which is better? We'll check in about health and any bites before the day."

   Two specific options, not "would you like to rebook?". If the client hesitates: "I'll pencil in [DAY]. You'll get a reminder, and you can move it with one text."

8. **Make the date visible.** Write it on the report card, the invoice or an appointment card.
9. **Catch the walk-outs.** For any pet that leaves without a next appointment, if the owner agreed to marketing texts, send the same-day follow-up (before 7pm, not on a Sunday or legal holiday) in [message-templates.md](message-templates.md) (template A) with the report card or photo. A post-visit update is a natural moment to ask.
10. **Offer a standing slot** to clients who have prebooked twice in a row: same day, same time, every N weeks, booked 6-12 months out.
11. **Track it per groomer.** A tally sheet at the desk is enough: pets checked out, pets rebooked. Share the number weekly.
12. **Holidays.** In September, pre-book every regular's November and December slots. Clients who wait lose their slot, and you lose the visit.

## Days 8-10: turn on due reminders (layer 2)

13. **If your software has an interval-based reminder,** turn it on only for clients who agreed to marketing texts and have not opted out, sending 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. If it cannot limit the list that way, use step 14. MoeGo: Settings > Auto Message > Additional Reminders > Rebook Reminder, set to 7 days before expected date ([MoeGo help](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)). Rewrite the default template using template B in [message-templates.md](message-templates.md).
14. **If it does not,** set up the weekly spreadsheet or LLM check ([ai-timed-triggers.md](ai-timed-triggers.md)) and text the opted-in clients on the "pre-due" and "due" lists each Monday through your software's mass text.
15. **Add the second touch.** One reminder is rarely enough. A second message at the due date with two specific open slots (template C), then a personal check-in at ratio 1.2 (template D).
16. **Put a booking link** in every message, and make sure replies reach a person. Many clients will simply text back "yes Tuesday". When a client says yes, check that the vaccines on file are current and ask "Any change in health, or any bite, since last time?" If the vaccines have lapsed or the answer is yes, a person reviews it before you confirm the visit.

## Days 11-14: one-time database win-back (layer 3)

17. **Segment the backlog** into three groups by weeks since last groom: 8-11, 12-25, 26+. Remove do-not-contact, opted-out and no-consent clients, deceased pets and open complaints, and check again before each batch.
18. **Send in small batches.** No more than you can book in two days, usually 25-40 clients per batch. A blast to 300 people creates a phone queue you cannot answer and replies that go cold.
19. **Start with 8-11 weeks,** no offer, using the 8-week message in [winback-sequences.md](winback-sequences.md). Then 12-25 weeks with the value-add offer. Then 26+ with the last-chance message.
20. **Hold out a control group** if your list is large enough (100+ lapsed): leave a random 10-15% uncontacted for 30 days and compare booking rates. That difference is what the campaign really earned ([metrics-and-benchmarks.md](metrics-and-benchmarks.md)).
21. **Prepare for matted coats.** Tell returning long-coat clients up front what a matted coat means for style and price. Budget extra time for these appointments.

## The weekly routine (20-30 minutes, same day each week)

| Step | What | Time |
|---|---|---|
| 1 | Open the due / overdue / lapsed lists (software list or spreadsheet) | 3 min |
| 2 | Remove anyone opted out, without marketing consent or newly flagged; check future-appointment exclusions | 3 min |
| 3 | Send due reminders that did not go automatically | 5 min |
| 4 | Send the next win-back step to anyone who crossed 8, 12 or 26 weeks this week | 5 min |
| 5 | Personally call the 3-5 highest-value overdue clients (text only if opted in) | 10 min |
| 6 | Log sends, replies and bookings | 3 min |

Send on a weekday between 10am and 7pm in the client's time zone, never on a legal holiday. Federal telemarketing rules restrict hours and some states are stricter; see the compliance file.

## Monthly and quarterly

- **Monthly:** update the five metrics; review the opt-out count after each send; rewrite any message with opt-outs above 1%.
- **Quarterly:** run the at-risk prompt (Method C in [ai-timed-triggers.md](ai-timed-triggers.md)); re-check intervals before spring and fall shedding; take anyone who has had all three win-back steps off the send list, but never delete opt-outs or wrong numbers from the block list.
- **Twice a year:** read 20 sent messages and their replies. Look for anything that sounds automated, pushy or wrong.

## Who does what

| Role | Owns |
|---|---|
| Groomer / bather | States the interval at pickup, proposes the date |
| Front desk or owner | Books it, sends same-day follow-up, works the weekly lists |
| Owner | Intervals table, templates, offer rules, monthly metrics |
| AI assistant | Bulk interval assignment, overdue detection, first drafts of personalized messages |
| Grooming software | Sending, consent and opt-out records, suppression when a future appointment exists |

## Done checklist

- [ ] Every active pet has one interval number
- [ ] Checkout script in use by everyone; prebook tally started
- [ ] Do-not-contact flags applied; marketing consent and opt-outs checked
- [ ] Due reminder live (automatic or weekly list)
- [ ] Second touch and personal check-in templates loaded
- [ ] Backlog win-back sent in batches with offers per [offer-strategy.md](offer-strategy.md)
- [ ] Weekly 20-minute slot on the calendar
- [ ] Baseline numbers recorded for comparison at 30 and 90 days

The cheapest rebooking happens at pickup: see [rebooking at checkout scripts](../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md).

## How a groomer makes money with this

1. Run days 5-7 even if you do nothing else. Moving the prebook rate is free and compounds every cycle.
2. Batch the backlog win-back to opted-in clients to match open capacity. Each batch of 30 at a 10% return is three grooms, about $240 in sales or $100 kept in a commission salon, for a few dollars in texts. Some would have come back anyway.
3. Protect the weekly 20 minutes. The system fails when the lists stop being worked, not when the templates are imperfect.
4. Pre-book November and December in September. Those are the highest-demand weeks; a regular without a holiday slot often tries another groomer and may not return.
5. Compare your four baseline numbers at day 30 and day 90, and put the difference in dollars using [revenue-model.md](revenue-model.md).
