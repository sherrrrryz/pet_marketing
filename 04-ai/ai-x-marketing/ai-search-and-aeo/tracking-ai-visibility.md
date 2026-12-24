---
title: Tracking AI visibility - free manual method, tools with dated prices, and the metrics that matter
domain: ai
type: ai-search-and-aeo
angle: tracking-ai-visibility
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, monthly-ai-visibility-test-kit.md, 90-day-aeo-plan.md, aeo-audit-checklist.md, grooming-query-examples.md, numbers-and-revenue-impact.md, prompts-and-templates.md, ../ai-marketing-analytics-and-reporting/_overview.md, ../ai-for-local-seo/_overview.md, ../../tools-landscape/, ../../cost-and-roi/, ../../../06-skills/ai-search-optimization/cluster--ai-visibility-tracker-mcp-servers.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Tracking AI visibility

AI answers are not a ranked list. The same question asked twice can name different businesses, and answers differ by the asker's location and history. The Local SEO Data study saw Google AI Mode results change from one day to the next ([PRWeb](https://www.prweb.com/releases/local-seo-data-study-finds-28-5-of-local-pack-businesses-are-invisible-in-google-ai-mode-302796340.html)). So the right question is not "what position am I" but "out of every 10 times someone asks, how many times am I named, and is what it says correct?"

This file covers the metrics and how to read them, then the free platform dashboards, then paid tools with prices read on the vendors' own pages on December 24, 2026. A fixed monthly question set with a scoring rubric is in [monthly-ai-visibility-test-kit.md](monthly-ai-visibility-test-kit.md).

## The metrics (and the ones to ignore)

| Metric | Definition | Good for a local groomer |
|---|---|---|
| **Mention rate** | Share of test runs in which you are named | Trend matters more than level. Under 20% on your core questions means a gap. |
| **Top-3 rate** | Share of runs where you are among the first three named | The realistic target for your specialty questions |
| **Accuracy** | Are hours, phone, price, services stated correctly? | 100%. Any error is a fix-now item. |
| **Source list** | Which pages the answer cites for you and for competitors | Tells you where to get listed |
| **Competitor share** | Who is named when you are not | Your benchmark set |
| **AI-referred sessions** | Website visits arriving from chatgpt.com, perplexity.ai, copilot.microsoft.com, gemini.google.com | Small numbers; watch the trend |
| **AI-attributed bookings** | New clients who say an AI assistant sent them | The only metric that pays the rent |

