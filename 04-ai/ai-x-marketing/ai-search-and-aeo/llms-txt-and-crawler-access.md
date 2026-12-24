---
title: llms.txt and AI crawler access - what to allow, what to skip
domain: ai
type: ai-search-and-aeo
angle: llms-txt-and-crawler-access
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, aeo-audit-checklist.md, content-and-schema-for-llms.md, tracking-ai-visibility.md, mistakes-and-failure-modes.md, ../ai-for-local-seo/_overview.md, ../../risks-and-compliance/, ../../../06-skills/ai-search-optimization/cluster--llms-txt-generators.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# llms.txt and AI crawler access

Two technical questions come up in every AEO sales pitch a groomer hears:

1. "Do you have an llms.txt file?" Short answer: optional, and there is no evidence it helps.
2. "Can AI crawlers read your site?" Short answer: this one matters, takes ten minutes to check, and is sometimes silently broken by a site builder or security setting.

## Part 1. Crawler access

### The bots that matter to a local business

AI companies run different bots for different jobs. Blocking the wrong one removes you from answers; blocking the right one only keeps your text out of model training.

| Bot (robots.txt name) | Owner | Job | If you block it |
|---|---|---|---|
| `OAI-SearchBot` | OpenAI | Builds the index ChatGPT search answers from | Your site is not shown in ChatGPT search answers (OpenAI docs) |
| `GPTBot` | OpenAI | Collects pages for model training | No effect on search answers |
| `ChatGPT-User` | OpenAI | Fetches a page when a user's chat needs it | OpenAI says robots.txt may not apply to user-triggered fetches |
| `PerplexityBot` | Perplexity | Search index | Not surfaced in Perplexity results |
| `Perplexity-User` | Perplexity | User-triggered fetch | Generally ignores robots.txt, per Perplexity |
| `Googlebot` | Google | Search, AI Overviews, AI Mode | You vanish from Google. Never block. |
| `Google-Extended` | Google | A control token (not a separate bot) for Gemini training and grounding in the Gemini apps; does not affect Search | Possibly less visible in the Gemini app; Search unaffected |
| `Bingbot` | Microsoft | Bing and Copilot | You vanish from Bing and Copilot |
| `Applebot` | Apple | Siri and Spotlight | Less visible to Siri |
| `Applebot-Extended` | Apple | Control token for Apple's AI training only | No effect on Siri or Spotlight |
| `ClaudeBot`, `Claude-SearchBot`, `Claude-User` | Anthropic | Training, search, user fetch | Not surfaced in Claude's search answers if the search bot is blocked |

