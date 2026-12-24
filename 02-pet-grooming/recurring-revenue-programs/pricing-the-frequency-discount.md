---
title: Pricing the frequency discount without losing money — worked math
domain: pet-grooming
type: recurring-revenue-programs
angle: pricing-the-frequency-discount
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [./membership-models.md, ./bath-packages-and-prepaid-bundles.md, ./maintenance-schedule-by-coat.md, ./billing-and-breakage.md, ./mistakes-and-failure-modes.md, ../pricing/price-per-hour-method.md, ../pricing/price-increase-playbook.md, ../unit-economics/break-even-and-contribution-margin.md, ../staffing-compensation/commission-rates-and-math.md, ../capacity-scheduling/]
sourcing: mixed
last_updated: 2026-12-24
---

# Pricing the frequency discount

A frequency discount (maintenance rate, member price, package price) trades price per visit for more visits. It makes money in exactly two cases: the frequent visit takes less time, or the extra visits fill hours that would otherwise be empty. Outside those two cases it is a price cut. This file gives the tests and the arithmetic.

All dollar and time inputs below are illustrative (unsourced estimates); substitute your own timed data.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Start here: the ceiling

- **You pay groomers commission: 5% off at most.**
- **You groom the dogs yourself and have empty slots: 10% at most.**
- **You are full: no discount.**
- Bath clubs done by an hourly bather are different: an extra bath costs far less than a groom, so about 12% can work (see Rule 5).
- Clients who already come on schedule: no discount. Offer a fixed slot or a free nail touch-up.

Why so low? A discount earns only from clients who start coming *more often*. Those who already did simply pay you less. Example: $85 groom, 6-week plan, commission paid on the menu price, $38.25 kept per groom (unsourced estimates):

| Discount | Kept per year from a client who moves from 8 weeks to 6 | Lost per year on a client already at 6 weeks | You lose money if more than this share were already regular |
|---|---|---|---|
| 10%, commissioned groomer | $9 | $73.67 | 11% |
| 5%, commissioned groomer | $46 | $36.83 | 56% |
| 10%, owner grooms in an empty slot | $96 | $73.67 | 57% |

Full working is in the [membership pricing math](../../03-pet-marketing/memberships-and-subscriptions/pricing-math.md). Paying commission on the discounted price costs you less, but it cuts the groomer's pay per dog: agree it in writing first. The rules below explain the larger discounts some shops offer. **They look at one client at a time and assume every client came less often before.**

## Rule 1: price per hour must not fall

The discount on a more frequent visit must be no larger than the time it saves. This first test uses revenue per hour; Rule 3 repeats it on what the shop keeps, which is slightly stricter.

> Maximum discount % = 1 - (time at the frequent interval / time at the standard interval), when the book is full.

Worked example, standard doodle, standard price $110:

| | 8-week client | 4-week, no discount | 4-week, 10% off | 4-week, 20% off | 4-week, 30% off |
|---|---|---|---|---|---|
| Price | $110 | $110 | $99 | $88 | $77 |
| Table time | 2.5 h | 1.75 h | 1.75 h | 1.75 h | 1.75 h |
| Revenue per hour | $44.00 | $62.86 | $56.57 | $50.29 | $44.00 |
| Visits per year | 6.5 | 13 | 13 | 13 | 13 |
| Annual revenue | $715 | $1,430 | $1,287 | $1,144 | $1,001 |
| Annual hours | 16.25 | 22.75 | 22.75 | 22.75 | 22.75 |

Time saved is 30% (1.75 vs 2.5 hours), so 30% is the break-even discount on revenue per hour. At 10% off, the 4-week client brings in $572 more *revenue* a year for 6.5 more hours: $88 per incremental hour, double the 8-week yield. That is not profit. After 50% commission, $4 of product a visit and 3% card fees, the shop keeps about $243 of the $572; an owner who grooms the dog keeps about $530 before overhead.

Now a case where it fails. Labrador bath, $60, 1 hour at any interval because a short coat does not get harder with time:

| | 8-week | 4-week at 15% off |
|---|---|---|
| Price | $60 | $51 |
| Time | 1.0 h | 1.0 h |
| Revenue per hour | $60 | $51 |

