---
title: Windsor.ai plugin and MCP server (Windsor.ai)
domain: skills
type: analytics-and-reporting
angle: windsor-ai--claude-plugin
skill_name: windsor-ai (plugin; skills include windsor-insights, google-business-profile, google-analytics-4, performance-review)
publisher: Windsor.ai
source_url: https://github.com/windsor-ai/claude-windsor-ai-plugin
kind: claude-plugin
runs_on: [claude-code, cowork, any-mcp-client]
requires: [Windsor.ai account (OAuth), source accounts connected inside Windsor.ai]
licence: MIT (plugin); Windsor.ai service is proprietary
cost: "free plan: 1 data source, 1 account; Basic $23/mo (3 sources); Standard $118/mo (7 sources), monthly billing, per windsor.ai/pricing on 2026-12-24"
maintenance: "2 stars, last push 2026-12-23; listed in the official Claude Code plugin marketplace (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results, run-ads, get-found, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--marketing-data-pipes-mcp.md, google--analytics-mcp.md, anthropic-marketing--performance-report.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Windsor.ai plugin and MCP server (Windsor.ai)

## What it is

The official Claude Code plugin from Windsor.ai, a marketing-data connector company ([repository](https://github.com/windsor-ai/claude-windsor-ai-plugin); listed in the official plugin marketplace as `windsor-ai`). It bundles a remote MCP server at `mcp.windsor.ai`, 87 skill files, 16 slash commands and five analyst sub-agents. The README, the `windsor-insights` and `google-business-profile` skills and the `/performance-review` and `/review-replies` commands were read, along with the plugin's local-business variant.

## What it does

One sign-in gives an agent read access to whatever the user has connected inside Windsor.ai: the README claims 350+ sources, including Google Ads, Meta Ads, GA4, Search Console, **Google Business Profile**, Instagram, Facebook Pages, Stripe and QuickBooks. It reports, ranks, compares and trends that data. It can also make changes (pause campaigns, change budgets, reply to Google reviews, publish posts, edit a Business Profile), each only after showing the change and receiving a yes. On a Business Profile the actions cover posts, review replies, photos, services, categories, hours and address; a new reply replaces the old one, and an address change can trigger Google re-verification.

## Trigger conditions

Slash commands such as `/performance-review`, `/campaign-report`, `/wasted-spend`, `/social-report`, `/revenue-report`, `/review-replies`; or any request for a report, ranking or trend from a connected source, which loads `windsor-insights` or a platform skill.

## Inputs and outputs

Input: a plain-language question and a date range (default last 30 days against the previous 30). Output: a written report in chat with headline numbers, percentage change, top and bottom items, and for `/performance-review` three findings that deserve action.

## Tools and connectors required

A Windsor.ai account and OAuth sign-in. Each source (the Business Profile, the ad account) must first be connected in Windsor.ai. Without the account the plugin does nothing; it has no paste-your-data mode.

## Method it encodes

The skills are mostly guardrails for reading platform data correctly:

- **Discover before querying.** List connected accounts, read the field list, never guess a field or account ID.
- **Smallest useful read**: a small shared field set per source, then compare in the answer.
- **Compute efficiency from raw fields** (cost per conversion as spend divided by conversions) and say when a denominator is zero.
- **Label numbers as platform-reported** and do not present cross-platform figures as like for like, because attribution windows differ.
- **Platform quirks spelled out**: Google Ads fields stored in micros; unique-reach metrics that must not be summed across days; GA4 has no cost data; Search Console lags two to three days; a store and an accounting system both count the same sale.
- **Business Profile specifics**: impressions are Maps plus Search; "clicks" means call clicks plus website clicks; rating and review count come in both in-range and all-time versions.
- **Read, propose, confirm, execute** for every write, with new campaigns created paused.

## Quality and depth

Deep on data-reading correctness, light on marketing judgment. It will tell a groomer accurately how many calls the profile produced; it will not say whether that is good. The repository has only 2 stars, which reflects distribution through the marketplace rather than GitHub; the vendor pushed the day before observation.

## Maintenance, licence and cost

Plugin code MIT. The service is paid with a free tier: after a 30-day trial the free plan keeps one data source and one account; the pricing page says every destination, including Claude and MCP access, is on every plan. Read and write actions are on every plan. The free plan reaches back only 30 days. Basic at $23 per month covers three sources. The `windsor-insights` skill states reads are available on the free plan.

## Fit for a grooming business

The best-fitting live connector found in this category, for one reason: it reads **Google Business Profile performance and reviews**, the data source that matters most to a local groomer and the one no official Google MCP server covers. Three sources on the Basic plan (Business Profile, Google Ads, GA4 or Meta) cover a typical salon's entire marketing footprint.

Limits. It does not read grooming software: no MoeGo, Gingr or DaySmart connector was seen. It does read **Square** ([connector page](https://windsor.ai/documentation/connectors/square/)), read-only: payments, orders, customers, refunds, team and loyalty, with no bookings table listed. So average ticket can come from Square, but rebook and no-show rates still need an export or the [Square connector](../pet-specific/square--mcp-server.md). CallRail is also read-only here. The write actions are powerful; a non-technical owner should stay with the read-only commands at first (the `/optimization-review` command is described as read-only and safe to run unattended). It is a third party holding tokens for the ad accounts and the Business Profile, which is a trust decision. For multi-location owners the Portfolio Analyst agent returns one row per location.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Pull Business Profile calls, direction requests and website clicks monthly next to new-client counts from the booking software; a fall in calls with steady impressions points to a listing problem, not a demand problem ([GBP and local SEO](../../03-pet-marketing/google-business-profile-local-seo/_overview.md)).
- Run `/wasted-spend` in read mode on Google Ads once a month and approve negative keywords one by one.
- Use `/review-replies` to clear unanswered Google reviews, approving each one yourself. Do not confirm details of a visit or a pet, and handle any claim of injury by phone, after speaking to your insurer; unanswered reviews are a visible cost to conversion.

Example prompt:

> /performance-review for last month versus the month before, for my Google Business Profile, Google Ads and Instagram. Read only, change nothing. Give me calls, direction requests, website clicks, new reviews and average rating, ad spend and conversions, and tell me the three things that most deserve my attention. I will add new-client numbers from my booking software afterwards.
