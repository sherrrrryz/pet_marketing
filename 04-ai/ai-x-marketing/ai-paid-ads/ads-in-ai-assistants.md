---
title: Ads Inside AI Assistants — ChatGPT, Google AI Overviews and AI Mode, Copilot, Perplexity: What a Local Groomer Can and Cannot Buy
domain: ai
type: ai-paid-ads
angle: ads-in-ai-assistants
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, ai-max-and-search-smart-bidding.md, microsoft-ads-and-apple-maps.md, nextdoor-and-yelp-ai-ads.md, numbers-and-benchmarks.md, budget-and-bidding-guardrails.md, ../ai-search-and-aeo/_overview.md, ../ai-search-and-aeo/how-each-engine-sources-local-answers.md, ../ai-search-and-aeo/aeo-audit-checklist.md, ../ai-search-and-aeo/tracking-ai-visibility.md, ../ai-search-and-aeo/llms-txt-and-crawler-access.md, ../../ai-x-pet-grooming/ai-booking-and-scheduling/booking-from-google-and-ai-assistants.md, ../../trends-and-outlook/, ../../../01-marketing/paid-search/fundamentals.md, ../../../03-pet-marketing/paid-ads-for-groomers/fundamentals.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Ads inside AI assistants

Pet owners now ask assistants "who is a good groomer for an anxious doodle near me?" The answer is produced two ways: an unpaid recommendation, which you earn (see [../ai-search-and-aeo/](../ai-search-and-aeo/_overview.md)), and, on some assistants, a labeled ad beside or below it, which you buy. This file covers only the second, as it stood on December 24, 2026.

## Status table

| Assistant | Ads exist? | Can a single-location groomer buy? | How | Minimum | Local targeting |
|---|---|---|---|---|---|
| ChatGPT | Yes, for Free and Go users | Yes, self-serve | OpenAI Ads Manager | $25 a day per campaign | Country always; states, cities, markets and postal codes "where available" |
| Google AI Overviews and AI Mode | Yes | Yes, but not separately | Your normal Search or Performance Max campaign is automatically eligible | Your Search budget | Same as the campaign |
| Microsoft Copilot | Yes | Yes, but not separately | Your normal Microsoft Advertising campaign | Your Microsoft budget | Same as the campaign |
| Perplexity | No longer sold | No | n/a | n/a | n/a |
| Yelp Assistant | Ads run around Yelp search; the assistant recommends from pages and reviews | Via Yelp Ads | See [nextdoor-and-yelp-ai-ads.md](nextdoor-and-yelp-ai-ads.md) | $5 a day | Yelp's |
| Gemini app, Claude, Meta AI chat | No ad product a local business can buy was found | No | n/a | n/a | n/a |

The last row is a statement about what was found, not a guarantee. Not verified against each company's documentation.

## ChatGPT

What OpenAI's own help pages say (fetched Dec 24, 2026):

