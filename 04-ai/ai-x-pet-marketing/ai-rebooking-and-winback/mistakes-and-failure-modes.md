---
title: Rebooking and win-back mistakes and failure modes
domain: ai
type: ai-rebooking-and-winback
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, playbook.md, winback-sequences.md, offer-strategy.md, metrics-and-benchmarks.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../pet-owner-trust-and-ai-acceptance/complaint-recovery.md, ../../no-code-workflows/troubleshooting-and-maintenance.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

Grouped by where they happen. Each has a cause you can check for and a fix. The likelihood and damage ratings are judgments from trade practice (unsourced estimate).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Data mistakes

**1. Messaging the owner of a pet that has died.**
The worst one. A cheerful "Bella is due for her groom!" three weeks after Bella was put to sleep loses the client and gets told to their friends.
- Cause: no deceased flag, or the flag exists on the pet but the reminder runs on the client.
- Fix: a deceased / rehomed status on every pet that suppresses all marketing. Review the list by eye before any win-back send. Ask groomers at each team meeting who they have heard about. Word the 26-week message so a bereaved owner can reply easily ([message-templates.md](message-templates.md), template J).

**2. Reminding someone who already booked.**
- Cause: the exclusion for future appointments was checked when the list was built, not when the message was sent; or the client booked under another pet, phone number or channel.
- Fix: re-check future appointments at send time. Send from the system that holds the calendar when possible. MoeGo suppresses its rebook reminder when an upcoming appointment exists ([MoeGo help](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)); a spreadsheet does not unless you refresh it.

**3. One interval for the whole household.**
A doodle and a Lab under one client record, one frequency. Either the Lab is nagged or the doodle is late.
- Fix: set the client-level frequency to the shortest pet's interval and name the pet in the message. Track per-pet in a spreadsheet if your software stores frequency per client.

**4. Leaving the software default in place.**
MoeGo's default grooming frequency is 4 weeks. Unchanged, it reminds every Husky owner monthly.
- Fix: set intervals before turning reminders on. Never apply the default to all clients as a shortcut; MoeGo notes this cannot be undone.

**5. Dirty breed and date fields.**
"Doodle", "GD", blank breed, dates as text, day and month swapped in an export.
- Fix: a fixed coat-group field. After any LLM or spreadsheet run, hand-check ten pets you know.

**6. Counting cancelled or no-show appointments as visits.**
Makes lapsed clients look current.
- Fix: filter to completed status before calculating last visit.

## Timing mistakes

**7. One fixed "it's been X weeks" rule for every coat.** See the three-dog example in [fundamentals.md](fundamentals.md). Square's lapsed-booker automation counts a fixed 3 months from the last attended appointment ([Square Community](https://community.squareup.com/t5/Square-Marketing/Lapsed-booker-automation-timing/m-p/780880)); on its own that is far too late for a 5-week coat.

**8. Starting at win-back and skipping checkout.** A discount blast twice a year while nobody asks for the next appointment at pickup. The model in [revenue-model.md](revenue-model.md) shows cycle tightening is worth about twice the backlog win-back.

**9. Blasting the whole lapsed list at once.** Forty replies in an hour, no open slots, calls unanswered, clients told "nothing for three weeks".
- Fix: batches sized to open capacity. Have slots ready before sending.

**10. Sending at bad hours or too often.** Early morning, late evening, Sundays; three texts in a week. Federal rules limit calling and texting hours and some states are tighter.
- Fix: send marketing texts only 10am-7pm Monday to Saturday in the client's time zone, never on a legal holiday. See the compliance file.

**11. Reminders that arrive when the book is full.** "Milo is due!" followed by "our next opening is in five weeks" teaches the client to look elsewhere.
- Fix: if you are booked out beyond your intervals, send reminders earlier (2-4 weeks before due) and push standing appointments. This is a capacity signal, not a messaging one.

## Message mistakes

**12. Guilt and over-familiarity.** "We miss you!!" "Has Bella forgotten us?" Reads as needy or automated.
- Fix: a reason, a slot, a name. Read it aloud.

