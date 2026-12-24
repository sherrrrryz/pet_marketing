---
title: Mistakes and failure modes when using AI for planning and finance - with the dollar cost of each and a pre-decision checklist
domain: ai
type: ai-business-planning-and-finance
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, fundamentals.md, pnl-analysis-prompts.md, expansion-and-second-van-decision.md, lease-and-contract-review.md, ../../foundations/limits-and-hallucination.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../cost-and-roi/mistakes-and-failure-modes.md, ../../../02-pet-grooming/unit-economics/unit-economics-mistakes.md, ../../../02-pet-grooming/staffing-compensation/compensation-mistakes.md, ../../../01-marketing/customer-lifetime-value-unit-economics/mistakes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

AI makes financial analysis cheap and fast, which makes wrong analysis cheap and fast too. The errors below are the ones that cost real money in a grooming business. Dollar figures use the worked models in [02-pet-grooming/unit-economics](../../../02-pet-grooming/unit-economics/_overview.md) (modelling assumptions, unsourced estimates); the mistakes in the economics themselves are in that folder's [unit-economics-mistakes](../../../02-pet-grooming/unit-economics/unit-economics-mistakes.md). This file covers what goes wrong when an AI is doing the analysis.

## The twelve, ranked by what they cost

| # | Mistake | What it looks like | Cost in the models |
|---|---|---|---|
| 1 | Optimistic inputs, confident output | You type "5 dogs a day by month 3"; the model builds a beautiful plan on it | Second van reaching 4 dogs instead of 5: payback moves from month 22 to month 47 |
| 2 | Letting the model do arithmetic in prose | A loan payment or percentage "calculated" in a chat sentence | A payment understated by $100 a month on a 7-year note is $8,400 |
| 3 | Owner's wage left out | The AI reports "profit margin 22%" on a salon where the owner grooms unpaid | Real profit is $27,018, not $78,858; a second location copied from that number loses about $29,000 a year |
| 4 | Industry averages substituted for your numbers | "Typical grooming salons spend 30% on labour" appears with no source | Decisions benchmarked against a made-up figure |
| 5 | Loan principal and cash timing ignored | Model uses P&L profit as if it were cash | The van payment takes $1,416 a month out of the bank; the P&L shows only the interest part as an expense |
| 6 | Ramp-up assumed away | Year-1 revenue = full-book revenue | The second van's first four months lose about $2,800 on top of $25,000 up front |
| 7 | Capacity not checked | Plan needs 7.5 dogs per groomer per day | A physically impossible plan; the gap to a realistic 6 is about $37,000 of contribution a year in the 3-groomer salon |
| 8 | Believing a contract summary without section references | "No personal guarantee" when the guaranty was a separate exhibit not uploaded | Up to about $130,000 of remaining rent at month 24 of the example lease |
| 9 | One scenario only | No cautious case | You learn the downside from the bank balance |
| 10 | Formula errors copied forward | A range that stops one row short; a hard-typed number inside a formula | Any size. Audit studies found errors in 94% of 88 real spreadsheets reviewed ([Panko](https://arxiv.org/pdf/0802.3457)) |
| 11 | Uploading sensitive data | Payroll file with Social Security numbers, bank statements with account numbers, client lists | A privacy exposure with no upside: the analysis never needed those fields |
| 12 | Asking legal or tax questions as if the answer were settled | "Can I classify my groomers as contractors?" answered with a confident yes | Misclassification back-taxes and penalties; state-specific. See [employee-vs-contractor-classification](../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md) |

Row 7 arithmetic: 1.5 dogs x 3 groomers x 240 days x $34.47 = $37,228.

## Why assistants fail this way

Five behaviours to expect, so you can design around them (explained in general terms in [foundations/limits-and-hallucination](../../foundations/limits-and-hallucination.md)):

1. **They agree with you.** Ask "does a second van make sense?" with rosy inputs and you get yes. Ask the same model to attack the plan and it finds real holes. Use both.
2. **They fill gaps silently.** Missing a number, the model picks a plausible one and carries on unless told to stop and ask.
3. **They are fluent, not careful, with numbers.** Text prediction is not calculation. Code execution and spreadsheet formulas fix this; prose does not.
4. **They lose track in long chats.** After many turns an early input (your commission rate, your square footage) can drift. Restate inputs in a table before any final run.
5. **They do not know your market.** Rent per square foot on your street, groomer pay in your town, how many doodles live in your zip codes: none of that is in the model reliably.

## Fixes that take one line each

Add these to the business-context block in [fundamentals.md](fundamentals.md) or to the end of a prompt.

| Problem | Line to add |
|---|---|
| Arithmetic in prose | "Use code or spreadsheet formulas for every calculation. Never state a computed number you did not calculate." |
| Silent gap-filling | "If any input is missing, stop and ask. Do not assume." |
| Fake benchmarks | "Do not cite industry figures unless I supplied them. If you use one from memory, label it UNVERIFIED." |
| Agreeableness | "Before answering, list the three strongest reasons this plan fails." |
| Missing owner wage | "Treat my labour as a cost at $[X] an hour or [45]% of the revenue I produce, before calculating profit." |
| Profit confused with cash | "Show profit and cash separately. Include loan principal, owner draws and tax payments in cash." |
| Contract misreads | "Quote the section number for every statement. Write NOT FOUND rather than inferring." |
| Drift in long chats | "Restate all inputs in a table and wait for my confirmation before the final calculation." |

## The second-opinion routine

For any decision above about $5,000 (my threshold; pick yours):

1. Build the model with one assistant.
2. Open a fresh chat, or a different assistant, with no history. Paste only the inputs and the question. Do not paste the first answer.
3. Compare the two results. If they differ by more than 2%, one has an error; ask each to show its working on the line that differs.
4. Then give the second assistant the plan and ask for the pre-mortem in [expansion-and-second-van-decision.md](expansion-and-second-van-decision.md).

Two independent runs that agree are not proof the plan is good. They are reasonable evidence the arithmetic is right. Whether the inputs are right is your job.

## Sanity anchors

If an AI's output for a grooming business falls far outside these, look for an error before believing it. All are base-case values from the unit-economics models, so treat them as shapes, not standards.

| Number | Salon (3 groomers) | Mobile owner-operator | Home solo |
|---|---|---|---|
| Revenue per groomer-day | about $480 | about $625 | about $375 |
| Contribution per dog | about $34 | about $109 | about $70 |
| Labour incl. owner's grooming wage | about 65% of revenue | n/a | n/a |
| Owner's total take | about 22% of revenue | about 65% | about 82% |
| Operating profit after owner's wage | about 7.5% | about 14.5% | about 32% |
| Break-even dogs per day | 14.7 of 18 groomed | 1.3 | 0.6 |

A model that shows a commission salon netting 30% after paying the owner, or a hired-groomer van earning what an owner-operator van earns, has dropped a cost.

## Privacy and professional limits, in brief

- Remove client names and contact details, employee identifiers, tax IDs and account numbers before upload. Turn off training on your data or use a business plan. Two-line summary only; the rules are in [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).
- An assistant is not a CPA, attorney or lender. Use it to prepare questions and documents for them. For anything involving a personal guarantee, worker classification, entity or tax elections, or a franchise agreement, pay for the hour.
- Do not give an AI agent access to move money, sign documents or submit loan applications. Analysis only.

## Pre-decision checklist

Tick every line before acting on an AI-built financial model.

```
[ ] The model's totals reconcile to my P&L or bank statement
[ ] Every input is marked GIVEN (mine) or ASSUMED, and I have replaced or accepted each ASSUMED one
[ ] My own labour is included at a market wage
[ ] There are three scenarios, and I can survive the cautious one
[ ] Cash is modelled month by month, including loan principal and the ramp
[ ] The plan fits physical capacity (dogs per groomer per day I have actually achieved)
[ ] I hand-checked one row with a calculator
[ ] A second, fresh chat reproduced the key number
[ ] The pre-mortem is written and its top two warning numbers are on my weekly sheet
[ ] Contract statements have section references and an attorney has seen the guarantee terms
[ ] No client, employee or account identifiers were uploaded
[ ] I wrote down the kill number and the date I will check it
```

## How a groomer makes money with this

1. Paste the eight one-line fixes into your standing instructions today. They prevent most of the table above at no cost.
2. Use the second-opinion routine on anything over your dollar threshold. Ten minutes against a five-figure mistake.
3. Keep the sanity-anchor table next to your screen. It catches dropped costs faster than rereading formulas.
4. Count your own wage in every model. It is the difference between a business worth copying and one that only works because you are in it.
5. Run the checklist before signing a lease, loan or hire. If you cannot tick a line, that line is the next piece of work.