No time is saved, so every discounted visit earns less per hour than the visit it replaces. This only pays if the hour was going to be empty.

## Rule 2: decide whether you are capacity-constrained

| Your situation | What a frequency discount does | Verdict |
|---|---|---|
| New clients wait 4+ weeks | Fills scarce slots with lower-priced visits; pushes out full-price new clients | Do not discount. Use priority booking as the reward. Raise prices instead ([`../pricing/price-increase-playbook.md`](../pricing/price-increase-playbook.md)) |
| Groomers full, bathers and tubs idle | Bath-only programs use idle capacity | Discount bath-side programs only |
| 60-75% utilized | Extra visits are incremental | Commission shop: up to 5%. Owner who grooms: up to 10%. Offer it to clients with gaps in their history, not to regulars |
| New shop filling the book | Locks in a base; legacy prices become a problem in year two | Same ceilings, with a written 12-month term and scheduled step-up |

Reference utilization from vendor guidance: 80-90% of available groomer hours booked is the target range, and ad hoc booking tends to run 55-70% ([Franpos](https://franpos.com/grooming-appointment-scheduling-best-practices)).

## Rule 3: know the floor (contribution per visit)

For an incremental visit, the floor is the variable cost: groomer or bather pay for that visit, product, laundry and card fees. Example with a 50% commission groomer:

| Line | Standard $110 | Maintenance $99 |
|---|---|---|
| Groomer commission 50% | $55.00 | $49.50 |
| Product, laundry, utilities per dog | $4.00 | $4.00 |
| Card processing about 3% | $3.30 | $2.97 |
| Contribution to rent, admin, profit | $47.70 | $42.53 |
| Hours | 2.5 | 1.75 |
| Contribution per table hour | $19.08 | $24.30 |
| Groomer's pay per hour | $22.00 | $28.29 |

**This table is one client who used to come less often. It is not a reason to give 10% off:** the ceiling for a commission shop is still 5%, because regulars will take the lower price too.

For that one client, maintenance is better for the shop and for the groomer per hour, which is how you sell the program to staff. The break-even price here is about $79.55, a 28% discount rather than 30%, because product and per-visit costs do not shrink with the price. Commission structures are covered in [`../staffing-compensation/commission-rates-and-math.md`](../staffing-compensation/commission-rates-and-math.md); decide in advance whether commission is paid on the discounted price and what happens in months with a fee but no visit. Check what your software does: MoeGo calculates commission on the original price even when a package covers the visit ([MoeGo help](https://help.moego.pet/en/articles/11381640-moego-package-beta-overview)), which at 50% on $110 costs $55, not $49.50.

## Rule 4: prefer a surcharge ladder to a discount

The same economics can be presented as the standard price for the recommended interval and higher prices for overdue dogs. It protects the anchor price and puts the cost on the behaviour that creates the work.

**Before you use this ladder:** an overdue rate is a new fee, so give 30 to 60 days' notice and get each client's written agreement. The visit date decides the price. The maintenance rate is a discount, so the ceiling at the top of this page applies.

| Weeks since last full groom | Label | Standard doodle price |
|---|---|---|
| Up to 5 | Maintenance rate | $110 if you are full; $104.50 (5% off) if you pay commission; $99 (10% off) only if you groom and have empty slots |
| 6-8 | Standard rate | $110 |
| 9-12 | Extended interval rate | $125 |
| 13+ or matted | Restoration rate, quoted on inspection | $140+ plus matting fee |

Trade opinion is genuinely split on discounting for standing clients; Groomer to Groomer notes that some shops discount 2-4 week standing clients while others never discount and give a perk instead ([Groomer to Groomer, 2015](https://www.groomertogroomer.com/pre-booking/)). The ladder satisfies both camps.

## Rule 5: membership pricing = (annual a la carte / 12) x (1 - discount), then check utilization

Vendor guidance is to take the client's normal price for size and coat, multiply by visits per year at the chosen interval, divide by 12 and take 10-15% off ([Franpos membership guide](https://franpos.com/grooming-membership-program)). **That is too much for a commission shop:** use 5%, as shown at the top.

Groom plan, 6-week interval, $95 groom: 8.67 visits x $95 = about $823 a year; / 12 = $68.61; at 5% off = $65.18, call it **$65 a month**. Effective price per groom about $90. (An owner who grooms and has empty slots could go to 10%, or $62.) Note the client pays 12 times and visits 8.67 times; some months have no visit. That is fine and must be explained at sign-up.

Bath club, one bath a month, a la carte $50, fee $44 (12% off):

| Share of monthly credits actually used | Revenue per bath delivered | Revenue per bather hour (0.75 h) |
|---|---|---|
| 100% | $44.00 | $58.67 |
| 90% | $48.89 | $65.19 |
| 80% | $55.00 | $73.33 |

Do not build the price on unused credits. Unused months raise yield in the short term, but members who do not use a membership have no reason to keep it, and rollover rules or refunds may give the value back anyway ([billing-and-breakage](./billing-and-breakage.md)).

## Rule 6: "unlimited" needs a size tier and a model of the heavy user

Unlimited bath, medium short coat, $69 a month, a la carte $50, 0.75 hours per bath:

| Visits per month | Revenue per visit | Revenue per bather hour |
|---|---|---|
| 1 | $69.00 | $92.00 |
| 2 | $34.50 | $46.00 |
| 3 | $23.00 | $30.67 |
| 4 | $17.25 | $23.00 |

If a bather costs $20 an hour loaded and product is $3 a bath, a weekly user contributes $69 - 4 x ($15 + $3) = -$3 a month. The plan works only if the average is around two visits or fewer. Protections used by the chains: prices tiered by dog size ([Petbar](https://www.sacurrent.com/news/fancy-dog-grooming-boutique-opens-in-san-antonios-alamo-heights-neighborhood-28532950)), pricing that varies by size, breed and frequency ([Splash and Dash](https://splashanddashfordogs.com/?p=461)), a towel-dry basic service ([Scenthound](https://www.scenthound.com/clemson)), and making the unlimited component self-wash ([Petbar, 1851 Franchise](https://1851franchise.com/petbar-franchise-opportunity-2729672)). Add: "unlimited" defined as up to one visit per week, by appointment, blow-dry extra for double coats.

## Rule 7: the add-on discount is where memberships quietly lose money

Scenthound gives members 25% off additional services ([Scenthound FAQ](https://scenthound.com/faqs)) and still earned about $276 per member per year in non-fee member revenue in 2023 ([Franchise Chatter](https://www.franchisechatter.com/2024/06/11/fdd-talk-scenthound-franchise-costs-fees-average-revenues-and-or-profits-2024-review/), my division of $147,561 by 535 members). The disclosure does not show the margin on those services. If your haircut is $90 and you add a 25% member discount without repricing, your real haircut price for your best clients is $67.50. Either set the public price so the member price is your true target, or limit the member discount to high-margin add-ons done by hourly staff (teeth, nail grind, treatments) at 10-15%. Where a commission groomer does the add-on, 5% at most. Never let it cover haircuts by accident.

## A one-page decision checklist

0. How many of the clients who would join already come this often? Count them first.
1. Is the frequent visit shorter? By what percent, from timed data?
2. Are the hours you are selling otherwise empty?
3. Is the discount no more than the time saving (full book) or above the variable-cost floor (empty hours)?
4. Does the price step up automatically with general price increases?
5. Does commission on the discounted visit still beat the groomer's hourly yield on the standard visit?
6. Is there a condition clause (interval kept, coat maintainable) and an expiry or review date?
7. Have you modelled the heaviest plausible user?

## How a groomer makes money with this

- Time ten dogs at 4 weeks and ten of the same type at 8 weeks. The time saving, less two or three points, is the most a single visit can bear. The 5% and 10% ceilings above still apply.
- If you are booked out, offer priority booking, not a discount; put the money on an overdue-interval surcharge instead.
- Price memberships no more than 5% below a la carte if you pay commission, or 10% if you groom and have empty slots. State the effective per-visit price internally before launch.
- Tier anything "unlimited" by dog size and cap it at weekly.
- Re-run the table after every price increase and every pay change.
