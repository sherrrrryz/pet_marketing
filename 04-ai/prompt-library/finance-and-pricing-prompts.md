---
title: Finance and pricing prompts - price per hour, increases, margins, break-even and cash
domain: ai
type: prompt-library
angle: finance-and-pricing-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, setup-prompts.md, operations-prompts.md, ../ai-x-pet-grooming/ai-business-planning-and-finance/_overview.md, ../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/_overview.md, ../ai-x-pet-grooming/ai-bookkeeping-and-back-office/_overview.md, ../cost-and-roi/_overview.md, ../../02-pet-grooming/pricing/price-per-hour-method.md, ../../02-pet-grooming/pricing/price-increase-playbook.md, ../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../02-pet-grooming/staffing-compensation/pay-model-comparison.md, ../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md, ../../01-marketing/customer-lifetime-value-unit-economics/, ../../02-pet-grooming/financial-management-taxes/budgeting-and-forecasting.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Finance and pricing prompts

Sixteen prompts that turn a chat tool into a patient analyst. Pricing is usually the largest profit lever a groomer has (see [levers-ranked-by-profit-impact.md](../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md)), and most owners avoid the math. These prompts do the math with you and show the working.

Ground rules for money prompts:

1. **Make it show its working.** Language models can make arithmetic slips on long calculations. Every prompt below asks for the steps. Where your tool has a data-analysis or code feature, add "use the analysis tool for the calculations". Spot-check one line with a calculator.
2. **Your numbers only.** Tell it to ask rather than assume. A model's idea of "typical grooming costs" is an average of the internet, not your shop. Benchmarks belong in [us-canada-price-benchmarks.md](../../02-pet-grooming/pricing/us-canada-price-benchmarks.md) and [cost-structure-benchmarks.md](../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md).
3. **Not tax, legal or lending advice.** Use FIN-15 to prepare for your accountant, not to replace one. Pay rules (overtime, commission, tips, contractor status) differ by state and province; see [employee-vs-contractor-classification.md](../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md).
4. **Keep bank and card details out.** Paste totals and categories, never account numbers or statements with them visible.
5. **Give notice before you act.** A new price or fee needs 30 to 60 days' notice, and the visit date decides the price. A new kind of fee, such as a deposit, also needs the client's written agreement.

## Pricing

### FIN-01 Price-per-hour check on the whole menu

**Feed in:** each service with price and real minutes (time a few). **Good output:** a table sorted by revenue per hour, with the under-earners flagged and a price that would fix each. Method in [price-per-hour-method.md](../../02-pet-grooming/pricing/price-per-hour-method.md).

```
I want to know what each service really earns per hour. For each line below, calculate revenue per hour of groomer time (price divided by minutes, times 60), show the working, and sort from lowest to highest. My target is $[X] per groomer hour. For every service below target, show the price that would reach it and the percentage increase that implies. Then tell me which three services most deserve a price change, considering how often I do each.

SERVICES: [SERVICE, SIZE/COAT TIER, PRICE, ACTUAL MINUTES, HOW MANY PER MONTH]
```

### FIN-02 Target hourly rate from my costs

**Feed in:** monthly costs, the pay you want, realistic billable hours. **Good output:** one required rate per groomer hour, with the working, and what changes it most.

```
Work out the revenue per groomer hour I need. Monthly costs: rent $[X], utilities $[X], supplies $[X], software and card fees $[X], insurance $[X], marketing $[X], vehicle and fuel $[X], other $[X]. Staff pay: [DETAILS]. I want to pay myself $[X] a month and keep [X]% profit after that. Realistic billable grooming hours per month across the team: [X]. Show each step. Then show how the required rate changes if billable hours fall 10% and if I add one more dog per groomer per day.
```

### FIN-03 Build or rebuild the price matrix

**Feed in:** your target hourly rate, timed services by size and coat. **Good output:** a matrix with "from" prices and written rules for what adds cost. Structure in [breed-size-coat-price-matrix.md](../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md).

