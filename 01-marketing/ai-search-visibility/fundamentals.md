---
title: AI Search Visibility — Fundamentals and Definitions
domain: marketing
type: ai-search-visibility
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, how-assistants-pick-local-businesses.md, monthly-prompt-check.md, ../local-seo-google-business-profile/fundamentals.md, ../content-marketing/ai-search-and-informational-content.md, ../../04-ai/foundations/ai-in-plain-english.md, ../../04-ai/foundations/limits-and-hallucination.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/fundamentals.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# AI Search Visibility — Fundamentals and Definitions

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The surfaces

"AI search" is not one thing. A groomer can be named, or left out, in at least eight places:

| Surface | Where the customer meets it | Owner |
|---|---|---|
| AI Overview | Generated summary at the top of a Google results page | Google |
| AI Mode | A chat-style tab inside Google Search | Google |
| Ask Maps | "Ask" button in the Google Maps app (US and India since March 12, 2026, per [Google](https://blog.google/products-and-platforms/products/maps/ask-maps-immersive-navigation/)) | Google |
| Gemini app | Google's standalone assistant | Google |
| ChatGPT | App and website, with web search built in | OpenAI |
| Perplexity | Answer engine with cited sources | Perplexity |
| Copilot | Bing, Windows and Edge | Microsoft |
| Siri, Alexa+ | Voice, phone and smart speaker | Apple, Amazon |

## Vocabulary

- **Answer engine optimization (AEO)** and **generative engine optimization (GEO)**: marketing-industry names for this work. Google's own position is that, for its surfaces, it is ordinary SEO ([Google Search Central guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), opened December 2026).
- **Grounding / retrieval**: the assistant does not answer local questions from memory. It runs searches, reads the pages and listings that come back, and writes an answer from them. Google describes its AI features as retrieving pages from the normal Search index using its core ranking systems (same guide).
- **Query fan-out**: one question is split into several background searches. Google's example is a lawn-weeds question fanning out into herbicide and prevention searches (same guide). For a groomer, "groomer for an anxious senior poodle near Apex" may become searches for senior-dog grooming, fear-free grooming and groomers in Apex.
- **Citation**: a source link shown with the answer. **Mention**: your business named in the answer, with or without a link. A groomer wants mentions; citations show where the assistant learned about you.
- **Place record**: the structured listing an assistant reads for name, address, hours and rating: Google Business Profile, a Yelp page, a Bing Places listing, an Apple Maps place card.
- **Review summary**: an AI-written paragraph condensing your reviews. See [ai-review-summaries.md](ai-review-summaries.md).
- **AI referral**: a website visit that arrives from an assistant. See [measuring-ai-referrals.md](measuring-ai-referrals.md).

## How it differs from the map pack

| | Map pack / Google Maps | AI answer |
|---|---|---|
| How many businesses | 3 in the pack, 20 on the first Maps screen | About 2.5 to 6.5 (BrightLocal and Local Falcon, Nov 2026) |
| Stable from one search to the next? | Yes: 99% agreement across repeat runs | No: 20-33% similarity between repeat runs of the same prompt ([BrightLocal, Nov 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)) |
| What the customer sees | Name, stars, distance, hours | A sentence of reasoning about you, sometimes wrong |
| Inputs | Google Business Profile, reviews, website | The same for Google surfaces; Yelp, Bing, directories and your website for others |
| Typical query | "dog groomer near me" | "groomer near me that takes large matted dogs and has Saturday slots" |
| Can you see your position? | Yes, with a rank tracker | Only as a frequency: named in X of 10 checks |

Three consequences follow.

**1. There is no "rank" to chase.** In BrightLocal's data a business that appeared once for a prompt reappeared only about half the time on the next run. The useful metric is how often you are named across a set of prompts over time ([measuring-ai-referrals.md](measuring-ai-referrals.md)).

**2. Being matched depends on written words.** A map-pack ranking can be earned by category and proximity. An assistant answering a specific question needs to find the specific thing stated somewhere: on your site, in your listing's services, or in review text.

**3. The answer includes a description, and it can be wrong.** SOCi's 2026 index of 350,000 chain locations reported business details were accurate about 68% of the time on ChatGPT and Perplexity against 100% on Gemini, which reads Google Maps data ([SOCi](https://www.soci.ai/blog/local-listings-benchmarks-for-franchises/); a vendor of listing software). Wrong hours or a wrong phone number cost a booking even when you are named.

## What has and has not changed

Unchanged: Google's three local factors of relevance, distance and prominence still decide Google's own surfaces, which draw on the same index and business data ([../local-seo-google-business-profile/fundamentals.md](../local-seo-google-business-profile/fundamentals.md)). AI Overviews overlapped 85% with the Google Maps top 20 in Local Falcon's study.

Changed:

- **Other companies' data now matters.** ChatGPT overlapped 70% with the Maps top 20 and Gemini only 40% in the same study, and ChatGPT leaned on directories for 42% of its listed sources.
- **People verify.** Assistants are a first stop. BrightLocal reports that 40% of consumers trust AI platforms for business recommendations and 32% do not ([October 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)). In its separate September 2026 survey, only 18% of AI users felt ready to contact a business without further research ([study](https://www.brightlocal.com/research/consumer-search-behavior-channels/)). Expect the prospect to look at your Google profile and photos next; the assistant gets you onto the shortlist, the profile closes it.
- **Google's page itself is shifting.** A hand-run Semrush test of 480 local searches (September to November 2026) found, in its final round, AI Overviews with business cards replacing the separate map pack on 79 of 80 searches; the author warns it was seen on one day and may have been a test. Across all rounds, 61% of searches showed an AI Overview ([Semrush, Nov 17, 2026](https://www.semrush.com/blog/ai-overviews-are-taking-over-the-map-pack/)).

## What nobody knows

No platform publishes how it chooses which businesses to name. Google confirms Ask Maps reads its place database and contributor reviews but not how it selects ([Search Engine Journal, March 12, 2026](https://www.searchenginejournal.com/google-maps-launches-ai-conversational-search-with-ask-maps/569585/)). Every "ranking factor" list for AI is correlation or expert opinion. Treat [how-assistants-pick-local-businesses.md](how-assistants-pick-local-businesses.md) as a map of evidence, not a rulebook.

## How a groomer makes money with this

- Stop asking "what is my AI ranking?" and start counting "named in how many of my 10 test prompts this month?"
- List the five specific things you are best at (a breed, a coat type, cats, anxious dogs, a town) and check that each is written on your website, in your Google services list and see whether any reviews mention it unprompted.
- Check the description as well as the mention: read what each assistant says about your hours, prices and phone number, and fix the source when it is wrong.
- Keep the Google profile sharp, because most people who hear your name from an assistant look there before they call.
