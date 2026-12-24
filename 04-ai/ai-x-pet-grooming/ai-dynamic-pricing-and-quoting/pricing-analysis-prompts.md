---
title: Pricing analysis prompts — find underpriced dogs, slots and surcharges with an LLM
domain: ai
type: ai-dynamic-pricing-and-quoting
angle: pricing-analysis-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, fundamentals.md, price-increase-modeling.md, instant-quote-tools.md, ../../prompt-library/_overview.md, ../../ai-x-marketing/ai-market-research/_overview.md, ../../../02-pet-grooming/pricing/price-per-hour-method.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md, ../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md, ../../../01-marketing/offers-pricing-psychology/good-better-best-tiering.md, ../../../02-pet-grooming/cat-grooming/services-and-pricing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Pricing analysis prompts

Eight prompts, in the order to run them. All assume a paid ChatGPT, Claude or Gemini plan that accepts a CSV upload and can run calculations on it (features and limits change; check the vendor). None of the prompts needs client names. The prompts were written for this guide, not taken from a source; results depend on your data quality.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: prepare the file

1. Export 12 months of completed appointments from your grooming software. Columns you want: `date, day_of_week, start_time, end_time (actual if available), service, price_charged, add_ons, surcharges, discount, groomer, pet_id, breed, weight_lb, coat_type, zip`.
2. Delete name, phone, email and street address columns.
3. Remove cancelled and no-show rows, or mark them in a `status` column.
4. If coat type is blank for most pets, leave it. Prompt 1 asks the AI to infer a coat group from breed and to flag the guesses.

**Standing instruction to paste first in every session:**

```
You are helping a dog grooming business owner analyse pricing.
Rules for this whole conversation:
- Compute every number with code on the uploaded file. Do not estimate.
- Show row counts next to every average so I can judge sample size.
- Flag any group with fewer than 15 appointments as "too small to trust".
- Never invent market prices. If I have not given you competitor data, say so.
- Give me tables first, then at most five plain-language findings.
- I make the pricing decision. You rank options and show the math.
```

## Prompt 1: revenue per groomer-hour by segment

```
Using the appointment file:
1. Create a duration in minutes from start_time and end_time. If duration is
   missing or over 300 minutes, exclude the row and tell me how many you excluded.
2. Create a coat_group for each pet: short/smooth, double coat, drop coat,
   curly/wool (poodles, doodles, bichons), wire. Use coat_type where filled,
   otherwise infer from breed and list every breed you had to guess.
3. Create size bands: under 20 lb, 20-40, 41-70, over 70.
4. For each size band x coat_group, and separately for the 15 most common
   breeds, show: appointments, average price charged (including add-ons and
   surcharges, after discounts), average minutes, revenue per hour
   (price / minutes * 60).
5. Show the shop-wide revenue per hour and mark every group more than 15%
   below it.
6. For each marked group, calculate the price that would bring it to the
   shop-wide figure, and the price that would bring it halfway.
```

What to look for: the gap between your best and worst segment. In the example salon in [fundamentals.md](fundamentals.md) it is $87 versus $56 per groomer-hour. Halfway repricing is usually the right first step; a full correction on a doodle can mean a jump of about 30%.

## Prompt 2: the underpriced-dog list

Segment averages hide individual pets on an old price.

```
For each pet_id with at least 3 visits in the last 12 months:
- average price, average minutes, revenue per hour, last visit date,
  number of visits.
List the 40 pets with the lowest revenue per hour, with breed and weight.
Then group them: (a) priced below the current menu price for their segment,
(b) priced at menu but consistently running over the segment's average time
by 20%+, (c) other. For group (a) show how much revenue per year the gap
represents at their visit frequency.
```

Group (a) is legacy pricing: clients grandfathered years ago. Group (b) is a dog that needs a per-pet price or a standing behavior/coat surcharge. Decide each by hand; some of group (a) are the loyal six-week clients you want to treat gently (see [../../../03-pet-marketing/price-increases-and-communication/grandfathering-and-tiers.md](../../../03-pet-marketing/price-increases-and-communication/grandfathering-and-tiers.md)).

If you already built a [duration table](../ai-booking-and-scheduling/appointment-duration-estimation.md), swap its size bands into prompt 1 so minutes and prices line up.

## Prompt 3: surcharge leakage

```
Count appointments where actual minutes exceeded the segment average by 25%
or more. Of those, how many carry any surcharge line (matting, dematting,
behavior, special handling, flea, extra time)? Show by groomer.
Estimate the revenue not collected if a $20 surcharge had been applied to
every such appointment without one. Also list add-on attach rate by groomer.
```

Worked example: 449 grooms a month, 8% run 25%+ over time (36 grooms), a surcharge appears on half. 18 missed surcharges at $20 is $360 a month, $4,320 a year (illustrative numbers). Look at the by-groomer split for someone who never charges it. Before adding a charge, check that the extra time came from the dog: a slow groomer or a late start is not a surcharge. Fee structures are in [../../../02-pet-grooming/pricing/surcharges-and-fees.md](../../../02-pet-grooming/pricing/surcharges-and-fees.md).

## Prompt 4: demand by day and time

