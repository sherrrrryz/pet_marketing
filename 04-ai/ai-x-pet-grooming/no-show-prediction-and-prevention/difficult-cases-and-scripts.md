---
title: Difficult no-show cases — decision rules, scripts and reply prompts
domain: ai
type: no-show-prediction-and-prevention
angle: difficult-cases-and-scripts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./_overview.md, ./deposit-and-policy-automation.md, ./prompts-and-templates.md, ./reminder-sequences.md, ./risk-scoring-methods.md, ./by-business-type.md, ./examples-and-case-studies.md, ./platform-setup-walkthroughs.md, ../ai-client-communication-and-records/, ../ai-receptionist-and-phone/, ../mobile-route-optimization/, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md, ../../../02-pet-grooming/no-shows-deposits/three-strike-and-firing-clients.md, ../../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md, ../../../01-marketing/customer-experience-service-recovery/complaint-handling.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Difficult no-show cases

A policy covers the ordinary miss. The money and the reviews are won or lost on six harder cases: the regular who keeps missing, the client disputing a fee, the sick pet, weather on a mobile route, the multi-pet household and the older client who does not text. For each, this file gives a decision rule, word-for-word scripts, and a prompt for drafting the reply.

General enforcement scripts (setting the policy at booking, the first-miss pass, the staff card) are in [../../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md](../../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md) and are not repeated. The decision rules below are a working default (unsourced estimate); write your own version down and apply it the same way to everyone. Nothing here is legal advice.

Several scripts offer a new time. By text, keep that line only for clients who agreed to marketing texts or who have just written to you; otherwise offer the time by phone.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The waiver matrix (decide before the phone rings)

| Situation | First time in 12 months | Second | Third or more |
|---|---|---|---|
| Plain no-show, no contact (not in Quebec, where these fees are barred) | Heads-up message; waive as the one yearly courtesy | Charge the fee; deposit on next 2 bookings | Prepay in full, or release the client |
| Late cancel with a reason | Waive if the slot was refilled; otherwise courtesy waiver | Charge; deposit | Prepay |
| Pet sick, injured or possibly contagious | Always waive | Always waive; ask about a pattern at the third | Talk, do not charge |
| Pet has died | Never charge; stop every message about that pet | Same | Same |
| Owner emergency (hospital, bereavement, accident) | Always waive | Waive | Talk |
| Groomer or weather cancels | No fee; client gets first pick of new slots | Same | Same |
| Card disputed with the bank after a fair charge | Respond with evidence; prepay only from now on | Release the client | — |

Only the owner or one named manager waives outside the matrix, and every waiver is noted in the client record.

## Case 1: the chronic no-show who is also a good regular

**Rule.** Separate the dog's value from the pattern. Three misses in 12 months moves the client to prepay regardless of tenure; it does not end the relationship unless prepay is refused. Offer a structural fix first (different day, later time, a standing slot, a reminder call the evening before), because repeated misses on the same weekday usually have a cause.

**Script (phone, or text if they will not pick up)**

```
Hi [FIRST NAME], it's [NAME] at [SALON]. Is [PET] well? If not, please call
your vet; there's no charge and the rest can wait. We missed [PET] again today,
and that's the third time since [MONTH]. I'd like to keep grooming [PET],
so two things. First: is [DAY/TIME] just a bad slot for you? I could move
you to [ALTERNATIVE]. Second: from now on I'll need [PET]'s visits paid
when they're booked. It comes straight off the bill, and if you give me
[48] hours' notice I move it to a new date at no cost. If a visit is
missed, I keep half as the fee and refund the rest. Any change in [PET]'s
health, or any bite, since last time? If all's clear, shall I set up the next
one for [DATE]?
```

**If they push back:** "I understand. I hold that time only for [PET], and when it sits empty I can't give it to anyone else. Prepaying is how I can keep the slot yours."

**If they refuse:** "That's fair. I'll release the standing slot, and you're welcome to book any open time online with payment at booking." Note it; do not chase.

## Case 2: the client disputes the fee

