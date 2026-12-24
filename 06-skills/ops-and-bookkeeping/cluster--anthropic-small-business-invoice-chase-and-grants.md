---
title: invoice-chase and grant-rfp-writer (Anthropic small-business)
domain: skills
type: ops-and-bookkeeping
angle: cluster--anthropic-small-business-invoice-chase-and-grants
skill_name: invoice-chase / grant-rfp-writer
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none (an unpaid-invoice CSV, or organization documents, is enough); optional ledger (QuickBooks, Xero, Zoho Books, MYOB, NetSuite), PayPal, Stripe, Square, Shopify, Airwallex, mail, Trello]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan; connected tools billed by their vendors
maintenance: "plugin v1.35.4 dated 2026-12-16; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 1
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [anthropic-small-business--cash-flow-snapshot.md, intuit--quickbooks-plugin.md, comparison.md, ../../02-pet-grooming/no-shows-deposits/policy-design.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# invoice-chase and grant-rfp-writer

## What it is

Two back-office skills in Anthropic's [small-business plugin](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills). They share a file because both score low for groomers. Both SKILL.md files and all their reference files were read in full.

## What it does

`invoice-chase` finds overdue invoices, removes any that may already be paid, and drafts one reminder per customer in a tone set by payment history. `grant-rfp-writer` finds funding or contract opportunities, decides whether to bid, drafts the response and tracks deadlines.

## Trigger conditions

Unpaid invoices, late customers or money owed; looking for grants, answering a solicitation, or checking eligibility.

## Inputs and outputs

`invoice-chase`: an aging report and recent payments in; a ranked list and reminder drafts out. `grant-rfp-writer`: entity facts, registrations, certifications and past submissions in; a go or no-go verdict, a compliance matrix, a draft with gaps marked, and calendar deadlines out.

## Tools and connectors required

Neither needs a connector. A ledger and payment processor make `invoice-chase` automatic. Its described send route is a PayPal invoice reminder; one reference file also lists Stripe's. Other reminders become mail drafts. Square is only checked for recent payments, so unpaid Square invoices must come in as a CSV. Grants have no feed connector: it searches public US portals such as SAM.gov and Grants.gov.

## Method it encodes

**invoice-chase**
- Cross-check recent payments first: seven days in PayPal, fourteen elsewhere. A match on email is held out for checking. A match on name only stays in the batch marked "verify", so check those rows before approving.
- Grade over twelve months: mostly on time gets a gentle note, usually late a firm one with a date, and anything between, or fewer than three invoices, a neutral one.
- One email per customer, however many invoices. One approval covers one batch.

**grant-rfp-writer**
- Go or no-go before writing, in order: eligibility, mandatory qualifications, compliance mechanics, capacity, odds.
- Build the compliance matrix before any prose and weight effort to the scoring criteria.
- Never invent a figure, certification or past result; leave a marked gap.
- The owner submits. Registrations are watched 60 days before expiry, and post-award reports go on the calendar.

## Quality and depth

Deep and careful. The already-paid check is the best idea in `invoice-chase`; the forced go or no-go is the best in the other. A for-profit owner asking `grant-rfp-writer` for a commercial proposal is offered `proposal-builder` instead.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic. The paid-plan requirement comes from [Anthropic's tutorial](https://claude.com/resources/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

Fit 1. Groomers are paid at pickup, so there is little to chase, and the grant skill is written for nonprofits, government contractors and education. Exceptions: a salon that bills a rescue, boarding kennel or shelter monthly, or one bidding for a municipal shelter's grooming contract or a local small-business grant. Some grants repay you only after you spend, so check cash first. No-show fees are a policy and card-on-file problem, not an invoice reminder; see [policy design](../../02-pet-grooming/no-shows-deposits/policy-design.md).

## How a groomer makes money with this

1. Prevent receivables: take deposits and payment at pickup.
2. If you bill partners, run `invoice-chase` monthly on the unpaid list and keep the relationship tone gentle.
3. Before spending an evening on a grant, ask only for the go or no-go.

Example prompt: "Here are my unpaid invoices to two rescues and a boarding kennel, plus last month's payments. Remove anything that may already be paid, then draft one friendly reminder each. Do not send."
