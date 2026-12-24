---
title: Metrics, benchmarks and revenue impact of AI add-on recommendations
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, playbook.md, checkout-and-booking-upsells.md, membership-and-package-design.md, retail-recommendations.md, ../../cost-and-roi/_overview.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../../../02-pet-grooming/add-ons-upsells/attach-rate-benchmarks-and-targets.md, ../../../02-pet-grooming/add-ons-upsells/metrics-and-revenue-impact.md, ../../../03-pet-marketing/add-ons-and-upsells/benchmarks.md, ../../../01-marketing/upsell-cross-sell-average-ticket/metrics.md, ../../../02-pet-grooming/unit-economics/]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics, benchmarks and revenue impact

This file merges three standard angles (numbers and benchmarks, metrics, revenue impact) because for this topic they are one question: how much is it worth, and how will I know. Attach-rate definitions and general targets are in [02-pet-grooming/add-ons-upsells/attach-rate-benchmarks-and-targets.md](../../../02-pet-grooming/add-ons-upsells/attach-rate-benchmarks-and-targets.md); they are not repeated here.

## What published numbers exist

There is no independent benchmark for AI-recommended add-ons in grooming. What I found:

| Number | What it measures | Source and quality |
|---|---|---|
| About 25% | Acceptance of AI-suggested add-ons across 3,500+ beauty and wellness locations | [Zenoti blog](https://www.zenoti.com/blog/the-add-on-your-guest-would-have-said-yes-to). Vendor claim, no method, not pets |
| $872 a month per location | Average added revenue from online add-ons | [Zenoti](https://www.zenoti.com/thecheckin/salon-upselling-strategies). Vendor data, beauty industry |
| 30% of guests booking add-ons | One multi-location beauty group | [Zenoti case study](https://www.zenoti.com/blog/edgeless-beauty-group-drives-add-ons-with-zenoti). Single case |
| 26% median, 61% at the 90th percentile | Share of salon bookings made online, which caps booking-page upsells | [Zenoti](https://www.zenoti.com/thecheckin/salon-medspa-booking-flow-revenue). Vendor benchmark |
| 10% to 20% of revenue | Retail share in a grooming salon | [Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-salon-profit-margin). Blog estimate |
| 51% | Dog owners who groom at home; spending on salon and mobile grooming declined in 2025 | [APPA 2026 dog report](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders). Industry survey |

How to use these: the 25% figure is a plausible upper planning number for a well-targeted, one-tap offer to an existing client. Plan on 10% to 20% for text offers and treat anything above as a bonus. The APPA finding is the caution: clients are value-conscious, so relevance matters more than volume.

## The eight numbers to track

| # | Metric | Formula | Where the data comes from | Check |
|---|---|---|---|---|
| 1 | Attach rate | Appointments with one or more paid add-ons / all appointments | Invoice export | Monthly |
| 2 | Add-on revenue per appointment | Add-on revenue / all appointments | Invoice export | Monthly. The headline number |
| 3 | Offer acceptance rate by channel | Accepted / offers made, separately for booking page, pre-visit text, check-in, mid-groom | Tally sheet or software tags | Monthly |
| 4 | Offer coverage | Appointments that received an offer / all appointments | Rules output | Monthly; 60% to 80% is healthy (unsourced), 100% means your "none" rules are off |
| 5 | Opt-out rate | STOP replies / offer texts sent | Text tool | Every batch |
| 6 | Attach rate by groomer | Metric 1 per groomer | Invoice export | Monthly |
| 7 | Plan metrics | Members or plan dogs; visits per plan dog per year; plan visits kept / plan visits booked | Appointment export | Quarterly |
| 8 | Retail per 100 appointments | Retail units and dollars / appointments x 100 | POS | Monthly |

Two guard metrics, so the gain is not bought with damage:

- **On-time rate:** days finishing within 20 minutes of plan. If it drops as attach rises, you are selling time you do not have.
- **Rebook rate:** if it falls among clients who received offers, the offers are costing you visits. Rebooking is worth far more than any add-on; see [ai-rebooking-and-winback](../ai-rebooking-and-winback/_overview.md).

## A tally sheet that takes two minutes a day

| Date | Appts | Text offers sent | Text Y | Check-in asks | Check-in Y | Mid-groom sent | Mid-groom Y | STOP | Late (Y/N) |
|---|---|---|---|---|---|---|---|---|---|

At month end paste it into your AI assistant with the invoice export, after deleting client names, phones, emails and addresses:

```
Here is my daily offer tally and my invoice export for the month. Calculate: attach rate, add-on revenue per appointment, acceptance rate per channel, opt-out rate, and attach rate by groomer. Compare with last month's figures (below). List the three biggest changes and one rule I should change. Show the formulas you used and flag any rows you could not interpret.
```

Verify two of the figures by hand the first time.

## Is the lift real? A test small shops can run

With 100 to 450 appointments a month, month-to-month noise is large. A simple holdout works better than before-and-after:

- For four weeks, send pre-visit offers (opted-in clients only) for appointments on even calendar dates (or only for one groomer's column). Everything else is the control; compare only opted-in clients in both groups.
- Compare add-on revenue per appointment between the two groups.
- Rule of thumb (unsourced): with about 200 appointments in each group, a difference of 8 or more percentage points in attach rate is unlikely to be chance; a difference of 3 points could easily be. If the result is in between, run four more weeks.
- Seasonal trap: do not compare April (coat blow) with February. Compare groups within the same weeks.

## Revenue impact model

Three levers, three business sizes. All inputs are unsourced planning estimates; replace them with yours. Levers A and B are shown as sales. A commission salon keeps about 50% of add-on dollars after commission and product and about 43% of extra visits; a solo groomer keeps about 90% of either, before paying themselves (unsourced).

### Lever A: add-on attach

| | Home-based solo | Mobile van | 3-groomer salon |
|---|---|---|---|
| Appointments a month | 108 | 130 | 450 |
| Baseline attach, average add-on | 10%, $12 | 10%, $15 | 12%, $13 |
| Conservative: +8 points | +$104/mo | +$156/mo | +$504/mo (at $14) |
| Base: +15 points | +$194/mo | +$293/mo | +$945/mo |
| Strong: +20 points | +$259/mo | +$390/mo | +$1,260/mo |
| Base case, sales per year | $2,330 | $3,510 | $11,340 |

### Lever B: frequency (maintenance plan)

Per curly-coat dog moved from an 8-week to a 4-week alternating cycle: about +$340 a year in sales at a 5% discount, the ceiling for a commission salon, or +$320 at 7% if you groom yourself and have empty slots (worked in [membership-and-package-design.md](membership-and-package-design.md)).

| | Home-based solo | Mobile van | Salon |
|---|---|---|---|
| Candidate dogs | 15 | 20 | 60 |
| Join at one in three | 5 | 7 | 20 |
| Added sales a year | $1,600 | $2,240 (more at mobile prices) | $6,790 |
| Capacity needed | 33 short visits a year | 46 | 130 |

### Lever C: retail from home-care cards

| | Home-based solo | Mobile van | Salon |
|---|---|---|---|
| Sales at 8% of visits x $22 | $190/mo | $229/mo | $792/mo |
| Gross profit at roughly 45% | $86/mo | $103/mo | $356/mo |
| Per year (gross profit) | $1,030 | $1,240 | $4,270 |

### Total, base case

| | Home-based solo | Mobile van | Salon |
|---|---|---|---|
| Added sales a year (A + B + C sales) | about $6,200 | about $8,500 | about $27,600 |
| **Kept after pay, product and card fees** | **about $4,600** | **about $6,300** | **about $12,700** |
| As a share of revenue | about 6% of $97k | about 5% of $172k | about 6.5% of $420k |
| Added cost | $240 AI subscription; about 13 hours of owner time | Same; about 20 hours | $240 to $600 tools; about 100 hours of owner and front-desk time; retail stock about $430 |

Read the total with care. The three levers do not all arrive: a full book blocks lever B, a van has little room for lever C, and lever A depends on consent coverage. A sober plan is half the base case in year one. Even at half, a salon adds roughly $13,800 of sales, about $6,350 after groomer pay, product and card fees, for about 100 hours: about $60 an hour of setup and upkeep time. That assumes home-care cards come from a template. Writing one per dog by hand adds about 125 hours a year and pulls the figure under $30 an hour.

### What it is worth next to other moves

| Move | Salon, kept in the first year (unsourced estimates) | Effort |
|---|---|---|
| $5 price increase across 450 appointments a month | about $16,700 of $27,000 in sales, minus any lost clients | A letter and a menu change |
| Cutting no-shows from 8% to 4% at a $78 ticket | about $7,200 of $16,800 in sales | Deposits and reminders |
| This system, base case | about $12,700 of $27,600 in sales; half that is the sober plan | 14 days of setup, 30 minutes a week |
| Reactivating 40 lapsed clients | about $8,700 of $20,000 a year in sales at 6.5 visits and $78 | A winback campaign |

Add-on recommendations are a solid third or fourth project, not the first. Sequence help: [adoption-roadmap](../../adoption-roadmap/_overview.md) and [cost-and-roi](../../cost-and-roi/_overview.md).

## Targets for the first 90 days

| Metric | Day 0 | Day 30 | Day 90 |
|---|---|---|---|
| Attach rate | Your baseline (often 8% to 15%, unsourced) | +8 points | +15 points |
| Add-on revenue per appointment | Baseline | +$1.00 | +$2.00 |
| Text offer acceptance | n/a | 10% | 15% |
| Opt-out rate per send | n/a | Under 1% | Under 0.5% |
| Plan dogs | 0 | 5 | One third of candidates asked |
| Retail per 100 appointments | Baseline | 5 units | 8 units |
| On-time rate | Baseline | No worse | No worse |

## How a groomer makes money with this

- Record the baseline today: attach rate, add-on dollars per appointment, retail per 100 appointments, attach by groomer. Ten minutes with last month's invoices.
- Run the even-date holdout for four weeks so you know the lift is real before investing more time.
- Watch add-on revenue per appointment as the single headline number and the two guard metrics (on-time, rebook) alongside it.
- Use the three-lever table with your own counts to decide where to put effort: for most salons lever A first, B second, C last.
- Compare the result with a $5 price increase. If your book is full, do the price increase first, with 30-60 days' notice, and run this system on top of it.
