---
title: Unit Economics Fundamentals and Definitions
domain: marketing
type: customer-lifetime-value-unit-economics
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, standard-assumptions.md, clv-calculation.md, contribution-margin.md, cac-and-payback.md, metrics.md, ../marketing-analytics-attribution/kpi-dashboard.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Fundamentals and definitions

All dollar examples on this page are hypothetical and use the reference salon in [standard-assumptions.md](standard-assumptions.md): $85 average ticket, groomers on 50% commission.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The unit

A **unit** is the smallest thing you sell or use up. A grooming business has four useful units:

| Unit | Question it answers |
|---|---|
| One visit | Do I make money each time a dog is on the table? |
| One client | Is a new client worth what I paid to get them? |
| One groomer-hour | Which services and dogs make the best use of scarce time? |
| One slot-week (station, van-day) | Is my capacity paying for my fixed costs? |

## Cost terms

- **Variable cost:** a cost that exists only because this visit happened. Commission pay, employer payroll tax on that pay, shampoo and blades, card processing, and for mobile the drive to the stop.
- **Fixed cost:** a cost you pay whether or not a dog shows up. Rent, salaried or hourly front desk, insurance, software, van payment.
- **Contribution margin:** price minus variable cost. Example: $85 ticket, minus $45.75 loaded commission, $3.00 supplies and $2.36 card fee, leaves **$33.89** (39.9% of the ticket). Detail in [contribution-margin.md](contribution-margin.md).
- **Gross margin vs contribution margin:** accountants put different things in "cost of goods sold". For decisions, use contribution margin, because it is defined by behavior (does the cost change with one more groom?) and not by the chart of accounts.
- **Owner's wage vs owner's profit:** if you groom, part of what you take home is pay for grooming and part is profit from owning. Charge your own grooms at the commission you would pay someone else. What is left after that is the return on the business.

## Customer terms

- **Average ticket:** service revenue divided by number of visits, tips excluded.
- **Visit frequency:** visits per client per year. A client on a true 6-week cycle comes 8.7 times; real schedules slip, so 6 to 8 is more usual (unsourced estimate).
- **Second-visit rate:** share of first-time clients who come back at least once. **Regular rate (p2)** is stricter: the share who settle into a repeating cycle. The models use the regular rate (55% in the example salon); the 12-month second-visit rate is a quick stand-in that runs a little high. No reliable grooming figure is published: a widely quoted 60% to 70% comes from a guide that names no source and contradicts itself on the same page ([Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-salon-customer-retention)). Measure your own.
- **Annual retention rate (r):** of the regulars active last year, the share still active this year. **Churn** is 1 minus r.
- **Expected lifetime:** with constant retention, average remaining lifetime in years is 1 / (1 − r). At 75% retention that is 4 years.
- **Customer lifetime value (CLV or LTV):** total contribution margin expected from one client. Not revenue. Example: a regular worth $237 a year in contribution for 4 years is worth $949.
- **Customer acquisition cost (CAC):** marketing and sales cost divided by new clients acquired. **Paid CAC** uses one channel's spend and that channel's clients. **Blended CAC** uses all marketing spend and all new clients, including the free ones from referrals.
- **LTV:CAC ratio:** CLV divided by CAC. The widely quoted guideline of 3 or more comes from David Skok's software-industry writing ([For Entrepreneurs](https://www.forentrepreneurs.com/saas-metrics-2/)), so treat it as a floor borrowed from another industry, not a law.
- **Payback period:** time until the contribution from a new client (or a cohort of them) has repaid the CAC.
- **Allowable acquisition cost:** the most you are willing to pay for a new client, set from CLV and payback rules. See [allowable-acquisition-cost.md](allowable-acquisition-cost.md).

## Capacity terms

- **Capacity:** grooms you could complete per week with current staff, stations and hours.
- **Utilization:** completed grooms divided by capacity.
- **Break-even utilization:** fixed costs divided by contribution per groom, divided by capacity. Below it the business loses money.
- **Contribution per groomer-hour:** contribution from a service divided by the hours of table time it takes. The right metric once the book is full.

## Cohort terms

- **Cohort:** a group of clients who started in the same period (for example, new clients in March).
- **Cohort retention curve:** share of a cohort still active after 3, 6, 12, 24 months. See [cohort-analysis.md](cohort-analysis.md).

## Three rules that prevent most errors

1. **CLV is margin, not revenue.** A client who spends $1,500 over four years did not give you $1,500 to spend on acquiring them.
2. **New clients and regulars are different animals.** A new client has a real chance of never returning. A client on their tenth visit almost always books the eleventh. Model them in two stages ([frameworks.md](frameworks.md)).
3. **Value depends on capacity.** A new client is worth full contribution only if you have an empty slot to put them in ([capacity-and-utilization-economics.md](capacity-and-utilization-economics.md)).

## How a groomer makes money with this

- Sort last month's expenses into variable and fixed. Divide variable by number of grooms. Subtract from your average ticket. That one number, contribution per visit, tells you what a filled slot is worth and what a $10 discount really costs (in the salon example, $10 off removes about 29% of the margin when staff are paid on the full price, not 12%).
- Count last year's first-time clients and how many came back. If under 60%, your cheapest growth is the first-visit experience and rebooking at checkout ([../retention-loyalty-memberships/rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md)), not more ads.
- If you groom yourself, write down the commission you would pay a replacement. Profit after that figure is what the business would earn without your hands, which is what a buyer or a lender looks at.
