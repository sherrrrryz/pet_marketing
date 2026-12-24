---
title: Call and message routing for grooming chains — ring rules, overflow and after-hours design
domain: lead-conversion
layer: pet-industry-specifics
type: multi-location-grooming-lead-handling
angle: routing-and-overflow
applies_to: [multi-location, salon, mobile]
revenue_lever: acquisition
related: [central-vs-local-booking.md, scorecards-by-location.md, mistakes.md, ../grooming-scripts-and-templates/voicemail-and-auto-replies.md, ../solo-groomer-hands-busy-problem/tools.md, ../../general/calling-texting-compliance/_overview.md, ../../general/front-desk-training-and-accountability/answering-service-and-va-management.md]
builds_on: [../../general/missed-calls-and-after-hours/after-hours-playbook.md, ../../general/missed-calls-and-after-hours/missed-call-text-back.md, ../../general/lead-tracking-crm-pipeline/lead-source-attribution.md, ../../general/chat-dm-and-gbp-messaging/unified-inbox-tools.md, ../../general/conversion-automation-and-ai/human-handoff-rules.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Call and message routing for grooming chains

Layer 1 covers after-hours handling ([missed-calls-and-after-hours/after-hours-playbook.md](../../general/missed-calls-and-after-hours/after-hours-playbook.md)), missed-call text-back ([missed-call-text-back.md](../../general/missed-calls-and-after-hours/missed-call-text-back.md)), call-tracking numbers ([lead-tracking-crm-pipeline/lead-source-attribution.md](../../general/lead-tracking-crm-pipeline/lead-source-attribution.md)) and when automation must hand to a person ([conversion-automation-and-ai/human-handoff-rules.md](../../general/conversion-automation-and-ai/human-handoff-rules.md)). This file is the routing design for a grooming group: what rings where, for how long, and what catches the call when a salon full of dryers does not pick up.

[central-vs-local-booking.md](central-vs-local-booking.md) decides who answers. This file wires it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Design goals

1. No new pet owner reaches a dead end: every call is answered by a person, an AI agent, or gets a text within a minute.
2. Existing clients with day-of questions reach their own salon fast.
3. The owner never has to say the dog's breed twice.
4. Every contact is attributed to a location and a source.

## Numbers: one per location, plus tracking

- **One local number per salon**, the one on its Google Business Profile, signage and receipts. Owners trust a local area code and Google expects a location-specific number (model knowledge; see the local SEO material in `01-marketing`).
- **One main brand number** for the website header and brand-level ads, answered centrally with a location question.
- **Tracking numbers** for paid campaigns that forward to the right salon, so calls can be counted by source. Keep the Google profile's primary number consistent; method in Layer 1 [lead-source-attribution.md](../../general/lead-tracking-crm-pipeline/lead-source-attribution.md).
- All numbers on **one cloud phone platform** so that answered, missed and overflowed calls are reported per location.

## The call flow (Model B: local first, central overflow)

```
Caller dials Salon 3's local number
        |
  Open hours? ---- no ----> After-hours path (below)
        | yes
  Greeting (10 sec): "Thanks for calling [Brand] [Location].
   If your pet is hurt or unwell, call your vet or [emergency
   clinic] now. If we groomed him today, also press 9."
  "If you're picking up or dropping off today, press 1.
   New to us or booking a groom, stay on the line."
        |
  [1] --> rings salon floor phone only (up to 30 sec) --> salon voicemail + text
        |
  [9] --> rings the salon manager, then the on-call manager
        |
  [stay] --> rings salon front desk for 15-20 sec (about 4 rings)
        |
  no answer --> central desk ring group (20 sec), caller ID shows "Salon 3"
        |
  no answer --> AI receptionist or answering service takes intake
        |
  always --> missed-call text (vet line first, then booking link)
             + lead logged to Salon 3
```

**Why these settings**

- **A one-key menu, not a tree.** Two choices, plus 9 for a pet hurt or unwell after a groom. The split exists because the two callers need different people: "is Bella ready?" can only be answered in the salon; "how much for a doodle?" can be answered by anyone trained. Long menus lose callers; in CallRail's survey of 1,000 US consumers, 41% said they hang up after one to two minutes on hold ([CallRail, Sept 2025](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever)).
- **15–20 seconds at the salon first.** Long enough for a free receptionist to answer, short enough that the caller is still there when the central desk picks up. Tune it from data: if a salon answers under 60% within 20 seconds, send new-client calls straight to central.
- **Caller ID tagging.** The central agent sees which salon was dialed and opens that location card before saying hello: "Thanks for calling [Brand] [Location], this is [Name]."
- **A final catch.** Central staff take breaks and get two calls at once. The last hop must still collect pet name, breed, last groom, phone number and the answers on bites, health, age and vaccines, and send a text. An AI says at the start that it is an AI and that the call is recorded. If a pet is hurt or unwell, it says "please go to a vet now" and alerts the manager at once.

## Variations

**Model C (central new-client desk).** Reverse the default: "stay on the line" goes to central first; "press 1" goes to the salon. Ads, the website and the main number route to central directly.

**Small groups without central staff (2–3 salons).** Overflow to the sister salon's front desk (ring group across locations) if both can see both calendars, then to an AI receptionist or answering service. Published prices for those services are in [solo-groomer-hands-busy-problem/tools.md](../solo-groomer-hands-busy-problem/tools.md).

**Simultaneous ring.** Ringing salon and central at the same moment gives the fastest answer but lets central take calls the salon could have handled and hides the salon's true answer rate. Use it only for salons with no front desk at all.

**Mobile fleets.** No call ever goes to a van. All calls go to dispatch; overflow goes to an AI agent that asks for zip code first and checks it against the service map; groomers get a separate internal line or message channel for "client not home" and "running late". An Aussie Pet Mobile franchisee's dispatcher listing shows the same combination of duties: incoming calls, selling, booking by groomer schedule and geography, route planning, and relaying details to groomers, with Saturday coverage required ([job listing](https://www.wayup.com/i-j-Dispatcher-Hybrid-Aussie-Pet-Mobile-of-Chicago-Western-Suburbs-941980992448215)).

## After-hours path

| Time | Route |
|---|---|
| Up to 1–2 hours after close, and Saturday afternoons | Central desk if staffed (many owners call after work); otherwise AI agent |
| Overnight, Sundays, holidays | AI agent or after-hours greeting, plus missed-call text with booking link |
| Any time | Calls about a pet that was groomed today and is hurt or unwell: a menu option that first says "If your pet is bleeding, struggling to breathe, weak or in pain, go to an emergency vet now," then rings the on-call manager's mobile |

The last row is grooming-specific and important. An owner who finds a cut or a limping dog at 8 pm and reaches only a booking robot will write the review that night. Give the option, name it ("if your pet was with us today and you have a concern, press 9"), and answer it.

Every after-hours greeting and automatic text also carries this line, whoever groomed the pet: "If your pet is hurt or unwell, call your vet or [emergency clinic] now."

Greeting and text wording: [grooming-scripts-and-templates/voicemail-and-auto-replies.md](../grooming-scripts-and-templates/voicemail-and-auto-replies.md) (V5, A2).

## Messages: texts, DMs, Google, forms

Calls are half of it. Route the written channels by the same principle.

| Channel | Route | Rule |
|---|---|---|
| Text to a salon's number | Shared inbox; the salon sees its own thread, central sees all | Central answers anything a salon has not answered in 15 minutes |
| Google Business Profile chat (since July 2024 it only links out to text or WhatsApp) | Point it at the salon's text number | Same as texts |
| Instagram / Facebook DMs (usually one brand account) | Central; first reply: "If your pet is hurt or unwell, please call your vet now. If not, which location is closest to you?" | Then tag to that salon's lead list |
| Website form and chat | Form asks for zip or preferred location; lead created under that salon | Auto-text confirmation with the vet line, human reply within 15 minutes in opening hours |
| Corporate or franchisor lead forms | Auto-assigned to the nearest location by zip, visible to both franchisor and franchisee | Human reply within 15 minutes in opening hours; a lead still untouched after 2 hours escalates to central or the owner |

Tools for a combined inbox are compared in Layer 1 [chat-dm-and-gbp-messaging/unified-inbox-tools.md](../../general/chat-dm-and-gbp-messaging/unified-inbox-tools.md). Automated texts sent by any of these routes must follow consent, opt-out and quiet-hours rules: [calling-texting-compliance/_overview.md](../../general/calling-texting-compliance/_overview.md).

## Handoffs between central and salon

| Situation | Handoff | What the agent says |
|---|---|---|
| Standard new client, no concerns after the bite, health, age and vaccine questions, system shows slots | No handoff; central books | "You're booked with Maria at our Elm Street salon, Thursday at 9." |
| Special case (bite history, health problem, matted, reactive, senior, giant, cat) | Hurt, ill, or mats with sores, swelling, a bad smell, maggots or circling a leg, tail, ear or neck: vet now (row below). Otherwise central takes details and photos, creates a task; salon manager confirms by a stated time | "Our salon manager, Dana, will text you by 3 pm today to confirm the plan and price for Bear. If he seems hurt or unwell, don't wait for us, call your vet now." |
| Caller wants a specific groomer who is full | After clear answers on bites, health, age and vaccines, offer that groomer's next date and the cancellation list, or a named alternative | "Maria's next opening is the 14th. I can book that and, if you'd like, text you when something sooner opens, or Jen, who also does doodles, has Thursday." |
| Pet hurt or unwell | Vet first. Then transfer to the manager, or keep ringing until one answers; never a queue | "Please take him to a vet now. I'm getting our manager while you go." |
| Other complaint | Warm transfer to the manager if available; otherwise a logged callback within 2 hours | "I'm so sorry. Is your pet hurt or unwell right now? If so, please go to a vet now. I'm getting our manager on the line." |
| Wrong location for the caller's address | Central books the nearer one | "Our Oak Park salon is closer to you; shall I look there?" |

Use warm transfers (the agent stays on, introduces the caller and the pet) for anything emotional. Never transfer a new lead into a ringing salon phone and leave.

## When two stores have the same lead

**The store the client chose owns the lead.** If they have not chosen, it goes to the store nearest their zip code. The other store stops all messages at once, cancels any hold and adds a note to the record. One person apologizes: the manager of the store that keeps the lead.

If either store already has clear answers on bites, health, age and vaccines, skip the question and send the times.

> Hi Dana, it's Jess at [Brand] Oak Park. Sorry, two of our shops messaged you about Bear. I'm your one contact from here. If Bear is hurt or unwell, please call your vet now. If not, how old is he, any health problems or bites, and are his vaccines up to date? If that's all clear, I'll send you two times.

Once the answers are clear:

> Thanks! I have Thursday at 9:00 or Friday at 1:00. Which suits you? If anything changes with Bear's health, or he bites, tell me before the day.

If the two stores quoted different prices for the same correct description, honor the lower one once ([our-mistake scripts](../first-visit-disputes-and-recovery/our-mistake-scripts.md)). To prevent repeats, search every location by phone number before the first reply.

## Steering leads to a quieter store

Once the bite, health, age and vaccine questions are answered, offer the quieter store when the chosen one has no opening within about two weeks (unsourced starting point). Give the owner the choice, with the reason and the travel time: "Oak Park's next opening is the 14th. Our Elm Street shop is ten minutes away and has Thursday at 9 with Maria, at the same price. Would that work, or shall I keep the 14th for you?" Do not steer someone who asked for a particular groomer, and do not move a booking without asking. The store that grooms the dog gets the credit on the scorecard, or managers will hold on to leads they cannot serve.

## Checking an agency's lead count against your bookings

An agency counts calls and forms. You need kept first visits. Each month, ask for its list with date, time, phone number, source and location, and match it to your booking system by phone number. Sort every line into one group: duplicate, existing client, spam or wrong number, outside your area, new but never reached, new and not booked, booked, kept. Example (made-up numbers): $1,500 of spend, 60 reported leads, 15 duplicates and existing clients, 15 booked, 13 kept. The report says $25 a lead; you paid $115 per kept client. "Never reached" is your problem to fix, not the agency's. Agree in writing what counts as a lead, and compare the same dates each month.

## Service levels to configure and report

| Measure | Target (unsourced starting points) |
|---|---|
| Calls answered by a person (salon or central) in opening hours | 90% |
| Average time to answer | Under 25 seconds |
| Abandoned before answer | Under 8% |
| Overflow share by location | Reported, no fixed target; high means the salon needs help or new-client calls should go central |
| Missed calls with a text sent | 100% |
| Messages answered by a person within 15 minutes in opening hours | 90% |
| Leads assigned to a location | 100% |

## Monthly routing test (30 minutes for the whole group)

- [ ] Call each location's number at 10 am, at lunch, at 15 minutes before close and at 8 pm. Note who answered and in how many seconds.
- [ ] Let one call ring out on each number: did the text arrive? Was the lead logged to the right salon?
- [ ] Text each number; DM the brand account; submit the web form with a zip from each area.
- [ ] Press 9 ("concern about today's groom") after hours. Did you hear the vet line, and did a manager's phone ring?
- [ ] Check that holiday hours are loaded for every location.

## How a groomer makes money with this

- Add the 20-second overflow rule this month. It needs only a cloud phone setting and somewhere for the call to land.
- Split "today's pick-up" calls from new inquiries with a one-key menu, so that salon staff answer what only they can answer.
- Make the last hop a text with the vet line and a booking link, always. The booking form must ask about bites, health, age and vaccines before it shows times.
- Route every DM and web lead to a named location within 15 minutes in opening hours; unassigned brand-level leads are the most commonly lost in multi-location groups (unsourced).
- Report overflow share per location in the monthly scorecard ([scorecards-by-location.md](scorecards-by-location.md)). A salon overflowing 40% of its calls needs a front-desk hire or a move to central new-client handling, and the data makes that case.
