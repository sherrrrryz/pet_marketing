---
title: cash-flow-snapshot (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: anthropic-small-business--cash-flow-snapshot
skill_name: cash-flow-snapshot
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/cash-flow-snapshot
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [one of a ledger connector / Square / Stripe / PayPal / Shopify, or a CSV upload; the xlsx skill for the workbook]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [anthropic-small-business--month-end-prep.md, anthropic-small-business--payroll-prep.md, cluster--anthropic-office-file-skills.md, comparison.md, ../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

A forecasting skill in Anthropic's Small Business plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/cash-flow-snapshot)). It is reused by three of the plugin's chains: `/close-month`, `/plan-payroll` and `/pay-the-bills`. The skill text and all three reference files were read in full.

## What it does

Builds a 30/60/90-day cash forecast from receivables, payables, recurring fixed costs and processor payout history, with confidence bands and named risk flags, and delivers a chat summary plus an XLSX workbook.

## Trigger conditions

Questions about cash ahead: forecasting cash flow, "will I make payroll", runway, a cash crunch. Also called by the chains above after books are closed or before a payment run.

## Inputs and outputs

Inputs: an opening bank balance with its date (pulled from the ledger's balance sheet or asked for), AR aging, AP, recurring costs, and sales or payout history from Square, Stripe, PayPal or Shopify. With Gusto connected it reads the next payroll date and amount. Output: a chat summary and a workbook with Summary, Detail and Risks sheets.

## Tools and connectors required

Any one live source is enough; with none, the skill asks for a CSV of income and expenses. It records which sources were used because fewer sources widen the bands.

## Method it encodes

- The opening balance is mandatory. The skill is told never to assume one; without it the output is headed as net change only and cash-on-hand risk flags are dropped.
- Ledgers are treated as peers: if two are connected, the owner names the source of record and totals come from that one only.
- Inflows are money already owed: invoices due in each window, or payouts for orders already placed. Nothing tells it to project future walk-in sales, bookings or tips.
- Confidence bands measure how late customers pay. With too little history the band is 30%; for near-instant payment such as Square it is fixed at 5%.
- A cost seen three or more times is treated as fixed and shown to the owner to confirm.
- The top five risks are named specifically (a particular invoice, a particular date).

## Quality and depth

Medium-deep, but built for businesses that send invoices. The worked example shows no costs at all in days 61 to 90 and only one payroll, so check that rent, payroll and loan payments appear in every window.

## Maintenance, licence and cost

Apache-2.0, maintained in Anthropic's repo with the rest of the plugin.

## Fit for a grooming business

Fit 3, lowered from 4 after reading the references: the forecast counts only money already owed, and a groomer paid at pickup is owed almost nothing. Run as shipped, it can show rent and payroll going out with almost no income coming in. The fix is to supply expected takings per week yourself, from the booked calendar plus your usual walk-ins, and to lower them for slow weeks such as January. Ignore the 5% band: it says card money arrives on time, not that the week will be busy. Ask for a slow-week version instead. Mobile groomers should add fuel and van maintenance as known outflows. A multi-location chain should run it per location and consolidated.

## How a groomer makes money with this

- Run it before any commitment that locks in fixed cost: hiring a second groomer, a new tub or dryer, a van lease. See break-even math in `../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md`.
- Use the 60-day view to time supply and retail orders so cash is not stuck in stock during slow weeks.
- When the forecast shows a thin week, send fill-the-book offers before it arrives, only to clients with a recorded opt-in to marketing.
- Avoid overdraft and late-payment fees by seeing payroll collisions two weeks out.

Example prompt: "Forecast my cash for the next 90 days. Opening balance is 14,200 as of today. I am paid at pickup, so use these expected weekly takings from my booked calendar as income, and show a second version 25% lower. Payroll is every other Friday and rent is due on the 1st; include both in all three months. Can I afford a 3,800 dryer in February?"
