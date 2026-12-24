---
title: Paid Search Fundamentals for a Local Service Business
domain: marketing
type: paid-search
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [frameworks.md, google-ads-account-structure.md, local-services-ads.md, keywords-and-negatives.md, ../local-seo-google-business-profile/local-ranking-factors.md, ../paid-social/, ../consumer-psychology-buyer-behavior/decision-journey.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Paid Search Fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The one idea

Paid search captures demand that already exists. Nobody searches "dog groomer near me" for entertainment. That is the difference from [paid social](../paid-social/), which interrupts people who were not looking. The consequence: paid search volume is capped by how many people in your radius search each month. You cannot spend your way past that ceiling; extra budget only buys worse clicks.

## What a grooming results page contains

Search "dog groomer near me" on a phone and, top to bottom, you typically see (layout varies by query and city; unsourced description):

| Block | What it is | How you get in | How you pay |
|---|---|---|---|
| Local Services units | Profile cards with name, rating, hours, call button | Local Services Ads / pay-per-lead campaign | Per valid lead ([Google](https://support.google.com/localservices/answer/7195435?hl=en)) |
| Sponsored text ads | Headline, description, sitelinks | Google Ads Search campaign | Per click |
| Map pack | Three businesses with a map; one may be a sponsored pin | Google Business Profile; ads via location assets or Performance Max | Free, or per click for the ad |
| Organic results | Websites, Yelp, directories | SEO | Free |

A groomer can occupy several blocks at once. The free map pack is covered in [local SEO](../local-seo-google-business-profile/_overview.md); this folder covers the paid blocks.

## How the click auction works

Each search triggers an auction among advertisers whose keywords match. Position is decided by Ad Rank, which combines your bid with Google's estimate of ad quality (expected click-through rate, ad relevance, landing page experience) and the expected effect of assets such as sitelinks and call buttons (general Google Ads mechanics, model knowledge). Two practical consequences:

- A relevant ad with a good landing page pays less per click than a sloppy one in the same position.
- You pay just enough to beat the advertiser below you, not your maximum bid.

## Campaign types a groomer will meet

| Type | Targeting | Control | Use it for |
|---|---|---|---|
| Search | Keywords you choose | High | The core campaign. Start here. |
| Local Services / PMax with pay-per-lead goals | Category + service area, no keywords ([Google](https://support.google.com/google-ads/answer/17325249)) | Low | Phone-call leads at a known price per lead |
| Performance Max (standard) | Google decides across Search, Maps, YouTube, Display, Gmail | Low | Only after tracking is solid and Search is working |
| Smart campaigns | Keyword themes | Very low | Legacy. Google's help page says these have been upgraded to Performance Max ([Google](https://support.google.com/google-ads/answer/7457632?hl=en)) |
| Microsoft Search | Keywords | High | A copy of a working Google campaign |
| Call-only ads | Keywords | High | Nothing. Google removed the option to create them in February 2026, and existing ones stop showing in February 2027 ([Google](https://support.google.com/google-ads/answer/16598240?hl=en)) |

## Match types

| Match type | Syntax | Shows for | Risk |
|---|---|---|---|
| Exact | `[dog groomer near me]` | The same meaning or intent, close variants included ([Google](https://support.google.com/google-ads/answer/7478529?hl=en)) | Lowest volume, cleanest |
| Phrase | `"mobile dog grooming"` | Searches containing that meaning | Medium |
| Broad | `dog grooming` | Anything Google judges related | "dog grooming school", "grooming scissors", "how to groom a dog at home" |
| Negative | `-jobs` | Blocks searches containing the term | Misses plurals and synonyms, so list both ([Google](https://support.google.com/google-ads/answer/2453972?hl=en)) |

A small account should start on exact and phrase. Broad match only behaves when paired with conversion-based bidding and enough conversion data, which a $600 a month account rarely has. See [keywords-and-negatives.md](keywords-and-negatives.md).

## Vocabulary

- **CPC**: cost per click. **CTR**: clicks divided by impressions.
- **Conversion**: an action you told the platform to count (booking, qualified call, form). **CVR**: conversions divided by clicks.
- **CPL**: cost per lead, spend divided by leads. **CAC**: cost per new client actually acquired, spend divided by kept first appointments. CAC is always higher than CPL because not every lead books.
- **Impression share**: the percentage of eligible auctions in which your ad showed.
- **Search terms report**: the actual queries that triggered your ads. A portion is hidden: one analysis of about $20 million of spend found roughly 40% of search-term data hidden on average ([Search Engine Land](https://searchengineland.com/google-hiding-search-data-advertisers-profiting-446372)).
- **Asset**: any piece of an ad: headline, description, sitelink, call button, address.
- **Smart Bidding**: Google setting each bid automatically toward a goal such as maximum conversions or a target cost per conversion.

## When paid search is the wrong tool

The short list; tests and thresholds are in [when-not-to-run-ads.md](when-not-to-run-ads.md).

- **The book is full.** Raise prices first ([price increase playbook](../offers-pricing-psychology/price-increase-playbook.md)).
- **Clients do not come back.** Paying $63 for a one-visit client loses $29, because an $85 groom leaves about $34 after groomer pay and costs. Fix [rebooking](../retention-loyalty-memberships/rebooking-systems.md) first.
- **Nobody answers the phone during grooming hours** and there is no online booking.
- **The Google Business Profile is unverified or has few reviews.** Location assets and Local Services both depend on it; Google's pay-per-lead guidance says to hold ratings above four stars and aim for at least five reviews ([Google](https://support.google.com/google-ads/answer/17326561?hl=en)).

## How a groomer makes money with this

- Search for your own main service from a phone outside your shop (use a private window). Note which blocks appear and who occupies them. That is the map of what you can buy.
- Decide which block to enter first: pay-per-lead if eligible, otherwise a single Search campaign on exact and phrase keywords.
- Learn the six numbers (CPC, CTR, CVR, CPL, CAC, impression share) so nobody can sell you a report full of impressions.
- Before spending anything, confirm the four preconditions above are met. Each one that is not met roughly doubles your cost per new client (unsourced estimate).
