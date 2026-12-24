---
title: Mobile lead conversion — benchmarks and math
domain: lead-conversion
layer: pet-industry-specifics
type: mobile-groomer-lead-conversion
angle: benchmarks-and-math
applies_to: [mobile]
revenue_lever: capacity
related: [service-area-and-route-fit.md, price-justification.md, waitlist-by-zone.md, ../groomer-dollar-math/model-mobile.md, ../grooming-funnel-benchmarks/by-business-type.md, ../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md]
builds_on: [../../general/lead-qualification-and-bad-fit/qualification-criteria.md, ../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md, ../../general/objection-handling/price-objections.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mobile lead conversion — benchmarks and math

This file holds the numbers behind the rest of the type: what is sourced, what is a vendor claim, what is an estimate, and the arithmetic that turns them into the accept/decline thresholds used in [service-area-and-route-fit](service-area-and-route-fit.md) and the triggers in [waitlist-by-zone](waitlist-by-zone.md). It supplies the mobile inputs for the Layer 1 ideas of written qualification criteria ([qualification-criteria](../../general/lead-qualification-and-bad-fit/qualification-criteria.md)) and capacity-based pricing ([capacity-signals-to-raise-price](../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md)). Full mobile unit economics are in [groomer-dollar-math/model-mobile](../groomer-dollar-math/model-mobile.md).

## Benchmarks and how far to trust them

| Figure | Value | Source and quality |
|---|---|---|
| Mobile premium over salon | 20–40% | [MoeGo](https://www.moego.pet/blog/mobile-pet-grooming-growth), citing IBISWorld 2024; original report not seen |
| Mobile starting prices | About $89–$130+ | [MoeGo price roundup, 2026](https://www.moego.pet/blog/how-much-is-dog-grooming); no source given for this figure |
| Salon full-groom national averages | $62 small, $77 medium, $95 large, $120 giant | Bark data as compiled by [MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming) |
| One franchise location's menu | Bath from $89, full groom from $100, nails from $40 | [Woofie's Rochester Hills, MI](https://www.woofies.com/rochester-hills/services/mobile-pet-grooming/); one location, prices vary by franchise |
| Appointment length | About 90 minutes or less (Bark & Mane); 1–2 hours (Woofie's) | [Bark & Mane FAQ](https://www.barkandmane.com/frequently-asked-questions/); [Woofie's](https://www.woofies.com/rochester-hills/services/mobile-pet-grooming/) |
| Recommended cycle | Every 4–8 weeks | [Bark & Mane FAQ](https://www.barkandmane.com/frequently-asked-questions/) |
| Cancellation notice | 48 hours, fee may apply inside it | [Bark & Mane FAQ](https://www.barkandmane.com/frequently-asked-questions/) |
| Grooms per van per day | 4–6 typical for a solo operator (unsourced estimate); 6–8 used as a planning target | Target from [MoeGo](https://www.moego.pet/blog/mobile-pet-grooming-growth), offered as an example, not measured data |
| Revenue gain from clustering routes | 15–20% per van | [MoeGo](https://www.moego.pet/blog/mobile-pet-grooming-growth); vendor claim about its own product |
| Out-of-zone travel fees | No market figure found | One Beaumont, CA groomer charges more beyond a 20-mile radius, amount not published ([Thumbtack](https://www.thumbtack.com/ca/beaumont/dog-grooming/dog-grooming)) |
| Typical mobile waitlist length | No survey found | See [waitlist-by-zone](waitlist-by-zone.md) |

Could not verify: published grooms-per-day or average-ticket figures from Aussie Pet Mobile / Bark & Mane, Zoomin Groomin or Woofie's. Franchise disclosure documents contain revenue data, but the secondary summaries found in search conflicted with each other, so none is quoted here.

## Model van (assumptions for all math below)

- Working window 8:00–5:00 = 540 minutes; 30 minutes for lunch, water fill and dump → **510 usable route minutes**, counted from arrival at the first stop.
- **75 minutes per groom** on site, including setup, payment and rebooking (unsourced estimate; Bark & Mane says about 90 minutes or less).
- **Average ticket $125** (unsourced estimate). Mobile groomers reported $107 per pet in 2023 ([354 groomers](../../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md)); $125 allows for price rises since and some two-pet stops. At $107 every dollar result here falls by 14%.
- 5 days a week, 48 weeks a year.

## 1. Drive time sets the number of grooms

Time needed for N grooms = N × 75 + (N − 1) × average leg between stops.

| Average leg between stops | Grooms that fit in 510 min | Check | Daily revenue | Annual (240 days) |
|---|---|---|---|---|
| 10 min | 6 | 450 + 50 = 500 | $750 | $180,000 |
| 20 min | 5 | 375 + 80 = 455 (6 would need 550) | $625 | $150,000 |
| 30 min | 5 | 375 + 120 = 495 | $625 | $150,000 |
| 40 min | 4 | 300 + 120 = 420 (5 would need 535) | $500 | $120,000 |

Six grooms only fit when the average leg is 12 minutes or less: 450 + 5 × 12 = 510. That is the origin of the "any two addresses in a zone within 10–12 minutes" rule. The difference between a tight route and a scattered one is $125–$250 a day — $30,000–$60,000 a year — with the same van, the same groomer and the same prices. These are sales, not profit. Never rush a groom to fit a sixth. Fuel and wear move the same direction.

## 2. The value of a van minute

Daily target ÷ usable minutes = $750 ÷ 510 = **$1.47, call it $1.50 a minute**.

Uses:

- **Travel fee for a fringe address** = extra round-trip minutes × $1.50. A 20-minute detour → $30.
- **Cost of an out-of-zone "favor".** A client 25 minutes off-route, seen every six weeks: 50 minutes × $1.50 × 8.7 visits = about $650 a year in lost capacity.
- **Cost of a no-show.** One 75-minute slot plus the wasted leg: (75 + 10) × $1.50 ≈ $128 — essentially the full ticket, and unlike a salon there is no walk-in to fill it. This is why card on file and 48-hour notice are standard ([no-shows and deposits](../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md)).
- **Value of a second pet at the same stop.** A second dog adds perhaps 60 minutes and no leg: $125 for 60 minutes is $2.08 a minute, 40% above your average. Multi-pet households deserve priority on the waitlist, and a modest multi-pet rate still pays.

## 3. Zone capacity

Households per weekly zone-day = slots × average cycle (weeks).

| Slots per day | 4-week cycle | 6-week cycle | 8-week cycle |
|---|---|---|---|
| 5 | 20 | 30 | 40 |
| 6 | 24 | 36 | 48 |

A five-day van at six slots and a six-week average holds about 180 households if it runs all 52 weeks. At a $125 ticket and 8.7 visits a year each, that is 180 × 8.7 × $125 ≈ $196,000 of annual demand against roughly $180,000 of capacity in a 48-week working year — so once you allow for four weeks off, about 165 single-pet households on a six-week cycle fill the van. Once you are there, every new lead is a choice about *which* client to have, not whether to have one.

## 4. When a new zone day pays

A pop-up day in a new area is worth running when its revenue beats what the van would earn that day otherwise.

- If the alternative is a scattered flex day at 4 grooms ($500): **4 confirmed households** in a tight cluster break even on day one and can grow to 5–6.
- If the alternative is a day off: the test is your own time. 3 grooms × $125 = $375 for about 5 hours including the commute.
- If the alternative is a full day in an existing zone: do not open it; raise prices instead.

This is the source of the "four households" trigger in [waitlist-by-zone](waitlist-by-zone.md).

## 5. The price premium, checked against capacity

A salon groomer finishing 8 dogs at $85 produces $680 a day (unsourced estimate; see [revenue per groomer per day](../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md)). A van finishing 5 at $85 would produce $425. To match $680 on five dogs the ticket must be $136 — a 60% premium; on six dogs, $113 — a 33% premium. The 20–40% premium reported for the market ([MoeGo citing IBISWorld](https://www.moego.pet/blog/mobile-pet-grooming-growth)) therefore only pays for a van that really does six a day. A mobile groomer doing four or five dogs at a 25% premium is earning less per day than a salon groomer, before the van payment. Route density and price are the same decision.

## 6. What a converted mobile lead is worth

- Single small dog, $115, six-week cycle: 8.7 × $115 = $1,000 a year.
- Standard doodle, $175, six-week cycle: $1,520 a year.
- Two-dog household, $230, four-week cycle: 13 × $230 = $2,990 a year.

These are values for a client who **stays** on that cycle. About 30% of first-timers do not, and regulars slip to about 8 visits, so the average kept new client is worth $738 in year one and $1,746 over three years ([canonical mobile model](../groomer-dollar-math/model-mobile.md)). Hold that number in mind when deciding whether to return a call during lunch. An out-of-zone lead is not worth the same: subtract about $650 a year of lost capacity for a 25-minute detour and the small-dog household loses most of its value.

## 7. Lead-funnel numbers to track

No published mobile-grooming funnel benchmarks were found. Track your own monthly and use the previous quarter as the benchmark (grooming-wide figures: [grooming-funnel-benchmarks/by-business-type](../grooming-funnel-benchmarks/by-business-type.md)):

| Metric | How to count | What moves it |
|---|---|---|
| Leads by zone | Zip on every inquiry | Local marketing, van signage, neighbor referrals |
| In-zone share | In-zone leads ÷ all leads | Publishing your towns and days |
| Booked on zone day | ÷ in-zone leads | Zone-day script |
| Declined on price | ÷ quoted leads | Price presentation; or price too low if near zero with a full van |
| Waitlisted → booked | Within 90 days | Friday routine |
| Average leg minutes | Routing app | Decision rule discipline |
| Grooms per day | Calendar | All of the above |

## How a groomer makes money with this

1. Replace the model-van assumptions with your own minutes and ticket and recompute the four tables; it takes about 20 minutes.
2. Put your per-minute van value on a sticky note in the cab and use it for every fringe-address and favor decision.
3. If your average leg is over 20 minutes, fix routes before spending anything on marketing: the first table shows a full extra groom a day is available.
4. If you are doing five or fewer grooms a day at under a 40% premium over local salon prices, and those days are full, raise the price for new leads now. If you have empty slots, fill them first.
5. Give waitlist priority to multi-pet and short-cycle households.
