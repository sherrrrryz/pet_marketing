---
title: campaign-analytics (alirezarezvani/claude-skills)
domain: skills
type: analytics-and-reporting
angle: alirezarezvani--campaign-analytics
skill_name: campaign-analytics
publisher: Alireza Rezvani (alirezarezvani)
source_url: https://github.com/alirezarezvani/claude-skills/blob/main/marketing-skill/skills/campaign-analytics/SKILL.md
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli]
requires: [Python 3 (standard library only); data converted to the skill's JSON format]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; skill metadata version 1.0.0, updated 2026-02-06 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its six reference files or three scripts"
jobs: [report-results, run-ads]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--attribution.md, coreyhaines31--analytics.md, anthropic--xlsx.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/paid-search/benchmarks.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# campaign-analytics (alirezarezvani/claude-skills)

## What it is

A script-backed skill in Alireza Rezvani's large `claude-skills` collection ([source](https://github.com/alirezarezvani/claude-skills/blob/main/marketing-skill/skills/campaign-analytics/SKILL.md)). Unlike most skills in this category it ships code: three Python command-line tools, three reference guides (attribution models, channel benchmarks, funnel optimization), report templates and sample data. The `SKILL.md` was read in full; the scripts and references were seen in the tree and described from the skill text, not opened.

The same pack contains a sibling, `analytics-tracking`, a GA4 and Tag Manager setup, audit and debug skill with its own tracking-plan generator script. Its opening section was read. It covers the same ground as [coreyhaines31--analytics.md](coreyhaines31--analytics.md), uses the same object-action naming rule and reads the same product-marketing context file, so it is not given its own file here.

## What it does

Calculates campaign performance from the user's own numbers: return on ad spend, cost per acquisition, cost per lead, ROI, click-through and conversion rates; multi-touch attribution under five rule-based models; and funnel drop-off with bottleneck detection.

## Trigger conditions

When the user asks which channel or ad is working, where spend is wasted, why conversions dropped, or shares campaign numbers for analysis.

## Inputs and outputs

Input: **JSON files only**, in one of three shapes. A campaign list (name, channel, spend, revenue, impressions, clicks, leads, customers); a funnel (stage names and counts); or a set of customer journeys, each a time-stamped list of touchpoints with a converted flag and revenue. Output: a text table or JSON from each script, and markdown reports from the templates.

## Tools and connectors required

Python 3 with no extra packages. No connectors: the skill states it analyses static snapshots and has no live data connection. An agent without code execution cannot use it as designed.

## Method it encodes

- A fixed three-step sequence: attribution first, then funnel, then ROI, with attribution results deciding which channels get funnel attention.
- Five attribution models (first-touch, last-touch, linear, time-decay with an adjustable half-life, position-based) and an instruction to compare at least three rather than trust one.
- Funnel analysis that reports stage-to-stage conversion, the largest absolute and relative drops, and segment comparisons.
- ROI calculation that flags campaigns against benchmark thresholds.
- Practices it insists on: benchmark against your own history before industry figures, include creative, tooling and labour in cost, match the time-decay window to the sales cycle.
- A candid limitations list: no significance testing, single currency, no cross-device handling, simplified decay.

## Quality and depth

Medium. The strength is determinism: the same input gives the same numbers, which a language model doing arithmetic in its head does not guarantee. The weakness is the input contract. Real data arrives as CSV exports, not journey JSON, and the multi-touch models need per-customer touch sequences almost no small business has. Skill metadata shows version 1.0.0, last updated in February 2026, so it is stable rather than fast-moving.

## Maintenance, licence and cost

MIT, free. Repository at 31,597 stars, pushed 2026-12-05.

## Fit for a grooming business

Partial. The **ROI calculator** and the **funnel analyzer** fit: a groomer has spend per channel, clicks, leads (calls, forms, messages), new clients and revenue, and has a natural funnel (profile views, calls or booking starts, booked, showed, rebooked). An agent can convert a small table into the required JSON, so the owner never sees the format. The **attribution analyzer** does not fit; a groomer has one recorded source per client, not a sequence of touches, and should use the interpretation approach in [coreyhaines31--attribution.md](coreyhaines31--attribution.md) instead.

Baggage: benchmark files are written for general digital campaigns, not local services; "revenue" per campaign will understate grooming value unless repeat visits are included, since a groomer's return comes from the third and fourth visit. Feed it what you keep from a new client over the first year, after groomer pay and supplies, not the first ticket and not full revenue. Not useful to a home-based groomer who does no paid marketing.

## How a groomer makes money with this

- Before using it, have someone technical read the three scripts (we did not) and keep that exact version.
- Run the funnel analyzer on the booking path each quarter. The biggest relative drop tells you where to work: if most profile viewers never call, fix the listing; if most callers never book, fix phone handling ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Run the ROI calculator with first-year client value after groomer pay and supplies. A channel that loses money on the first $75 groom may pay back over a year, but only if those clients do return, so check your own second-visit rate before adding spend and set a stop limit.
- Use the "include all costs" rule: add the hours you spend on social content at your own hourly rate before calling it free.

Example prompt:

> Use the campaign-analytics scripts. Convert this table to the JSON they need and run the ROI calculator and funnel analyzer. Channels last quarter: Google Ads $1,260 spend, 61 calls or bookings started, 34 new clients; Meta $540, 22 started, 9 new clients; Nextdoor $150, 8 started, 6 new clients. First-year revenue per new client is $640; use only the half I keep after groomer pay and supplies. Funnel: 2,900 profile views, 410 calls or booking starts, 180 booked, 164 showed, 97 rebooked. Tell me the weakest step, which channel could take a small increase, and the point at which I should stop.
