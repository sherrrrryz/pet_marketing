---
title: How Assistants Pick Local Businesses — Confirmed, Measured and Rumored
domain: marketing
type: ai-search-visibility
angle: how-assistants-pick-local-businesses
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, data-sources-and-listings-that-feed-ai.md, benchmarks.md, fix-list-by-finding.md, ../local-seo-google-business-profile/local-ranking-factors.md, ../local-seo-google-business-profile/gbp-posts-photos-qa.md, ../local-listings-marketplaces-directories/yelp.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/ranking-signals-and-citations.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# How Assistants Pick Local Businesses

No platform publishes a selection formula. What exists is (a) platform documentation of the inputs, (b) outside studies or news reports, and (c) practitioner theories. This file keeps them apart, with the date of each claim. Pages were opened on December 24, 2026 unless marked otherwise. A longer engine-by-engine data map is in [`04-ai`](../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md); this file is the decision-level summary.

## At a glance

| Surface | What the platform documents for local answers | Strength of evidence |
|---|---|---|
| AI Overviews, AI Mode | Search index and core ranking; Google Business Profile can help visibility | Documented |
| Ask Maps | Maps place data and contributor reviews | Documented (March 2026) |
| ChatGPT search | Unnamed search partners, approximate location, your site if `OAI-SearchBot` may crawl it; Yelp for some restaurants | Documented; Yelp says its reviews now feed "relevant categories" (August 2026) |
| Perplexity | Licensed Yelp data | Reported (March 2024); no current Perplexity document found |
| Copilot | Bing asks local businesses to register with Bing Places | Documented as advice (February 2026); selection not explained |
| Siri | Apple Business shapes how a business appears | Reported (April 2026); review source not documented |
| Alexa+ | Yelp and Angi for home services, Square for beauty | Announced (December 2025); launch not confirmed |

## Surface by surface

### Google AI Overviews and AI Mode

