---
title: Xero MCP server (XeroAPI)
domain: skills
type: ops-and-bookkeeping
angle: xero--mcp-server
skill_name: Xero MCP Server
publisher: Xero (XeroAPI on GitHub)
source_url: https://github.com/XeroAPI/xero-mcp-server
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, any-mcp-client]
requires: [Xero subscription; a Xero developer app (custom connection client ID and secret) or bearer token for the open-source server]
licence: MIT
cost: free server; needs a paid Xero plan
maintenance: "405 stars, last push 2026-11-10 (observed 2026-12-24)"
verification: read-readme
jobs: [report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [intuit--quickbooks-plugin.md, anthropic-small-business--month-end-prep.md, comparison.md, ../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Xero's open-source MCP server, published under the XeroAPI GitHub organization ([repo](https://github.com/XeroAPI/xero-mcp-server)) and on npm as `@xeroapi/xero-mcp-server`. It bridges an MCP client to the Xero accounting API. Separately, Anthropic's Small Business plugin points to a hosted endpoint at `https://mcp.xero.com/mcp`; Xero's own developer-docs page for MCP returned "Not Authorized" to my fetch, so I verified the hosted endpoint only from Anthropic's plugin configuration and the marketplace page listing Xero as a connector, not from Xero's documentation.

## What it does

Exposes about 50 named commands:

- **Read**: accounts, contacts, invoices, credit notes, quotes, items, payments, bank transactions, manual journals, tax rates, tracking categories, profit and loss, balance sheet, trial balance, aged receivables and payables by contact, organisation details, payroll employees, leave and timesheets.
- **Write**: create and update contacts, invoices, quotes, credit notes, items, bank transactions, manual journals, payments, tracking categories; create, edit, approve, revert and delete payroll timesheets.

## Trigger conditions

Used whenever the agent needs Xero data. In Anthropic's Small Business plugin, Xero is a first-class ledger for month-end close, cash forecast, bill processing and tax prep, each with a Xero-specific reference file.

## Inputs and outputs

Natural-language requests in; API data and created or updated records out.

## Tools and connectors required

For the open-source server: Node 18+, a Xero developer account, and a custom connection with the scopes the README lists. Scope requirements changed for connections created from April 29, 2026 (granular scopes). The README says payroll queries need an NZ or UK organisation, so US payroll is not covered.

## Method it encodes

None; it is a connector. The risk surface is in the command list: `create-payment`, `create-bank-transaction`, `create-manual-journal` and their update forms change the books. "Create payment" records a payment against an invoice in the ledger; nothing in the README says it moves money at a bank. Updates to invoices, quotes and credit notes are limited to drafts.

## Quality and depth

Clear README, explicit command list, sensible auth guidance. Setting up a developer app and custom connection is a real barrier for a non-technical owner; the hosted connector route, where available, avoids that. Scopes are the only way to make it read-only: request only the `.read` scopes.

## Maintenance, licence and cost

MIT; last push about six weeks before observation.

## Fit for a grooming business

Moderate, and conditional: it only matters to groomers whose books are in Xero, which in the US is a minority next to QuickBooks (model knowledge, no figure cited); Xero is more common in Canada, the UK, Australia and New Zealand. For those owners it gives the same benefits as the QuickBooks connector: P&L, balance sheet and aged payables on request, bank lines to reconcile against card payouts, tracking categories to split locations or vans. There are no grooming-specific reports and no skills bundled; pair it with Anthropic's Small Business skills for the workflow.

Safety: request read scopes only at first. Journals and bank transactions written by an agent are hard to spot later; if you allow writes, ask for drafts and have your bookkeeper review.

## How a groomer makes money with this

- Set up a tracking category per location or van and ask for profit by tracking category each month; close or fix the unit that does not pay.
- Pull the P&L and aged payables before the monthly close so nothing is paid late.
- Give your accountant cleaner books and a shorter year-end.
- Ask for a 12-month trend of supplies and labor as a percent of revenue to see creep early (`../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md`).

Example prompt: "From Xero, read-only: show profit and loss for last month by tracking category (Shop, Van 1, Van 2), list unreconciled bank lines that mention Square or Stripe, and list bills due in the next 14 days. Do not create or change anything."
