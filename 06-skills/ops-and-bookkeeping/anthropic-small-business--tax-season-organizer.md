---
title: tax-season-organizer and /tax-prep (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: anthropic-small-business--tax-season-organizer
skill_name: tax-season-organizer
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/tax-season-organizer
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [a ledger connector or P&L export; optional PayPal, Stripe, Gusto, Ramp, Expensify]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [anthropic-small-business--month-end-prep.md, wingspan--contractor-payments-plugin.md, comparison.md, ../../02-pet-grooming/staffing-compensation/booth-rental-and-chair-rent.md, ../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md, ../../02-pet-grooming/licensing-regulation/sales-tax-on-grooming-by-state.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

A tax-materials skill in Anthropic's Small Business plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/tax-season-organizer)). The `/tax-prep` command runs `month-end-prep` first so the numbers are reconciled, then this skill. It prepares material for an accountant; it does not file and says it is not tax advice. The skill text and all six reference files were read in full.

## What it does

Two modes, both US federal only:

1. Quarterly estimated tax from year-to-date net income.
2. Year-end 1099 preparation: a candidate 1099 list from contractor payments, with missing W-9s flagged. It also flags 1099-MISC cases such as rent.

## Trigger conditions

Mentions of quarterly taxes, estimated payments, how much to set aside, 1099s, W-9s, or getting books ready for the accountant. Used directly only when the owner says the books are already closed.

## Inputs and outputs

Inputs: a YTD P&L (connector or CSV), estimated payments already made, contractor payments from the ledger, PayPal and Stripe. Outputs: a quarterly summary with an assumptions table, or a 1099 package with an action list of missing W-9s, each opened with the line that it is prepared for accountant review.

## Tools and connectors required

A ledger is the base. PayPal and Stripe add contractor payments; Gusto adds payroll actually run and flags 1099s it has already issued. Square contributes nothing to 1099 prep. QuickBooks may return only totals, in which case it asks for a transaction list by vendor.

## Method it encodes

- Checks the country first and stops the US math for a non-US business.
- Estimate steps: annualize net income after asking about seasonality; self-employment tax on 92.35% of net at 15.3%; deduct half; apply a bracket rate (22% unless the owner gives one); subtract payments made; divide by quarters remaining. A missed quarter gets its own catch-up line.
- Every assumption is listed so the accountant can adjust.
- 1099 path: total by payee across sources, never auto-merge similar names, apply a USD 600 threshold, list those just under it, check W-9 status, and note payees a processor may already report on a 1099-K.
- The bracket table and due dates in its reference file are 2025 figures; for another year the agent must say so and fetch current figures. It is told never to invent a bracket or a due date.
- Penalties and interest are flagged, never estimated.

## Quality and depth

Deep and careful, but the 1099 thresholds are out of date. The IRS raised the 1099-NEC and rent threshold from $600 to $2,000 for tax years beginning after 2025, with inflation adjustments from 2027 ([IRS Publication 1099](https://www.irs.gov/publications/p1099)). Payment apps now report on a 1099-K only above $20,000 and 200 transactions ([IRS](https://www.irs.gov/newsroom/form-1099-k-faqs-general-information)), not at $600 as the skill says. Other limits: sole-proprietor style math, with state income tax, sales tax, vehicle, home-office and depreciation deductions all left out.

## Maintenance, licence and cost

Apache-2.0. The reliance on a dated bracket table means each new tax year needs the plugin updated or current IRS figures supplied.

## Fit for a grooming business

Fit 3, lowered from 4 after reading the references: the quarterly estimate suits solo groomers filing as sole proprietors, but the 1099 half needs the current threshold supplied by hand. The 1099 mode matters to salons that pay independent groomers, where classification is itself a risk (see `../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md`). Booth renters who pay you rent do not need a 1099 from you; contractors you pay may, and so may an individual landlord. Sales tax is missing: retail is generally taxable where a state has sales tax, and grooming services only in some states (`../../02-pet-grooming/licensing-regulation/sales-tax-on-grooming-by-state.md`, `../../02-pet-grooming/retail-and-product-sales/sales-tax-on-retail.md`).

## How a groomer makes money with this

- Set aside the right amount every quarter and avoid underpayment penalties.
- Hand the accountant an organized packet; fewer billable hours.
- Collect W-9s from contract groomers, and from renters whose client payments pass through your till, before the first payout instead of on January 30.
- Use the assumptions table as the agenda for a paid accountant conversation about entity choice and deductions (mileage for mobile vans, home-office for home-based).

Example prompt: "Books are closed through September. I'm a sole proprietor mobile groomer in Texas. Estimate my Q3 federal payment, list every assumption, and tell me what my accountant needs to confirm. Use current-year IRS brackets, due dates and 1099 thresholds and link each source. I've paid 4,000 in estimates so far this year."
