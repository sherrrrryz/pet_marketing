---
title: Prompts to Audit an Ad Account and Write Ads — Copy-Paste Templates for Groomers
domain: ai
type: ai-paid-ads
angle: ad-account-audit-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, ai-max-and-search-smart-bidding.md, meta-advantage-plus.md, ai-ad-creative.md, mistakes-and-failure-modes.md, revenue-impact.md, ../generative-copywriting/, ../../prompt-library/, ../../foundations/, ../ai-marketing-analytics-and-reporting/, ../../../01-marketing/paid-search/keywords-and-negatives.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts to audit an ad account and write ads

These prompts work in ChatGPT, Claude or Gemini. They do not need any connection to your ad account: you export a file or paste numbers. Replace everything in [BRACKETS].

## Before you start

**Exports to pull (Google Ads):**

- Campaigns > Search terms (Insights and reports > Search terms), last 90 days, download CSV.
- Campaigns report, last 90 days: campaign, type, bid strategy, cost, clicks, conversions, cost per conversion.
- Goals > Conversions > Summary: screenshot or copy the list with "Primary/Secondary", source, count setting.
- Insights and reports > When and where ads showed > Matched locations.
- For Performance Max: Insights > Channel performance.

**Exports (Meta):** Ads Manager > Reports > export ad-level table, last 30 days, with columns amount spent, results, cost per result, reach, frequency, placement breakdown.

**Privacy.** Do not paste client names, phone numbers or emails into a chatbot. Search term and campaign reports contain none. Lead lists do; remove those columns first.

**AI limits.** The assistant cannot see your account, does not know last week's platform changes, and can state wrong settings paths confidently. Ask it to show its arithmetic and treat menu names as hints. See [../../foundations/](../../foundations/).

## Prompt 0: business context (paste first, reuse every time)

```
You are helping me manage a small ad budget for a pet grooming business. Use plain English, no jargon without a definition.

Business: [NAME], a [storefront salon / mobile grooming van / home-based groomer / group of N salons] in [CITY, STATE].
Service area: [ZIP CODES or RADIUS].
Services I want more of: [e.g. full grooms for dogs under 50 lb, doodles, cats, de-shed packages].
Services I do NOT offer: [e.g. cats, giant breeds, boarding, daycare, training, vet services].
Average first-visit ticket: $[X]. Typical visits per year for a regular: [N].
About [X]% of first-time clients come back (my estimate).
Capacity: [N] open appointment slots per week right now; slowest days are [DAYS].
Monthly ad budget: $[X]. Channels running: [LSA / Google Search / Performance Max / Meta / Nextdoor / Yelp].
What counts as a conversion in my account: [LIST].
My break-even cost per new client is about $[X].

Rules: never invent numbers. If data is missing, say what is missing. Show arithmetic. Rank recommendations by dollars saved or gained per month.
```

## Prompt 1: search terms waste finder

```
Attached is my Google Ads search terms report for the last 90 days (CSV). Columns include search term, campaign, match type, clicks, cost, conversions.

1. Group every search term into one of: (a) wants to book a groomer near me, (b) wants a service I offer but is vague, (c) wants a service I do NOT offer, (d) DIY / how-to / products, (e) jobs / schools / training, (f) competitor or chain name, (g) my own brand name, (h) outside my service area (mentions another city), (i) unclear.
2. Give total cost, clicks and conversions per group, and the share of total spend.
3. List negative keywords to add, as a copy-paste list, grouped by reason. Use phrase match format in quotes. Do not suggest a negative that would also block a group (a) term; check each against the group (a) list and tell me if there is a conflict.
4. List up to 15 search terms from groups (a) and (b) that had conversions but are not yet keywords, formatted as phrase match keywords.
5. Tell me the dollars per month I would have saved if groups (c), (d), (e) and (h) had been blocked (the data covers 90 days, so divide by 3).
```

## Prompt 2: account structure and settings audit

```
Here is my campaign table for the last 90 days and my conversion actions list (pasted below).

Audit against this checklist and answer each line with PASS / FAIL / CANNOT TELL plus one sentence:
- Only booked appointments and qualified calls are primary conversions.
- No conversion action is double-counting the same booking.
- No more than 2 campaigns per $1,000 of monthly spend.
- Each campaign has at least 15 conversions in the last 30 days if it uses a target CPA.
- Search campaigns exclude Display Network and Search Partners.
- Location targeting is presence-only and matches my service area.
- My own brand name is not consuming more than 10% of spend.
- Any Performance Max campaign has negative keywords and a brand exclusion.
- Cost per conversion by campaign is below my break-even of $[X].

Then: (1) name the single change most likely to save or earn the most money and estimate the monthly dollar effect with arithmetic; (2) list what to leave alone; (3) list what you could not judge and exactly which report I should export so you can.

[PASTE TABLES]
```

## Prompt 3: Performance Max channel check

```
Below is the channel performance table for my Performance Max campaign (spend, conversions and conversion value by Search, YouTube, Display, Gmail, Discover, Maps), plus the list of conversion actions it optimizes for, plus my front-desk count of real bookings that said they came from Google this month: [N].

1. What share of spend went to non-Search, non-Maps channels?
2. Compare platform-reported conversions with my real bookings. What does the gap suggest about conversion quality?
3. Based on a business with [N] real conversions a month and $[X] monthly budget, should I keep, restrict or pause this campaign? Give the reasoning and the specific settings to change if "restrict".

[PASTE TABLE]
```

