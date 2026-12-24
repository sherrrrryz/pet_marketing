---
title: Unit Economics Mistakes and Failure Modes
domain: marketing
type: customer-lifetime-value-unit-economics
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [fundamentals.md, clv-calculation.md, cac-and-payback.md, capacity-and-utilization-economics.md, ../offers-pricing-psychology/discounting-rules.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../retention-loyalty-memberships/churn-diagnosis.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Mistakes and failure modes

Each mistake is listed with what it looks like, what it costs in the hypothetical salon or van from [worked-models.md](worked-models.md), and the fix.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Calculation mistakes

### 1. Using revenue as lifetime value

**Looks like:** "A client is worth $1,350, so I can spend $450 to get one."
**Cost:** salon revenue per new client is about $1,347 over a lifetime; contribution is $537. Spending a third of revenue ($450) leaves about $90 and takes years to recover.
**Fix:** CLV is always contribution. Multiply revenue by your contribution margin before comparing with CAC.

### 2. Treating every new client as a regular

**Looks like:** multiplying average ticket × visits a year × years for everyone who walks in.
**Cost:** overstates new-client CLV by 77% in the salon ($949 vs $537), so every channel looks affordable.
**Fix:** two-stage model with a measured regular rate ([clv-calculation.md](clv-calculation.md)).

### 3. Forgetting the owner's labor

**Looks like:** a mobile owner sees 85% margins and a $2,600 CLV and concludes almost any marketing or any second van pays.
**Cost:** after a $52.50 owner wage per stop, contribution is $38.45, CLV $1,088, and a second, employee-run van clears only about $4,600 when completely full.
**Fix:** always run the after-wage version ([contribution-margin.md](contribution-margin.md)).

### 4. Leaving discounts and rewards out of CAC

**Looks like:** "My Facebook ads get clients for $25" while each gets $20 off.
**Cost:** real CAC is $45, 80% higher.
**Fix:** CAC = media + fees + first-visit discount + referral reward + your time.

### 5. Counting leads as clients

**Looks like:** using the ad platform's cost per lead as CAC.
**Cost:** at a 50% lead-to-first-visit rate, true CAC is double.
**Fix:** count completed first visits from the booking system.

### 6. Infinite lifetimes

**Looks like:** 92% retention plugged into 1 ÷ (1 − r) gives 12.5 years.
**Cost:** CLV inflated several-fold. Dogs age and people move.
**Fix:** cap at 5 to 7 years or use the capped formula.

### 7. Mixing definitions over time

**Looks like:** "active" means 90 days one quarter and 6 months the next; tips included some months.
**Cost:** trends that are artifacts.
**Fix:** write definitions once ([metrics.md](metrics.md)) and do not change them without restating history.

## Decision mistakes

### 8. Buying clients for a full book

**Looks like:** running Google Ads with a three-week waitlist.
**Cost:** the whole budget, plus disappointed prospects. The $800 a month in the salon model is $9,600 a year that could fund a price-increase rollout instead.
**Fix:** allowable CAC goes to near zero above about 90% utilization ([allowable-acquisition-cost.md](allowable-acquisition-cost.md)).

### 9. Not buying clients for an empty book

**Looks like:** refusing a $63 CAC because "$63 for an $85 groom is crazy".
**Cost:** each empty slot is $33.89 lost; a client worth $537 was declined.
**Fix:** judge by CLV and payback, not first-visit profit.

### 10. Optimizing ticket instead of contribution per hour

**Looks like:** filling the week with $140 three-hour doodles.
**Cost:** $43.74 an hour vs $52 to $62 on shorter services in the home-based example; about $2,300 a year for two doodles a week.
**Fix:** rank by contribution per hour; reprice the long grooms.

### 11. Discounting without computing break-even volume

**Looks like:** "20% off Tuesdays" for everyone.
**Cost:** a $17 discount on an $85 groom with staff paid on full price cuts contribution from $33.89 to $17.33; you need 96% more Tuesday visits to break even, and regulars shift from full-price days.
**Fix:** [../offers-pricing-psychology/discounting-rules.md](../offers-pricing-psychology/discounting-rules.md); restrict offers to new or lapsed clients and to empty slots.

### 12. Judging a promotion by first-visit count

**Looks like:** "The holiday deal brought 78 new clients, our best quarter."
**Cost:** in the cohort example they produced only about 3% more first-year revenue than a normal quarter's 54 clients, before the discount.
**Fix:** judge by the cohort's 90-day second-visit rate and 12-month contribution ([cohort-analysis.md](cohort-analysis.md)).

### 13. Chasing a lower CAC when retention is the problem

**Looks like:** months spent tuning ads to shave $10 off CAC with only 40% of new clients becoming regulars.
**Cost:** $10 × 234 clients = $2,340 a year saved. Lifting that rate from 40% to 55% is worth 234 × 0.15 × $915 = $32,100 of lifetime contribution per year of intake.
**Fix:** compare levers in [revenue-impact.md](revenue-impact.md) before choosing where to work.

### 14. Scaling on averages

**Looks like:** "Our average CAC is $40, so doubling the budget doubles clients at $40."
**Cost:** the next clients come from worse keywords and farther zip codes; marginal CAC can be double the average.
**Fix:** raise budgets in 20% to 30% steps and compute CAC on the increment.

### 15. Expanding before pricing

**Looks like:** adding a groomer, van or site because of a waitlist, at prices unchanged for two years.
**Cost:** new fixed cost and months of ramp, when a 10% price rise on existing capacity would have added about $13,300 a year in the salon ($3.70 × 3,600) with no investment.
**Fix:** raise price first; expand if the waitlist survives.

## Process mistakes

### 16. No source field

Without "how did you hear about us" recorded on every new client, CAC by channel is guesswork forever. Fix today.

### 17. Reading small numbers as truth

Three new clients in a month, two returned: that is not a 67% second-visit rate, it is two people. Use quarters and counts ([cohort-analysis.md](cohort-analysis.md)).

### 18. Trusting the platform's story

Ad platforms claim credit for clients who would have found you anyway (a regular searching your name and clicking the ad). Exclude your brand name from the CAC calculation for prospecting campaigns and cross-check with the source field ([../marketing-analytics-attribution/attribution-models-and-limits.md](../marketing-analytics-attribution/attribution-models-and-limits.md)).

### 19. Calculating once

Prices, wages, rent and retention all move. A model from two years ago is a wrong model. Recompute quarterly.

### 20. Precision theater

A CLV of $537.14 built on a guessed retention rate is not more accurate than "about $540". Spend the effort on measuring the two or three inputs that move the answer, not on decimals.

## How a groomer makes money with this

- Check your current thinking against mistakes 1 to 5. Most owners are making at least two, and correcting them changes the allowable CAC by a factor of two or more.
- If you are advertising with a full book (8), stop this week. If you are refusing to advertise with an empty one (9), start a small test this week, with a spending cap and a stop date set first.
- Before the next promotion, write down how it will be judged: second-visit rate and 12-month contribution of the clients it brings, not headcount.
- Put a quarterly reminder in the calendar: "Recompute unit economics."
