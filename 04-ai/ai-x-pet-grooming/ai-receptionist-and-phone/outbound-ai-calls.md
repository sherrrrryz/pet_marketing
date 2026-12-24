---
title: Outbound AI voice calls for groomers — confirmations, waitlist offers and win-back
domain: ai
type: ai-receptionist-and-phone
angle: outbound-ai-calls
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, vendor-comparison.md, voice-vs-text-back.md, mistakes-and-failure-modes.md, call-flow-and-script-design.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/compliance-checklist.md, ../../risks-and-compliance/call-recording-consent.md, ../../risks-and-compliance/ai-disclosure-laws-by-state.md, ../no-show-prediction-and-prevention/reminder-sequences.md, ../no-show-prediction-and-prevention/backfill-workflow.md, ../../no-code-workflows/rebooking-reminder.md, ../../../01-marketing/lapsed-customer-reactivation/win-back-sequences.md, ../../../01-marketing/email-sms-marketing/list-building-and-consent.md, ../../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md, ../../../03-pet-marketing/inquiry-and-phone-conversion/waitlist-management.md, ../../../02-pet-grooming/no-shows-deposits/reminder-cadence.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Outbound AI voice calls

Everything else in this folder is about calls you answer. This file is about calls the AI places: confirming tomorrow's appointments, offering a cancelled slot to the waitlist, and calling lapsed clients. The legal position flips the moment the AI dials. Answering is lightly regulated; dialing with an artificial voice is the exact activity the federal robocall law was written for.

