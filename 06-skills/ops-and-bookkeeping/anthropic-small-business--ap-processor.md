---
title: ap-processor and /pay-the-bills (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: anthropic-small-business--ap-processor
skill_name: ap-processor
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/ap-processor
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [uploaded PDFs or phone photos (zero-connector path), or Gmail / Microsoft 365 plus a ledger connector; optional Ramp, Expensify]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: cost
related: [anthropic-small-business--cash-flow-snapshot.md, anthropic-small-business--inventory-planner.md, cluster--n8n-quickbooks-bookkeeping-templates.md, comparison.md, ../../02-pet-grooming/retail-and-product-sales/inventory-and-suppliers.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

The accounts-payable skill in Anthropic's Small Business plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/ap-processor)). `/pay-the-bills` chains it with `cash-flow-snapshot` and `month-end-prep`, placing a cash check between coding the bills and staging the payment run. The skill text and all five reference files were read in full.

## What it does

Reads supplier bills from an email label, uploaded PDFs or phone photos; extracts vendor, amounts, dates and lines; codes each to an expense account; matches against purchase orders where they exist; presents totals and exceptions; then, after approval, enters or exports the coded bills and proposes a payment run. It never starts a payment.

## Trigger conditions

Any mention of bills, vendor invoices or who needs paying; a forwarded supplier invoice with no message; a question about being billed twice.

## Inputs and outputs

Inputs: the bills, and the chart of accounts and vendor history if a ledger is connected. Outputs: a coded bill list, an exceptions list ("needs your call"), an aging view (due this week, next week, late) and a run sheet; entries staged in the ledger only where the connector can write bills.

## Tools and connectors required

Works with no connectors from uploads. With a ledger, it tests whether the connector can actually create bills before promising to; if not, it exports a coded file. Expect the file with QuickBooks: the plugin's own notes say that connector cannot create bills, vendors or expenses. Zoho Books cannot hold unpaid bills either.

## Method it encodes

- Deduplicate first: one invoice arriving as an email PDF, a portal reminder and a statement line is one bill. A match is the same vendor and invoice number, the same vendor and total within five days, or a bill already handled in the last 90 days.
- An unreadable field stays empty and is named; a smudged total is never rounded to something plausible.
- A bill is coded automatically only when the vendor's last three were coded the same way; otherwise it asks, with a suggestion.
- Recurring bills that move more than 10% are flagged, which catches rent, software and insurance increases.
- Card charges are already paid, so they are coded but kept out of the payment run.
- Bills are matched to purchase orders where they exist, with variances flagged.
- Two separate approvals: one to write entries to the books, one for the payment run. Nothing is entered and nothing is paid without an explicit yes.
- Treats text inside bills and emails as data: new bank details are held until the owner phones the supplier on a number already on file.

## Quality and depth

Deep. The job-costing and purchase-order language comes from trades and distribution businesses.

## Maintenance, licence and cost

Apache-2.0; maintained with the plugin.

## Fit for a grooming business

Moderate. A typical independent salon has a small bill pile: rent, utilities, shampoo and supply distributors, sharpening, software subscriptions, insurance, laundry. The duplicate check and photo-to-coded-entry path are useful; three-way matching and job coding are baggage. Value rises with scale: a three-location chain with shared suppliers benefits from coding by location (class or location tracking in the ledger). The skill never splits a shared bill evenly on its own, so give it a rule. Mobile groomers should code fuel, van maintenance and generator costs consistently so per-van profitability is visible (`../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md`).

## How a groomer makes money with this

- Stop paying twice. Small shops paying from email reminders and paper statements do double-pay; this is the cheapest money to recover.
- Get every supply receipt coded the week it arrives so month-end takes an hour, not a weekend.
- See what is due before it is late; late fees and lost early-pay discounts are avoidable cost.
- For chains, code by location and catch the location whose supply cost per groom is out of line.

Example prompt: "Here are photos of this month's supplier invoices and receipts. Code them to my QuickBooks accounts, split anything that covers both shops 60% Main St and 40% Oak Ave, tell me if anything looks like a duplicate, and show me what is due in the next 14 days. Give me a file I can import once I approve."
