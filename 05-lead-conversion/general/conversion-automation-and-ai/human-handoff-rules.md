---
title: Human Handoff Rules, AI Disclosure and Legal Lines
domain: lead-conversion
layer: general
type: conversion-automation-and-ai
angle: human-handoff-rules
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, automation-map.md, ai-receptionist-evaluation.md, mistakes.md, ../calling-texting-compliance/tcpa-and-consent.md, ../calling-texting-compliance/call-recording-laws.md, ../calling-texting-compliance/consent-language-templates.md, ../lead-qualification-and-bad-fit/red-flags.md, ../objection-handling/framework.md, ../phone-call-handling/outbound-callbacks.md, ../../../04-ai/_taxonomy.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Human Handoff Rules, AI Disclosure and Legal Lines

Not legal advice. This file sets the rules for when an automated or AI conversation must pass to a person, how to do it without losing the lead, what to disclose, and where the law draws lines for AI voices and bots. State-by-state AI disclosure law is tracked under `risks-and-compliance` in the [04-ai taxonomy](../../../04-ai/_taxonomy.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Why handoff decides conversion

Consumers' main objection to AI in service is not the AI; it is being unable to reach a person. In Gartner's survey of 5,728 customers, difficulty reaching a human was the top concern and 53% said they would consider switching to a competitor over AI use in customer service ([Gartner, 2024](https://www.gartner.com/en/newsroom/press-releases/2024-07-09-gartner-survey-finds-64-percent-of-customers-would-prefer-that-companies-didnt-use-ai-for-customer-service)). Let the bot book only after it has asked about bites, health, age and vaccines and every answer is clear. Hand everything else to a person fast.

## Handoff triggers

Configure these as hard rules, not suggestions.

| Trigger | Why | Handoff type |
|---|---|---|
| **Anyone wants a time or a booking** | A bite or health problem must come out first | No time until the AI has asked about bites, health, age and vaccines (script below). Any worrying or unclear answer: no slot, a person decides |
| **Matting is mentioned** | A tight mat can be an injury | Ask the mat question (script below). Circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: "Please see a vet first", no booking, instant alert |
| The person asks for a human, in any words | Respect and trust; also the top consumer concern | Immediate |
| The person asks "is this a real person / a bot?" | Answer truthfully, then offer a person | Offer |
| Price question outside the price table | A wrong quote is worse than a slow quote | Callback with time promise. If the coat is matted, ask the mat question first |
| **A pet hurt or unwell** | It may need a vet at once | "Please go to a vet now" if serious (script below) + instant alert that rings you |
| Any complaint, refund request or incident | High stakes, emotional, reputational | Ask first if the pet is hurt or unwell (row above), then immediate + urgent alert |
| Urgent or safety situation | Cannot wait | Immediate. Pet hurt: "Please go to a vet now." Person bitten: "Wash it with soap and running water for at least 15 minutes and see a doctor today." |
| The AI did not understand twice in a row | Third failure makes people hang up | Immediate |
| The person sounds upset or frustrated (keywords, raised repeats) | De-escalation is a human skill | Immediate |
| A screening answer hits a red flag: a bite, a health problem, no vaccine record (see the [grooming red-flag list](../../pet-industry-specifics/grooming-lead-qualification-and-declines/red-flag-list.md)) | Declining or special handling needs judgment | No slot offered; callback. Hurt or unwell now: vet now |
| Request to bend a policy (waive deposit, squeeze in, discount) | Bots must not negotiate | Callback |
| High-value lead (multiple services, recurring request, referral from a named client) | Worth a personal touch | Warm transfer if available |
| Legal or privacy request (delete my data, stop recording, stop contacting me) | Must be honored correctly | Stop contact: confirm once, then stop on every channel. Delete data: "I'm passing this to our owner, who will reply to you." Stop recording: end the recorded call and have a person take over, unrecorded. Log it and alert the owner |
| Conversation exceeds 4 minutes or 8 text turns without a booking | It is stuck | Offer a person |

## Three kinds of handoff

1. **Warm transfer** (best during hours): the AI rings you, gives a one-line brief ("Dana, new client, 30 lb doodle, wants Saturday, asked about matting"), and connects the caller. If you do not pick up within about 20 seconds it falls back to option 2.
2. **Promised callback** (default when you are busy): the AI captures name, number, need and the best time, states a specific promise, and sends you a text summary.
3. **Channel switch**: the AI offers to continue by text, which lets you answer between tasks.

The promise must be specific and kept:

- Weak: "Someone will get back to you."
- Strong: "Jen will call you back before 1:30 today from this number. Is that OK?"

Callback targets (unsourced, operating standard): during hours within 15 minutes for a new lead and 10 minutes for a complaint if you have a front desk. **If you groom alone:** an automatic text at once and a person within 2 hours, complaints first. After hours: by 8:30 a.m. the next open day. None of these times apply to a hurt or unwell pet: that alert rings you at once, day or night. How to run the callback itself: [outbound-callbacks](../phone-call-handling/outbound-callbacks.md).

## Scripts

**AI greeting (voice)**

> "Thanks for calling Happy Paws Grooming. I'm the salon's AI assistant, and this call is recorded. If your pet is hurt or unwell, please call your vet now. I can give you prices, ask a few questions so we can book you in, or get one of our team to call you back. What can I help with?"

**Before any time is offered**

> "Before I look at times: how old is he? Has he ever nipped or bitten anyone, and did it break the skin? Any health problems, or is he hurt or unwell now? Are his vaccines up to date? Any mats in his coat?"

All clear: offer times. Hurt or unwell now: vet now, no slot. Anything else worrying or unclear: "I'll have Jen look at that and call you before we set a time."

**Any mention of matting**

> "Does a mat go round a leg, his tail, an ear or his neck? Any sores, swelling, bad smell or maggots? If so, please take him to a vet first. We can't clip that safely."

**"Are you a real person?"**

> "I'm an AI assistant for Happy Paws. I can help with most things, or I can have Jen call you back. Which would you prefer?"

**Handing off a price question**

> "That one depends on a few things I'd rather not guess at. I'll pass your details to Jen so she can give you an accurate quote. She'll call you before 1:30 today. Can I confirm the best number?"

**A pet is hurt or unwell** (ask this first on any complaint)

> "I'm sorry. Is he hurt or unwell right now? If he's bleeding, struggling to breathe, overheated, very weak, can't stand, has collapsed, had a seizure or a fall, or it's near his eye, please go to a vet now; don't wait for us. If he's overheated, start cooling him with running water first. For anything else, please call your vet today. I'm alerting our owner this minute."

**Handing off a complaint, pet is fine**

> "I'm sorry that happened. I'm sending this to our owner now, and she'll call you before 1:30 today. Can you tell me briefly what happened?"

Say a time you can keep: within 10 minutes if you have a front desk, within 2 hours if you groom alone, by 8:30 a.m. the next open day after hours.

**Text or chat handoff**

> "Good question. I'm the salon's AI assistant and I want to get that right, so I'm bringing in Jen. She'll reply here within 15 minutes. If your pet is hurt or unwell, call your vet now." (If you groom alone, say "within 2 hours".)

**Human picking up the thread**

> "Hi Dana, Jen here, taking over from our assistant. I can see you asked about Milo's matting. Does any mat go round a leg, his tail, an ear or his neck, or are there sores, swelling, a bad smell or maggots? If so, please take him to a vet first. If not, can you send me a quick photo of his coat?"

The human should never make the lead repeat what they already told the bot. The summary exists to prevent that.

## Internal alert format

Text or app notification to the responsible person:

> NEW LEAD (callback by 1:30 pm): Dana R., 555-0142. Mini doodle "Milo", ~30 lb, first groom, some matting, none round a leg, tail, ear or neck, no sores or smell. Bites: none. Health: fine. Age 2. Vaccines: current. Quoted: none (outside table). Wants Sat. Source: phone 12:52. Reason for handoff: price outside table.

Complaints are prefixed URGENT and also sent to the owner.

## Disclosure: tell people it is AI

**Policy:** disclose in the first sentence, on every channel. Reasons:

1. **Honesty and trust.** People who discover it later feel tricked.
2. **State law is moving that way.** California's bot law (SB 1001, in force since 2019) makes it unlawful to use a bot online to mislead a person in California about its artificial identity in order to incentivize a sale, with a clear and conspicuous disclosure as the safe route ([B&P Code 17941](https://california.public.law/codes/business_and_professions_code_section_17941); [Assembly committee analysis](https://apcp.assembly.ca.gov/media/888)). Utah's AI law requires disclosure when a consumer clearly asks whether they are dealing with AI, as amended in 2025 (Utah Code 13-75-103, [SB 226 enrolled](https://le.utah.gov/Session/2025/bills/enrolled/SB0226.pdf); a clear AI disclosure at the start and throughout is a safe harbor, 13-75-104). California's AB 2905, effective 2025-01-01, requires the opening announcement of an auto-dialed prerecorded call to say when the message uses an AI-generated or significantly AI-altered voice (Public Utilities Code 2874; [CalMatters bill record](https://calmatters.digitaldemocracy.org/bills/b-24768), [De La Torre Review](https://www.thedelatorrereview.com/californias-ai-voice-disclosure-rule-when-robocalls-must-tell-you-the-voice-is-artificial/)). More states have bills pending; check yours.
3. **It costs little.** There is no good evidence that a brief, friendly disclosure reduces bookings for routine requests (I found no study either way).

Never instruct an AI to claim to be human or to use a staff member's name as if it were that person.

## The legal lines for AI voices

**Inbound vs outbound is the key distinction.**

- **Inbound** (the lead calls you, the AI answers): the TCPA's robocall consent rules are about calls a business *makes*. Answering your own line with an AI is not an outbound robocall. What applies: recording consent, AI disclosure, honesty.
- **Outbound** (the AI calls a lead back, makes reminder calls, or runs a reactivation campaign): the FCC ruled in February 2024 that AI-generated voices are "artificial" voices under the TCPA, so these calls need the called party's prior express consent, and prior express written consent when the call is marketing; the caller-identification and opt-out requirements for artificial-voice calls also apply ([Wiley on FCC 24-17](https://www.wiley.law/alert-FCC-Extends-Regulatory-Reach-Over-AI-Announces-TCPA-Restrictions-Cover-AI-Generated-Voices-in-Outbound-Calls); [FCC 24-17](https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf)). The ruling did not ban AI voice calls; it put them under the existing rules.

Practical rules:

| Use | Allowed? | Condition |
|---|---|---|
| AI answers inbound calls | Yes | Disclose AI and recording |
| AI texts back a missed caller | Yes | Informational, one message, opt-out, registered number. Include "If your pet is hurt or unwell, call your vet now" |
| AI calls back a lead who asked for a callback | Only with consent for artificial-voice calls | Add the AI-voice consent line to forms ([templates](../calling-texting-compliance/consent-language-templates.md)); otherwise a human makes the call |
| AI reminder calls to clients | With prior express consent | Informational only; key-press opt-out; 9 a.m. to 8 p.m. the client's time |
| AI calls to old leads with an offer | Only with prior express written consent | 10 a.m. to 7 p.m. the client's time, Monday to Saturday, no legal holidays, and never anyone who opted out. Rarely worth it for a salon; use text or email to opt-ins |
| AI texts in a two-way conversation the lead started | Yes | Disclose AI; honor STOP; hand off on request |

**Recording.** AI receptionists record and transcribe by design. Use the all-party disclosure everywhere ([call-recording-laws](../calling-texting-compliance/call-recording-laws.md)).

**You are responsible for what it says.** Utah law states it is not a defense to a consumer-protection violation that generative AI made the statement or did the act (Utah Code 13-75-102, [SB 226 enrolled](https://le.utah.gov/Session/2025/bills/enrolled/SB0226.pdf); fines up to $2,500 per violation of that chapter). Assume the same everywhere: a price or promise the bot makes is your price or promise.

## Handoff quality checks

Weekly, from transcripts:

| Check | Target |
|---|---|
| Requests for a human honored on the first ask | 100% |
| Handoffs with a complete summary | 100% |
| Callback promises kept on time | 95%+ |
| Leads who had to repeat themselves | 0 |
| Conversations where the AI failed to understand 3+ times | 0 |
| Prices quoted outside the table | 0 |

## How a groomer makes money with this

- Write the trigger table and the safety questions into your AI's instructions before launch, and test that it gives no time until they are answered. The leads that trip these triggers (complicated quotes, referrals, upset people) need a person most.
- Make the callback promise specific and keep it. A new-lead callback inside 15 minutes (2 hours if you groom alone) preserves most of the speed advantage the AI created; one that slips to tomorrow wastes it.
- Keep AI on inbound and text; keep outbound voice human unless you have collected AI-voice consent. That one rule avoids the main legal exposure.
- Disclose AI in the greeting and offer a person. It is the cheapest protection against the "I couldn't reach anyone" review.
- Audit the six weekly checks: at about $135 of first-year margin per booked client (unsourced estimate, [standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)), two saved handoffs a month cover a $149 plan.
