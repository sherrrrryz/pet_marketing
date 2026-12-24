---
title: Intuit QuickBooks plugin and connector (new version; the older one is retiring)
domain: skills
type: ops-and-bookkeeping
angle: intuit--quickbooks-plugin
skill_name: quickbooks (onboard, configure, categorize-transactions, review-bank-feed, switch-company, connect-bank, reconcile, create-reports, qb-labs-feedback)
publisher: Intuit
source_url: https://github.com/intuit/intuit-plugins-official/tree/main/plugins/quickbooks-labs
kind: claude-plugin
runs_on: [claude-ai, cowork, claude-code, codex]
requires: [QuickBooks Online company, Intuit account, Intuit QuickBooks connector (OAuth); US only]
licence: Apache-2.0
cost: free plugin on every Claude plan in the US; needs QuickBooks Online (price and tier not checked)
maintenance: "plugin v5.0.0 in intuit/intuit-plugins-official, 9 stars, last push 2026-12-07; replaces intuit/quickbooks-claude-plugin v0.2.3, marked [Retiring] (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its ten reference files"
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [anthropic-small-business--month-end-prep.md, anthropic-small-business--payroll-prep.md, xero--mcp-server.md, comparison.md, ../../02-pet-grooming/unit-economics/owner-pay-and-profit-benchmarks.md, ../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Intuit's own QuickBooks plugin for Claude. There are two, with the same display name, so check which one you have:

| | New | Retiring |
|---|---|---|
| Plugin id | `quickbooks` | `intuit-quickbooks` |
| Source | [intuit-plugins-official](https://github.com/intuit/intuit-plugins-official/tree/main/plugins/quickbooks-labs) | [quickbooks-claude-plugin](https://github.com/intuit/quickbooks-claude-plugin) |
| Connector address | `https://mcp.quickbooks.intuit.com/mcp/smb` | `https://ai-inc.quickbooks.intuit.com/v1/mcp` |
| Status | Current | Removed from Claude's directory 2026-12-22; stops working in January 2027 |

The dates come from [Claude's changelog](https://claude.com/changelog/bringing-quickbooks-financial-platform-into-claude). The official Claude Code marketplace file still listed the old one on 2026-12-24.

I read the new plugin's README, setup guide and manifest and the opening sections of two of its skills, plus the old plugin's README and parts of four skills.

## What it does

The new plugin covers bookkeeping: connect a bank feed, categorize transactions, reconcile an account to its statement, and build reports as tables, charts or live pages. Its connector is described as also matching and posting transactions, sending invoices and recording payments.

The old plugin's ready-made health briefing, industry benchmark, payroll-cost analysis, overdue-invoice reminders, pay changes and lending guidance are **not in the new skill list**. The onboarding skill does offer a simpler health report (profit and loss plus balance sheet).

## Trigger conditions

Slash commands such as `/quickbooks:onboard`, `/quickbooks:reconcile` and `/quickbooks:create-reports`, or a request to see, compare or chart a QuickBooks report or reconcile an account.

## Inputs and outputs

Inputs: a reporting period and basis; the statement's ending date and balance. Outputs: a report in chat, a file or a live page; categorized transactions; a finished reconciliation.

## Tools and connectors required

The connector is mandatory and needs its own sign-in per user. The setup guide warns against connecting it twice, because Claude then sees every tool in duplicate. It can change the books. It does not touch appointments or text customers; invoices do go out to customers.

## Method it encodes

- `reconcile` takes the figures from the statement, never from the QuickBooks balance, and starts only after a separate yes. An adjusting entry or undoing a finished session needs another yes. It names statement lines missing from QuickBooks even when the difference is zero.
- `create-reports` is read-only, asks for the period instead of assuming one, uses exact returned values and separates what the report shows from guesses about why.
- Categorizing posts proposals only after approval.

## Quality and depth

Careful on approvals and accuracy, general on analysis. Nothing is specific to grooming. Claude's own settings can let changes run without asking, so keep approval on.

## Maintenance, licence and cost

Apache-2.0. If you used the old plugin, add the new one from Claude's Plugins page, sign in to Intuit, rebuild any scheduled tasks and disconnect the old connector. The hosted address in Anthropic's Small Business plugin matched the retiring one when this catalog was written, so check that plugin's QuickBooks steps after the switch.

## Fit for a grooming business

High for US groomers already on QuickBooks Online. Categorizing and reconciling are the chores that slip, and current books are what make every pricing decision possible. The loss of the benchmark skill means comparing against peers by hand; use the [cost structure benchmarks](../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md). Canadian groomers cannot use the new plugin yet.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Categorize weekly and reconcile monthly, so the profit figure is real.
- On the first Monday, compare last month's profit and loss with the same month last year and act on the one line that moved most.
- Check payroll and rent as a share of revenue before setting new prices.

Example prompt: "Show my profit and loss for last month on a cash basis next to the same month last year. Give me payroll, rent and supplies as a percent of revenue, and name the one line that moved most. Read only, change nothing."
