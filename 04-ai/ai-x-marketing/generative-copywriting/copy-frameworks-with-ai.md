---
title: Copy frameworks with AI — PAS, AIDA, before-after-bridge and offer stacks for grooming
domain: ai
type: generative-copywriting
angle: copy-frameworks-with-ai
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, channel-by-channel-prompts.md, brand-voice-setup.md, editing-ai-copy-to-sound-human.md, ../../prompt-library/_overview.md, ../../../01-marketing/offers-pricing-psychology/frameworks.md, ../../../03-pet-marketing/grooming-offers/new-client-offers.md, ../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md, ../../../05-lead-conversion/general/objection-handling/, ../../../01-marketing/copywriting-persuasion/copy-formulas.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Copy frameworks with AI

A framework is a fixed order for the ideas in a piece of copy. Naming one in your prompt is the single cheapest way to get a structured draft instead of a paragraph of adjectives, because the model knows these patterns well. The frameworks themselves are decades-old direct-response practice (model knowledge; the one legal point below is sourced); what is specific here is which one fits which grooming job and the prompt that produces it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Which framework for which job

| Job | Framework | Why it fits |
|---|---|---|
| Overdue-client text, matting education, de-shed offer | PAS (problem, agitate, solve) | The owner already feels the problem; you only need to name it |
| Flyer, landing page, new-client ad | AIDA (attention, interest, desire, action) | Cold reader, needs a reason to keep reading |
| Before/after photo caption, puppy program, senior-dog service | BAB (before, after, bridge) | Grooming is a visible transformation |
| Service menu, add-on line, website service section | Feature to benefit ("so that") | Turns a task list into reasons to pay |
| Price increase, policy change, deposit introduction | Plain notice (what, when, why, what to do), 30 to 60 days ahead. A new kind of fee or deposit also needs the client's written agreement | No persuasion; clarity keeps clients |
| New-client offer, membership pitch | Offer stack (what you get, value, price, limit, risk reversal) | Makes the deal easy to judge |
| Any headline | The 4 U's check (useful, urgent, unique, ultra-specific) | A scoring rubric, good for asking the model to grade its own options |

## PAS: problem, agitate, solve

Keep the agitate step honest and short. With pet owners, guilt backfires; describe the dog's discomfort factually and move on.

```text
Using PAS, write a 90-word email section about [PROBLEM, e.g. doodle matting
between grooms]. Problem: one sentence the owner would say themselves.
Agitate: two factual sentences about what happens if it is left (no guilt,
no scare words). Solve: our [SERVICE] at [PRICE], every [N] weeks.
End with the booking link line. Voice card applies.
```

Example output (edited):

> Biscuit looks fine on top, and then the brush hits a knot behind his ear. Mats tighten every time they get wet, and by week 10 the only kind option is a short clip. A 6-week schedule with a mid-cycle bath and brush-out ($45) keeps the coat long. Book the mid-cycle visit here.

## AIDA: attention, interest, desire, action

```text
Using AIDA, write a half-page flyer for new residents of [NEIGHBORHOOD].
Attention: headline of 6 words or fewer naming the place.
Interest: one line on what is different about us (from the facts sheet).
Desire: the new-client offer and one real review quote, with the client's permission.
Action: QR code line plus the end date. Max 45 words.
```

Example: "New on Maple Street? Meet your groomer. Same groomer every visit, 4.9 stars from 212 neighbors. First groom $15 off through March 31. Scan to pick a time." ("Same groomer" must always be true, and the rating and count must be yours and current; never let the model fill them in.)

## BAB: before, after, bridge

```text
Using before-after-bridge, write a 50-word caption for this before/after
photo of [DOG], a [BREED], shared with the owner's permission.
Before: what the coat was like, factually. After: what changed for the dog
and the owner. Bridge: the service and how often. No "glow up", no "transformation".
```

## Feature to benefit

The most useful framework for a service menu. Have the model do the conversion in a table so you can check each line.

```text
Here are my services and add-ons: [PASTE].
Make a table: feature (what we do) | benefit to the dog | benefit to the
owner | one menu line of 12 words or fewer.
Benefits must be things an owner would notice within a week.
No health or medical claims. If a benefit would be a medical claim, write
[SKIP - medical] instead.
```

