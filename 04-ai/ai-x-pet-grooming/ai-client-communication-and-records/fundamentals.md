---
title: Fundamentals — what AI can and cannot do for client messages and groom records
domain: ai
type: ai-client-communication-and-records
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, voice-notes-to-records.md, report-cards-and-post-groom-messages.md, mistakes-and-failure-modes.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../foundations/_overview.md, ../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md, ../../../03-pet-marketing/rebooking-and-retention/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The five jobs

| Job | Input | Output | Where AI helps | Where it does not |
|---|---|---|---|---|
| Groom note | What the groomer saw and did | A structured record on the pet's file | Turning 30 seconds of speech into tidy fields | It cannot see the dog. It only knows what you said |
| Report card / pickup message | The groom note plus a photo | A warm, specific message to the owner | Rewriting shorthand into plain language, in your voice | It will add praise or facts you never said unless told not to |
| Difficult message | The facts of a problem | A calm, clear, non-defensive message | First draft, tone check, shortening | Deciding what to offer or admit. That is your call, sometimes your insurer's |
| Translation | An English message | The same message in the client's language | Routine messages in major languages | Consent forms, incident details, less common languages |
| FAQ answers | Your policies | The same answer every time, from anyone | Drafting the FAQ from your scattered notes; answering from it | Inventing policy you have not written down |

All five are language tasks with a person checking the result. That is the kind of work current AI assistants do well. None of them requires an "AI grooming product".

## The one rule: AI drafts, a person sends

Every message in this folder is reviewed by a human before the client sees it, with one exception: fixed templates with merge fields (pet name, time), which contain no AI-generated text at send time.

The reasons are practical:

- **Invented detail.** A model asked to "write a nice report card for Bella" with no facts will produce a nail trim, an ear clean and a wagging tail whether or not they happened. A report card that says nails were done when they were not becomes a refund request.
- **Health language.** A model will write "Bella has a yeast infection in her left ear" from a note that said "left ear smelly". A groomer can report what was seen and suggest a vet. A groomer cannot diagnose. See [pet-health-and-skin-detection](../pet-health-and-skin-detection/_overview.md).
- **Admissions.** In an incident message, wording matters to your insurer. See [difficult-conversation-scripts.md](difficult-conversation-scripts.md).

The review takes 10-20 seconds per message once the prompt is good. If it takes longer, fix the prompt.

## What goes in, what stays out

| Safe to paste into a general AI assistant | Keep out |
|---|---|
| Pet name, breed, coat, behavior, what was done | Card numbers, bank details, phone numbers |
| Owner's first name | Home address, gate codes, alarm codes (mobile groomers: this matters) |
| Your policies and prices | Anything about the owner's health, disability or finances that came up in conversation |
| The text of a complaint, with surname removed | A full export of your client list |

Consumer AI plans generally use chats for model training unless you switch it off; business and team tiers generally do not, per 2026 guides from [TechRepublic](https://www.techrepublic.com/article/news-ai-training-opt-out-settings/) and [Malwarebytes](https://www.malwarebytes.com/blog/news/2026/09/how-to-opt-out-of-ai-chatbot-training). Turn the training setting off on day one. The setting names and state privacy rules are in [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## The record is the asset

Most of the value sits in the groom note, not the message. One good note is reused four times:

1. Today's report card is written from it.
2. Next visit's groomer reads it and saves the consult ("7F body, 3/4 inch legs, hates the dryer, use the happy hoodie").
3. The rebooking interval comes from it ("coat tangles at 6 weeks, recommend 5").
4. A dispute or insurance claim is answered from it.

A note that says "FG, good boy" serves none of the four. The minimum useful note has seven fields; the format is in [voice-notes-to-records.md](voice-notes-to-records.md).

Where records are legally required: Colorado's PACFA rules require a licensed grooming facility to keep an incident file covering animals that are injured or ill enough to need a vet, die or escape, with the date, pet, owner contact, description, action taken and when and how the owner was told ([8 CCR 1202-15 part 19](https://www.law.cornell.edu/regulations/colorado/8-CCR-1202-15-pt-19)). Most states have no grooming-specific record rule; check yours in [state-by-state grooming laws](../../../02-pet-grooming/licensing-regulation/state-by-state-grooming-laws.md). Your insurer will want the same facts regardless.

## What "AI" means here in practice

| Layer | Example | Cost (Dec 2026) | Needed? |
|---|---|---|---|
| Phone's built-in dictation | iOS or Android keyboard microphone | Free | Yes, start here |
| General AI assistant with a saved project | ChatGPT, Claude or Gemini with your voice and note format saved | Free tier, or about $20/month ([prices](../../tools-landscape/general-assistants.md)) | Yes |
| Report card feature in grooming software | MoeGo Grooming Report, Gingr report cards | Included in the plan | Yes if you have it |
| AI text inside the grooming software | RunLoyal Scout AI report cards | Plan plus credits | Only if you already use that platform |
| Dedicated dictation app | Wispr Flow, Superwhisper | $8-$15/month | Optional |
| Custom automation | Voice memo to transcript to record via Zapier or Make | Varies | Multi-location only, later |

Details and sources in [tools-and-vendors.md](tools-and-vendors.md).

## Where AI is not worth it

- **Under about 3 dogs a day**, typing a two-line note and a personal text is fast enough. Use templates.
- **A groomer who already writes good notes and good texts** gains a few minutes, not a transformation.
- **Clients who do not read texts.** Some older clients want a spoken handover at pickup. The note still matters; the message does not.
- **Fully automatic sending.** Removing the human review saves 15 seconds a dog and lets an invented service or a diagnosis reach an owner unread. Not a good trade.

## A worked minute

Groomer finishes a doodle at 11:40. She holds her phone and says:

"Murphy, goldendoodle, number five all over, teddy head, left the tail full. Pelted behind both ears and armpits, had to go shorter there, seven. Redness right armpit, showed mom at drop-off? No, didn't see it till the bath. Good for everything except nails, pulled back feet. Nails dremeled. Recommend five weeks not eight."

Pasted into a saved project, the assistant returns a seven-field note and a draft owner message:

> Hi Dana, Murphy is about a quarter inch all over today, with his teddy face and a full tail. As you agreed by text, the coat behind his ears and under his front legs was matted tight, so those spots are shorter. While bathing him I saw some redness in his right armpit; please show your vet if it hasn't settled in a few days. He pulled his back feet away for nails, but they're done. I'd suggest 5 weeks this time. I have Thursday Jan 28 at 10:00, shall I hold it? We'll check in about health before the day. - Jo at Wag. Reply STOP to opt out

She had phoned Dana about the matting and the redness, and got a texted yes, before clipping those spots shorter. Now she checks the draft against what she did (a #5 leaves about a quarter inch, not "fluffy"), attaches the photo and sends. Dictating and checking: about 75 seconds, plus the call. Dana opted in to marketing texts; without that opt-in the last two sentences are said at pickup instead ([why](report-cards-and-post-groom-messages.md#when-the-card-may-offer-a-slot)).

## How a groomer makes money with this

- Treat the groom note as the product. Messages, rebooking intervals and dispute defense all come from it.
- Set up one saved AI project today with your tone, your note format and the rule "use only facts I give you". Prompts are in [voice-notes-to-records.md](voice-notes-to-records.md) and [report-cards-and-post-groom-messages.md](report-cards-and-post-groom-messages.md).
- Turn off model training in the assistant's privacy settings and keep addresses and payment data out.
- Keep the human review. A single invented "nails done" costs more than the seconds saved.
- If you do fewer than 3 dogs a day, skip the AI and use three saved text templates.
