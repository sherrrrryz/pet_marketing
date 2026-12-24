---
title: PayPal MCP server and PayPal plugin
domain: skills
type: ops-and-bookkeeping
angle: paypal--mcp-server
skill_name: PayPal MCP server (and the `paypal` Claude plugin)
publisher: PayPal
source_url: https://developer.paypal.com/tools/mcp-server/
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, cursor, codex, any-mcp-client]
requires: [PayPal business account; client ID and secret or access token]
licence: Apache-2.0
cost: free server; PayPal fees apply
maintenance: "paypal/agent-toolkit 206 stars, last push 2026-09-01; paypal/AI-Toolkit plugin 48 stars, last push 2026-11-03 (observed 2026-12-24)"
verification: read-readme
jobs: [report-results]
grooming_fit: 2
applies_to: [mobile, home-based, salon]
revenue_lever: other
related: [stripe--mcp-server.md, square--mcp-server.md, anthropic-small-business--month-end-prep.md, comparison.md, ../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

PayPal's official MCP server, documented at [developer.paypal.com/tools/mcp-server](https://developer.paypal.com/tools/mcp-server/). It runs locally with `npx @paypal/mcp --tools=all` or remotely at `https://mcp.paypal.com` (production) and `https://mcp.sandbox.paypal.com` (sandbox). The tool catalog is in the [paypal/agent-toolkit](https://github.com/paypal/agent-toolkit) README. A separate `paypal` plugin in the official Claude Code marketplace ([paypal/AI-Toolkit](https://github.com/paypal/AI-Toolkit)) wraps the server with two developer skills and setup, sandbox and error-explanation commands.

## What it does

The toolkit README lists tools in these groups:

- **Invoices**: create, list, get, send, remind, cancel, delete, update, generate QR code, record a payment or refund against an invoice, conditional rules such as early-payment discounts, and recurring invoice series.
- **Payments**: create order, get order, pay order, create refund, get refund.
- **Disputes**: list, get, accept claim.
- **Shipment tracking**, **catalog products**, **subscription plans and subscriptions** (create, show, update, cancel).
- **Reporting**: list transactions and merchant insights.

## Trigger conditions

A connector, used when a task needs PayPal data or actions. Anthropic's Small Business plugin uses it for settlement reconciliation, 1099 preparation and sending overdue-invoice reminders.

## Inputs and outputs

Requests in; PayPal records and actions out.

## Tools and connectors required

A PayPal business account and developer credentials. Access tokens are short-lived (the README states roughly 3-8 hours in sandbox and 8 hours in production), which is awkward for non-developers using the local server; the remote server uses a login and consent page. Sandbox is the default environment for the local toolkit.

## Method it encodes

None. The plugin's skills are integration guidance for developers building checkout, subscriptions, invoicing and webhooks, not owner workflows. Unlike Stripe, I found no vendor-enforced confirmation step described for refunds or dispute acceptance on the pages I read, so the client's own tool approval is the only gate. Tools that move or commit money: `create_refund`, `pay_order`, `accept_dispute_claim` (concedes a dispute), `send_invoice`, subscription creation and cancellation.

Anthropic's `invoice-chase` skill notes a practical limit: wide transaction-date windows trigger PayPal rate-limit errors, so it queries seven days at a time.

## Quality and depth

Good tool coverage for invoicing; thin on documentation for owners. The split across three repositories (MCP docs, agent toolkit, Claude plugin) is confusing.

## Maintenance, licence and cost

Apache-2.0. The toolkit repo was last pushed about four months before observation, the plugin about seven weeks before.

## Fit for a grooming business

Low to moderate. PayPal and Venmo are a secondary payment method for some solo, mobile and home-based groomers rather than a system of record (model knowledge; no figure cited). Where a groomer takes meaningful volume through PayPal, the useful jobs are: pulling transactions for monthly reconciliation and year-end totals, sending an invoice with a deposit for a house-call or a large de-matting job, and setting up a simple recurring invoice for a standing client. A salon on Square or grooming software will rarely need it.

Safety: use the sandbox first, select only the tool groups needed (invoices and reporting) instead of `--tools=all`, and never let an agent accept a dispute claim unreviewed, because accepting concedes the money.

## How a groomer makes money with this

- Stop losing PayPal and Venmo income from the books: pull the month's transactions into the close so revenue and fees are complete.
- Mobile and house-call groomers: send a deposit invoice at booking for new clients, with the QR code for in-person payment.
- Use early-payment or automatic-cancellation rules on invoices for commercial accounts.
- Review disputes monthly and respond with evidence instead of letting them default.

Example prompt: "In PayPal, list all completed transactions for November with gross, fee and net, grouped by day, and flag any refunds or disputes. Read-only; I'll use the totals in my month-end close."
