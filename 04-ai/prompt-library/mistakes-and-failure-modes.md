---
title: Prompt mistakes and failure modes - what goes wrong and the fix for each
domain: ai
type: prompt-library
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, fundamentals.md, setup-prompts.md, ../risks-and-compliance/hallucination-and-brand-risk.md, ../risks-and-compliance/privacy-and-client-data.md, ../risks-and-compliance/ftc-reviews-and-endorsements.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../risks-and-compliance/compliance-checklist.md, ../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/_overview.md, ../../03-pet-marketing/reviews-and-reputation/mistakes.md, ../../02-pet-grooming/add-ons-upsells/mistakes.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompt mistakes and failure modes

Seventeen ways prompting goes wrong for a grooming business, grouped by what it costs you. Each has the symptom, the cause, and a line you can paste to fix it. Dollar figures are illustrations for the example businesses in this folder (unsourced estimates).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## A. Mistakes that cost money or clients directly

| # | Mistake | What it looks like | Fix |
|---|---|---|---|
| 1 | Sending an invented price or policy | The draft says "full grooms from $55" and your menu starts at $70. A client screenshots it | Save your menu (SET-03). Add: "Use only prices in my menu. If the menu does not cover it, say the groomer will confirm." Read every number before sending |
| 2 | AI giving a health opinion | A report card says "looks like a yeast infection" | GUARDRAILS (SET-07): describe what was seen and where, suggest the vet, name no condition. A wrong diagnosis in writing is a liability and a trust problem |
| 3 | Discounting by default | Every promo draft includes "20% off" because that is what marketing copy on the internet looks like | State "no discount unless I list one". Run FIN-09 before any offer. In a commission salon at a $78 ticket, 20% off cuts what the shop keeps from about $33 to $26, so you need about 28% more bookings to stand still |
| 4 | Marketing texts without consent or opt-out | A win-back blast to the whole client list from your personal phone | Send only to clients who opted in to marketing, include the opt-out line, use a registered business texting tool. Two-line summary and state rules in [tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md) |
| 5 | Asking AI to write reviews, or to reply with private details | "Write five 5-star reviews in different styles"; a reply that mentions the dog's bite history | Never generate reviews. Review replies reveal nothing the reviewer did not post (MKT-07). See [ftc-reviews-and-endorsements.md](../risks-and-compliance/ftc-reviews-and-endorsements.md) |
| 6 | Trusting the arithmetic | A price-increase model with a total that is off by $400 | Ask for the working, use the tool's analysis feature, spot-check one line. For decisions over about $1,000, redo the key number yourself |
| 7 | Faking or retouching the dog | An AI-smoothed coat in a before/after | The dog is always real and unedited ([image-and-video-prompts.md](image-and-video-prompts.md)) |

Mistake 3 worked through, commission salon (45% commission, 12% payroll cost on it, 3% card fee, $3 of supplies, so you keep 46.6% of the price less $3): before = $78 x 0.466 - $3 = $33.35. After 20% off = $62.40 x 0.466 - $3 = $26.08. Bookings needed for the same total = 33.35 / 26.08 = 1.28 times as many. If you pay commission on the full price, you keep about $18.20 and need 1.83 times as many.

## B. Mistakes that waste the time AI was meant to save

| # | Mistake | What it looks like | Fix |
|---|---|---|---|
| 8 | No saved profile | Retyping "I am a mobile groomer in Tampa..." every chat, or not bothering, and getting generic output | One 15-minute run of SET-01, saved as standing instructions |
| 9 | One-line prompts | "Write an Instagram post" | Use the five parts in [fundamentals.md](fundamentals.md): situation, task, material, shape, what to do when unsure |
| 10 | Regenerating instead of templating | Asking for a reminder text every morning | Edit once, save as a canned reply in your software. Prompt once, use 200 times |
| 11 | Starting over instead of following up | Three new chats to get one caption | Reply with a correction ("shorter, less salesy, keep the price, my business name, the terms, the opt-out line and any health or vet line") in the same chat |
| 12 | Prompting for things a tool already does | Asking a chat tool to "remind clients" or "route my day" | Reminders belong in grooming software; routing in a maps or route tool. See [grooming-software-ai-features](../ai-x-pet-grooming/grooming-software-ai-features/_overview.md) and [mobile-route-optimization](../ai-x-pet-grooming/mobile-route-optimization/_overview.md) |
| 13 | Collecting prompts, using none | A folder of 500 saved "ultimate ChatGPT prompts" | Pick the five in your starter pack in [by-business-type.md](by-business-type.md) and run them for a month |
| 14 | Paying for three chat tools | $60 a month across subscriptions, each with half a profile | One tool for 90 days. That is $480 a year back |