## Prompt 4: Meta ads review

```
Attached is my Meta ad-level export for the last 30 days. My goal is booked first appointments within [RADIUS] miles of [CITY]. My lead-to-booked rate from Meta leads is about [X]% (I tracked [N] bookings from [N] leads).

1. Rank ads by cost per result and by my estimated cost per booked client (cost per lead divided by my booked rate).
2. Flag any ad with frequency above 3.0 and rising cost per result (creative fatigue).
3. Show spend share by placement. Flag placements with spend but no leads.
4. Tell me which 1-2 ads to turn off and what kind of new creative to test next, based on what the winners have in common (photo vs video, before/after vs portrait, offer vs no offer).
5. I have one ad set at $[X]/day. Is that enough to leave the learning phase for my optimization event at my current cost per result? Show the calculation (cost per result x 50 / 7).
```

## Prompt 5: write Google responsive search ads

```
Write Google responsive search ad copy for a pet grooming business.

Business facts (use only these, do not add claims): [NAME]; [CITY/NEIGHBORHOODS]; [years in business]; [certifications you actually hold]; [review rating and count]; [online booking: yes/no]; [hours]; [specialties]; [offer and end date, if any]; [prices from $X, if you want price shown].
Ad group theme: [e.g. "dog groomer near me" / "mobile dog grooming" / "cat grooming"].

Produce:
- 15 headlines, each 30 characters or fewer. At least 4 include the city or neighborhood, 3 include the service keyword, 2 a call to action, 2 proof points, 1 the offer. Show the character count after each.
- 4 descriptions, each 90 characters or fewer, each able to stand alone. Show character counts.
- 4 sitelinks (25-character title, two 35-character description lines).
- 6 callouts (25 characters or fewer).
Rules: no ALL CAPS words, no exclamation marks in headlines, no superlatives I cannot prove ("best", "#1"), no "24/7", nothing about health or medical benefits. After writing, re-count every line and fix any over the limit.
```

## Prompt 6: write Meta ad variations from one photo

Use a photo only if the owner has said yes in writing to paid ads. A yes to ordinary posts does not cover ads.

```
I have a before/after photo of a [BREED] groomed at my salon. Write 5 different Facebook/Instagram ad versions for locals in [NEIGHBORHOODS].

For each: primary text (under 125 characters before the fold, then up to 2 more short lines), headline (under 40 characters), description (under 30 characters), and suggested call-to-action button (Book now / Send message / Get offer).
Angles, one each: (1) the transformation, (2) convenience for busy owners, (3) gentle handling for nervous dogs, (4) local and owner-operated, (5) limited-time new client offer: [OFFER, END DATE].
Voice: warm, plain, like a neighbor who grooms dogs. No emojis in headlines, no hashtags, no claims about health. Mention the dog by first name only: [DOG NAME] (owner agreed in writing to paid ads). Use an angle only if it is true of my business: [WHAT IS TRUE, e.g. owner-operated, how we handle nervous dogs].
```

## Prompt 7: build the negative keyword starter list

```
Build a negative keyword list for a Google Search campaign for a [salon / mobile] pet groomer in [CITY] who does NOT offer: [LIST].
Group by theme: jobs and careers; education and certification; DIY and how-to; products and equipment; other animal services I do not offer; free/cheap seekers; other cities within 50 miles I do not serve: [LIST]; media and entertainment.
Give 80-120 terms. Mark any term that might block a real customer (for example "home" for a mobile groomer) with a warning instead of including it.
```

## Prompt 8: monthly one-page report

```
Using the numbers below, write a one-page monthly ad report for me, the owner. Sections: (1) what I spent and what I got, per channel; (2) cost per lead and cost per booked new client per channel, with arithmetic; (3) comparison to last month and to my break-even of $[X] per new client; (4) three things to do this month, each with expected effect; (5) one thing to stop. Under 300 words. If a number looks implausible, say so.

Spend by channel: [..]
Platform-reported leads by channel: [..]
New clients by "how did you hear about us": [..]
Open slots per week now vs last month: [..]
```

## Prompt 9: should I turn on this recommendation?

```
Google Ads / Meta is recommending: "[PASTE RECOMMENDATION TEXT]".
Given my context above, explain in plain English what this change would actually do, who benefits if I accept it, what could go wrong at my budget and conversion volume, and how I could test it safely (experiment, limited budget, time box) instead of applying it outright. End with a yes / no / test recommendation.
```

## Using the answers

- Apply negatives and pauses yourself in the platform. Do not paste AI-written keyword lists blind: read every line.
- Make one change, note the date, wait two weeks.
- Re-run Prompt 1 monthly, Prompt 2 quarterly.

## How a groomer makes money with this

- Prompt 1 on a first-time export usually finds a meaningful slice of Search spend going to DIY, jobs, products and wrong-city searches; an unsourced estimate from typical small accounts is 15 to 30%. On $500 a month that is $75 to $150 returned to real searches.
- Prompt 5 and 6 turn an hour of copywriting into ten minutes, so creative gets refreshed monthly instead of yearly.
- Prompt 9 is a brake on platform-suggested automation. Run it before accepting any recommendation that mentions broad match, AI Max, Performance Max, budget increases or Advantage+ expansions.
- Prompt 8 gives you the one number that matters, cost per booked new client by channel, next to your break-even.