```
Build a price matrix from my target of $[X] per groomer hour. Rows: size bands [XS under 15 lb, S, M, L, XL - EDIT]. Columns: bath and tidy, full groom short coat, full groom long or curly coat, de-shed. My typical minutes for each cell: [PASTE]. Round prices to the nearest $5. Beneath the matrix, write plain rules for extras: matting per 15 minutes, behaviour or two-person handling, overdue coats past [X] weeks, giant breeds. Compare each cell with my current price and show the difference.

CURRENT PRICES: [PASTE]
```

### FIN-04 Model a price increase

**Feed in:** monthly grooms, average ticket, the increase you are considering. **Good output:** scenarios at several loss rates and the break-even churn. Communication side in [how-much-and-when.md](../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md).

```
I do [X] grooms a month at an average $[X]. I am considering raising prices by [X]% (or $[X]). Costs per groom: supplies $[X], card fee [X]%, commission [X]% (0 if none). Recalculate the card fee and commission on the new price. Show monthly revenue and contribution margin now, and after the increase if I lose 0%, 5%, 10% and 15% of appointments. Calculate the percentage of appointments I could lose before I am worse off. Show the working in a table, then say in two sentences what the numbers suggest.
```

### FIN-05 Tiered increase by client group

**Feed in:** counts of clients by group. **Good output:** a plan with different increases for regulars, infrequent clients and new clients, and total yearly effect.

```
Instead of one across-the-board increase, design a tiered one. My clients: [X] on a 4-6 week schedule, [X] on 8+ weeks, [X] occasional; new clients per month [X]. Current average ticket $[X]. Propose increases per group (for example a smaller rise for frequent regulars, a larger rise for occasional and new clients, a new overdue-coat rule), and calculate what I keep per year (after commission of [X]% and card fee of [X]%) under your proposal versus a flat [X]% for everyone, if 0%, 5% and 10% of visits are lost. Show the working and name the risks.
```

### FIN-06 Quote an unusual job

**Feed in:** the dog and the job, your hourly target, likely time range. **Good output:** a quoted range, the conditions, and what to say. For automated quoting see [ai-dynamic-pricing-and-quoting](../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/_overview.md).

```
Help me quote this job: [DOG, COAT CONDITION, BEHAVIOUR, WHAT THE OWNER WANTS]. I expect it to take between [X] and [Y] minutes and may need a second person for [Z] minutes. My target is $[X] per groomer hour and $[X] per assistant hour. Give a quote range with the working, the conditions under which it rises, and a two-sentence way to tell the owner. If I describe a hurt or ill pet, a bite that broke skin, sores, swelling, a bad smell, maggots, or a mat round a leg, tail, ear or neck, give no quote: tell me the pet needs a vet, or a vet clinic that grooms, first.
```

### FIN-07 Add-on margins

**Feed in:** each add-on with price, product cost and minutes. **Good output:** profit per minute per add-on and which to push or reprice. Catalog in [add-on-catalog-with-margins.md](../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md).

```
For each add-on below calculate profit per sale (price minus product cost minus labour at $[X] an hour for the minutes it takes) and profit per minute, and rank them. Tell me which two to recommend most often, which to reprice, and which to drop or bundle. Then estimate extra monthly profit if the attach rate of the top two rises from [X]% to [Y]% on [X] grooms a month.

ADD-ONS: [NAME, PRICE, PRODUCT COST, MINUTES, CURRENT ATTACH RATE]
```

### FIN-08 Membership or prepaid package design

**Feed in:** your best regulars' pattern, what you could bundle. **Good output:** two options with the per-visit economics and the break-even visits. Background in [recurring-revenue-programs](../../02-pet-grooming/recurring-revenue-programs/).

