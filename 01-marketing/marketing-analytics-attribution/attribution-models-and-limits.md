---
title: Attribution Models and Their Limits for a Tiny Business
domain: marketing
type: marketing-analytics-attribution
angle: attribution-models-and-limits
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, frameworks.md, how-did-you-hear.md, ga4-basics.md, kpi-dashboard.md, ../experimentation-testing/small-sample-testing.md, ../paid-search/conversion-tracking.md, ../paid-social/budget-and-testing.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../consumer-psychology-buyer-behavior/decision-journey.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Attribution Models and Their Limits

An attribution model is a rule for dividing credit when a client touched more than one thing before booking. Large advertisers argue about models because they have millions of conversions. A groomer with 30 new clients a month needs to know what each model is, which ones the tools actually use, and why none of them should be trusted alone.

## The models

Worked on one hypothetical client: a neighbor recommends you (day 1) → she sees your Facebook post (day 3) → clicks a Google Ad on a "dog groomer near me" search (day 6) → searches your name and calls from your Google Business Profile (day 7).

| Model | Rule | Who gets credit here | Where you meet it |
|---|---|---|---|
| Last click | 100% to the final tracked touch | GBP / Google organic | Most reports; GA4 "paid and organic last click" |
| Last paid click | 100% to the final ad click | Google Ads | Google Ads' own reporting |
| First touch | 100% to the first tracked touch | Facebook (the neighbor is invisible) | Some CRMs |
| Linear / position / time decay | Split across tracked touches | Facebook, Google Ads, GBP share | Removed from GA4 and Google Ads in November 2023 ([Google Analytics Help](https://support.google.com/analytics/answer/10596866?hl=en)) |
| Data-driven | Algorithm splits credit using patterns in your data | Varies; opaque | GA4 and Google Ads default |
| Platform-reported | Each platform credits itself within its own window | Meta and Google both claim her | Ads Manager, Google Ads |
| Self-reported | Client names the cause | The neighbor | Your intake question |
| Incrementality | Compare outcomes with and without the channel | Whatever truly changed the total | On/off and geo tests |

One client, four different "winners". None of the software models can ever credit the neighbor.

## Why the tools disagree

- **Different windows.** Trade sources describe Meta's 2026 default for website conversions as 7 days after a click plus 1 day after a view; most also list a 1-day "engage-through" window (search summary of [Jon Loomer Digital](https://www.jonloomer.com/meta-ads-attribution-2026/); the page and Meta's own help text could not be read, so check the attribution setting on your ad set). Meta stopped returning 7-day and 28-day view data through its reporting interface on January 12, 2026 ([PPC Land](https://ppc.land/meta-restricts-attribution-windows-and-data-retention-in-ads-insights-api/)). Google Ads uses a 30-day click window unless you change it ([Google Ads Help](https://support.google.com/google-ads/answer/3123169?hl=en)). Each platform counts the same client.
- **Different scope.** A platform sees only its own ads. GA4 sees only tagged website visits. Neither sees calls placed straight from the listing, walk-ins or conversations.
- **Double counting.** Add up conversions claimed by every platform and the total often exceeds your actual new clients. Your client list is the only total that is true.

## Limits that hit small businesses hardest

### 1. Too few conversions for algorithms
Data-driven models learn from many converting and non-converting paths. GA4's page does not publish a minimum, and says the model may lean on aggregate data when yours is thin ([Google Analytics Help](https://support.google.com/analytics/answer/10596866?hl=en)). At 10 to 40 website bookings a month, the split it shows is not something to make budget decisions on. Read last click and know its bias.

### 2. Statistical noise
With small counts, chance alone moves the numbers. Example (own calculation): a channel where 4 of 20 leads booked shows a 20% rate, but a standard 95% interval for that is roughly 8% to 42%. A second channel at 7 of 20 (35%) is not proven better. Wait for more data or run a deliberate test ([small-sample-testing](../experimentation-testing/small-sample-testing.md)).

### 3. Brand search steals credit
People who already decided search your name and click whatever is on top. Ads on your own name, and "Google organic" generally, collect credit for demand created elsewhere. Split Google into "brand" and "category" wherever you can: separate ad campaigns, Search Console query filter, and the name-or-category follow-up in [how-did-you-hear.md](how-did-you-hear.md).

### 4. Broken trails
- Safari deletes cookies set by scripts after 7 days without a visit, and caps them at 24 hours when it detects tracking through click IDs in the link ([WebKit](https://webkit.org/tracking-prevention/)). A client who clicks an ad and books ten days later on an iPhone may look like a new, direct visitor.
- Clicks from some apps carry no referrer and land in "Direct". In SparkToro's 2026 test of untagged links from 22 platforms, GA4 reported about 1 in 5 of 1,861 sessions as direct or unknown. The loss was concentrated: 73 of 87 TikTok sessions and all 63 from Claude ([Search Engine Journal](https://searchenginejournal.com/dark-traffic-test-ga4-claude-slack-vimeo/601568)). UTM tags fix this for links you control.
- The hop to a third-party booking domain drops the source unless cross-domain tracking is set ([ga4-basics.md](ga4-basics.md)).
- People switch devices: research on the phone, book on a laptop.

### 5. Offline dominates
Word of mouth, the storefront, the van, the vet. For a local service these are often the largest sources (unsourced estimate) and are invisible to every click-based model.

### 6. Self-report has its own errors
Memory, convenience answers, staff shortcuts ([how-did-you-hear.md](how-did-you-hear.md)). It is the best single view for a groomer, not a perfect one.

### 7. Credit is not causation
A client attributed to Google Ads might have found you anyway through the free listing two lines below. Only incrementality tests address this, and they need patience at small volume.

## A workable standard for a grooming business

1. **Source of record: self-reported first-hear**, single choice, with the brand/category follow-up.
2. **Cross-check: tracked last-step** from GA4, call tracking and the booking tool.
3. **Platform numbers are for managing the platform** (which ad, which keyword), not for deciding the platform's budget.
4. **Reconcile monthly.** Compare each paid platform's claimed conversions with new clients whose asked or tracked source matches.

| Reconciliation (hypothetical month) | Platform says | Tracked (calls + bookings) | Asked source | Use |
|---|---|---|---|---|
| Google Ads | 19 conversions | 12 new-client calls and bookings | 8 "Google, searching for a groomer" + 3 "Google, by name" | 8 to 12 |
| Meta ads | 11 conversions | 2 bookings | 3 | 2 to 3 |
| Postcard | n/a | 4 calls on tracking number | 2 | 2 to 4 |

Use the range between tracked and asked as your working number. The platform figure is the ceiling, rarely the truth.

5. **Test before big changes, and know what a test can show.** A four-week pause can reveal only a large drop: a shop averaging 30 new clients a month will see roughly 20 to 41 in ordinary months. Judge small channels on their own 90-day count against your allowable cost. Table: [monthly-marketing-review-template.md](monthly-marketing-review-template.md).
6. **Accept "Unknown".** A visible 10% unknown is healthier than forcing every client into a channel.

## When finer models become worthwhile

- Several hundred tracked conversions a month in one account (unsourced threshold), typically a multi-location group.
- Ad spend high enough that a 10% efficiency gain pays for analyst time.
- Offline conversion import running, so platforms learn from real new clients ([paid-search/conversion-tracking.md](../paid-search/conversion-tracking.md)).

Below that, effort is better spent on answering the phone and asking the question.

## How a groomer makes money with this

- Stop reading platform dashboards as proof of new clients; reconcile them monthly against your own list and budget from the tracked-to-asked range.
- Separate brand-name searches from category searches and stop paying for clicks on your own name if a pause of two to three months shows no clear drop in total new clients.
- Do not cut or double a channel on a difference a handful of bookings could explain; wait for a rolling quarter.
- Give referrals, the van and the storefront their true share in the monthly table so the cheapest sources get investment instead of the loudest dashboards.
