---
title: AI back office by business type - home-based, mobile, salon, multi-location
domain: ai
type: ai-bookkeeping-and-back-office
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, bookkeeping-tools.md, monthly-close-with-ai.md, commission-and-payroll-math.md, revenue-impact.md, ../ai-multi-location-and-franchise-ops/_overview.md, ../mobile-route-optimization/_overview.md, ../../adoption-roadmap/roadmap-by-business-type.md, ../../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../../02-pet-grooming/staffing-compensation/pay-by-business-type.md, ../../../02-pet-grooming/home-based-grooming/tax-treatment-home-office.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI back office by business type

Not tax or accounting advice. Tool prices are as of December 2026 with sources in [bookkeeping-tools.md](bookkeeping-tools.md).

The back office scales with two things: number of transactions and number of people paid. A solo groomer has few of the first and none of the second, so she gains little from AI bookkeeping features. A salon with commission staff gains more.

## At a glance

| | Home-based solo | Solo mobile | 3-groomer salon | Multi-location |
|---|---|---|---|---|
| Reference revenue | $7,500/mo (5 dogs x $75 x 20 days) | $13,200/mo (6 dogs x $110 x 20 days) | $35,000/mo | $35,000+/mo per site |
| Bank + card lines a month (unsourced estimate) | 30-60 | 60-120 | 150-250 | 150-250 per site plus shared |
| People on payroll | 0 | 0 | 4-6 | 15+ |
| Biggest back-office risk | Personal and business money mixed; nothing set aside for tax | Vehicle records; fuel and repair receipts; no mileage or expense log | Commission errors; labor % drift; sales tax on retail | Inconsistent categories between sites; cash handling; nobody owns the close |
| Best AI use | Receipt capture + quarterly sweep | Receipt capture + vehicle cost per stop | Commission checker + monthly close review | Standard close + cross-site variance report |
| Stack cost on top of grooming software | about $39/mo | about $58/mo | about $184/mo | $300+/mo plus a human bookkeeper |
| Owner time target | 30 min/month | 40 min/month | 80-90 min/month + 20 min/pay run | Review only: 60 min/month |
| Human help | Tax preparer once a year | Tax preparer; maybe quarterly check-in | Accountant quarterly; payroll provider | Bookkeeper monthly; accountant; payroll provider |

## Home-based solo

**Situation.** One person, one table, clients paying by card or cash at pickup. No payroll. Unit economics are in [home-based-solo-pnl-model.md](../../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md).

**Do**

1. Open a separate business checking account and card. This is worth more than any software.
2. Wave Pro (about $19) or QuickBooks Simple Start ($38) with the bank feed on. Receipt photo at the moment of purchase.
3. One chat assistant ($20), used three ways: a quarterly categorization review (CLOSE-02), the year-end sweep (TAX-01), and reading supplier invoices.
4. A home-workspace fact sheet and a mileage log for supply runs, for the preparer ([tax-prep-and-year-end.md](tax-prep-and-year-end.md)).
5. A tax set-aside: each Friday move a fixed percentage of the week's deposits to a savings account. Ask your preparer for the percentage; do not ask a chatbot.

**Skip.** Payroll software, inventory software, document-capture add-ons, AI "agents" with write access to the books, a monthly bookkeeper. At 30-60 transactions a month the AI categorization feature saves you perhaps 20 minutes (unsourced estimate).

**Where the money is.** Not in time saved. It is in (a) expenses that get captured instead of lost and (b) knowing your real hourly profit so you raise prices. A $5 price rise on 1,200 grooms a year is $6,000 before card fees, less any clients who leave; an owner who has never seen her own P&L rarely makes it. Pricing method: [02-pet-grooming/pricing](../../../02-pet-grooming/pricing/).

## Solo mobile

**Situation.** Higher ticket, heavy vehicle costs: the sibling model puts fuel and maintenance at 7-12% of revenue and the vehicle payment at 8-14% ([cost-structure-benchmarks.md](../../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md)). Receipts are generated in a van, away from a desk.

**Do**

1. QuickBooks Simple Start ($38) or equivalent, with the phone app as the only way receipts enter. Fuel on one dedicated card so the bank feed is the fuel log.
2. Vehicle sub-categories: fuel, maintenance and repair, generator, insurance, payment or lease, water and dump. Thirteen-week trend on each.
3. Monthly, ask the assistant for **vehicle cost per stop**: (fuel + maintenance + generator) / number of grooms. Example: $1,150 / 120 grooms = $9.58 a stop. If that rises to $12 after a route change, the route is costing $290 a month. Routing itself: [mobile-route-optimization](../mobile-route-optimization/_overview.md).
4. A repair reserve. Ask the assistant to total two years of repair bills and suggest a monthly set-aside equal to the average; a $4,000 generator or transmission bill is the classic mobile cash crisis (unsourced estimate).
5. Route history exported monthly as the mileage and business-use record. Whether you deduct mileage or actual expenses is the accountant's call.