Sources: [OpenAI's crawler documentation](https://developers.openai.com/api/docs/bots), which also notes a robots.txt change takes about 24 hours to reach ChatGPT search, and [Search Engine Journal's maintained list of AI user agents](https://www.searchenginejournal.com/ai-crawler-user-agents-list/) for the others. Vendors change these names; re-check yearly. The three Anthropic bot names are from general knowledge and were not re-verified for this file.

### Recommended setting for a groomer

A grooming website has nothing to protect and everything to gain from being read. A price list is not intellectual property. Allow everything.

The simplest correct robots.txt:

```
User-agent: *
Allow: /

Sitemap: https://[YOURSITE].com/sitemap.xml
```

If you prefer to keep your text and photos out of model training while staying in AI search answers (a reasonable choice for a groomer with original photography):

```
User-agent: GPTBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: Applebot-Extended
Disallow: /

User-agent: *
Allow: /

Sitemap: https://[YOURSITE].com/sitemap.xml
```

Note the trade-off in the second version: blocking `Google-Extended` may reduce grounding in the Gemini app. If in doubt, use the first.

### Ten-minute access check

1. **Read your robots.txt.** Open `https://[YOURSITE].com/robots.txt` in a browser. Look for any `Disallow: /` under the bot names in the table, or under `User-agent: *`.
2. **Check your site builder's AI switch.**
   - **Wix:** the Robots.txt Editor has an "Allow AI training crawlers" toggle, on by default, and lets you block individual AI crawlers ([Wix Help](https://support.wix.com/en/article/blocking-ai-crawlers-from-your-site)). Make sure nobody blocked the search bots.
   - **Squarespace:** Settings > Crawlers has an "Artificial Intelligence Crawlers" option (per third-party guides; the path was not re-verified on Squarespace's own help pages). Leave AI crawlers allowed.
   - **WordPress:** check your SEO or security plugin for an "AI bots" setting. GoDaddy's builder: not verified.
3. **Check Cloudflare if you use it** (many hosts and some builders put it in front of your site). Since July 1, 2025, new Cloudflare sites block known AI crawlers by default ([MIT Technology Review](https://www.technologyreview.com/2025/07/01/1119498/cloudflare-will-now-by-default-block-ai-bots-from-crawling-its-clients-websites/), [Cloudflare blog](https://blog.cloudflare.com/content-independence-day-ai-options/)). A further default change for new sites was announced for September 15, 2026 (allow search crawling, restrict training and agents on ad-supported pages); whether it took effect as described is not verified. In the Cloudflare dashboard look under Security > Bots for the AI crawler setting.
4. **Test what a bot sees.** Right-click your home page > View Page Source. Search for your phone number, a price and the word "groom". If they are missing from the source, your content is drawn by JavaScript and some AI fetchers will see an empty page. Ask your builder's support how to make content server-rendered, or move key facts into plain text blocks.
5. **Ask the assistants.** In ChatGPT with search on: "Open [yoursite.com] and tell me the price of a full groom for a 50 lb doodle." If it says it cannot access the site, or guesses, something is blocked or the price is not in text. Repeat in Perplexity and Gemini.
6. **Look at the evidence.** Bing Webmaster Tools' AI Performance report and Google Search Console show whether your pages are being used (see [tracking-ai-visibility.md](tracking-ai-visibility.md)).

### Things that block bots without you knowing

- A "coming soon" or password page left on after a redesign.
- A security plugin's "block bad bots" list that includes AI search bots.
- A booking widget in an iframe: the booking system's content is invisible to a crawler reading your page. Keep services and prices in your own page text as well.
- Menus of services as a JPG or PDF.
- A link-in-bio page as the only "website". Those pages carry almost no text.

## Part 2. llms.txt

### What it is

A plain text file at `yoursite.com/llms.txt`, proposed in 2024, that gives AI tools a short Markdown summary of a site and links to its important pages. It is a proposal, not a standard any major engine has committed to.

### What the evidence says (as of December 2026)

- Ahrefs examined about 137,000 domains: of roughly 38,000 with a valid llms.txt, 97% received zero requests for it in May 2026. The bots that did fetch it were mostly coding tools ([Ahrefs](https://ahrefs.com/blog/llmstxt-study/)).
- Otterly logged 84 llms.txt requests out of more than 62,100 AI bot visits in 90 days, about 0.1%; SE Ranking's look at roughly 300,000 domains found no clear effect on citations ([Optimizely's review of the studies](https://www.optimizely.com/field-notes/articles/does-llms-txt-work/)).
- Google lists llms.txt among things not needed for AI Overviews and AI Mode, and has said Search does not use machine-readable AI files ([Search Engine Land](https://searchengineland.com/does-llms-txt-matter-467740), [Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).

**Verdict:** skip it, or spend 15 minutes and forget it. Do not pay for it. Anyone selling "llms.txt optimization" to a grooming salon as a visibility service is selling something the measured evidence does not support.

### If you want one anyway (15 minutes)

It does no harm, and a fact-sheet file is handy for your own use (paste it into any assistant when drafting copy).

```
# [BUSINESS NAME]

> [BUSINESS NAME] is a [dog and cat] grooming [salon / mobile service] in
> [CITY, ST], serving [TOWNS]. Specialties: [doodles, double coats, cats,
> seniors]. Open [DAYS, HOURS]. Book at [URL] or call [PHONE].

## Key pages
- [Prices](https://[YOURSITE].com/prices): price ranges by size and coat
- [Doodle grooming](https://[YOURSITE].com/doodle-grooming)
- [Cat grooming](https://[YOURSITE].com/cat-grooming)
- [FAQ](https://[YOURSITE].com/faq): vaccines, matting, timing, policies
- [Service area](https://[YOURSITE].com/service-area)

## Facts
- Sizes accepted: [ ]
- Vaccines required: [ ]
- Typical lead time: [ ] weeks
- Cancellation policy: [ ]
```

Upload it to the root of the site. Many site builders do not allow files at the root; if yours does not, drop the idea.

## What matters more than either file

1. A sitemap submitted in Google Search Console and Bing Webmaster Tools.
2. Fast, text-based pages that load without scripts.
3. The place records (Google, Yelp, Bing, Apple). For most local questions the engine never visits your website at all; it reads the listing. See [how-each-engine-sources-local-answers.md](how-each-engine-sources-local-answers.md).

Generators for the file are reviewed in [llms.txt generators](../../../06-skills/ai-search-optimization/cluster--llms-txt-generators.md).

## How a groomer makes money with this

- **Run the ten-minute check today.** If a blocked bot or image-only price list is found, fixing it is the cheapest visibility gain available: $0 and under an hour.
- **Refuse upsells for llms.txt and "AI crawler packages".** Typical asks run $200 to $1,500 (unsourced estimate from agency pitches); the measured benefit is nil. Redirect that budget to photography and a prices page.
- **Re-check after every redesign or platform move.** Access breaks at exactly those moments, and nothing alerts you. Add it to the launch checklist.
- **Keep services and prices in your own page text** even if you use a booking widget, so the price an assistant quotes is yours and current.
