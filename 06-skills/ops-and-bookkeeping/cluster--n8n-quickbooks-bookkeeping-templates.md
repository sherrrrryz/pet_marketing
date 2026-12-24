---
title: n8n bookkeeping templates for QuickBooks Online (bank statement to transactions; emailed invoice to bill)
domain: skills
type: ops-and-bookkeeping
angle: cluster--n8n-quickbooks-bookkeeping-templates
skill_name: "Post bank statement transactions to QuickBooks Online using OpenRouter AI (12344); Process emailed PDF invoices into QuickBooks bills with OpenAI (14085)"
publisher: InfyOm Technologies (12344); Codez & AI (14085), on n8n.io
source_url: https://n8n.io/workflows/12344-post-bank-statement-transactions-to-quickbooks-online-using-openrouter-ai/
kind: agent-template
runs_on: [n8n]
requires: [n8n (cloud or self-hosted), QuickBooks Online OAuth, an LLM API key (OpenRouter or OpenAI), Gmail OAuth for 14085]
licence: not stated
cost: templates free; n8n hosting, model usage and QuickBooks subscription are paid
maintenance: "12344 updated about 3 weeks before observation; 14085 last updated about 9 months before (observed 2026-12-24)"
verification: listing-only
jobs: []
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: cost
related: [anthropic-small-business--ap-processor.md, anthropic-small-business--month-end-prep.md, intuit--quickbooks-plugin.md, comparison.md, ../../04-ai/no-code-workflows, ../../04-ai/risks-and-compliance/hallucination-and-brand-risk.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Two free community workflow templates on n8n.io, included as the non-Claude equivalent for bookkeeping automation: [template 12344](https://n8n.io/workflows/12344-post-bank-statement-transactions-to-quickbooks-online-using-openrouter-ai/) by InfyOm Technologies and [template 14085](https://n8n.io/workflows/14085) by Codez & AI. I read the listing pages only, not the workflow JSON, so node-level behavior is as the listings describe.

## What it does

- **12344**: a form accepts a bank-statement PDF (password-protected ones included), an AI agent extracts each transaction, a switch sends credits down an income path (find or create customer, post a Sales Receipt) and debits down an expense path (find or create vendor, map a category by keyword from the chart of accounts, post a Purchase).
- **14085**: polls Gmail every 15 minutes for PDF attachments, classifies whether each is an invoice, extracts vendor, number, amount, dates and lines, finds the vendor in QuickBooks, creates a bill, attaches the PDF and emails a confirmation.

## Trigger conditions

Not conversational. 12344 runs when someone submits the form; 14085 runs on a timer against an inbox.

## Inputs and outputs

Inputs: a statement PDF, or invoice emails. Outputs: records written directly into QuickBooks Online (sales receipts, purchases, bills), plus a confirmation email in 14085.

## Tools and connectors required

An n8n instance, QuickBooks Online credentials, a model API key, and configuration of the company ID and the bank, income and expense account IDs. 12344's listing names a free hosted model as its default.

## Method it encodes

The opposite design philosophy to Anthropic's Small Business skills. Both templates post to the ledger automatically. The 12344 listing says it "Eliminates manual accounting entry completely" and describes no review step; 14085 creates bills with no approval, with humans involved only when extraction fails or a vendor is not found. Categorization in 12344 is keyword mapping. 14085's listing states a limit: the QuickBooks node supports one line per bill, so all lines are merged into the description.

## Quality and depth

Useful as starting points for someone comfortable with n8n. As delivered they carry clear bookkeeping risks:

- Posting every bank credit as a new Sales Receipt will double-count revenue in any business whose sales already reach QuickBooks from a POS or processor feed.
- No duplicate detection is described, so re-uploading a statement would post everything again.
- Keyword category mapping and an unreviewed free model make miscoding likely.
- A single-line bill loses the split between, say, retail stock and salon supplies.

## Maintenance, licence and cost

Free to copy from n8n's library; no licence terms shown on the listings I read. Community-maintained, with one updated recently and one not for most of a year.

## Fit for a grooming business

Low as-is. A salon whose Square or Stripe sales already sync to QuickBooks should not run 12344 on bank deposits. 14085 fits a shop with enough supplier invoices arriving by email to matter, which is usually a multi-location operation, and only if someone reviews the created bills. For most groomers, Anthropic's `ap-processor` does the same extraction with deduplication, uncertain fields left blank and two approval gates, and needs no workflow hosting.

Where n8n does earn a place is in unattended, low-risk plumbing: saving every emailed supplier invoice to a dated folder, or logging daily POS totals to a sheet. See `../../04-ai/no-code-workflows` for the wider pattern. If you adapt either template, add a human approval node before the QuickBooks write, a duplicate check on invoice number or on date plus amount plus payee, and test in a QuickBooks sandbox company first.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Save bookkeeper hours in a chain by auto-drafting bills from emailed invoices, with a review queue.
- Capture every receipt the day it arrives so deductions are not lost at year end.
- Do not use automatic posting to save an hour a month at the cost of books you cannot trust; wrong books lead to wrong prices and wrong tax payments.

Example instruction to an n8n builder (not a chat prompt): "Adapt the emailed-invoice-to-bill workflow so that it writes each extracted invoice to a Google Sheet review queue with the PDF link, and only creates the QuickBooks bill when I tick Approved. Reject any invoice number already in the sheet."
