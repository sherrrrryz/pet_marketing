---
title: Back-office prompts and templates - payroll checker, monthly close, inventory, documents, tax packet
domain: ai
type: ai-bookkeeping-and-back-office
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, commission-and-payroll-math.md, monthly-close-with-ai.md, inventory-and-retail-reordering.md, document-and-email-automation.md, tax-prep-and-year-end.md, ../../prompt-library/finance-and-pricing-prompts.md, ../../prompt-library/operations-prompts.md, ../../foundations/prompting-basics.md, ../../../02-pet-grooming/staffing-compensation/scripts-and-templates.md, ../../../02-pet-grooming/unit-economics/pnl-worksheet-template.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Back-office prompts and templates

Not tax, payroll or accounting advice. These prompts make an assistant recompute, sort and draft from your own files. They do not make it an accountant.

Thirteen copy-paste prompts for the workflows in this folder. Pricing and P&L analysis prompts (FIN-01 onward) are in the master [prompt-library](../../prompt-library/finance-and-pricing-prompts.md) and are not repeated here.

## Ground rules

1. **Files in, not memory.** Every prompt works on an export you attach. If the assistant starts quoting "typical" numbers, stop it.
2. **Analysis tool on.** Each prompt says "use the analysis tool". In ChatGPT, Claude and Gemini that means the built-in code or data-analysis feature. If it answers without running one, say "you did not run the calculation; run it."
3. **Totals must tie.** Each prompt ends with a control total you can check against your own report in ten seconds.
4. **Strip personal data.** No client names, card numbers, SSNs or bank account numbers, and staff as initials. See [document-and-email-automation.md](document-and-email-automation.md#what-not-to-upload).
5. **It asks, it does not assume.** Each prompt tells it to ask when a rule is missing.

## SETUP-01 Business context note (save once, reuse)

Paste at the start of a project or conversation so you never re-explain.

```
You are helping the owner of a pet grooming business with back-office work. You are a careful bookkeeper's assistant, not an accountant or lawyer: you organize, calculate with the analysis tool, flag, and draft. You never state tax or employment law as fact; you list questions for my accountant or payroll provider instead.

BUSINESS: [NAME], [salon / mobile / home-based], [CITY, STATE]. [N] groomers, [N] bathers, [N] front desk. About $[X] revenue per month.
SYSTEMS: grooming software [NAME]; ledger [NAME]; payroll [NAME]; card processor [NAME].
CHART OF ACCOUNTS: [PASTE LIST]
PAY PLAN: [PASTE THE RULES BLOCK FROM commission-and-payroll-math.md]
MY TARGETS: loaded labor [X]% of revenue; supplies [X]%; card fees [X]%.
HOUSE RULES: show row counts and subtotals; round only at the end; when something does not tie, show me the rows; ask before assuming.
```

## Payroll

### PAY-01 Commission checker

**Attach:** sales line export for the pay period; hours by day; staff as initials, no client names. **Control total:** total commission per person equals your grooming software's payroll report.

```
Use the analysis tool; do not calculate in prose.
Apply the PAY PLAN to the attached sales export ([DATES]) and hours file.
For each staff member give a table: rows used; service base; add-on base; bather-prepped base; fees base; reversals for refunds/redos; commission by line; retail commission; TOTAL COMMISSION; tips (shown separately, never in the base); hours per workweek; commission divided by hours per workweek.
Then list flags: (a) any workweek where commission/hours is below $[FLOOR] and the top-up needed; (b) discounts with no reason code; (c) refunds; (d) sales with no staff member; (e) tips above 40% of the ticket; (f) duplicate appointment IDs.
Then compare with MY FIGURES and list every difference above $1 with the rows that explain it.
If the plan does not cover a row, do not guess; list it under QUESTIONS.

MY FIGURES: [STAFF: COMMISSION, TIPS]
```

### PAY-02 Pay statement for each groomer

```
From the checked results above, write a short pay statement for [INITIALS] for [DATES]: a five-line table (service base, rate, commission, retail commission, tips) plus two plain sentences on anything unusual (a reversal, a floor top-up, a bather-prepped rate). Neutral tone. No opinions about performance.
```

### PAY-03 Model a pay-plan change on real data

**Attach:** 13 weeks of sales lines and hours.

```
Use the analysis tool. Compute each staff member's weekly pay under CURRENT PLAN and PROPOSED PLAN for all 13 weeks.
Return: per person, average weekly pay under each, the difference, the worst week under the proposed plan, and the number of weeks they would earn less. Then the salon view: total wages under each plan, and loaded labor % using a [1.12] employer-cost multiplier and the revenue in the file.
List assumptions you had to make. Do not recommend a plan.

CURRENT PLAN: [...]   PROPOSED PLAN: [...]
```

The 1.12 multiplier and the method come from [pay-plan-design-playbook.md](../../../02-pet-grooming/staffing-compensation/pay-plan-design-playbook.md). Scripts for announcing a change are in [staffing scripts-and-templates](../../../02-pet-grooming/staffing-compensation/scripts-and-templates.md).

## Monthly close

### CLOSE-01 Sales-to-bank tie-out

**Attach:** grooming-software sales summary by category and payment type; processor payout report; bank CSV. **Control total:** unexplained difference under $50.

```
Use the analysis tool. Build a bridge for [MONTH] from sales in the grooming software to processor deposits in the bank:
revenue by category -> plus sales tax -> plus card tips -> less cash/check -> card volume -> less processing fees -> less sales at month-end not yet paid out -> plus prior-month sales paid out this month -> expected deposits. Compare with actual processor deposits in the bank file.
Show the bridge as a table. Then list unexplained differences by payout date, largest first, with the transactions on those dates. Calculate the effective processing fee % (fees / card volume). Do not force the bridge to tie; show the gap.
```

### CLOSE-02 Categorization review

**Attach:** the month's transaction list with categories.

```
Use the analysis tool. Review this transaction list against my CHART OF ACCOUNTS.
List: (1) transactions that look miscategorized, with the category you suggest and why; (2) single purchases over $500 sitting in supplies or repairs that my accountant may want treated as equipment; (3) likely personal items; (4) possible duplicates (same payee and amount within 5 days); (5) recurring subscriptions with monthly cost; (6) payees appearing for the first time.
Suggest up to 10 bank rules that would auto-categorize repeat payees. Change nothing; this is a review list.
```

### CLOSE-03 One-page month summary

**Attach:** P&L for the month and the prior three.

```
Use the analysis tool. Produce a one-page summary of [MONTH]:
- Revenue by line, and each cost line in dollars and as % of revenue, beside my own 3-month average.
- Loaded labor % = (all wages + employer taxes and benefits) / revenue.
- The five largest dollar variances from the 3-month average. For each: the most likely ordinary explanation (for example three pay runs, an annual premium) and one question for me.
- Compare ONLY with the benchmark ranges I paste below; do not supply your own.
- Three suggested actions, each with an estimated annual dollar effect and the arithmetic.
Keep it under 350 words plus the table.

BENCHMARK RANGES: [PASTE FROM cost-structure-benchmarks.md]
```

## Inventory

### INV-01 Back-bar usage and reorder list

**Attach or paste:** usage table (item, pack size, cost, measured use per dog), on-hand counts, next month's appointment count by size, supplier lead times and free-shipping thresholds.

```
Use the analysis tool. For each supply item calculate: projected use next month from the appointment count; days of cover from stock on hand; reorder point = daily use x (lead time + [5] safety days); and whether to order now.
Group the suggested order by supplier. For each supplier show the order value against its free-shipping threshold and, if short, which items I will use within 60 days that would reach it. Use only the prices and pack sizes I gave you.
```

### INV-02 Retail shelf review

**Attach:** 90 days of retail sales by item, on-hand count, unit cost, retail price.

```
Use the analysis tool. For each item: units sold, revenue, gross profit dollars, margin %, weeks of cover (on hand / average weekly units).
Then three lists: TOP (top half by gross profit dollars, under 3 weeks of cover: reorder quantity for 6 weeks); DEAD (0-2 units in 90 days: cash tied up at cost); WATCH (everything else). Total the cash in DEAD. With unit counts this small, do not produce a statistical forecast.
```

## Documents and email

### DOC-01 Supplier invoice to table

```
Read the attached invoice. Return a table: item, pack size, quantity, unit price, line total. Then subtotal, shipping, tax, total. Confirm your line totals add up to the invoice total; if they do not, say which lines you are unsure of. Do not fill gaps from memory.
```

### DOC-02 Insurance renewal side-by-side

```
Attached: last year's and this year's declarations pages for [POLICY TYPE]. Build a side-by-side table: each coverage, limit, deductible, premium; rating basis (payroll or revenue estimate); endorsements and exclusions listed on each. Mark every change. Then list questions for my agent, including whether your list of changes is complete. Do not tell me whether the coverage is adequate.
```

### DOC-03 Vendor reply

```
Draft a reply to the email below from [SUPPLIER]. Goal: [ask for the old price to be honored on the open order / ask when the backorder ships and for a substitute / dispute a duplicate charge of $X on DATE]. Under 110 words, polite, specific, one clear ask, includes my account number [X]. I will send it myself.
```

## Year-end

### TAX-01 Year-end ledger sweep

**Attach:** full-year transaction list with categories.

```
Use the analysis tool. Prepare a review list for my accountant; decide nothing.
(1) Purchases over $[500] by date, payee, amount, current category. (2) Payees paid over $[THRESHOLD] in total who look like contractors (individuals, sharpeners, cleaners, relief groomers). (3) Likely personal transactions. (4) Months where a normally recurring expense is missing (possible unrecorded bill). (5) Category totals by month, with any month more than 40% away from that category's median flagged.
```

### TAX-02 Questions for my accountant

```
From the sweep above and the facts below, draft a one-page list of questions for my accountant, most valuable first. Phrase each as a question, give the dollar amount involved, and note what document I should bring. Do not answer the questions.

FACTS: [ENTITY TYPE; STATE; EMPLOYEES AND TIPS PAID; VEHICLE AND MILES; HOME WORKSPACE Y/N; EQUIPMENT BOUGHT; PLANS FOR NEXT YEAR]
```

## Templates

**Commission-base definition (one page, signed).** Use the table in [commission-rates-and-math.md](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md) as the content; the rules block in [commission-and-payroll-math.md](commission-and-payroll-math.md) is the machine-readable version of the same thing. Keep them identical.

**Close log (one row a month).**

| Month | Closed on | Tie-out gap | Loaded labor % | Supplies % | Card fee % | Three actions | Locked? |
|---|---|---|---|---|---|---|---|
| 2027-01 | Feb 8 | $12 | 51.2% | 3.9% | 2.7% | ... | Yes |

**Count sheet header.** Item | Shelf location | Pack size | Reorder point | Count | Counted by | Date.

## When a prompt goes wrong

| Symptom | Fix |
|---|---|
| Totals do not match yours | Ask for row counts first. A dropped header row or a filtered export is the usual cause |
| It "explains" a difference with a plausible story | Ask for the specific rows. No rows, no explanation |
| Different answer on a second run | It calculated in prose. Insist on the analysis tool, or move the math to a spreadsheet formula |
| It states a tax or wage rule | Treat as a question for your accountant; evidence on chatbot tax accuracy is in [tax-prep-and-year-end.md](tax-prep-and-year-end.md) |

## How a groomer makes money with this

1. Save SETUP-01 with your real details today; every later prompt gets shorter and more accurate.
2. Run PAY-01 on your last pay period. It takes 15 minutes and tests the single largest cost line in the business.
3. Run CLOSE-01 and CLOSE-02 on last month. Look for duplicates, forgotten subscriptions and misfiled purchases.
4. Run INV-02 on the retail shelf and convert dead stock to cash.
5. Keep the close log. Twelve rows of it is the cheapest management report a grooming business can own.