**Skip.** Inventory software (use the van par list in [inventory-and-retail-reordering.md](inventory-and-retail-reordering.md)); payroll until you hire.

**If you add a second van with an employee groomer,** you become a small salon for payroll purposes overnight: commission checker, wage-floor check, workers' comp, and the classification question in [employee-vs-contractor-classification.md](../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md). Decide the pay plan before the hire; see [pay-by-business-type.md](../../../02-pet-grooming/staffing-compensation/pay-by-business-type.md).

## Independent salon (2-6 groomers)

**Situation.** Labor is roughly half of revenue (49.1% in the sibling [salon model](../../../02-pet-grooming/unit-economics/salon-pnl-model.md)). Commission is computed from messy checkout data. There is a retail shelf, a lease, workers' comp and a front desk handling cash.

**Do, in this order**

1. **Commission checker every pay run** ([commission-and-payroll-math.md](commission-and-payroll-math.md)). Highest dollar value in this folder.
2. **Payroll software** (Gusto Simple about $79 for 5 people, or Square Payroll about $65). Do not run payroll by hand or through a chatbot.
3. **Monthly close with the sales tie-out** ([monthly-close-with-ai.md](monthly-close-with-ai.md)). QuickBooks Essentials ($85) so a manager or bookkeeper has a login.
4. **Cash control.** Daily cash count sheet photographed to the owner; the tie-out compares cash sales in the software with cash deposited. AI adds little here beyond the monthly comparison; the control is the routine.
5. **Retail review monthly, supplies reorder points** ([inventory-and-retail-reordering.md](inventory-and-retail-reordering.md)).
6. **Insurance and lease dates** extracted once ([document-and-email-automation.md](document-and-email-automation.md)).

**Who does it.** The owner should own the commission check and the close review. Data entry and categorization can go to a front-desk lead with a restricted ledger login for 2-3 paid hours a month. Do not give the person who handles cash the ability to edit closed periods.

**When to hire a human bookkeeper anyway.** If the owner grooms full time and the close has slipped three months running, pay the $300-$600 a month (2026 guide ranges in [bookkeeping-tools.md](bookkeeping-tools.md)). An owner producing $450 a day on the table should not be the bottleneck for a task that costs about one grooming day a month to hand off. Keep the AI checks as your review layer over their work.

## Multi-location and franchise

**Situation.** The problem shifts from doing the books to making them comparable. Chain-level benchmarking and central operations are in [ai-multi-location-and-franchise-ops](../ai-multi-location-and-franchise-ops/_overview.md).

**Do**

1. One chart of accounts, one set of bank rules, one pay plan document per role, identical item names in every location's grooming software. Without that, the cross-site table compares nothing.
2. Location tracking in the ledger (classes or locations in QuickBooks Plus at $140 a month, or separate entities if the accountant advises).
3. A human bookkeeper owns the close for all sites by the 10th. AI is the reviewer: a monthly cross-site table of revenue per groomer day, loaded labor %, supplies %, card fee %, refunds % and retail %, with outliers flagged.
4. Commission checker per site, run centrally, with exceptions sent to site managers.
5. Franchisees: royalty and brand-fund calculations are usually on gross sales as the franchise agreement defines it. Have the assistant extract that definition from the agreement and reconcile it to your sales report monthly; a base that wrongly includes tips or tax overpays royalties every month.
6. Access control: read-only AI connections; named human approvers for anything that posts.

**Worked example.** Three sites at $35,000 a month each. The cross-site table shows supplies at 3.7%, 3.9% and 5.4%. The 1.6-point gap at the third site is $560 a month, $6,720 a year. The cause turns out to be dilution practice and a manager ordering from a retail website. No forecast model was needed; one table was.

**Skip.** Building a custom finance data warehouse before the three basics above are in place. See [build-vs-buy](../../build-vs-buy/).

## By stage

| Stage | Back-office priority |
|---|---|
| Launch | Separate accounts, ledger with bank feed, receipt habit, entity and tax registration with an accountant |
| Filling the book | Close monthly; know profit per groom |
| Raising prices | Use closed months to prove the need and measure the effect |
| First hire | Payroll software, written pay plan, commission checker, workers' comp |
| Scaling | Bookkeeper owns the close; owner reads the review; standardize before the second site |

Home-based owners should also read [tax treatment of the home office](../../../02-pet-grooming/home-based-grooming/tax-treatment-home-office.md).

## How a groomer makes money with this

1. Find your column in the first table and set up only that stack. Over-buying is the most common waste: a home-based solo paying for a $184 salon stack burns $1,740 a year more than she needs.
2. Solo and mobile: separate the money, capture every receipt, and use the numbers to set a price increase. That is where your return is.
3. Mobile: track vehicle cost per stop monthly and build the repair reserve.
4. Salon: run the commission checker and the tie-out before anything else in this folder.
5. Multi-location: standardize, then compare. Chase the largest cross-site gap each month; the example gap was worth $6,720 a year.
