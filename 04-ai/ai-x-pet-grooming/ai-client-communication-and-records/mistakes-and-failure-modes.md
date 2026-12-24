---
title: Mistakes and failure modes — AI groom notes, report cards and client messages
domain: ai
type: ai-client-communication-and-records
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, difficult-conversation-scripts.md, playbook.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../pet-health-and-skin-detection/_overview.md, ../../../02-pet-grooming/insurance-liability/mistakes-and-failure-modes.md, ../../../03-pet-marketing/rebooking-and-retention/mistakes.md, ../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

Twelve ways this goes wrong, ordered roughly by cost. Each has the symptom, why it happens and the fix. The likelihood and cost columns in the summary are judgment, not data (unsourced estimates).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Summary

| # | Failure | Likelihood | Cost when it happens |
|---|---|---|---|
| 1 | Report card states something that did not happen | High without rules | Refund, lost trust |
| 2 | Diagnosis language in a message | High without rules | Liability, vet complaint, angry owner |
| 3 | Bad news delivered by cheerful text | Medium | Lost client, bad review |
| 4 | AI-softened or AI-embellished incident note | Low | Insurance and legal exposure |
| 5 | Wrong dog, wrong owner | Medium in multi-dog homes | Embarrassment to refund |
| 6 | Misheard blade or guard in the record | Medium | Next groom cut wrong |
| 7 | Every card sounds the same | High over time | Cards ignored, no rebook lift |
| 8 | No specific next slot | High | The revenue reason for the card disappears |
| 9 | Client data pasted where it should not be | Medium | Privacy exposure |
| 10 | Translation error in a consent or incident message | Low-medium | Dispute you cannot win |
| 11 | Promotional content creeping into service texts | Medium | Consent and carrier problems |
| 12 | The habit dies in week two | High | Wasted setup |

## 1. The card claims something that did not happen

**Symptom:** "Nails trimmed and ears cleaned!" on a bath-only visit. Owner notices long nails and asks for money back.

**Why:** language models complete patterns. A grooming report card "usually" mentions nails, ears and a happy dog, so the model writes them. Thin notes make it worse.

**Fix:**
- The rule "use only facts in the note; if thin, write a shorter message" in the saved prompt.
- A SERVICES DONE / DECLINED line in every note.
- Read every card before sending. In batch mode, the groomer who did the dog skims it.
- Be most careful with any "mass fill" or one-click generate feature in grooming software.

## 2. Diagnosis language

**Symptom:** "Bella has an ear infection" or "looks like allergies" in a card.

**Why:** the model converts "smelly, red ear" to the most likely medical label. Groomers do it too.

**Fix:** observation plus location plus vet suggestion, nothing else. Put a banned list in the prompt: infection, allergy, hot spot, mange, tumor, cyst, arthritis, yeast, mites. Scope-of-practice detail in [pet-health-and-skin-detection](../pet-health-and-skin-detection/_overview.md).

## 3. Bad news by cheerful text

**Symptom:** owner learns their doodle was shaved from a message that opens "Murphy had a great spa day!".

**Why:** the card prompt is tuned for warmth; nobody told it today was different.

**Fix:** the FLAGS field in the note and the "CALL FIRST" rule in the card prompt. Any shave-down, cut, burn, bite, refusal to finish or extra charge over a set amount gets a phone call before any text. A shave-down needs the owner's yes before you clip. Scripts in [difficult-conversation-scripts.md](difficult-conversation-scripts.md).

## 4. An incident note that was "improved"

**Symptom:** the filed note reads more smoothly than what happened, or adds an explanation ("likely due to the dog moving suddenly") that nobody observed.

**Why:** asked to "clean up" a note, a model adds connective reasoning.

**Fix:** for incidents, instruct "arrange only; do not add, soften or interpret", keep the raw memo or transcript alongside, and have the person who was there sign off the final text the same day. Tell your insurer promptly; late notice is its own problem ([insurance mistakes](../../../02-pet-grooming/insurance-liability/mistakes-and-failure-modes.md)).

## 5. Wrong dog, wrong owner

