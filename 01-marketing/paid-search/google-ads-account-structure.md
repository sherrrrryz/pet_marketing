---
title: Google Ads Account Structure for a Grooming Business
domain: marketing
type: paid-search
angle: google-ads-account-structure
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [keywords-and-negatives.md, ad-copy-and-assets.md, budget-and-bidding.md, conversion-tracking.md, by-business-type.md, ../franchise-multi-location-marketing/, ../marketing-analytics-attribution/utm-conventions.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Google Ads Account Structure

Structure decides two things: which ad a searcher sees, and whether you can tell what worked. A small account needs few parts, each with one job.

## The hierarchy

```
Account (billing, conversion actions, account-level negatives)
└── Campaign (budget, location, schedule, bid strategy, network)
    └── Ad group (one theme: keywords + ads for that theme)
        ├── Keywords
        └── Responsive search ad(s)
```

Budget and geography live at campaign level. So you split campaigns when you need a separate budget, area, or schedule, and split ad groups when the searcher wants a different thing.

## Recommended structure: one-location salon

| Campaign | Daily budget (hypothetical) | Ad groups |
|---|---|---|
| **Search – Grooming – Non-brand** | $20 | 1. Dog grooming general · 2. Nail trim / walk-in services · 3. Breed or coat specialty (doodle, poodle, double coat) · 4. Cat grooming (only if offered) · 5. Puppy first groom |
| **Search – Brand** | $2 | 1. Your salon name and misspellings |
| **Pay-per-lead / Local Services** | Per-lead budget | Managed separately; see [local-services-ads.md](local-services-ads.md) |

That is all. Resist a campaign per service: five campaigns at $4 a day each starve every one of data.

Each ad group gets 5-15 keywords in phrase and exact match, one responsive search ad written for that theme ([ad-copy-and-assets.md](ad-copy-and-assets.md)), and a landing page that repeats the theme ([landing-pages.md](landing-pages.md)).

## Campaign settings that default the wrong way

Create the campaign in full Google Ads, not the simplified signup flow, and choose **Search** as the campaign type. If the signup flow pushes you into an automated campaign, look for the option to switch to the full ("expert") interface (unsourced, wording changes). Then check each of these:

| Setting | Default | Set it to | Why |
|---|---|---|---|
| Networks | Search partners and Display Network on | Both off | Display clicks are not people searching for a groomer |
| Location option | "Presence or interest" is the default and recommended setting ([Google](https://support.google.com/google-ads/answer/1722038?hl=en)) | **Presence** only | Interest includes people elsewhere who searched about your town |
| Locations | City or whole metro | Radius or ZIP list matching where clients really come from | A salon draws from perhaps 10-15 minutes' drive (unsourced estimate) |
| Ad schedule | All hours | Hours a human answers, plus evenings if online booking works | Calls to voicemail waste clicks |
| Bid strategy | Often maximize clicks or conversions with no cap | See [budget-and-bidding.md](budget-and-bidding.md) | Depends on conversion volume |
| AI Max / broad match | Offered at setup; Google began auto-upgrading campaigns using campaign-level broad match or automatically created assets in September 2026 ([Google](https://blog.google/products/ads-commerce/dsa-upgrade-to-ai-max-2026/)) | Off at launch | Needs conversion data you do not have yet |
| Auto-applied recommendations | Some on | All off | They add broad keywords and raise budgets without asking |
| Automatically created assets | On | Off | Google may write headlines you would not approve, and leaving it on can move the campaign to AI Max (row above) |

To pick the radius, export client ZIP codes from your booking software and count. Target the ZIPs that hold about 80% of active clients. Exclude ZIPs across a bridge, toll or rush-hour barrier that people do not cross for a groom.

## Account-level pieces to set once

- **Conversion actions**: booked appointment (primary), qualified call (primary), form or text (primary), everything else secondary. Details in [conversion-tracking.md](conversion-tracking.md).
- **Account-level negative keyword list**: the list in [keywords-and-negatives.md](keywords-and-negatives.md). Account-level negatives also apply to Performance Max search inventory ([Google](https://support.google.com/google-ads/answer/15726455)).
- **Assets at account level**: business name, logo, location (linked Business Profile), call, sitelinks, callouts. They then attach to every campaign.
- **Auto-tagging** on, so clicks carry the Google click ID for conversion matching.
- **Linked accounts**: Google Business Profile, GA4.

## Naming convention

`Channel – Theme – Brand/NB – Geo`, for example `Search – Grooming – NB – Plano`. Ad groups: `NB – Nail Trim`. Consistent names make monthly reports readable and match the [UTM conventions](../marketing-analytics-attribution/utm-conventions.md).

## Variations

**Mobile groomer.** Same structure, but ad group 1 becomes "Mobile grooming" and the location target is your route ZIPs, not a circle. If you run different areas on different days, use one campaign per zone only when each zone gets at least $10 a day; otherwise one campaign and decline far leads.

**Home-based solo.** One campaign, two ad groups (general, one specialty), $10-$15 a day, schedule limited to hours you can reply. Pause the campaign the week your book fills.

**Multi-location.** One non-brand campaign per location, each with its own radius, budget and location asset, sharing one negative list and one set of ad templates. Add each location's radius as a negative location in neighboring campaigns where they overlap, so locations do not bid against each other. One brand campaign covers all. Governance questions belong in [franchise and multi-location marketing](../franchise-multi-location-marketing/).

## When to add a campaign

Add a second non-brand campaign only when one of these is true:

- A service deserves its own budget because its economics differ (for example a $25 nail trim versus a $110 full groom).
- A second geography needs a different budget or schedule.
- You are testing Performance Max and want its spend fenced off.

## Pre-launch structure check

- [ ] Campaign type is Search; Display and partners off
- [ ] Location set to presence only; radius matches client ZIPs
- [ ] Schedule matches answering hours
- [ ] Each ad group has one theme, 5-15 phrase/exact keywords, one RSA, one matching landing page
- [ ] Brand keywords only in the brand campaign; brand name added as a negative in non-brand
- [ ] Account negative list applied
- [ ] Conversions recording in test
- [ ] Auto-applied recommendations off

## How a groomer makes money with this

- Build two campaigns, not ten. A $600 a month budget concentrated in one non-brand campaign gathers data fast enough to improve; the same budget across five does not.
- Switch location targeting to presence-only before the first click. This single setting commonly removes the out-of-area clicks that small accounts pay for (unsourced observation).
- Split ad groups by what the searcher wants so the ad and page can say "nail trims, walk in, $20" to the nail-trim searcher.
- Keep brand separate so the report shows the true cost of winning strangers.
- Re-check the defaults table quarterly; Google re-enables automated options during interface updates (unsourced observation).
