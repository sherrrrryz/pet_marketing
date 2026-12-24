---
title: Attribution for a local grooming business - ask, track, compare, with AI doing the sorting
domain: ai
type: ai-marketing-analytics-and-reporting
angle: attribution-for-a-local-business
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, fundamentals.md, call-tracking-and-conversation-intelligence.md, ga4-and-gbp-insights-with-ai.md, kpi-prompts.md, ../ai-paid-ads/conversion-tracking-for-ai-bidding.md, ../ai-search-and-aeo/tracking-ai-visibility.md, ../../../01-marketing/marketing-analytics-attribution/attribution-models-and-limits.md, ../../../01-marketing/marketing-analytics-attribution/how-did-you-hear.md, ../../../05-lead-conversion/general/lead-tracking-crm-pipeline/lead-source-attribution.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Attribution for a local grooming business

Attribution answers one question: which marketing produced the new clients, so you know what to keep paying for. Large advertisers answer it with models. A groomer adding 10 to 45 new clients a month cannot; there is not enough data for any model, AI or otherwise, to be more than a guess. The theory and its limits are in [attribution-models-and-limits.md](../../../01-marketing/marketing-analytics-attribution/attribution-models-and-limits.md). This file is the practical method and the three places where AI saves real time in it.

## The method: three views of the same new client

| View | What it is | Strength | Weakness |
|---|---|---|---|
| **Asked** | "How did you hear about us?" at booking | Captures word of mouth, the van, the sign, the vet, the neighbor | People forget, say "Google" for everything, or name the last thing they saw |
| **Tracked** | UTM-tagged links, tracking phone numbers, booking-link source | Objective for digital clicks and calls | Blind to offline; breaks when someone sees an ad then searches your name |
| **Claimed** | What Google Ads, Meta, Nextdoor or Yelp say they produced | Free, always available | Each platform grades its own homework; counts existing clients and repeat callers as "conversions" |

