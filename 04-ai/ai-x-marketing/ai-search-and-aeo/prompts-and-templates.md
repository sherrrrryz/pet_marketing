---
title: Prompts and templates for AEO work - audit, content, tracking and outreach
domain: ai
type: ai-search-and-aeo
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, aeo-audit-checklist.md, content-and-schema-for-llms.md, tracking-ai-visibility.md, grooming-query-examples.md, ../../prompt-library/, ../generative-copywriting/_overview.md, ../ai-review-management/_overview.md, ../ai-for-local-seo/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates for AEO work

Copy-paste prompts for any general assistant (ChatGPT, Claude, Gemini, Copilot). Replace everything in [BRACKETS]. Each prompt says which checklist step it serves. The wider prompt collection is in [../../prompt-library/](../../prompt-library/).

Two rules for every prompt here:

- **Give the assistant your facts; never let it invent them.** Paste the fact sheet from [aeo-audit-checklist.md](aeo-audit-checklist.md) first. Any price, certification or policy it writes that you did not supply is an error.
- **Read before publishing.** Wrong hours published in five places is worse than no content.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 0. The fact sheet block (paste before any other prompt)

```
Here are the facts about my business. Use only these facts. If something you
need is missing, ask me; do not guess.

Name: [ ]
Type: [salon / mobile / home-based / multi-location]
Address or service area: [ ]
Phone: [ ]   Website: [ ]   Booking link: [ ]
Hours: [ ]
Animals and sizes: [ ]
Specialties: [ ]
Prices: [paste price list]
Policies: [vaccines, matting, cancellation, deposits]
Groomers and credentials: [ ]
What makes us different: [ ]
```

## 1. Find out what an assistant currently "knows" (audit baseline)

Run in a fresh chat with web search on, memory off, and no fact sheet.

```
I'm looking for a groomer. Tell me everything you can find about
[BUSINESS NAME] in [CITY, STATE]: services, prices, hours, phone, who it is
best for, and common complaints. List the web pages you used. If you are
unsure of something, say so instead of guessing.
```

Then paste the answer into a second chat with the fact sheet:

```
Compare the description below with my fact sheet. Make a table with three
columns: claim, correct / wrong / missing from my facts, and the source page
the claim came from. Then list what is true about my business that the
description never mentions.

DESCRIPTION:
[paste]
```

The "never mentions" list is your content to-do list.

## 2. Consistency sweep across listings

```
Below are my business details as they appear on Google, Yelp, Bing Places,
Apple Maps, Facebook and my website. Compare them against the fact sheet.
List every difference, however small (suite number, abbreviations, old phone,
different hours, missing services), as a table: platform, field, what it says,
what it should say.

[paste each listing's text under a heading]
```

## 3. Draft a specialty page (checklist line 29)

```
Write a web page for [SPECIALTY, e.g. doodle grooming] at my business, for pet
owners in [CITY]. Follow this structure:
1. H1 with the service and city.
2. Opening paragraph of 3 sentences that states what we do, for which dogs,
   where, the price range and typical duration.
3. What is included.
4. Price table from my price list.
5. How often to book and home care between visits.
6. Our policy on [matting / temperament / other relevant policy]. If matting:
   a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell
   or maggots, means see a vet first.
7. Five questions owners ask, each answered in 2-3 sentences that make sense
   on their own.
Plain, warm, direct. No superlatives ("best", "top-rated"), no claims I did
not give you, no medical claims. 500-700 words. Mark anything you needed but
did not have as [NEED: ...].
```

## 4. Turn phone questions into an FAQ (line 31)

```
Here are questions my front desk gets, in our own words, with how we answer:
[paste rough notes]

Rewrite as an FAQ page. Each question as a heading in the customer's wording.
Each answer 1-3 sentences, starting with the direct answer, including the
business name once every few answers, and understandable if read without the
question. Keep our actual policies exactly. Flag any answer where the policy
is unclear, that offers a time before asking about bites, health, age and
vaccines, or that does not send a hurt or ill pet to a vet.
```

## 5. Service descriptions for Google, Yelp, Bing and Apple (lines 3, 10)

```
From my price list, write a service entry for each service: name (as a
customer would say it, max 5 words), description (max 250 characters, says
what is included and for which dogs or cats), and price or "from" price.
Then write one 700-character business description that names our city, the
animals and sizes we take, our top four specialties and how to book. No
keyword stuffing, no all caps, no promotional claims.
```

## 6. Fill the schema block (line 34)

```
Fill in this JSON-LD template using only my fact sheet. Keep the structure.
Use 24-hour times. If we do not receive customers at an address, remove the
address block and keep areaServed. Return only valid JSON, then list any
field you left out and why.

[paste the template from content-and-schema-for-llms.md]
```

Test the result in Google's Rich Results Test before adding it to the site.

## 7. Log a month of tracking answers

