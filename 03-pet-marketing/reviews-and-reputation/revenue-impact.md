---
title: Revenue impact of reviews and reputation - worked dollar model
domain: pet-marketing
type: reviews-and-reputation
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./benchmarks.md, ./review-request-system.md, ./tools.md, ../marketing-metrics-and-benchmarks/_overview.md, ../rebooking-and-retention/_overview.md, ../price-increases-and-communication/_overview.md, ../google-business-profile-local-seo/_overview.md, ../marketing-budget-and-channel-mix/_overview.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact: a worked dollar model

Reviews make money in four ways: more new clients from the same search traffic, protection against losing clients you would otherwise have won, support for higher prices when the book is full, and fewer service failures because you read the feedback. This file puts numbers on the first three for a salon, a mobile van and a home-based groomer. Almost every input is an assumption. They are labeled, and the model is built so you can swap in your own.

## What evidence exists

No study measures the revenue effect of reviews on grooming businesses. The nearest evidence:

- One additional Yelp star was associated with 5% to 9% more revenue for independent restaurants, with no effect on chains (Michael Luca, HBS, 2011; [HBS Working Knowledge](https://www.library.hbs.edu/working-knowledge/the-yelp-factor-are-consumer-reviews-good-for-business)).
- 31% of US consumers will only use a business rated 4.5 or higher, and 47% will not use one with fewer than 20 reviews ([BrightLocal, 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).
- Review rating, count, recency and steady inflow are all top-15 local map-pack factors in Whitespark's 2026 expert survey ([Whitespark](https://whitespark.ca/local-search-ranking-factors/)).
- Among pet owners, 26% consulted internet reviews before choosing a pet service provider and 51% rate positive reviews as important ([GlobalPETS / Yummypets, 2022](https://globalpetindustry.com/article/pet-services-survey-looks-pet-owners-preferences-and-spending-habits)).

The Luca figure is used below only as a sanity check on the size of the result.

## Assumptions

| Input | Salon (3 groomers) | Mobile (1 van) | Home-based solo | Basis |
|---|---|---|---|---|
| Average ticket | $95 | $130 | $85 | Salon: low end of Thumbtack's $95 to $160 typical range for dog grooming, which also notes mobile costs more ([Thumbtack, Oct 2026](https://www.thumbtack.com/p/dog-grooming-prices)). Mobile and home figures are unsourced estimates |
| Grooms per month | 350 | 100 | 70 | Unsourced estimates |
| Annual revenue | $399,000 | $156,000 | $71,400 | Ticket x grooms x 12 |
| New clients per month who found or checked you online | 20 | 8 | 4 | Unsourced estimates |
| Visits in first 12 months per new client, blended across one-timers and regulars | 3.5 | 4.5 | 4.0 | Unsourced estimates; see [rebooking-and-retention](../rebooking-and-retention/_overview.md) |
| First-year revenue per new client | $332.50 | $585.00 | $340.00 | Ticket x visits |

**Compared with the domain's reference model.** [ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) uses tickets of $85 (salon), $125 (mobile) and $75 (home-based) and 3.75, 4.9 and 4.25 first-year visits, or $318.75, $612.50 and $318.75 per new client. This file uses a higher ticket and fewer visits because it is anchored to Thumbtack's range. On the reference inputs the base cases below would be $11,475, $8,820 and $2,295 instead of $11,970, $8,424 and $2,448, which changes no conclusion.

Arithmetic for annual revenue: 350 x $95 x 12 = $399,000; 100 x $130 x 12 = $156,000; 70 x $85 x 12 = $71,400.

**The lever.** Moving from an unmanaged profile (for example 4.4 stars, 35 reviews, newest two months old, no replies) to a managed one (4.8, 150+, weekly new reviews, every review answered) increases the number of new clients won from online discovery. The size of that lift is the central unknown:

| Case | Lift in online-sourced new clients | When it applies |
|---|---|---|
| Conservative | +5% | Already decent profile, strong competitors |
| Base | +15% | Typical under-managed profile, average market |
| Strong | +30% | Starting under 20 reviews or under 4.5, or passing the top competitor on count |

These lifts are assumptions (unsourced), not measured grooming data.

## Lever 1: more new clients

### Salon

| Case | Extra new clients per month | Per year | x $332.50 | First-year revenue |
|---|---|---|---|---|
| Conservative | 20 x 5% = 1 | 12 | | $3,990 |
| Base | 20 x 15% = 3 | 36 | | $11,970 |
| Strong | 20 x 30% = 6 | 72 | | $23,940 |

Sanity check: the base case is $11,970 / $399,000 = 3.0% of revenue. Luca's 5% to 9% per star, applied to a 0.4-star improvement, gives 2.0% to 3.6%. The base case sits inside that range; the strong case (6.0%) assumes more than a rating change, namely a ranking gain as well.

### Mobile van

| Case | Extra new clients per month | Per year | x $585 | First-year revenue |
|---|---|---|---|---|
| Conservative | 8 x 5% = 0.4 | 4.8 | | $2,808 |
| Base | 8 x 15% = 1.2 | 14.4 | | $8,424 |
| Strong | 8 x 30% = 2.4 | 28.8 | | $16,848 |

### Home-based solo

| Case | Extra new clients per month | Per year | x $340 | First-year revenue |
|---|---|---|---|---|
| Conservative | 4 x 5% = 0.2 | 2.4 | | $816 |
| Base | 4 x 15% = 0.6 | 7.2 | | $2,448 |
| Strong | 4 x 30% = 1.2 | 14.4 | | $4,896 |

### Multi-location

Run the salon model per location. The gap between locations is the opportunity: if location A has 400 reviews and location C has 30, C is the one in the strong case. Five locations at the salon base case is 5 x $11,970 = $59,850 in first-year revenue.

## Cost of the program

| Cost | Salon | Mobile | Home-based | Basis |
|---|---|---|---|---|
| Software | $1,140 (NiceJob Starter, $95 x 12) | $0 | $0 | [NiceJob pricing](https://get.nicejob.com/pricing); cheaper options exist, see [tools.md](./tools.md) |
| Owner time | 1 hr/week x $35 x 52 = $1,820 | 0.5 hr/week x $35 x 52 = $910 | $910 | $35/hour is an unsourced opportunity cost |
| Cards and signage | $50 | $50 | $30 | Unsourced estimate |
| **Total per year** | **$3,010** | **$960** | **$940** | |

## Net first-year result

These figures take off the program cost only, not groomer pay, supplies or fuel. A salon on commission keeps far less (note 1 below).

| | Conservative | Base | Strong |
|---|---|---|---|
| Salon: revenue | $3,990 | $11,970 | $23,940 |
| Salon: less cost $3,010 | $980 | $8,960 | $20,930 |
| Mobile: revenue | $2,808 | $8,424 | $16,848 |
| Mobile: less cost $960 | $1,848 | $7,464 | $15,888 |
| Home-based: revenue | $816 | $2,448 | $4,896 |
| Home-based: less cost $940 | -$124 | $1,508 | $3,956 |

Three cautions:

1. **Revenue is not profit.** In a commission salon where groomers earn about 50% of the ticket (unsourced typical figure; the reference model uses a 45% margin after supplies and card fees, which would make the net about $2,377), the salon base case contributes roughly $11,970 x 50% = $5,985 before the $3,010 program cost, or about $2,975 net. The conservative case keeps only about $1,800 at the 45% margin, so it **loses about $1,200**: start with the free tools. An owner-operator keeps most of the ticket, so the mobile and home-based figures are closer to take-home.
2. **First year only.** Clients who stay keep paying. A regular on a 6-week cycle is 8 to 9 visits a year, so each retained client is worth more in year two than in year one. Lifetime value math is in [rebooking-and-retention](../rebooking-and-retention/_overview.md) and [marketing-metrics-and-benchmarks](../marketing-metrics-and-benchmarks/_overview.md).
3. **The conservative home-based case loses money on paper** only because owner time is charged at $35 an hour. The cash cost is $30.

## Lever 2: what you avoid losing

Small profiles are fragile. A home-based groomer with eight 5-star reviews who receives two 1-star reviews drops to (40 + 2) / 10 = 4.2, below the 4.5 cutoff used by 31% of consumers and close to the 4.0 cutoff used by 68% ([BrightLocal, 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).

If that costs 20% of online-sourced new clients (unsourced assumption): 4 x 20% = 0.8 clients a month, 9.6 a year, x $340 = $3,264 of first-year revenue. With 60 reviews the same two 1-stars leave the rating at (300 + 2) / 62 = 4.87 and nothing changes. The review system is cheap insurance.

There is also the direct save. A complaint handled within a day often keeps the client (see [negative-review-playbook.md](./negative-review-playbook.md)). One salon regular on a 6-week cycle at $95 is about 8.7 visits x $95 = $826 a year. Saving four such clients a year is $3,304 of sales, about $1,490 of it kept at the 45% margin, or half the salon's program cost.

## Lever 3: pricing power when you are full

A groomer with a full book cannot take more dogs, so extra demand cannot show up as volume. It shows up as a waitlist, and a waitlist supports price. Strong reviews are part of what makes a higher price believable to a new client who has never met you.

| Business | Grooms per year | $5 increase | $10 increase |
|---|---|---|---|
| Home-based (70/month) | 840 | $4,200 | $8,400 |
| Mobile (100/month) | 1,200 | $6,000 | $12,000 |
| Salon (350/month) | 4,200 | $21,000 | $42,000 |

Before any client loss from the increase. Reviews do not produce this money on their own; they lower the risk of taking it. How much to raise and how to announce it: [price-increases-and-communication](../price-increases-and-communication/_overview.md).

For a capacity-limited solo groomer this lever is usually larger than lever 1. A full home-based groomer has no room for the $2,448 of new clients in the base case, but can earn up to $4,200 from a $5 increase her reputation supports.

## What one review is worth (illustration)

Salon base case: going from about 2 to about 12 new Google reviews a month is 120 extra reviews a year for $11,970 of first-year revenue, or roughly $100 of sales per additional review. At 10 reviews per 100 requests, each request sent brings about $10 of sales, less than half of it kept in a commission salon. This is an average over a chain of assumptions, not a price per review, and the value per review falls as the count grows.

## Run it with your own numbers

1. From your booking software: average ticket, grooms per month.
2. From intake forms: new clients per month who answer "Google", "online", "reviews", "Nextdoor" or "Yelp" to "how did you find us?".
3. Average visits in the first 12 months for clients who started a year ago.
4. First-year value = ticket x visits.
5. Pick a lift (5%, 15%, 30%) based on where your profile stands against the top three local competitors ([benchmarks.md](./benchmarks.md)).
6. Extra revenue = new clients per month x lift x 12 x first-year value.
7. Subtract groomer pay and supplies (about 55% in a commission salon), then your program costs.
8. After 6 months, replace the assumed lift with the measured change in step 2.

## How a groomer makes money with this

- If you are **not full**: the money is in lever 1. Build the request system, pass your nearest competitors on count and recency, and measure online-sourced new clients monthly.
- If you **are full**: the money is in lever 3. Keep the review flow going at low cost, then use the reputation and the waitlist to raise prices and to be selective about new clients.
- If you have **under 20 reviews or under 4.5 stars**: you are in the strong case and also the most exposed to lever 2. This is the highest-return marketing task you have.
- Keep the spend proportional: free tools for solo groomers, under about $100 a month for a salon. The returns above come from the habit, not the software.
- Compare this return with other channels before adding ad spend: [marketing-budget-and-channel-mix](../marketing-budget-and-channel-mix/_overview.md). Reviews also raise the return on those channels, because ad clicks and mailer recipients check your rating before they call.
