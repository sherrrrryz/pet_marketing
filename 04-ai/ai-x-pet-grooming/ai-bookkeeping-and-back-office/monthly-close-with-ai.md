---
title: Monthly close with AI - a 60-90 minute playbook for a grooming business
domain: ai
type: ai-bookkeeping-and-back-office
angle: monthly-close-with-ai
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, bookkeeping-tools.md, commission-and-payroll-math.md, prompts-and-templates.md, revenue-impact.md, ../ai-business-planning-and-finance/_overview.md, ../../no-code-workflows/weekly-report.md, ../../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md, ../../../02-pet-grooming/software-booking-systems/payments-and-processing-fees.md, ../../../06-skills/ops-and-bookkeeping/anthropic-small-business--month-end-prep.md, ../../../02-pet-grooming/financial-management-taxes/chart-of-accounts-and-bookkeeping.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Monthly close with AI

This is general information, not tax or accounting advice. The close below produces management numbers you can run the business on; your accountant decides how things are treated for tax.

A "close" means: by a fixed day each month, last month's books are complete, checked against the bank and the grooming software, locked, and read by the owner. Most small groomers never close a month; they hand a shoebox or a bank login to someone in March. The cost of that is not the accountant's bill. It is twelve months of pricing, staffing and spending decisions made without numbers.

Deeper analysis of the finished P&L (break-even, expansion, lease decisions) belongs to [ai-business-planning-and-finance](../ai-business-planning-and-finance/_overview.md). This file stops at "the numbers are right and I have read them".

## What AI does and does not do in the close

