---
title: AI as your financial analyst - what it does well, what it gets wrong, and the working method
domain: ai
type: ai-business-planning-and-finance
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, pnl-analysis-prompts.md, mistakes-and-failure-modes.md, kpi-dashboard-in-a-spreadsheet.md, ../../foundations/limits-and-hallucination.md, ../../foundations/privacy-basics.md, ../../tools-landscape/general-assistants.md, ../../risks-and-compliance/privacy-and-client-data.md, ../ai-bookkeeping-and-back-office/_overview.md, ../../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md, ../../../02-pet-grooming/unit-economics/pnl-worksheet-template.md, ../../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI as your financial analyst: fundamentals

Most grooming owners have never had an analyst. The bookkeeper records what happened; nobody asks "why did profit fall in March?" or "does a second van pay?". A general AI assistant (ChatGPT, Claude, Gemini, Copilot) can do that job for about $20 a month, provided you use it the right way. This file is the method. The other files in this folder apply it to specific decisions.

## What the job is, and is not

| AI as analyst does this well | It does this badly or not at all |
|---|---|
| Turns a messy P&L export into percentages of revenue and flags lines out of range | Knows your local rent market, your landlord, or what groomers earn in your town |
| Builds a break-even or payback model from inputs you give it, with formulas | Supplies the inputs. If you guess "7 dogs a day in month 2", the model will happily agree |
| Writes spreadsheet formulas and explains them | Notices that your export double-counted deposits unless you ask it to check |
| Reads a 40-page lease and lists every dollar obligation and deadline | Replaces a lawyer or CPA. It can miss a clause and cannot be held responsible |
| Runs the same decision under three scenarios in two minutes | Tells you what will happen. It models; it does not forecast demand in your zip code |
| Explains a term (DSCR, NNN, contribution margin) in plain words | Settles tax and legal questions for your state. Take those to a professional |

Bookkeeping itself (categorizing transactions, receipts, payroll prep) is a different job: see [ai-bookkeeping-and-back-office](../ai-bookkeeping-and-back-office/_overview.md). This folder starts where clean books end.

## The one rule that prevents most errors

**The AI sets up the math; a calculator does the math.** A language model predicts text. When it "multiplies in its head" it can produce a number that looks right and is wrong, especially with long columns, percentages of percentages, or loan formulas. There are three safe ways to work:

