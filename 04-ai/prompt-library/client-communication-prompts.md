---
title: Client communication prompts - inquiries, policies, hard conversations and follow-up
domain: ai
type: prompt-library
angle: client-communication-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, setup-prompts.md, marketing-prompts.md, operations-prompts.md, ../ai-x-pet-grooming/ai-client-communication-and-records/_overview.md, ../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md, ../ai-x-pet-marketing/personalized-pet-owner-messaging/_overview.md, ../risks-and-compliance/hallucination-and-brand-risk.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../05-lead-conversion/general/objection-handling/price-objections.md, ../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md, ../../03-pet-marketing/price-increases-and-communication/announcement-templates.md, ../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md, ../../02-pet-grooming/customer-service-experience/difficult-conversations-scripts.md, ../../02-pet-grooming/client-policies-forms/matted-pet-release.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Client communication prompts

Eighteen prompts for one-to-one messages: the inquiry you answer between dogs, the policy you hate enforcing, the conversation you have been putting off. They assume PROFILE, VOICE, POLICIES and GUARDRAILS from [setup-prompts.md](setup-prompts.md) are saved.

How to use them safely:

- **You send, not the AI.** These produce drafts. Read each one; the model can state a price or a fact about the pet that is wrong ([hallucination-and-brand-risk.md](../risks-and-compliance/hallucination-and-brand-risk.md)).
- **First names and pet names only.** Leave phone numbers, addresses and payment details out of the chat.
- **Templates beat one-offs.** Run each prompt once, fix the result, and save it as a canned reply in your grooming software or phone keyboard. Finished, human-tested scripts are in [grooming-scripts-and-templates](../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md); use the prompts here to adapt them to your voice and to unusual cases.
- **Marketing texts need a check at the moment of sending.** COM-12, or any text with an offer or a "time to book" line, goes only to clients who agreed to marketing texts. Right before sending, remove anyone who replied STOP (it covers every pet on that number), pets that have died and clients with an open complaint. Marketing email needs your postal address and an unsubscribe link; in Canada it also needs consent.
- **A hurt or ill pet is never a template.** Trouble breathing, collapse, a seizure, not being able to stand, bleeding, an eye injury, a swollen belly, overheating or sudden lameness: get the pet to a vet at once and phone the owner.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## New inquiries

### COM-01 Reply to a new inquiry with a quote range

**Feed in:** the owner's message, anything you know about the dog. **Good output:** under 110 words, a price range from your menu with what moves it, then the safety questions. Times come only after a person has read the answers.

```
A new client sent the message below. Write my reply as a text, under 110 words, in my VOICE.

Answer their actual question first. Give a price range from my menu for this dog and say in one clause what moves it within the range (coat condition, size, behaviour). SAFETY ANSWERS CHECKED BY ME: [NO / YES]. If NO, ask in one line about any bites, health problems, age and vaccines, say I will send times once I have read the answers, offer no time, and include "If your pet is hurt or unwell, please call your vet now, don't wait for us." If YES, offer two specific openings: [SLOT 1], [SLOT 2]. If the message mentions a hurt or ill pet, a new lump or limp, sores, a bad smell or a mat tight round a leg, tail, ear or neck, write no quote and offer no time: tell them to call their vet now. If my menu does not cover this dog, say I will confirm after seeing the coat rather than guessing a price.

THEIR MESSAGE: [PASTE]
WHAT I KNOW: [BREED, WEIGHT, AGE, LAST GROOM]
```

### COM-02 Intake questions for a new dog

**Feed in:** breed or type and what the owner asked for. **Good output:** 6-8 questions a client can answer by text in two minutes, most important first.

```
Write the intake questions I send before I offer a first appointment to a [BREED/TYPE] whose owner wants [SERVICE]. I need what affects time, price and safety: coat condition and last groom date, weight, age, health issues and medications, any bite or snap at a person or animal, behaviour with handling, nails, dryers and other dogs, vaccination status as my POLICIES require, and the look the owner wants (ask for a photo). Also ask if any mat circles a leg, tail, ear or neck. Six to eight questions, answerable by text in two minutes, friendly, numbered. Offer no time. Open with: "If your pet is hurt or unwell, please call your vet now, don't wait for our reply."
```

### COM-03 Price objection reply

**Feed in:** what they said, your price, what is included. **Good output:** no apology, no discount, one sentence of value, a way forward. More in [price-objections.md](../../05-lead-conversion/general/objection-handling/price-objections.md).

```
A prospect replied to my quote of $[X] for [SERVICE, DOG] with: "[THEIR WORDS]". Write a reply under 70 words that does not apologise or discount. Acknowledge the concern, explain in one sentence what the price covers for this particular dog (time, handling, products), and offer a real alternative if I have one: [LOWER-COST OPTION, E.G. BATH AND TIDY, OR NONE]. End with [THE SLOT, IF I HAVE CHECKED BITES, HEALTH, AGE AND VACCINES; OTHERWISE ask about those]. Give a second version that politely lets them go.
```

