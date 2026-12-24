---
title: AI ROI formulas for a grooming business (with the capacity gate)
domain: ai
type: cost-and-roi
angle: roi-formulas
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, cost-inventory.md, worked-examples-by-business-type.md, payback-ranking-of-use-cases.md, hidden-costs.md, measurement-plan.md, ../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md, ../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI ROI formulas for a grooming business

This file is the fundamentals of the folder: five formulas, the inputs to plug in, and the two corrections (capacity and incrementality) that most vendor ROI calculators leave out. Worked cases are in [worked-examples-by-business-type.md](worked-examples-by-business-type.md).

## The baseline numbers used across this folder

These come from the P&L models in [02-pet-grooming/unit-economics](../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md), which are that domain's modelling assumptions. Replace them with your own.

| Input | 3-groomer salon | Mobile van, owner-operator | Home-based solo |
|---|---|---|---|
| Average ticket | $80 | $125 | $75 |
| Dogs per day | 18 (6 per groomer) | 5 | 5 |
| Working days a year | 240 | 240 | 230 |
| Revenue | $360,000 a year ($30,000 a month) | $150,000 ($12,500 a month) | $86,250 ($7,190 a month) |
| Contribution per extra dog | $34 (after 45% commission, burden, supplies, card fee) | $109 | $70 |
| First-year value of a new client | $156 | $501 | $322 |
| Lifetime value of a new client | $603 | $1,940 | $1,246 |

The client values use the two-stage formula in [clv-calculation.md](../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md) with its inputs: 60% of new clients come back, regulars visit 7 times a year, 75% annual retention. The $603 salon figure is that file's own result. The mobile and home figures are my application of the same formula to their contribution per dog (unsourced estimates). First-year value is contribution on visit one plus 60% × 6 more visits.

Some files use other inputs ("$110 a groom, 6 dogs a day"). The math works the same way; only the inputs move.

## Formula 1: monthly net gain

```
Net gain = (extra dogs × contribution per dog)
         + (hours saved × value of an hour)
         + (costs removed)
         − (subscription + usage fees + your monitoring hours × value of an hour
            + one-time setup cost ÷ 12)
```

Every AI purchase fits this line. Three of the terms need care.

**Extra dogs.** Count dogs that would not have been groomed without the tool. See the two corrections below.

**Value of an hour.** Pick one of three, honestly:

| What happens to the saved hour | Value to use |
|---|---|
| Nothing changes: you still work the same day | $0 in cash. Count it as quality of life, and do not put it in the ROI |
| It replaces paid admin or front-desk time | About $20: the BLS median receptionist wage was $18.27 an hour in May 2025 ([BLS](https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm)), plus roughly 12% payroll burden |
| It becomes a groomed dog | The contribution per dog above. A solo groomer needs about 1.5 saved hours in one block, on the same day, to fit one more dog (unsourced estimate) |

Most AI time savings arrive as scattered ten-minute pieces in the evening. Scattered minutes do not become dogs. Value them at $0, and use $20 only when paid hours really leave the payroll. (Hours the tool *costs* you still go in at $20: that keeps the estimate cautious.)

**Setup cost.** Hours you spend configuring, at $20 an hour, plus any setup fee. Spread over 12 months because most tools are replaced or re-configured within a year (unsourced estimate).

## Formula 2: ROI and payback

```
Monthly ROI      = net gain ÷ total monthly cost
Payback (months) = one-time cost ÷ monthly net gain before the setup share
```

Formula 1 already takes off one twelfth of the setup cost each month. Add that twelfth back before you work out payback, or you count setup twice.

A rule that fits small shops: buy only when the expected payback is under 3 months and the tool can be cancelled monthly. An annual contract needs a payback under 1 month in a paid pilot first (see [playbook.md](playbook.md)).

## Formula 3: break-even units

The fastest check. How many extra dogs a month, or new clients a month, pay for the tool?

```
Break-even dogs    = monthly cost ÷ contribution per dog
Break-even clients = monthly cost ÷ first-year value of a new client
```

| Monthly cost | Typical tool | Salon dogs ($34) | Mobile dogs ($109) | Home dogs ($70) |
|---|---|---|---|---|
| $20 | One AI chat subscription | 0.6 | 0.2 | 0.3 |
| $50 | Phone line plus automation plan | 1.5 | 0.5 | 0.7 |
| $129 | Mid-tier AI receptionist | 3.8 | 1.2 | 1.8 |
| $399 | All-in-one messaging platform (example quote; Podium and Birdeye publish no price) | 11.7 | 3.7 | 5.7 |
| $599 | All-in-one platform, higher tier | 17.6 | 5.5 | 8.6 |

Read it this way: a $399 platform has to put about 12 extra dogs a month on a salon's tables, every month, before it earns a cent. A $20 chat subscription has to remove one paid hour, or help win one extra dog.

In new-client terms, a $129 receptionist breaks even at 0.8 new salon clients a month, 0.3 for a van, 0.4 for a home groomer.

## Correction 1: the capacity gate

A grooming business sells hands-on hours. If the book is full, a tool that brings more enquiries produces **zero** extra dogs.

Before you credit any lead-capture tool, answer one question: how many open slots did you have in the last four weeks?