This is general information, not legal advice. The full rules, state list and consent wording are in [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Only the parts that decide outbound voice are summarised here.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The rule in five lines

1. The FCC ruled on February 8, 2024 that an AI-generated voice is an "artificial" voice under the Telephone Consumer Protection Act ([FCC](https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal)). An AI agent that dials a client is treated like a prerecorded robocall.
2. An **informational** AI call to a mobile number (a reminder about an appointment the client booked) needs prior express consent. Giving you the number for appointment contact generally counts.
3. A **marketing** AI call (an offer, a win-back, an upsell) needs prior express **written** consent that names your business and says calls may use an artificial voice.
4. Damages are $500 per call, up to $1,500 if willful, with no small-business exemption ([47 U.S.C. § 227](https://www.law.cornell.edu/uscode/text/47/227)).
5. Several states add their own limits on hours, call frequency and consent (Florida, Oklahoma, Maryland, Washington, Oregon, Texas, Virginia, Pennsylvania). Pennsylvania's Act 47, in force since October 18, 2026, bars artificial-voice sales calls without prior express written consent, and bars sales calls on Sundays, on legal holidays, before 9 am and after 7 pm. The client's state applies, not yours. Check locally.

Federal rules also require an artificial-voice call to identify the business at the start and give a callback number (long-standing rule in 47 CFR § 64.1200(b), stated from model knowledge; verify the current text). Opt-out handling changed on November 25, 2026; see the TCPA file for the mechanics.

## Five outbound jobs, ranked by risk

| Job | Type | Consent you need | Risk | Better channel |
|---|---|---|---|---|
| Appointment confirmation or reminder | Informational | Number given for appointment contact | Low, if the call contains no offer | Text, nearly always |
| Waitlist or cancelled-slot offer to a client who asked to be on the waitlist | Grey. It answers a request the client made, but it also sells a slot | Safest: written consent on the waitlist form that mentions automated or AI calls and texts | Medium | Text first, AI call only for the top two names |
| Win-back call to a lapsed client | Marketing | Prior express written consent naming artificial-voice calls | High | Text or email to opted-in clients; a human call for high-value clients |
| Calling back a missed caller within minutes | Reply to their inquiry | Defensible as a response; do not add an offer | Low to medium | A text-back is cheaper and does the same job |
| Cold calls to purchased lists, "new puppy owner" lists | Marketing to strangers | You will not have it | Do not do this | None |

A person dialing and talking is not an artificial voice. If you have 40 lapsed clients worth calling and no written AI-voice consent on file, the legal route is a human making 40 calls from a script, with the AI drafting the script and logging the results.

## When a text is better (most of the time)

- **Cost.** On Quo an outbound AI call uses 50 credits, which is about $0.17-$0.31 inside the published credit tiers and up to about $0.38 at overage rates, against about 1 cent per automated SMS segment ([Quo pricing](https://www.quo.com/pricing), read 24 Dec 2026).
- **Reach.** Many people do not pick up unknown numbers, so an AI call often ends as a voicemail, and an AI voicemail still counts as an artificial-voice call. A text is read on the client's schedule (unsourced estimate; no grooming-specific answer-rate study found).
- **Reply path.** "Reply C to confirm" updates your calendar. A call needs speech recognition to get one word right.
- **Consent.** Your reminder texts already run on the consent the client gave at booking.

An AI voice call earns its place in three narrow cases:

1. **Clients without a mobile number or who do not text.** Often older clients with landlines. Landline informational calls carry less TCPA exposure than mobile ones (model knowledge; confirm), and a voice reminder is the only way to reach them.
2. **Same-day slot filling when the text went unanswered.** A cancelled 2 pm slot is worth $78 only if filled by noon.
3. **High-risk appointments.** A new client on a long first groom who has not replied to two texts. A call is a stronger nudge than a third text, and a human call is stronger still.

## Consent wording to add now

Put this next to the SMS box on your booking and intake forms, unticked by default. Adapt it with the sample wording in [compliance-checklist.md](../../risks-and-compliance/compliance-checklist.md) and have a lawyer review it for your state.

```
[ ] I agree that [BUSINESS NAME] may call or text me at the number above with
offers and rebooking reminders, including calls that use an automated or
AI-generated voice. Consent is not required to book. Reply STOP or tell us
at any time to opt out.
```

Store the date and the form version per client. Without that record, treat the client as not consented.

## Scripts

Each script opens with the business name, says it is an automated assistant, and gives a way out. Check the opt-out list just before each call. Delete the recording sentence only if recording and transcription are both off. Keep every call under 40 seconds.

**Confirmation (informational, no offer):**

```
Hi, this is the automated assistant for [BUSINESS NAME], calling about
[PET NAME]'s grooming appointment on [DAY] at [TIME].
This call is recorded and transcribed.
Say "confirm" to keep it, "change" if you need a different time,
"person" for a call back from the team, or "stop" to end automated calls.
[If change] Someone from our team will call you. If [PET NAME] is unwell, please call your vet now.
[If confirm] Any change in [PET NAME]'s health, or any bite, since last time?
[If yes] Thanks for telling me. If [PET NAME] is unwell, please call your vet now.
Someone from our team will call you before the visit. Goodbye.
[If no] Great, [PET NAME] is confirmed. Please arrive five minutes early.
Our number is [PHONE]. Goodbye.
[If stop] Done. You won't get automated calls from us again. Goodbye.
[If no answer: leave] This is [BUSINESS NAME]'s automated assistant confirming
[PET NAME] on [DAY] at [TIME]. Call or text [PHONE] to change it,
to tell us about any change in health or any bite, or to stop automated calls.
```

Do not add "and ask about our de-shed special". That sentence turns an informational call into a marketing call.

**Waitlist slot (only to clients who joined the waitlist and agreed to automated contact):**

```
Hi, this is the automated assistant for [BUSINESS NAME]. This call is recorded
and transcribed. Our number is [PHONE]. You asked us to let you know about an earlier opening for [PET NAME]. We have [DAY] at [TIME].
Say "yes" to take it or "no" to stay on the list. To stop these calls, say
"stop".
[If yes] Any change in [PET NAME]'s health, or any bite, since last time?
[If no change, and seen here before with vaccines on file] It's yours. You'll get a
text confirmation in a minute.
[If any change, or a new pet] Thanks. Someone from our team will call you before we
confirm it. If [PET NAME] is unwell, please call your vet now.
[If no answer] Do not leave the slot details and move on; call the next name
after [10] minutes.
```

**Win-back (only with written AI-voice consent on file):**

```
Hi [CLIENT NAME], this is the automated assistant for [BUSINESS NAME].
This call is recorded and transcribed. Our number is [PHONE].
It has been about [N] weeks since [PET NAME]'s last groom, and [GROOMER NAME]
has openings on [DAY 1] and [DAY 2]. Say "book" or "person" for a call back.
To stop these calls, say "stop".
[If book] Any change in [PET NAME]'s health, or any bite, since we last saw them?
[If no] Thanks, I'll text you the link. [If yes] Someone from our team will call you.
If [PET NAME] is unwell, please call your vet now.
```

Agent rules to paste into the outbound instructions:

```
- Call only between 10 am and 7 pm in the client's local time, Monday to Saturday,
  never on a legal holiday.
- One attempt per client per campaign. Never retry the same day.
- If the person says stop, remove, don't call, or sounds upset: apologise,
  confirm removal, end the call, and tag the record DO NOT CALL. This covers every pet on that number,
  and marketing texts too.
- If the person says the pet has died: say you are sorry, offer nothing, end
  the call and tell [OWNER NAME] so all messages about that pet stop.
- If the person says the pet is hurt or ill now: say "please call your vet or the nearest
  emergency vet now", offer no time, end the call and alert [OWNER NAME] at once.
- If they mention a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or
  maggots: say "please have a vet see that first", offer no time, and alert [OWNER NAME].
- Never discuss price changes, health or behaviour on an outbound call.
  Offer a callback from a person.
- If a child or someone other than the client answers, ask for the client once,
  then end politely.
```

## Vendor support (as of 24 Dec 2026)

| Vendor | Outbound AI calls | Source |
|---|---|---|
| Quo Sona | Yes, on request through the Quo Agent or your own agent; 50 credits per call, unconnected calls free | [Sona pricing doc](https://support.quo.com/core-concepts/ai-automations/sona/sona-pricing.md) |
| My AI Front Desk | 20 outbound calls a day on the $99 plan, with a verified outbound number | [pricing](https://www.myaifrontdesk.com/pricing) |
| Dialzara | Separate outbound product: $750/month for 1,500 contacts, $1,000 for 2,000, $1,500 for 3,000 | [pricing](https://dialzara.com/pricing/) |
| Podium AI Employee | Vendor says it "re-engages past customers"; channel and price not stated | [product page](https://www.podium.com/product/ai-employee) |
| Bland AI, Retell AI, GoHighLevel | Yes; these are built for outbound campaigns. Bland's free plan caps at 100 calls a day | [Bland](https://www.bland.ai/pricing), [Retell](https://www.retellai.com/pricing), [HighLevel](https://help.gohighlevel.com/support/solutions/articles/155000006652-ai-product-pricing) |
| Goodcall | Not mentioned; pricing page describes inbound only | [pricing](https://www.goodcall.com/pricing) |
| Rosie, Smith.ai, CallRail Voice Assist, AgentZap, FetchDesk | Not verified | n/a |
| Groomer.io | Automated "on the way" and pickup calls are recorded messages, not AI. A prerecorded voice needs the same consent as an AI voice | [software matrix](../grooming-software-ai-features/vendor-by-vendor-feature-matrix.md) |

No vendor's consent checkbox protects you. The business that places the call carries the liability, so the consent record has to live in your own client list.

## Setup steps

1. Add the consent line above to your forms today. It takes months to build a consented list.
2. Export clients into three lists: mobile with written AI-voice consent, mobile without, landline.
3. Turn on text confirmations, with no offer in them, for every client with a booking who has not opted out of texts (see [../no-show-prediction-and-prevention/reminder-sequences.md](../no-show-prediction-and-prevention/reminder-sequences.md)).
4. Add AI confirmation calls only for the landline list and for unconfirmed appointments the afternoon before.
5. For cancellations, run the text backfill in [../no-show-prediction-and-prevention/backfill-workflow.md](../no-show-prediction-and-prevention/backfill-workflow.md); let the AI call only waitlist clients who ticked the box.
6. Win-back by AI voice goes only to the consented list. Everyone else gets email, a consented text, or a human call, and anyone who opted out of a channel gets nothing on it.
7. Log every call: date, time, number, script used, result, opt-out. Keep it four years (model knowledge on the limitation period).

## Dollar math

Salon, 300 appointments a month, $78 ticket.

- **Confirmations.** 30 landline-only clients a month. If AI calls cut their no-shows from 3 to 1, that is 2 x $78 = $156 a month of revenue, about $67 kept after groomer pay and supplies, for 30 calls at about $0.38 each ($11). Worth doing.
- **Slot filling.** 8 late cancellations a month. Texts fill 4. An AI call to the next two waitlist names fills 1 more: $78 a month of revenue, about $34 kept, for a handful of calls.
- **Win-back.** 150 lapsed clients, 25 with written AI-voice consent. If 3 of 25 rebook, that is 3 x $78 = $234 of revenue now (about $100 kept), more if they return to an 8-week cycle. Calling the other 125 by AI would risk 125 x $500 = $62,500 to chase roughly $1,170. A consented text or a human call gets most of that with none of the exposure.

All conversion rates here are assumptions (unsourced estimates); replace them with your own after the first month.

## How a groomer makes money with this

1. Add the AI-voice consent line to booking and waitlist forms this week. It costs nothing and is the only thing that makes outbound voice usable later.
2. Use text for confirmations and gap-fills; add AI calls only for landline clients and unconfirmed high-value appointments.
3. Keep every informational call free of offers.
4. For win-back, have the AI write the list, the script and the follow-up text, and let a person dial anyone without written consent, skipping clients who asked not to be called and anyone whose last visit was more than 18 months ago (the usual limit of the existing-customer exception to the federal Do Not Call list; model knowledge, check your state). Twenty human calls on a slow Tuesday at a 15% rebook rate is 3 grooms, about $234 of revenue.
5. Never upload your whole client list to an outbound AI dialer. One afternoon of calls can cost more than the shop nets in a year.