**13. AI copy sent unedited.** Wrong pet sex, invented details ("your sweet senior pup" for a two-year-old), brand voice that sounds like nobody in the shop, promises the model made up.
- Fix: give the model only real fields, tell it not to invent facts, and read every message for the first few weeks. See [../../risks-and-compliance/hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

**14. Health claims.** "Matting causes infections, book now." Groomers describe coat and comfort; they do not diagnose or frighten.
- Fix: "tangles start to form", "more comfortable", "quicker groom". See [../../ai-x-pet-grooming/pet-health-and-skin-detection/groomer-scope-of-practice.md](../../ai-x-pet-grooming/pet-health-and-skin-detection/groomer-scope-of-practice.md).

**15. No way to reply.** Messages from a no-reply number or a link-only text. Pet owners answer with "Tuesday works".
- Fix: two-way texting, monitored daily. If an AI agent handles replies, complaints, bereavement and anything about a sick or hurt pet go to a human at once.

**16. The matted-return surprise.** A lapsed doodle comes back at 14 weeks expecting a fluffy trim, gets shaved, pays a dematting fee, and leaves a one-star review.
- Fix: say it in the win-back message and again at drop-off. Agree style and price before starting. Photograph the coat.

## Offer mistakes

**17. Discounting the due reminder.** Paying people to do what they were about to do.

**18. Percent-off on the hardest groom of the day.** See [offer-strategy.md](offer-strategy.md).

**19. Repeating the win-back offer.** The second time, it is a pricing policy the client has learned.
- Fix: one per household, recorded.

**20. Rewarding the lapsed and ignoring the loyal.** Regulars talk to each other at pickup.

## Compliance mistakes

Not legal advice; full treatment in [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

**21. Treating reminder consent as marketing consent.** A client who agreed to appointment reminders has not necessarily agreed to promotional texts. Rebook nudges and win-back messages promote a purchase.
- Fix: send them only to clients who agreed to marketing texts and have not opted out since.

**22. Texting very old numbers.** Mobile numbers get reassigned. A 26-week or older lapsed number may belong to someone else.
- Fix: put the business and pet name first, and when someone says "wrong number", block that number the same day and keep it on the block list.

**23. Opt-outs honored in one system only.** The client texts STOP to your SMS tool; your grooming software keeps sending.
- Fix: one sending system where possible. If two, copy every opt-out across the same day and again just before each send.

**24. Uploading the full client file to an AI tool.** Names, phones, addresses and notes, when the task needed an ID and three columns.
- Fix: strip contact details; check your AI tool's data settings. See [../../risks-and-compliance/privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## System mistakes

**25. Set and forget.** Automation runs for a year with a stale template, a dead booking link, or a holiday message in March.
- Fix: read 20 sent messages twice a year. Click every link quarterly.

**26. Nobody owns the weekly list.** The lapsed list grows, untouched. In MoeGo, clients who pass their expected date stop receiving automatic reminders, so an unworked Lapsed Clients list is silent revenue loss.
- Fix: a named person and a fixed weekly slot.

**27. Measuring sends, not bookings.** "We sent 400 texts" is cost, not result. Without a holdout, returning clients who would have come anyway are credited to the campaign ([metrics-and-benchmarks.md](metrics-and-benchmarks.md)).

**28. Prebook rate without kept rate.** Staff book everyone to hit the number; clients cancel. Zenoti's salon data showing most first-time rebooks later cancelling is the warning ([Zenoti](https://www.zenoti.com/en-uk/thecheckin/salon-revenue-management-guide)).
- Fix: track both; remind prebooked clients; ask for commitment, not a pencil mark.

**29. Chasing clients you fired, or who left angry.** The "do-not-contact" flag exists for both.

**30. Buying software for a feature you have not confirmed.** Several platforms describe "rebooking" in marketing copy without documenting an interval-based trigger ([tools-and-vendors.md](tools-and-vendors.md)). Ask the five questions and see it in a trial first.

## Pre-send checklist

- [ ] Completed visits only; dates parsed correctly
- [ ] Future appointments excluded as of right now
- [ ] Deceased / rehomed / open complaint / do-not-contact removed; list read by a human
- [ ] Marketing consent for this channel confirmed, and opt-outs from every system removed just now
- [ ] Business name and STOP line (email: postal address and unsubscribe link) in every message
- [ ] Pet name, sex and coat reason correct in a sample of ten
- [ ] Two real open slots, offered with "Any health change or bite since last time?"; booking link works and asks the same
- [ ] Offer matches the ladder; "offer used" checked
- [ ] Batch size fits capacity; someone is on replies today
- [ ] Send time 10am-7pm Monday to Saturday in the client's time zone, not a legal holiday
- [ ] Holdout set aside (if list is large enough)

## How a groomer makes money with this

1. Add the deceased / do-not-contact flag and the pre-send checklist before the first campaign. Avoiding one public mistake is worth more than the campaign.
2. Fix intervals before switching on any automatic reminder. Wrong timing trains clients to ignore you, and ignored reminders are worth nothing.
3. Send in batches you can answer the same day. An unanswered "yes" is a lost groom, $80 at a time.
4. Track kept prebooks and bookings, not sends.
5. Name one owner for the weekly list. The most common failure is not a bad message; it is nobody sending any.
