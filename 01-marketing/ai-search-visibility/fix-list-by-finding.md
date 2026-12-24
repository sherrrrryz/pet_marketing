---
title: Fix List by Finding — What to Do About Each Result
domain: marketing
type: ai-search-visibility
angle: fix-list-by-finding
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [monthly-prompt-check.md, service-facts-page.md, scripts-and-templates.md, ai-review-summaries.md, ../local-listings-marketplaces-directories/listing-management.md, ../booking-funnel/missed-calls-and-speed-to-lead.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Fix List by Finding

Codes come from the [monthly prompt check](monthly-prompt-check.md). Work from the top: errors, then absence, then description.

| Code | Likely cause | First fix | Time | Re-check |
|---|---|---|---|---|
| WRONG-FACT | A stale listing or old web page | Correct the cited source | 15-30 min | 2 weeks |
| CONFUSED | Similar name, old address, duplicate listing | Merge or close the duplicate | 1 hour | 4 weeks |
| NOT-FOUND | Missing records or unreadable site | Claim records; check indexing | 2 hours | 4 weeks |
| NO-EVIDENCE | The specialty is not written anywhere | Service entry plus web section | 1-2 hours | 4-8 weeks |
| OUTRANKED | Fewer reviews, weaker rating, no website link | Review routine; add the link | Ongoing | Quarterly |
| ONE-ASSISTANT | That assistant reads a source you neglect | See the table below | 30 min | 4 weeks |
| BAD-THEME | A repeated complaint | Fix the operation | Varies | Quarterly |
| WRONG-FIT | Wrong category or vague text | Correct it; state "not offered" | 15 min | 4 weeks |

Times and re-check periods are unsourced estimates. Platforms do not publish refresh schedules, except that OpenAI says a robots.txt change takes about 24 hours to reach ChatGPT search ([OpenAI](https://developers.openai.com/api/docs/bots)).

## WRONG-FACT

1. Screenshot the answer with date and prompt.
2. Open its sources and find the one carrying the error.
3. If it is yours (website, Google, Yelp, Bing, Apple, Facebook), correct it, then check the other five.
4. If it is not yours, send the [correction request](scripts-and-templates.md).
5. If no source is shown, search your business name with the wrong detail in quotes. Old PDFs and booking pages are common culprits.
6. Use the assistant's own feedback button. On Google Maps, some summaries can be reported ([how](ai-review-summaries.md)).
7. For an invented offer, publish current prices in text and give staff the [one-line reply](scripts-and-templates.md).

This is common. SOCi reports business details were about 68% accurate on both ChatGPT and Perplexity and 100% on Gemini, for chain locations ([SOCi, 2026 index](https://www.soci.ai/blog/local-listings-benchmarks-for-franchises/)).

## CONFUSED

- Search your phone number and old addresses separately. Close or merge duplicates ([listing management](../local-listings-marketplaces-directories/listing-management.md)).
- Use one exact business name everywhere, and put town and state beside it on your site.
- If a listing says "permanently closed", fix that today; it affects ordinary map search too.

## NOT-FOUND

- Claim Google, Yelp, Bing Places and Apple.
- In Search Console, use URL Inspection on your home and services pages. A page must be indexed and allowed a snippet to appear in Google's AI features ([Google](https://developers.google.com/search/docs/appearance/ai-features)).
- In Search Console, open Settings > Search generative AI and confirm the site is included. Inclusion is the default, and the switch reached all sites by August 31, 2026 ([Google](https://support.google.com/webmasters/answer/16908024?hl=en)).
- Check that `OAI-SearchBot` is not blocked by robots.txt, your host or a security plugin.

## NO-EVIDENCE

Write the specialty in three places you control: a website section, a Google service entry, and one other listing. Use the [service-facts page](service-facts-page.md). Then ask **every** client for a review as usual; some will mention it unprompted. Do not ask clients to name the specialty ([why](ai-review-summaries.md)).

## OUTRANKED

| Compare with the rival named most | If you are behind |
|---|---|
| Website link on Google profile | Add it today |
| Review count and newest review | [Review request system](../reviews-reputation/review-request-system.md) |
| Rating under about 4.5 | Fix the top complaint before asking for volume |
| Listed on a "best groomers" page the assistant cites | [Pitch the author](scripts-and-templates.md) |

If you match the rival on all four and still are not named, wait. Selection is not explained by any platform.

## ONE-ASSISTANT

| Missing on | Check first | Basis |
|---|---|---|
| ChatGPT | Yelp, then Bing Places, then `OAI-SearchBot` access | Yelp: confirmed by Yelp. Bing: measured by BrightLocal |
| Google AI Mode or AI Overviews | Google profile, page indexing | Documented |
| Gemini | Google profile, website content | Maps grounding documented; 73% of its sources were business sites (Local Falcon) |
| Perplexity | Yelp | Reported 2024 licence |
| Copilot | Bing Places | Microsoft advises registering there |
| Siri | Apple Business place card | Apple says it shapes how you appear |

Evidence and dates: [how-assistants-pick-local-businesses.md](how-assistants-pick-local-businesses.md).

## BAD-THEME

Count the reviews behind it. One old review: reply factually and keep collecting new ones. Three or more in six months: it is an operating problem. For "long waits", change drop-off scheduling; for "rude", coach the desk; for "price surprise", publish ranges and call before adding charges.

## WRONG-FIT

Remove wrong categories and write limits plainly: "We do not groom cats." This saves phone time and refusals at the door.

## Named, but no new clients

Not every fix is about being named. In [BrightLocal's September 2026 survey](https://www.brightlocal.com/research/consumer-search-behavior-channels/), only 18% of people using AI for local search felt ready to contact a business without more research. Check what they find next: recent photos, latest review, price range, a working booking link and an [answered phone](../booking-funnel/missed-calls-and-speed-to-lead.md).

## How a groomer makes money with this

- Clear every WRONG-FACT and CONFUSED row before writing any new content.
- Limit yourself to one absence fix a month, so you can see what changed.
- Before paying for help, check whether the fix is on this page; most are free listing edits.
