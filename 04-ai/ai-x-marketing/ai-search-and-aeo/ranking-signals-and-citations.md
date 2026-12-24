---
title: What drives AI recommendations of local businesses - evidence versus speculation
domain: ai
type: ai-search-and-aeo
angle: ranking-signals-and-citations
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, how-each-engine-sources-local-answers.md, aeo-audit-checklist.md, content-and-schema-for-llms.md, numbers-and-revenue-impact.md, ../ai-review-management/_overview.md, ../ai-for-local-seo/_overview.md, ../../../01-marketing/reviews-reputation/review-request-system.md, ../../../03-pet-marketing/reviews-and-reputation/]
sourcing: web-researched
last_updated: 2026-12-24
---

# What drives AI recommendations: evidence versus speculation

No AI company publishes its recipe for picking a local business. Everything known comes from three kinds of evidence, in descending order of strength:

1. **Platform statements** (Google, OpenAI, Microsoft documentation).
2. **Measurement studies** that run thousands of queries and count who shows up and which pages get cited. These show association, not cause.
3. **Expert surveys and vendor opinion.** Useful for direction, weakest as proof.

This file sorts the common claims into those tiers so a groomer can spend time on the things with real support.

## Tier 1: supported by platform statements or repeated measurement

### 1. Being in the right place record, with correct facts
An engine cannot recommend a business it cannot resolve to a place. SOCi's 2026 Local Visibility Index (350,000+ locations of 2,751 multi-location brands) found profile details were only about 68% accurate on ChatGPT and Perplexity, against essentially complete on Gemini, which reads Google Maps ([Search Engine Land](https://searchengineland.com/ai-local-visibility-report-2026-468085)). Wrong hours or a dead phone number is the most basic way to lose a recommendation, or to win it and lose the booking.

