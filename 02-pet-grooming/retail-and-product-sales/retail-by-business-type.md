---
title: Retail by business type - salon, mobile, home-based and multi-location
domain: pet-grooming
type: retail-and-product-sales
angle: retail-by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [./what-to-stock.md, ./home-care-recommendation-system.md, ./inventory-and-suppliers.md, ./benchmarks-and-revenue-impact.md, ./sales-tax-on-retail.md, ../business-models/model-comparison-matrix.md, ../unit-economics/mobile-van-pnl-model.md, ../unit-economics/home-based-solo-pnl-model.md, ../salon-buildout-layout/, ../licensing-regulation/, ../competitors-chains-franchises/woof-gang-bakery.md, ../scaling-multi-location/centralization.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Retail by business type

The assortment logic (`./what-to-stock.md`) and the recommendation routine (`./home-care-recommendation-system.md`) are the same everywhere. What changes is space, who closes the sale, how much stock is sensible and what the realistic ceiling is. All dollar models in this file are **unsourced estimates** built from stated assumptions, and the retail-per-visit and share-of-revenue rows have **no grooming data behind them**. Replace them with your own counts. Gross profit in the tables is before card fees, commission and staff time; about 35% of sales is left after fees and commission.

**Before the first sale:** hold a seller's permit (US) or check whether you must register for GST/HST and PST (Canada), and get your insurer's written yes that products you sell are covered. If you rent, check that your lease allows product sales and that no other tenant holds an exclusive on them. Ask about allergies, health conditions and medicines before selling anything eaten, standing orders included.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## At a glance

| | Storefront salon | Mobile van | Home-based solo | Multi-location |
|---|---|---|---|---|
| Space for retail | 3-8 linear ft of wall + counter | One bin or door rack | One shelf at the entry | Planogrammed bay per store |
| SKUs | 25-50 | 8-12 | 10-15 | 40-100, identical across stores |
| Inventory at cost | $1,000-$3,000 | $250-$500 | $300-$600 | $3,000-$6,000 per store |
| Who sells | Groomer notes, front desk closes | The groomer, at the door | The groomer | Front desk, with a script and a KPI |
| Retail per visit (guess) | $3-$8 | $3-$6 | $2-$5 | $5-$12 |
| Share of revenue (guess) | 4-10% | 2-5% | 2-5% | 8-20%; Woof Gang stores: 22% average, 18% median |
| Main constraint | Staff habit | Space and time at the door | Zoning and traffic | Consistency and shrink |

## Storefront salon

**Setup**
- Retail goes where clients stand and wait: the cash wrap and the wall beside it. A Groomer to Groomer columnist describes the cash wrap as the natural sales area and tells owners to fill its counter and vertical space with low-cost impulse items rather than leave it bare ([Groomer to Groomer, Oct 2017](https://www.groomertogroomer.com/the-art-of-pet-retailing-for-groomers/)).
- Keep it tidy and arranged for how a customer shops, not how a groomer stores things ([Groomer to Groomer, Dec 2019](https://www.groomertogroomer.com/revving-up-your-retailing-services/)).
- A "what we used on your dog today" shelf at eye level; chews and bandanas at the register; supplements and premium brushes within staff reach.

**Worked model:** 2 groomers, 12 dogs a day, 250 days = 3,000 visits at a $75 average ticket = $225,000 service revenue.

| Scenario | Attach rate | Average basket | Retail/visit | Annual retail | Gross profit at 48% |
|---|---|---|---|---|---|
| Passive shelf | 6% | $15 | $0.90 | $2,700 | $1,300 |
| Recommendation system running | 20% | $24 | $4.80 | $14,400 | $6,900 |
| System + front desk + bundles | 30% | $27 | $8.10 | $24,300 | $11,700 |

**Watch the opportunity cost.** A UK trade columnist's test is to count how many grooms retail displaces and compare that lost income with retail's net profit; he also warns that paying someone specifically to handle retail can consume the whole margin ([Total Grooming Magazine, Apr 2022](https://issuu.com/cimonline/docs/tgm_april_2022_-_lr/s/15348854); [Apr 2021](https://issuu.com/cimonline/docs/tgm_april_2021_-_lr/s/12015628); search excerpts, pages not opened). In a salon the answer is to keep the pitch inside the pickup conversation that already happens.

## Mobile van

Trade press says mobile and house-call groomers can still retail by carrying a small selection of the products they use ([Groomer to Groomer, "Easy Ways to Cash In"](https://groomertogroomer.com/?p=26936)).

**What works**
- **Eight to twelve SKUs in one lidded bin:** two slickers, one comb, detangling spray, retail-size shampoo, cologne, dental kit, one chew, one treat, paw balm.
- **Pre-sell.** Mobile clients are prebooked on a route. A sales line turns a reminder into a marketing text, so keep it out of the plain reminder. Send it only to clients who gave a separate written yes to marketing texts, and add "Reply STOP to opt out." Ask everyone else in person. The text can say: "[Business name]: want me to bring anything to your next visit? Brush, shampoo, dental chews. Reply STOP to opt out." Selling from a text removes the door-step pitch.
- **Standing orders.** Mobile clients are high-frequency (often every 4-6 weeks). A bag of treats or dental chews on every visit is a standing add-on, ordered to demand, with no shelf stock.
- **Card on file** makes it one tap, but charge only items the client has said yes to. For a standing order, get the item, price and how often it repeats agreed in writing first, and let them stop a standing order at any time; see `../no-shows-deposits/deposits-and-card-on-file.md`.
- **Order-to-demand.** Carry the display unit, deliver next visit for anything large.

**What does not:** heat-sensitive treats and supplements left in a van in summer; liquids that freeze in a Canadian winter (store indoors overnight); anything that rattles.

**Worked model:** 6 dogs a day, 5 days, 48 weeks = 1,440 visits at $110 = $158,400 service revenue.

| Scenario | Attach | Basket | Annual retail | Gross profit at 48% |
|---|---|---|---|---|
| Nothing carried | 0% | - | $0 | $0 |
| Bin + door-step recommendation | 15% | $24 | $5,200 | $2,500 |
| Bin + pre-sell text + standing chews | 25% | $22 | $7,900 | $3,800 |

Mobile time is the scarcest resource in grooming. If the door-step chat adds 5 minutes to six stops, that is 30 minutes a day, half a groom. Keep it to the handover you already do, and take orders by text.

## Home-based solo

- **Check zoning and your home-occupation permit first.** Many municipalities restrict retail sales, signage or customer traffic at a home business; rules are local in both the US and Canada (check locally, and see `../licensing-regulation/`). Get your landlord's or condo board's yes, and your insurer's, in writing too.
- One shelf at the entry, 10-15 SKUs, $300-$600 at cost. No signage needed; the report card does the selling.
- Buy through your grooming-supply order and one low-minimum source (see `./inventory-and-suppliers.md`); a $149-$300 distributor minimum buys roughly one to two months of your retail stock.
- Sales tax still applies to product from the first sale in most US states, even where the grooming itself is untaxed (`./sales-tax-on-retail.md`).

**Worked model:** 5 dogs a day, 4 days, 48 weeks = 960 visits at $80 = $76,800.

| Attach | Basket | Annual retail | Gross profit at 48% |
|---|---|---|---|
| 20% | $22 | $4,200 | $2,000 |

Small, but it is about 2.6% extra gross profit on revenue for no extra dogs, and a client who brushes should bring back a dog that takes less time.

## Multi-location and franchise

- **Same planogram everywhere.** Central buying, one SKU list, one price file, photos of the correct shelf.
- **Retail is a KPI by store and by employee:** retail per ticket, attach rate, units per transaction. Rank stores monthly.
- **Negotiate direct.** At about five stores you begin to qualify for direct accounts that single shops cannot get; Coastal Pet, for example, requires at least five retail stores for a direct account ([Coastal Pet](https://www.coastalpet.com/coastal-pet-partners/)).
- **Private label makes sense here** because volume clears manufacturer minimums (`./private-label.md`).
- **Grooming-plus-retail formats** exist as a model in their own right. At Woof Gang Bakery & Grooming, 199 franchised stores averaged $620,375 in 2025, 78% from grooming and other services and 22% from retail. For stores open over 49 months the franchisor's pro forma shows $186,252 of retail, $88,842 of product cost and $72,800 of retail and manager labour, before rent and royalty ([2026 FDD, Item 19 excerpt](https://pub-22da695f2b6542a48e234bc59bc67d23.r2.dev/item19/eeaafa6a-73d2-4a4c-8525-14ecbd293160.pdf)). So the $97,410 of retail gross profit is mostly spent on the people who run the shop floor. The brand has also expanded private label ([Retail Customer Experience](https://www.retailcustomerexperience.com/news/woof-gang-bakery-grooming-expands-private-label-to-boost-retail-experience/)). See `../competitors-chains-franchises/woof-gang-bakery.md`.
- **Shrink and dead stock scale too.** Cycle-count monthly, transfer slow stock between stores before marking it down.

## Decision guide: how far to go

| If you are... | Do this | Do not |
|---|---|---|
| Solo, fully booked, no front desk | 10-15 SKUs, prescription only, pre-sell by text to clients who opted in to marketing texts | Build a boutique |
| Salon with a receptionist and idle counter time | Full 25-50 SKU shelf, scripts, retail commission | Add food |
| Salon with walk-in foot traffic (strip mall, main street) | Add impulse and gift items, window display | Hide retail behind the desk |
| Opening a second location | Standardise the planogram before you copy it | Let each manager buy their own stock |
| Considering a grooming-plus-boutique format | Model it as a second business with its own rent share, staff hours and inventory turns | Assume grooming traffic alone will carry a full store |

## How a groomer makes money with this

- Salon: move retail to the cash wrap, start the recommendation routine, and target $5 retail per visit within 90 days (about $15,000 a year on 3,000 visits).
- Mobile: pack one bin of ten SKUs and send a separate "want me to bring anything?" text, with a STOP line, only to clients who opted in to marketing texts; target one retail item on every fourth stop.
- Home-based: confirm zoning, landlord and insurer allow product sales, put up one shelf, and sell the brush-and-comb kit to every long-coated client.
- Multi-location: publish one planogram and one price file, report retail per ticket by store monthly, and move the worst store toward the best store's number.
