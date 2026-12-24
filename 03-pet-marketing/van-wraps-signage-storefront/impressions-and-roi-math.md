---
title: "Impressions and ROI Math"
domain: pet-marketing
type: van-wraps-signage-storefront
angle: impressions-and-roi-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [revenue-impact.md, ../marketing-metrics-and-benchmarks/tracking-sources.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Impressions and ROI math

## What the big numbers are worth

Wrap sellers quote 30,000 to 70,000 people a day ([FASTSIGNS, 2026](https://www.fastsigns.com/blog/about-products/vehicle-graphics/how-much-does-a-vehicle-wrap-cost-in-2026-/)). The figure is old: a January 2015 trade article credits the Outdoor Advertising Association of America with "as many as 70,000" views a day and a cost of about 77 cents per thousand, using data distributed by a graphics company ([Automotive Fleet, 2015](https://www.automotive-fleet.com/news/vehicle-wraps-offer-better-value-than-tv-radio-ads)). It is an upper bound promoted by the industry for vehicles in traffic. A grooming van parked in a driveway most of the day will see far fewer. An impression is a chance to be seen, not a reader.

## Your own discounted estimate

```
Useful views per month = daily passers-by × share who notice × share in your service area × working days
```

Example with assumptions (all unsourced estimates): 5,000 passers-by × 20% notice × 60% in area × 22 days = 13,200 useful views a month. Halve it if you mostly drive highways or park behind gates.

## Work backward instead

The better question is how many clients pay the asset off.

```
Break-even clients = asset cost ÷ contribution per new client
```

Using [../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) base cases:

| Asset | Cost | Mobile, year-1 $521 | Salon, year-1 $143 |
|---|---|---|---|
| Magnets and yard signs | $250 | 0.5 client | 1.7 clients |
| Partial wrap | $2,000 | 3.8 | 14 |
| Large partial wrap | $3,500 | 6.7 | 24.5 |
| Full wrap | $6,500 | 12.5 | 45.5 |
| Channel letters | $6,000 | n/a | 42 |

Then spread over the life: a $6,500 wrap over four years is about $135 a month, or 1.3 mobile visits' contribution ($106.25 each). Costs are explained in [van-wrap-design-and-cost.md](van-wrap-design-and-cost.md).

## Tracking setup (30 minutes)

1. Unique short URL per asset (example.com/van, /sign) redirecting to booking with a source tag
2. QR codes generated from those URLs; test them on two phones
3. Optional separate tracking number for the van (use a provider that forwards to your line; keep your main number consistent on listings)
4. Required "How did you hear about us?" field with choices: saw the van, saw the sign, yard sign, friend, Google, other
5. Monthly tally by source: new clients, second-visit rate

Self-reports undercount signage because people search your name later and report "Google". Watch branded searches too.

## Attribution honesty

A client who saw the van three times, then asked a neighbor, then searched belongs to all three. Do not credit the same booking to several channels in totals.

## A monthly scorecard line

| Source | New clients | Second visits | Spend this month (cost ÷ months of life) |
|---|---|---|---|
| Van | | | |
| Building sign | | | |
| Yard sign or magnet | | | |

Feed it into [../marketing-metrics-and-benchmarks/monthly-scorecard.md](../marketing-metrics-and-benchmarks/monthly-scorecard.md).

## Test the seller's number against your day

Suppose a wrap really were seen by 50,000 people a day, 22 days a month. That is 1.1 million views. If one viewer in 100,000 became a client, you would gain 11 a month. Most groomers with a wrapped van do not see that. Either the views are fewer or nearly all of them are the wrong people: out of area, without a dog, or driving. For a groomer, both are true. This is why the model below starts from clients.

## Worked example: twelve months of one van

A solo mobile groomer buys a $3,500 partial wrap with a /van URL and a "saw the van" choice on the booking form. (Illustration, not a real business.)

| Source on the form | New clients | Second visit |
|---|---|---|
| Saw the van | 9 | 6 |
| Google, but mentioned the van when asked | 4 | 3 |
| Neighbor of a client | 7 | 6 |

- **Strict count:** 9 clients × $521 = $4,689 in year-one contribution. The wrap is paid off.
- **Generous count:** 13 × $521 = $6,773.
- **Cost per client, strict:** $3,500 ÷ 9 = $389 in year one. Over four years at the same pace it is $97.

The neighbor row should not be credited to the wrap alone. The van, the card and the client's word all helped.

## Tag format

Keep one pattern so reports sort properly:

```
yoursite.com/van   -> /book?utm_source=van&utm_medium=offline&utm_campaign=wrap-2027
yoursite.com/sign  -> /book?utm_source=storefront&utm_medium=offline&utm_campaign=window
yoursite.com/yard  -> /book?utm_source=yardsign&utm_medium=offline&utm_campaign=elm-street
```

Ask one follow-up question of anyone who says "Google": "Had you seen us around before you searched?" It takes five seconds and recovers some of the credit that signage loses.

## How a groomer makes money with this

1. Calculate break-even clients before approving any quote.
2. If year-one break-even is more clients than you have open slots, buy a smaller option.
3. Review sources quarterly and repeat what brings in-area clients who rebook.