No single view is right. Software attribution and self-report disagree by a wide margin in the one published comparison I found: Refine Labs ran a mandatory open-text "how did you hear" field against software attribution on 620 conversions and reported a large gap between the two, concentrated in channels software cannot see: social media, podcasts and word of mouth ([Refine Labs](https://www.refinelabs.com/blog/attribution-mirage)). That is a B2B vendor study, not grooming, and the vendor sells the conclusion; but the direction matches what groomers see. A measurement firm's review makes the opposite caution, that survey answers have their own recall bias and are best used alongside other methods ([Recast](https://getrecast.com/hdyhau/)).

The working rule: the **asked** answer is the source of record for each new client; **tracked** data breaks ties and fills blanks; **claimed** data is only a ceiling you compare against.

## The new-client ledger

One row per new client, in a sheet or in your grooming software's client record if it has a source field.

| Column | Example |
|---|---|
| Date of first visit | 2026-12-03 |
| Pet / service | Doodle, full groom |
| First ticket | $95 |
| Asked: raw answer | "my neighbor Deb, then looked you up on google" |
| Asked: category (AI fills) | Referral - client |
| Asked: secondary (AI fills) | Google search |
| Tracked: channel | Call from GBP tracking number |
| Rebooked? | Yes, 6 weeks |

Do not make staff pick from a 15-item dropdown at a busy desk; they will choose the first option. Let them type what the client said and have AI categorize it monthly.

## AI job 1: categorize the free-text answers

Paste the raw-answer column with this prompt once a month. First replace people's names with their role ("my neighbor Deb" becomes "my neighbor") and remove phone numbers.

```
Below are raw answers to "How did you hear about us?" from new clients of a pet grooming business,
one per line, numbered.

Assign each answer a PRIMARY source and, if a second source is mentioned, a SECONDARY source,
from this list only:
Google Maps / Business Profile; Google search (unspecified); Google Ads; AI assistant (ChatGPT, Gemini etc.);
Facebook; Instagram; TikTok; Nextdoor; Yelp; Referral - client; Referral - vet / trainer / daycare / pet store;
Saw the van; Drove or walked past; Flyer / mailer / door hanger; Event; Returning former client; Other; Unknown.

Rules:
- When a person or "friend / neighbor / coworker" is mentioned, primary = Referral - client,
  even if they also say they looked us up online. The online step goes in secondary.
  Exception: a vet, trainer, daycare or pet store = Referral - vet / trainer / daycare / pet store.
- "Google" alone = Google search (unspecified). Do not guess between Maps and Ads.
- "Online", "internet", blank, or "don't remember" = Unknown.
- Do not invent detail. If unsure, choose Unknown and add a note.

Return a table: number, raw answer, primary, secondary, confidence (high / low).
Then a count of primary sources, largest first, and the share of Unknown.
```

Check the low-confidence rows by hand. If Unknown is above about 15% of answers (unsourced threshold), the problem is the asking, not the analysis: retrain whoever takes bookings to follow "Google" with "was that the map, an ad, or did someone tell you our name first?".

## AI job 2: reconcile asked, tracked and claimed

Monthly, give the assistant three small tables: the count by asked category, the tracked counts (calls by tracking number, booking clicks by UTM source), and each platform's claimed conversions and spend. Use the "source ROI" prompt in [kpi-prompts.md](kpi-prompts.md). It should produce a table like the one below and point out where the views disagree.

### Worked example: three-groomer salon, one month

Assumptions (invented for illustration): 40 new clients; Google Ads spend $600; Meta spend $250; Nextdoor $0 (organic posts); first-year value of a new client $650 at a $75 groom every six weeks, with about 60% of new clients becoming recurring (unsourced estimates).

| Source (asked, primary) | New clients | Spend | Cost per new client | Platform-claimed conversions |
|---|---|---|---|---|
| Google Maps / Business Profile | 14 | $0 | $0 | n/a |
| Referral - client | 9 | $0 (referral credit aside) | $0 | n/a |
| Google Ads | 6 | $600 | $100 | 19 |
| Facebook / Instagram | 4 | $250 | $62.50 | 11 |
| Drove past / signage | 3 | $0 | $0 | n/a |
| Nextdoor | 2 | $0 | $0 | n/a |
| Unknown | 2 | | | |
| **Total** | **40** | **$850** | **$21.25 blended** | |

What the comparison shows:

- Google Ads claims 19 conversions; 6 new clients named it. The gap is mostly existing clients who searched the salon's name, clicked the ad and called to rebook. Each was counted as a conversion and none was a new client. The fix is in the ad account (exclude or separately measure brand searches; count only calls from new numbers as conversions): see [conversion-tracking-for-ai-bidding.md](../ai-paid-ads/conversion-tracking-for-ai-bidding.md).
- Even at the lower, honest count, Ads at $100 per new client pays: expected first-year revenue per new client is about 0.6 x $650 = $390 plus the first ticket from the non-recurring ones. Judge it on contribution after groomer pay, not revenue: at a 43% margin $390 is about $168, so the $100 comes back, but only within the first year, not on the first visit ([ltv-and-cac-worked-examples.md](../../../03-pet-marketing/marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md)).
- Nine referral clients cost nothing beyond any referral credit. Check your own rebook rate to see whether they stay longer. A report that looked only at ad dashboards would never show them, and the owner would never think to put money into a [referral program](../../../03-pet-marketing/referral-programs/).
- Four of the nine referral answers listed Google as the secondary step. Those people show up in GBP numbers as "calls" and would be credited to Google by any tracked method. Both are true: the referral created the demand; the profile closed it. Keep both working.

## AI job 3: spotting the secondary pattern

Ask the model to cross-tabulate primary by secondary. Typical useful findings:

- "Referral, then Google": your review count and photos are doing conversion work for word of mouth. Protect them ([ai-review-management](../ai-review-management/_overview.md)).
- "Saw the van, then Instagram": mobile groomers get this often; the van wrap needs the handle on it ([mobile-route-density-marketing](../../../03-pet-marketing/mobile-route-density-marketing/)).
- "ChatGPT / asked AI": still rare in late 2026 for most local shops (unsourced observation), but worth its own category so you can see it grow. GA4 added an "AI Assistant" channel to its default channel group in May 2026 ([Search Engine Journal](https://www.searchenginejournal.com/google-analytics-adds-ai-assistant-as-default-channel-group/574974/)); see [ga4-and-gbp-insights-with-ai.md](ga4-and-gbp-insights-with-ai.md) and [tracking-ai-visibility.md](../ai-search-and-aeo/tracking-ai-visibility.md).

## The tracked layer: the minimum worth setting up

| Item | Cost | Worth it when |
|---|---|---|
| UTM tags on the GBP website link, GBP booking link, Instagram bio link, Nextdoor and Facebook buttons, email and SMS links | Free | Always. Conventions in [utm-conventions.md](../../../01-marketing/marketing-analytics-attribution/utm-conventions.md) |
| Source field on the online booking form | Free | Always |
| Separate tracking phone numbers per channel | About $50 to $150 a month all-in (see [call-tracking-and-conversation-intelligence.md](call-tracking-and-conversation-intelligence.md)) | You spend $300 a month or more on ads, or most bookings come by phone |
| A unique offer code per flyer, vet-office card or event | Free | Any offline campaign |

## What AI cannot fix here

- **Unasked clients.** If the source field is blank, no model can recover it.
- **Tiny counts.** Two Nextdoor clients one month and five the next is not a trend. Judge channels on a rolling three months.
- **Causation.** A client who names Instagram might have come anyway. The only real test is turning a channel off for a month and watching total new clients, which is cheap for a small business and more honest than any model.
- **Multi-touch credit.** Do not ask an assistant to "build a multi-touch attribution model" from 40 rows. It will, and the output will look authoritative and mean nothing.

## Monthly routine (30 minutes)

1. Export or copy the month's new-client rows.
2. Run the categorizing prompt; fix low-confidence rows.
3. Pull spend and claimed conversions from each ad platform; pull tracked calls and booking clicks.
4. Run the source ROI prompt; paste the table into your monthly scorecard ([monthly-scorecard.md](../../../03-pet-marketing/marketing-metrics-and-benchmarks/monthly-scorecard.md)).
5. Make one budget decision: raise, hold, cut or test-off one channel.

## How a groomer makes money with this

1. Make the "how did you hear" question mandatory and free-text; let AI sort it monthly. Ten minutes of setup.
2. Each month, compare new clients named per paid channel with what the platform claims. Where the platform claims three times what clients say, fix conversion tracking before raising the budget. In the example, the salon was about to judge $600 of ad spend on 19 "conversions" ($32 each) when the real figure was $100 per new client.
3. Put money and effort behind the zero-cost sources the ledger reveals. Nine referral clients a month at roughly $390 expected first-year revenue each is about $3,500; a referral card that lifts that by two clients a month adds around $780 of first-year revenue monthly, about $335 of it kept, before the cost of printing and any referral credit.
4. Run one on/off test a quarter on your least certain channel and read total new clients, not the channel's own dashboard.
5. Review on a rolling three months so that small counts do not whipsaw your budget.
