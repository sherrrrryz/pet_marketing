---
title: bookkeeping-close (OneWave AI)
domain: skills
type: ops-and-bookkeeping
angle: onewave-ai--bookkeeping-close
skill_name: bookkeeping-close
publisher: OneWave AI (onewave-ai, community)
source_url: https://github.com/onewave-ai/claude-skills/tree/main/bookkeeping-close
kind: claude-skill
runs_on: [claude-code, cowork, any agent that reads SKILL.md folders]
requires: [bank or card statement and ledger exports (CSV / OFX), or QuickBooks Online / Xero / Mercury access; Python to run the bundled reconcile script]
licence: MIT
cost: free
maintenance: "onewave-ai/claude-skills 488 stars, last push 2026-12-04 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its four reference files or two scripts"
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [anthropic-small-business--month-end-prep.md, cluster--alirezarezvani-finance-and-bizops.md, intuit--quickbooks-plugin.md, comparison.md, ../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

A community bookkeeping skill from [onewave-ai/claude-skills](https://github.com/onewave-ai/claude-skills/tree/main/bookkeeping-close), a pack of 200+ skills by OneWave AI. The folder holds the skill file (82 lines, about 1,190 words), a `reconcile.py` script, three reference files (categorization rules, close checklist, platform notes) and a worked example with fixture CSVs. I read the skill file; I did not run the script.

## What it does

Categorizes bank and card transactions to a chart of accounts, reconciles a statement against the ledger, works a month-end checklist, and produces a close package for the accountant.

## Trigger conditions

Categorizing transactions, reconciling a bank or card statement, running a month-end close, or preparing a package for an accountant, for a small or midsize business.

## Inputs and outputs

Inputs per account: the statement's dates and beginning and ending balances taken from the statement itself, statement lines (CSV or OFX), the ledger register for the same account exported from the date of the oldest uncleared item, the book balance, the chart of accounts and existing bank rules. Output: one close package per period: reconciliation proof per account, reconciling items with ages, a review queue of uncategorized and low-confidence items, proposed adjusting entries, accountant questions and checklist status.

## Tools and connectors required

Works from exported files. It notes that neither the QuickBooks Online API nor the Xero accounting API can mark items reconciled, so reconciliation is always finished inside the product.

## Method it encodes

This is the most bookkeeping-literate text in the category. It opens by listing how language models get reconciliations wrong (flipped signs, treating an uncleared check as an error, counting an own-account transfer as income, missing a double import, forcing a zero) and builds rules against each:

- Normalize signs first; "debit" means opposite things on a bank statement and in a ledger.
- Prove the statement rolls forward (beginning plus lines equals ending) before matching anything.
- Match in tiers: exact, check number, same amount in a date window, near amount with similar description, one-to-many for batched deposits.
- Outstanding items are timing, not errors; anything older than 90 days is stale and goes to the accountant.
- Transfers between own accounts and credit-card payments belong on the balance sheet.
- A difference divisible by 9 suggests transposed digits.
- "Never plug": no suspense or discrepancy entry to force a balance; report the variance and what was ruled out.
- Categorization carries a confidence level; only high-confidence items post without review.
- Adjusting entries are proposed, marked for accountant review, and never posted by the skill.
- Bookkeeping, not tax: anything with a tax consequence is recorded as fact and listed for the accountant.

## Quality and depth

Deep, specific and honest about limits ("state plainly what was not verified"). It has a deterministic script with exit codes and test fixtures. Less polished on delivery than Anthropic's skill: no connector-specific instructions and no owner-language narrative.

## Maintenance, licence and cost

MIT; the pack was pushed three weeks before observation. It is a community project with modest adoption compared with Anthropic's plugin.

## Fit for a grooming business

High, particularly for owners who keep books from bank exports without connectors, and for agents other than Claude Cowork. The batched-deposit rule is exactly the Square or Stripe situation: one bank deposit equals many grooming tickets net of fees. The own-account transfer and credit-card-payment rules prevent the most common do-it-yourself errors (counting an owner transfer as income, or expensing both the card charges and the card payment). The processor "clearing account" idea is the right structure for gift cards and deposits held before service. A solo home-based groomer can run it monthly on one checking account and one card. Sales tax and payroll are out of its scope by design.

Compared with `month-end-prep`: use Anthropic's skill when QuickBooks or Xero and a processor are connected and you want a narrated packet; use this one when working from files or when you want stricter reconciliation proof. They do not conflict.

## How a groomer makes money with this

- First, have someone technical read the skill's reference files and two scripts (we did not), and keep that exact version. Remove full account numbers from the exports.
- Trustworthy books at low cost: a clean monthly package reduces what you pay a bookkeeper or accountant to fix things.
- Find double-counted revenue or expenses that distort margin, and therefore pricing decisions.
- Surface stale uncashed checks and unrecorded bank fees.
- Know real monthly profit, which is the basis for owner pay (`../../02-pet-grooming/unit-economics/owner-pay-and-profit-benchmarks.md`).

Example prompt: "Reconcile my business checking for November. Attached: the bank statement CSV and the QuickBooks register export for the same account. Statement beginning balance 8,412.07, ending 11,950.63. Square deposits are batched daily net of fees. Show me the two-sided proof, anything unmatched, and proposed entries for my accountant to review. Don't force it to balance."
