---
title: Review Response Prompts by Scenario
domain: ai
type: ai-review-management
angle: response-prompts-by-scenario
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, fundamentals.md, negative-review-handling.md, platform-ai-features.md, ftc-safe-practices.md, ../../prompt-library/client-communication-prompts.md, ../generative-copywriting/brand-voice-setup.md, ../../ai-x-pet-grooming/ai-client-communication-and-records/difficult-conversation-scripts.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../03-pet-marketing/reviews-and-reputation/responding-to-reviews.md, ../../../01-marketing/reviews-reputation/scripts-and-templates.md, ../../../02-pet-grooming/customer-service-experience/complaint-handling-and-redo-policy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Review Response Prompts by Scenario

Copy-paste prompts for ChatGPT, Claude, Gemini or any assistant. Each one assumes you have pasted the business profile block from [fundamentals.md](fundamentals.md) first, or saved it in a Project or a Gemini skill so it is always loaded.

Who you are writing for: the reply is read less by the reviewer than by the next fifty people deciding whether to book, and by the AI systems that summarize your profile. Write for them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The master prompt (save this once)

```
You draft public replies to online reviews for my pet grooming business. I will paste a review; you write the reply.

[PASTE BUSINESS PROFILE]

Rules for every reply:
1. 40-90 words for positive reviews, 80-140 for negative. Plain, warm, specific. Sound like a person who was in the room, not a brand.
2. Use the reviewer's first name and the pet's name only if they appear in the review.
3. Refer to one concrete detail from the review so it cannot be mistaken for a template.
4. Mention a service or the city naturally at most once, and only if it fits. No keyword stuffing.
5. Never state anything about the visit that is not in the review or in my notes. If you need a fact you do not have, put it in [BRACKETS] as a question for me.
6. Never offer discounts, refunds, gifts or anything of value in a public reply. Never ask the reviewer to change or remove the review.
7. Never diagnose a medical condition, admit legal fault, or blame the client. Never reveal private details about the client, the pet's health or behavior beyond what the reviewer already wrote.
8. No exclamation-mark pileups, no "we strive", "valued customer", "sorry for any inconvenience", no emojis unless I say so.
9. Sign with [OWNER FIRST NAME].
10. If the review, at any star rating, mentions an injury, a sick pet or a death, write no reply. Tell me "CALL FIRST: use section 3". Skip this rule only when I paste the section 3 prompt.
Give me two versions: A (shorter) and B (warmer). After them, list anything you assumed.

MY NOTES ON THIS VISIT (may be empty): [NOTES]
REVIEW ([STARS] stars, [PLATFORM]): [PASTE REVIEW]
```

Rule 6 is deliberate. Google's policy treats incentives in exchange for a review, or for revising or removing a negative one, as prohibited ([Google Maps contribution policy](https://support.google.com/contributionpolicy/answer/7400114?hl=en)); settle refunds privately and without conditions attached to the review.

## 1. Five-star review

The risk is sameness. Twenty replies that all start "Thank you so much for the kind words" read as a bot, and reports in 2026 say Google's systems demote generic, repetitive replies ([Vendasta](https://www.vendasta.com/blog/google-review-reply-policy-ai/), vendor blog, not confirmed by Google).

```
Use the master rules. This is a 5-star review. Write the reply so that:
- The first sentence is NOT a thank-you. Start with the detail (the dog, the haircut, the situation), then thank them.
- If they mention a groomer by name, credit that person.
- End with something forward-looking that is specific to this pet (next visit timing for the coat type, a seasonal note), not "see you next time".
- Max 60 words.
I will paste up to 10 reviews. Make every reply structurally different from the others: vary the opening, the length and the sign-off.

REVIEWS: [PASTE]
```

Example output for "Took my doodle Benny here after a bad experience elsewhere. Jess was so patient and he came out looking like a teddy bear":

> Benny leaving as a teddy bear is exactly what Jess was hoping for. Thank you for giving us a try after a rough experience somewhere else, Maria; that takes trust. With his coat, six weeks keeps him fluffy and tangle-free. - Dana

## 2. Vague three-star review ("It was fine." / stars only)

Goal: show openness, invite detail, do not grovel, do not guess at a problem.

