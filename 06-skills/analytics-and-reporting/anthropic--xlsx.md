---
title: xlsx (Anthropic built-in skill)
domain: skills
type: analytics-and-reporting
angle: anthropic--xlsx
skill_name: xlsx
publisher: Anthropic
source_url: https://github.com/anthropics/skills
kind: claude-skill
runs_on: [claude-ai, cowork, claude-code]
requires: [code execution sandbox with openpyxl, pandas, markitdown, LibreOffice]
licence: "see LICENSE.txt in the skill (installed copy opens with Apache License 2.0 text)"
cost: free with a Claude plan that includes skills
maintenance: "built-in, installed copy read 2026-12-24; anthropics/skills 211k stars, last push 2026-12-22"
verification: read-skill-text-partial
unread: "no record of reading its 12 scripts"
jobs: [report-results, raise-prices-and-upsell]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-data--analyze.md, anthropic-data--explore-data.md, anthropic-marketing--performance-report.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/worked-models.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# xlsx (Anthropic built-in skill)

## What it is

Anthropic's built-in spreadsheet skill, shipped with Claude and published in [anthropics/skills](https://github.com/anthropics/skills). The installed copy is a `SKILL.md` of about 1,600 words plus scripts (`recalc.py`, `symbol_rows.py` and a shared office-file toolkit). It is the one skill in this category that a groomer already has and that works directly on the files a groomer already owns.

## What it does

Opens, reads, cleans, edits and creates spreadsheet files: `.xlsx`, `.xlsm`, `.csv`, `.tsv`. It adds columns and formulas, builds charts inside the workbook, repairs messy tabular data (misplaced headers, junk rows) and converts between formats.

## Trigger conditions

Any task where a spreadsheet file is the main input or the main output, including a casual reference to a file by name. Its description tells the agent not to use it when the deliverable is a Word document, an HTML report or a script.

## Inputs and outputs

Input: a spreadsheet or CSV file and an instruction. Output: a spreadsheet file. This is the boundary to remember: xlsx produces a workbook, not a narrative report.

## Tools and connectors required

A code-execution sandbox with `openpyxl`, `pandas` and `markitdown`, and LibreOffice for recalculation. No external connectors or accounts. In a client with no code execution it cannot run.

## Method it encodes

- **Formulas, not pasted results.** Totals and rates are written as live formulas so the sheet recalculates when inputs change; the agent may not hard-code a number it computed in Python.
- **Mandatory recalculation and error check.** After writing formulas the agent runs the recalculation script, reads back a count of formula errors, and may not deliver while any remain. The skill also warns that a clean recalculation proves formulas evaluate, not that they are right, and tells the agent to test two or three formulas against expected values before filling a grid.
- **Compatibility discipline.** Prefer long-established functions (`SUMIFS`, `INDEX`/`MATCH`); avoid newer dynamic-array functions that will not evaluate in the sandbox.
- **Respect existing files.** When editing someone's workbook, match its conventions, write only in its input cells and leave its formulas alone.
- **Document assumptions** beside the numbers, and for a fill-in template add a legend and one example row.
- **Financial-model conventions**: inputs in blue, formulas in black, assumptions in their own labelled cells, zero-division guarded.

In one line from the skill: "Use formulas, never hardcoded results."

## Quality and depth

Deep and unusually defensive; it reads as a list of mistakes that were made and then ruled out. It has real scripts and a verification loop, which none of the community analytics skills in this folder match. It contains no analytics or marketing knowledge at all: it knows how to build a correct workbook, not which KPIs belong in it.

## Maintenance, licence and cost

Maintained by Anthropic as a built-in. Licence terms are in the skill's own `LICENSE.txt`. No cost beyond the Claude plan.

## Fit for a grooming business

The best fit in the category for the first job: getting from a raw export to trustworthy KPIs. A groomer's data is an appointment export, a client list, a point-of-sale report, a Google Business Profile insights download and an ad-spend figure. xlsx can combine them into one workbook with a "Data" tab per source and a "KPIs" tab of formulas, which becomes a reusable monthly template: paste in new exports, numbers update. What the groomer must supply is the KPI definitions (see [_overview.md](_overview.md)) and the meaning of each status value. Works for every business type; a home-based solo groomer with only a Square sales export can still get average ticket, repeat rate and revenue by weekday.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Build the KPI workbook once, reuse it monthly. Ten minutes of pasting replaces a report nobody had time to make, and the numbers drive the decisions in [unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md).
- Add a price-increase tab: current price by service and size, proposed price, visit counts from the export, projected annual revenue change with an adjustable "clients lost" assumption ([worked models](../../01-marketing/customer-lifetime-value-unit-economics/worked-models.md)).
- Add a lapsed-client tab listing every client whose last visit was more than 10 weeks ago, sorted by lifetime spend. Before contacting anyone, take out pets that have died, clients who moved, open complaints and anyone who asked not to be contacted; text only those with a recorded written opt-in.

Example prompt:

> Here are three files, with phone numbers, emails, addresses, card details and vet notes removed: my appointment export (CSV), my Square sales report, and last month's Google Ads spend. Build one workbook with a tab per source and a KPI tab using formulas only: new clients by referral source, rebook rate (next appointment within 8 weeks), no-show rate, average ticket, revenue per groomer-hour, and cost per booked new client. Add a tab listing clients not seen in 10+ weeks, sorted by total spend. Tell me which cells to paste new data into next month.