### COM-04 Decline a dog that is not a fit

**Feed in:** the reason (size, aggression history, health, breed you do not take). **Good output:** kind, final, with a referral if you have one.

```
I need to decline this booking: [DOG AND REASON]. Write a short message that is kind and clearly final, explains the reason as being about the dog's safety and comfort or my equipment and training, does not criticise the owner or the dog, and suggests [REFERRAL: VET GROOMING, A NAMED COLLEAGUE, OR "a groomer with experience in X"]. If the reason is a bite that broke skin, suggest only a vet clinic that grooms. If it is illness, sores or a tight mat, tell them to see their vet first. Do not call the dog "aggressive" or "dangerous". Under 80 words.
```

## Before the appointment

### COM-05 Booking confirmation and prep

**Feed in:** appointment details, policies that apply. **Good output:** one text with date, time, drop-off window, what to bring, and the cancellation rule in a single calm sentence.

```
Write the confirmation text sent to a new client after I have read their safety answers and agreed the time. Merge fields: [PET NAME], [DATE], [TIME], [SERVICE]. Include: drop-off window or arrival window for mobile, expected duration, what to bring or do beforehand (vaccination proof per POLICIES, a walk first, no meal right before), my cancellation and deposit rule in one neutral sentence, and "If [PET NAME] is ill or hurt, call your vet and tell us; no fee." Under 480 characters. Then a shorter version for returning clients that also asks "Any change in health, or any bite, since last time?"
```

### COM-06 Reminder sequence

**Feed in:** your reminder timing. **Good output:** three short texts with confirm-by-reply, and wording for the no-reply case. Prevention tactics in [no-show-prediction-and-prevention](../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md).

```
Write appointment reminders: one sent [3 DAYS] before asking the client to reply C to confirm and to tell me about any change in health, or any bite, since last time, one the day before that says "If [PET NAME] is ill or hurt, call your vet and tell us; no charge", and one for clients who have not confirmed by [TIME] the day before, saying I may release the slot per my policy. Each under 155 characters and starting with [BUSINESS NAME], merge fields [PET NAME], [DAY], [TIME]. No offers, add-ons or rebooking lines. Friendly in the first two, plain in the third.
```

### COM-07 No-show or late-cancel message with fee

**Feed in:** what happened, your fee, whether it is a first offence. You decide each charge, not the AI. Waive the first miss. After that, charge only if the client agreed to the fee in writing, the pet was not ill and has not died, and the slot was not refilled: 50%, never the full price. Quebec bars fixed and percentage fees. **Good output:** states the fact and the fee without scolding; offers a rebook. Scripts in [enforcement-scripts.md](../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md).

```
[OWNER FIRST NAME] missed [PET NAME]'s appointment today without notice. My policy: [FEE AND RULE]. This is their [FIRST / SECOND] time. Write a message that checks they are okay, states that the appointment was missed and what the policy means now (fee charged, deposit kept, or waived this once with a clear note about next time), and offers to rebook with [DEPOSIT REQUIREMENT] once all is well. Put this line before any fee or date: "If [PET NAME] is ill or hurt, please call your vet; there is no charge." If I say the pet is ill, write only that line and that I will check in, with no dates; if the pet has died, write only condolences. No sarcasm, no guilt. Name [BUSINESS NAME]. Under 90 words. Give me three separate messages: (1) for the day of the miss, only the check that they are okay and the vet line, with no fee and no date; (2) the "waive once" version for a first miss; (3) for a later day and a later miss, the "charge" version, with the date they agreed to the policy, the amount, and a reply-by date before any charge.
```

### COM-08 Explain a new deposit or card-on-file policy

**Feed in:** the policy and a start date 30 to 60 days away. Notice alone is not enough: take the deposit or fee only from clients who agreed in writing. **Good output:** leads with the benefit to reliable clients, states the rule in one sentence, tells them what to do.

```
From [DATE] I am requiring [DEPOSIT / CARD ON FILE: DETAILS]. Write the announcement to existing clients: an email of about 120 words and a text under 350 characters that starts with [BUSINESS NAME]. Explain why in terms a good client agrees with (held slots that go empty mean longer waits for everyone), state the rule exactly, say there is no fee if the pet is ill or has died, say what they need to do and by when, ask them to agree in writing ([REPLY YES / SIGN AT LINK]), and thank regulars. Do not apologise for the policy.
```

## At drop-off and pickup

### COM-09 Matting and shave-down conversation

**Feed in:** coat condition, what the owner wanted, your matting fee. **Good output:** a spoken script and a text, each explaining why shaving is the humane option without blame, plus a prevention plan.