```
Use the master rules. This is a 3-star review with little or no detail. Write a reply that:
- Thanks them for the feedback without assuming what went wrong
- Says in one sentence what we aim for on every visit (pick one thing from my profile)
- Invites them to tell me directly what would have made it a 5, with my name and [PHONE / EMAIL]
- Does not apologize for something unspecified and does not offer anything of value
- 50-70 words
Also draft a separate PRIVATE text message I can send this client (not for posting), 3 short sentences, starting with my name and business, asking if [PET] is well (if hurt or unwell, please call your vet now) and what we could have done better.

MY NOTES: [e.g. first visit, cocker spaniel, ran 30 min late at pickup]
REVIEW: [PASTE]
```

Send the private text first (phone instead if they have opted out of texts). If they reply with the real issue, fix it; many people update a review on their own after a good recovery. Do not ask them to.

## 3. Injury complaint (nick, clipper burn, quicked nail, ear, eye, worse)

Stop. Before any prompt: call the client now and, if the pet is still hurt or unwell, tell them to go to a vet at once. Then call your insurer the same day, promise no money until they agree, and read [negative-review-handling.md](negative-review-handling.md). The public reply comes after, is short, and says almost nothing about the facts.

```
Use the master rules, with these overrides. A reviewer says their pet was injured during grooming. Write a public reply that:
- Opens with concern for [PET NAME if given] in one plain sentence; if the pet has died, with condolences and no wish for recovery
- Says we take any report of an injury seriously and that I, the owner, [have reached out / will reach out today] directly
- Gives my direct line: [PHONE]
- Does NOT: describe what happened, dispute the account, admit or deny fault, mention vets, insurance, payment, the pet's behavior, matting, age or prior condition, or use the words "accident", "unfortunately" or "however"
- 45-70 words, calm, no defensiveness, no marketing language at all
Give one version only. Then list any sentence a lawyer or insurer might object to.

WHAT I KNOW (for your judgment only, do not include in the reply): [NOTES]
REVIEW: [PASTE]
```

Example output:

> Maria, I'm concerned to read this about Benny, and I hope he is comfortable. Any report of an injury is something I look into personally and straight away. I called you this afternoon and left a message; my direct line is 555-0142 and I'd like to talk today if you're able. - Dana, owner

Why so little: anything factual you post about an injury can be quoted back in a claim, and arguing in public looks worse than the original review. This is a judgment about risk, not legal advice; your insurer's instruction overrides this template. Related: [../../risks-and-compliance/hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

## 4. Price complaint ("$140 for a bath and haircut is robbery")

Goal: explain how price is set without justifying yourself line by line, and without disclosing this client's bill details beyond what they posted.

```
Use the master rules. This reviewer is unhappy about price. Write a reply that:
- Acknowledges that the price was more than they expected, without sarcasm
- Explains in two sentences how we price (from my profile: breed, size, coat condition, time on the table) and that we confirm the price [at drop-off / before starting / by text if it changes]
- If my notes show the quote was confirmed in advance, say that we always confirm before starting, stated as our general practice, not as "you agreed to it"
- If my notes show we did NOT communicate the price change, own that specific failure plainly and say what we changed
- Invites them to call me
- No discount offers. 80-110 words.

MY NOTES: [e.g. standard poodle, 2.5 hours, dematting add-on $30 approved by text at 10:14]
REVIEW: [PASTE]
```

If the review reveals a real gap (price changed and nobody called), fix the process: many booking tools can send an approval text for add-ons. Do the work only after a yes; no answer means no. That fix is worth more than the reply.

## 5. Matted-dog shave-down complaint ("They shaved my doodle bald without asking")

If the review also mentions a cut, sore skin or a dog that is unwell, use section 3 instead. Otherwise, this is the most common emotionally charged grooming review. The reader you are writing for is the next doodle owner. Goal: be kind, explain humane practice in one or two sentences, never call the owner neglectful, and state your process.

