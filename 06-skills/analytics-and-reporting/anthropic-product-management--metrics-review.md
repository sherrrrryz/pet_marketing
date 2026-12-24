---
title: metrics-review (Anthropic product-management plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-product-management--metrics-review
skill_name: metrics-review
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none; optional product-analytics connector]
licence: Apache-2.0
cost: free
maintenance: "installed product-management plugin v1.2.0; parent repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, anthropic-marketing--performance-report.md, cluster--digital-marketing-pro-reporting.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/retention-loyalty-memberships/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# metrics-review (Anthropic product-management plugin)

## What it is

A skill in Anthropic's `product-management` plugin (installed v1.2.0; [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). One `SKILL.md` of about 2,800 words. It is the product-team sibling of the marketing plugin's [performance-report](anthropic-marketing--performance-report.md): the same scorecard idea, but organised around the health of the business rather than the performance of channels.

## What it does

Runs a weekly, monthly or quarterly metrics review: gathers the numbers, arranges them in a hierarchy, reads trends, and writes a review with a scorecard, bright spots, concerns, recommended actions and caveats.

## Trigger conditions

`/metrics-review`, or a request for a periodic metrics review, an explanation of a sudden spike or drop, a comparison against targets, or a scorecard with recommended actions.

## Inputs and outputs

Input: period, metrics in focus, targets, and any known events (launches, outages, seasonality). Data comes from a product-analytics connector or from the user as a pasted table, screenshot or description. Output: a markdown review with a scorecard table (metric, current, previous, change, target, status), trend commentary and a short action list. It offers to follow up with a dashboard spec or a reusable template.

## Tools and connectors required

None. The connector slot is product analytics (Amplitude is the plugin's default), which a groomer will not have.

## Method it encodes

- **A three-level metric hierarchy.** One North Star metric at the top; "L1" health indicators across acquisition, activation, engagement, retention, revenue and satisfaction; "L2" diagnostic metrics used only to explain movement in L1. If the user has no hierarchy, the skill has the agent help define one before reviewing anything.
- **Per-metric reading**: current value, direction, versus target, whether the change is accelerating, anomalies.
- **Cross-metric reading**: which metrics move together, which lead and which lag, and whether an aggregate change is really one segment.
- **Actions in four kinds**: investigate, experiment, invest, set an alert.
- **Always state caveats**: known data problems, events that break comparability, and metrics that should be tracked but are not.
- Supporting sections on OKR-style target setting, review cadences and dashboard anti-patterns.

## Quality and depth

Medium-deep, well structured. The hierarchy and the leading-versus-lagging idea are its distinctive contribution. The metric definitions (daily and monthly active users, activation, feature adoption) are software-product concepts with no grooming meaning.

## Maintenance, licence and cost

Apache-2.0, free, Anthropic-maintained.

## Fit for a grooming business

The vocabulary is wrong and the structure is right. A groomer drowning in numbers benefits from being forced to pick one North Star and a handful of health indicators. A workable translation:

| Level | Grooming version |
|---|---|
| North Star | Completed grooms per week from clients on a recurring schedule |
| Acquisition | New clients per month by source; cost per booked new client |
| Activation | Share of new clients who book a second visit within 8 weeks |
| Retention | Rebook rate; clients lapsed more than 10 weeks |
| Revenue | Average ticket; revenue per groomer-hour |
| Satisfaction | Review count and rating; complaints or redo grooms |
| Diagnostic | No-show rate by slot; add-on attach rate; utilization by groomer |

The North Star above is a suggestion, not something the skill supplies. The leading-indicator idea is directly useful: rebook-at-checkout rate this week predicts revenue six weeks out. Choose this skill over performance-report when the question is "is the business healthy" and performance-report when the question is "what did marketing do". Do not run both monthly; they produce two overlapping scorecards.

## How a groomer makes money with this

- Pick the North Star and manage to it. A salon that watches recurring-schedule grooms rather than monthly revenue sees a retention problem six to eight weeks before the revenue dip ([retention](../../01-marketing/retention-loyalty-memberships/_overview.md)).
- Use "activation" (second visit within 8 weeks) as the test of every acquisition source; a new client who never returns rarely repays what it cost to acquire them ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Use the "metrics we should track but do not" caveat as a to-do list for the booking software settings.

Example prompt:

> /metrics-review Monthly review for my two-groomer salon. North Star: completed grooms from clients on a recurring schedule. Health metrics: new clients by source, second-visit rate, rebook rate, average ticket, revenue per groomer-hour, Google rating and review count. Numbers for this month, last month and my targets are pasted below. Tell me which metric is the earliest warning sign and what to do this week.