```
Design two recurring options for my regulars: a monthly membership and a prepaid package. A typical regular has a [BREED TYPE], visits every [X] weeks and spends $[X] per visit. For each option give what is included, the price, the effective price per visit against today's, what I gain (cash up front, fixed schedule, fewer no-shows) and what I give up, and the number of members at which it adds $[X] a month after costs. Count as gain only visits these clients would not have made anyway, and subtract the discount given to regulars who already come on schedule and the cost of each extra or included groom (supplies $[X], card fee [X]%, commission [X]%). Show the working. Keep all discounts added together at or below [5% IF I PAY COMMISSION / 10% ONLY IF I GROOM AND HAVE EMPTY SLOTS]. Prepaid value never expires; only a discount may end. Point out any term that could create a refund or unused-credit problem, which I will check against my state's rules.
```

### FIN-09 Discount sanity check

**Feed in:** the discount, your ticket, supplies, card fee and commission rule. **Good output:** how many extra bookings the discount must generate to break even; often a surprising number.

```
I am thinking of offering [DISCOUNT] on [SERVICE] for [PERIOD]. Normal price $[X]. Costs per groom: supplies $[X], card fee [X]%, commission [X]% paid on the [FULL / DISCOUNTED] price. Recalculate them at the discounted price. Calculate the contribution per groom before and after, and how many additional grooms I need to make the same total contribution as without the offer. If it mostly goes to people who would have booked anyway, estimate what that costs me, assuming [X]% of redemptions are existing clients. Suggest a version that costs less.
```

## Profit, costs and cash

### FIN-10 Explain my P&L

**Feed in:** your profit and loss by category for 3-12 months. **Good output:** each cost as a percent of revenue, what moved, three questions to investigate.

```
Here is my profit and loss by category for [PERIOD]. Express each cost line as a percentage of revenue, show month-to-month changes over 10%, and explain in plain words what the statement says about my business. List the three lines I should look into first and what to check for each. Do not compare me with industry averages from memory; I will supply benchmarks if I want that comparison.

P&L: [PASTE]
```

### FIN-11 Break-even

**Feed in:** fixed costs, variable cost per groom (supplies, card fee and any commission), average ticket. **Good output:** grooms per month and per working day to break even and to hit your pay target. Concepts in [break-even-and-contribution-margin.md](../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md).

```
Fixed costs per month: $[X] (list: [ITEMS]). Variable cost per groom, including supplies, card fee and commission: $[X]. Average ticket: $[X]. I work [X] days a month. Calculate grooms per month and per day to break even, and to pay myself $[X] a month. Show the working, then show how the answer changes with a $5 higher ticket and with one more dog a day.
```

### FIN-12 Thirteen-week cash forecast

**Feed in:** starting cash, expected weekly revenue, dated bills. **Good output:** a week-by-week table with the lowest cash week highlighted.

```
Build a 13-week cash forecast. Starting cash: $[X]. Expected weekly revenue: [NUMBERS OR PATTERN, INCLUDING SLOW WEEKS]. Payroll: $[X] every [FREQUENCY]. Dated payments: [RENT, LOAN, INSURANCE, TAX ESTIMATE, EQUIPMENT]. Show a table of week, cash in, cash out, closing balance. Count deposits and prepaid packages for visits not yet done ($[X]) as money owed, not as cash I can spend. Mark the lowest week and tell me what I could move or do if it falls below $[X].
```

### FIN-13 No-show cost and deposit payback

**Feed in:** no-shows and late cancels per month, how often you refill the slot. **Good output:** yearly cost, and what a deposit would recover under cautious assumptions. Math in [cost-of-no-shows-math.md](../../02-pet-grooming/no-shows-deposits/cost-of-no-shows-math.md).

```
Last month I had [X] no-shows and [X] late cancellations, and refilled about [X]% of those slots. Average ticket $[X]. Supplies, card fee and commission not spent on a missed groom: $[X]. Calculate the monthly and yearly revenue lost and what I would have kept of it. Then model a $[X] deposit: if no-shows fall by 30%, 50% and 70%, and I keep the deposit on the rest except each client's first miss, which I waive, what do I keep per year? Include the downside if [X]% of new inquiries refuse to book with a deposit.
```

