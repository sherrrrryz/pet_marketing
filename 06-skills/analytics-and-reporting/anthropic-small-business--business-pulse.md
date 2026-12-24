---
title: business-pulse (Anthropic Small Business plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-small-business--business-pulse
skill_name: business-pulse
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/business-pulse
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none (owner-supplied numbers work); optional ledger (QuickBooks, Xero, Zoho Books, MYOB), Square / Stripe / PayPal, Gusto, HubSpot, Google Calendar, Gmail or Microsoft 365, Slack, Shopify and others]
licence: Apache-2.0
cost: free (needs a paid Claude plan)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-small-business--growth-pulse.md, anthropic-small-business--report-builder.md, cluster--anthropic-small-business-briefs-and-reports.md, anthropic-product-management--metrics-review.md, ../ops-and-bookkeeping/anthropic-small-business--cash-flow-snapshot.md, ../ops-and-bookkeeping/cluster--anthropic-small-business-invoice-chase-and-grants.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# business-pulse (Anthropic Small Business plugin)

## What it is

The one-page snapshot skill in Anthropic's `small-business` plugin: cash, sales, pipeline, this week's commitments and a watch list, ending in the one thing to act on. Source: [SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/business-pulse/SKILL.md) and five reference files, all read in full. The `monday-brief` and `report-pack` workflows run it first.

## What it does

Reads every connected source at once, works out trends, gives each section a green, yellow or red status, names specific risks and picks one priority.

## Trigger conditions

Asking how the business is doing, what you are missing, or for a daily brief or Friday recap. Start-of-week requests go to `monday-brief`. You can ask for less: cash only, the watch list only, or a quick version before a call.

## Inputs and outputs

In: connected tools. With none, it asks once for four things: cash now and a week ago, anything overdue, this week's sales against a normal week, and current worries. Out: a chat summary and a web page, with missing sources listed at the end. A page built from typed numbers says so.

## Tools and connectors required

None. Each connection adds a section: accounting software for cash and unpaid invoices; Square, Stripe or PayPal for sales; Gusto for the next payroll date and amount; calendar and email for commitments and complaints. It does not read a CSV itself; it points you to `report-builder` or `cash-flow-snapshot` for that.

## Method it encodes

- **Do the work, do not ask.** It reads all sources without checking first, because reading changes nothing.
- **One broken connection never stops the page.** Errors go in the appendix.
- **Every risk names a record and a next step:** who, how much, how late.
- **Every number shows its change**, or says there is no earlier figure.
- **Never estimate.** A missing source is "n/a".
- **One source for revenue**, so a sale recorded in Square and in the books is not counted twice.
- **Monday and Friday versions differ:** what is coming, and what happened.
- **Posting to Slack needs an explicit yes.** Nothing else goes out.

## Quality and depth

Medium-deep, with a fixed layout and written cut-offs. Those cut-offs are generic, and the skill says to tune them. Cash is green only at six months of runway or more. **A single failed payment is flagged only above $200**, so a declined $75 groom would not be listed unless there were three or more failures that week. Marketing appears only as TikTok ad spend beside sales. A Monday or Friday run needs the app's scheduled tasks, since the plugin has no scheduler.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic, version 1.35.4 (2026-12-16). Free, but the plugin needs a [paid Claude plan](https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

Good for money, thin on appointments. A groomer with Square or Stripe, accounting software and a calendar gets a real weekly picture just by connecting them, and the typed-numbers route suits a solo operator. The email scan looks for words such as "cancel", "refund" and "complaint", which catches unhappy clients early. But unpaid invoices and pipeline are mostly empty for a business paid at pickup. What a groomer most needs is absent: next week's bookings against capacity, open slots, no-shows, rebooking and new clients. Those come from an export through [report-builder](anthropic-small-business--report-builder.md).

## How a groomer makes money with this

1. Connect your payment processor, accounting software and calendar. Run it Monday and Friday.
2. Lower the failed-payment cut-off to about $25 so declined grooms, deposits and memberships are listed, then contact those clients that day. Do not re-run a card without checking what was agreed.
3. Ask it to compare the next payroll with last week's deposits; it reports the payroll figure but does not make that comparison itself.
4. Add a saved bookings report, so Monday shows open slots to fill as well as cash.

Example prompt: "How is the business doing? Use Square, QuickBooks and my calendar. Show this week against last week, list every failed payment over $25 with the client's name, tell me the one thing to deal with today, and do not guess any number you cannot pull."
