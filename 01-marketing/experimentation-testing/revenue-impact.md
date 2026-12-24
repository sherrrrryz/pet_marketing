---
title: Revenue Impact of a Testing Habit
domain: marketing
type: experimentation-testing
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [metrics.md, frameworks.md, price-testing.md, ../customer-lifetime-value-unit-economics/standard-assumptions.md, ../growth-strategy-frameworks/growth-levers-equation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact

Every dollar figure here is a hypothetical model, not a benchmark. Unless a line says "revenue," it is **contribution**: what is left after groomer pay, payroll tax, supplies and card fees. Rent still comes out of it.

## A test is worth the better decision, not the whole win

Say a new script earns $305 a month. Did the test earn you $305? Only if you would not have used the script otherwise.

**Value of a test = what you earn from the choice you made, minus what you would have earned from the choice you would have made without it.**

- You would have adopted the script anyway: the test added **$0**.
- You would have ignored it: the test added **$305** a month.
- You were about to launch an offer that loses $222 a month, and the test stopped you: the test added **$222** a month.

So write down what you would do without the test before you start. There is a line for it on the [test card](test-log-template.md).

## Base model: six tests in one year

A salon on the [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md): 320 grooms a month at $85 (about $326,000 a year), groomers on 50% commission, $33.89 contribution per visit. It has open slots. The salon keeps about 44¢ of each extra $1 on the ticket.

| Test | True monthly effect if used | Without the test, the owner would have | After the test | Credit to the test, per month |
|---|---|---|---|---|
| Rebook script | +$305 (9 added visits x $33.89) | Adopted it | Adopted | $0 |
| Add-on prompt | +$113 | Skipped it | Adopted | $113 |
| $250-a-month listing that brings no clients | -$250 | Kept paying | Cancelled | $250 |
| 10% weekday discount, used on 60 visits that would have come anyway | -$222 | Launched it | Dropped | $222 |
| New reminder wording | $0 | Kept the old | Kept the old | $0 |
| Review ask by card or text | $0 | Either one | Either one | $0 |
| **Total** | | | | **$585** |

How two lines work:

- **Add-on prompt:** $1.50 more revenue per groom is $480 a month. The salon keeps 44¢ of each $1 ($0.65), less $0.30 of product, or $0.35 a groom. That is $113, not $480.
- **Weekday discount:** $8.50 off lowers the salon's share by $3.70 a visit. On 60 visits that is $222.

Adding up every good outcome would give $890 a month. That overstates testing by $305, because the owner was going to use the rebook script anyway.

## First year and later years

| | Contribution |
|---|---|
| Full year, once all changes are in place: $585 x 12 | About $7,000 |
| First year, with tests spread out (about half a year of benefit) | About $3,500 |
| Owner's time: 30 hours at $50 (unsourced estimate) | -$1,500 |
| **First year after owner's time** | **About $2,000** |

## Low, base and high

| Case | What happens | Full-year credit to testing |
|---|---|---|
| None | You would have made the same choices anyway | $0, less $1,500 of your time |
| Low | Only the dead listing is found | $3,000 |
| Base | As above | About $7,000 |
| High | You would have got the rebook script wrong too | About $10,700 |

**Two reasons to expect less.** Small tests are sometimes wrong, and measured wins tend to shrink at the re-check. Use the re-check number.

**Why no price rise is counted.** You can raise prices without a test. A $4 rise on 320 grooms adds $15,360 a year in revenue and about $6,700 in contribution if nobody leaves. That gain belongs to the price rise. The careful rollout in [price-testing.md](price-testing.md) earns its keep only by stopping a bad rise early.

## Is this test worth running?

Hypothetical: you pay $250 a month for a listing. You think there is a 50% chance it brings nothing. If it works, it earns $150 a month after its cost. An 8-week pause gives the right answer about 8 times in 10.

| Choice | Average result per month |
|---|---|
| Keep paying, no test | 50% x $150 - 50% x $250 = **-$50** |
| Cancel now, no test | **$0** |
| Test, then decide | 50% x 80% x $150 - 50% x 20% x $250 = **+$35** |

If you would have kept paying, the test is worth $85 a month. If you would have cancelled, it is worth $35. If you were already nearly sure it was dead, skip the test and cancel.

A test has little value when the choice is free, harmless and easy to undo, when you are already sure, or when no result would change your mind.

## Solo and multi-location

- **Solo, 90 grooms a month.** You keep about 97¢ of each extra $1 because no commission leaves the business, but your counts are too small to detect most changes. Adopt proven practice, and save testing for paid listings and discounts.
- **Ten locations.** A decision that is $400 a month better per site is worth $48,000 a year across ten. This is where careful testing pays best.

Most tested ideas do not work even at large companies: fewer than a third moved their target number at Bing ([Bing blog](https://blogs.bing.com/search-quality-insights/2013/08/08/large-scale-experimentation-at-bing)). Dropping losers is much of the value.

## How a groomer makes money with this

- Before each test, write what you would do without it. If no result would change that, skip the test.
- Test first what costs money every month: listings, ads, standing discounts.
- Fill the base table with your own volume and your own groomer pay rule.
- If the book is full, value the rebook line at $0 and test price, add-ons and discounts instead.
