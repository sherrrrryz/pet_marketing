---
title: Human handoff rules and lead qualification for grooming
domain: ai
type: ai-lead-capture-chat-and-dm
angle: handoff-and-lead-qualification
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - conversation-design-and-scripts.md
  - knowledge-base-and-prompts.md
  - metrics-and-benchmarks.md
  - mistakes-and-failure-modes.md
  - ../../ai-x-pet-grooming/ai-receptionist-and-phone/grooming-edge-cases.md
  - ../../ai-x-pet-grooming/pet-health-and-skin-detection/groomer-scope-of-practice.md
  - ../../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/humanizing-ai-touchpoints.md
  - ../agentic-marketing-workflows/human-in-the-loop-design.md
  - ../../../01-marketing/booking-funnel/new-client-intake.md
  - ../../../02-pet-grooming/safety-animal-handling/bite-prevention-and-dog-body-language.md
  - ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md
  - ../../../03-pet-marketing/rebooking-and-retention/fundamentals.md
  - ../../../05-lead-conversion/general/conversion-automation-and-ai/human-handoff-rules.md
  - ../../../05-lead-conversion/pet-industry-specifics/grooming-lead-qualification-and-declines/screening-script.md
sourcing: mixed
last_updated: 2026-12-24
---

# Handoff to a human, and lead qualification

This file covers two taxonomy angles that are really one decision: for each incoming conversation, should the agent finish it, pass it to a person, or politely decline it?

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Part 1: handoff

### The rule

The agent finishes conversations that only need facts. A person takes conversations that need judgment, empathy or authority. In grooming that line is unusually clear.

### Handoff triggers

| Trigger | Why | Urgency |
|---|---|---|
| Emergency signs: bleeding, collapse, seizure, trouble breathing, cannot stand, pale or blue gums, swollen belly, overheating, a hurt or squinting eye, sudden lameness | The pet needs a vet, not a reply from you | At once: the agent says "call your vet or [EMERGENCY VET, PHONE] now", then alerts your phone |
| Bite history, aggression, "hates groomers," muzzle | Safety and liability; owner decides case by case | Same day |
| Medical history, nothing happening now: past seizures, heart condition, skin infection, recent surgery, pregnancy, very old dog; or a new lump, a limp or not eating (the agent says "please see your vet first") | Outside a groomer's scope to assess by chat; may need vet clearance | Same day |
| Possible matting, or last groom more than 10 weeks ago on a coated breed | Price and style expectations must be set by a groomer, ideally from a photo | Same day. If a mat is tight round a leg, tail, ear or neck, or there are sores, swelling or a bad smell, the agent says "please see your vet first" at once |
| Injury report or anything that sounds like a complaint about a past groom | Reputation and possibly insurance | At once, any hour. If the pet may be hurt or unwell, the agent first says "call your vet or [EMERGENCY VET, PHONE] now" |
| Refund, discount, fee waiver, policy exception | Authority | Same day |
| Customer asks for a person | Trust; also expected under Meta's messaging rules and some state laws | Next available |
| Agent has failed twice ("I'm not sure" two times, or customer repeats the question) | Stops loops | Next available |
| High-value lead: new puppy of a high-maintenance breed, multi-dog household, referral from a vet | Worth a personal touch | Same day |
| Anything not on the fact sheet | Prevents invented answers | Same day |

The health boundary matters legally as well as commercially: groomers may observe and refer, not diagnose. See [`groomer-scope-of-practice`](../../ai-x-pet-grooming/pet-health-and-skin-detection/groomer-scope-of-practice.md).

### What the customer hears

A handoff message has three parts: what is happening, who is taking over, and when.

```
I'm passing this to [OWNER NAME], our lead groomer, so you get an exact answer.
She's with dogs until about [TIME] and will message you here by [TIME/DAY].
If your dog is hurt or unwell, please call your vet or [EMERGENCY VET, PHONE] now,
don't wait for us. Anything else you'd like me to pass along?
```

After hours:

```
Our team is back at [OPEN TIME]. I've sent [OWNER NAME] everything you've told
me, and she'll reply here by [TIME] tomorrow. If your dog is hurt or
unwell, please call your vet or [EMERGENCY VET NAME, PHONE] now, don't wait for us.
```

Never: "Someone will be in touch." With no name and no time, people message the next groomer.

### What the human receives

The handoff note should make it possible to reply in 30 seconds without rereading the thread.

```
NEW LEAD — Instagram DM — 7:42 pm
Sara M. (@handle) | Murphy, goldendoodle, ~55 lb, 2 yrs
Last groom: ~4 months ago | Wants: full groom, "teddy bear" look
Vaccines: current | Health problems: none | Bites: none
Flags: POSSIBLE MATTING (photo attached; owner says no tight mats or sores)
Told: $110–$140 + possible de-mat $15–$40; final price at drop-off
Promised: reply by 9 am | Preferred days: Tue/Thu
```

### Plumbing: make sure the handoff is seen

A handoff that lands in an email inbox nobody reads is worse than no bot. Checklist:

