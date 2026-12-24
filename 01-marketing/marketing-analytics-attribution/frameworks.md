---
title: Frameworks and Mental Models for Small-Business Attribution
domain: marketing
type: marketing-analytics-attribution
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, attribution-models-and-limits.md, kpi-dashboard.md, playbook.md, ../experimentation-testing/small-sample-testing.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md, ../marketing-budgeting-planning/roi-and-payback-rules.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Frameworks

Six models that keep measurement small, honest and tied to decisions. None requires software beyond a spreadsheet.

## 1. Decision-first measurement

Start from the decision, then work back to the number.

| Decision you will actually make | Number needed | Where it comes from |
|---|---|---|
| Keep, cut or grow a paid channel | Cost per new client by channel | Spend log + new-client source |
| Fix the website or the phone | Booking rate by contact method | Lead log |
| Reward referrers, court partners | New clients by named referrer | Source detail field |
| Renew the postcard or Yelp contract | New clients and first-visit revenue from it | Code, tracking number or asked source |
| Raise prices or add capacity | Weeks booked out, new-client demand | Calendar, lead log |

If a metric does not map to a row like these, do not collect it. This rule removes most of what GA4 shows by default.

## 2. Triangulation

Hold three views side by side: platform-reported, tracked, self-reported (defined in [fundamentals.md](fundamentals.md)). Use them as follows:

- **All three agree** → trust and act.
- **Platform says high, the other two say low** → the platform is claiming clients who would have come anyway (often people searching your name). Discount it.
- **Self-reported says high, tracked says low** → an offline or word-of-mouth channel that software cannot see. Trust the client.
- **Tracked says high, self-reported says low** → clients forget or pick a generic answer ("Google"). Improve the question wording ([how-did-you-hear.md](how-did-you-hear.md)).

## 3. First-hear and last-step

Record two things per new client rather than arguing about one:

- **First-hear**: what made them aware of you (asked).
- **Last-step**: the route they used to contact you (tracked or observed: GBP call, website booking, walk-in).

A cross-table of the two is the single most informative report a small shop can build. Hypothetical month, 30 new clients:

| First-hear ↓ / Last-step → | GBP call | Website booking | Walk-in | Text/DM | Total |
|---|---|---|---|---|---|
| Friend or family | 6 | 3 | 0 | 2 | 11 |
| Google search | 5 | 4 | 0 | 0 | 9 |
| Drove by / saw van | 2 | 0 | 3 | 0 | 5 |
| Vet or pet store | 2 | 1 | 0 | 0 | 3 |
| Facebook / Instagram | 0 | 0 | 0 | 2 | 2 |
| **Total** | **15** | **8** | **3** | **4** | **30** |

Reading it: Google Business Profile handles half of all contacts but originated under a third of clients. It is infrastructure (keep it excellent), while referrals are the largest origin (invest in them). Software alone would have credited Google with 23 of 30.

## 4. Minimum viable measurement ladder

Climb only as far as your spend justifies.

| Rung | What you have | Monthly cost | Right for |
|---|---|---|---|
| 0 | Nothing | $0 | Nobody |
| 1 | Asked source on every new client + spend log | $0 | Every shop; enough if ad spend is under about $300 a month (unsourced estimate) |
| 2 | + tagged links, GA4, GBP and Search Console checked monthly | $0 | Any shop with a website |
| 3 | + call tracking numbers and booking-completion tracking | About $40 to $60 | Shops spending $500+ a month on ads (unsourced estimate) |
| 4 | + offline conversion import, per-location dashboards | $100+ and setup help | Multi-location or $3,000+ a month in ads (unsourced estimate) |

Rule of thumb: spend no more than about 5% to 10% of the marketing budget on measuring it (unsourced estimate). A $50 call-tracking plan on a $200 budget is out of proportion.

## 5. Incrementality: "would they have come anyway?"

Attribution assigns credit. Incrementality asks the harder question: how many clients exist because of the spend. The cheap tests available to a groomer:

- **On/off**: pause a channel for four weeks and watch total new clients, not just that channel's count. This works only for big channels: at 30 new clients a month, a four-week pause reliably shows a drop of about 13, not 2 or 3 ([table](monthly-marketing-review-template.md)).
- **Geo split**: mail one carrier route and not the matched one next to it.
- **Brand-search check**: if ads on your own business name stop and organic clicks rise by the same amount, the ads were buying clients you already had.

Design and sample-size cautions are in [experimentation-testing](../experimentation-testing/small-sample-testing.md).

## 6. Leading and lagging signals

| Type | Signal | Use |
|---|---|---|
| Leading (days) | New-client leads this week, missed calls, GBP calls and website clicks | Catch breakage fast |
| Coincident (weeks) | New clients shown, first-visit revenue | Judge the month |
| Lagging (months) | Second-visit rate by source, 12-month revenue by source | Judge channel quality |

A channel that brings one-time discount seekers can win on cost per new client and lose on second-visit rate. Check both before scaling. Cohort method: [cohort-analysis.md](../customer-lifetime-value-unit-economics/cohort-analysis.md).

## Choosing a source of record

Pick one rule for the monthly table and never change it mid-year:

> The source of record is the client's first-hear answer. If the answer is missing or vague ("online"), use the tracked last-step. If both are missing, record "Unknown".

Keeping "Unknown" visible matters; hiding it makes the data look better than it is.

## How a groomer makes money with this

- Write down the three to five decisions you make each quarter and delete every metric that does not feed one of them. This cuts review time to about 30 minutes a month.
- Build the first-hear by last-step table for last month from your client records; it usually shows that referrals and drive-by are under-credited and brand-name search is over-credited.
- Sit on rung 1 or 2 of the ladder until paid spend passes roughly $500 a month, and put the saved tool money into the best-performing channel.
- Before renewing any contract (Yelp, a mailer, an agency), count its own new clients over 90 days and compare the cost with your allowable figure. Add a pause test only if the channel is large enough for one to show anything.
