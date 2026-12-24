---
title: Commission and payroll math with AI - a checker for every pay run
domain: ai
type: ai-bookkeeping-and-back-office
angle: commission-and-payroll-math
applies_to: [salon, mobile, multi-location]
revenue_lever: cost
related: [_overview.md, bookkeeping-tools.md, prompts-and-templates.md, monthly-close-with-ai.md, mistakes-and-failure-modes.md, ../ai-hiring-and-staffing/_overview.md, ../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md, ../../../02-pet-grooming/staffing-compensation/tips-handling.md, ../../../02-pet-grooming/staffing-compensation/pay-plan-design-playbook.md, ../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md, ../../../06-skills/ops-and-bookkeeping/anthropic-small-business--payroll-prep.md, ../../../02-pet-grooming/financial-management-taxes/payroll.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Commission and payroll math with AI

This is general information, not tax, payroll or legal advice. Wage rules differ by state and province. Have an accountant or payroll provider confirm your plan, and use AI as a second pair of eyes on the arithmetic, never as the authority on what the law requires.

Pay structures themselves (what rate, what base, hybrids, bather splits) are covered in [02-pet-grooming/staffing-compensation](../../../02-pet-grooming/staffing-compensation/_overview.md). This file assumes you have a written plan and shows how to use AI to apply it correctly every pay period.

## Why this is the highest-value back-office use

Commission payroll in a grooming salon is a small calculation done 26 times a year on messy inputs: refunds, redos, owner-chosen discounts, no-show fees, per-service rates, bather splits, tips, retail. Each one is a line in the commission-base table in [commission-rates-and-math.md](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md). Errors are usually systematic: the same wrong column is used every period.

Two properties make it a good AI task:

1. The rules are yours and can be written down once.
2. The check is cheap: the AI recomputes from the raw export and you compare its total to your payroll entry. A mismatch is a flag, not an answer.

One property makes it a dangerous AI task: a chat model that does arithmetic "in its head" can slip on long columns. Always tell it to use its data-analysis or code tool and to show row counts and subtotals. If your assistant has no such tool, use it only to write spreadsheet formulas and let the spreadsheet do the sums.

## The division of labor

| Step | Who does it | Tool |
|---|---|---|
| Record each sale with the right staff member, service, add-on, discount, tip | Front desk / groomer at checkout | Grooming software |
| Apply commission rates | Grooming software payroll report | e.g. MoeGo's payroll report covers commission, tips, hourly wages and hours, with per-service rates that override the staff rate ([MoeGo help](https://help.moego.pet/en/articles/11825456-moego-insights-payroll-report), [setup](https://help.moego.pet/en/articles/11116735-set-up-staff-payroll)) |
| Recompute independently from the raw sales export and compare | AI assistant with analysis tool | ChatGPT, Claude or Gemini, about $20 a month |
| Minimum-wage floor check per workweek | AI assistant, then you | Same |
| Enter commission and tips, run payroll, file taxes | You, in payroll software | Gusto, Square Payroll, QuickBooks Payroll |
| Decide anything about law (overtime, tip credits, deductions from pay) | Accountant / payroll provider / state labor agency | Not AI |

## Step 1: write the plan as a rules block

Do this once. It becomes the top of every pay-run prompt. Example for a salon consistent with the sibling domain's recommendations:

```
COMMISSION PLAN - [SALON NAME], effective [DATE]
- Pay period: biweekly, Monday to Sunday x 2. Workweek for wage-floor checks: Monday to Sunday.
- Groomer service commission: 45% of the service price BEFORE owner-chosen discounts.
- Add-ons (teeth, de-shed, nail grind) and matting/handling fees: same 45%.
- Dogs prepped by a bather: 40% to the groomer.
- No-show and late-cancel fees actually collected: 45% to the groomer who lost the slot.
- Retail: 10% of the pre-tax retail price to the staff member on the sale.
- Refund or redo for a quality problem: [owner's rule, cleared with a payroll adviser: commission reversed / not reversed].
- Sales tax: never in the base. Tips: never in the base; 100% of tips go to the staff member.
- Guaranteed floor: $[STATE MINIMUM OR HIGHER] per hour for all hours worked, tested each workweek.
```

Rates above are illustrations, not recommendations. The worked example below assumes redo commission is reversed; some states restrict taking back pay already earned, so get that line cleared before you use it.

## Step 2: export and strip

Export line-item sales for the pay period from your grooming software as CSV, plus the timeclock hours by day. Before uploading:

- Keep: date, staff name or ID, service, add-on, list price, discount, discount reason, refund flag, fee type, retail amount, tax, tip, payment status.
- Remove: client names, phone numbers, addresses, card digits. The AI does not need them. Replace staff names with initials if you prefer.
- Never upload Social Security numbers, bank details or W-4s to a chat tool. Privacy rules are in [risks-and-compliance](../../risks-and-compliance/privacy-and-client-data.md).

## Step 3: run the checker

The full prompt is PAY-01 in [prompts-and-templates.md](prompts-and-templates.md). Its skeleton:

```
Using the analysis tool (do not calculate in prose), apply the COMMISSION PLAN below to the attached sales export and hours file.
For each staff member return: row count used, service base, add-on base, bather-prepped base, fees base, reversals, commission by line, retail commission, total commission, tips, hours by workweek, and effective hourly rate (commission / hours) per workweek.
Flag: any workweek where commission / hours is under $[FLOOR]; any row with a discount and no reason; any refund; any sale with no staff member; any tip over 40% of the ticket.
Then compare with MY FIGURES below and list every difference over $1 with the rows that explain it. Do not guess at a rule that is not in the plan; ask.
```

## Worked example: one groomer, one biweekly period

Assumptions: a 3-groomer salon doing about $35,000 a month; groomer "M" works 78 hours in the period (38 + 40); plan as in Step 1; no bather-prepped dogs this period.

| Line | Amount | In base? | Commission |
|---|---|---|---|
| 62 grooms at list price | $4,960 | Yes (list price) | |
| Add-ons | $410 | Yes | |
| Owner-chosen discounts given | -$120 | Ignored (paid on pre-discount price) | |
| One $85 groom refunded as a redo | -$85 | Reversed | |
| No-show fees collected on M's slots | $150 | Yes | |
| **Service base** | **$5,435** | | **x 45% = $2,445.75** |
| Retail sold by M (pre-tax) | $240 | Separate | x 10% = $24.00 |
| **Total commission** | | | **$2,469.75** |
| Card tips | $655 | Never in base | $655 passed through |
| Sales tax collected | $19.80 | Never | $0 |

Effective rate: $2,469.75 / 78 hours = $31.66 an hour before tips. That is an average over two weeks. The floor is tested one workweek at a time, so check the 38-hour and the 40-hour week separately.

Now the error the checker is there to catch. Suppose the owner has been reading the "total collected" column, which in many reports includes tax and tips and nets out discounts:

- Total collected = $4,960 + $410 - $120 - $85 + $150 + $240 + $19.80 + $655 = $6,229.80
- 45% of that = $2,803.41, an overpayment of $333.66 on commission in this one period for this one groomer, even before the tips themselves are paid over.

Across three groomers and 26 periods that single column mistake is about $333.66 x 3 x 26 = $26,025 a year. That number is illustrative, not typical, and how often it happens is unknown (no data found), but the mistake runs in the other direction too: an owner who pays on the post-discount price when the plan says pre-discount underpays $120 x 45% = $54 per period, which is a wage claim waiting to happen.

## The wage-floor check

Commission employees in the US must still receive at least minimum wage for every hour worked in each workweek, and the federal retail/service overtime exemption has two conditions that tips never help satisfy; both points are summarized with sources in [commission-rates-and-math.md](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md). California piece-rate and rest-break rules are stricter; see the same file.

Example the checker should flag: a new groomer works 40 hours in her second week and produces $900 of service base. $900 x 45% = $405, which is $10.13 an hour. If the applicable minimum is $15.00 (illustrative; look up your state and city), the floor is 40 x $15 = $600 and the top-up owed is $195. Ask the AI to produce the top-up per person per workweek as its own column so it is entered in payroll as a separate line.

What the AI must not decide: whether overtime is owed, whether a tip credit applies, whether you may deduct card fees from tips. It can list the questions for your payroll provider. Tip rules are in [tips-handling.md](../../../02-pet-grooming/staffing-compensation/tips-handling.md).

## Tips reporting in 2026: one new data item

The federal "no tax on tips" deduction (tax years 2025-2028, capped at $25,000 a year) applies only to listed occupations ([IRS](https://www.irs.gov/node/157206)). The final list issued April 2026 includes code 506, "Pet and Show Animal Caretakers", with pet groomer given as an example ([CPA Practice Advisor](https://www.cpapracticeadvisor.com/2026/04/10/irs-issues-final-regs-on-occupations-eligible-for-obbba-tips-deduction/181462/)). From tax year 2026 employers report cash tips in W-2 box 12 with code TP and the occupation code in box 14b ([IRS W-2 instructions](https://www.irs.gov/instructions/iw2w3), read Dec 2026). Expect grooming staff to ask about it in January. Tips that were never reported to you will not be on the W-2. Ask your payroll provider now how the code is set for each employee. Detail in [tax-prep-and-year-end.md](tax-prep-and-year-end.md).

## Modeling a pay-plan change before you announce it

AI is good at "what if" on last quarter's real data. Give it 13 weeks of exports and ask for each groomer's pay under the old and proposed plan, week by week, with the weeks where anyone earns less highlighted. This is the hold-harmless analysis recommended in [pay-plan-design-playbook.md](../../../02-pet-grooming/staffing-compensation/pay-plan-design-playbook.md). Prompt PAY-03 in [prompts-and-templates.md](prompts-and-templates.md). Compensation modeling for hiring offers lives in [ai-hiring-and-staffing](../ai-hiring-and-staffing/_overview.md).

## Contractors and booth renters

If someone is a true booth renter, you do not run their commission at all; they pay you rent. AI cannot settle whether a worker is an employee or a contractor, and a commission groomer on your schedule using your tools looks like an employee under most tests; ask an employment lawyer or your state labor agency. See [employee-vs-contractor-classification.md](../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md). For 1099 thresholds see [tax-prep-and-year-end.md](tax-prep-and-year-end.md).

## Pay-run checklist (15-20 minutes)

1. Export sales lines and hours for the period. Strip client data.
2. Run PAY-01. Read the flags first, totals second.
3. Resolve each flag in the grooming software (wrong staff member, missing discount reason), re-export if anything changed.
4. Confirm AI total = software payroll report total, per person, within $1. If not, find the rows.
5. Enter commission, floor top-ups and tips as separate lines in payroll.
6. Save the export, the AI output and the payroll register in one dated folder. Employment tax records should be kept at least four years ([IRS](https://irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records)).
7. Send each groomer a one-paragraph statement of how their pay was built (prompt PAY-02). Fewer disputes, more trust.

Filing and withholding basics are in [payroll](../../../02-pet-grooming/financial-management-taxes/payroll.md).

## How a groomer makes money with this

1. Write the rules block tonight from your existing plan. If you cannot fill in a line, that line is where your next pay dispute will come from; decide it with the sibling [commission-base table](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md).
2. Re-run the last three pay periods through the checker. A one-time audit of 3 periods x 3 groomers takes about an hour and tells you whether you have a systematic over- or under-payment. If you find one, stop the error going forward and ask your payroll provider before recovering an overpayment: many states limit deductions from pay. Correct underpayments promptly.
3. Add the weekly wage-floor column so a top-up is never missed. Underpaid minimum wage can carry back pay and penalties.
4. Before changing any rate, model the change on 13 weeks of real data and show each groomer their own before-and-after.
5. Send pay statements with the working shown. Pay disputes are a reason good groomers leave, and replacing one costs far more than the 10 minutes a period this takes (see [hiring-training-retention](../../../02-pet-grooming/hiring-training-retention/)).