| Feature | Dog benefit | Owner benefit | Menu line |
|---|---|---|---|
| De-shed treatment | Loose undercoat removed | Less hair at home | "Blow-out and rake. Less hair on the couch for weeks." |
| Nail grind | Smooth, shorter nails | No scratched floors or legs | "Ground smooth, not just clipped. Kinder on floors and laps." |
| Teeth brushing | Fresher mouth | Better breath at home | "Brushed with dog toothpaste. Fresher breath. Not a dental cleaning." |
| Same groomer every visit (only if always true) | Familiar hands | No re-explaining the haircut | "Your groomer knows your dog. You never start over." |

The teeth line states what it is not. That keeps you clear of veterinary-practice claims; see [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md). Spoken versions for check-in are in [check-in-upsell-scripts.md](../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md).

## Plain notice: for price and policy changes

Persuasion frameworks make price increases worse. Use four parts: what is changing, when, one true reason, what the client should do. Give 30 to 60 days' notice; a new kind of fee or deposit also needs the client's written agreement.

```text
Write a price-change notice in the plain-notice format: what, when, why
(one sentence), what to do. New price: [X] from [DATE]. Old price: [Y].
Reason: [THE TRUE REASON]. Use only this reason.
Under 90 words. No apology, no "unfortunately", no "we value you".
Then a 150-character text version that names [BUSINESS] and says the new price
applies to visits on or after [DATE].
```

## Offer stack

```text
Write a new-client offer block as an offer stack:
1. What they get (3 bullets, concrete)
2. What it normally costs (true prices from the facts sheet only)
3. Price today
4. Limit (end date or number of spots, only if real)
5. Risk reversal (our actual policy: [e.g. free touch-up within 5 days])
6. One-line call to action
```

Two honesty rules the model will not enforce for you. A "was" price has to be a price you really charged: the FTC's deceptive pricing guides say a former-price comparison is legitimate only when the former price was genuine ([16 CFR Part 233](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-233)). And "only 5 spots left" has to be true. Offer design itself is covered in [new-client-offers.md](../../../03-pet-marketing/grooming-offers/new-client-offers.md) and [offers-pricing-psychology frameworks](../../../01-marketing/offers-pricing-psychology/frameworks.md).

## Headline scoring with the 4 U's

```text
Write 10 headlines for [PAGE/AD]. Then score each 1-5 on useful, urgent,
unique and ultra-specific, total them, and show the top 3.
For each of the top 3, say which fact from the facts sheet it relies on.
```

The self-scores are rough, but the exercise forces specific options to the top. "Dog grooming in Clintonville. Same groomer every visit." (only if it is true) beats "Where every pet is family" on every count.

## Objection-first copy

One more pattern that works for grooming FAQ sections and ad descriptions: state the objection, answer it in one line, give proof.

```text
List the 6 most likely reasons a dog owner in [AREA] would hesitate to book
with a [mobile groomer / home-based groomer / salon]. For each, write the
objection in the owner's words, a one-sentence answer using only the facts
sheet, and the proof we can show. Mark any with no proof as [NEED PROOF].
```

The `[NEED PROOF]` rows are a to-do list: get the photo, the review or the policy that answers each one.

## Combining frameworks with the voice card

Framework sets the order; voice card sets the words. When they conflict (PAS pushes toward drama, your voice is calm), the voice card wins. Add "voice card overrides framework" to the prompt. Then run the edit pass in [editing-ai-copy-to-sound-human.md](editing-ai-copy-to-sound-human.md).

Where frameworks do not help: transactional texts ("Biscuit is ready"), replies to an upset client, and anything under about 20 words. Write those plainly.

Each formula is explained without AI in [copy formulas](../../../01-marketing/copywriting-persuasion/copy-formulas.md).

## How a groomer makes money with this

- Run the feature-to-benefit table on your add-ons and reprint the menu. If attach rate moves from 20% to 25% on 470 grooms a month at a $15 average add-on, that is about 23 more add-ons and roughly $350 a month in sales, about half kept (unsourced estimate; assumes a 3-groomer salon at about $75 a ticket).
- Use the plain-notice format for your next price increase. A clear notice sent 30 to 60 days ahead should lose fewer clients than a surprise at checkout (unsourced estimate); a $5 increase across 470 grooms is $2,350 a month in revenue, about half of it kept by a commission salon if few clients leave, so the notice is the highest-value 90 words you will write this year.
- Use PAS for the overdue-doodle text (only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line) and BAB for one before/after post a week. Both recycle work you already did at the table.
- Use the objection prompt once. Each `[NEED PROOF]` you fill is a reason a hesitant new client finally books.