| Your book | What a lead-capture tool is worth | What to buy instead |
|---|---|---|
| Open slots most days | Full value: extra dogs × contribution | Lead capture, text-back, review requests |
| Full 2-3 weeks out, some cancellations | Only the cancellations it refills, plus a better client mix | Waitlist and cancellation-fill automation |
| Full 4+ weeks, waitlist | Near zero for new dogs | Use AI to raise price, cut admin time, reduce no-shows |

For a full book the money is in price. A 5% rise is worth $10,759 a year to the model salon and a 10% rise $14,630 to the van ([levers ranked](../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md)). AI's job there is drafting the announcement and analysing the price list, which costs $20 a month.

```
Usable extra dogs = MIN(extra bookings the tool creates, open slots)
```

## Correction 2: incrementality

Not every booking a tool touches is a booking the tool caused. A caller who reaches the AI receptionist might have left a voicemail and booked anyway. In a 2025 CallRail survey of 1,000 US consumers, 42% said they leave a voicemail when a business does not answer and 21% said they immediately call another business ([CallRail](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever)). Those are stated intentions, not measured behaviour.

```
Incremental bookings = bookings the tool handled × incrementality factor
```

| Use case | Starting factor (unsourced estimates) | Why |
|---|---|---|
| AI answers a call you would have missed, new client | 50% | Half would have called back or left a message |
| AI answers a call from an existing client | 10% | Regulars almost always reach you eventually |
| Winback text to clients lapsed 6+ months | 80% | Few return on their own |
| Rebooking reminder to an active regular | 30% | Most rebook anyway, a little later |
| Add-on suggestion at booking | 70% | Rarely requested unprompted |

Replace these with your own numbers from a holdout test ([measurement-plan.md](measurement-plan.md)).

## Formula 4: full expected value

```
Expected monthly gain =
    MIN(handled bookings × incrementality, open slots) × value per booking
  + paid admin hours actually removed × $20
  + costs removed
  − total monthly cost (see hidden-costs.md)
  − expected error cost
```

**Value per booking.** Use contribution per dog ($34 / $109 / $70) for a one-off fill such as a cancellation slot. Use first-year client value ($156 / $501 / $322) for a new client, and lifetime value only when comparing against other acquisition channels in [cac-and-payback.md](../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md).

**Expected error cost.** Probability of a costly mistake × its cost. Examples: the AI quotes $60 for a matted doodle you would price at $140 and you honour it (one a month = $80); a marketing text goes to people who never opted in (statutory damages start at $500 a message, see [tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md)). For well-supervised tools use $10 to $30 a month; for anything that sends messages unsupervised, read [cost-of-getting-it-wrong.md](../risks-and-compliance/cost-of-getting-it-wrong.md) first.

## Formula 5: compare against the non-AI alternative

The right comparison is never "AI versus nothing". It is AI versus the cheapest thing that solves the same problem.

| Problem | Non-AI fix | AI fix | Compare on |
|---|---|---|---|
| Missed calls | Voicemail greeting that says "text this number", or a plain auto-text | AI receptionist | Extra bookings above the auto-text |
| No-shows | Reminders and card on file in your grooming software | Prediction or AI reminder agent | Points of no-show rate below what reminders already achieve |
| Slow replies | Saved replies on your phone | AI chat agent | Reply time and bookings above saved replies |
| Writing posts | Writing them yourself | Chat subscription | Hours |

```
AI's true gain = result with AI − result with the cheapest non-AI fix
```

This one line removes most of the inflated ROI in vendor case studies, because the vendor compares against a shop with no system at all.

## A spreadsheet you can build in ten minutes

| Cell | Label | Example (salon, AI receptionist) |
|---|---|---|
| B1 | Monthly subscription | 129 |
| B2 | Usage and overage | 0 |
| B3 | Monitoring hours a month | 2 |
| B4 | Value of an hour | 20 |
| B5 | Setup hours (one-time) | 8 |
| B6 | Bookings the tool handled | 16 |
| B7 | Incrementality factor | 0.5 |
| B8 | Open slots that month | 40 |
| B9 | Value per booking | 156 |
| B10 | Paid admin hours actually removed | 0 |
| B11 | Expected error cost | 20 |
| B12 | Total monthly cost | `=B1+B2+B3*B4+B5*B4/12` → 182 |
| B13 | Gross gain | `=MIN(B6*B7,B8)*B9+B10*B4` → 1,248 |
| B14 | Net gain | `=B13-B12-B11` → 1,046 |
| B15 | ROI multiple | `=B14/(B12+B11)` → 5.2 |
| B16 | Break-even new clients | `=(B12+B11)/B9` → 1.3 |

The example is illustrative: it values all eight incremental bookings as new clients at first-year value, which is generous. Halve B6 and the net gain is still $422. Set B8 to zero (a full book) and the tool loses $202 a month. That swing is the reason to measure before committing.

## How a groomer makes money with this

1. Write down your own contribution per dog: ticket minus groomer pay on that dog, supplies and card fee. Everything else follows from it.
2. Run Formula 3 on every AI bill you already pay. Cancel anything that needs more extra dogs than you have open slots.
3. Apply the capacity gate before buying any lead tool. With a full book, spend $20 a month on a chat assistant and put the effort into a price rise, with 30 to 60 days' notice.
4. Multiply every vendor "bookings recovered" figure by an incrementality factor of 0.5 until your own holdout test says otherwise.
5. Compare against the cheapest non-AI fix. If a free auto-text gets 70% of the result, the AI is only worth the other 30%.
6. Build the sixteen-cell sheet once and reuse it for every tool decision this year.
