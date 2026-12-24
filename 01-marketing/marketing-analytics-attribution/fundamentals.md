---
title: Analytics and Attribution Fundamentals for a Local Service Business
domain: marketing
type: marketing-analytics-attribution
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, frameworks.md, attribution-models-and-limits.md, how-did-you-hear.md, kpi-dashboard.md, ../booking-funnel/fundamentals.md, ../customer-lifetime-value-unit-economics/fundamentals.md, ../paid-search/conversion-tracking.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The one question

"Where did this new client come from, and what did it cost to get them?" Everything in this folder serves that question. A grooming business does not need dashboards about page views, followers or impressions unless they help answer it.

## Core vocabulary

| Term | Plain meaning | Grooming example |
|---|---|---|
| **Channel** | A broad route to market | Google Business Profile, Google Ads, referrals, postcards |
| **Source** | The specific origin within a channel | "Dr. Patel's vet clinic", "March postcard", "Maple Street Facebook group" |
| **Touchpoint** | Any contact before booking | Saw the van, read reviews, clicked an ad |
| **Lead** | A new person who contacted you | New caller, web form, text, DM, walk-in asking about price |
| **Conversion** | The action you count as success | A booked first appointment; better, a completed first groom |
| **Attribution** | The rule that assigns credit for a conversion | "Credit goes to how the client says they first heard of us" |
| **Cost per lead (CPL)** | Channel spend / leads | $600 / 30 = $20 |
| **Cost per new client** | Channel spend / new clients who showed up | $600 / 12 = $50. Thresholds and CAC theory live in [cac-and-payback.md](../customer-lifetime-value-unit-economics/cac-and-payback.md) |
| **UTM** | A label added to a link so analytics knows where the click came from | `?utm_source=nextdoor&utm_medium=social` |
| **Key event** | GA4's name for a conversion you have marked as important | `booking_complete` |
| **Direct** | Visits with no known origin; a bucket, not a channel | Someone tapped a link in a text message |

## Three kinds of evidence

A small business never has one true number. It has three imperfect views, and each fails in a different way.

1. **Platform-reported.** What Google Ads, Meta or Yelp say they produced. Precise about their own clicks, generous about credit, blind to everything else.
2. **Tracked.** What your own neutral tools record: website analytics, call tracking, booking software. Sees only what happened on a tagged link or number, and mostly credits the final click.
3. **Self-reported.** What the client says when asked "how did you hear about us?" Captures word of mouth, the van, the vet and drive-by, which no software sees. Depends on memory and on staff asking.

Where the three agree, act with confidence. Where they disagree, the disagreement is information: see [attribution-models-and-limits.md](attribution-models-and-limits.md).

## Why software undercounts word of mouth

A typical new grooming client journey (hypothetical): a neighbor recommends you at the dog park; the owner searches your name on Google two days later; taps "Call" on your Google Business Profile; books. Analytics records one event: a Google search. The neighbor gets no credit.

A published comparison shows how large this gap can be. Refine Labs, a B2B agency, compared software attribution with a required "how did you hear about us" field on 620 conversions: software credited 78% to web search (direct and organic), while only 12% of self-reported mentions named search and 85% named social media, podcasts, word of mouth or communities ([Refine Labs](https://www.refinelabs.com/blog/attribution-mirage)). That is one company in a different industry, so do not reuse the percentages; the direction of the error is what transfers.

## What to count as a conversion

Count the action closest to money that you can record reliably.

| Level | Signal | Reliability |
|---|---|---|
| Best | First groom completed and paid | Recorded in booking or POS software |
| Good | First appointment booked | Recorded in booking software |
| Usable | Qualified call (new person asking to book or about price) | Needs a human note or call tracking |
| Weak | Click on "Call" or "Book now" | Many clicks never become contact |
| Useless for decisions | Impressions, likes, profile views | No tie to revenue |

Google's own definition shows why clicks are weak: the "Calls" number in Google Business Profile counts taps on the call button, not answered conversations ([Google Business Profile Help](https://support.google.com/business/answer/9918094?hl=en)).

## New versus returning

Attribution applies to **new clients**. A regular who rebooks through a Google search for your name was not acquired by Google that day. Keep two separate ledgers:

- New-client source (this folder).
- Retention and rebooking performance ([retention-loyalty-memberships](../retention-loyalty-memberships/_overview.md)).

Mixing them is the most common reason a channel looks better than it is.

## Small numbers

A shop adding 25 new clients a month across six channels has four clients per channel per month. One month proves nothing. Read channel numbers on a rolling three-month basis, and treat any ratio built on fewer than about 20 events as a rough signal (unsourced rule of thumb). Method detail: [small-sample-testing](../experimentation-testing/small-sample-testing.md).

## The minimum data set

For every new client, five fields:

1. Date of first contact
2. How they contacted you (call, text, online booking, walk-in, DM)
3. Source (from a fixed list) and source detail (free text)
4. Booked and showed? (yes / no)
5. First ticket amount

Plus one small table: dollars spent per channel per month. With these you can build everything in [kpi-dashboard.md](kpi-dashboard.md).

## How a groomer makes money with this

- Decide today that "conversion" means a completed first groom by a new client, and stop judging marketing by clicks or likes.
- Add the five fields to your client record or a spreadsheet this week; the data starts being useful after roughly 60 to 90 days.
- Separate new-client counts from repeat visits before judging any channel, so you do not pay to "acquire" clients you already had.
- When an ad rep shows a report, ask which of the three kinds of evidence it is, and check it against your own new-client list.
