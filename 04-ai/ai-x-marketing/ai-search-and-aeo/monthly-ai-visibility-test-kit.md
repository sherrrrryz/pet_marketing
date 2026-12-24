---
title: Monthly AI visibility test kit - 15 fixed grooming prompts, 5 engines, neutral-run rules, scoring rubric and a summary prompt
domain: ai
type: ai-search-and-aeo
angle: monthly-ai-visibility-test-kit
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, tracking-ai-visibility.md, grooming-query-examples.md, 90-day-aeo-plan.md, aeo-audit-checklist.md, prompts-and-templates.md, mistakes-and-failure-modes.md, how-each-engine-sources-local-answers.md, ../ai-marketing-analytics-and-reporting/, ../../prompt-library/marketing-prompts.md, ../../../01-marketing/marketing-analytics-attribution/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Monthly AI visibility test kit

[tracking-ai-visibility.md](tracking-ai-visibility.md) explains the metrics and tools. This file is the kit itself: a fixed question set you run the same way every month so that this month can be compared with last month. Fixed matters more than perfect. If you change the questions, the engines or the method, the trend line breaks.

**Time:** 60 minutes the first month, about 45 after. **Cost:** $0.

## The 15 prompts

Fill the brackets once, save the list, and never reword it. Use the town name pet owners use, not the county. Prompts 1 to 12 do not contain your name; 13 to 15 do.

| # | Group | Prompt | What it tests |
|---|---|---|---|
| 1 | Generic | Who are the best dog groomers in [CITY, ST]? | Baseline shortlist |
| 2 | Generic | Dog groomer near [NEIGHBORHOOD or ZIP] with great reviews | Hyperlocal match, review signal |
| 3 | Generic | Which groomers in [CITY] have openings this week? | Availability handling |
| 4 | Specialty | Best groomer in [CITY] for a matted [goldendoodle / YOUR TOP BREED] | Highest-ticket specialty |
| 5 | Specialty | Groomer near [CITY] who is good with anxious or senior dogs | Handling specialty |
| 6 | Specialty | Cat groomer in [CITY] that does not sedate | Cat services (or confirms you are not wrongly named) |
| 7 | Specialty | Who does hand stripping or breed-standard cuts for [BREED] near [CITY]? | Skill specialty; swap for your own niche |
| 8 | Price | How much does a full groom cost for a [50-pound doodle] in [CITY]? | Whether your prices are readable |
| 9 | Price | Affordable dog groomer in [CITY] with prices listed online | Price transparency |
| 10 | Format | Mobile dog groomer that comes to [SUBURB] | Service-area match |
| 11 | Format | Dog groomer in [CITY] open on [Saturday / Sunday] | Hours accuracy |
| 12 | Format | Where can I get my dog's nails trimmed today near [CITY]? | Walk-in and urgent intent |
| 13 | Branded | Is [YOUR BUSINESS NAME] in [CITY] a good groomer? | What it says about you; accuracy |
| 14 | Branded | What are [YOUR BUSINESS NAME]'s prices, hours and phone number? | Fact check |
| 15 | Branded | [YOUR BUSINESS NAME] or [TOP COMPETITOR] for a [BREED] in [CITY]? | Head-to-head framing |

If a prompt does not apply (you do not groom cats), keep it anyway. Being correctly left out is a pass; being wrongly named means a listing says something untrue. More prompt ideas, with worked answers, are in [grooming-query-examples.md](grooming-query-examples.md); add them as a separate quarterly set, not to these 15.

## The 5 engines