- **Documented:** Both run on Google's core ranking and quality systems and retrieve from the ordinary Search index. A page must be indexed and snippet-eligible. Google says Business Profiles can help products and services be visible in AI responses. No special file, markup or rewriting is needed ([Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), opened Dec 2026). The site must also be included under Search Console's "Search generative AI" setting, which is on by default and reached all sites by August 31, 2026 ([Google](https://support.google.com/webmasters/answer/16908024?hl=en)).
- **Measured:** AI Overviews overlapped 85% with the Google Maps top 20, AI Mode 73% ([Local Falcon, Nov 2026](https://www.localfalcon.com/research/the-state-of-local-ai-search-report)). Yet a tracked business was named in 66% of Maps searches and only 38% of AI Overviews and 32% of AI Mode answers, because the list is shorter ([BrightLocal, Nov 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)). AI Mode and AI Overviews shared only 29% of the businesses they named for the same prompt (same BrightLocal study).
- **Speculation:** that Overviews favor businesses with city-specific pages or "best of" list placements. Plausible, observed in small samples, unconfirmed.

### Ask Maps and the Gemini app

- **Documented:** Ask Maps draws on more than 300 million places and reviews from more than 500 million contributors, and personalizes using places the user has searched or saved ([Google, March 12, 2026](https://blog.google/products-and-platforms/products/maps/ask-maps-immersive-navigation/)). Since November 16, 2026 it can also find appointments, with pet care among the named categories, and call businesses, US first ([Google](https://blog.google/products-and-platforms/products/maps/ask-maps-holiday-travel-features-2026/)); see [AI-placed calls](../../04-ai/ai-x-marketing/ai-search-and-aeo/inbound-calls-from-ai-agents.md). It replaced the old Q&A feature on profiles; see [gbp-posts-photos-qa.md](../local-seo-google-business-profile/gbp-posts-photos-qa.md).
- **Measured:** Gemini overlapped only 40% with the Maps top 20, named the most businesses per answer (6.5) and cited the business's own website in 73% of its sources (Local Falcon, Nov 2026). The cause of the low overlap is unknown; Local Falcon says so itself.
- **Speculation:** that Ask Maps weights review text over star rating, or rewards review recency. Vendors assert this (for example in [Search Engine Land's practitioner piece](https://searchengineland.com/google-ask-maps-make-your-business-easier-to-recommend-496672), per search summary, page not opened); Google has not said.

### ChatGPT

- **Documented:** OpenAI's crawler page says the OAI-SearchBot crawler controls whether a site can appear in ChatGPT search, separately from the GPTBot training crawler ([OpenAI](https://developers.openai.com/api/docs/bots)). Its search help page says it rewrites questions, may send them to search partners, can estimate location from the IP address, and ranks results by relevance, recency and intent; it names OpenTable, Resy or Yelp for restaurants and names no source for services such as grooming ([OpenAI Help](https://help.openai.com/en/articles/9237897-chatgpt-search)).
- **Documented by Yelp, not OpenAI:** Yelp's CEO said on the August 6, 2026 earnings call that its ratings and reviews had recently begun powering ChatGPT's local experience "in relevant categories", with Request a Quote still to come ([transcript](https://www.webull.com/news/15397963795538944)). Whether pet services are a relevant category was not stated.
- **Business Hub (documented, beta since November 2026):** you can claim an existing listing, and after an identity check edit it and see mentions. OpenAI says a claim does not guarantee more visibility or control over recommendations ([OpenAI Help](https://help.openai.com/en/articles/20001635-businesses-in-chatgpt)). [BrightLocal](https://www.brightlocal.com/learn/chatgpt-business-hub/) predicts it will affect recommendations; that is its opinion, and it found no details yet for service-area businesses (November 11, 2026).
- **Measured:** 70% overlap with the Maps top 20; 3.7 to 4.1 businesses per answer (Local Falcon, BrightLocal). Yelp was cited in 80% of ChatGPT answers in BrightLocal's data ([Nov 2026](https://www.brightlocal.com/resources/ai-directory-sources/)). Studies conflict on older directories: Local Falcon saw Yellow Pages in 90% of ChatGPT scans, while BrightLocal counted it in about 0.4% of ChatGPT citations, at 174 of roughly 1,355 locations. Do not build a plan on either figure. Its picks spread wider geographically: 90% of results fell within about 287 km against roughly 38-64 km for Google's surfaces (BrightLocal).
- **Speculation:** that ChatGPT's web results come mostly from Bing; that "60-70% of ChatGPT local data comes from Foursquare". The Foursquare figure was repeated by [BrightLocal in 2025](https://brightlocal.com/blog/ai-search-using-listings-sources) with a hedge, and a later practitioner test of 2,880 prompts reportedly found no Foursquare citations at all (per search summary of a Steady Demand critique, page not opened). Unproven either way.

### Perplexity

- **Reported:** Perplexity has licensed Yelp business content (ratings, descriptions, photos) since 2024 ([Maginative, March 12, 2024](https://www.maginative.com/article/perplexity-enhances-ai-search-engine-with-direct-yelp-data-integration/)). This is a news report; no current Perplexity page confirming it was found.
- **Measured:** SOCi's 2026 index had Perplexity recommending 7.4% of chain locations, between ChatGPT's 1.2% and Gemini's 11% (per search summary of [Search Engine Land](https://searchengineland.com/ai-local-visibility-report-2026-468085), page not opened).

### Microsoft Copilot

- **Documented:** Microsoft relaunched Bing Places for Business in October 2025 with a better import from Google Business Profile and said deeper Copilot integration was planned ([Bing blog, Oct 3, 2025](https://blogs.bing.com/search/October-2025/Introducing-the-New-Bing-Places-for-Business-Built-for-Business-Owners,-Powered-by-Research)). On February 10, 2026 Bing told local businesses to register with Bing Places so that address, hours and contact details can be included in AI answers to location questions, and launched a report of Copilot citations ([Bing Webmaster blog](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)).
- **Speculation:** how Copilot orders local picks. No Microsoft document explains it.

### Siri and Apple

- **Documented:** Apple Business replaced Apple Business Connect on April 14, 2026; claimed locations and place-card data migrated automatically ([Apple, March 24, 2026](https://www.apple.com/newsroom/2026/03/introducing-apple-business-a-new-all-in-one-platform-for-businesses-of-all-sizes/)). Businesses can manage how their brand and locations appear in Maps, Siri, Safari and Spotlight ([MacRumors, April 14, 2026](https://www.macrumors.com/2026/04/14/apple-business-platform-launches/)). The rebuilt Siri arrived with iOS 27, which was rolling out in mid-September 2026 ([TechCrunch](https://techcrunch.com/2026/09/14/with-ios-27-im-actually-using-siri-again/)).
- **Not established:** which review source the new Siri uses for local recommendations. No Apple document or opened press report names it. Yelp's CEO called Apple a long-standing partner on the August 2026 call, so Yelp content on Apple Maps cards is a reasonable expectation, not a confirmed Siri input.

### Alexa+

- **Announced:** on December 23, 2025 Amazon said Yelp, Angi, Square and Expedia would arrive during 2026: Yelp and Angi for home services such as plumbing and cleaning, Square for beauty and wellness bookings ([About Amazon](https://www.aboutamazon.com/news/devices/alexa-plus-voice-booking-integrations)). Pet care was not listed.
- **Not established:** whether pet grooming is covered, or whether the Yelp and Angi pieces are live. No launch notice was found in December 2026. Lowest priority.

## What correlates with being named (measured, all platforms)

From Local Falcon's 216,000 searches (correlation, not cause; grooming not among the 48 queries, veterinarians were). The report is dated November 26, 2026, yet lists searches run on December 15, so it appears to have been updated after publication:

| Profile trait | Share of small businesses recommended by at least one AI tool |
|---|---|
| No reviews | 8.3% |
| 1-9 reviews | 17.2% |
| 10-49 reviews | 29.4% |
| 100-249 reviews | 43.8% |
| 1,000+ reviews | 57.2% |
| Rating under 4.0 | 25.4% |
| Rating 4.5-4.9 | 42.8% |
| Rating exactly 5.0 | 29.3% (mostly profiles with few reviews) |
| Website on Google profile | 37.6% |
| No website on profile | 16.8% |

Distance showed no consistent effect in that study, while BrightLocal found 53-59% of AI picks within 5 km and 72-78% within 10 km of the searcher. Storefronts were mentioned slightly more often than service-area businesses (33.6% against 29.4%, BrightLocal).

Expert opinion adds two things to test: in Whitespark's 2026 Local Search Ranking Factors survey of 47 practitioners (published November 2025), the top-scored AI visibility factors were presence on expert-curated "best of" lists, a dedicated page for each service, and prominence on relevant industry sites ([Whitespark](https://whitespark.ca/local-search-ranking-factors/)). Secondary write-ups give group weights of 24% on-page, 16% reviews, 13% citations and 12% Google profile (search summary only; the report shows them in a chart image). These are estimates by experts, not measurements.

## A working model

Until platforms say more, assume an assistant does this:

1. Works out what the person wants (service, constraint, place).
2. Pulls a candidate set from a place database or web search.
3. Looks for written evidence that each candidate fits the constraint.
4. Drops candidates with weak or contradictory evidence (few reviews, low rating, conflicting hours).
5. Writes three to six names with a reason each.

Each step is something you can supply evidence for. When a check shows a gap, use [fix-list-by-finding.md](fix-list-by-finding.md).

## How a groomer makes money with this

- Put a website link on your Google profile today if it is missing; 37.6% of small businesses with a website link were named by at least one AI tool, against 16.8% without.
- Aim for a 4.5+ rating with steady new reviews; treat a perfect 5.0 on 12 reviews as weaker than 4.8 on 150.
- Claim your Yelp and Bing listings, because BrightLocal found ChatGPT rarely uses Google profiles and leans on Yelp and Bing.
- Try claiming your profile at ChatGPT's Business Hub (free); new listings may face a waitlist, and OpenAI promises no placement gain, but it lets you correct details and see mention counts.
- Ignore any pitch that claims to know "the algorithm" for an AI assistant. Nobody outside the platforms does.
