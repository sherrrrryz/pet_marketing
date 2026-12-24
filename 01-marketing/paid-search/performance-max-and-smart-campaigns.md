---
title: Performance Max and Smart Campaigns for a Local Groomer
domain: marketing
type: paid-search
angle: performance-max-and-smart-campaigns
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [local-services-ads.md, google-ads-account-structure.md, budget-and-bidding.md, conversion-tracking.md, frameworks.md, ../paid-social/, ../creative-production-photo-video/, ../../04-ai/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Performance Max and Smart Campaigns

Google's automated campaign types promise "tell us your goal and budget, we do the rest". For a one-location groomer they can work, but only with clean conversion data, and they make waste hard to see. This file explains what each is in late 2026 and when to use it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Three things that share a name

| Product | Where ads show | Paid by | Keywords | Verdict for a single shop |
|---|---|---|---|---|
| **Smart campaigns** | Search, Maps, YouTube, partner sites | Click | "Keyword themes" | Legacy; do not start one |
| **Performance Max (standard)** | Search, Maps, YouTube, Display, Gmail, Discover | Click | None (signals only) | Later, as a test |
| **Performance Max with pay-per-lead goals** | Search and Maps only | Valid lead | None | The renamed Local Services Ads; see [local-services-ads.md](local-services-ads.md) |

## Smart campaigns: status

Smart campaigns were the simplified product new advertisers were steered into: pick a goal, choose keyword themes, write one ad. Google's help page now states that Smart campaigns have been upgraded to Performance Max; existing ones can still be managed but new campaigns should use Performance Max ([Google Ads Help](https://support.google.com/google-ads/answer/7457632?hl=en)). Google also announced it would stop allowing new Smart campaign creation through its API during August-September 2026, with existing campaigns continuing to serve ([Google Ads Developer Blog](https://developers.google.com/ads/blog/posts/2026/06/changes-to-support-for-smart-campaigns)).

If you already run one:

- It still runs. There is no forced shutdown date in the pages read.
- Its weaknesses remain: no real keyword control, limited search-term visibility, and "conversions" that often count map clicks and ad clicks-to-call rather than bookings (model knowledge).
- Migration path: build a standard Search campaign per [google-ads-account-structure.md](google-ads-account-structure.md), run both for two weeks, compare cost per booked appointment, then pause the Smart campaign.

## Standard Performance Max: how it works

You give Google a budget, a conversion goal, a location, and an "asset group": headlines, descriptions, images, logo, optionally video, plus audience signals. Google decides where and to whom to show ads across all its properties ([Google Ads Help](https://support.google.com/google-ads/answer/10724817/about-performance-max-campaigns)).

What changed in 2025 that makes it more usable:

- **Negative keywords** can be added at campaign level and apply to Search and Shopping inventory only ([Google](https://support.google.com/google-ads/answer/15726455)). The cap was reported raised to 10,000 per campaign ([Search Engine Journal](https://www.searchenginejournal.com/google-pmax-negative-keyword-limit-increase/542336/), seen in search results).
- **A search terms report** exists for Performance Max under Insights and reports ([Google](https://support.google.com/google-ads/answer/16327396?hl=en)).

## Why it is risky for a small local account

1. **It optimizes to whatever you count.** If "get directions" taps or 10-second calls are conversions, it will buy thousands of cheap ones.
2. **It needs volume.** Google's store-goal guidance recommends at least 10 business locations for campaigns optimizing to store visits and at least 5 for local actions such as calls and direction clicks, and a 30-day minimum run ([Google](https://support.google.com/google-ads/answer/13775728)). A single shop is below both.
3. **It cannibalizes.** It will bid on your brand name and on the same searches as your Search campaign unless you exclude your brand ([brand exclusions](https://support.google.com/google-ads/answer/13721847?hl=en)) and keep exact-match keywords in Search.
4. **It spends outside search.** Display and YouTube placements produce impressions and "view-through" conversions that look like results (model knowledge).
5. **Reporting is thin.** You see less about which query, placement or asset earned the booking.

## When standard Performance Max is worth testing

All of these should be true:

- A Search campaign has run 90+ days and is capped by search volume (impression share above roughly 70%, unsourced threshold).
- Conversions are booked appointments and qualified calls only ([conversion-tracking.md](conversion-tracking.md)), and there are 30+ a month ([the number Google suggests before judging target CPA](https://support.google.com/google-ads/answer/6268632?hl=en)).
- You have real photos and ideally a 15-30 second video ([creative production](../creative-production-photo-video/)).
- You can fence off $10-$15 a day for 30-45 days without touching the Search budget.

Multi-location groups (5+ shops) meet the volume thresholds more easily and are the natural users.

## Setup guardrails

| Setting | Do this |
|---|---|
| Conversion goals | Bookings and qualified calls only; remove directions, page views, "local actions" from the campaign's goals |
| Conversion values | Give each goal a dollar value so bidding can weigh them. Google's example uses $25 for a store visit and $10 for a call ([Google](https://support.google.com/google-ads/answer/13775728)); a booked first groom might be set at your first-visit contribution |
| Location | Presence only; same ZIPs as Search |
| Brand | Apply a brand exclusion for your own name ([Google](https://support.google.com/google-ads/answer/13721847?hl=en)) |
| Negatives | Attach the account list from [keywords-and-negatives.md](keywords-and-negatives.md) |
| Final URL expansion | Off, or exclude blog and careers pages, so ads land on booking pages |
| Automatically created assets | Off, or review weekly |
| Customer list | First check that your privacy policy says you share contact details with ad platforms, and remove everyone who opted out ([safe routine](../paid-social/audiences-and-geo-targeting.md)). Then upload client emails as an exclusion or "new customer" signal so spend goes to strangers (new-customer acquisition goal, model knowledge) |
| Budget | Separate from Search; never share a budget |

## Reading the test

After 30 days compare, for the same weeks:

| | Search (non-brand) | Performance Max |
|---|---|---|
| Spend | | |
| Booked first appointments from booking system | | |
| Cost per booked appointment | | |
| Search non-brand conversions vs. pre-test | | (did they drop?) |

Count bookings from your booking system with the "how did you hear" answer, not from the platform alone ([how did you hear](../marketing-analytics-attribution/how-did-you-hear.md)). If total new clients did not rise by roughly what Performance Max claims, it relabeled clients you already had.

## AI Max for Search

AI Max is a setting inside Search campaigns, not a campaign type. It combines broad matching with keywordless matching and generated ad text. Google reports about 14% more conversions at similar cost per acquisition from internal data ([Google](https://support.google.com/google-ads/answer/15910366?hl=en)); an independent report found revenue up 13% and CPA up 16% ([DesignRush](https://news.designrush.com/google-ai-max-search-ads-budget-oversight)). Treat it like Performance Max: a test for accounts with solid conversion data, off by default at launch. AI tooling generally is covered in [04-ai](../../04-ai/).

## How a groomer makes money with this

- If Google's signup created a Smart campaign for you, check what it counts as a conversion. If it is not bookings or real calls, rebuild as a standard Search campaign and compare cost per booked appointment for two weeks.
- Use pay-per-lead (the Local Services successor) as your automated campaign; it charges for leads, so automation risk is Google's.
- Hold standard Performance Max until Search is maxed out and tracking is trustworthy. Then test with a fenced $300-$450 over 30 days and judge on new clients in the booking system.
- Exclude your brand and your existing clients so automated spend buys strangers, not people already on your books. Upload a client list only if your privacy policy covers it, and leave out anyone who opted out.
- Multi-location owners: Performance Max becomes reasonable at five or more locations; run it per region with per-location conversion values.