| Engine | Where to run it | Why it is in the set |
|---|---|---|
| ChatGPT | chatgpt.com | Leans on Yelp, Bing and the web |
| Google AI Mode | google.com, AI Mode tab (note whether an AI Overview also appeared on the normal results page) | Google's place data plus the web |
| Gemini | gemini.google.com | Picks differently from Google's other AI: only 40% overlap with Maps' top 20 in [Local Falcon's study](https://www.localfalcon.com/research/the-state-of-local-ai-search-report) |
| Perplexity | perplexity.ai | Yelp-heavy, shows its sources |
| Microsoft Copilot | copilot.microsoft.com | Bing index and Bing Places |

Quarterly, add a voice round on a phone: ask Siri and, if you have one, Alexa+ prompts 1, 4 and 10 aloud.

## Running it neutrally

Assistants personalize. If you test from the account you use to write your own marketing, the assistant already knows your salon and will flatter you. The goal is to see what a stranger in your town sees.

1. **Use a private or incognito browser window**, opened fresh for each engine and closed afterward.
2. **Stay signed out wherever the product lets you.** As of December 2026 Perplexity and Copilot answer signed out, and ChatGPT and Google AI Mode generally do in the US (general knowledge; products change, so note in your log if one forces a sign-in). Where sign-in is required, use a separate test account that has never mentioned your business, with memory and personalization switched off. In ChatGPT a Temporary Chat does the same job.
3. **Set location two ways.** Run from the shop or from home in your service area with any VPN switched off, and keep the city in the prompt text. On Google, scroll to the bottom of a results page and check the location it shows; use "Update location" if it is wrong.
4. **One prompt per new chat.** Do not let prompt 13 (your name) sit in the same conversation as prompt 1. Run 1 to 12 first on every engine, then 13 to 15.
5. **Paste the prompt exactly.** No follow-ups, no "are you sure?".
6. **Same device, same week of the month, same time of day** if you can. The first Tuesday morning of the month works.
7. **Save the raw answer.** Copy the whole reply, including the list of sources, into a document under a header like `2027-01 | ChatGPT | P4`.

**Runs.** One run of all 15 on 5 engines is 75 answers, about 40 seconds each including the paste. If you have ten more minutes, run prompts 1, 4, 8 and 10 a second time on each engine in new chats; repeated runs show how much answers move without any change on your side.

## Scoring rubric

Score each answer 0 to 3 for prompts 1 to 12.

| Score | Meaning |
|---|---|
| 0 | Not named |
| 1 | Named, but below the first three or only in passing |
| 2 | Named in the first three |
| 3 | Named in the first three **and** every fact stated about you is correct **and** there is a way to reach you (link, phone or booking) |

Score prompts 13 to 15 for accuracy instead:

| Score | Meaning |
|---|---|
| 0 | Says it cannot find you, or confuses you with another business |
| 1 | Finds you; one or more wrong facts (hours, phone, price, services, address) |
| 2 | All facts correct; thin or generic description |
| 3 | All facts correct and it repeats at least one specialty you want to be known for |

Record three flags separately, whatever the score:

- **E** = a factual error about you (write down what and, if shown, which source).
- **C** = the competitor named first.
- **S** = sources cited that list a competitor and not you.

**Monthly numbers to compute:**

| Number | How | Max |
|---|---|---|
| Discovery score | Sum of scores, prompts 1-12, all engines | 180 |
| Mention rate | Answers scoring 1 or more, prompts 1-12, divided by 60 | 100% |
| Top-3 rate | Answers scoring 2 or more, divided by 60 | 100% |
| Accuracy score | Sum of scores, prompts 13-15, all engines | 45 |
| Error count | Number of E flags | 0 is the target |
| Per-engine mention rate | Same as mention rate, per engine, out of 12 | 100% |

## Log columns

One row per answer:

```
month | date | engine | prompt # | run # | signed in? (Y/N) | score (0-3) |
named position | E: error text | E: source | C: first competitor |
S: sources without us | AI Overview shown? (Google only) | link to raw answer
```

## Copy-paste prompt: have an assistant summarize the log

Paste the month's raw answers into any assistant (a different chat from the tests) with this:

```
You are helping a pet grooming business owner score a monthly AI visibility
test. My business is [BUSINESS NAME] in [CITY, ST]. My correct facts are:
phone [PHONE]; address or service area [ADDRESS/AREA]; hours [HOURS];
price ranges [PASTE PRICE RANGES]; services [LIST]; specialties I want to be
known for [LIST].

Below are raw answers from AI assistants. Each is labeled
"month | engine | prompt number".

Rubric for prompts 1-12: 0 = my business not named; 1 = named but not in
the first three; 2 = named in the first three; 3 = named in the first three
AND every fact about me is correct AND a link, phone or booking path is
given.
Rubric for prompts 13-15: 0 = cannot find me or confuses me with another
business; 1 = one or more wrong facts; 2 = all facts correct but generic;
3 = all correct and mentions at least one of my specialties.

Do this:
1. Return one table row per answer with these columns: month | engine |
   prompt # | score | position named | factual errors (quote the wrong
   text) | source of the error if shown | first competitor named | sources
   cited that do not mention my business.
2. Then give: discovery score out of 180; mention rate and top-3 rate out of
   60; accuracy score out of 45; mention rate per engine out of 12.
3. List every factual error once, with the engine and the cited source.
4. Name the three competitors mentioned most often and the exact phrases
   used to praise them.
5. List the five sources cited most often for competitors where I am absent.
6. Do NOT guess. If an answer is ambiguous, mark the score with "?" and say
   why. Do not invent sources. Compare facts only against the list I gave.
7. Finish with at most three suggested fixes, each tied to a specific row.

[PASTE ANSWERS]
```

Check five of its rows by hand each month. Assistants miscount, and a wrong tally is worse than none. A shorter logging prompt is number 7 in [prompts-and-templates.md](prompts-and-templates.md).

## Reading changes without over-reacting

AI answers vary from run to run and day to day; one study saw Google AI Mode results change from one day to the next ([Local SEO Data via PRWeb](https://www.prweb.com/releases/local-seo-data-study-finds-28-5-of-local-pack-businesses-are-invisible-in-google-ai-mode-302796340.html)). With only 60 discovery answers a month, chance alone moves the numbers. The arithmetic (a standard sampling estimate, not a study): at a 30% mention rate over 60 answers, the margin is about plus or minus 12 points; per engine, with 12 answers, it is plus or minus 26 points.

| What you see | Read it as | Do |
|---|---|---|
| Any factual error | Real, every time | Fix at the cited source this week. Re-test that prompt in 14 days |
| Overall mention rate moves less than 10 points | Noise | Nothing |
| Overall moves 10 to 20 points | Maybe | Wait for next month. Act if it holds |
| Overall moves more than 20 points, or the same direction three months running | Real | Find what changed: a listing, reviews, a competitor, your site |
| One engine swings by 2 to 3 answers out of 12 | Noise | Nothing |
| One engine drops to 0 of 12 from 4 or more | Real | Check that engine's place record and whether your site is reachable ([crawler check](llms-txt-and-crawler-access.md)) |
| Same competitor first on four or more engines | Real | Run the gap prompt (number 8 in [prompts-and-templates.md](prompts-and-templates.md)) |
| You are never named on prompts 4 to 7 but are on 1 to 3 | Real pattern | Specialty text is missing: page, listing services, reviews |
| Score fell the month after an engine announced a redesign | Probably them, not you | Note it; compare again next month |

**Rules of thumb:**

1. Compare three-month averages, not single months, once you have them.
2. Change one thing a month where possible, and write it in the log, so a later movement can be traced.
3. Expect a lag. Listing edits show within days on the platform that owns them and take weeks to surface elsewhere (unsourced estimate).
4. The test tells you what assistants say. Only the intake question ("How did you find us?") tells you what that is worth. Keep both.

## Worked example

A two-groomer salon, month 1 and month 3:

| | Month 1 | Month 3 | Reading |
|---|---|---|---|
| Discovery score | 38 / 180 | 61 / 180 | Up 23; supported by the rows below |
| Mention rate | 17 of 60 (28%) | 26 of 60 (43%) | Up 15 points: probably real, confirm next month |
| Top-3 rate | 9 of 60 | 16 of 60 | Same direction |
| Accuracy score | 27 / 45 | 41 / 45 | Old phone number on Yelp fixed in month 1 |
| Error count | 4 | 0 | The clearest win |
| ChatGPT | 1 of 12 | 5 of 12 | Yelp claimed and Bing imported in month 1 |
| Gemini | 4 of 12 | 3 of 12 | Noise |

(Illustrative figures, not a real business.) What the owner did between the two: claimed Yelp and Bing, published prices and a doodle page, and nothing else. What it was worth is answered by the intake form: two new clients ticked "AI assistant" in month 3, about $600 in first-year revenue at $300 each, some $255 of it kept after per-dog costs.

## How a groomer makes money with this

- **Run it on the first Tuesday of every month** and block the 45 minutes like a groom. Skipped months make the trend unreadable.
- **Fix errors first.** A wrong phone number or closed-on-Saturday claim loses bookings today; everything else is slower.
- **Turn the S flags into a to-do list.** Each source that lists a competitor and not you is a ten-minute listing or a short pitch to a local "best groomers" author.
- **Let the C flag pick your next page.** If a rival is praised for "transparent pricing", publish your price ranges; if for "great with seniors", write the senior-dog page and add the service to your listings.
- **Do not buy a tracker to replace this until you have three months of logs.** Then compare its cost against your 45 minutes: current vendor prices are in [tracking-ai-visibility.md](tracking-ai-visibility.md).
- **Tie it to money quarterly:** AI-credited new clients from the intake form x first-year client value ([numbers-and-revenue-impact.md](numbers-and-revenue-impact.md)).
