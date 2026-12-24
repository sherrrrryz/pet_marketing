---
title: performance-report (Anthropic marketing plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-marketing--performance-report
skill_name: performance-report
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none; optional Supermetrics or Amplitude connector]
licence: Apache-2.0
cost: free
maintenance: "installed marketing plugin v1.2.0; parent repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results, run-ads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic--xlsx.md, anthropic-data--analyze.md, cluster--digital-marketing-pro-reporting.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# performance-report (Anthropic marketing plugin)

## What it is

One of the eight skills in Anthropic's `marketing` knowledge-work plugin (installed here as v1.2.0; open source in [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). It is a single `SKILL.md` of roughly 3,000 words with no scripts or reference files. It runs wherever the plugin is installed: Cowork, Claude Code, and the Claude apps that load plugins.

## What it does

Turns a set of marketing numbers into a structured written report: executive summary, a metric table with prior period, target and status, trend commentary, wins, misses, insights, prioritized recommendations and next-period focus. It also carries a metric glossary (email, social, paid, SEO, content, pipeline), cadence templates (weekly, monthly, quarterly), a short attribution primer and an optimization framework.

## Trigger conditions

Loads when the user runs `/performance-report` or asks for a marketing report, campaign results, a channel summary or a metrics recap for a week, month or quarter.

## Inputs and outputs

Inputs: report type (campaign, channel, content, overall, custom), time period, optional comparison period and audience. Data comes from a connected marketing-analytics or product-analytics tool, or from the user. Without a connector the skill tells the agent to ask the user to paste or share data and explicitly accepts spreadsheets, CSV, described screenshots or just the key numbers.

Output: a markdown report with tables, bolded key numbers, an eight-part structure and an optional appendix. It finishes by offering a slide summary, a stakeholder email, a deeper dive or a reusable template.

## Tools and connectors required

None required. The plugin's `.mcp.json` pre-wires Supermetrics (`~~marketing analytics`) and Amplitude (`~~product analytics`); `CONNECTORS.md` names Google Analytics, Mailchimp and Semrush as alternatives. With nothing connected it degrades cleanly to pasted or uploaded numbers, which is the realistic mode for a groomer.

## Method it encodes

- **Fixed report skeleton.** Summary first (two or three sentences, one headline metric, one win, one concern), then a table of metric, this period, prior period, change, target and status, with three status levels (on track, at risk, off track).
- **Default metric sets per report type.** The "overall" set is leads, MQLs, pipeline and CAC: B2B vocabulary.
- **Trend rules.** Look for direction over four or more periods, inflection points, seasonality, anomalies and leading indicators. Chart 8 to 12 points before calling a trend. Forecasts built on fewer than 12 points are flagged low confidence and given as ranges.
- **Recommendations format.** Each one states what, why (tied to a data point), impact, effort and priority, then lands in an impact-by-effort 2x2.
- **Attribution stance.** Start with last-touch if nothing exists, compare first- and last-touch, treat "how did you hear about us" as qualitative colour, and treat all attribution as directional.
- **Dashboard principles.** Business metrics before vanity metrics, always show comparison context, keep it to one page, match update cadence to decision cadence.

It does not tell the agent how to compute anything from row-level data; it assumes the numbers arrive already aggregated.

## Quality and depth

Medium depth, well organized, generic. Strong as a formatting and completeness checklist. Weak on calculation discipline (no instruction to recompute or reconcile totals) and its benchmark ranges for email are unsourced general figures. No evals or scripts. Its B2B funnel vocabulary (MQL, SQL, pipeline velocity) is noise for a local service business.

## Maintenance, licence and cost

Apache-2.0, free, maintained by Anthropic in a repo pushed within the last week of observation.

## Fit for a grooming business

The skeleton transfers almost unchanged: a groomer's monthly report is exactly "headline number, table with last month and target, what worked, what did not, three things to do". What has to change is the metric set. Replace the default "overall" metrics with the grooming KPIs defined in [_overview.md](_overview.md): rebook rate, new clients by source, no-show rate, average ticket, revenue per groomer-hour, cost per booked new client, review count and rating. The skill will not derive those from an appointment export on its own; pair it with [anthropic--xlsx.md](anthropic--xlsx.md) or [anthropic-data--analyze.md](anthropic-data--analyze.md) to compute them, then let this skill write the page. Suits every business type; multi-location owners get the most from the status column.

## How a groomer makes money with this

- Run it on the first Monday of each month with last month's numbers and a target column. The "off track" rows are the agenda for the month.
- Force the recommendations into the 2x2 and do only the "high impact, low effort" cell. For most salons that is a rebooking script or a no-show deposit, not a new channel (see [customer lifetime value and unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Keep the same table every month so a slipping rebook rate is visible within two reports instead of two quarters.

Example prompt:

> Write my monthly performance report for November. Use these KPIs only: new clients by source, rebook rate, no-show rate, average ticket, revenue per groomer-hour, cost per booked new client, Google review count and rating. Numbers for November and October are in the attached sheet; my targets are in column D. One page, plain language, three actions at the end.