### FIN-14 Should I hire a bather?

**Feed in:** current dogs per day, wage, how many more dogs a bather would free up. **Good output:** monthly cost fully loaded, extra grooms needed to pay for it, a yes/no with conditions. See [assistant-bather-leverage.md](../../02-pet-grooming/capacity-scheduling/assistant-bather-leverage.md).

```
I groom [X] dogs a day alone at an average $[X]. A bather at $[X] an hour for [X] hours a week would let me do about [X] more dogs a day. Add [X]% to the wage for payroll taxes and insurance. Calculate monthly cost, extra revenue and extra profit, the break-even number of extra dogs per day, and how long my waitlist or demand must be to support it. Show the working and list what could make the answer wrong.
```

### FIN-15 Prepare for my accountant

**Feed in:** your situation and questions. **Good output:** an organised question list and a document checklist. It should not answer the tax questions.

```
I am meeting my accountant about [YEAR-END / BUYING A VAN / HIRING MY FIRST EMPLOYEE / CHANGING BUSINESS STRUCTURE]. My situation: [STATE OR PROVINCE, BUSINESS STRUCTURE, REVENUE RANGE, STAFF]. Write the questions I should ask, ordered by how much money is at stake, and a checklist of documents to bring. Do not answer the tax questions yourself; just make sure I ask the right ones.
```

### FIN-16 Big purchase or loan decision

**Feed in:** the purchase, price, financing terms, what it changes. **Good output:** monthly payment, payback period, and the revenue it must generate. Mobile specifics in [mobile-van-pnl-model.md](../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md).

```
I am considering [PURCHASE, e.g. a second van, a new dryer system, a larger unit] for $[X], financed at [X]% over [X] months with $[X] down. I expect it to add [X DOGS A DAY / SAVE X MINUTES PER DOG / CUT $X COST]. Calculate the monthly payment (show the formula), added monthly profit under cautious, expected and optimistic cases, payback period, and the minimum result that makes it worth doing. Base the verdict on the cautious case and give me a stop point. List the costs people forget (insurance, maintenance, downtime, training).
```

For the budget structure behind the numbers you paste in, see [budgeting and forecasting](../../02-pet-grooming/financial-management-taxes/budgeting-and-forecasting.md).

## How a groomer makes money with this

Worked example, home-based solo groomer: 5 dogs a day, 5 days a week, average $72, about 108 grooms a month, $7,776 revenue (assumptions; unsourced estimates throughout).

| Prompt | Finding | Yearly effect (sales; a solo groomer keeps about 94%). FIN-01 and FIN-04 overlap: do not add them on the same dogs |
|---|---|---|
| FIN-01 | Large doodles earn $38 an hour against $55 on small dogs; reprice 20 doodle grooms a month by +$20 | +$4,800 |
| FIN-04 | An 8% rise ($72 to $78) with 5% of appointments lost: 103 x $78 = $8,034 a month | +$3,100, with 5 fewer dogs a month to groom |
| FIN-07 | Teeth brushing and paw balm at 70%+ margin; attach rate from 10% to 25% at $12 | +$2,300 in sales, about $1,600 after product |
| FIN-13 | 4 no-shows a month; $25 deposit halves them | +$1,600 kept, plus up to $600 in retained deposits (less when you waive first misses) |

- Run FIN-01 first. It takes 30 minutes of timing dogs and one prompt, and it almost always shows two or three services priced below your own target.
- Run FIN-04 before any increase so you know your break-even loss rate. In the example, an 8% rise breaks even at losing about 8% of appointments (more if you have variable costs you no longer pay). Seeing that number raises prices with less fear.
- Use FIN-09 every time you are tempted to discount.
- Take the outputs to your accountant for anything involving tax, payroll or debt.
