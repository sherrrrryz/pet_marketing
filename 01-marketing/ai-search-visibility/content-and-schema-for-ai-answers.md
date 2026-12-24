---
title: Website Content and Schema for AI Answers
domain: marketing
type: ai-search-visibility
angle: content-and-schema-for-ai-answers
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [service-facts-page.md, data-sources-and-listings-that-feed-ai.md, scripts-and-templates.md, ../website-conversion-optimization/service-and-pricing-pages.md, ../content-marketing/local-seo-content.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/content-and-schema-for-llms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Website Content and Schema for AI Answers

## What Google says (documented, opened December 2026)

[Google's guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) states:

- No `llms.txt`, AI text files or special markup is needed; Google Search does not use them.
- There is no special schema.org markup for AI features; structured data is still fine as normal SEO.
- You do not need to chop content into small chunks or aim for a length.
- Use a Google Business Profile so local details can appear in AI responses.
- Do not create a page for every wording of a question; that can break the scaled-content spam policy ([AI features page](https://developers.google.com/search/docs/appearance/ai-features)).

This covers Google only. Bing's February 2026 advice differs in emphasis: clear headings, tables and FAQ sections, plus a Bing Places listing for local firms ([Bing](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)). Plain headed sections satisfy both.

## Measured

- **Schema:** Ahrefs followed 1,885 pages that added JSON-LD (August 2025 to March 2026) against 4,000 controls. AI Overview citations moved -4.6%, AI Mode +2.4% and ChatGPT +2.2%, the last two indistinguishable from zero. Treated and control pages were already declining, so the study does not show that schema caused the drop ([Ahrefs, May 2026](https://ahrefs.com/blog/schema-ai-citations/)). Caveat: every page already had 100+ citations, so it does not test pages AI systems had not found.
- **llms.txt:** of about 38,000 sites with a valid file, 97% saw no request for it in May 2026, and only about 1% of the requests came from AI retrieval bots ([Ahrefs, June 15, 2026](https://ahrefs.com/blog/llmstxt-study/)). Google Search ignores the file. Status: a proposal some tools read, with no documented local-search benefit.

**Speculation:** that FAQ blocks, "answer-first" paragraphs or tables get quoted more. Sensible for readers, unproven for ranking.

## What to publish

The goal is that any question a prospect might put to an assistant has a plain-text answer on your site, not only inside a photo, PDF or booking widget. A ready-made page is in [service-facts-page.md](service-facts-page.md); these are the sentences that matter most.

| Question asked | What the page must say (hypothetical wording) |
|---|---|
| "Takes large matted dogs?" | "We groom dogs up to 130 lb. Severe matting may need a short clip; we get your yes first, and some mats need a vet first." |
| "Grooms cats?" | "We groom cats on Tuesdays and Wednesdays. We do not sedate." |
| "Good with anxious dogs?" | "Anxious dogs can book a first-of-day slot with breaks; 30 minutes extra, $15." |
| "What does a doodle cost?" | "Doodle full groom: $95 to $160 by size and coat condition." |
| "Comes to my town?" | "Mobile grooming in Apex, Cary and Holly Springs, Monday to Friday." |

State only what is true; "certified" and "fear free" need the actual credential.

## Page set

1. Home: what, where, for whom, phone and booking link.
2. Services and prices, in text.
3. One page per real specialty (doodles, cats, senior or anxious dogs).
4. Mobile operators: one page per main town with something specific to that town, not copies with the name swapped.
5. Policies and FAQ: vaccines, cancellation, matting, duration.
6. About: named groomers, years, training.

## Technical checks

- The page is indexed (check URL Inspection in Search Console) and allows snippets.
- `robots.txt` does not block `OAI-SearchBot` if you want to appear in ChatGPT search; `GPTBot` (training) is a separate choice ([OpenAI bots](https://developers.openai.com/api/docs/bots)). Details: [crawler access](../../04-ai/ai-x-marketing/ai-search-and-aeo/llms-txt-and-crawler-access.md).
- Search Console > Settings > Search generative AI is set to include your site (the default).
- Your web host or security plugin is not blocking AI crawlers by default.
- Add basic LocalBusiness schema only if your site builder does it free. Do not pay for it as an AI fix.

## How a groomer makes money with this

- Write the five-row answer table for your own shop and paste it into an FAQ page this week.
- Put price ranges in text. It also cuts price-shopper calls ([price-shopper handling](../sales-phone-scripts/price-shopper-handling.md)).
- Decline any "AI schema package" or llms.txt fee. Spend that money on photos or review requests.