```
A [BREED] arrived matted to the skin on [AREAS]. The owner wanted [REQUESTED LOOK]. Write (1) what I say at drop-off in about 60 spoken words and (2) a text version if they have already left. Explain that brushing out tight mats is painful and can damage skin, so the kind option is a short clip of [LENGTH], what to expect as the coat grows back ([MY WORDS: for a double coat, say regrowth can be slow or patchy and I cannot promise the old texture]), what I may find underneath (redness, bruising or sores that the mats were hiding), and my fee of $[X]. If I say a mat circles a leg, tail, ear or neck, or there are open sores, swelling, a bad smell or maggots, write neither script: say I will not clip and the pet needs a vet first. Otherwise ask them to reply YES in writing, and say I will not clip until they do. Then add a three-line plan for keeping the next coat longer: rebooking interval, a brushing habit, and the tool to buy.
```

### COM-10 Groom report card

**Feed in:** your notes from the table, even shorthand. **Good output:** 60-90 warm words: what was done, one observation, one home-care tip, next due date. Anything urgent (see the top of this file) is a phone call before pickup, never a line in the card. Records detail in [ai-client-communication-and-records](../ai-x-pet-grooming/ai-client-communication-and-records/_overview.md).

```
Turn my notes into a pickup report card for the owner, 60 to 90 words in my VOICE: how the pet did, what we did, one thing I noticed, one home-care tip, and when the next groom is due. If I noticed anything about skin, ears, eyes, teeth, lumps or movement, describe only what I saw and where, and suggest mentioning it to their vet. Do not name a condition. If my notes mention any cut, injury, bleeding, limp, collapse or eye problem, write no card: tell me "PHONE A VET, THEN THE OWNER, BEFORE PICKUP".

NOTES: [PET, SERVICE, BEHAVIOUR, FINDINGS, NEXT DUE IN X WEEKS]
```

### COM-11 Add-on recommendation at check-in

**Feed in:** the dog, the season, your add-on menu. **Good output:** one recommendation with a reason specific to this dog and a yes/no question. See [check-in-upsell-scripts.md](../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md).

```
[PET NAME] is a [BREED, AGE, COAT CONDITION] in for [SERVICE]. From my add-on menu, pick the one add-on that best fits this coat and season and write the sentence I say at check-in: what I noticed, what the add-on does, the price, and "would you like me to add it today?" Under 35 words. Give a text version for mobile clients. Give a coat or season reason only: no skin, health or medical claims. If no add-on honestly fits, say so. If I mention sores, swelling, a bad smell, or a mat round a leg, tail, ear or neck, write no add-on: tell me the pet needs a vet first.
```

### COM-12 Rebook nudge after a visit

**Feed in:** breed, interval, next suggested dates. **Good output:** a next-day text with two dates and a reason tied to the coat.

```
Write the text I send the day after a groom, between 10am and 7pm Monday to Saturday, to a client who left without rebooking and who agreed to marketing texts from us and has no open complaint or injury. Start with [BUSINESS NAME]. Mention [PET NAME], say when the coat will next need attention ([X] weeks, and why for this coat type), and offer [DATE 1] or [DATE 2] to reply with. Then write the reply I send before confirming: "Any change in health, or any bite, since last time?" Under 220 characters, no discount, ending "Reply STOP to opt out". Also give an email version for clients who have not agreed to texts, ending with [POSTAL ADDRESS] and [UNSUBSCRIBE LINK].
```

### COM-13 Late pickup

**Feed in:** how late, your fee. **Good output:** a polite check-in at 15 minutes and a firmer note with the fee.

```
Write two texts for a client who is late collecting their dog. First, at 15 minutes past: friendly, confirms the dog is ready and asks for an arrival time. Second, at [X] minutes: states my closing time and, only if I say they agreed to it in writing [YES / NO], my late-pickup fee of $[X], and what happens at closing. Neutral tone, under 200 characters each.
```

## Hard conversations

### COM-14 Reply to a complaint about the groom

Not for a hurt or unwell pet: phone at once, send them to a vet, call your insurer the same day, then use COM-15.

**Feed in:** the complaint, what you did and why, what you can offer. **Good output:** acknowledges first, separates fair from unfair, offers one concrete fix with a deadline.

```
A client is unhappy: "[THEIR MESSAGE]". What happened from my side: [ACCOUNT]. What I am willing to offer: [FREE TIDY-UP WITHIN 7 DAYS / PARTIAL REFUND / NOTHING BEYOND AN EXPLANATION].

If their message suggests the pet is hurt or unwell, stop: tell me to phone them now and send them to a vet. Otherwise, first tell me honestly which parts of the complaint are fair. Then write a reply under 110 words that first asks if the pet is sore or unwell now, and if so to call their vet straight away, then acknowledges how they feel, takes responsibility for what is ours without accepting blame for what is not, explains the reason in one sentence, and makes my offer with a clear deadline. No defensiveness and no "as per our policy".
```