Ignore: any single "AI rank", "AI visibility score" with no explanation of how it is computed, and sentiment scores (a local groomer's mentions are too few to score).

## Manual method (free, 45 minutes a month)

Use the [monthly test kit](monthly-ai-visibility-test-kit.md): 15 fixed questions on 5 engines, with the neutral-session rules, scoring and log columns. Do not run a second question set beside it, or the numbers cannot be compared. More question ideas are in [grooming-query-examples.md](grooming-query-examples.md).

After each run, write down three things: any factual error, the competitor named most often, and the source cited most often that does not list you. Pick one fix for the month from those three.

### Reading the results

| Pattern | Likely cause | Fix |
|---|---|---|
| Named on Google's AI, missing on ChatGPT and Perplexity | Weak Yelp and Bing presence | [aeo-audit-checklist.md](aeo-audit-checklist.md) lines 9-14 |
| Named for generic questions, missing for specialty | No text saying you do the specialty | Specialty page plus listing services |
| Named, with wrong hours or phone | Stale directory record | Find the cited source and correct it there |
| Never named; competitors with fewer reviews are | Site blocked or unreadable, or not in the cited "best of" lists | [llms-txt-and-crawler-access.md](llms-txt-and-crawler-access.md); pitch the list authors |
| Results swing wildly run to run | Normal | Average more runs before acting |

## Free platform dashboards

| Dashboard | What it shows | Limits | Source |
|---|---|---|---|
| **Bing Webmaster Tools > AI Performance** | How often your pages are cited in Copilot and Bing AI answers, the queries that triggered them, citations by page; intents, topics and citation share added June 2026 | No click data; cannot split by channel | [Bing blog, Feb 2026](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview), [June 2026 update](https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare) |
| **Google Search Console > Performance > Generative AI** | Impressions in AI Overviews, AI Mode and Discover AI features, by page, country, device, date | Google's announcement describes impressions only, not clicks; rolled out to all sites by Aug 31, 2026; coverage says data starts May 18, 2026; a small site may show little | [Google Search Central blog, June 2026](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) |
| **Businesses in ChatGPT (Business Hub)** | Mentions (for a local business: a listing or identifying link shown), website clicks, grouped discovery topics; 7- or 28-day ranges. No individual prompts; a blank metric does not always mean zero | Beta since Nov 10, 2026; claim must be approved | [OpenAI Help](https://help.openai.com/en/articles/20001635-businesses-in-chatgpt) |
| **Google Business Profile performance** | Calls, direction requests, website clicks, booking clicks | Does not separate AI surfaces from Maps (not verified that any split exists) | - |
| **Google Analytics 4** | Sessions by source | See below | - |

### GA4 in five minutes

1. Reports > Acquisition > Traffic acquisition.
2. Change the primary dimension to "Session source / medium".
3. In the search box type `chatgpt`, then `perplexity`, `copilot`, `gemini`.
4. Note sessions and key events (bookings) for each. Save as a comparison or note monthly.

ChatGPT typically tags outbound links with `utm_source=chatgpt.com`, which makes it the easiest to see (general knowledge; confirm in your own report). Google's AI Overviews and AI Mode clicks arrive as ordinary Google organic traffic and cannot be separated in GA4. Many AI-influenced customers never click at all: they read the answer and call. That is why the intake question below matters more than analytics.

### The intake question

Add one field to the new-client form or the first-call script (form design in [new client intake](../../../01-marketing/booking-funnel/new-client-intake.md)):

```
How did you find us?
[ ] Google search / Maps   [ ] An AI assistant (ChatGPT, Gemini, Siri, etc.)
[ ] Friend or neighbor     [ ] Vet / trainer / rescue
[ ] Drove by               [ ] Instagram / Facebook / Nextdoor   [ ] Other
```

BrightLocal's 2026 consumer survey found 45% of US consumers had used AI tools for local business recommendations, up from 6% a year earlier, and that most AI users cross-check elsewhere before contacting a business ([BrightLocal](https://www.brightlocal.com/research/local-consumer-review-survey/)). People who started with an assistant often finish on Google, so allow two boxes to be ticked.

## Paid tools (prices read on vendor pages, December 24, 2026)

A single-location groomer does not need one. The manual method plus the free dashboards is enough. Paid tools earn their cost for multi-location groups, or an owner who values the hour.

All six prices below were re-checked on the vendors' own pricing or help pages on December 24, 2026. They replace earlier figures in this file that came from comparison articles. Prices exclude tax and change often.

| Tool | What it does for local | Price on the vendor page | Notes |
|---|---|---|---|
| **BrightLocal** (Local AI Visibility Tracker) | Tracks how a location appears in ChatGPT and Google's AI surfaces, next to normal local rank tracking | Per location: Track $41/month, Manage $54, Grow $65; annual billing $369 / $485 / $584 a year (about $31 / $40 / $49 a month). 2 to 5 locations: $62 / $76 / $87 a month. 14-day trial, no card ([BrightLocal pricing](https://www.brightlocal.com/pricing/)) | The AI Visibility Tracker is listed in Track and therefore all three plans; "AI Insights" starts at Manage. No usage cap for the AI tracker is stated. |
| **Local Falcon** | Map-grid scans showing where in town you appear, on Google Maps and on ChatGPT, AI Overviews, AI Mode and Gemini | Starter $24.99/month (7,500 credits), Basic $49.99 (15,150), Pro $99.99 (31,250), Premium $199.99 (63,150); pay-as-you-go $0.05 a credit, never expiring; 100 free credits to start ([Local Falcon pricing](https://www.localfalcon.com/pricing)) | Every platform costs the same credits per grid point, so a 5x5 AI scan is 25 credits ($1.25 pay-as-you-go). Good for mobile groomers who care about specific suburbs. Whether AI scans are in every plan is not stated in the page text. |
| **Otterly.ai** | Runs your prompts daily on several engines and logs mentions and citations | Priced in euros: Lite €29/month (16 prompts, 2,000 credits), Standard €189 (120 prompts), Premium €489 (403 prompts); 15% off annually; free trial ([Otterly pricing](https://otterly.ai/pricing)) | General tool, not local-specific; set the location in the prompt text. Engines consume credits at different rates. |
| **Semrush AI Visibility Toolkit** | Prompt tracking (ChatGPT and Google AI Mode) plus AI-readiness site checks | $99/month: 1 domain, 25 tracked prompts, 1 user; 50 extra prompts $60/month; extra domain or location $99/month; no free trial ([Semrush help](https://www.semrush.com/kb/1493-ai-visibility-toolkit)). Bundled "SEO + AI Search" plans run $199 to $549/month ([Semrush pricing](https://www.semrush.com/pricing/)) | More than a single shop needs. Per-location pricing makes it costly for chains. |
| **Peec AI** | Prompt tracking and share of voice | Starter $95/month (50 prompts, choose 3 engines), Pro $245 (150), Advanced $495 (350); 15% off annually; free trial ([Peec pricing](https://peec.ai/pricing)) | Built for brands and agencies. The page shows a dollar sign without naming the currency. |
| **Ahrefs Brand Radar** | Brand-mention index across AI engines, plus tracking of your own prompts | Brand Radar AI add-on from $199/month on top of an Ahrefs plan (Lite $129, Standard $249, Advanced $449). Own-prompt packages: $50/month for 2,500 checks, $100 for 7,000, $250 for 25,000. Base plans include a few tracked prompts: 5 on Lite, 10 on Standard ([Ahrefs pricing](https://ahrefs.com/pricing)) | A "check" is one prompt on one platform in one location. Built for brands, not single locations. |

**What the manual kit would cost as a tool.** The [15-prompt, 5-engine monthly kit](monthly-ai-visibility-test-kit.md) is 75 checks a month. The cheapest way to automate something similar is Otterly Lite at €29 or BrightLocal Track at $41 a month: $350 to $500 a year to save roughly 9 hours. That is worth it at an owner hourly value above about $45, and only once three months of manual logs have shown which prompts matter. A broader vendor map sits in [../../tools-landscape/](../../tools-landscape/).

**Buying rule:** if the tool cannot tell you which specific questions it asks, from which location, how many times, and show you the raw answers, do not buy it.

## Cadence

| When | Do |
|---|---|
| Weekly (2 min) | Tally the "how did you find us" answers |
| Monthly (45 min) | Run the 15-question kit; check GA4 sources; check Bing AI Performance |
| Quarterly (1 h) | Re-score the [audit checklist](aeo-audit-checklist.md); add a Siri run; try extra questions as a separate set |
| After any change to hours, prices, address, phone | Spot-check 3 questions on each engine two weeks later |

Trackers you can query from an assistant are in [AI visibility tracker connectors](../../../06-skills/ai-search-optimization/cluster--ai-visibility-tracker-mcp-servers.md).

## How a groomer makes money with this

- **Start the intake question today.** It costs nothing and produces the number that matters: new clients per month who credit an AI assistant. Multiply by first-year client value (worked in [numbers-and-revenue-impact.md](numbers-and-revenue-impact.md)) to decide how much time this channel deserves.
- **Treat every factual error as lost bookings.** A wrong phone number in an answer is a customer delivered to nobody. Fix the cited source the same day.
- **Use competitor answers as a to-do list.** If the assistant praises a rival for "transparent pricing" or "great with anxious dogs", that phrase came from somewhere readable. Make sure the equivalent is readable about you.
- **Do not buy a tracker until the manual log has three months of data.** By then you will know which five questions matter, and whether a tool at roughly $25 to $65 a month would save you real time.