### 2. Reviews: rating, count, recency and what the text says
- Locations ChatGPT recommended in the SOCi index averaged 4.3 stars; Perplexity 4.1; Gemini 3.9 ([Search Engine Land](https://searchengineland.com/ai-local-visibility-report-2026-468085)). ChatGPT was the pickiest and recommended only 1.2% of locations, against 11% for Gemini and 7.4% for Perplexity; the same brands were in Google's 3-pack 35.9% of the time. These are chain locations, not independents.
- Local Falcon's late-2026 study (216,000 searches, 100 US cities) gives the clearest picture for small businesses: those with 1,000+ reviews were recommended by AI 57.2% of the time against 8.3% with none, rising at every tier; a 4.5 to 4.9 rating was recommended 42.8% of the time against 25.4% under 4.0. A perfect 5.0 did worse (29.3%) than 4.8 to 4.9 (45.5%), mostly because many 5.0 profiles have fewer than 10 reviews ([Local Falcon](https://www.localfalcon.com/research/the-state-of-local-ai-search-report)). These are associations, and grooming was not among the categories.
- In the Local SEO Data study, businesses that appeared only in AI Mode had 49% more reviews at the median than businesses that appeared only in the local pack in consumer categories (the pattern reversed for lawyers and medical specialists) ([PRWeb](https://www.prweb.com/releases/local-seo-data-study-finds-28-5-of-local-pack-businesses-are-invisible-in-google-ai-mode-302796340.html)).
- Ask Maps is documented to build its answers from contributor reviews ([Search Engine Journal](https://www.searchenginejournal.com/google-maps-launches-ai-conversational-search-with-ask-maps/569585/)).
- Whitespark's 2026 expert survey ranks review recency and velocity above total volume, as summarized by [Reputation.com](https://reputation.com/resources/articles/whitespark-2026-three-insights-every-brand-should-know) (a secondary summary; check the [original report](https://whitespark.ca/local-search-ranking-factors/)).

Review *text* is how an engine answers a specific question. "Best groomer for doodles" can only be matched to you if reviews, your site or your listing say "doodle". This is inference from how retrieval works, backed by Google's statement that Ask Maps synthesizes review content. It is the single most practical lever in this type.

### 3. Your own website, with a page that matches the specific ask
- BrightLocal's November 2024 test of 800 ChatGPT local searches found business websites were 58% of sources, mentions on other sites 27%, directories 15% ([BrightLocal](https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/)).
- Yext's 2025 analysis of 6.8 million citations: 44% first-party websites, 42% listings, about 8% reviews and social ([Yext](https://www.yext.com/blog/ai-citations-86-percent-of-sources-are-brand-managed)). Yext's press release adds that for unbranded, objective queries websites and local pages approached 60% ([Yext release](https://www.yext.com/about/news-media/ai-citations-release); figure taken from a search summary, not checked on the page).
- Local Falcon's 2026 count across ChatGPT, Gemini, AI Overviews and AI Mode: the business's own website was 45.2% of all sources. Small businesses with a website linked on their Google profile were recommended 37.6% of the time against 16.8% without one ([Local Falcon](https://www.localfalcon.com/research/the-state-of-local-ai-search-report)).
- BrightLocal's November 2026 study of about 200,000 localized searches: business websites were 42% of all AI citations ([BrightLocal](https://www.brightlocal.com/research/local-ai-visibility-study/)).
- Yext's Q1 2026 follow-up on 1,800 US locations: when a query names a specific intent, the page about that intent becomes the main cited page; broad queries cite the general location page ([Yext](https://www.yext.com/research/ai-page-citations-specific-intents-need-specific-pages)).
- In Whitespark's 2026 Local Search Ranking Factors survey (47 experts, 187 factors, published November 2025), "dedicated page for each service" is the number two factor for AI search visibility and city or neighborhood relevance of content is number six ([Whitespark](https://whitespark.ca/local-search-ranking-factors/)). The panel gave on-page website signals roughly twice the weight of Google Business Profile signals for AI visibility (about 24% versus 12%), per [Reputation.com's summary](https://reputation.com/resources/articles/whitespark-2026-three-insights-every-brand-should-know) (group percentages not checked against the original chart).

For a groomer this argues for separate, real pages for "doodle grooming", "cat grooming", "senior and anxious dogs", "mobile grooming in [suburb]", each with prices and process. How to write them: [content-and-schema-for-llms.md](content-and-schema-for-llms.md).

### 4. Listings on the directories each engine reads
BrightLocal identified 415 directories used as sources by Google AI Overviews, AI Mode and ChatGPT; across about 1,360 locations Google Business Profile was about 28.5% of all citations and Yelp roughly 9%, with Yelp present in about 80% of ChatGPT answers and BBB, Angi and MapQuest recurring ([BrightLocal, Nov 2026](https://www.brightlocal.com/resources/ai-directory-sources/)). Local Falcon found directories were 42% of ChatGPT's sources, with Yellow Pages in 90% of its ChatGPT scans, Yelp in 25% of AI Overviews scans and Angi in 13% of Gemini scans ([Local Falcon](https://www.localfalcon.com/research/the-state-of-local-ai-search-report)). The studies differ on exact shares (different dates and methods) and agree on the conclusion: website and directory listings must both exist.

### 5. Mentions on other sites
Ahrefs' study of 75,000 brands found the strongest correlate of appearing in AI Overviews was the number of web mentions of the brand (correlation 0.664), far above backlinks (0.218) ([Ahrefs](https://ahrefs.com/blog/ai-overview-brand-correlation/)). That study is about brands in general, not local shops. The local translation is "best groomers in [city]" list articles, the local paper, rescue and shelter partner pages, vet referral pages, the chamber of commerce. Whitespark's panel ranked presence on expert-curated "best of" lists as the number one AI visibility factor, with prominence on industry-relevant sites third and quality of unstructured mentions (news, blogs, associations) fourth ([Whitespark](https://whitespark.ca/local-search-ranking-factors/)). That is expert opinion; in Local Falcon's measured source mix, "best X in city" list sites were only 2.3% of sources, so do not over-invest.

### 6. Location and service area
All major models filter by the user's location first ([Yext](https://www.yext.com/research/article/ai-citations-user-locations-query-context)). A May 2025 Local Falcon whitepaper found AI Overviews weigh proximity less than the classic local pack does ([Local Falcon](https://localfalcon.com/blog/whitepaper-studies-the-impact-of-google-ai-overviews-on-local-business-search-visibility)). Local Falcon's 2026 data agrees: within its two-mile test radius, small businesses under half a mile away were recommended 32.0% of the time and those one to three miles away 33.1% ([Local Falcon](https://www.localfalcon.com/research/the-state-of-local-ai-search-report)). Practical reading: you still need to be clearly "in" the town or suburb asked about, in text on your site and listings, but a stronger shop a little farther away can beat the closest one.

### 7. Ranking well in Google Maps
The AI surfaces are not independent of ordinary local ranking. In Local Falcon's data, a small business at number one in Google Maps was recommended by at least one AI tool 79.9% of the time; number two 69.2%; number three 60.6%; positions four to ten 39.0%; eleven to twenty 20.2%. Profiles with four or more categories were recommended 43.8% of the time against 28.0% with one, a gap that vanished for businesses with 500+ reviews ([Local Falcon](https://www.localfalcon.com/research/the-state-of-local-ai-search-report)). Standard local SEO remains the base layer; it is covered in [../ai-for-local-seo/](../ai-for-local-seo/_overview.md).

## Tier 2: plausible, with mixed or thin evidence

| Claim | What the evidence says |
|---|---|
| Schema markup gets you cited | Google states structured data is not required for its AI features ([Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)). Ahrefs tracked 1,885 pages that added JSON-LD against 4,000 controls and saw no citation lift on any platform ([Ahrefs, May 2026](https://ahrefs.com/blog/schema-ai-citations/)). All tested pages were already being cited, so it says nothing about invisible pages. Schema is still worth 30 minutes for accuracy of name, address, hours. See [content-and-schema-for-llms.md](content-and-schema-for-llms.md). |
| Social profiles help | Whitespark's panel gave social signals about 9% of AI weight (secondary summary). A small BrightLocal test saw Instagram cited by AI Mode and Perplexity, and YouTube by Gemini and Perplexity ([BrightLocal, Oct 2025](https://www.brightlocal.com/blog/ai-search-using-listings-sources)); Local Falcon measured social and forums at 0.9% of sources. Thin. A groomer's Instagram is before-and-after proof; keep the bio's name, city and services in plain text. |
| Reddit threads drive picks | About 2% of local citations in Yext's data; falling in 2026 per [Conductor](https://www.conductor.com/academy/reddit-ai-citation-decline/). Low priority. |
| Fresh content ranks better | Commonly asserted; no local-specific measurement found. Keep prices and hours current because stale facts cost bookings, not because of a freshness bonus. |
| Claiming a ChatGPT profile lifts visibility | OpenAI says it does not guarantee placement ([LocaliQ](https://localiq.com/blog/businesses-in-chatgpt/)). Worth it for accuracy and the free insights. |

## Tier 3: speculation or debunked

- **llms.txt improves visibility.** Ahrefs found 97% of valid llms.txt files received zero requests in a month, and Google lists it as not needed ([Ahrefs](https://ahrefs.com/blog/llmstxt-study/), [Search Engine Land](https://searchengineland.com/does-llms-txt-matter-467740)). Details in [llms-txt-and-crawler-access.md](llms-txt-and-crawler-access.md).
- **"Write for AI" tricks:** chunking text into tiny blocks, stuffing question headings, hidden text addressed to chatbots. Google's guide says most suggested hacks are not effective or not how Search works ([Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).
- **Paying a service for "guaranteed ChatGPT ranking".** No one can guarantee it. Answers vary run to run and by user; the Local SEO Data study saw AI Mode results shift day to day.
- **A single "AI ranking position".** There is no stable position 1. The useful measure is how often you are named across repeated runs (see [tracking-ai-visibility.md](tracking-ai-visibility.md)).

## How the engines differ in taste

| | Leans on | Evidence |
|---|---|---|
| Gemini / Google AI | Google place data and reviews; business websites (73% of Gemini's sources, 53% of AI Overviews') | [Local Falcon](https://www.localfalcon.com/research/the-state-of-local-ai-search-report), [Yext](https://www.yext.com/blog/ai-citations-86-percent-of-sources-are-brand-managed) |
| ChatGPT | Directories (42% of sources): Yelp, Yellow Pages; high rating bar | Local Falcon, [BrightLocal](https://www.brightlocal.com/resources/ai-directory-sources/), SOCi |
| Perplexity | Yelp first, then a spread of directories | [BrightLocal, Oct 2025](https://www.brightlocal.com/blog/ai-search-using-listings-sources) |

The engines also disagree with each other and with Google Maps. BrightLocal found a tracked business named in 66% of Google Maps searches but only 32% to 38% of AI answers (AI Overviews 38%, ChatGPT 33%, AI Mode 32%) ([BrightLocal](https://www.brightlocal.com/research/local-ai-visibility-study/)). Local Falcon found 63.9% of businesses in Google Maps' top 20 were recommended by no AI tool at all. Ranking well on Maps helps a great deal and is not sufficient.

## A working model (interpretation, not a published algorithm)

Think of an AI recommendation as four gates in a row:

1. **Found:** a place record exists on the source that engine uses.
2. **Matched:** some text (review, page, listing attribute) says you do the specific thing asked for, in the place asked about.
3. **Trusted:** rating in the 4.5 to 4.9 band with a real review count and recent reviews, and the facts agree across sources.
4. **Corroborated:** at least one or two other sites say the same thing.

Most independent groomers fail gate 2. They have good ratings and no text anywhere that says "cats", "doodles", "hand scissoring", "fear free", "cage free" or "senior dogs".

## How a groomer makes money with this

- **Fix gate 2 first.** List the 6 to 10 specific things you want to be chosen for. For each, make sure the phrase appears on a page of your site, and in your Google and Yelp service lists.
- **Make the job easy to describe, then ask an open question.** Tell the owner what you did for Teddy's coat, then: "An honest review helps other owners decide." Google bars asking for specific content, gating by satisfaction and any incentive ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)). More in [reviews-as-ai-search-input.md](../ai-review-management/reviews-as-ai-search-input.md).
- **Hold a 4.5+ average and add Google reviews every month.** Do not ask for Yelp reviews. Two to four new reviews a month beats forty in one week and none after.
- **Earn three local mentions this quarter:** a rescue you donate grooms to, a vet or trainer referral page, and one "best groomers in [city]" list (pitch the author with your specialty and photos).
- **Skip** llms.txt services, "AI ranking guarantees" and schema-only packages. Put that money into photos and a page per specialty.