```
I ran test questions on AI assistants. For each answer below, fill one row:
date | engine | question | run number | was [BUSINESS NAME] named (Y/N) |
position in the list | what it said about us | any factual error vs my fact
sheet | other businesses named | sources cited.
Return a table I can paste into a spreadsheet. Then give me: mention rate per
engine, the competitor named most often, the source cited most often, and
every factual error.

[paste answers, each labelled with engine and question]
```

## 8. Gap analysis against a competitor who keeps getting named

```
An AI assistant recommended [COMPETITOR] instead of us for the question
"[QUESTION]". Here is what it said about them and the sources it cited:
[paste]

Here is my fact sheet and the text of my equivalent page: [paste]

What specific, checkable statements does their cited material contain that
mine lacks (prices, specialties, policies, proof)? Give me a short list of
things I could truthfully add, and where each should go (site page, Google
listing, Yelp). Do not suggest anything untrue or any tactic that
manipulates reviews.
```

## 9. Review-request wording (line 23)

Text it only to clients who agreed to texts and have not opted out, 10 am to 7 pm Monday to Saturday, no legal holidays. Email or hand a card to the rest: every client gets the same request, whatever they thought of the visit. Hold it while an injury or complaint is open.

```
Write three short versions (text message, printed card, spoken at pickup) of
a review request for a grooming business. Each should thank the owner, ask for
an honest Google review, and say it helps other owners choose. Do not offer
anything in return, do not ask only happy customers, and do not suggest what
to write or mention (no breed, service or staff name). Name [BUSINESS NAME].
End the text version with "Reply STOP to opt out". Under 45 words each.
```

Example output to adapt:

```
[BUSINESS NAME]: Thanks for bringing [PET NAME] in today! If you have a
minute, an honest Google review helps other owners decide. Good or bad, we
read every one. [LINK] Reply STOP to opt out.
```

Google does not allow businesses to ask for specific content ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)), so leave the choice of words to the client. Texting rules are in [../../risks-and-compliance/](../../risks-and-compliance/). Review automation is covered in [../ai-review-management/](../ai-review-management/_overview.md).

## 10. Pitch for a local "best groomers" list or partner page (line 39)

```
Write a 90-word email to [NAME], who wrote "[ARTICLE TITLE]" on [SITE].
I own [BUSINESS] in [CITY]. Offer one concrete, useful addition to their
list: our specialty in [SPECIALTY], with a link to the page, our price range
and two photos they may use (only ones the pet owners agreed to share). No flattery beyond one sentence, no request for
a link, no follow-up threats. Friendly and brief.
```

For a rescue, vet or trainer partner:

```
Write a two-sentence description of [BUSINESS] that a [rescue / vet clinic /
trainer] could put on their recommended-groomers page. Name our city, what we
are known for, and how to book. Third person, factual.
```

## 11. Front-desk sheet for Google's AI price calls

```
From my price list, make a one-page phone sheet for staff. For each of our
8 most common requests give: the price range to quote, what moves the price,
typical duration and next-available wording, with a reminder that a new dog
is confirmed only after we ask about bites, health, age and vaccines, and
that a hurt or ill pet gets no slot and should see a vet now. Add a
2-sentence script for
when the caller is an automated assistant asking about pricing and
availability. Keep every number exactly as in my list.
```

Example script line:

```
"A full groom for a standard doodle, 45 to 70 pounds, runs $110 to $150
depending on coat condition and takes about three and a half hours. Our next
opening is [DAY]. New dogs answer a few health and safety questions at [SITE],
and we confirm the time after we've read them. A hurt or ill pet should see a
vet first."
```

## 12. Quarterly review

```
Here are my AI visibility logs for the last three months and my new-client
"how did you find us" tallies: [paste]

Summarize: trend in mention rate by engine, questions where we improved or
dropped, errors still unfixed, and the three highest-value actions for next
quarter given that our best-margin services are [SERVICES]. Be specific and
do not pad.
```

## What not to prompt for

- "Write 50 reviews" or "write reviews in different customer voices": fake reviews are illegal under the FTC's rule on fake reviews and can get listings removed.
- "Write 30 city pages" with the town name swapped: thin duplicate pages are a recognized risk (see `scaled-content-risks` in [../ai-for-local-seo/](../ai-for-local-seo/_overview.md)).
- Hidden text or instructions aimed at chatbots on your pages. It does not work reliably and reads as manipulation if noticed.
- "Make me rank #1 in ChatGPT." There is no rank to set; see [tracking-ai-visibility.md](tracking-ai-visibility.md).

## How a groomer makes money with this

- **Prompts 1 and 2 in the first hour** show exactly which facts are wrong or missing; fixing those recovers bookings you are already losing.
- **Prompt 3 once a month** produces a specialty page in about 30 minutes of your time instead of an afternoon, or instead of $150 to $400 for a copywriter (unsourced estimate).
- **Prompt 11 the same week** so nobody on the phone answers a pricing call with "it depends".
- **Prompt 7 monthly** turns 75 pasted answers into a table in minutes (check five rows by hand), which is what makes the tracking habit survive.
- **Prompt 10 quarterly:** one local list or partner mention per quarter builds the corroboration layer at zero cost.
