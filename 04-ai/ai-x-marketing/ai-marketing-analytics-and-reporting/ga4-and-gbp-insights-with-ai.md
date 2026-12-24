---
title: GA4 and Google Business Profile insights with AI - what to ask, what to save, what to ignore
domain: ai
type: ai-marketing-analytics-and-reporting
angle: ga4-and-gbp-insights-with-ai
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, fundamentals.md, attribution-for-a-local-business.md, kpi-prompts.md, tools-and-vendors.md, ../ai-for-local-seo/_overview.md, ../ai-search-and-aeo/tracking-ai-visibility.md, ../ai-website-and-conversion/_overview.md, ../../../01-marketing/marketing-analytics-attribution/ga4-basics.md, ../../../03-pet-marketing/google-business-profile-local-seo/, ../../../05-lead-conversion/general/website-and-landing-page-conversion/, ../../../06-skills/analytics-and-reporting/google--analytics-mcp.md]
sourcing: mixed
last_updated: 2026-12-24
---

# GA4 and Google Business Profile insights with AI

Two free Google products hold most of what a groomer can know about people who have not yet called: the Google Business Profile (GBP) performance page and Google Analytics 4 (GA4) on the website. For a local service business GBP is usually the bigger of the two; many clients never visit the website at all (unsourced observation; see [google-business-profile-local-seo](../../../03-pet-marketing/google-business-profile-local-seo/)). GA4 setup basics are in [ga4-basics.md](../../../01-marketing/marketing-analytics-attribution/ga4-basics.md). This file covers how AI helps you read both, and where it misleads.

## Part 1: Google Business Profile

### What the performance page gives you