1. **Code execution.** Upload a file to an assistant that runs code on it (ChatGPT's data analysis, Claude's analysis tool, Gemini's equivalent). The model writes a small program, the program does the arithmetic. Say: "Use code to calculate. Do not estimate."
2. **Formulas in your spreadsheet.** Ask for the formula, paste it into Google Sheets or Excel, and let the sheet calculate. This is the best option for anything you will reuse.
3. **Show the working.** For a quick question in chat, require every step written out so you can check two or three lines with a phone calculator.

Spreadsheets are not automatically safe either. Ray Panko's review of audit studies found errors in 94% of the 88 operational spreadsheets examined across seven studies, with roughly 5% of formula cells wrong ([Panko, "Spreadsheet Errors: What We Know"](https://arxiv.org/pdf/0802.3457)). An AI-written formula deserves the same suspicion as a human one. The test in step 5 below catches most of it.

## The six-step working method

Use this for every analysis in this folder.

**1. Decide the question first.** "Look at my numbers" gets a book report. "Should I add a fourth table if it needs a half-time bather?" gets a decision. Write the decision, the options and the deadline in one sentence.

**2. Get the data out.** From your booking software: an appointment export (date, groomer, service, status, amount) and a sales summary. From QuickBooks, Xero or Wave: a Profit and Loss by month for 12 months, exported to Excel or CSV. A PDF works but CSV is more reliable. Where the exports live in each grooming platform is covered in [grooming-software-ai-features](../grooming-software-ai-features/_overview.md).

**3. Strip what the AI does not need.** Delete client names, phone numbers, addresses, employee surnames, bank account numbers and anything with a Social Security or tax ID number. An analysis of labour cost needs "Groomer A, B, C", not names. Check that your plan does not train on your data, or switch that setting off; details in [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).

**4. Give context in a standing block.** Paste this at the top of every finance chat, or save it as a project instruction:

```
BUSINESS CONTEXT
Type: [3-table storefront salon / one mobile van / home-based solo / N locations]
Location: [city, state]
Staff: [e.g. owner grooms + 2 groomers on 45% commission + 1 bather at $17/h + part-time desk]
Typical numbers: [dogs per groomer per day, average ticket, working days per year]
Owner pay: [how I pay myself, and whether it is in the P&L]
Rules for you:
- Use code or spreadsheet formulas for all arithmetic. Never estimate a calculation.
- Show every assumption in a table before any result. Mark each as GIVEN (from me) or ASSUMED (from you).
- If a number I gave looks inconsistent with another, stop and ask.
- Say "I don't know" when you lack a fact about my market. Do not fill gaps with industry averages unless you label them.
- This is analysis, not tax or legal advice. Flag anything I should take to a CPA or attorney.
```

**5. Test before you trust.** Three checks, five minutes:

| Check | How |
|---|---|
| Reconcile to a known total | Does the AI's total revenue match the bottom of your P&L to the dollar? If not, stop |
| Hand-check one row | Pick one line (a week, a groomer, a loan payment) and redo it on a calculator |
| Break it on purpose | Change one input to an extreme (0 dogs, double rent). Does the output move the right way? |

**6. Ask for the decision rule, not just the number.** End with: "State the single number that would change this decision, and its threshold." A model that says "the van pays if it averages 3.0 dogs a day by month 6" is something you can manage to. A model that says "NPV is $41,200" is not.

## Which tool for which job (as of Dec 2026)

Prices were checked in December 2026; the full list is in [tools-landscape/general-assistants](../../tools-landscape/general-assistants.md).

| Tool | Reported price | Use it for | Limits |
|---|---|---|---|
| ChatGPT Plus | $20 a month | Upload a P&L or appointment CSV, get tables and charts by code execution; long contract read-through | Chat-based; rebuilds work each time unless you ask for a downloadable spreadsheet |
| Claude Pro | $20 a month, or $200 a year, with an Excel add-in reported as included in paid plans ([Fello AI on Claude for Excel](https://felloai.com/claude-for-excel/)) | Long documents (leases, loan packages), building a multi-tab workbook, careful written reasoning | Heavy spreadsheet work is reported to hit usage limits on the base plan |
| Gemini in Google Sheets | Bundled in Google Workspace business plans; Business Standard $14 per user a month on an annual plan, $16.80 monthly ([Google](https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions)) | Formula help inside a sheet you already keep | Only useful if your sheet lives in Workspace |
| Microsoft 365 Copilot in Excel | Copilot Business add-on $18 per user a month paid yearly through Dec 31, 2026, then $21 list ($25.20 on monthly billing), on top of a business plan ([Microsoft](https://www.microsoft.com/en-us/copilot/pricing/business)) | Owners already running the business in Excel | Most expensive route for one user |
| Free tiers of any of the above | $0 | Explaining a term, writing one formula, a quick break-even with working shown | Tighter file and usage limits; check the data-training setting |

For a solo groomer, one $20 subscription covers everything in this folder. Do not buy a "financial planning" SaaS product for a business with one P&L and one bank account (my judgement).

## How much time this takes

| Task | First time | Each repeat |
|---|---|---|
| Monthly P&L review ([prompts](pnl-analysis-prompts.md)) | 60 to 90 min | 20 min |
| Break-even model ([file](break-even-and-capacity-models.md)) | 45 min | 5 min to update |
| Weekly KPI sheet ([file](kpi-dashboard-in-a-spreadsheet.md)) | 2 to 3 hours to build | 10 min a week |
| Lease read-through ([file](lease-and-contract-review.md)) | 60 min | n/a |
| Expansion model ([file](expansion-and-second-van-decision.md)) | 2 hours | 15 min per scenario |

Time figures are unsourced estimates for an owner comfortable with a spreadsheet. Double them if you are not.

## Where it is not worth it

- **You have no books.** If revenue and costs are not recorded monthly, fix that first. An AI cannot analyze a shoebox.
- **The decision is tiny.** A $400 dryer does not need a model.
- **You want it to decide.** It will produce a confident recommendation from whatever you feed it. The owner who typed optimistic inputs gets an optimistic answer.
- **Tax filings and entity choices.** S-corp election, depreciation method, sales tax on grooming in your state: take the AI's list of questions to a CPA.

## How a groomer makes money with this

1. Tonight: export 12 months of P&L by month and three months of appointments. Strip names. That file is the raw material for every other page in this folder.
2. Save the business-context block above as a project or custom instruction so every finance question starts with it.
3. Run the [five-part P&L review](pnl-analysis-prompts.md) once. In the worked example there, it locates $2,049 of lost monthly profit in four lines.
4. Adopt the reconcile, hand-check, break-it test as a habit. One wrong formula in an expansion model can cost thousands.
5. Keep a one-page "decisions log": date, question, the threshold number the model gave, what you did. Review it quarterly against what happened. This is how your inputs get better.
