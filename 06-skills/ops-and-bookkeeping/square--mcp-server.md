---
title: Square MCP server (Block / Square)
domain: skills
type: ops-and-bookkeeping
angle: square--mcp-server
skill_name: Square MCP Server
publisher: Square (Block, Inc.)
source_url: https://developer.squareup.com/docs/mcp
kind: mcp-server
runs_on: [claude-ai, claude-desktop, claude-code, chatgpt, cursor, windsurf, goose, any-mcp-client via local server]
requires: [Square seller account; OAuth for the hosted server or an access token for the local server]
licence: Apache-2.0
cost: "free server; reading bookings is expected to work on Square Appointments Free ($0); seller-level booking writes need Appointments Plus ($49/month per location) or Premium ($149); payment fees apply"
maintenance: "official docs state Beta; repo 113 stars, last push 2026-12-16 (observed 2026-12-24)"
verification: read-readme
jobs: [report-results, raise-prices-and-upsell, rebook-and-retain]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [../pet-specific/square--mcp-server.md, anthropic-small-business--month-end-prep.md, anthropic-small-business--inventory-planner.md, stripe--mcp-server.md, comparison.md, ../../02-pet-grooming/no-shows-deposits/software-implementation.md, ../../02-pet-grooming/retail-and-product-sales/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

## What it is

Square's official Model Context Protocol server, documented at [developer.squareup.com/docs/mcp](https://developer.squareup.com/docs/mcp) with source at [square/square-mcp-server](https://github.com/square/square-mcp-server). Square hosts a remote server at `https://mcp.squareup.com/mcp` with OAuth sign-in, and publishes a local version run with `npx square-mcp-server start`. Both the docs and the README label it Beta.

## What it does

Gives an agent access to the Square API. It is a thin, general wrapper: three tools (`get_service_info` to discover methods, `get_type_info` to get parameters, `make_api_request` to call) over a catalog of about 40 services, including payments, refunds, payouts, orders, invoices, customers, catalog, inventory, bookings, labor, team, loyalty, gift cards, subscriptions, disputes, locations and vendors. Bookings can be listed, searched, created, updated and cancelled; customers can be read, created, edited and deleted. No tool sends a text or email.

## Trigger conditions

It is a connector, so the agent uses it whenever a task needs Square data or actions. Anthropic's Small Business plugin lists it as a source for `month-end-prep`, `cash-flow-snapshot`, `inventory-planner` and `business-pulse`.

## Inputs and outputs

Input: natural-language requests the agent translates into API calls. Output: raw API responses, which the agent summarizes. There are no built-in reports.

## Tools and connectors required

A Square account. The README recommends the hosted server because OAuth avoids handling access tokens. Per Square's docs, the hosted server reaches production data only; the local server accepts `SANDBOX=true` and `DISALLOW_WRITES=true`.

## Method it encodes

None; it carries no workflow or opinions. The README suggests a discover, inspect, execute pattern. Because one tool executes any API call, an MCP client's approval prompt shows the same tool name whether the call lists payments or issues a refund. The service list includes refunds, payments, catalog and team, so a session with write scopes can change prices, edit customers, cancel bookings and refund money. Square's docs advise reviewing proposed changes before confirming.

## Quality and depth

A capable connector with broad API coverage and almost no guardrails of its own. The read-only switch exists only on the local server, and in the code two calls slip past it (adding or removing a customer from a group); on the hosted server, restrict access through the OAuth scopes granted at sign-in.

## Maintenance, licence and cost

Apache-2.0, actively pushed, no charge for the server.

## Fit for a grooming business

High potential, because Square is widely used by small groomers for card payments and, via Square Appointments, for booking (model knowledge; no usage figure cited). With it an agent can answer the questions a groomer's bookkeeping depends on: daily net payouts versus gross sales and fees, sales by item and by team member, tips by team member, retail stock on hand, gift-card liability, no-show fees collected. The bookings and labor services exist in the catalog; appointment access depends on permission and plan. Reading needs `APPOINTMENTS_READ` and `APPOINTMENTS_ALL_READ` and, per a Square staff [forum reply](https://developer.squareup.com/forums/t/28057), is expected to work on the Free plan. Creating or changing any booking as the seller needs `APPOINTMENTS_WRITE` and `APPOINTMENTS_ALL_WRITE` plus a paid Appointments plan ([Bookings API overview](https://developer.squareup.com/docs/bookings-api/what-it-is)). The appointment side is covered in [the pet-specific entry](../pet-specific/square--mcp-server.md). Groomers on dedicated grooming software (MoeGo, Gingr and similar; owned by the `pet-specific` category listed in `../_taxonomy.md`) will have appointments there and only payments in Square, if at all.

Safety for a groomer: start read-only. Use the local server with `DISALLOW_WRITES=true`, or grant only read scopes on the hosted server. Add write scopes later for narrow jobs such as updating catalog prices, and keep tool approval switched on.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Weekly numbers in two minutes: revenue, average ticket, add-on attach rate and tips by groomer, straight from sales data.
- Commission inputs: sales by team member for the pay period, exported to the commission workbook.
- Retail: feed stock and sales into `inventory-planner` to stop stockouts of the best sellers.
- After a price increase, compare average ticket and appointment count before and after.
- Reconcile payouts to the bank in `month-end-prep` without downloading CSVs.

Example prompt: "Using Square in read-only mode, for the last four full weeks give me, per team member: service sales, add-on sales, retail sales, tips, and number of tickets. Then show total card fees and net payouts for the same period. Don't change anything in Square."
