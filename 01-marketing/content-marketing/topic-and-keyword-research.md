---
title: Topic and Keyword Research with Free Tools — Including a Worked Search Console Example
domain: marketing
type: content-marketing
angle: topic-and-keyword-research
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [local-seo-content.md, content-strategy.md, tools-and-vendors.md, metrics.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../paid-search/keywords-and-negatives.md, ../copywriting-persuasion/voice-of-customer-copy.md, ../market-research-segmentation/customer-surveys-and-interviews.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/grooming-query-examples.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Topic and Keyword Research with Free Tools

A local shop does not need a paid SEO tool. National search-volume numbers are close to useless at the scale of one town; what matters is the list of questions your own prospects ask. Total time: about two hours once, then 20 minutes a month.

## Source 1: your own customers (best, free)

- **Question tally.** Two weeks of tick marks for every question by phone, text, DM and at the desk.
- **Booking software export.** Top breeds, sizes and services by count. These choose your breed pages.
- **Review mining.** Read your reviews and two competitors'. Note repeated phrases ("patient with my nervous dog", "finally someone who listens about length"). Those are topics and wording. Method: [`../copywriting-persuasion/voice-of-customer-copy.md`](../copywriting-persuasion/voice-of-customer-copy.md).

## Source 2: Google itself (free)

- **Autocomplete.** Type "dog groomer [town] " and "[breed] grooming " and note the suggestions. Repeat with "how much", "can", "why".
- **People also ask** boxes and related searches at the foot of the page.
- **The AI summary.** Search three hybrid questions ("best groomer for anxious dogs in [town]"). Note which sites are cited; those are the sources to appear on or to out-answer.
- **Google Trends** (free): compare seasonality of "dog grooming", "deshedding", "flea bath" in your state or metro to time seasonal content (metro-level comparison from the author's knowledge, unverified in this research pass).
- **Keyword Planner** (free with a Google Ads account, no need to run ads): accounts with little or no spend see search volumes as broad ranges such as 100-1K rather than exact numbers ([Search Engine Journal](https://www.searchenginejournal.com/googles-keyword-planner-tool-providing-limited-data-low-spending/169882/), 2016; check what your account shows today). Good enough to rank ideas, not to forecast.

## Source 3: Google Search Console (free, your real data)

Search Console shows the searches where your site actually appeared: clicks, impressions, click-through rate and average position, with about 16 months of history (commonly reported; not stated on the help pages opened) ([Google Help](https://support.google.com/webmasters/answer/7576553)). The limit to know: rare queries are hidden for privacy and drop out of totals when you apply a query filter, so filtered numbers undercount ([Google Search Central blog](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive)). "Rare" means not made by more than a few dozen people over two to three months, so a small shop may see few of its real searches. Your question tally matters more.

### The 20-minute monthly routine

1. Open **Performance > Search results**. Set date range to the last 3 months. Tick all four metrics.
2. **Remove brand searches.** Add a query filter, choose **Custom (regex)**, **Doesn't match regex**, and enter your name variants, for example `wag ?(&|and)? ?whisker`. Search Console uses RE2 syntax and is case-insensitive by default ([Google Help, advanced filtering](https://support.google.com/webmasters/answer/17011165)). A built-in branded filter exists, but not for sites with few impressions ([Google](https://developers.google.com/search/blog/2025/11/search-console-branded-filter)), so most single shops need the manual filter.
3. **Find questions.** Change the filter to **Matches regex**: `^(how|what|why|when|can|should|do|does|is|are)\b|cost|price|much|vs|best`.
4. Sort by impressions. Export to a spreadsheet.
5. Mark each query with one of four actions (table below).
6. Click a promising query, switch to the **Pages** tab to see which page appears for it.

| Pattern | Meaning | Action |
|---|---|---|
| Position 1-3, low click rate | You rank but the title is weak, or an AI summary absorbs clicks | Rewrite title and first paragraph; accept some loss |
| Position 4-15, decent impressions | Almost there | Improve that page: answer first, add photos, price, FAQ, internal links |
| Impressions, no matching page | A topic Google already associates with you | Create the page if it passes the local-buyer test |
| Non-local, general query | Wrong audience | Ignore |

### Worked example (hypothetical data, illustrative only)

Wag & Whisker Grooming, Cary NC. Last 3 months, non-brand, question filter applied:

| Query | Impr. | Clicks | CTR | Avg pos. | Page shown | Decision |
|---|---|---|---|---|---|---|
| how much does dog grooming cost in cary nc | 310 | 9 | 2.9% | 7.2 | /services | Build a price guide page; link from /services |
| goldendoodle groomer cary | 260 | 14 | 5.4% | 5.8 | / (home) | Build doodle page with photos and video |
| mobile dog grooming cary nc | 540 | 3 | 0.6% | 18.4 | /services | Salon only: add one honest FAQ line ("we are a salon; here is who we recommend for mobile") and move on |
| how often should a shih tzu be groomed | 1,900 | 4 | 0.2% | 22.0 | /blog/shih-tzu | National query, AI summary answers it: ignore; fold the answer into the small-dog page |
| cat grooming cary | 180 | 0 | 0% | 31.0 | /services | They do groom cats two days a week: build a cat page |
| dog groomer for anxious dogs near me | 95 | 6 | 6.3% | 6.1 | /about | Build a situation page |

Reading the table:

- The price query has 310 impressions at position 7. A better page might take clicks from 9 to 15-20 a quarter (unsourced estimate). Do not expect more: price questions usually show an AI summary, and Ahrefs found even the top result got under 4% of clicks on informational searches in December 2025 ([Ahrefs](https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/), desktop, national). At a 5% request rate that is less than one extra request a quarter from search. The page earns its place mainly by helping visitors you already have.
- The shih tzu query has six times the impressions and is worth nothing: the searchers are everywhere, and the click rate shows it.
- The cat query reveals demand the site never mentions. Zero clicks at position 31 means an unaddressed service, the cheapest kind of opportunity.

Total plan from one 20-minute session: four pages, one FAQ line, one topic dropped.

### Check the AI report too

Search Console's generative AI performance and Insights reports show query groups where the site appeared in AI Overviews and AI Mode, including groups trending up, which Google suggests as content ideas ([Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).

## Source 4: free third-party tools (optional)

- **AnswerThePublic / AlsoAsked**: visualize question variants. AlsoAsked gives free monthly credits; AnswerThePublic's pricing page lists only paid plans. Prices: [tools-and-vendors.md](tools-and-vendors.md).
- **An AI assistant**: ask it to list 30 questions a first-time dog owner in your town would ask before choosing a groomer, then validate against your tally. Prompts: [`../../04-ai/ai-x-marketing/ai-search-and-aeo/prompts-and-templates.md`](../../04-ai/ai-x-marketing/ai-search-and-aeo/prompts-and-templates.md).

## Prioritizing: a simple score

Score each topic 0-2 on each line; build anything scoring 6 or more.

| Criterion | 0 | 2 |
|---|---|---|
| Local buying intent | General curiosity | Choosing a groomer now |
| Only-you content | Generic | Needs your prices, photos, policies |
| Evidence of demand | None | On the tally sheet or in Search Console |
| Fits your capacity | A service you want less of | A service you want more of |
| Reuse | One place | Site, profile, email, social |

The capacity line matters: do not build a page for giant-breed grooming if those slots lose you money. See [`../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md`](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md).

Finished briefs you can score this way: [twenty-local-content-ideas.md](twenty-local-content-ideas.md).

## How a groomer makes money with this

- Run the two-week tally and one Search Console session before writing anything; it replaces guessing.
- Look for services you offer that the site never mentions (cats, hand-stripping, nail-only visits). Those pages win fastest.
- Ignore big impression numbers on general questions; build for small local queries with buying intent.
- Repeat the 20-minute routine monthly and add at most one page a month.
