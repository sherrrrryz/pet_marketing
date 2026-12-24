---
title: create-viz, data-visualization, statistical-analysis (Anthropic data plugin cluster)
domain: skills
type: analytics-and-reporting
angle: cluster--anthropic-data-viz-and-stats
skill_name: create-viz, data-visualization, statistical-analysis
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none; Python with matplotlib / seaborn / plotly in the agent's sandbox]
licence: Apache-2.0
cost: free
maintenance: "installed data plugin v1.1.1; parent repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-data--analyze.md, anthropic-data--build-dashboard.md, anthropic-data--validate-data.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# create-viz, data-visualization, statistical-analysis (Anthropic data plugin cluster)

## What it is

Three supporting skills in Anthropic's `data` plugin (installed v1.1.1; [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)), filed together because a groomer never calls them directly: `analyze` and `build-dashboard` pull them in. `create-viz` (about 770 words) is the command, `data-visualization` (about 1,300 words) is its reference knowledge, and `statistical-analysis` (about 1,550 words) is the reference for trends, outliers and significance. The first two overlap heavily.

## What it does

- **create-viz**: turns pasted, uploaded or queried data into one chart, saved as a PNG (or an interactive Plotly chart on request), with the code shown.
- **data-visualization**: tells the agent which chart type fits which relationship and supplies Python patterns for line, bar, histogram, heatmap and small multiples, plus number formatting and accessibility rules.
- **statistical-analysis**: describes how to summarize a distribution, read a trend, detect outliers, run a basic hypothesis test, and when not to trust a statistical claim.

## Trigger conditions

`/create-viz`, or any request to chart data, choose a chart type or produce a figure for a report. `statistical-analysis` loads when the task involves distributions, significance, anomalies, correlations or interpreting test results.

## Inputs and outputs

Input: data (pasted, uploaded, a DataFrame or query result) and a question. Output: a chart file with the generating code, or a written statistical reading with effect size and caveats.

## Tools and connectors required

A Python sandbox. No external connectors. Without code execution these skills reduce to advice.

## Method it encodes

**Charts.** A selection table maps the relationship to the chart: trend to line, category comparison to bar, ranking to horizontal bar, part-to-whole to stacked bar, distribution to histogram. Explicit prohibitions: pie charts only for fewer than six categories, 3D charts never, dual axes with caution. Format numbers the way people read them (percentages as percentages, currency abbreviated), sort bars by value, remove chart clutter, use colour-blind-safe palettes, and put the takeaway in the title.

**Statistics.** Report the median alongside the mean for skewed data. Use moving averages to smooth daily data before reading a trend. Detect outliers by standard statistical rules and investigate before deleting. For comparisons, the skill gives a test-selection table and insists on reporting effect size, a confidence interval and business impact, not just a p-value. Its sample-size rule of thumb is at least 30 events per group for proportions. A closing section lists the traps: correlation is not causation, multiple comparisons, Simpson's paradox, survivorship bias, and over-precision.

## Quality and depth

Medium. Sound, conventional analyst practice with usable code. Nothing here is marketing-specific. Examples are product metrics. No scripts shipped as files, no evals.

## Maintenance, licence and cost

Apache-2.0, free, Anthropic-maintained.

## Fit for a grooming business

Useful in the background, low as a direct tool. The valuable part for a groomer is the statistical caution, because grooming numbers are small. A salon that gets 25 new clients a month cannot tell a 40% rebook rate from a 52% one in a single month; the 30-events-per-group rule says so plainly. Before concluding that a new reminder text "worked" or that one groomer "has a retention problem", the agent should be told to apply this skill and say whether the sample is big enough. The chart rules matter only when a report needs one picture; for that, a line of revenue by month and a bar of new clients by source cover nearly everything.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Avoid expensive overreactions. A month with three extra no-shows is noise for a solo groomer; a quarter with a doubled rate is signal. Asking for the sample-size check stops policy changes (and client friction) based on noise.
- Use medians for average ticket when a few large dematting or hand-strip jobs skew the mean; price decisions should be based on the typical ticket ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- One clear chart in a lender, landlord or franchise conversation is worth more than a table.

Example prompt:

> Using the attached appointment export, chart my rebook rate by month for the last 18 months with a 3-month moving average. I changed my rebooking script in June. Tell me honestly whether the difference before and after is large enough, given my client counts, to say the script worked, and what else changed that could explain it.