**Symptom:** Max's card goes to Milo's owner. Or in a two-dog household, the matted-coat note lands on the wrong sibling's record. A reviewer of one grooming platform reported notes for one dog showing on another dog's file ([Capterra review listing](https://capterra.com/p/165732/MoeGo/), site refused our check); one review, not a verified defect.

**Why:** batch processing, similar names, copy-paste between windows.

**Fix:** say name and breed first in every dictation; number the notes in a batch and keep the photo with the number; check the recipient's name against the pet before pressing send; for multi-dog homes send one message with a paragraph per dog.

## 6. Misheard clip details

**Symptom:** record says "#7 all over"; the groomer said "#5". Next visit a different groomer follows the record.

**Why:** dryers and clippers running; numbers are short words.

**Fix:** dictate with machines off; have the prompt echo numbers and flag unusual ones with "CHECK:"; glance at the STYLE line every time. This is the single line never to skip reading. Noise guidance in [voice-notes-to-records.md](voice-notes-to-records.md).

## 7. Sameness

**Symptom:** after two months every card says the dog "was such a sweetheart". Owners with two visits notice. Replies drop.

**Why:** the notes carry no specifics, so the model has nothing to work with.

**Fix:** require one real observation per dog in the note (fell asleep, barked at the dryer, loved the blueberry facial, new haircut makes his eyes show). Add to the prompt: "open with the specific moment from BEHAVIOR; never use the words sweetheart, pampered, pawsome, furbaby". Rotate nothing artificially; real detail is the variety.

## 8. No slot

**Symptom:** cards go out, owners reply with a heart, rebook rate does not move.

**Why:** "See you in 6 weeks!" asks for nothing.

**Fix:** a date, a time and a question for every client: in the card if they opted in to marketing texts, at pickup if not. Keep a printed list of open slots at the desk. Hold the offered slot for 24 hours. For mobile, offer the route day. Rebooking systems: [rebooking and retention](../../../03-pet-marketing/rebooking-and-retention/_overview.md).

## 9. Data in the wrong place

**Symptom:** a full client export, or a list with addresses and gate codes, pasted into a consumer chat tool with training switched on. Or a staff member using a personal AI account you do not control.

**Why:** it is the fastest way to "ask a question about my clients".

**Fix:** training off; first names only; never addresses, access codes or payment details; one business account for the salon, not personal logins; remove staff access when they leave. Consumer plans generally train on chats by default ([Malwarebytes](https://www.malwarebytes.com/blog/news/2026/09/how-to-opt-out-of-ai-chatbot-training)). State privacy rules: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## 10. Translation error where it matters

**Symptom:** the Spanish matted-coat consent said something closer to "haircut" than "shave to the skin". Owner says they never agreed.

**Why:** grooming terms translate literally; in published tests about one Spanish sentence in 12 to 16 was off, and more in Chinese (evidence in [multilingual-communication.md](multilingual-communication.md)).

**Fix:** the traffic-light rule. Consent forms and incident conversations get a fluent human. Everything else important goes out bilingually with a back-translation check.

## 11. Marketing creep in service messages

**Symptom:** the report card grows a coupon, a referral push and a retail plug.

**Why:** it is the one message everybody opens, so everything gets added to it.

**Fix:** one rebook offer and at most one dog-specific recommendation, and only for clients who opted in to marketing texts. Everyone else gets the card with no offer in it ([rule](report-cards-and-post-groom-messages.md#when-the-card-may-offer-a-slot)). Coupons and retail go in separate messages.

## 12. The habit dies

**Symptom:** great first week, nothing by week three.

**Why:** friction at the table (wet hands, phone elsewhere), no one checking, no visible result.

**Fix:** remove physical friction (mount, pouch, voice memos); inspect 5 records a day for two weeks; post the rebook numbers. See the rollout table in [playbook.md](playbook.md).

## Smaller traps

- **Over-apologizing.** AI drafts apologize three times. One specific "I'm sorry" at most, and only where you mean it.
- **Length.** Anything over about 90 words in a text gets skimmed. Ask for a cut.
- **Tone mismatch with reality.** A glowing card for a dog who bit the groomer. The owner needs the truth to help the dog; write the truth kindly.
- **Photos.** A bad photo undoes a good card. Dry face, eyes visible, plain background. Never send a photo showing a wound, a muzzle or a restraint loop pulled tight without a call first.
- **Undisclosed AI replies.** If a client is chatting live with an AI agent, some states have disclosure rules; a human-reviewed draft sent by you is a different case. See [ai-disclosure-laws-by-state.md](../../risks-and-compliance/ai-disclosure-laws-by-state.md).
- **Trusting vendor numbers.** Rebooking and time-saved claims in this area come from vendors. Measure your own.

## A 60-second pre-send check

1. Right pet, right owner?
2. Every service mentioned was done?
3. No diagnosis words?
4. Anything unexpected is stated plainly, and was a call needed first?
5. A specific next slot, if this client opted in to marketing texts? If not, no offer at all?
6. Would I say this aloud at the counter?

Print it and tape it by the desk.

## How a groomer makes money with this

- Put the rules for failures 1, 2 and 3 into your saved prompt today. They prevent the expensive errors and cost nothing.
- Tape the six-point check by the desk and by each table.
- Treat incident notes as a separate, stricter process, with the raw memo kept.
- Measure rebook rate, not replies. A heart reply is not a booking.
- One avoided refund ($80), one avoided lost client (about $700 a year of revenue at $80 every 6 weeks, $300 of it kept by a commission salon) and one avoided insurance argument each year more than pay for the care this takes.