### COM-15 Incident or injury notification

**Feed in:** exactly what happened, what you did, what the vet said if seen. **Good output:** factual, prompt, takes care of the pet first. Order: care for the pet and get it to a vet if needed, phone the owner, call your insurer the same day, then send this. Do not admit fault or promise to pay before the insurer agrees ([insurance-liability](../../02-pet-grooming/insurance-liability/)).

```
During today's groom this happened: [WHAT, WHERE ON THE BODY, WHEN, WHAT WE DID IMMEDIATELY, VET VISIT OR NOT]. I have already phoned the owner. Write the written follow-up: what happened in plain factual order, what we did, how the pet is now, the home-care instructions the vet gave ([VET'S WORDS, OR "none yet": then suggest they call their vet and add no advice of your own]), [WHAT MY INSURER HAS AGREED I CAN OFFER, OR "nothing yet": then say I will call them by (DAY) about next steps, and promise no payment], and my direct number. Sincere and brief. State facts only; do not speculate about cause, and do not minimise.
```

### COM-16 Price increase note to one client

**Feed in:** old and new price, a start date 30 to 60 days away, reason. The visit date decides the price, except for written quotes from the last 30 days, prepaid packages and written price locks. **Good output:** short and unapologetic. For the full announcement use [announcement-templates.md](../../03-pet-marketing/price-increases-and-communication/announcement-templates.md).

```
From [DATE], [PET NAME]'s [SERVICE] goes from $[OLD] to $[NEW]. Write a personal note to this [X]-year client: thank them specifically, state the new price and date in one sentence, give the reason in one sentence ([REASON, ONLY IF TRUE]), and confirm their next appointment, [DATE], and which price applies to it. Under 80 words, no apology, no invitation to negotiate.
```

### COM-17 End a client relationship

**Feed in:** the pattern (repeated no-shows, abuse of staff, a dog you cannot groom safely). **Good output:** final, civil, no list of grievances.

```
I have decided to stop grooming for this client because of [REASON AND HISTORY]. Write a message that says clearly we can no longer offer appointments, gives the reason in one neutral sentence, wishes the pet well, and [OFFERS TO SEND GROOMING NOTES TO THEIR NEXT GROOMER / REFUNDS DEPOSIT]. Under 70 words. It must not invite debate. If the reason is a bite, do not call the dog "aggressive" or "dangerous", and suggest a vet clinic that grooms.
```

### COM-18 Condolence note

**Feed in:** the pet's name, how long you groomed them, one true memory. **Good output:** 40-60 words that sound handwritten. Also remove the pet from reminders the same day.

```
[PET NAME], a [BREED] I groomed for [X] years, has died. (If that was during or soon after a visit to us, write nothing: tell me to call my insurer, then phone the owner.) One thing I remember: [MEMORY]. Write a 40 to 60 word note to [OWNER FIRST NAME] that I will handwrite on a card. Simple and personal, built around the memory. No mention of future business, no poem, no "rainbow bridge" unless I ask.
```

Paste your own wording in as source material: the [difficult conversation scripts](../../02-pet-grooming/customer-service-experience/difficult-conversations-scripts.md) and the [matted pet release](../../02-pet-grooming/client-policies-forms/matted-pet-release.md) are good starting points.

## How a groomer makes money with this

- **Speed wins inquiries.** A saved COM-01 reply lets a solo groomer answer in 60 seconds between dogs instead of at 7 pm. If that converts 2 extra inquiries a month at a $90 ticket, and 60% of those 24 clients settle into 8 visits a year, they are worth about 24 x 5.2 visits x $84 kept = $10,500 over their first year, only if you have the open slots (unsourced estimate). Background in [speed-to-lead](../../05-lead-conversion/general/speed-to-lead/).
- **COM-12 and COM-10 raise rebooking.** Moving pre-book rate from 50% to 65% on 300 grooms a month keeps roughly 45 more appointments on the calendar each cycle, though many of those clients would have come back anyway (unsourced estimate); see [rebooking-and-retention](../../03-pet-marketing/rebooking-and-retention/_overview.md).
- **COM-07 and COM-08 stop the leak.** Two no-shows a week at $78 is about $8,100 a year in sales, or $3,200 kept in a commission salon. A deposit policy you are comfortable enforcing because the words are already written recovers a large share of that.
- **COM-11 lifts ticket.** One $15 add-on accepted on 1 in 5 dogs at 15 dogs a day is $45 a day, about $11,000 a year over 250 days, of which a commission salon keeps about half and a solo groomer nearly all (unsourced estimate).
- Save the edited outputs as canned replies. The prompt is used once; the template is used hundreds of times.
