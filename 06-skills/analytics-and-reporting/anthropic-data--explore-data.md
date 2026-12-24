---
title: explore-data (Anthropic data plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-data--explore-data
skill_name: explore-data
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
related: [comparison.md, anthropic-data--analyze.md, anthropic-data--validate-data.md, anthropic--xlsx.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# explore-data (Anthropic data plugin)

## What it is

The dataset-profiling skill in Anthropic's `data` plugin (installed v1.1.1; [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). About 1,700 words in one `SKILL.md`. Runs in Cowork, Claude Code and plugin-enabled Claude apps.

## What it does

Produces a data profile of a table or an uploaded file before any analysis is attempted: shape, what one row represents, column types, null rates, value distributions, quality problems, relationships between columns, and a short list of analyses worth running next.

## Trigger conditions

`/explore-data <table or file>`, or whenever the agent meets an unfamiliar table or file, needs null rates and distributions, suspects duplicates, or has to decide which columns to analyse.

## Inputs and outputs

Input: a warehouse table name, or a file. The skill names CSV, Excel, Parquet and JSON. Output: a markdown profile with an overview (rows, columns by type, date range), a column table, a list of quality issues with severity, and three to five recommended follow-up analyses.

## Tools and connectors required

None for files, beyond a code-execution environment to load them. A warehouse connector is optional.

## Method it encodes

- **Establish the grain first.** How many rows, one row per what, what the key is and whether it is unique, how far back the data goes.
- **Classify every column** as identifier, dimension, metric, temporal, text, boolean or structural.
- **Profile by type.** All columns: nulls, distinct counts, most and least common values. Numbers: min, max, mean, median, spread, percentiles, zeros and negatives. Text: length, empties, case and whitespace consistency. Dates: range, future dates, gaps.
- **Flag quality problems with thresholds.** Nulls above 5% warn and above 20% alert; duplicates on the natural key; placeholder values; skew that would distort averages; mixed-case categories.
- **A four-part quality framework**: completeness (four bands from complete to sparse), consistency (the same thing spelled several ways, end before start, status says complete but the completion date is empty), accuracy red flags (placeholders, a suspiciously dominant default, round-number bias) and timeliness.
- **Then suggest dimensions, metrics and analyses** rather than running them.

It deliberately stops before conclusions; its job is to prevent analysis on a file nobody has looked at.

## Quality and depth

Medium-deep and concrete; the thresholds and the cross-column consistency checks are real analyst practice. Examples are sized for warehouses (millions of rows). No scripts or evals.

## Maintenance, licence and cost

Apache-2.0, free, Anthropic-maintained.

## Fit for a grooming business

Grooming-software exports are exactly the messy files this skill was written for: referral source typed five ways ("Google", "google", "GMB", "Googel", blank), cancelled and no-show mixed in one status column, walk-ins with no client ID, a price of 0 for redo appointments, duplicate client records for the same household. Any KPI computed before those are found is wrong, usually in the flattering direction. Running this once per new export format is cheap insurance. The language of the output ("cardinality", "grain") is analyst jargon; ask for a plain-English summary. Fits every business type that has an export.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- The profile usually reveals that 20% to 40% of clients have no referral source recorded (unsourced estimate). That finding is the business case for adding one required question to the intake form, which is what makes cost per booked new client measurable at all.
- It surfaces duplicate client records, which inflate "new clients" and hide lapsed regulars who should be getting win-back messages ([retention](../../01-marketing/retention-loyalty-memberships/_overview.md)).
- It shows the true date range and gaps, so a "revenue is down" scare caused by a half-exported month is caught before it drives a discount.

Example prompt:

> /explore-data Attached is the client and appointment export from my grooming software, with phone numbers, emails, addresses, card details and vet notes removed. Before any analysis, tell me in plain English: what one row represents, which columns are unreliable, how many different spellings of each referral source exist, whether any clients appear twice, and which months look incomplete. Then list the five most useful questions this file can answer about rebooking and no-shows.
