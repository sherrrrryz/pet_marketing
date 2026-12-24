---
title: Tipping Prompts on the Checkout Screen
domain: marketing
type: payments-checkout-tipping
angle: tipping-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [tip-law-and-tax.md, scripts-and-templates.md, ../../02-pet-grooming/staffing-compensation/tips-handling.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tipping prompts

Clients pay the tips; the shop pays only card fees and employer payroll tax on them. Tips raise what your groomers earn, which affects whether they stay. Set the screen on purpose instead of accepting the software default. Payroll and pooling rules: [tips handling](../../02-pet-grooming/staffing-compensation/tips-handling.md).

## What grooming data shows

MoeGo, a grooming software vendor, [reports from its platform](https://www.moego.pet/blog/the-state-of-tipping-in-pet-care) (7.9 million+ appointments, article dated November 2025, date range not stated):

- Average tip on a full groom: $10.17.
- With its suggested-tip feature on grooming appointments, average tip rose from $9.96 to $12.01 and average tip rate from 10.82% to 16.66%.

Caveats: the vendor sells that feature, and the article does not say how the comparison groups were built. The two groups also imply different average bills (about $92 and $72). Treat it as a reason to test, not a promise.

## What general research shows

- **Higher presets raise the average and lose some tippers.** A study of New York taxi rides found that higher suggestions raised tips by about $0.27 to $0.30, over 10% of the average tip at that fare, while the share leaving no card tip rose by 1.7 percentage points (2.8 points in a second comparison) ([Haggag and Paci, 2014](https://www.kareemhaggag.com/f/Default_Tips.pdf)).
- **People stop using the buttons when they climb.** In a later taxi study, changing the menu lifted tips from 17.45% to 18.84% of the fare, but the share choosing a preset fell from 58% to 47%. The share leaving no tip did not change in this study ([Donkor working paper](https://fass.nus.edu.sg/ecs/wp-content/uploads/sites/4/2023/04/The-Economic-Value-of-Norm-Conformity-and-Menu-Opt-Out-Costs-Dr-Kwabena-Donkor.pdf)).
- **Many clients dislike being prompted.** [Pew, August 2023](https://www.pewresearch.org/2023/11/09/how-americans-see-recent-developments-in-tipping/): 40% of US adults opposed suggested amounts, 24% favored them and 32% were neutral. Opposition was highest at 65 and older (47%). Automatic service charges were opposed by 72%.
- **Personal care is a tipped habit.** In the same survey, 78% of people who get haircuts said they [usually tip](https://www.pewresearch.org/2023/11/09/services-americans-do-and-dont-tip-for-and-how-much/) (by search excerpt). Grooming was not asked about in what was read.

Taxi riders rarely meet the same driver again. In a random test at a US laundry app with repeat customers, higher suggestions did not change how often people came back, though a second look found slightly lower ratings. Nobody has tested it face to face in grooming, so start with gentle buttons and count.

## A sensible setup

| Ticket | Suggested buttons (starting point, unsourced) | What the client sees |
|---|---|---|
| Under $25 (nail trim, add-on only) | $3 / $5 / $8 | Whole dollars |
| $85 groom | 15% / 20% / 25% | $12.75 / $17.00 / $21.25 |
| $170 two-dog or large-dog visit | 15% / 20% / 25% | $25.50 / $34.00 / $42.50 |

- Always include **Custom** and **No tip**, both as visible as the others.
- Avoid a top-heavy set such as 25/30/35: one of the two studies above found fewer people tipping, and some clients feel pushed.
- If your average is near 11%, the vendor's figure without prompts, try **10 / 15 / 20** first. A lowest button close to what people already give keeps them on the buttons.
- On tickets above about $150, check the dollar amounts. A $42.50 button can look like a mistake; dollar presets may feel fairer.

## Settings, step by step

**Square** ([help page](https://squareup.com/help/us/en/article/8631-set-up-and-customize-tipping); menus change):

1. Point of Sale app: Settings > Checkout > Tipping > turn on Collect Tips.
2. Choose Smart Tip Amounts or Set Percentage Amounts. Smart shows No Tip, $1, $2, $3 under $10, and No Tip, 15%, 20%, 25% from $10 up.
3. **Watch the $10 switch.** A $15 nail trim gets percentage buttons of $2.25, $3.00 and $3.75 under Smart.
4. Turn on Allow Custom Amounts.
5. Run a $1 test sale on each device and refund it.

**Any other system,** set or ask about these eight:

| Setting | Choose | Why |
|---|---|---|
| Presets | Three, middle one your real target | Few choices, quick decision |
| Custom amount | On | People with their own rule |
| No tip | Same size and color as the rest | A tip must be voluntary |
| Pre-selected tip | None | Avoids accidental tips and disputes |
| Tip base | Before tax and before retail | Nobody expects to tip on shampoo |
| Assigned to | The groomer on the ticket | Payroll and tax records |
| Low-ticket rule | Dollar buttons under $25 | Percentages look silly on $15 |
| Payment links | Tip choice on, after the service | Never on deposits |

**In Quebec,** since May 7, 2025, any merchant that suggests a tip may show only the suggested amounts and a box for the client's own amount, worked out before tax and all equally visible ([consumer protection office](https://www.opc.gouv.qc.ca/en/consumer/topic/price-discount/tips/)). The page does not mention a No tip button. Ask the office before you add one, and always let the client skip.

**Screen message** (if allowed): "Tips are optional and go to your groomer." Use it only if it is true.

## Etiquette at the screen

- Step back while they choose, but keep the machine in sight. Never let a client carry it or type a card number.
- Never comment on the choice, and never treat the dog or next visit differently because of it.
- Say whose tip it is: "All of it goes to Jess, who did Milo today." Say that only if true.
- Label the screen clearly; a tip must be voluntary.
- No pre-selected amount that the client must notice and remove.

## Multiple people, one dog

Decide the split between groomer and bather before the client is asked, and write it down. In the US, managers, supervisors and owners who hold 20% or more and actively manage may take nothing from a tip pool. They keep only tips for dogs they groomed alone ([tip law and tax](tip-law-and-tax.md)).

## Remote pay

Send the tip choice inside the payment link after the dog is finished, not in a deposit request before the service.

## Test

Run the new buttons for 4-6 weeks. Compare **tip rate** (tips / service revenue) and **share of tickets with any tip** with the previous weeks. Keep the change only if the first rises without the second falling much. Watch reviews for complaints.

**Worked decision (hypothetical, 200 grooms at $85 in each period):**

| | Before (no buttons) | After (15/20/25) |
|---|---|---|
| Tickets with a tip | 140 (70%) | 134 (67%) |
| Average tip when given | $13.00 | $16.00 |
| Total tips | $1,820 | $2,144 |
| Tip rate on $17,000 | 10.7% | 12.6% |

Keep it: tips rise $324 and only 6 fewer tickets carry one. If tipped tickets had dropped to 110 at $16.00, the total would be $1,760, lower than before. Go back to gentler buttons. Skip December when comparing, since holiday tips distort it.

## Dollar effect (hypothetical)

A groomer doing 120 grooms a month at $85 whose tip rate moves from 12% to 15% earns $306 more a month, about $3,700 a year, and it costs the owner about $31 a month: a 2.6% card fee ($8) plus 7.65% employer payroll tax on an employee's tips ($23).

## How a groomer makes money with this

- Check what your screen suggests today.
- Set ticket-based buttons with a clear No tip option.
- Tell staff where every dollar goes.
- Use higher tips in recruiting only if you can show your own averages.
