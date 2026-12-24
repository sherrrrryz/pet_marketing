---
title: Landing-Page and Website Prompts for Groomers
domain: ai
type: ai-website-and-conversion
angle: landing-page-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, booking-page-conversion.md, testing-with-low-traffic.md, ../generative-copywriting/channel-by-channel-prompts.md, ../generative-copywriting/brand-voice-setup.md, ../ai-for-local-seo/service-and-location-pages.md, ../../prompt-library/marketing-prompts.md, ../../../03-pet-marketing/website-and-online-booking-conversion/page-structure-and-copy.md, ../../../03-pet-marketing/website-and-online-booking-conversion/pricing-display.md, ../../../05-lead-conversion/general/website-and-landing-page-conversion/landing-pages-for-ads.md, ../../../05-lead-conversion/general/website-and-landing-page-conversion/above-the-fold-and-cta.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Landing-Page and Website Prompts for Groomers

Copy-paste prompts for any current chat assistant (ChatGPT, Claude, Gemini) or the text box of an AI site builder. What a page should contain is defined in [page-structure-and-copy](../../../03-pet-marketing/website-and-online-booking-conversion/page-structure-and-copy.md) and [landing-pages-for-ads](../../../05-lead-conversion/general/website-and-landing-page-conversion/landing-pages-for-ads.md); these prompts make the AI follow those rules. General copy craft and voice are in [generative-copywriting](../generative-copywriting/_overview.md). Replace everything in [brackets].

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 0: the business fact sheet (do this once)

Every prompt below starts with "FACTS:" and this sheet. Without it the model invents. Fill it in a notes app; it takes 20 minutes.

```
FACTS (use only these; never add credentials, awards, years, prices or reviews
that are not listed here. If a fact is missing, write [NEEDED: ...] instead.)

Business: [name], [salon / mobile van / home studio], [city, state]
Who does the grooming: [first names, years grooming, real certifications or "none"]
Dogs/cats taken: [sizes, breeds, limits e.g. "no dogs over 90 lb", cats yes/no]
Services and prices: [bath from $X small / $X medium / $X large; full groom from ...;
  nails $X; add-ons ...]. Matting: [policy and fee]
How long a visit takes: [e.g. 2.5-4 hours; straight-through, no cage drying]
Service area: [neighbourhoods / ZIPs; travel fee if mobile]
Hours and next typical opening: [e.g. Tue-Sat 8-5; usually 7-10 days out]
Booking: [URL], phone/text [number]
Policies: [deposit, cancellation window, vaccination requirement, late pickup]
New clients: we ask about bites, health, age and vaccines before we confirm a time
Hurt or ill pets, and mats around a leg, tail, ear or neck or with sores, swelling,
  bad smell or maggots: vet first, we do not book them
Proof: Google rating [4.9 from 212 reviews, as of date]; insurance [yes/no];
  pet first aid [yes/no]
Real review quotes (verbatim, first name only): ["...", "...", "..."]
What clients say they like most: [3 things, in their words]
Who we are NOT for: [e.g. same-day requests, aggressive dogs]
Voice: [warm, plain, no puns / playful / etc.]
```

## 1. Home page

```
FACTS: [paste]
Write the home page for a phone screen. Sections in this order:
1. Headline under 10 words: what we do + where. Subhead under 20 words: who it is
   for and the main reason to choose us, taken from "what clients like most".
2. Button text (2-4 words) and a line under it with the next typical opening.
3. Three proof points, each under 8 words, from the Proof list only.
4. "How it works" in 3 steps.
5. Price teaser: 3 rows with "from" prices, link text to full prices.
6. Two real review quotes.
7. "Is this right for your dog?": who we take and who we do not.
8. FAQ: 5 questions a nervous first-time owner asks, answered in 2 sentences each.
9. Closing call to action.
5th-7th grade reading level. No exclamation marks, no "fur baby", no "pamper",
no "we treat your pet like family". Give 3 alternative headlines at the end.
```

The reading-level instruction is deliberate: simpler landing pages converted about twice as well as professional-level writing in Unbounce's benchmark data, summarized with source in [05-lead-conversion benchmarks](../../../05-lead-conversion/general/website-and-landing-page-conversion/benchmarks.md).

## 2. Ad landing page (one page per campaign)

```
FACTS: [paste]
Campaign: [Google Search / Meta / Nextdoor]. The ad says: "[paste ad headline and
text]". Searcher's query or audience: [e.g. "doodle groomer near me"].
Offer: [e.g. first groom includes free teeth brushing; or no offer].

Write a single landing page with no navigation menu. The headline must repeat the
ad's promise in nearly the same words. Above the fold: headline, one-sentence
subhead, rating line, one button, phone number as tap-to-call. Below: 3 benefits
specific to this query, price range for this dog type, 2 review quotes that
mention this dog type if any exist in FACTS, the 4 objections this searcher has
with one-sentence answers, the button again.
One goal only: book. Under 350 words. List any claim you were tempted to make
but could not support from FACTS.
```

