---
title: Measuring AI Referrals and Visibility — Metrics
domain: marketing
type: ai-search-visibility
angle: measuring-ai-referrals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [monthly-prompt-check.md, scripts-and-templates.md, revenue-impact.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/ga4-basics.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/tracking-ai-visibility.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Measuring AI Referrals and Visibility

No single tool sees the whole path. Combine four signals.

## 1. Website analytics

GA4 added a default **AI Assistant** channel ([May 13, 2026](https://support.google.com/analytics/answer/9164320)). It covers referrals from tools such as ChatGPT, Gemini, Copilot, DeepSeek and Grok. It **excludes** Google AI Overviews and AI Mode, which count as Organic Search ([Google Analytics Help](https://support.google.com/analytics/answer/9756891)). Visits without a referrer, such as some app clicks, will be missed.

## 2. Platform reports

- **Search Console:** a generative AI performance report shows impressions in AI Overviews and AI Mode by page, country, device and date. It launched June 3, 2026 and reached all sites by August 31; the announcement mentions no click data ([Google](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)).
- **Bing Webmaster Tools:** an AI Performance report shows citations in Copilot and Bing's AI summaries, plus sample phrases the AI searched for (public preview, [February 10, 2026](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)).
- **ChatGPT Business Hub:** mentions, website clicks and topic themes for approved claims, over 7 or 28 days. A blank figure is not necessarily zero ([OpenAI Help](https://help.openai.com/en/articles/20001635-businesses-in-chatgpt)).

## 3. Ask the client

Add "AI assistant (ChatGPT, Gemini, Siri)" to the intake question and ask: "What did you ask it?" Allow two answers: in BrightLocal's September 2026 survey, 43% of people who started on an AI tool then checked Google ([study](https://www.brightlocal.com/research/consumer-search-behavior-channels/)). Form wording: [scripts-and-templates.md](scripts-and-templates.md).

## 4. Manual prompt check

Ten fixed prompts on three assistants, once a month: exact prompts, method and log sheet are in [monthly-prompt-check.md](monthly-prompt-check.md).

## The metrics

| Metric | Definition | Sensible target (author's judgment) |
|---|---|---|
| Mention rate | Answers naming you / 24 unbranded answers a month | Upward over 3 months |
| Wrong facts | Count of WRONG-FACT and CONFUSED codes | 0 |
| Listing consistency | Records matching the fact sheet / records claimed | 100% |
| New reviews, rating | Per month | Steady; 4.5+ |
| AI referral sessions and bookings | GA4 channel | Trend only |
| AI-sourced new clients | Intake answers per month | Feeds [revenue-impact.md](revenue-impact.md) |

A move from 7 to 10 mentions out of 24 is within noise. Judge on three-month blocks ([testing benchmarks](../experimentation-testing/benchmarks.md)).

## Caveats

- "AI-sourced" intake answers undercount and overcount: people use several sources and remember the last.
- A client who found you through AI and then searched your name shows as branded search.
- Small sites may see a little more AI traffic than average: in Ahrefs' February 2025 study, 0.56% of visitors on sites under 1,000 monthly visitors, against 0.17% overall ([Ahrefs](https://ahrefs.com/blog/ai-traffic-study)). For a site with 600 visitors a month, that is about three people. Do not expect a chart.
- Watch total new clients and calls too; a channel that only shifts labels earns nothing.

## How a groomer makes money with this

- Add the intake option today; it is the cheapest and most useful measure.
- Run the [prompt check](monthly-prompt-check.md) on the first Tuesday of each month, 40 minutes.
- After 90 days, if AI-sourced clients are under 1 a month, stay at maintenance effort.