## C. Mistakes that damage trust slowly

| # | Mistake | What it looks like | Fix |
|---|---|---|---|
| 15 | Everything sounds like AI | Captions full of "pawsitively", "furry friend", "we understand that", three-item lists and em dashes; every review reply the same shape | Build VOICE from your real messages (SET-02). Paste your last three replies and say "do not repeat this structure". Read it aloud; if you would not say it at the counter, cut it |
| 16 | Pasting client data carelessly | A full client export with phones and addresses uploaded to a free chat tool | Strip identifiers first (SET-14). Check the tool's training setting. See [privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md) |
| 17 | No human at the emotional moments | An AI-written condolence or injury message sent unedited | For injuries, care for the pet first, then phone. Handwrite condolences. Use COM-15 and COM-18 only as a starting draft, and add the one detail only you know |

## The "sounds like AI" checklist

Before posting or sending, scan for these and rewrite any you find:

- [ ] Pet puns you would not say aloud ("pawsome", "fur-ever", "tail-wagging")
- [ ] "Furry friend", "fur baby" (unless your clients truly use it), "pamper", "we pride ourselves"
- [ ] Openers such as "We understand that..." or "At [Salon], we believe..."
- [ ] Three adjectives in a row; every list having exactly three items
- [ ] More than one exclamation mark or more than two emojis
- [ ] A closing line that restates the message ("We can't wait to see you and your pup soon!")
- [ ] No specific detail: no pet name, no breed, no street or neighbourhood, no number

A fix prompt:

```
Rewrite this so it reads as if I typed it on my phone between dogs. Keep every fact, price and term, any health or bite question, any call-your-vet line, my business name, and any opt-out line, postal address or unsubscribe link. Remove puns, stock phrases and anything that restates what was already said. Use my VOICE card. Shorter is fine.

[PASTE DRAFT]
```

## Pre-send check (30 seconds)

For anything a client or the public will read:

1. **Numbers:** is every price, date, time and fee correct against the menu and the calendar?
2. **Names:** right pet, right owner, right sex of the pet, pet still alive and still a client?
3. **Policy:** does it match what you actually enforce?
4. **Health:** any diagnosis or promise about results? Remove.
5. **Consent:** is this person opted in for this kind of message, and is the opt-out line there?
6. **Voice:** would you say it at the counter?

Or paste the draft into SET-11 and let the checker do items 1, 3, 4 and 6; items 2 and 5 only you can verify.

## When to stop prompting

Prompting has a ceiling for a small shop. Signs you have reached it:

- You run the same prompt on a schedule (weekly review, review reply drafts): move it into an automation that still waits for your approval before anything goes public ([no-code-workflows](../no-code-workflows/setup-and-tools.md)).
- The task needs live calendar or client data every time: use your grooming software's built-in feature or an integrated product ([data-and-integrations](../data-and-integrations/_overview.md)).
- You are missing calls while writing captions: the missed call is worth more. A missed new-client call at a $78 ticket and eight visits a year is a $624 annual client (about $250 kept in a commission salon); fix that first ([missed-call-text-back.md](../no-code-workflows/missed-call-text-back.md)).
- You have spent more than 10 minutes on one output: write it yourself.

## How a groomer makes money with this

- **Avoiding mistake 3 is the largest single item.** A salon running a 20%-off promotion on 60 bookings a month gives up 60 x $7.27 = about $436 a month if those clients would have booked anyway, and the groomers lose about $420 in commission on top.
- **Mistakes 8, 10 and 14 are free to fix this week:** save the profile, template your five most-sent messages, cancel the extra subscriptions. That returns roughly 2 hours a week and $40 a month (unsourced estimate).
- **Mistakes 1, 2, 4 and 5 are the ones with legal or reputational tails.** Print the pre-send check and tape it by the front-desk screen; give staff the same rule: AI drafts, a person sends.
- **Fixing mistake 15 protects the asset** that brings most grooming clients in: reviews and word of mouth from people who feel known. Specific beats polished.
- Use the full [compliance-checklist.md](../risks-and-compliance/compliance-checklist.md) once before turning any prompt output into an automated send.
