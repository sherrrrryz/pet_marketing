---
title: Inventory and retail reordering with AI - back-bar supplies and the retail shelf
domain: ai
type: ai-bookkeeping-and-back-office
angle: inventory-and-retail-reordering
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, monthly-close-with-ai.md, document-and-email-automation.md, prompts-and-templates.md, ../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md, ../../../02-pet-grooming/retail-and-product-sales/inventory-and-suppliers.md, ../../../02-pet-grooming/retail-and-product-sales/benchmarks-and-revenue-impact.md, ../../../02-pet-grooming/retail-and-product-sales/margins-and-keystone-pricing.md, ../../../02-pet-grooming/equipment-tools-products/, ../../../06-skills/ops-and-bookkeeping/anthropic-small-business--inventory-planner.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Inventory and retail reordering with AI

Not accounting advice. How inventory is valued and expensed for tax is a question for your accountant.

A groomer holds two kinds of stock, and they need different handling:

| | Back-bar supplies | Retail |
|---|---|---|
| Examples | Gallon shampoo and conditioner, ear cleaner, blades, towels, bows, cologne | Brushes, home-care shampoo, treats, chews, bandanas |
| Size | About 3-5% of revenue in the sibling domain's cost benchmarks ([cost-structure-benchmarks.md](../../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md)) | Often 1-4% of revenue without a programme, 5-10% with one (the sibling domain's own unsourced estimate, [benchmarks-and-revenue-impact.md](../../../02-pet-grooming/retail-and-product-sales/benchmarks-and-revenue-impact.md)) |
| Failure that costs money | Running out mid-day; emergency retail-price purchase; paying shipping on small orders | Dead stock; empty facing on the one item that sells |
| Driver of usage | Dogs groomed, by size and coat | Sales, plus what staff recommend |

Honest scale check: for the 3-groomer salon at $35,000 a month, supplies are about $1,330 a month (3.8%) and retail cost of goods perhaps $1,000. AI will not transform a $2,300 monthly spend. What it does is remove stock-outs and rush orders, concentrate orders to reach free shipping and discount tiers, and stop cash sitting in products that do not sell. Expect hundreds of dollars a year for a solo, low thousands for a salon with a real retail shelf. A dedicated AI inventory product is not worth buying at this size.

## What exists in software

