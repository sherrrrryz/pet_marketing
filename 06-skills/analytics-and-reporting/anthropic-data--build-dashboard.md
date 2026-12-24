---
title: build-dashboard (Anthropic data plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-data--build-dashboard
skill_name: build-dashboard
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none; optional data-warehouse MCP]
licence: Apache-2.0
cost: free
maintenance: "installed data plugin v1.1.1; parent repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-marketing--performance-report.md, anthropic--xlsx.md, cluster--anthropic-data-viz-and-stats.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# build-dashboard (Anthropic data plugin)

## What it is

The dashboard builder in Anthropic's `data` plugin (installed v1.1.1; [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). The longest skill in the plugin at about 2,700 words, most of it HTML, CSS and JavaScript patterns. Runs in Cowork, Claude Code and plugin-enabled Claude apps.

## What it does

Generates one self-contained HTML file that opens in any browser and shows KPI cards, charts, filters and a sortable table. No server, no BI subscription, no login.

## Trigger conditions

`/build-dashboard`, or a request for an executive overview with KPI cards, a shareable report file from query results, a monitoring snapshot, or several charts with filters in one page.

## Inputs and outputs

Input: a description of the dashboard and its audience, plus data from a live query or from pasted or uploaded data. Output: a single `.html` file with the data embedded as JSON, saved with a descriptive name and opened for the user.

## Tools and connectors required

None. It loads Chart.js from a public CDN, so charts need an internet connection when the file is opened. A warehouse connector is optional; pasted or uploaded data is an explicitly supported path.

## Method it encodes

- **Requirements first**: purpose, audience, key metrics, dimensions to filter by, data source.
- **A standard layout**: header and filters on top, a row of KPI cards, charts in a grid, a detail table at the bottom.
- **A base template and component patterns** the agent copies: KPI card with value and change versus prior period, line, bar and doughnut charts, dropdown and date-range filters, combined filter logic that re-renders every chart, and a sortable table.
- **A colour and layout system** in CSS variables with responsive breakpoints.
- **Performance rules by data size**: embed small sets directly, pre-aggregate larger ones before embedding, cut animations and cap table rows for big ones.
- **Everything in one file** so it can be emailed or dropped in a shared folder.

It is opinionated about structure and silent about which metrics belong on the page; that is left to the user.

## Quality and depth

Deep on implementation, with working code patterns rather than advice. No scripts, tests or evals. The data is a snapshot baked into the file: next month means regenerating, not refreshing. Because the dataset is embedded in the HTML, anyone who receives the file receives the underlying rows.

## Maintenance, licence and cost

Apache-2.0, free, Anthropic-maintained.

## Fit for a grooming business

Strong for the owner who wants something to look at, and for a multi-location owner who wants a location filter. A year of appointments for a busy salon is a few thousand rows, far below the skill's large-data thresholds. Two cautions. First, an appointment export contains client names and phone numbers; tell the agent to aggregate before embedding so the file holds monthly totals, not people. Second, a dashboard is not a decision. A solo groomer is better served by the one-page written report from [performance-report](anthropic-marketing--performance-report.md); the dashboard earns its place once there are two or more groomers or locations to compare.

## How a groomer makes money with this

- Put revenue per groomer-hour beside utilization for each groomer. The gap between the best and the median groomer is usually a scheduling or add-on habit that can be taught ([capacity and scheduling](../../02-pet-grooming/capacity-scheduling/_overview.md)).
- Add a filter for referral source on the new-client and rebook charts, so the marketing budget follows the sources that produce repeat clients.
- Share the file with a manager monthly; the same seven cards every month create accountability without a BI tool subscription.

Example prompt:

> /build-dashboard From the attached 12-month appointment export, build a one-page dashboard for me as owner: KPI cards for new clients, rebook rate, no-show rate, average ticket and revenue per groomer-hour (this month vs last); a line chart of revenue by month; a bar chart of new clients by referral source; a table by groomer. Add filters for location and groomer. Aggregate to monthly totals before embedding so no client names or phone numbers are in the file.