```
By day_of_week and by start hour: appointments per week, share of capacity
used (capacity = [X] grooms per groomer per day x groomers working that day),
average price, share of appointments booked more than 21 days ahead if a
booking date exists. Which days are above 95% full for most weeks? Which are
below 80%? List the weeks of the year above 95% on every day.
```

This is the input for [peak-and-off-peak-pricing.md](peak-and-off-peak-pricing.md). A day is only "peak" if it is full and has a waitlist; a busy-feeling Saturday at 85% is not.

## Prompt 5: discount audit

```
List every discount type in the file with: times used, total dollars given,
average ticket with and without it, and how many of those clients returned
within 10 weeks. Which discounts go mostly to clients who already visit
every 6 weeks or less? List clients who get more than one discount and their
total percentage; flag any regular above [5]% in all (5 if groomers earn
commission, 10 if I groom alone and have empty slots).
```

A multi-pet or loyalty discount that goes to clients who would come anyway is a price cut. Compare with [../../../01-marketing/offers-pricing-psychology/discounting-rules.md](../../../01-marketing/offers-pricing-psychology/discounting-rules.md).

## Prompt 6: competitor price table (you supply the data)

Do not ask the AI what local groomers charge. Collect it yourself: copy the text of 3 to 6 competitors' published price pages (never discuss or agree prices with a competitor), then:

```
Below are price lists I collected on [date] from groomers within [X] miles.
Build one comparison table for these reference dogs: 10 lb Shih Tzu full
groom, 25 lb mini goldendoodle full groom, 60 lb golden retriever bath and
tidy, 70 lb standard doodle full groom, 85 lb husky deshed. Where a
competitor gives a "from" price or a range, show it as given and do not
guess the midpoint. Mark every cell you could not fill. Then place my
prices in the table and show my rank per dog.

[paste lists]
[paste my prices]
```

Use the result as a sanity check, not a target. Being the most expensive in town with a three-week wait means you are still underpriced. Deeper method: [../../ai-x-marketing/ai-market-research/_overview.md](../../ai-x-marketing/ai-market-research/_overview.md).

## Prompt 7: build the price matrix

```
Using the revenue-per-hour table from earlier and a target of $[X] per
groomer-hour, draft a price matrix: rows = 4 size bands, columns = 5 coat
groups, for bath-and-tidy and full groom. Round to the nearest $5.
Cap any single increase at [15]% over the current
average for that cell and mark capped cells. Add a short list of condition
modifiers (matting per 15 minutes, behavior/two-person handling, overdue
more than 10 weeks) priced at my target hourly rate. Show the matrix, then
the projected monthly revenue at last year's volumes.
```

Then compare with the trade-side structure in [../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md](../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md) and adjust by hand. Give clients 30 to 60 days' notice before a higher price or a new fee; the visit date decides which price applies, except where you promised otherwise in writing. A new kind of fee also needs the client's written agreement.

## Prompt 8: rewrite the public menu

```
Rewrite my service menu for the website from this matrix. Requirements:
- Show "from" prices by size and coat group, in one table a phone can read.
- One sentence explaining that the final price depends on coat condition
  and time, with the three things that change it.
- State every mandatory fee in the listed price. No fee that everyone pays
  may appear separately.
- Plain words, no exclamation marks, under 180 words excluding the table.
```

The mandatory-fee line matters legally in California and is good practice everywhere; see [fairness-and-customer-backlash.md](fairness-and-customer-backlash.md).

## Checking the AI's work

- Pick three rows of any output table and recompute them by filtering the CSV yourself. If one is wrong, discard the session.
- Ask "which rows did you exclude and why". Silent exclusions are the common failure.
- Rerun prompt 1 in a fresh chat and compare. Row count and total revenue should match exactly; group averages can move a little if the assistant sorted a mixed breed differently, so have it list how it classed each breed.
- Small groups mislead. Twelve Bernese mountain dog visits is three dogs.

## Run schedule

| When | Prompts | Time |
|---|---|---|
| First time | 1, 2, 3, 4, 6, 7, 8 | 2-3 hours |
| Quarterly | 1, 3, 4 | 30-45 minutes |
| 60 days before annual increase | 1, 2, 5, 6 plus [price-increase-modeling.md](price-increase-modeling.md) | 1-2 hours |

Analyze cats separately from dogs; normal rates are in [cat services and pricing](../../../02-pet-grooming/cat-grooming/services-and-pricing.md).

## How a groomer makes money with this

- Prompt 1 finds the segment to reprice. In the example salon, moving doodles halfway to the shop average is worth $16 a groom on 70 grooms a month: $1,120 a month gross, about half of it kept by the owner on 50% commission.
- Prompt 2 finds the 20 to 40 individual dogs on stale prices. Fixing 30 dogs by $8 each at 8 visits a year, after 30 to 60 days' notice, is $1,920 a year in sales; a commission salon keeps a little under half.
- Prompt 3 recovers surcharges already on your menu that staff are not charging (tell the client and get a yes before the work): about $360 a month in the example.
- Prompt 5 usually ends one discount. A 10% multi-pet discount on 40 grooms a month at $78 is $312 a month given away.
- Run 1, 3 and 4 every quarter. Prices drift out of line with time as your breed mix changes.
