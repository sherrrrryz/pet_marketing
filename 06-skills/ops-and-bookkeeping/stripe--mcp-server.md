---
title: Stripe MCP server and Stripe plugin
domain: skills
type: ops-and-bookkeeping
angle: stripe--mcp-server
skill_name: Stripe MCP (and the `stripe` Claude plugin)
publisher: Stripe
source_url: https://docs.stripe.com/mcp
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, chatgpt, codex, cursor, vscode, any-mcp-client]
requires: [Stripe account; OAuth, or an agent API key with limited permissions]
licence: MIT
cost: free server; Stripe processing fees apply
maintenance: "stripe/ai repo 2.2k stars, last push 2026-12-23 (observed 2026-12-24)"
verification: read-readme
jobs: [report-results, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [square--mcp-server.md, paypal--mcp-server.md, anthropic-small-business--month-end-prep.md, comparison.md, ../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md, ../../02-pet-grooming/recurring-revenue-programs]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Stripe's official remote MCP server at `https://mcp.stripe.com`, documented at [docs.stripe.com/mcp](https://docs.stripe.com/mcp), plus the `stripe` plugin in the official Claude Code marketplace (source in [stripe/ai](https://github.com/stripe/ai)). The plugin's bundled skills are for developers building Stripe integrations (best practices, implementation planning, Connect, test cards, error explanation). For a grooming owner the relevant part is the MCP server, also available as a Stripe connector in Claude's directory.

## What it does

Exposes a small set of tools: search and describe API methods, `stripe_api_read` for any supported GET, `stripe_api_write` for any supported create, update or delete, account info, an analytics tool in public preview that queries metrics and runs financial reports, documentation search, and Treasury tools (balance summary, send, transfer and convert money) in public preview.

Supported methods relevant to a small service business include listing charges, payouts, balance transactions, refunds, disputes, invoices and subscriptions; creating customers, products, prices, coupons, promotion codes, payment links, invoices and subscriptions; cancelling subscriptions; creating refunds; and voiding invoices.

## Trigger conditions

Any task needing Stripe data or actions. Anthropic's Small Business skills read Stripe for settlement reconciliation, cash forecasting and overdue invoices.

## Inputs and outputs

Requests in; API data and created objects out. The analytics tool can build queries from natural language.

## Tools and connectors required

OAuth for interactive use; an agent API key with only the needed permissions for unattended use. Per the docs, OAuth sessions end 14 days after authorization, and from January 11, 2027 the server stops accepting full-access secret keys and non-agent restricted keys.

## Method it encodes

No business workflow, but real safety design:

- Certain actions carry a "Human confirmation" requirement enforced by Stripe, separate from the client's own tool approval. The docs mark refunds, sending money, transferring money and currency conversion this way: the agent gets a link, the owner approves in the Dashboard, and the request expires after 24 hours if not approved.
- Because one write tool covers many actions, the docs note that confirmation depends on the action, not the tool name.
- Stripe advises turning on tool approval and being careful when combining its server with others, citing prompt injection.
- Access can be granted separately for live mode and sandboxes, and an administrator can switch MCP access off for the whole team and revoke sessions.

## Quality and depth

The most mature payments connector in this category: documented method list, dashboard-side confirmation for money movement, session management and audit logs of tool calls.

## Maintenance, licence and cost

MIT for the repo; pushed the day before observation. No fee for the server.

## Fit for a grooming business

Conditional. Few groomers use Stripe as a counter POS; many use it indirectly, because booking software and website checkouts often process through Stripe or a Stripe-based processor (model knowledge; check your software's settings). If you have your own Stripe account, the connector is useful for: reconciling payouts, reviewing disputes and chargebacks on no-show fees, creating payment links for deposits or gift cards, and managing membership subscriptions (wash clubs, prepaid plans). If your grooming software holds the Stripe relationship, you may have no direct access and this connector does nothing for you.

Safety: grant read-only permissions to start. Creating payment links and coupons is low risk; subscription cancellation, invoice voiding and refunds change what customers are charged, so keep approval on.

## How a groomer makes money with this

- Review every dispute monthly, see which no-show or cancellation charges were lost, and tighten the policy wording and consent flow (`../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md`).
- Create a deposit payment link for new-client and large-breed bookings (`../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md`).
- List membership subscriptions with failed payments and follow up the same week; failed renewals are silent churn.
- Use net payout data for month-end reconciliation.

Example prompt: "Read-only in Stripe live mode: list disputes from the last 90 days with reason and outcome, list active subscriptions with a failed latest payment, and give me gross charges, fees, refunds and net payouts by week for last month."
