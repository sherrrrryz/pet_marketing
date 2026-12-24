---
title: Paid Social Fundamentals
domain: marketing
type: paid-social
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, frameworks.md, meta-ads-local-setup.md, budget-and-testing.md, ../paid-search/fundamentals.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../organic-social-short-video/algorithm-basics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Paid Social Fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Search versus social in one line

Search ads answer a question somebody typed. Social ads interrupt somebody who was looking at a friend's photos. Search captures demand; social creates or reminds. A groomer pays about eight times less per click on social than on search (Animals & Pets: $0.51 on Facebook traffic campaigns, [LocaliQ 2026](https://localiq.com/blog/facebook-advertising-benchmarks/), against $4.06 on search, see [../paid-search/benchmarks.md](../paid-search/benchmarks.md)) and gets a click that is worth much less.

## How the auction works

Every time a person opens the feed, the platform holds an auction among the advertisers allowed to reach that person. The winner is not simply the highest bidder. Meta, TikTok and Nextdoor all rank ads by a blend of what you are willing to pay, how likely this person is to take the action you asked for, and how good the ad experience is (platform descriptions summarized from general knowledge; the exact formulas are not public). Practical consequences:

- An ad people stop for and act on gets cheaper delivery. Creative quality is a cost lever.
- You are charged mostly per thousand impressions (CPM), whatever you optimize for. Cost per click and cost per lead are results, not prices.
- You compete with every advertiser who wants the same person, including national pet-food brands in November and December. CPMs rise in the fourth quarter (unsourced; widely observed).

## The hierarchy

Meta and TikTok use three levels. Nextdoor's small-business flow collapses them into one screen.

| Level | Meta name | What you decide there |
|---|---|---|
| 1 | Campaign | Objective (what you want: leads, traffic, awareness) |
| 2 | Ad set (TikTok: ad group) | Who, where, how much per day, what event to optimize for |
| 3 | Ad | The image or video, the text, the button, the destination |

## Objectives

The objective tells the system which people to look for. Ask for clicks and it finds clickers; ask for leads and it finds form-fillers. Meta's current objectives are Awareness, Traffic, Engagement, Leads, App promotion and Sales ([Meta help center](https://www.facebook.com/business/help/1438417719786914), read as a search extract Dec 24, 2026; the same six are in [Meta's API reference](https://developers.facebook.com/docs/graph-api/reference/adcampaigngroup/)). For a groomer:

| You want | Objective | Where the person lands |
|---|---|---|
| Name, phone, dog details | Leads | Instant form inside the app |
| A conversation | Leads or Engagement | Messenger, Instagram DM, WhatsApp |
| A phone call | Leads (calls) | The dialer |
| An online booking | Sales or Leads with a website conversion event | Your booking page |
| Locals to see a grand-opening video | Awareness | Nowhere; they just watch |

Choosing between these is the subject of [lead-forms-vs-booking.md](lead-forms-vs-booking.md).

Ads Manager asks for three separate things: the objective, the conversion location (where people act) and the performance goal (what delivery is tuned for).

## The learning phase

After launch or a significant edit, delivery is unstable while the system tests who responds. Meta's help center expects roughly 50 optimization events within seven days of the last significant edit before an ad set leaves learning, as reported by [PPC Land](https://ppc.land/meta-says-ad-sets-under-50-weekly-conversions-cost-28-more-per-purchase/). A groomer spending $20 a day at $20 a lead produces seven leads a week, so the ad set will sit in "learning limited" indefinitely. That is normal for a local account and not an error; it is the reason to keep structure minimal. Math in [budget-and-testing.md](budget-and-testing.md).

## Audiences

- **Cold**: people in your area who have never heard of you. Defined by location, age and whatever the algorithm infers.
- **Warm**: website visitors, people who engaged with your Instagram or Facebook, video viewers, people who opened a lead form.
- **Customer list**: emails and phones you upload, matched to accounts.
- **Lookalike**: people the platform judges similar to a source list.

Detail in [audiences-and-geo-targeting.md](audiences-and-geo-targeting.md) and [retargeting.md](retargeting.md).

## Pixel and Conversions API

The pixel is a snippet on your website that reports visits and bookings back to the ad platform; the Conversions API sends the same events from the server side. Without them the platform cannot optimize for bookings or build website retargeting audiences. Many grooming booking tools host the booking page on their own domain and may not accept a pixel; check before choosing a website-conversion objective. Setup belongs to [../marketing-analytics-attribution/tracking-stack-setup.md](../marketing-analytics-attribution/tracking-stack-setup.md).

## Attribution in brief

Ads Manager credits itself for a conversion that happens within a window after a click or a view. In January 2026 Meta removed the 7-day and 28-day view windows from its reporting API, leaving click windows and 1-day view windows ([Supermetrics documentation](https://docs.supermetrics.com/docs/facebook-ads-new-historical-limitations-attribution-window-and-metric-removals-january-12-2026.md)). For a local shop the platform count is a hint at best. The count that matters is new clients in the booking system tagged to the ad. See [metrics.md](metrics.md).

## Vocabulary

| Term | Meaning |
|---|---|
| CPM | Cost per 1,000 impressions |
| CTR | Clicks divided by impressions |
| CPC | Spend divided by clicks |
| CPL | Spend divided by leads |
| Frequency | Average times each reached person saw the ad |
| Reach | Unique people who saw it |
| Placement | Where it showed: feed, Stories, Reels, Marketplace |
| Instant form | Lead form that opens inside the app, prefilled |
| Boost | Promoting an existing post from the page, with fewer controls than Ads Manager |
| Advantage+ | Meta's label for automated choices (audience, placements, creative edits) |

## How a groomer makes money with this

- Treat paid social as interruption: pair every ad with a reason to act now (opening offer, open slots this week, new zone) and a fast reply.
- Pick the objective that matches where you can actually convert: forms if someone can text back in minutes, booking page only if tracking works.
- Keep one campaign and one ad set so a small budget is not split.
- Ignore the platform's praise for cheap clicks. Count kept appointments.
