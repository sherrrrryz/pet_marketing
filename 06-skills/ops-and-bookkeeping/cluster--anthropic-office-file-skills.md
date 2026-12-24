---
title: xlsx, docx and pdf built-in skills (Anthropic) for back-office documents
domain: skills
type: ops-and-bookkeeping
angle: cluster--anthropic-office-file-skills
skill_name: xlsx, docx, pdf
publisher: Anthropic
source_url: https://github.com/anthropics/skills
kind: claude-skill
runs_on: [claude-ai, cowork, claude-code]
requires: [none (code execution environment with Python; LibreOffice for formula recalculation)]
licence: Complete terms in each skill's LICENSE.txt (the xlsx copy on this machine opens with the Apache License 2.0 text)
cost: free with a Claude plan
maintenance: "installed built-in skills, read locally 2026-12-24"
verification: read-skill-text-partial
unread: "no record of reading its two reference files or 35 scripts"
jobs: [report-results, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic-small-business--payroll-prep.md, anthropic-operations--process-doc.md, legalzoom--legal-plugin.md, comparison.md, ../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/no-shows-deposits/policy-design.md]
sourcing: mixed
last_updated: 2026-12-24
---

## What it is

Three of Anthropic's built-in document skills, installed on this machine and published in [anthropics/skills](https://github.com/anthropics/skills). The analytics and design categories of this catalog also touch them; this file covers only their back-office use. I read the `xlsx` skill body in detail (106 lines) and the `docx` (98 lines) and `pdf` (314 lines) skills by frontmatter and section headings.

## What it does

- `xlsx`: creates, edits and repairs spreadsheets and CSVs with live formulas and formatting.
- `docx`: creates and edits Word documents, including tracked changes and comments.
- `pdf`: reads and extracts text and tables, merges and splits, creates PDFs, fills PDF forms, and runs OCR on scans.

## Trigger conditions

Any task where a spreadsheet, Word file or PDF is the input or the deliverable. Several Small Business plugin skills call them: the close packet and cash forecast use `xlsx`; job posts, offer letters and contract redlines use `docx`.

## Inputs and outputs

Existing files or a description of what is needed in; `.xlsx`, `.docx` or `.pdf` files out.

## Tools and connectors required

No connectors. They need a sandbox that can run Python; the spreadsheet skill uses openpyxl and pandas and recalculates with LibreOffice.

## Method it encodes

`xlsx` is the opinionated one:

- Formulas, never hardcoded results, so the sheet recalculates when inputs change.
- Recalculation is mandatory after writing formulas, and the file may not ship with formula errors. The skill warns that a clean recalculation proves formulas evaluate, not that they are right, and says to test two or three formulas before building a grid.
- Avoid newer Excel functions (XLOOKUP, FILTER, UNIQUE and similar) that its recalculation engine cannot evaluate; use INDEX/MATCH and SUMIFS.
- Every assumption and hardcoded number is documented where the reader sees it.
- A workbook meant to be filled in gets a legend of editable cells and one realistic example row.
- When editing someone's existing file, its conventions win and existing formulas are left alone.

`docx` covers building documents, verifying the output, editing existing files in place, and redlining with tracked changes under a named author. `pdf` is a library guide (pypdf, pdfplumber, reportlab, command-line tools) with a separate forms reference.

## Quality and depth

High craft quality on file mechanics. No business content: none of the three knows what a commission sheet, a price list or a waiver should contain.

## Maintenance, licence and cost

Built in and updated by Anthropic. Licence terms are in each skill's LICENSE.txt.

## Fit for a grooming business

High, because these are how an agent fills the gaps the rest of this category leaves:

- **Commission and tips workbook** (`xlsx`): inputs are sales by groomer from the POS, the commission rate, hours worked, tips and the applicable minimum wage; formulas compute commission, the hourly-floor top-up and tip payout. No skill encodes these rules, so the owner specifies them from `../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md` and `../../02-pet-grooming/staffing-compensation/tips-handling.md`. Wage and tip rules vary by state; have your accountant check the logic once.
- **Monthly P&L and per-groomer revenue tracker** (`xlsx`), modelled on `../../02-pet-grooming/unit-economics/salon-pnl-model.md`.
- **Price sheet and service menu** (`docx` or `pdf`), reissued cleanly at each price increase.
- **Policies and forms** (`docx`): cancellation and deposit policy, service agreement, matted-coat release, vaccination policy, employee handbook, SOP checklists. Drafts only; legal effect depends on state law, so have an attorney review (see `legalzoom--legal-plugin.md`).
- **Receipts and statements** (`pdf`): extract tables from supplier statements and bank PDFs for the monthly close; OCR for scanned receipts.

## How a groomer makes money with this

- Pay groomers accurately and transparently; a commission sheet each groomer can read reduces disputes and turnover.
- Reprint the price sheet the day prices change, with add-ons listed and priced, so the counter conversation sells them.
- Put a signed, clear cancellation policy in front of every new client to make no-show fees collectable.
- Track revenue per groomer per day against target and coach from data.

Example prompt: "Build a pay-period workbook. Inputs tab: for each groomer, service sales, add-on sales, retail sales, tips, hours worked. Rates tab: 50% commission on services and add-ons, 10% on retail, state minimum wage as an editable cell. Output tab: commission, hourly-floor top-up if commission is below minimum wage for hours worked, tips, gross pay, and a flag for anyone over 40 hours or our state's daily limit, so my accountant can work out overtime. Use formulas only, mark the input cells, and include one example row."