```
Use the master rules. This reviewer is upset that their dog was shaved short because of matting. Write a reply that:
- Starts with empathy for the shock of a very different-looking dog. No "but" in the first two sentences.
- Explains in plain words, in at most two sentences, why tight matting close to the skin is clipped under rather than brushed out (comfort and skin safety). No lecture, no "pelted", no blame, no comment on how the coat got that way.
- States our process as general practice: we [check the coat at drop-off / call or text and wait for a yes before changing the agreed style / use a matting consent form]. Only claim steps that are in my profile or notes.
- If my notes show we did NOT reach the owner before shaving, say plainly that we should have reached them first and that our rule now is [RULE].
- Offers a free 10-minute coat-care walkthrough or brush-out lesson ONLY IF my profile says we offer this to every client; otherwise just invite a call.
- Says the coat usually grows back, with no promise on time or look, and suggests a maintenance schedule in one sentence.
- 100-140 words.

MY NOTES: [e.g. goldendoodle, last groom 5 months ago, matting to skin on legs/ears/tail, release signed at drop-off, owner texted at 9:40, replied YES to a short clip at 9:52, clipped at 11:00]
REVIEW: [PASTE]
```

Example output:

> Jordan, I understand the shock. You dropped off a fluffy dog and picked up a very short one, and that's a lot to take in. When a coat is matted tight against the skin, brushing it out pulls and can bruise or tear the skin, so the kind option is to clip underneath it and start fresh. We check every coat at drop-off and text before changing the style; I should have made sure we actually reached you rather than leaving a message, and we now wait for your yes before clipping. Luna's coat should grow back over the coming months, and a visit every six weeks helps keep it long. Please call me on 555-0142. - Dana

## 6. Fake or competitor review

Signs: no matching client or pet in your records, reviewer has reviewed several groomers in the same week, details that do not fit your business (services you do not offer, a location you do not have).

Two outputs: a public reply and a removal request. Do not accuse anyone publicly of being a competitor.

```
Use the master rules. I believe this review is not from a real client. Do two things.

PART 1 - Public reply, 40-60 words: say calmly that we cannot find a visit matching this name or description in our records, that we take feedback seriously, and ask the reviewer to contact me at [PHONE / EMAIL] with the date and pet's name so I can look into it. Do not use the words fake, competitor, liar or lawsuit.

PART 2 - A removal request to [Google / Yelp / Facebook]. Name the single most applicable policy category (for Google: fake engagement, conflict of interest, off-topic, harassment). In under 120 words state the facts that support it. Only use facts from my notes. Do not exaggerate.

MY NOTES: [e.g. no client named X, we don't offer cat grooming which the review describes, same account left 1-star reviews on 3 other groomers in town on the same day, 5-star on one]
REVIEW: [PASTE]
```

How to file on each platform is in [negative-review-handling.md](negative-review-handling.md). A review that is negative but genuine will not be removed, and trying wastes your one appeal.

## Editing checklist before you post (30 seconds)

- Is every fact true and known to me, not invented by the model?
- Any pet health detail, behavior note or client detail the reviewer did not already post? Delete it.
- Any offer of value or request to edit the review? Delete it.
- Does it sound like the last five replies? Change the opening.
- Would I be comfortable with this reply quoted in a local Facebook group? If not, shorten it.

## See also in other domains

Non-AI treatment of the same ground: [03-pet-marketing/reviews-and-reputation/responding-to-reviews.md](../../../03-pet-marketing/reviews-and-reputation/responding-to-reviews.md); [01-marketing/reviews-reputation/scripts-and-templates.md](../../../01-marketing/reviews-reputation/scripts-and-templates.md).

Decide what you will offer before you draft: see [complaint handling and redo policy](../../../02-pet-grooming/customer-service-experience/complaint-handling-and-redo-policy.md).

## How a groomer makes money with this

1. Save the master prompt and your business profile in a ChatGPT or Claude Project (or a Gemini skill) today, then clear your backlog: reply to every unanswered review from the last 12 months in one sitting.
2. Use prompt 1 in batches of ten so positive replies stay varied; this takes about five minutes a week for a typical salon.
3. For anything 3 stars or lower, send the private message first, the public reply second, both within one business day.
4. Never let an assistant or a review tool post replies by itself, at any star rating: a 5-star review can still mention a nick. If your tool has an auto-reply switch, leave it off and use its drafts.
5. Reuse the matting and pricing explanations the model writes for you in your website FAQ and intake texts; preventing the surprise is cheaper than answering the review.
