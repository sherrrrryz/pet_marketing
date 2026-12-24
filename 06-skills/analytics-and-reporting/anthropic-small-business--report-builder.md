---
title: report-builder (Anthropic Small Business plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-small-business--report-builder
skill_name: report-builder
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/report-builder
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none (CSV or XLSX upload works); optional ledger, HubSpot, Square / Stripe / PayPal, Shopify, Ramp or Expensify; a code sandbox to build the workbook]
licence: Apache-2.0
cost: free (needs a paid Claude plan)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic--xlsx.md, anthropic-marketing--performance-report.md, anthropic-data--validate-data.md, anthropic-small-business--business-pulse.md, anthropic-small-business--growth-pulse.md, cluster--anthropic-small-business-briefs-and-reports.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../01-marketing/marketing-analytics-attribution/_overview.md, ../../03-pet-marketing/marketing-metrics-and-benchmarks/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# report-builder (Anthropic Small Business plugin)

## What it is

A skill in Anthropic's `small-business` plugin that turns a plain description of a recurring report into a saved definition you can rerun. Source: [SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/report-builder/SKILL.md) and five reference files, all read in full.

## What it does

Looks for a saved definition, turns your description into a specification, confirms it once, pulls the data, checks the arithmetic, delivers the report and saves the definition.

## Trigger conditions

Any request for a report, dashboard or recurring numbers, including "same report as last time". It should also fire when you list numbers to track without saying "report".

## Inputs and outputs

In: a description, plus connected sources or an uploaded CSV or Excel file. Out, in this order: a chat summary with at most three findings; an Excel workbook with a summary tab, a tab per group of numbers and the raw data last; and a web page with the headline figures.

## Tools and connectors required

None. An uploaded export is treated as a full mode, not a fallback. It records how your file's columns map to the report, so the next export can reuse them, and it names a missing column instead of quietly dropping the number. Accounting software, Square, Stripe, PayPal, HubSpot and Shopify can feed it directly.

## Method it encodes

- **Never re-interview.** Saved definitions are read first on every run.
- **Every number has a written formula and a source.** The specification also fixes grouping, comparison, period and cadence. If you ask for many unrelated numbers, it suggests two reports.
- **Two questions nearly every time:** what period each run covers, and what a percentage is measured against.
- **Four checks before you see anything:** a part month compared with a full one; the same sale counted in two systems; a group with no activity shown as zero, not dropped; rows that do not add up to the total.
- **One source for revenue.** Others supply detail only.
- **Summary before table.** Each number carries its comparison, and the outlier is named.
- **No invented numbers.** A failed source is marked "n/a" and named.

## Quality and depth

Medium-deep and practical. Two limits matter. **You may have to keep the memory yourself:** the skill's folder is usually read-only, so it writes a `report-definitions.md` file and tells you to bring it back next time. **Nothing runs on its own:** the skill's wording suggests a schedule is set, but the plugin's shared rules say it has no scheduler, so create a scheduled task or a calendar reminder. It also has no library of numbers to watch. It knows how to repeat a report, not what a groomer should measure.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic, version 1.35.4 (2026-12-16). Free, but the plugin needs a [paid Claude plan](https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

Strong, because it needs only an export from your booking software and repeats the same calculation each time. You must define the numbers: rebooking rate (clients with a next appointment inside their usual interval), no-show rate, new clients by source, average ticket, add-on rate and revenue per groomer hour. [Metrics and benchmarks](../../03-pet-marketing/marketing-metrics-and-benchmarks/_overview.md) gives formulas. If your export has no column for lead source or next appointment, those numbers cannot be built until you start recording them.

## How a groomer makes money with this

1. Describe the weekly report once: revenue, average ticket, new clients by source, share rebooked before leaving, and no-shows, by groomer.
2. Answer the period and percentage questions carefully. They decide whether the numbers are right.
3. Keep the definitions file with your exports. Every Monday, upload both and ask for the same report.
4. Act on the outlier: the groomer with low rebooking, or the ad source whose clients never return.

Example prompt: "Build a weekly report from my booking export, which has no contact details, card details or vet notes: revenue, average ticket, new clients by source, share of clients who left with a next appointment, and no-shows, each by groomer and compared with the prior four weeks. Tell me if a column is missing. Save the definition so I can rerun it every Monday."