**Rule.** Check five facts before replying: did they accept the policy (date and how), was the pet ill or has it died, was the slot refilled, which reminders were delivered, and is this their first miss in 12 months. No accepted policy, an ill pet, a pet that has died, a refilled slot or a first miss: cancel the fee, and return it if already charged. Otherwise hold the fee, calmly, once. Never argue in a public review thread.

**Script, cancelling the fee (first miss)**

```
Hi [FIRST NAME], thanks for telling me. You've been with us [N] years
and this is the first time it's happened, so I've cancelled the [$40]
fee. Is [PET] well, and any bite since last time? If [HE/SHE]'s ill,
please call your vet first. If all's clear, tell me and I'll send times.
```

**Script, holding the fee**

```
Hi [FIRST NAME], I hear you, and I'm sorry it's frustrating. Here's what
I have: the appointment was [DATE/TIME]; reminders went to this number
on [DATE] and [DATE]; and the policy you accepted on [DATE] sets a [$40]
fee inside [24] hours. I waived it in [MONTH], so I'm keeping it this
time. I'd still like to see [PET]. Tell me about any change in health,
or any bite, since last time, and I'll send times.
```

**If they have filed a chargeback.** Do not contact them to argue. Respond through your processor with: the accepted policy and its timestamp, the booking record, reminder texts with delivery status, and the no-show note. Whether you win depends on your processor and the card network's rules; see [../../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md](../../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md).

**Prompt: assemble the evidence**

```
I need to respond to a card dispute for a missed-appointment fee. Below
are: my cancellation policy text and the date the client accepted it,
the appointment record, the reminder log with timestamps and delivery
status, and my notes. I have removed the client's surname, phone number,
address and card details. [PASTE]

Write a factual summary in under 200 words for the card processor:
what was booked, what the client agreed to and when, what notices were
sent, what happened, and the amount. Use only the facts I pasted. List
separately any piece of evidence that is missing or weak. No opinion
about the client.
```

## Case 3: sick pet and emergencies

**Rule.** You want a client with a coughing, vomiting or injured dog to cancel. A fee teaches them to bring the dog anyway, which puts other dogs and your staff at risk. Tell them to call their vet, waive every time, say so warmly, and leave new dates until the pet is well. Ask for nothing in writing the first two times; from the third "emergency" in a year, have a conversation, not a charge.

**Emergency signs first.** If the message mentions trouble breathing, collapse, a seizure, a pet that cannot stand, pale or blue gums, a swollen belly, overheating, heavy bleeding, an eye injury or sudden lameness, do not send the script. Phone them at once and tell them to call a vet or emergency clinic now.

**Script, pet is ill (no emergency signs)**

```
Thanks for letting me know, [FIRST NAME]. No fee, and you did the right
thing keeping [PET] home. Please call your vet today. No rush on a new
date: tell me when your vet says [PET] is ready. [NAME] will check in with
you in a few days.
```

Use the waiting period your vet contacts recommend for the symptom; do not diagnose. Scope limits are in [../pet-health-and-skin-detection/](../pet-health-and-skin-detection/).

**Script, owner emergency (after a no-show with no contact)**

```
Hi [FIRST NAME], we missed you and [PET] today and I wanted to check
you're both okay. If [PET] is hurt or unwell, please call your vet now.
No charge. Whenever you're ready, reply here and
I'll find a time.
```

Send that before anything about fees. If the reply is an emergency, the only correct answer is "I'm so sorry. Nothing owed. Take care of yourselves." If it is the pet that is hurt or ill, say "Please call your vet now" first.

**Script, third "emergency" in a year**

"I'm glad [PET]'s okay. I've noticed the last few visits have fallen through at the last minute. Is there a day or time that would be more reliable for you? I'd like to find a slot you can count on."

## Case 4: weather and the mobile van

