---
title: month-end-prep and /close-month (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: anthropic-small-business--month-end-prep
skill_name: month-end-prep
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/month-end-prep
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [a ledger connector (QuickBooks / Xero / Zoho Books / MYOB / NetSuite) or CSV exports, optional Square / Stripe / PayPal / Shopify, optional Gusto or QuickBooks Payroll]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan and your own bookkeeping subscription
maintenance: "plugin v1.35.4; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [anthropic-small-business--cash-flow-snapshot.md, anthropic-small-business--tax-season-organizer.md, square--mcp-server.md, intuit--quickbooks-plugin.md, comparison.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

`month-end-prep` is the reconciliation skill inside Anthropic's Small Business plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business), launched as "Claude for Small Business" on [May 13, 2026](https://www.anthropic.com/news/claude-for-small-business)). It is the first link of the `/close-month` command, which chains it with `cash-flow-snapshot` and `report-builder`. The skill text and all eight reference files were read in full.

## What it does

Closes one month of books: pulls the P&L and transaction register from the ledger, matches card-processor payouts to bank deposits, flags uncategorized lines, likely duplicates and missing receipts, cross-checks payroll totals, then writes a short plain-English P&L narrative and exports a close packet.

## Trigger conditions

Closing the month or the books routes to `/close-month`. The skill runs alone when the owner wants only the reconciliation ("flag the duplicates").

## Inputs and outputs

Inputs: target month, a connected ledger or two exports (P&L plus transaction detail), processor settlement data including the fee column, optionally a receipts folder. Outputs: `close-packet-YYYY-MM.xlsx` (P&L, Reconciliation, Action Items, optional Payroll sheets), a one-page PDF summary, and an on-screen page with status pills.

## Tools and connectors required

Ledger connector plus at least one processor is the intended path. Every missing connector has a named CSV fallback; Zoho Books and MYOB need exports even when connected. "Connected but returned nothing" is treated as a data gap, not a zero.

## Method it encodes

- Nine ordered steps with a hard owner sign-off gate before any narrative or packet is produced.
- Match **net payout to bank deposit**, never gross sales to deposits, otherwise every row is off by the card fee. Tolerances are explicit: under 0.50 is noted, 0.50 or more is flagged, date within two days.
- Duplicate test needs all three: same amount, same payee, within five days. It says what window it scanned rather than declare the books clean. In Xero the test covers bills, not bank lines.
- Receipt check for expenses above 25 with no attachment.
- Payroll cross-check uses totals only.
- A customer deposit is not revenue until the work is done.
- The narrative is 150-250 words in owner language: headline, revenue drivers, margin, expense lines that moved more than 10%, watch list.
- Refuses to void or edit ledger transactions and refuses to reconcile a month already filed. It is a read-and-flag skill; the owner fixes things in the ledger.

## Quality and depth

Deep, and candid about connector defects (it warns that QuickBooks summary totals can be wrong and totals the rows itself). Weaknesses: the P&L categories are generic, and a double payment made weeks apart falls outside the five-day window.

## Maintenance, licence and cost

Apache-2.0, in Anthropic's public repo. Free to install; [Anthropic's tutorial](https://claude.com/resources/tutorials/how-to-install-the-claude-for-small-business-plugin) says a Pro, Max, Ultra, Team or Enterprise plan is needed, on the web or in the desktop app.

## Fit for a grooming business

Strong. A salon running Square or Stripe into QuickBooks or Xero has exactly the net-versus-gross deposit problem this skill is built around. No reference covers tips or gift cards, so explain how you book them. The deposit rule fits booking deposits and prepaid packages. What a groomer must add: accounts that separate grooming services, add-ons, retail, tips passed through to staff, and deposits or no-show fees. Sales tax is not handled: whether grooming services are taxable depends on the state (see `../../02-pet-grooming/licensing-regulation/sales-tax-on-grooming-by-state.md`), and the skill does not reconcile tax collected to tax owed. Home-based solo groomers with no ledger can run it from CSV exports, but most of the value appears once a ledger exists.

## How a groomer makes money with this

- Close every month within the first week, so price and staffing decisions rest on real margin instead of the bank balance.
- Use the duplicate flags to recover money, and ask for a 60-day window on any supplier you suspect of double billing.
- Ask for the watch list to include labor as a share of service revenue and retail margin, then compare with `../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md`.
- Send the packet to the accountant instead of a shoebox; less accountant time is a direct saving.

Example prompt: "Close November. Square is my processor and QuickBooks is my ledger. Keep tips paid out to groomers separate from service revenue, and tell me labor as a percent of grooming revenue versus October."