- Ad testing started in the United States on February 9, 2026. Ads may appear for Free and Go users; Plus, Pro, Business, Enterprise and Edu accounts do not see them. Accounts identified as under 18 do not see ads ([OpenAI Help](https://help.openai.com/en/articles/20001047-ads-and-privacy-controls-in-chatgpt)).
- Ads usually appear below a response, are labeled and are separate from the answer. OpenAI states that ads do not influence ChatGPT's answers, and that ads are not shown in sensitive conversations such as health, mental health and politics (same page).
- Campaigns are built in Ads Manager under **Create > Create campaign**, with three objectives: Views (pay per 1,000 impressions), Clicks (pay per valid click) and Conversions (optimized toward one conversion event, billed per click or per impression; you do not pay per conversion). The objective cannot be changed after creation ([OpenAI Help](https://help.openai.com/en/articles/20001210-creating-campaigns-for-chatgpt-ads)).
- The standard minimum daily budget is 25 USD per campaign (same page).
- Location: you must explicitly include the United States to restrict delivery to it. Below country level you can target states or regions, cities, markets and postal codes "where available", and the page says to search during setup. Some new self-serve accounts can advertise only in their home country at first (same page).

From Semrush's December 1, 2026 guide, attributed there to OpenAI's documentation and Semrush's own test ([Semrush](https://www.semrush.com/blog/run-ads-on-chatgpt/)):

- Ads match the context of the conversation, not keywords. There is no search terms report.
- OpenAI suggests starting click bids at $3 to $5. In Semrush's November test, bids under $3 were flagged as unlikely to deliver.
- Title up to 32 characters, description up to 54, square image at least 256 by 256 pixels.
- Daily spend can reach twice the daily budget.
- Measurement uses an OpenAI pixel or Conversions API plus UTM parameters.
- "Creative enhancement" is on by default and can generate copy.
- Landing pages must not block OpenAI's ad and search crawlers (OAI-AdsBot, OAI-SearchBot). That overlaps with the crawler settings in [llms-txt-and-crawler-access.md](../ai-search-and-aeo/llms-txt-and-crawler-access.md).
- Self-serve opened in May 2026 without the earlier large commitments, and a promotional credit (spend $500, get $500) was shown on the ads site through December 31, 2026. Both are Semrush's reporting, not verified first-hand.

### Does it make sense for a groomer?

Run the numbers before the novelty.

- Minimum: $25 a day × 30.4 = $760 a month for one campaign. That is more than most single-location groomers spend on all ads.
- At a $4 click, $760 buys 190 clicks. If ZIP-level targeting is available for your area, the question is whether 190 Free-plan ChatGPT users within 8 miles of you will be having a conversation about dog grooming this month. No published data answers that. Our expectation is that most small service areas cannot absorb $25 a day of relevant conversations, so the budget either under-delivers or is spent on loosely related chats (unsourced estimate).
- There is no pay-per-lead option, no call tracking built in, and no negative keywords in the usual sense.

**Verdict.** Single salon, mobile or home-based: do not buy ChatGPT ads yet. Spend the same hour on the unpaid side, which is how most local recommendations in ChatGPT are produced. Multi-location groups of roughly 5 or more locations in one metro, already profitable on Google: a one-month test is defensible, with these guardrails:

1. Objective: Clicks, not Conversions (not enough volume for conversion optimization).
2. Budget $25 a day with an end date 30 days out. Write the end date down; daily spend can run to twice the budget.
3. Location: only your postal codes or metro. If the setup screen offers nothing finer than state, stop. Do not run a state-wide campaign for a local service.
4. Landing page: the location finder or booking page, tagged `?utm_source=chatgpt&utm_medium=cpc`.
5. Turn off creative enhancement if the toggle is offered, or read every generated line.
6. Judge on booked new clients from the UTM and the intake question, against the same break-even as every other channel ([revenue-impact.md](revenue-impact.md)).

## Google AI Overviews and AI Mode

From Google's help page ([Google Ads Help](https://support.google.com/google-ads/answer/18826097), fetched Dec 24, 2026):

- Existing Search, Shopping and Performance Max campaigns take part automatically. No new campaign, no separate budget, no extra charge.
- You cannot target AI Overviews or AI Mode on their own, and you cannot opt out of them separately from Search.
- Campaigns using AI Max, broad match or Performance Max can be matched both to the query and to the content of the AI answer. Exact and phrase match keywords are eligible when the query shows direct commercial intent, and are not matched to broader exploratory questions.
- Ads inside AI Overviews and AI Mode run in English in the United States and a short list of other countries (Canada is on it).
- Results are reported in aggregate inside normal campaign and search-terms reports. There is no separate "AI Mode" line.
- The page does not mention Local Services Ads or pay-per-lead campaigns. Whether those units appear inside AI Mode answers is not verified.

What that means for a groomer:

- If you already run the phrase-match Search campaign in [ai-max-and-search-smart-bidding.md](ai-max-and-search-smart-bidding.md), you are already eligible for "book a dog groomer in [city]" type queries inside AI answers. Nothing to switch on.
- You are not eligible for exploratory questions ("how often should a goldendoodle be groomed?") unless you use broad match or AI Max. For a small account that is a reason to answer those questions with content, not a reason to turn on broad match. See [content-and-schema-for-llms.md](../ai-search-and-aeo/content-and-schema-for-llms.md).
- Direct Offers, a format that surfaces a discount inside AI Mode, launched as a pilot in January 2026 according to Google's Marketing Live post ([Google blog](https://blog.google/products/ads-commerce/google-marketing-live-search-ads/)). Secondary reports say it requires AI Max or text customization ([TechWyse](https://www.techwyse.com/news/platform-updates/google-direct-offer-asset-ai-mode-promotions)). It is built for retail shoppers; availability for a local service was not verified. Treat as not available.

## Microsoft Copilot

- No separate product. Secondary sources describe ads in Copilot as generated from existing Microsoft Advertising campaigns, placed below the answer, matched to the whole conversation, with Performance Max the most common route in, and Showroom ads restricted to pilot advertisers ([WebFX](https://www.webfx.com/blog/ppc/copilot-search-ads/); [Search Engine Land](https://searchengineland.com/microsoft-copilot-showroom-ads-dynamic-filters-453019)). Microsoft's help pages could not be read by automated fetch, so this is not verified first-hand.
- A groomer reaches Copilot ads only by running Microsoft Advertising, which is rarely worth it below $1,000 a month of profitable Google Search spend. See [microsoft-ads-and-apple-maps.md](microsoft-ads-and-apple-maps.md).
- The free Bing Places listing matters more. Microsoft has said it plans deeper Bing Places integration with Copilot ([Bing blog, Oct 2025](https://blogs.bing.com/search/October-2025/Introducing-the-New-Bing-Places-for-Business-Built-for-Business-Owners,-Powered-by-Research)).

## Perplexity

Perplexity tested "sponsored follow-up questions" with large brands from late 2024. Trade press reported in 2026 that it stopped testing advertising and was stepping back from ads in favor of subscriptions ([Search Engine Land](https://searchengineland.com/perplexity-stops-testing-advertising-469452); [eMarketer](https://www.emarketer.com/content/perplexity-retreat-ads-marks-split-on-ai-monetization-models), site refused our check). Reports differ on whether the program had fully ended or was winding down through the end of 2026. No primary Perplexity statement was read for this file. Either way there is nothing for a local business to buy. Being cited there is an organic matter.

## What you cannot buy anywhere

- A paid position inside the answer text. Every assistant covered here states or implies that ads are separate from the answer.
- A guarantee of being the recommended groomer.
- Local pay-per-lead placement inside an assistant, as of this date.

Anyone selling "guaranteed placement in ChatGPT answers" is selling either ordinary ads below the answer or organic work with no guarantee. Ask which, in writing.

## The paid and unpaid sides feed each other

| If you do this for ads | It also helps unpaid AI recommendations |
|---|---|
| Keep hours, services and prices exact on Google Business Profile, Bing Places and Apple Business | Assistants read the same listings |
| Publish a clear services and pricing page as the ad landing page | Gives assistants quotable facts |
| Ask every client for an honest Google review (Google bars asking for specific content, so put breed, service and neighborhood on your own pages) | Review text is a main source for "best groomer for X" answers |
| Allow OpenAI's and other AI crawlers on your site | Required for ChatGPT ads and for being read at all |

Detail: [how-each-engine-sources-local-answers.md](../ai-search-and-aeo/how-each-engine-sources-local-answers.md) and [aeo-audit-checklist.md](../ai-search-and-aeo/aeo-audit-checklist.md). To see whether assistants mention you at all, use the monthly check in [tracking-ai-visibility.md](../ai-search-and-aeo/tracking-ai-visibility.md).

## A five-minute monthly check

```
Act as a pet owner in [CITY, STATE] with a [BREED]. Without me naming any
business, answer these three questions as you normally would:
1. Who are good dog groomers near [NEIGHBORHOOD OR ZIP]?
2. Which groomer near [ZIP] is good with anxious dogs?
3. Is there a mobile groomer that comes to [NEIGHBORHOOD]?
Then tell me: which sources did you rely on for each answer, and was
[MY BUSINESS NAME] among the businesses you considered? If not, what
information about it could you not find?
```

Run it in the free versions of ChatGPT, Gemini and Copilot, logged out or in a fresh chat. Note whether an ad appears, whose it is, and whether you are named in the answer. A competitor's ad under an answer that recommends you is not a problem. An answer that never mentions you is, and ads will not fix it.

## How a groomer makes money with this

- Single-location, mobile and home-based groomers: buy nothing new. Your existing Google Search campaign already makes you eligible for ads in AI Overviews and AI Mode on booking-intent queries at no extra cost.
- Put the saved hour and the saved $760 into the unpaid side: listings, reviews, a clear services page.
- Multi-location groups: if Google is profitable and you want a first-mover test, run one 30-day ChatGPT Clicks campaign at the $25 minimum with postal-code targeting and a hard end date, and judge it on booked clients.
- Run the monthly check above. It costs nothing and tells you whether assistants know you exist, which is the larger share of the opportunity.
- Refuse any vendor promising placement inside AI answers.