Tracking and the choice between landing page and home page: [conversion-tracking-for-ai-bidding](../ai-paid-ads/conversion-tracking-for-ai-bidding.md).

## 3. Neighbourhood or service-area page

```
FACTS: [paste]
Write a page for dog owners in [neighbourhood / suburb]. Include only things
that are true and specific: drive time or the days we are in that area, nearby
landmarks I list here: [..], the breeds we see most from there: [..], a real
review from a client in that area if I supplied one. Do not write generic
filler about the neighbourhood. 250-400 words. If I have fewer than 3 specific
facts for this area, tell me not to publish this page.
```

The last line matters. Dozens of near-identical city pages are a search-spam pattern; the rules are in [scaled-content-risks](../ai-for-local-seo/scaled-content-risks.md) and the full method in [service-and-location-pages](../ai-for-local-seo/service-and-location-pages.md).

## 4. Service page (example: doodle grooming)

```
FACTS: [paste]
Write a service page for [doodle and poodle-mix grooming]. Cover: what is
included, how long, price range and what moves the price up (size, coat
condition, matting), how often to come (state our recommendation: [every 6
weeks]), what we will and will not do with a matted coat (only the matting
policy in FACTS), how to prepare a puppy (only this advice: [your puppy
advice, including the vaccines the pet's own vet advises and the vet's go-ahead]), 4 FAQs. Honest and specific; an owner should be able to guess
their price within $20. End with the button and one sentence on deposit terms.
```

## 5. Price table

```
Turn this price list into a mobile-friendly table with at most 3 columns
(size or breed group / bath / full groom), "from" prices, and one line under
the table explaining what changes the price. Then write the same information
as 3 plain sentences for screen readers and AI assistants. Change no numbers.
[paste prices]
```

Whether to show prices at all and in what format: [pricing-display](../../../03-pet-marketing/website-and-online-booking-conversion/pricing-display.md).

## 6. FAQ from real questions

```
Here are real questions from calls, texts and DMs over the last month, with my
usual answers: [paste, names removed]. Group duplicates, order by frequency,
and write each answer in my voice in under 50 words. Flag any answer where my
replies were inconsistent so I can decide the real policy. For any question
about a hurt or ill pet, the answer is "Please call your vet now."
```

## 7. Critique an existing page

```
FACTS: [paste]
Here is my current page [paste text and/or a phone screenshot].
Read it as a first-time dog owner comparing three groomers on a phone.
1. After 5 seconds, what do they know: what, where, how much, how to book?
2. List every sentence that any competitor could also say. Replace each with a
   specific fact from FACTS or mark it for deletion.
3. List unanswered questions and unsupported claims.
4. Rewrite the first screen only.
Be blunt. Do not praise.
```

## 8. Generate variants worth testing

```
FACTS: [paste]. Current headline and button: [paste].
Give 5 alternative first screens that differ in the main reason to book
(speed of getting in, price clarity, safety / one-on-one, breed expertise,
convenience), not just wording. For each: headline, subhead, button, and the
kind of owner it should attract. Then rank them for a business whose goal is
[more new clients / fewer price shoppers / more doodle owners] and explain.
```

Use the ranking as a shortlist, not a result. How to choose with little traffic: [testing-with-low-traffic.md](testing-with-low-traffic.md).

## 9. Local business schema and meta text

```
FACTS: [paste]. Write the title tag (under 60 characters) and meta description
(under 155) for each page: home, services, [others]. Then produce LocalBusiness
JSON-LD using only FACTS. Leave out any property I did not supply.
```

Validate the markup in Google's Rich Results Test before publishing. More in [schema-markup-generation](../ai-for-local-seo/schema-markup-generation.md).

## Edit pass before anything goes live

| Check | Why |
|---|---|
| Every price, duration, hour and policy matches the fact sheet | Models round and paraphrase numbers |
| No credential, award, "years of experience" or review that you did not supply | Invented claims are both a trust and a legal problem ([hallucination-and-brand-risk](../../risks-and-compliance/hallucination-and-brand-risk.md)) |
| No health claims ("cures skin problems", "hypoallergenic") | You are not a vet |
| Read it aloud once | If you would not say it to a client at the counter, cut it ([editing-ai-copy-to-sound-human](../generative-copywriting/editing-ai-copy-to-sound-human.md)) |
| Photos are yours, and each pet's owner said yes in writing | See [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) |

## How a groomer makes money with this

- Fill in the fact sheet today. It is reused by the site builder, the chat widget, ad copy and review replies, so 20 minutes pays back across every AI tool.
- Run prompt 7 on your current home page and replace the first screen. Usually a 30-minute job.
- Before spending on ads, use prompt 2 to make one landing page per campaign; message match between ad and page is one of the cheapest conversion gains there is.
- Use prompt 6 monthly. Each answered question is one fewer call you miss while your hands are on a dog.
- Use prompt 4 for your two highest-ticket services first (doodles and large double-coated breeds for most salons), since a new client there is worth the most, provided the price covers the extra time.
