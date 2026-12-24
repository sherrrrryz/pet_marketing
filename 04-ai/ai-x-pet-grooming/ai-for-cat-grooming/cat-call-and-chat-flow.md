---
title: The Cat Call and Chat Flow - Start to Finish, With Stop Rules
domain: ai
type: ai-for-cat-grooming
angle: cat-call-and-chat-flow
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, cat-intake-and-risk-screening.md, cat-booking-and-pricing.md, quiet-cat-block.md, ../../../02-pet-grooming/cat-grooming/scripts-and-forms.md, ../../../05-lead-conversion/pet-industry-specifics/cat-grooming-lead-conversion/scripts.md, ../ai-receptionist-and-phone/call-flow-and-script-design.md, ../../risks-and-compliance/call-recording-consent.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# The cat call and chat flow

[Cat intake](cat-intake-and-risk-screening.md) lists the questions and what a bot may never say. This file puts them in order: what happens first, when the bot must stop asking, what lands on your phone and what you do in the next ten minutes.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The order

Stop rules come **before** the sales questions. A caller with a sick cat should not have to give a coat length first.

| Step | Bot says or does | Then |
|---|---|---|
| 0. Open | "Hi, this is [SALON]'s AI assistant. This call is recorded. If your pet is hurt or unwell, please hang up and call your vet now. Are you calling about a cat or a dog?" Leave out the recording line only if nothing is recorded or transcribed | Dog: normal flow |
| 1. Urgent check | "Is anything wrong with your cat right now, or is this to arrange grooming?" | Hurt or unwell: **Stop A** |
| 2. Been with us today? | Only if they mention a recent visit | Any concern: **Stop B** |
| 3. Fit | "We groom cats on [DAYS]. One cat at a time, by [NAME]." | Not taking cats: named referral, end |
| 4. Price | Starting price from your list, plus the hands-on-check line | They ask for less or for a mat price: "I'll pass that to [NAME]" |
| 5. Questions | The eight intake questions, one at a time | Health, bites or medicine come up: record the words, then **Stop C** and skip to the callback details. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: "Please have your vet see this first", no slot, alert a person |
| 6. Request | "I can note a request for [SLOT 1] or [SLOT 2]. [NAME] confirms it personally by [TIME]." | Never "you're booked" |
| 7. Close | Repeat name, number, slot asked for, reply time | Alert to the reviewer |

## The three stops

These are fixed sentences you approve. The bot does not decide how serious anything is. It reacts to words.

| Stop | Triggered by | Exact words | Who acts, how fast |
|---|---|---|---|
| **A. Unwell now** | The owner says the cat is hurt or unwell now (mats alone do not count), or any of: trouble breathing, wheezing, panting, collapse, fit or seizure, bleeding, not moving, poisoned, pale or blue gums, swollen belly, straining or unable to pee, overheated, hurt or squinting eye, sudden limp | "Please call your vet or the nearest emergency vet right now. Please don't wait for us." | Bot ends the questions and alerts a person at once. They ring the owner back |
| **B. After our groom** | Any worry about a cat we groomed | "I'm getting [MANAGER] for you now. If your cat seems unwell, please call your vet straight away." | Rings the manager's mobile, day or night. Text and call log kept |
| **C. A person's question** | Bites, medicine, sedation, a diagnosis, "is it safe?", "is she too old?" | "That's one for [NAME], who'll call you by [TIME]. For anything medical, please ask your vet." | Bot may still take name, number and best time, nothing more. Same working day |

If the bot is not sure which stop applies, it uses C. If words from A appear anywhere, A wins.

**Stop asking, too.** Two unanswered questions in a row, a request for a person, or an upset caller: take the number and hand over. An owner should never have to argue with a machine about a frightened cat.

## Paste this above the intake questions