**Rule.** Write the weather policy symmetrically and send it before the season. If the groomer cancels for safety (ice, flooding, an extreme-heat day that the van's cooling cannot handle (stop at 85°F inside, at 80°F for flat-faced, old, overweight or unwell dogs, or when the air conditioning fails), wildfire smoke, a breakdown), the client pays nothing and gets first choice of replacement slots. If the client cancels because of weather the groomer is still driving in, the normal window applies, with the courtesy waiver available. Decide go or no-go by a fixed time the evening before so clients are not waiting at home.

**Policy line**

> "If I cancel for unsafe roads, extreme heat or a van problem, you are never charged and you get first pick of new times. If you need to cancel, the usual [24]-hour notice applies, unless your pet is ill or has died. Then there's no charge."

**Script, groomer cancels the route**

```
Hi [FIRST NAME], [NAME] from [BUSINESS]. Roads in [AREA] look unsafe for
the van tomorrow, so I'm cancelling [PET]'s [TIME] visit. No charge, of
course. I've held [SLOT 1] and [SLOT 2] for you. Reply 1 or 2, or a better
day, and tell me of any health change or bite since last time.
```

**Script, client cancels for weather while you are running**

```
No problem, [FIRST NAME]. I am still running today, so this would
normally be inside the notice window, but I'll use your one courtesy
waiver for the year. Next opening on your street is [DATE]. If you'd
like it, reply with any change in [PET]'s health, or any bite, since last time,
and I'll confirm.
```

**Prompt: rebook a cancelled route**

```
I had to cancel tomorrow's mobile route. Here are the [N] cancelled
stops with address area, pet, service length and each pet's due date,
and here are my open slots for the next 10 days with the area I'm
working in each day. [PASTE BOTH]

Propose a new slot for each stop. Priorities: (1) pets already past
their due date first, (2) keep each stop on a day I'm in that area,
(3) do not exceed [6] stops a day. Give two options per client where
possible. Then write one short text per client offering those two
options and asking "Any health change or bite since last time?", using this
template: [PASTE]. Flag anyone you could not place.
```

Check drive times yourself; an LLM working from area names does not know the roads. Route tools are covered in [../mobile-route-optimization/](../mobile-route-optimization/).

## Case 5: multi-pet households

**Rule.** One household, one incident. Charge per appointment block, not per pet, and base the fee on one pet's service: 50% of the dearest one. A household that brings two of three dogs has not no-showed: charge nothing for the third unless it leaves an unfillable gap of more than an hour and it has happened before. Deposits for multi-pet bookings scale with the time held (for example $25 per pet, capped at $75).

Why cap it: a $40 fee times three dogs is $120 for one forgotten morning, which is close to the full bill and reads as a penalty. Fees that look like punishment are also the ones courts and card networks are least likely to uphold ([deposit-and-policy-automation.md](./deposit-and-policy-automation.md), legal caveats).

**Script, whole household missed (not their first miss, and they accepted the policy)**

```
[Same day] Hi [FIRST NAME], we missed [PET 1], [PET 2] and [PET 3] today. Is
everyone all right? If one is unwell, please call your vet; there's no charge.

[A later day, after a person has checked] Hi [FIRST NAME], the visit on [DATE]
was missed. Under the policy you agreed to on [AGREEMENT DATE], the fee is a
single [$50] for the booking, not per dog. If
one of them is ill, please call your vet; there's no fee. If something else
came up, tell me by [REPLY-BY DATE] and I won't charge it. When all three are well, I can do
[SLOT 1] or [SLOT 2]. Reply with any health change or bite since last time and
I'll confirm.
```

**Script, one of three did not come**

```
Lovely to see [PET 1] and [PET 2] today! Sorry [PET 3] couldn't make it.
No charge. Next time, if one of them is sitting out, a message the day
before lets me offer that hour to someone on the waitlist. Is [PET 3] well?
If not, please call your vet. If so, any bite or health
change since last time? If all's clear, shall I book [DATE]?
```

Software note: check whether your system counts a three-pet booking as one appointment or three, or your no-show rate and automatic fees will both be tripled for these households.

## Case 6: older clients who do not text

**Rule.** The reminder has to reach the client in a form they use. Missing an appointment because the only reminder was a text they never saw is the shop's failure, not theirs, and a fee in that case should be waived.

Options, in order of reliability:

1. **A printed appointment card** at pickup with the next date in large type, plus the same date written on their own calendar if they carry one.
2. **A personal phone call** two days before, from the same person each time, at a time of day they answer. Budget two minutes each.
3. **An automated voice reminder** if your software has one. MoeGo lets you set a client's reminder preference to "Call"; the client presses 1 to confirm or 2 to cancel, and an unanswered call does not leave a voicemail ([MoeGo help](https://help.moego.pet/en/articles/11403244-communication-3-types-of-appointment-reminders), checked Dec 2026). Because no voicemail is left, pair it with option 1. Prerecorded calls are regulated; get the client's agreement on the intake form and see [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).
4. **A family contact**, with the client's permission, who gets the text as well.
5. **A standing slot** ("every sixth Tuesday at 10") is easier to remember than a new date each time.

Mark the profile "phone reminders only" so nobody assumes the text did the job.

**Call script**

> "Hello [NAME], it's [YOUR NAME] from [SALON]. I'm ringing to remind you that [PET] is coming in this Thursday the [DATE] at [TIME]. Is that still all right for you? ... Lovely. Any change in [PET]'s health, or any bite, since last time? [If ill: "Please call your vet. There's no charge." Offer no date.] If anything changes, our number is [NUMBER]. We'll see you both Thursday."

**Voicemail**

> "Hello [NAME], this is [YOUR NAME] at [SALON] with a reminder that [PET]'s grooming is Thursday the [DATE] at [TIME]. If [PET] is unwell, please call your vet and let us know; there's no charge. To change it, or to tell us of any health change or bite since last time, please call [NUMBER, said slowly, twice]. See you Thursday."

**After a miss**

> "Hello [NAME], it's [YOUR NAME] at [SALON]. We were expecting [PET] this morning and I wanted to make sure you're both well. There's no charge. If [PET] is hurt or unwell, please call your vet now, and we can leave a new date until [PET] is better. If all's well, has there been any health change or bite since last time? Would you like me to find another day? And would a phone call the day before be helpful from now on?"

## One prompt for any difficult reply

Set the decision yourself; let the assistant do the wording.

```
You write client messages for a pet grooming business. Tone: warm,
plain, brief, never sarcastic, never "as per our policy".

Situation: [WHAT HAPPENED, WITH DATES]
Client: [N] years with us, [N] visits, [N] misses in the last 12 months.
Client's message, if any: "[PASTE]"
My policy: [PASTE THE RELEVANT LINES]
MY DECISION (do not change it): [WAIVE / CREDIT / CHARGE / MOVE TO
PREPAY / RELEASE]
Channel: [TEXT under 400 characters / EMAIL / PHONE SCRIPT]

Write the reply. Order: acknowledge, state the facts without blame,
give my decision in one sentence, offer a concrete next step with two
time options, and ask "Any change in health, or any bite, since last time?"
before anything is confirmed. If the pet is ill or hurt, instead say to call their vet, no
charge, and offer no dates. If the pet has died, only condolences. Do not promise anything I have not listed. Do not
mention health or legal matters beyond what I wrote. Then give me one
alternative version that is firmer and one that is softer.
```

Read every draft before sending. The errors to look for: a promise you did not make, a softened decision, and a detail from another client. See [../../risks-and-compliance/hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

## How a groomer makes money with this

1. Print the waiver matrix and put it by the phone. Consistent decisions are what make a fee defensible and a waiver feel like a gift.
2. Move three-time missers to prepay with the Case 1 script. You keep the client and stop paying for their empty slots.
3. Always send the "are you okay?" message before any charge. It costs one text and prevents the lost-regular outcome shown in [examples-and-case-studies.md](./examples-and-case-studies.md).
4. Mobile: publish the symmetrical weather policy before winter and before the summer heat, and use the route prompt to rebook a cancelled day within the hour.
5. Cap multi-pet fees at one service and check how your software counts those bookings.
6. Tag every non-texting client and give them a card, a call or a standing slot.
