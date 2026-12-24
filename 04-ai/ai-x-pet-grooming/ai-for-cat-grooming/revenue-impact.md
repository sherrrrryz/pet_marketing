---
title: Revenue Impact of AI in a Cat Grooming Service
domain: ai
type: ai-for-cat-grooming
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, cat-booking-and-pricing.md, cat-owner-messaging-and-prompts.md, ../../../02-pet-grooming/cat-grooming/economics.md, ../../../02-pet-grooming/cat-grooming/market-and-demand.md, ../../cost-and-roi/roi-formulas.md, ../ai-booking-and-scheduling/revenue-impact.md, ../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Revenue impact

The short answer: for a mixed shop with some empty time, AI-assisted cat booking and follow-up is worth roughly $2,150 a year in this model with a commission groomer, or $7,100 if the owner does the grooming, before paying yourself. If every hour is already full of dogs and a commission groomer does the work, it loses about $850. AI does not create the profit. Filling empty time with well-priced cats does.

All response rates below are assumptions (unsourced estimates). Prices and margins come from [cat economics](../../../02-pet-grooming/cat-grooming/economics.md).

## Inputs

| Input | Value | Basis |
|---|---|---|
| Average cat ticket | $122.50 | The 02 base cat day: $490 / 4 cats |
| Left per cat, commission groomer | $45 | $180.90 / 4, after 50% commission, 12% payroll cost on it, supplies and card fee |
| Left per cat, owner does the grooming | $114 | Same, no commission; your own time is unpaid in this figure |
| Cat clients now | 40, visiting twice a year | Assumption |
| Dog clients | 400 active | Assumption |
| Working weeks | 48 | 02 model |

## Three gains

| Source | Working | Extra visits a year |
|---|---|---|
| Dog clients who also have a cat | 400 x 20% say yes = 80; 10% book = 8 cats x 3 visits | 24 |
| Cat-interval rebooking | 40 cats go from 2.0 to 2.5 visits | 20 |
| Enquiries answered properly | 4 a month currently lost; about 30% recovered = 14 cats x 2 visits | 28 |
| **Total** | | **72** |

| | Commission groomer | Owner-groomer |
|---|---|---|
| Extra revenue (72 x $122.50) | $8,820 | $8,820 |
| Contribution | 72 x $45 = $3,240 | 72 x $114 = $8,208 |
| Less assistant, $20 a month | -$240 | -$240 |
| Less 2 hours a month of admin at $35 | -$840 | -$840 |
| **Net a year** | **about $2,150** | **about $7,100** |

**Break-even:** $1,080 of yearly cost needs about 24 extra cat visits with a commission groomer, or 10 if you do the work. That is roughly one every two to five weeks.

The admin line is the larger cost. A person must read every cat request ([why](cat-intake-and-risk-screening.md)), and leaving that time out would flatter the result.

## Check the capacity

Forty cats at two visits is 80 a year. Adding 72 makes 152, or about 3.2 cats a week. Two weekly slots hold 96 a year. You need a third and usually a fourth slot, so the plan works only if those hours are empty now.

**If the hours are already sold to dogs:** the 02 model leaves a commission shop $168 on a six-dog day and $181 on a four-cat day. That is only about $3 more per cat. Seventy-two visits add about $230, against $1,080 of cost: **a loss of about $850**. The per-hour version is in [cat hour versus dog hour](cat-hour-versus-dog-hour.md). Raise prices first ([levers ranked](../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md)).

## How sensitive is it?

Commission-groomer case, empty hours available:

| Scenario | Extra visits | Net a year |
|---|---|---|
| Only the rebooking gain happens | 20 | about -$180 |
| Half of every gain | 36 | about $540 |
| Base case | 72 | about $2,150 |
| Base case, plus a $109-a-month AI phone agent bought just for cats | 72 | about $850 |

The last row is the common mistake. At about four lost cat calls a month, a phone agent cannot be justified on cats alone. If you already have one for dogs, teaching it about cats costs nothing extra ([missed-call economics](../ai-receptionist-and-phone/missed-call-economics.md)).

## Gains not counted

- **Fewer wasted slots.** If better intake turns one stopped or refused cat a month at a $40 minimum into a completed $122.50 visit half the time, that is 6 x $82.50 = $495 of sales, of which a commission shop keeps roughly 40%. Do not chase this number: a stopped groom is the correct outcome when the cat has had enough, and nobody should be paid or praised for finishing.
- **Repricing from the duration log.** $25 more on 100 long-hair baths is $2,500 of sales, about $1,025 kept in a commission shop, but it depends on having that volume ([example](cat-booking-and-pricing.md)).
- **Dog clients retained** because one shop looks after both animals. Real, but I cannot put a number on it.

## By business type

| Type | What pays | What does not |
|---|---|---|
| Home-based solo | Dog-client list and rebooking; you keep about $114 a cat | A paid phone agent |
| Mobile | Multi-cat homes and tight areas, with a trip fee | Single short-hair baths across town |
| Mixed salon | Filling two to four quiet slots | Displacing full-price dogs |
| Multi-location | One cat site, with bots at the others sending cats there | Offering cats everywhere without trained staff |

## Measure it for 90 days

Record the first four weeks before changing anything.

| Metric | How | Act when |
|---|---|---|
| Cat requests | Count forms, calls, messages | Fewer than 5 a month: work on [marketing](cat-marketing-and-search.md) |
| Request to completed visit | Visits / requests | Under half: read the lost ones |
| Reply time by a person | Request to human reply | Over one working day: fix first |
| Cats rebooked at pickup | Rebooked / completed | Under 60% (my starting goal, unsourced) |
| Revenue per cat table hour | Price / actual time | Under $90 |
| Stopped grooms, bites | Count and discuss | **Never a target to push down through pressure** |

A rise in cat visits is not proof that AI caused it. Tag each booking with its source (dog-client text, rebooking text, answered enquiry) and credit only those.

## When to skip it

- Nobody on staff is trained and willing.
- You have no quiet time or room.
- You get fewer than two cat requests a month and few dog clients say they have a cat.
- Your insurer does not cover cats. Ask in writing.

## How a groomer makes money with this

1. Count your empty hours. Offer only those to cats, as [one block](quiet-cat-block.md).
2. Ask dog clients the cat question and book the first eight. Text it only to clients who agreed to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name and STOP line); ask the rest at pickup.
3. Set the cat rebooking interval. Its texts go only to the same opted-in clients.
4. Teach your existing phone agent or website about cats; do not buy a new one.
5. After 90 days, compare tagged visits with the 24-visit yearly break-even. On pace means about 6 by then. Below that, keep the free parts and drop the rest.
