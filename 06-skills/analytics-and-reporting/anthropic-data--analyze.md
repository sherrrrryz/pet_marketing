---
title: analyze (Anthropic data plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-data--analyze
skill_name: analyze
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none; optional data-warehouse MCP]
licence: Apache-2.0
cost: free
maintenance: "installed data plugin v1.1.1; parent repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results, rebook-and-retain]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-data--explore-data.md, anthropic-data--validate-data.md, anthropic--xlsx.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# analyze (Anthropic data plugin)

## What it is

The general question-answering skill in Anthropic's `data` plugin (installed v1.1.1; source in [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). A short `SKILL.md` (about 700 words) that orchestrates the plugin's other skills. Runs in Cowork, Claude Code and plugin-enabled Claude apps.

## What it does

Takes a plain-language question about data and answers it at one of three depths: a quick lookup, a multi-dimensional analysis, or a formal report with methodology and caveats. It is the entry point; it hands off to `sql-queries` for query writing and `data-visualization` for charts.

## Trigger conditions

`/analyze <question>`, or any request to look up a metric, explain a trend or drop, compare segments over time, or prepare a data report.

## Inputs and outputs

Input: a question, plus data. If a warehouse connector is present the agent explores the schema and queries it. If not, the skill has the agent ask the user to paste results, **upload a CSV or Excel file**, or describe the schema. Output scales with depth: a direct number with context; or a lead finding with tables, charts, method notes and follow-up questions; or a full report with executive summary, methodology, findings, caveats and recommendations.

## Tools and connectors required

None for file-based work. The plugin pre-configures warehouse and notebook servers (BigQuery, Hex, Amplitude, Atlassian; Snowflake, Databricks and Definite are listed as placeholders without URLs). A groomer needs none of them. The agent does need a code-execution environment to read a CSV properly; in a chat without one it falls back to reasoning over pasted rows, which is unreliable beyond a few dozen lines.

## Method it encodes

1. **Classify the question** by complexity before doing anything, and decide the output form.
2. **Get the data** from a warehouse or from the user's file.
3. **Analyze**: aggregates, comparisons across time and segments, outliers; split complex questions into sub-questions.
4. **Validate before presenting.** Five named checks: row count sanity, unexpected nulls, magnitude, gaps in the time series, and whether subtotals add up to totals. Concerns become stated caveats.
5. **Present** in the form matched to depth, always leading with the finding.
6. **Chart only when a chart communicates better than a table.**

The built-in validation step is the main reason to prefer this over an unguided "here is my spreadsheet, what do you see".

## Quality and depth

Shallow by design: it is a router with a checklist. Its examples are SaaS (signups, support tickets, subscription metrics). The depth sits in the sibling skills ([explore-data](anthropic-data--explore-data.md), [validate-data](anthropic-data--validate-data.md), [statistics and charts](cluster--anthropic-data-viz-and-stats.md)). No scripts or evals.

## Maintenance, licence and cost

Apache-2.0, free, Anthropic-maintained.

## Fit for a grooming business

High, because it accepts a file and a plain question, which is the whole of a groomer's analytics stack. What a groomer must supply is the definitions: the skill has no idea that "rebooked" means a client left with a next appointment on the books, or that a no-show is a status value in the export. State the definition in the prompt (the KPI table in [_overview.md](_overview.md) gives wording) and name the columns. It will not know grooming benchmarks either. Best for owners with an appointment export from MoeGo, Gingr, DaySmart or Square; solo groomers with a paper book have nothing to feed it.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Ask "which acquisition source produced clients who came back a second time?" rather than "which source produced the most first visits". A source with half the volume and double the return rate is the one to fund ([cohort analysis](../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md)).
- Ask which day-and-time slots carry the most no-shows, then require a deposit for new bookings in those slots only, with the policy shown and accepted before booking.
- Ask for average ticket by breed size and by groomer to find where add-ons are not being offered.

Example prompt:

> /analyze Attached is my appointment export for the last 12 months (one row per appointment; columns: date, client_id, pet, service, price, status, groomer, referral_source). A client "rebooked" if they have another appointment within 8 weeks of a completed one. What is my rebook rate by month and by groomer, and which referral_source has the best second-visit rate? Tell me anything in the data that makes these numbers unreliable.