1. **Notification on the phone you carry**: the tool's mobile app push, or a text to your personal number. Test it.
2. **One inbox.** If DMs hand off inside Instagram, texts inside the phone app and web chats inside a third tool, something will be missed. All-in-one inboxes exist for this reason; see [tools-and-vendors.md](tools-and-vendors.md).
3. **A named owner for handoffs per shift.** In a salon, the first person to finish a dog checks the handoff queue, any hurt or ill pet first. In a chain, a central coordinator.
4. **A service standard.** Suggested: within 60 minutes during open hours; by 9 am next business day after hours (unsourced, a practical target). A hurt or ill pet is the exception: it goes to the top and rings your phone at once, any hour. Put the promise in the bot's wording so the two match.
5. **A fallback.** If nobody has replied after the promised time, the agent sends: "[OWNER] is running behind today. Here's the booking link in the meantime: [LINK]. She'll still reply." Leave the booking link out when the handoff was for a bite, a health issue, possible matting or a complaint; there, send only the new reply time.
6. **Pause the bot** in that thread while a human is active, and resume it after. Most tools do this automatically; check, because a bot that talks over the owner looks careless. A paused bot must still answer a message about a hurt or ill pet with "go to your vet or [EMERGENCY VET, PHONE] now" and alert your phone. If your tool cannot do that, turn on an alert for every message in a paused thread.

Platform quirks: on Instagram and Messenger a human can reply manually for up to 7 days after the customer's last message under Meta's human-agent provision ([Meta policy](https://developers.facebook.com/documentation/business-messaging/messenger-platform/policy), Dec 2026). In Google's Business Profile AI messaging pilot, a handoff not answered within an hour during business hours reportedly returns to the AI agent ([BizIQ walkthrough, Nov 23, 2026](https://biziq.com/blog/google-business-profile-ai-powered-messaging-how-to-turn-it-on-and-get-ready/)).

## Part 2: lead qualification for grooming

Qualification means collecting the few facts that tell you whether this is a client you want, what to quote, and how long to book. It is not a sales interrogation.

### The qualifying questions

Ask in this order, stopping as soon as you have enough to give a range and a next step.

| # | Question | What it tells you |
|---|---|---|
| 0 (mobile only) | ZIP code | In or out of service area; which route day |
| 1 | Breed (or mix) | Coat type, time required, price band |
| 2 | Approximate weight | Size tier; equipment limits |
| 3 | Date of last professional groom | Likelihood of matting; whether this is a maintenance client or a rescue job |
| 4 | Dog's age | Puppy intro, senior handling |
| 5 | "Anything we should know about how [DOG] handles grooming, or any health issues?" | Behavior and medical flags, asked openly so owners volunteer it |
| 6 | Service wanted and style | Bath vs full groom |
| 7 | Days and times that work | Fit with your open capacity |
| 8 | Vaccines current? | Ready to book or needs a vet visit first |
| 9 | How they heard about you | Marketing attribution |

Four questions (1, 2, 3, 5) are enough for a range. Collect the rest on the booking form, and have a named person check age, vaccines and any flags before the visit is confirmed; see [new-client-intake](../../../01-marketing/booking-funnel/new-client-intake.md).

### Sorting leads

| Tier | Looks like | Agent action |
|---|---|---|
| **A: book now** | Breed and size you serve, groomed in the last 8 weeks or a puppy with its vet's go-ahead, vaccines current, no bite or health flags, flexible days | Range, then booking link; follow up once if silent |
| **B: book with a human touch** | Overdue coat, possible matting, nervous dog, senior, wants a specific Saturday, multi-dog | Range with caveats, collect photo, hand off with summary |
| **C: not a fit** | Outside service area, over weight limit, species or service you do not offer | Polite no with a referral |
| **D: owner decides** | Bite history, serious medical issue, previous dispute | Collect facts, hand off, promise a time |

### Qualifying for value, not just fit

When your book is close to full, use qualification to fill the remaining slots with the clients who are worth the most over a year:

- **Recurring coats first.** A doodle, poodle, shih tzu or bichon on a 6-week cycle is roughly 8 to 9 visits a year; a short-coat bath client may be 2 to 4 (visit counts from typical grooming cadence; see [rebooking-and-retention](../../../03-pet-marketing/rebooking-and-retention/fundamentals.md)).
- **Puppies of coated breeds.** Longest potential lifetime.
- **Weekday availability.** A client who can come Tuesday at 10 fills a slot you struggle to sell.
- **Multi-dog households.**
- **Close to you (mobile).** A new stop on an existing route day costs little drive time; see [`mobile-route-optimization`](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md).

Have the agent tag these so you reply to them first. Do not have the agent refuse or deprioritize people in ways that could look discriminatory; qualify on the dog, the service and the schedule, never on the person.

### Fields to save for every lead

Name, channel, phone or handle, dog name, breed, weight, age, last groom date, flags, range quoted, next step, outcome (booked / link sent / handed off / declined / no reply), source. With these fields you can calculate every metric in [metrics-and-benchmarks.md](metrics-and-benchmarks.md).

Set your triggers from the [human handoff rules](../../../05-lead-conversion/general/conversion-automation-and-ai/human-handoff-rules.md) and your questions from the grooming [screening script](../../../05-lead-conversion/pet-industry-specifics/grooming-lead-qualification-and-declines/screening-script.md).

## How a groomer makes money with this

- Write your own trigger list from the table above and put it in the agent's instructions. Test each trigger with a fake message.
- Send yourself a test handoff at 2 pm on a busy day and see how long it takes you to notice. Fix the notification until it is under an hour.
- Use named, timed handoff wording. It keeps the lead from messaging a competitor while they wait.
- Tag puppy, doodle and weekday-flexible leads as priority and answer those first.
- Decline C-tier leads quickly with a referral; the goodwill comes back as referrals for dogs you do take.
- Keep these lead fields in whatever tool you have, even a spreadsheet. Without them you cannot tell whether the agent is paying for itself.
