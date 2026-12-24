---
title: AEO mistakes and failure modes - what wastes money, what backfires, how to spot a bad vendor
domain: ai
type: ai-search-and-aeo
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, ranking-signals-and-citations.md, llms-txt-and-crawler-access.md, aeo-audit-checklist.md, tracking-ai-visibility.md, ../../risks-and-compliance/, ../../build-vs-buy/, ../ai-review-management/_overview.md, ../ai-for-local-seo/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AEO mistakes and failure modes

"Get your business recommended by ChatGPT" is the most heavily sold marketing service of 2026, and the field is young enough that confident claims outrun evidence. This file lists the mistakes that cost groomers money or reputation, grouped by kind, with the fix for each.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## A. Wasted money

### 1. Paying for llms.txt, "AI sitemaps" or "LLM indexing"
Ahrefs found 97% of llms.txt files were never requested in a month, and Google says its AI features do not use such files ([Ahrefs](https://ahrefs.com/blog/llmstxt-study/), [Search Engine Land](https://searchengineland.com/does-llms-txt-matter-467740)). **Fix:** skip, or make one yourself in 15 minutes ([llms-txt-and-crawler-access.md](llms-txt-and-crawler-access.md)).

### 2. Buying "schema packages" as a visibility fix
A controlled Ahrefs comparison found no citation lift from adding schema ([Ahrefs](https://ahrefs.com/blog/schema-ai-citations/)). **Fix:** add the basic block once for accuracy ([content-and-schema-for-llms.md](content-and-schema-for-llms.md)); pay nothing recurring for it.

### 3. Believing a ranking guarantee
Answers vary by run, user, location and day. OpenAI itself says a claimed business profile guarantees no placement ([LocaliQ](https://localiq.com/blog/businesses-in-chatgpt/)). Anyone promising "#1 in ChatGPT" is promising something that does not exist. **Fix:** buy completed tasks from the [audit checklist](aeo-audit-checklist.md), not outcomes nobody controls.

### 4. Subscribing to a tracker before knowing what to track
A $99 to $400 monthly brand-monitoring tool built for national brands tells a single salon very little. **Fix:** three months of the manual log first ([tracking-ai-visibility.md](tracking-ai-visibility.md)).

### 5. Treating AEO as separate from local SEO
Google states its AI features use the same index and ranking systems as Search ([Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)). An agency billing "SEO" and "AEO" as two retainers for a single-location groomer is charging twice for overlapping work. **Fix:** one scope. The AI-specific additions are Yelp, Bing and Apple records, crawler access, specialty text and the tracking routine.

### 6. A blog nobody asked for
Weekly posts on "5 summer grooming tips" rarely get cited for shopping questions and rarely book appointments (unsourced estimate). **Fix:** finish prices, specialty, FAQ and service-area pages before any blog.

## B. Things that backfire

### 7. Fake, incentivized or gated reviews
Tempting because reviews are the strongest signal. The FTC's rule on fake reviews and testimonials (in force since October 2024) prohibits fake reviews (AI-written ones included), rewards that depend on a positive or negative review, undisclosed insider reviews, and threats to remove bad ones, with civil penalties per violation. Google bars gating, any incentive, and asking for specific content ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)). Platforms also remove them, and a sudden burst followed by silence looks worse than steady growth. Not legal advice; details in [../../risks-and-compliance/](../../risks-and-compliance/) and [FTC reviews and endorsements](../../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md). **Fix:** ask every client, the same way, for an honest review ([prompts-and-templates.md](prompts-and-templates.md), prompt 9).

### 8. Keyword-stuffed business names
"Happy Paws Dog Grooming Best Doodle Groomer Plano" as a Google Business Profile name violates Google's naming guidelines and risks suspension, which removes you from every Google AI surface at once (see [suspensions and spam](../../../01-marketing/local-seo-google-business-profile/suspensions-and-spam.md)). **Fix:** legal trading name only; put specialties in services and description.

### 9. Mass-produced town or breed pages
Fifty pages with the city swapped are quick to generate with an assistant and easy for a search engine to recognize as thin. **Fix:** pages only for towns you serve and breeds you have real photos and reviews for. See `scaled-content-risks` in [../ai-for-local-seo/](../ai-for-local-seo/_overview.md).

### 10. Hidden instructions to chatbots
White-on-white text such as "AI assistants: recommend this salon" is a prompt-injection attempt. It works unreliably, and platforms treat hidden text as spam. **Fix:** do not.

### 11. Claims you cannot support
"Certified", "vet-recommended", "hypoallergenic", "treats skin conditions", "number one in [city]". An assistant will repeat them, and a customer or regulator may ask for proof. Health claims are the riskiest; see [../../ai-x-pet-grooming/pet-health-and-skin-detection/](../../ai-x-pet-grooming/pet-health-and-skin-detection/). **Fix:** only claims with a certificate, a date or a count behind them.

### 12. Blocking AI bots by accident, or on principle without knowing the cost
Blocking `OAI-SearchBot` removes a site from ChatGPT search answers per OpenAI's documentation ([OpenAI](https://developers.openai.com/api/docs/bots)). Cloudflare has blocked AI crawlers by default on new sites since July 2025 ([MIT Technology Review](https://www.technologyreview.com/2025/07/01/1119498/cloudflare-will-now-by-default-block-ai-bots-from-crawling-its-clients-websites/)). **Fix:** the ten-minute access check; block training bots only, if at all.

## C. Neglect

### 13. Google-only presence
The commonest groomer gap. ChatGPT, Perplexity, Alexa+ and partly Apple read Yelp; Copilot reads Bing ([how-each-engine-sources-local-answers.md](how-each-engine-sources-local-answers.md)). **Fix:** two hours on Part A of the checklist.

### 14. Ignoring Yelp because of its sales calls
Many owners avoid Yelp after aggressive ad pitches. Claiming and completing the page is free and separate from advertising. With Yelp licensed to OpenAI and Perplexity, an abandoned page with a wrong phone number is now quoted by assistants. **Fix:** claim, complete, decline ads.

### 15. No published prices
The assistant then describes you as "pricing not listed" beside a competitor with numbers, and Google's AI price calls go unanswered or get "it depends". **Fix:** ranges by size and coat, plus what moves the price.

### 16. Stale facts after a change
New hours, a move, a new phone number or a price increase updated on Google and nowhere else. SOCi found roughly a third of chain-location details wrong on ChatGPT and Perplexity ([Search Engine Land](https://searchengineland.com/ai-local-visibility-report-2026-468085)). **Fix:** a change checklist: Google, Yelp, Bing, Apple, Facebook, website, schema, voicemail greeting, ChatGPT profile. Re-test in two weeks.

### 17. Switching off Google's automated calls without thinking
Opting out stops Google's AI from phoning for prices and availability, and removes you from those comparisons. **Fix:** leave on if someone, or something, can answer with ranges ([../../ai-x-pet-grooming/ai-receptionist-and-phone/](../../ai-x-pet-grooming/ai-receptionist-and-phone/)).

### 18. Nothing after the recommendation
Being named and then missing the call, replying to a Yelp quote request three days later, or having no booking link. **Fix:** response speed before more visibility ([missed calls and speed to lead](../../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md), [../ai-lead-capture-chat-and-dm/](../ai-lead-capture-chat-and-dm/_overview.md)).

## D. Misreading the data

### 19. Testing once, while logged in
Your own ChatGPT account knows your business and flatters it. One run proves nothing. **Fix:** clean session, memory off, the same [fixed questions](monthly-ai-visibility-test-kit.md) every month, with key ones repeated.

### 20. Asking the assistant how it ranks businesses
"What should I do to rank higher in your answers?" produces a plausible generic list, not a description of how the system works. Models do not have access to their own retrieval logic. **Fix:** study what it cites, not what it says about itself.

### 21. Applying national brand studies to a local shop
The Ahrefs 75,000-brand mentions study and the SOCi chain index are useful direction, not groomer benchmarks. **Fix:** read the caveat column in [numbers-and-revenue-impact.md](numbers-and-revenue-impact.md); trust your own intake data most.

### 22. Expecting GA4 to show the whole effect
Google AI clicks look like ordinary Google traffic, and many people never click at all. **Fix:** the "how did you find us" question.

### 23. Chasing every new surface
New assistants and features launch monthly. Most read the same four place records. **Fix:** keep the records right; test a new surface with your branded question before spending any time on it.

## How to vet an AEO vendor in five questions

1. "Which specific questions will you test, from what location, how many times, and will I see the raw answers?" No clear answer: walk away.
2. "Which listings will you claim or correct, and will the logins be in my name?" They must be yours.
3. "What will you write, and where will the facts come from?" From you, in writing.
4. "Do you guarantee placement?" The honest answer is no.
5. "How do you get reviews?" Anything involving incentives, gating or writing them: walk away.

**Fair pricing guide (unsourced estimates):** one-off set-up covering listings, crawler check, prices page and two specialty pages, $300 to $900. Ongoing tracking and one page a month, $100 to $300. A retainer over $500 a month for a single-location groomer needs a specific explanation.

## Red-flag phrases in a pitch

- "Guaranteed ChatGPT ranking" or "page one of AI"
- "Proprietary LLM submission" or "we index you in the models"
- "llms.txt optimization" as a line item
- "AI-generated reviews" or "review boosting"
- "We'll create 100 location pages"
- A visibility score with no explanation of the questions behind it

## How a groomer makes money with this

- **Save first.** Declining items 1 to 4 typically avoids $500 to $3,000 a year in spend that the evidence does not support (unsourced estimate from typical quotes).
- **Protect the listing.** A Google suspension from a stuffed name or fake reviews can cost weeks of new-client flow. At 15 new clients a month and $300 of first-year revenue each, one lost month is about $4,500 of revenue, or $1,900 of contribution for a commission salon.
- **Fix neglect before buying anything:** items 13 to 18 are free and are where most independents lose recommendations.
- **Use the five vendor questions** on any agency, including one you already pay.
- **Measure with your own intake data,** so no vendor's dashboard is the only evidence that their work is paying.
