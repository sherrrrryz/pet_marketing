---
title: Anthropic finance plugin (reconciliation, variance-analysis, financial-statements and others)
domain: skills
type: ops-and-bookkeeping
angle: cluster--anthropic-finance-plugin
skill_name: reconciliation, variance-analysis, financial-statements, journal-entry, journal-entry-prep, close-management, audit-support, sox-testing
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/finance
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none (paste or upload data); optional data warehouse connectors (Snowflake, Databricks, BigQuery), Slack, Gmail]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.3.0; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: cost
related: [anthropic-small-business--month-end-prep.md, cluster--alirezarezvani-finance-and-bizops.md, comparison.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Anthropic's `finance` knowledge-work plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/finance)): eight skills for corporate accounting teams. I read the opening sections of `reconciliation` (175 lines), `variance-analysis` (266 lines) and `financial-statements` (335 lines); the other five I saw by name and file listing only.

## What it does

- `reconciliation`: methodology for GL-to-subledger, bank and intercompany reconciliations, with reconciling-item categories, aging and escalation.
- `variance-analysis`: decomposes a variance into price, volume and mix effects, sets materiality thresholds, writes the narrative, builds a waterfall.
- `financial-statements`: produces an income statement with prior-period and budget comparison columns; balance sheet and cash flow formats as reference.
- `journal-entry`, `journal-entry-prep`, `close-management`, `audit-support`, `sox-testing`: accruals and entries, close calendars, audit and SOX control testing.

## Trigger conditions

Accounting-team phrasing: reconcile an account for a period, explain a budget-versus-actual variance, prepare a monthly or quarterly P&L, prepare a journal entry, run the close.

## Inputs and outputs

Inputs: trial balance, GL and bank data, budget, pasted or uploaded; or pulled from an ERP or warehouse if connected. Outputs: formatted reconciliations and statements in text tables, variance narratives, entry support.

## Tools and connectors required

The bundled connector list is data warehouses plus Slack and Gmail; there is no QuickBooks, Xero or Square in this plugin. Without connectors everything works on pasted data.

## Method it encodes

- Each skill opens by stating it does not provide financial advice and that output needs review by a qualified professional.
- Bank reconciliation follows the standard two-sided format: bank balance adjusted for deposits in transit and outstanding checks, book balance adjusted for unrecorded bank items.
- Variance decomposition gives explicit formulas with a worked example (budget 10,000 units at 50 versus actual 11,000 at 48 splits into a favorable volume effect and an unfavorable price effect).
- Statements use a fixed multi-column layout with variance in dollars and percent.

## Quality and depth

Deep as accounting reference; textbook-accurate and well structured. It is methodology, not an executable workflow with gates: no connector-specific instructions, no approval steps, no small-business fallbacks. Half the plugin (SOX, audit support, intercompany) has no small-business use.

## Maintenance, licence and cost

Apache-2.0; version 1.3.0 in the same repo as the Small Business plugin.

## Fit for a grooming business

Low for most groomers; the Small Business plugin's `month-end-prep` does the same close job in owner language with the right connectors. Two pieces are worth borrowing. First, price/volume/mix decomposition is the right lens after a price increase: did revenue rise because of price, more dogs, or a shift toward full grooms and add-ons? Second, the comparison-column P&L is a good format for a chain comparing locations. A solo groomer should skip this plugin. A three-location owner or their bookkeeper may use `variance-analysis` monthly.

## How a groomer makes money with this

- After a price increase, decompose the revenue change into price, dog count and service mix to see whether the increase cost any volume (pricing knowledge: `../../03-pet-marketing/_taxonomy.md`).
- Compare locations on one P&L layout and chase the largest unfavorable variance first.
- Use the statement format as the template for a monthly owner report built with the xlsx skill.

Example prompt: "Grooming revenue was 41,200 in October and 44,900 in November. October: 620 appointments at an average ticket of 66.45. November: 610 at 73.61 after my price increase. Split the change into price and volume effects and tell me what it implies about how many clients the increase cost me."