| Task | AI role | Human role |
|---|---|---|
| Categorize bank and card lines | Ledger AI suggests; chat assistant can batch-suggest for a CSV | Approve; write rules for repeats |
| Match deposits to grooming-software sales | Chat assistant with analysis tool compares two exports | Explain the differences it cannot |
| Find missing receipts, duplicates, odd amounts | Ledger AI (e.g. Xero says JAX will flag unreconciled items, duplicates, missing documents and anomalies; [Xero release](https://www.xero.com/us/media-releases/new-ai-innovations-xerocon-denver/), announced Aug 2026) | Supply the document or fix the entry |
| Reconcile bank and card accounts | Ledger suggests matches | Click reconcile; the statement balance is the test, not the AI |
| Write the one-page summary and variance notes | Chat assistant | Read it, challenge it, decide actions |
| Decide tax treatment, depreciation, owner pay | None | Accountant |

Intuit advises users to review all outputs of its agents carefully ([Intuit](https://quickbooks.intuit.com/global/resources/product-update/intuit-ai-agents-quickbooks/)). Take the vendor at its word.

## One-time setup (about 2 hours)

1. **Chart of accounts for a groomer.** Keep it short. Income: Grooming services; Add-ons; Retail; No-show and late fees; Tips collected (pass-through; many accountants prefer a liability account, ask yours). Cost lines matching the benchmark table in [cost-structure-benchmarks.md](../../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md): Groomer wages and commission; Support wages; Payroll taxes; Rent or vehicle payment; Fuel and vehicle maintenance; Grooming supplies; Retail cost of goods; Card processing fees; Software; Insurance; Utilities and phone; Marketing; Equipment repair and sharpening; Professional fees.
2. **Bank rules.** For every recurring payee create a rule (supplier -> Grooming supplies; processor fee line -> Card fees). Twenty rules cover most of a groomer's transactions (unsourced estimate).
3. **Separate accounts.** One business checking, one business card. Personal purchases on the business card slow every close.
4. **A close folder.** `Finance/2027-01/` with subfolders `exports`, `statements`, `ai-output`. Same structure every month so an AI agent or a bookkeeper can find things.
5. **A context note** for your chat assistant (business type, staff, pay plan, chart of accounts, last three months' P&L). Paste it or save it in a project so you do not re-explain each month. See [foundations: context and memory](../../foundations/context-and-memory.md).

## The monthly close: 8 steps

Target: done by the 10th. Times are for the 3-groomer salon at about $35,000 a month, roughly 150-250 bank and card lines (unsourced estimate).

| # | Step | Minutes | Output |
|---|---|---|---|
| 1 | Pull exports: grooming-software sales summary by category and by payment type; processor payout report; payroll register; bank and card statements | 10 | Files in `exports` |
| 2 | Clear the categorization queue in the ledger. Accept AI suggestions in bulk for known payees, look individually at anything over $200 or new | 15 | Zero uncategorized lines |
| 3 | Sales tie-out (below) | 15 | Sales in ledger = sales in grooming software |
| 4 | Payroll tie-out: payroll register gross wages + employer taxes = wage lines in the ledger; commission total = figures from [commission-and-payroll-math.md](commission-and-payroll-math.md) | 5 | Labor lines agree |
| 5 | Reconcile bank and card to statement ending balances | 10 | Reconciled |
| 6 | Receipts: attach or note a receipt for every expense over your threshold (suggest $75; choose with your accountant) | 5 | No missing documents |
| 7 | AI review: run CLOSE-02 and CLOSE-03 from [prompts-and-templates.md](prompts-and-templates.md) on the P&L and prior three months | 10 | One-page summary, variance list, questions |
| 8 | Read, decide three actions, lock the month | 10 | Period locked |

Total about 80 minutes. A solo mobile or home-based groomer with 40-80 lines should be at 30-40 minutes.

## The sales tie-out (the step most owners skip)

Your grooming software says what you sold. Your bank says what arrived. They never match exactly, and the gap has only a few legitimate causes. Worked example for the salon, month of November:

| Line | Amount |
|---|---|
| Grooming services and add-ons (software report) | $32,600 |
| Retail | $2,050 |
| No-show and late fees | $350 |
| **Revenue** | **$35,000** |
| Sales tax collected (illustrative) | $169 |
| Tips on cards | $3,900 |
| **Total charged to clients** | **$39,069** |
| Less cash and check payments | -$2,400 |
| **Card volume** | **$36,669** |
| Less processing fees at an illustrative 2.7% blended | -$990 |
| Less last two days of the month not yet paid out | -$2,300 |
| Plus prior month's last two days paid out this month | +$2,150 |
| **Expected card deposits in the bank this month** | **$35,529** |

If the bank shows $35,529 of processor deposits, the month ties. If it shows $34,900, you have $629 to find: a refund not recorded in the software, a chargeback, a fee you did not know about, or a payout to the wrong account. Processing fee norms are in [payments-and-processing-fees.md](../../../02-pet-grooming/software-booking-systems/payments-and-processing-fees.md).

This is the best single use of a chat assistant in the close. Give it the three exports and prompt CLOSE-01; it builds this bridge and lists unexplained differences by day. It will not know why a payout is short, but it tells you which day to look at.

Two entries follow from the bridge, and your ledger or bookkeeper should set them up once as a recurring pattern: (a) record revenue at the gross amount with card fees as an expense, not at the net deposit; (b) keep tips and sales tax out of revenue. An owner who books net deposits as revenue understates sales by the fee and overstates them by tips and tax, and every ratio in [kpi-dashboard.md](../../../02-pet-grooming/unit-economics/kpi-dashboard.md) comes out wrong.

## The AI review: what to ask

Paste or connect the month's P&L plus the previous three months and ask for:

1. Each cost line as a percent of revenue, against your own three-month average and against the ranges you give it from [cost-structure-benchmarks.md](../../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md) (do not let it invent benchmarks).
2. The five largest dollar changes versus the three-month average, each with the likeliest boring explanation (three pay runs in the month, annual insurance premium, quarterly sharpening) and the question you should answer.
3. Loaded labor percent, as defined in [pay-plan-design-playbook.md](../../../02-pet-grooming/staffing-compensation/pay-plan-design-playbook.md).
4. Anything that looks miscategorized (a $1,400 "supplies" line that is probably a dryer).
5. Cash check: ending bank balance, known bills in the next 30 days, payroll dates.

Example output worth having: "Supplies were 5.6% of revenue against your 3.9% average. $410 of the difference is one order from [supplier] on the 14th that appears twice. Check for a duplicate charge." That is a $410 recovery from a ten-minute review.

## Weekly mini-close (10 minutes)

Monthly is too slow for cash. Each Monday: clear the categorization queue, photograph loose receipts, glance at the bank balance against Friday's payroll. If you already run the [weekly report workflow](../../no-code-workflows/weekly-report.md), add two finance lines to it: last week's deposits and uncategorized transaction count.

## Agent-run close: where it stands

With ledger plugins now giving chat assistants read and write access to QuickBooks ([Claude changelog, Dec 2026](https://claude.com/changelog/bringing-quickbooks-financial-platform-into-claude)) and packaged skills such as the month-end prep skill catalogued in [06-skills](../../../06-skills/ops-and-bookkeeping/anthropic-small-business--month-end-prep.md), an agent can do steps 2, 3, 6 and 7 as a draft. My recommendation for a small groomer in December 2026: let it prepare, never let it post without your click, and keep step 5 (reconcile to the statement) as a human action. I have no independent accuracy data on agent-run closes in small service businesses.

## Signs the close is working

- Books are locked by the 10th, three months running.
- The tie-out difference is under $50 or fully explained.
- You can state last month's revenue, loaded labor percent and cash balance from memory.
- Your accountant's year-end cleanup fee goes down. Ask them to quote it both ways.

Set the categories once from the grooming [chart of accounts](../../../02-pet-grooming/financial-management-taxes/chart-of-accounts-and-bookkeeping.md).

## How a groomer makes money with this

1. Do the two-hour setup once, then book a recurring 90-minute close on your calendar on the first non-grooming morning after the 5th.
2. Run the sales tie-out every month. Unrecorded refunds, duplicate supplier charges and unnoticed fee increases show up here first; a 0.3-point processing fee creep on $36,669 of monthly card volume is $110 a month, $1,320 a year.
3. Use the AI review to pick three actions a month, each with a dollar figure (cancel a $49 unused app, reprice a service whose supplies cost jumped, fix the supplier duplicate).
4. Watch loaded labor percent monthly. Catching a 3-point drift in a $420,000 salon one quarter earlier is worth about $3,150 (3% x $105,000).
5. Hand the locked months to your accountant in January, not March, and ask for a lower cleanup fee and one planning call before year-end instead.