```
ORDER OF WORK FOR CATS
0. Open by saying you are an AI assistant and, on a call, that it is
   recorded [delete if it is not].
1. Ask if anything is wrong with the cat right now. Do this first.
   If the cat seems hurt or unwell (not just matted), say STOP A, alert
   [STAFF PHONE] and end.
2. If the caller mentions trouble breathing, wheezing, panting, collapse, a fit
   or seizure, bleeding, not moving, poison, pale or blue gums, a swollen
   belly, straining or unable to pee, overheating, a hurt or squinting eye or
   a sudden limp at ANY point, say STOP A, alert [STAFF PHONE] and end.
   In chat, ask only for a phone number so a person can ring back.
3. If they are worried about a cat we have groomed, say STOP B and transfer.
4. If they mention a bite, medicine, sedation or a diagnosis, or ask if
   grooming is safe (or answer yes to those questions), write their words, say STOP C, take a phone
   number and best time, and end.
   If they mention a mat round a leg, tail, ear or neck, or sores, swelling, a
   bad smell or maggots, say "Please have your vet see this first." Offer no
   slot, alert [STAFF PHONE] and end.
   If a cat has died, say you are sorry, offer nothing, alert [STAFF PHONE].
5. Otherwise give days and the starting price, ask the intake questions,
   and note a REQUEST for one of two slots. Never say "booked".
Do not explain, soften or combine the STOP sentences. Do not add advice.
Hand over if the caller asks for a person or skips two questions in a row.
STOP A: [paste]  STOP B: [paste]  STOP C: [paste]
```

## Three calls, played out

Made-up examples. Use them to train the bot and your staff.

**1. The easy one.** Owner: "Do you do cats? He's four, long hair, been groomed before, no problems." Bot gives days and "from $135", takes the details, notes a request for Tuesday 9:30. The reviewer reads it, phones, checks the blanks and confirms. *Even here the bot did not book.*

**2. The hidden one.** Owner: "Just a lion cut. She's fourteen and a bit wheezy, but she's always like that." "Wheezy" is a breathing word, so the bot uses Stop A and alerts you. It may be nothing. That is for a vet to say. You ring back, ask her to speak to her vet first, and hold no slot.

**3. The price shopper.** Owner: "Another place does a shave for $60." Bot: "A lion cut with bath starts at $165 here. That includes one-on-one time with [NAME] and no dogs in the room. Shall I take a few details, or would you like [NAME] to call?" No discount and no comment on the other shop. Only say what is true of you.

## What the reviewer gets

One message per request, in this shape:

```
CAT REQUEST - 09:14 Tue
Miso, 14 | wants: lion cut | NO SLOT HELD
OWNER'S WORDS: "a bit wheezy but she's always like that"
STOP USED: A
NOT ANSWERED: everything after the stop
CALL: 555-0100 (caller ID), now
```

No score and no "looks fine". The owner's words sit on their own line so that nobody has to hunt for them.

## The reviewer's ten minutes

1. Read the owner's words, not a summary.
2. Phone if anything is blank, vague or came through a stop. Use the [phone scripts](../../../02-pet-grooming/cat-grooming/scripts-and-forms.md).
3. Decide with your own [screen](../../../02-pet-grooming/cat-grooming/handling-and-safety.md): accept, vet first, shorter visit, or decline.
4. Set the minutes and the slot. Ask for the deposit where your rules and local law allow.
5. Write one line: who, when, decision, reason.

If nobody can do this the same working day, turn the bot's slot offers off. Let it take a name and number only.

## Phone differs from chat

- **Shorter.** On the phone ask only name, age, coat, groomed before, any health or bite history, and callback time. Text a link for the rest if they agree.
- **Say it is automated and recorded.** Rules differ by state and in Canada: [recording](../../risks-and-compliance/call-recording-consent.md).
- **Noise and names.** Read the phone number back digit by digit.
- **Transfers must land.** Stop B rings a mobile that someone carries. Test it at 8 pm.

General call design is in [call flow and script design](../ai-receptionist-and-phone/call-flow-and-script-design.md).

## Pause the bot if

While it is off, your voicemail and auto-reply must still say "if your cat is hurt or ill, call a vet now".

- it confirms a cat, comforts a caller about health, or names a medicine, even once;
- a Stop A or B alert did not reach a person;
- more than one request in five waited past the promised reply time in a week (my threshold).

Fix it, rerun the [ten test messages](cat-intake-and-risk-screening.md#test-before-you-switch-it-on), then switch it back on.

## How a groomer makes money with this

- Answer the two questions owners start with, "do you take cats?" and "how much?", at any hour. They cost no judgment.
- Protect the slot. A person reading each request is cheaper than a wasted 90 minutes.
- Act on Stops A and B at once, and ring back every Stop C the same day. Some owners will need a vet, some will need a shorter visit, and nearly all will remember who called.
- Count requests, confirmed visits and reasons lost each month. Fix the commonest reason first.
