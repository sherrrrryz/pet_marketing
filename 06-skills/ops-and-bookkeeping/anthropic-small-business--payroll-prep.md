---
title: payroll-prep and /plan-payroll (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: anthropic-small-business--payroll-prep
skill_name: payroll-prep
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/payroll-prep
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [Gusto or QuickBooks Payroll connector, or an uploaded timesheet spreadsheet / photo]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan and your payroll subscription
maintenance: "plugin v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, multi-location, mobile]
revenue_lever: cost
related: [gusto--mcp-server.md, intuit--quickbooks-plugin.md, anthropic-small-business--cash-flow-snapshot.md, comparison.md, ../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md, ../../02-pet-grooming/staffing-compensation/tips-handling.md, ../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

The payroll-preparation skill in Anthropic's Small Business plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/payroll-prep)). The `/plan-payroll` command chains it after `cash-flow-snapshot` and `invoice-chase`: check the cash, close any gap, then prepare the run. The skill text and all five reference files were read in full.

## What it does

Assembles hours for a pay period, totals regular, overtime and PTO per person, flags every anomaly, walks the owner through each flag, and stages the run for approval. After the owner submits payroll, it prepares the journal entry, posted only if the ledger connector can write.

## Trigger conditions

Anything about running payroll, checking timecards, hours worked, or why payroll is high this period; also after a cash forecast when the worry is whether payroll clears.

## Inputs and outputs

Inputs: pay period, pay date, roster changes, and timesheets from Gusto, QuickBooks Payroll, or an uploaded spreadsheet or photographed paper sheet. Output: a run sheet, person by person, with hours by type, gross pay, flags attached to the person concerned, totals, cash needed, and comparison with the prior period.

## Tools and connectors required

Gusto is the deepest path: it writes approved hours into the unprocessed payroll, replacing what was there. With QuickBooks Payroll, or no payroll connector, the result is a checked run sheet the owner keys in.

## Method it encodes

- Fix the period and roster first; a wrong period duplicates or skips a week.
- Prove the source returns data before staging: a connected payroll system that reports headcount but returns an empty roster is treated as broken, and the skill falls back to the spreadsheet path.
- Never fill a missing punch with a guessed time; unknown hours are reported as unknown.
- Anomaly checks include overtime above the person's own pattern, a rate change, someone paid last period who is missing now, any shift over 12 hours, seven straight days, time off beyond the balance, and a new name with no hire record.
- Flags are resolved one at a time, never in a single "looks good?" question.
- Overtime uses the owner's stated rule; with none, a plain weekly default is applied and named. In a state with daily overtime you must supply the rule.
- Explain any period-over-period move above 10%.
- The skill never submits payroll. It stages; the owner presses the button. Employer taxes are never estimated.

## Quality and depth

Deep on hourly timesheets. Its caution is the main asset.

## Maintenance, licence and cost

Apache-2.0; actively updated with the plugin.

## Fit for a grooming business

Partial, and this is the important gap in the category. The skill is built for hourly crews. Grooming pay is usually commission on service revenue, sometimes hourly-versus-commission "whichever is greater", with tips passed through and deductions for redo work or product use varying by shop (see `../../02-pet-grooming/staffing-compensation/pay-model-comparison.md`). Nothing in the skill or its references reads service revenue per groomer, applies a commission rate, tests it against the minimum-wage floor, or allocates card tips. Use it for the hourly checks on bathers and reception, and bring commission in as a finished sheet. Worker classification is a legal question the skill explicitly will not guess; see `../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md` and ask an accountant or employment lawyer in your state. Solo home-based groomers with no staff do not need it.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Catch overpayments before they happen: duplicate entries, hours far above the schedule, a rate changed by mistake.
- Protect retention: a shorted paycheck is a fast way to lose a groomer, and replacing one is expensive (`../../02-pet-grooming/hiring-training-retention/turnover-cost-math.md`).
- Use the period-over-period explanation to see labor creep early and adjust scheduling.
- Pair with the xlsx skill to build the commission calculation the skill lacks, then feed that sheet in each period.

Example prompt: "Payroll is due Friday for Nov 30 to Dec 13. Bathers are hourly in Gusto; groomers are on 50% commission and I have uploaded the Square sales-by-team-member export and tips report. First work out commission and tips per groomer from those files and show me the arithmetic, including anyone whose pay falls below our minimum wage of [rate] for hours worked. List anyone, commission groomers included, with overtime hours so my accountant can confirm the overtime pay. Then build the run sheet and flag anything odd. Write nothing to Gusto until I approve."
