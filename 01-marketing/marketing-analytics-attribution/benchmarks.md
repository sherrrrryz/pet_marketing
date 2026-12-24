---
title: Benchmarks and Reference Numbers for Tracking and Attribution
domain: marketing
type: marketing-analytics-attribution
angle: benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [metrics.md, tools-and-vendors.md, attribution-models-and-limits.md, ga4-basics.md, ../booking-funnel/benchmarks.md, ../paid-search/benchmarks.md, ../customer-lifetime-value-unit-economics/benchmarks.md, ../referrals-word-of-mouth/benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Benchmarks and Reference Numbers

Honest starting point: there is no reliable published benchmark for "what share of a grooming salon's clients comes from each channel." Your own lead log, after 90 days, is the benchmark. What can be sourced are the limits of the tools, the size of known measurement gaps, and prices. Channel cost and conversion benchmarks live in their own types: [paid-search/benchmarks.md](../paid-search/benchmarks.md), [booking-funnel/benchmarks.md](../booking-funnel/benchmarks.md), [referrals-word-of-mouth/benchmarks.md](../referrals-word-of-mouth/benchmarks.md).

## Does tracking pay? Survey evidence

| Finding | Number | Source |
|---|---|---|
| SMBs with formal customer-source tracking (analytics, CRM, promo codes) that grew revenue in 2025 | 51% | [PYMNTS Intelligence, 526 US SMBs](https://www.pymnts.com/smbs/2026/small-businesses-that-track-customer-sources-report-stronger-growth/) |
| SMBs relying on informal observation that grew revenue | 34% | Same |
| SMBs with no tracking that grew revenue | 22% | Same; correlation, not shown to be causal |
| Small business decision-makers "very confident" their marketing is effective, 2025 | 18%, down from 27% in 2024 | [Constant Contact](https://news.constantcontact.com/2025-09-03-The-State-of-Small-Business-Marketing-Effort-is-Up-While-Confidence-Has-Declined), 2,500 respondents in the US, Canada, UK and Australia, June 2025 |

## How far software and self-report can diverge

| Finding | Number | Source |
|---|---|---|
| Share of conversions software credited to web search (direct and organic) | 78% | [Refine Labs, 620 conversions, B2B](https://www.refinelabs.com/blog/attribution-mirage) |
| Share of self-reported mentions naming web search | 12% | Same |
| Share of self-reported mentions naming social, podcast, word of mouth, community | 85% | Same |
| Test sessions GA4 reported as direct or unknown (untagged links, 22 platforms) | About 1 in 5 of 1,861; TikTok 73 of 87 | SparkToro 2026 test, reported by [Search Engine Journal](https://searchenginejournal.com/dark-traffic-test-ga4-claude-slack-vimeo/601568) |

Treat these as direction and order of magnitude. Neither study is about local services.

## Tool limits that shape what you can know

| Limit | Value | Source |
|---|---|---|
| GA4 event and user data retention, standard property | 2 or 14 months; affects Explorations and funnel reports only; a change takes effect after 24 hours | [Google Analytics Help](https://support.google.com/analytics/answer/7667196?hl=en) |
| GA4 attribution models available | Data-driven; paid and organic last click; Google paid channels last click | [Google Analytics Help](https://support.google.com/analytics/answer/10596866?hl=en) |
| GA4 models removed | First click, linear, time decay, position-based (November 2023) | Same |
| GA4 conversion re-attribution | Credit can shift for up to 7 days after the key event | Same |
| GA4 key events per standard property | 30 | [Google Analytics Help](https://support.google.com/analytics/answer/12229528?hl=en) |
| GA4 cross-domain | Same tag ID required on every domain | [Google Analytics Help](https://support.google.com/analytics/answer/10071811?hl=en) |
| Google Search Console performance history | 16 months | [Google Analytics Help](https://support.google.com/analytics/answer/13682862?hl=en) |
| Search Console branded / non-branded filter | Data from March 2025; not offered to sites with few impressions | [Search Console Help](https://support.google.com/webmasters/answer/17011259?hl=en) |
| GBP "Calls" | Taps on the call button, not answered calls | [Google Business Profile Help](https://support.google.com/business/answer/9918094?hl=en) |
| GBP "Views" | Unique visitors; a person counts once per day | Same |
| GBP "Directions" | Unique requests after removing repeat taps, cancellations and spam | Same |
| GBP "Searches" terms | Updated monthly, up to 5 days to appear | Same |
| GBP chat and call history | Removed July 31, 2024. The tap count remains; the list of calls does not | [Google](https://support.google.com/business/answer/14919056) |
| Safari script-set cookie life | 7 days without a visit; 24 hours when click-ID tracking is detected | [WebKit](https://webkit.org/tracking-prevention/) |
| Google Ads website call conversions | Attributable up to 60 days after the ad click | [Google Ads Help](https://support.google.com/google-ads/answer/6197479?hl=en) |
| Google Ads click-through window | 30 days by default; settable up to 90 depending on source | [Google Ads Help](https://support.google.com/google-ads/answer/3123169?hl=en) |
| Meta default attribution, website conversions | Commonly reported as 7-day click plus 1-day view | Search summary of [Jon Loomer Digital](https://www.jonloomer.com/meta-ads-attribution-2026/); page blocked, and Meta's help page did not load its text |

Practical consequence: because GA4 Explorations, Search Console and GBP each hold limited history, copy the monthly figures you care about into your own spreadsheet. The spreadsheet is the only permanent record.

## Prices

| Item | Price | Source |
|---|---|---|
| GA4, Search Console, GBP Performance | $0 | Vendor products; no fee at small-business scale (model knowledge) |
| CallRail entry plan | $50/month listed; 5 local numbers, 250 local minutes | [CallRail pricing](https://www.callrail.com/pricing) |
| CallRail extra local number / minute | $3 / about $0.05 | Same |
| WhatConverts plans | $40, $60, $100, $160 a month, shown with annual billing and a $30 monthly usage credit; monthly-billing price not shown | [WhatConverts](https://www.whatconverts.com/pricing/) |
| Data Studio (called Looker Studio until April 2026) | Free; Pro lists at $9 per user per project per month | [Google Cloud](https://cloud.google.com/data-studio); rename date per trade coverage |

Prices change; confirm on the vendor page before buying.

## Working targets for your own system (all unsourced)

| Measure | Starting target |
|---|---|
| Source captured on new clients | 90%+ |
| Unknown + Other | Under 10% to 15% |
| Lead log versus booking software new-client count | Within 5% |
| Time to notice a broken channel or link | Under 7 days |
| Owner time on measurement | About 10 min a week plus 30 min a month |
| Measurement cost as share of marketing spend | About 5% to 10% |
| Minimum data before a cut-or-grow decision | A rolling quarter, or about 10+ new clients from the channel |

## Typical source mix: what to expect, with caution

No sourced figure exists for groomers. As an unsourced expectation for an established neighborhood salon: referrals and repeat-household word of mouth plus Google's free listing together usually account for well over half of new clients, with paid channels, drive-by and partners making up the rest. A new shop, a mobile operator in a wide service area, or a heavily advertised franchise will look different. Compare your mix to your own prior quarters, not to this paragraph. Pet-owner channel research belongs in [../../03-pet-marketing/](../../03-pet-marketing/).

## How a groomer makes money with this

- Export or hand-copy last month's GBP, Search Console and GA4 figures into your sheet every month; the free tools forget, and year-over-year comparisons are how you judge seasonal spend.
- Set GA4 retention to 14 months now to keep the option of a same-month-last-year look.
- Use the price table to size the stack: under about $500 a month in ads, stay at $0 in tools.
- Build your own 90-day source-mix benchmark and compare each new quarter to it, rather than chasing someone else's averages.
