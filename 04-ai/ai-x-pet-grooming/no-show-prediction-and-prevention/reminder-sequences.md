---
title: Reminder sequences — timing, reply-to-confirm, escalation and wording
domain: ai
type: no-show-prediction-and-prevention
angle: reminder-sequences
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./numbers-and-benchmarks.md, ./risk-scoring-methods.md, ./backfill-workflow.md, ./prompts-and-templates.md, ./tools-and-vendors.md, ../ai-receptionist-and-phone/, ../ai-client-communication-and-records/, ../../risks-and-compliance/, ../../no-code-workflows/, ../../../01-marketing/email-sms-marketing/, ../../../02-pet-grooming/no-shows-deposits/reminder-cadence.md, ../../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Reminder sequences

A reminder has two jobs. The obvious one is to stop people forgetting. The more valuable one is to pull bad news forward: a client who replies "can't make it" 48 hours out has handed you a slot you can still sell. Design the sequence for both.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What the evidence supports

- Any reminder beats none: about 25% fewer no-shows across randomized studies ([Robotham et al., BMJ Open, 2016](https://pubmed.ncbi.nlm.nih.gov/27798006/)).
- Several reminders beat one (same review).
- A text performs about as well as a phone call ([Cochrane review, 2013](https://pubmed.ncbi.nlm.nih.gov/24310741/)).
- Wording matters. In a 161,587-appointment trial, the best message cut no-shows from 21.1% to 14.2% and raised advance cancellations; it reminded people that a missed appointment takes the place of someone who needs it ([Berliner Senderey et al., PLOS ONE, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310733)).

Details and caveats are in [numbers-and-benchmarks.md](./numbers-and-benchmarks.md).

## The recommended sequence

| # | When | Channel | Who gets it | Purpose |
|---|---|---|---|---|
| 0 | At booking | Text + email | Everyone | Confirm details, state the policy, calendar link |
| 1 | 7 days before | Email (or text) | Only appointments booked 3+ weeks ahead | Jog memory while rescheduling is painless |
| 2 | 72 hours before (48 if your window is 24 hours) | Text with reply Y / N | Everyone | Get a confirmation or an early cancel, before the policy window closes |
| 3 | 24 hours after #2 with no reply | Text, personal tone | Unconfirmed only | Second ask |
| 4 | Same day as #3, afternoon | Phone call (owner or front desk; AI voice agent only if the client agreed to automated calls) | Unconfirmed **and** medium/high risk | Last attempt; decide whether to release the slot |
| 5 | Morning of (salon) or "on my way" with ETA (mobile) | Text | Everyone | Logistics: arrival window, parking, potty walk, be home |

**Why 72 hours for the confirm request.** If your cancellation window is 48 hours, a reminder that lands at 48 hours gives the client no free way out, so they either pay or ghost. Sending the confirm request a day *before* the window closes lets them cancel honestly, and gives you two to three days to refill. Set the confirm request at (policy window + 24 hours).

**Unconfirmed is a status, not a verdict.** Many reliable regulars never reply. That is why step 4 is limited to unconfirmed appointments that also score medium or high in [risk-scoring-methods.md](./risk-scoring-methods.md). A loyal six-year client who ignores texts gets left alone.

## Setting up reply-to-confirm

Most grooming and salon systems support a keyword reply that updates the appointment status. Check that yours does both halves: confirm *and* cancel.

**MoeGo** (from its help centre, checked Dec 2026):
- Reminder templates accept two variables. With `{ReplyYConfirm}` in the template, a reply of exactly y, yes or confirm marks the appointment confirmed. With `{ReplyNCancel}`, a reply of exactly n, no or cancel cancels it. The reply must be the keyword alone; "Yes see you then!" will not register ([MoeGo help: auto messages, reminders and replies](https://help.moego.pet/en/articles/11394911-communication-set-up-auto-messages-reminders-and-replies)).
- A second reminder can be set to go only to appointments still unconfirmed, and auto-replies can acknowledge the Y or N.
- Practical consequence: tell clients in the text to reply with the single letter, and turn on an alert for free-text replies the system did not catch, because one may say the pet is ill. A daily scan is only a backstop.

**Square Appointments**: sends booking confirmations and reminders by text and email ([Square help: confirmations and reminders](https://squareup.com/help/us/en/article/6729)). Timing is picked from a drop-down of lead times ([steps](./platform-setup-walkthroughs.md)). Reply-keyword behavior was not verified in Dec 2026; test with your own phone.

**DaySmart Pet**: automated text and email reminders are in every plan; clients can reply C to confirm or X to cancel once those toggles and the Messaging Service are on. Reminders go out 1 to 7 whole days ahead, never the same day ([steps](./platform-setup-walkthroughs.md)), so send the morning-of text by hand. Open conversation by text needs two-way texting, included from Deluxe Growth or as an add-on ([DaySmart Pet pricing](https://www.daysmart.com/pet/prices/), Dec 2026). Match the reply letters in the templates below to your software: Y and N here, C and X in DaySmart.

**Gingr**: automated reminders in every plan; two-way SMS is a paid add-on ([Gingr pricing](https://www.gingrapp.com/pricing), Dec 2026).

**Vagaro**: automated reminders and confirmation requests are standard; specific keyword behavior not verified.

If your software cannot cancel by reply, include a reschedule link, or route replies to a shared inbox someone checks twice a day, hurt or ill pets first. Add an instant auto-reply: "If your pet is hurt or ill, go to your vet or an emergency clinic now; no charge." An allow-cancel-by-reply setting worries some owners ("it makes cancelling too easy"). It should. A cancel you hear about at 72 hours is a slot; a silent no-show is a hole.

## Wording templates

Keep each text to about 300 characters, lead with pet name and time, give one clear action. Replace bracketed fields with your software's merge tags.

**#0 Booking confirmation**
```
[SALON]: [PET] is booked for [SERVICE] on [DAY, DATE] at [TIME] with [GROOMER].
Need to change it? Reply here or use [LINK] at least [48] hours ahead so
another pup can take the spot. If [PET] is ill, call your vet and tell us; no
fee. Policy: [SHORT LINK]. Reply STOP to opt out.
```

**#2 Confirm request (72 h)**
```
[SALON]: Hi [FIRST NAME], [PET]'s groom is [DAY] at [TIME]. [GROOMER] has set aside
[DURATION] just for [PET]. Reply Y to confirm or N to cancel. If plans
changed, telling us today lets a dog on our waitlist take the spot.
Any change in [PET]'s health, or any bite, since last time? Please tell us.
```
A person reads every answer. If the client reports a change or a bite, or the vaccines on file have lapsed, that person reviews it before the visit is confirmed. A pet that is hurt or ill now goes to a vet, not to a groom.

**#3 Second ask (unconfirmed)**

Use the last line only for new clients, or medium- and high-risk clients with no deposit paid. Leave it out for reliable regulars, and never release a slot a deposit is holding.
```
Hi [FIRST NAME], it's [OWNER NAME] at [SALON]. I haven't heard back about
[PET]'s appointment [DAY] at [TIME]. Can you reply Y so I know to hold it?
Any change in health, or any bite, since last time? If [PET] is ill, call your
vet and tell me; no fee.
After [TIME TOMORROW] I'll need to offer the spot to the waitlist.
```

**#4 Call script (30 seconds)**
```
"Hi [FIRST NAME], this is [NAME] from [SALON] about [PET]'s appointment on
[DAY] at [TIME]. I just need a quick yes or no so I can plan [GROOMER]'s day.
... Great. Any change in [PET]'s health, or any bite, since last time? /
No problem, is [PET] well? (If ill: "Please call your vet. There's no charge."
Offer no date.) If well: when would work better? I have [TWO OPTIONS]."
```
Voicemail: same first sentence, then "Text Y to this number to keep it. I'm holding it until [TIME]. Tell us of any health change or bite since last time. If [PET] is ill, please call your vet and let us know; there's no fee."

**#5 Morning-of, salon**
```
[SALON]: See you today at [TIME]! A quick potty walk before drop-off helps [PET]
settle. If [PET] is ill or hurt, call your vet and tell us; no fee. Running late? Text us; after [15] min we may need to shorten the
service or reschedule.
```

**#5 Mobile "on my way"**
```
[SALON]: [GROOMER] is on the way to [PET], arriving about [ETA]. Please have [PET]
ready and a parking spot near the door. If [PET] is ill, call your vet and
tell us; no fee. If no one is home at arrival we wait
[10] minutes, then the visit is treated as a missed appointment.
```

**Why these are worded this way.** Template #2 uses the "someone else is waiting for this slot" idea that won the PLOS ONE trial, phrased as a benefit to another dog, not as a scolding. Template #3 switches to a named person and a deadline, because a message that reads like a human wrote it gets more replies than a system notice (unsourced judgment). None of them mentions the fee; the policy is linked in #0 and the fee comes up only if needed.

## Using an LLM for the wording

- Generate three variants of #2 and #3 in your voice, then rotate them monthly and compare confirmation rates ([prompts-and-templates.md](./prompts-and-templates.md)).
- Translate the set for Spanish-speaking clients and have a fluent speaker check it.
- Do not let an AI send free-form reminders on its own. Fixed, approved templates with merge fields are safer and cheaper; the AI's job is drafting.
- An AI voice agent can make the step-4 calls and take reschedules. If the pet is ill or hurt it must say "please call your vet now, there's no charge", offer no date and alert a person. See [`../ai-receptionist-and-phone/`](../ai-receptionist-and-phone/); say at the start that it is an automated assistant and, if so, that the call is recorded, and check AI-voice consent rules first.

## Texting rules in brief (not legal advice)

- **Consent.** Appointment reminders are informational, not marketing, and the general view in the legal summaries I reviewed is that a client who gives you a mobile number for their appointments has consented to reminders about them; marketing texts need separate written consent ([state-by-state summary, checked Nov 2026](https://gdprlocal.com/text-messaging-laws-by-state/)). Put a consent line on your intake form and online booking anyway.
- **Stop the sequence** the moment a visit is cancelled or you learn the pet has died, for every message still queued.
- **Keep promotions out of reminders.** Adding "20% off de-shedding this month!" can turn an informational text into a marketing one with stricter rules.
- **Opt-out.** Honor STOP and any plain-language request. The FCC's revised opt-out rule, in force since November 25, 2026, gives you at most 10 business days to act on a request (aim for the same day). It lets senders designate specific opt-out methods but defaults to "any reasonable means" if they do not ([DLA Piper, Oct 2026](https://www.dlapiper.com/en/insights/publications/2026/10/fcc-tcpa-rule)). Your software handles STOP; you must handle "please stop texting me" typed in a reply.
- **Hours.** The federal telemarketing window is 8 am-9 pm local time, and whether it binds consented texts was still an open FCC question in the summaries I reviewed; several states are tighter, with Florida, Oklahoma, Washington and Oregon commonly cited at 8 am-8 pm, and sources disagree on details. Schedule reminders between 9 am and 7 pm in the client's time zone. A pure reminder is not a sales message, so a Sunday reminder for a Monday groom is normal; anything promotional waits for 10 am-7 pm, Monday to Saturday, off legal holidays, because Pennsylvania bars sales texts on Sundays and holidays ([state table](../../risks-and-compliance/appointment-texts-state-by-state.md)).
- A client who opts out of texts still needs reminding: flag them for email or a call.

Full treatment: [`../../risks-and-compliance/`](../../risks-and-compliance/).

Timing evidence is in [reminder cadence](../../../02-pet-grooming/no-shows-deposits/reminder-cadence.md); more wording is in [reminder sequences](../../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md).

## How a groomer makes money with this

1. Open your reminder settings today. Confirm there are at least two reminders, that the main one asks for a Y/N reply, and that it fires one day before your cancellation window closes.
2. Rewrite the main reminder using template #2.
3. Add the "unconfirmed only" second reminder (template #3).
4. Each afternoon, filter tomorrow-plus-one for unconfirmed appointments, cross-check with the risk score, and call the two or three that matter.
5. Treat every "N" reply as a trigger for the backfill routine in [backfill-workflow.md](./backfill-workflow.md) within 15 minutes: texts to opted-in clients only, 10 am-7 pm Monday to Saturday, otherwise by phone.
6. Track confirmation rate and early-cancel share monthly ([metrics-and-mistakes.md](./metrics-and-mistakes.md)).