- **Grooming software.** Most carry a product list with on-hand counts and low-stock alerts; depth varies. Feature truth by vendor: [grooming-software-ai-features](../grooming-software-ai-features/_overview.md).
- **Square for Retail.** Low-stock alerts with reorder recommendations based on sales speed and current stock; it will suggest a draft purchase order for you to review and send, with purchase-order management tied to the Plus plan on the regional pages I saw ([Square for Retail pricing](https://square.com/us/en/point-of-sale/retail/pricing), [purchase orders](https://squareup.com/gb/en/point-of-sale/retail/features/purchase-orders)). Square does not describe this as AI, and I could not confirm the current US Plus price (unverified - check vendor site).
- **QuickBooks Online Plus** tracks inventory quantities and cost (model knowledge; $140 a month as of Dec 2026, see [bookkeeping-tools.md](bookkeeping-tools.md)). Only worth the jump from Essentials if retail is a real line of business.
- **A spreadsheet plus a chat assistant.** Enough for almost every groomer. The rest of this file uses it.
- **Agent skills.** An inventory-planner skill is catalogued in [06-skills](../../../06-skills/ops-and-bookkeeping/anthropic-small-business--inventory-planner.md).

## Back-bar: a usage model in 30 minutes

The idea: supplies are consumed per dog, so the appointment book forecasts usage better than last month's order does.

**Step 1. Measure, do not guess.** For two weeks, mark the level on each gallon with tape and date. Count dogs by size. That gives usage per dog. Illustrative figures for one salon (yours will differ; dilution ratios vary widely by product):

| Item | Pack | Cost | Measured usage | Dogs per pack |
|---|---|---|---|---|
| Shampoo concentrate | 1 gal | $48 | about 1.6 oz concentrate per average dog | 80 |
| Conditioner | 1 gal | $52 | 1.0 oz per dog, used on 60% of dogs | 213 |
| Ear cleaner | 16 oz | $14 | 0.2 oz per dog | 80 |
| Blade sharpening | per blade | $9 | one #10 per groomer every 3 weeks | n/a |

All numbers in this table are made up for the example (unsourced).

**Step 2. Give the AI the table and the book.** Export next month's appointment count from your grooming software (or last month's if the book is not full yet). Prompt INV-01 in [prompts-and-templates.md](prompts-and-templates.md) asks for: projected usage per item, current stock in days of cover, a reorder point, and a suggested order grouped by supplier.

**Step 3. Set reorder points once.**

`Reorder point = daily usage x (supplier lead time in days + safety days)`

Salon example: 3 groomers x 6 dogs = 18 dogs a day, so shampoo use is 18 / 80 = 0.225 gallons a day. Lead time 5 days, safety 5 days: reorder point = 0.225 x 10 = 2.25 gallons. When the shelf shows two gallons plus the open one, order. Write the reorder point on the shelf with a marker. The cheapest inventory system is a line on the shelf and a photo sent to the owner.

**Step 4. Order to thresholds.** The sibling file's rule is to concentrate on two or three vendors and order to the free-shipping line rather than chase discount tiers unless stock sells within 90 days ([inventory-and-suppliers.md](../../../02-pet-grooming/retail-and-product-sales/inventory-and-suppliers.md)). AI helps here by doing the dull arithmetic: "I need $212 from this supplier; free shipping starts at $299; which items that I will use within 60 days get me to $299?" With a $99 or $299 threshold and $15-$25 freight per small order (unsourced estimate), merging two orders a month into one saves roughly $180-$300 a year.

Also ask the assistant to compare cost per ounce at working dilution across the products you are considering. Vendors quote dilution ratios differently; a table of cost per bathed dog is the fair comparison. Check the label ratios yourself; do not let the model recall them.

## Retail: three questions a month

Upload the month's retail sales by item (units, revenue), your on-hand count and unit cost. Ask (prompt INV-02):

1. **What is selling?** Rank by units and by gross profit dollars. Keystone and margin definitions are in [margins-and-keystone-pricing.md](../../../02-pet-grooming/retail-and-product-sales/margins-and-keystone-pricing.md).
2. **What is dead?** Any item with zero units in 90 days, with the cash tied up at cost.
3. **What do I reorder?** Weeks of cover per item = on hand / average weekly units. Reorder anything under 3 weeks of cover that ranks in the top half; do not reorder anything in the bottom quarter.

Worked example, salon retail shelf with 28 items:

| | Items | Stock at cost | 90-day units |
|---|---|---|---|
| Top sellers | 6 | $420 | 310 |
| Steady | 12 | $760 | 140 |
| Dead (0-2 units) | 10 | $690 | 9 |

$690 of an $1,870 shelf, 37%, is in items that do not sell. Action: check expiry dates, then bundle the dead items (in a "new puppy kit" only if the label says safe for puppies) or clear at cost, recover roughly $500-$690 in cash, and spend it on depth in the six that sell. The AI's job was only to sort the list. The decision about what belongs on the shelf follows the recommendation system in [home-care-recommendation-system.md](../../../02-pet-grooming/retail-and-product-sales/home-care-recommendation-system.md); product suggestions per pet are covered in [ai-upsell-and-add-on-recommendations](../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md).

## Counting: the part AI cannot do

Every method above depends on an on-hand count. Options, cheapest first:

1. **Shelf lines and a weekly photo.** Bather photographs the back-bar shelf every Friday. A current multimodal assistant can read labelled, front-facing stock from a photo into a list reasonably well, but miscounts items hidden behind others (model knowledge; test it on your own shelf before trusting it). Treat the photo count as a prompt for the human, not as the record.
2. **Monthly count sheet.** Ask the assistant to produce a printable count sheet in shelf order from your product list. Ten minutes on the last day of the month.
3. **Barcode scanning into POS.** Only for salons with 100+ retail items.

Retail shrink (theft, damage, samples) shows up as the gap between counted stock and what the system expects. Ask for that gap by item each month; a pattern on one item is information.

## Mobile and home-based

- **Mobile van.** Space is the constraint, and a stock-out means a wasted stop. Keep a van par list (what must be on board each morning) and a garage reserve. Ask the assistant to build the par list from your route's dog count and sizes for the week. Water, fuel and generator service are tracked as vehicle costs, not inventory; see [mobile-grooming-operations](../../../02-pet-grooming/mobile-grooming-operations/).
- **Home-based.** One supplier, one order a month, to the free-shipping line. The whole system is the shelf line and a recurring calendar reminder. Skip retail software entirely.

## Sales tax note

Retail products are usually taxable even where grooming services are not, and stock bought for resale needs a resale certificate; state detail is in [sales-tax-on-retail.md](../../../02-pet-grooming/retail-and-product-sales/sales-tax-on-retail.md). Keep retail and services as separate income lines so the tax report is one click (see [monthly-close-with-ai.md](monthly-close-with-ai.md)). Do not ask a chatbot whether grooming is taxable in your state; ask the state revenue agency.

## Mistakes

- Letting the AI recall prices, pack sizes or dilution ratios. Give it your invoices; see [document-and-email-automation.md](document-and-email-automation.md) for reading invoices into a table.
- Forecasting retail with eight sales a month per item. With counts that small, use weeks of cover and judgment, not a forecast.
- Buying a discount tier of a product that expires or that you will use in 14 months.
- Reordering what the supplier rep recommends rather than what sold.

## How a groomer makes money with this

1. Tape-mark your gallons for two weeks and build the usage table. Set reorder points and write them on the shelf.
2. Move to one consolidated order per supplier per month sized to the free-shipping line: roughly $180-$300 a year in freight for a salon (unsourced estimate), plus no more retail-price emergency runs.
3. Run the three retail questions monthly. Clear dead stock (37% of the shelf in the example, $690 at cost) and reinvest in the top six items.
4. Ask for cost per bathed dog across your shampoo options at working dilution. A 10-cent difference per dog is $430 a year at 18 dogs a day and 240 days.
5. Track supplies as a percent of revenue in the monthly close and investigate any month above 5%.