Views of the profile, the searches that showed it, and interactions: calls, messages where available, booking clicks, direction requests and website clicks ([Google Business Profile Help](https://support.google.com/business/answer/10018786)). The same metrics are exposed through the Business Profile Performance API ([Google developers](https://developers.google.com/my-business/reference/performance/rpc)), which is what reporting tools and connectors read.

Three things to know before trusting it:

1. **History is short.** Google's help page describes performance data for the past six months ([Google Business Profile Help](https://support.google.com/business/answer/10018786)). Grooming is seasonal; without last December you cannot judge this December. Save the numbers monthly.
2. **A call is a tap, not a conversation.** The count is clicks on the call button. Google withdrew its call-history feature in 2024 ([Google Business Profile Help](https://support.google.com/business/answer/14919056?hl=en)), so the profile cannot tell you whether the call connected. Search Engine Roundtable also recorded the call metric vanishing from the report for a period in August 2024, which Google called a bug ([Search Engine Roundtable](https://seroundtable.com/google-business-profiles-performance-report-call-data-gone-37862.html)). Treat the number as a trend indicator.
3. **Someone who reads your number off the screen and dials it is not counted.** Real calls from the profile are higher than the taps (unsourced, but follows from how the metric is defined).

### The monthly GBP log (10 minutes)

On the first of each month, record last month's figures in a sheet: views, calls, direction requests, website clicks, booking clicks, top 10 search terms with counts, review count and average, photos added, posts published. After 13 months you have year-over-year, which Google itself will not show you.

### Prompt: read my GBP log

```
Below is a monthly log from my grooming business's Google Business Profile:
views, calls, direction requests, website clicks, booking clicks, review count, average rating,
photos added and posts published, plus the top search terms for the latest month and the same
month last year (if available).

Business: [type, town, services, whether we want more clients or are near capacity].

1. Compute actions per view (calls + directions + website clicks + booking clicks, divided by views)
   for each month and show the arithmetic.
2. Compare the latest month with the average of the previous three and, if present, the same month last year.
   Label each change as "likely seasonal", "likely real" or "too small to judge".
3. Sort the search terms into: my business name; "groomer near me" style; breed or service specific
   (doodle, cat, nail trim, mobile); other. Give the share of each.
4. List services people searched for that my profile does not mention (I will paste my service list below).
5. Suggest at most three profile changes, each tied to a specific number above.
Do not speculate about Google's ranking algorithm.
```

What this usually surfaces: the share of searches that are your name (people who already knew you) versus discovery searches, and service terms you do not list. A salon that sees "cat grooming" and "nail trim walk in" in its search terms and offers both without listing them has found free demand. Profile edits themselves are covered in [ai-for-local-seo](../ai-for-local-seo/_overview.md).

### Worked example: mobile groomer

Assumptions (invented): solo van, $110 a groom, 6 dogs a day. Latest month: 2,400 views, 38 calls, 22 website clicks, 9 direction requests. Search terms: 41% business name, 37% "mobile dog groomer near me" variants, 14% breed or service terms, 8% other.

The AI report points out two things. Direction requests are irrelevant to a van and can be ignored. And among the service terms, "mobile cat grooming" appears 60 times while the profile lists dogs only. The owner does groom cats, at $130. Adding the service and two photos costs nothing; if it brings two extra cat clients a month on an eight-week cycle, that is 2 x $130 x 6.5 visits = about $1,690 a year of revenue per monthly cohort if both stay, about $1,450 after fuel and supplies. Small, and real.

## Part 2: GA4

### What a grooming website's GA4 can honestly tell you

A typical single-location grooming site sees a few hundred to perhaps 1,500 visits a month (unsourced estimate). At that scale, GA4 answers four questions and not much else:

| Question | Where | Good enough? |
|---|---|---|
| Which channels send visitors (Google organic, GBP link, Instagram, ads, AI assistants) | Traffic acquisition report | Yes, if links are UTM-tagged |
| Do visitors click "Book" or "Call"? | Key events: booking-link click, phone-link click, form submit | Yes, once the events exist |
| Which pages do they land on and leave from? | Landing page report | Yes |
| Phone or desktop? | Tech report | Yes; expect mostly mobile |

Set the three key events before asking AI anything. Without them, every answer is about traffic, and traffic is not bookings.

### The built-in assistant: Analytics Advisor

Google announced Analytics Advisor in November 2025, a Gemini-based chat inside GA4, and made it available to standard (free) and 360 properties in English-language accounts ([Google blog](https://blog.google/products/ads-commerce/ads-advisor-and-analytics-advisor/); [Search Engine Journal](https://www.searchenginejournal.com/google-launches-ads-advisor-analytics-advisor-globally/560656/)). The help centre still labels it "Ask Advisor (Beta)" ([Google Analytics Help](https://support.google.com/analytics/answer/16675569)). You type a question and it answers from your property's data and can explain how to set things up.

Questions worth asking it, in a groomer's terms:

- "How many sessions came from each channel in the last 28 days compared with the 28 days before?"
- "Which landing pages had the most booking-link clicks last month?"
- "What share of visitors on mobile clicked the phone number?"
- "Which source sent visitors who clicked Book most often?"
- "How do I mark a click on my booking button as a key event?"

One practitioner review notes that its answers can be incomplete or wrong and should be confirmed against the reports ([Loves Data](https://www.lovesdata.com/blog/analytics-advisor/)). Use it to find the right report quickly, then read the report.

### The AI Assistant channel

In May 2026 GA4 added "AI Assistant" to its default channel group, so visits referred by ChatGPT, Gemini and Claude appear as their own channel without configuration ([Search Engine Journal](https://www.searchenginejournal.com/google-analytics-adds-ai-assistant-as-default-channel-group/574974/)). A follow-up analysis found it undercounts, for instance visits from the ChatGPT app that arrive without a referrer, and recommends a custom channel group to catch more ([Search Engine Journal](https://searchenginejournal.com/ga4s-ai-assistant-channel-undercounts-your-ai-traffic-how-to-build-one-that-doesnt/580133)). For a groomer the practical step is simply to look at this row once a month and note whether it is zero, a handful or growing. What to do about it is in [ai-search-and-aeo](../ai-search-and-aeo/tracking-ai-visibility.md).

### Taking GA4 data to your own assistant

Two routes:

1. **Export and upload (anyone).** In any GA4 report choose the date range, export CSV, upload to ChatGPT, Claude or Gemini, and use the prompt below. Fine for a monthly review.
2. **Connect directly (technical owners or a helper).** Google publishes an open-source Google Analytics MCP server that lets an AI client query GA4 in natural language; it is read-only and needs Python installed ([Google Analytics MCP on GitHub](https://github.com/googleanalytics/google-analytics-mcp); [Search Engine Journal](https://www.searchenginejournal.com/google-makes-it-easier-to-talk-to-your-analytics-data-with-ai/551912/)). Setup notes are in [06-skills google--analytics-mcp.md](../../../06-skills/analytics-and-reporting/google--analytics-mcp.md). For a single salon this is more plumbing than the question deserves; it starts to pay with several locations or an agency doing it for you.

```
Attached: GA4 exports for my grooming website for the last 28 days and the previous 28 days
(traffic acquisition by session source/medium, landing pages, and key events by source).
Key events: book_click, call_click, form_submit.

1. Table: source/medium, sessions, key events, key-event rate, for both periods.
   Run the calculation in code and show totals so I can check them against GA4.
2. Mark any source with fewer than 30 sessions "too small to judge" and exclude it from conclusions.
3. Which three landing pages get traffic but few key events? For each, suggest one thing to check on the page.
4. Is anything broken? (A source with sessions and zero key events for 28 days, a sudden zero, a spike from one city.)
5. One paragraph: what I should do this month. If the honest answer is "nothing", say so.
```

### Worked example: salon website

Assumptions (invented): 900 sessions in 28 days; 81 key events (9.0%).

| Source | Sessions | Key events | Rate |
|---|---|---|---|
| GBP website link (utm tagged) | 380 | 49 | 12.9% |
| Google organic | 240 | 19 | 7.9% |
| Google Ads | 130 | 5 | 3.8% |
| Instagram bio | 90 | 6 | 6.7% |
| Direct and other | 60 | 2 | 3.3%, too few events to judge |

The assistant flags Google Ads: 130 paid visits at, say, $4.60 a click is $600 for 5 booking or call clicks, and the ad sends people to the home page while the ad text promises "puppy's first groom". The fix is a landing page that matches the ad ([ai-website-and-conversion](../ai-website-and-conversion/_overview.md)). If the rate rises from 3.8% to the site average of 9%, the same $600 produces about 12 actions instead of 5. Whether those become clients is a phone question ([call-tracking-and-conversation-intelligence.md](call-tracking-and-conversation-intelligence.md)).

## What to ignore

- Bounce and engagement rate, average session time, "users by city" beyond a sanity check, real-time view. None changes a decision for a groomer.
- GA4's automated "insights" cards about percentage swings on tiny bases.
- Any AI answer that explains a change in GBP views by citing a Google algorithm update it cannot see.
- Search Console data is useful for which queries show your site, but it belongs with [ai-for-local-seo](../ai-for-local-seo/_overview.md), not the weekly numbers.

## How a groomer makes money with this

1. Start the monthly GBP log now. It is the only way to have year-over-year seasonal data, since Google keeps about six months.
2. Run the GBP prompt once a quarter and add every service people search for that you actually offer but do not list.
3. Create three GA4 key events (book click, call click, form submit) and UTM-tag the GBP website link. Until then GA4 cannot connect any channel to a booking action.
4. Once a month, compare key-event rate by source. Send paid clicks to the page that matches the ad; in the example that more than doubles actions from the same $600.
5. Watch the AI Assistant channel as an early signal, and do not spend on it until it shows up in your "how did you hear" answers.
6. Skip direct connectors unless you run several locations. Export, upload, ask.
