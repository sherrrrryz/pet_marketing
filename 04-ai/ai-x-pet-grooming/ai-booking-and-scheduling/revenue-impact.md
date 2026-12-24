---
title: Revenue impact — worked dollar math for booking and scheduling improvements
domain: ai
type: ai-booking-and-scheduling
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, capacity-math.md, metrics.md, by-business-type.md, playbook.md, tools-and-vendors.md, ../../cost-and-roi/roi-formulas.md, ../../cost-and-roi/payback-ranking-of-use-cases.md, ../no-show-prediction-and-prevention/no-show-economics.md, ../mobile-route-optimization/drive-time-economics.md, ../ai-dynamic-pricing-and-quoting/_overview.md, ../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact

What the levers in this folder are worth, with the arithmetic shown so you can substitute your own figures. Every input below is an assumption unless a source is linked; the improvement sizes are unsourced estimates meant to be conservative. No published study quantifies these effects for grooming businesses (none found, Dec 2026); vendor claims exist and are flagged as such.

## The rule that governs all of it

**Scheduling gains only turn into money if you have demand to fill the recovered time.** If you are booked a week or more ahead or keep a waiting list, a recovered slot sells. If your calendar has open slots most days, recovered minutes are worth nothing until marketing and rebooking fill them. Check which situation you are in before using these numbers.

## Base case: a three-groomer salon

Assumptions:
- 3 groomers and 1 bather, 5 days a week, 50 weeks = 250 days
- 5.5 dogs per groomer per day = 16.5 dogs a day; average ticket $80
- Annual service revenue: 16.5 x $80 x 250 = **$330,000**
- Groomers on 50% commission; supplies and card fees about 7% of revenue
- Shop contribution on an extra dog: $80 − $40 commission − $5.60 = **$34.40**
- Booked 10+ days ahead (demand exists)

| Lever | Assumed change | Extra dogs / year | Extra revenue | Shop contribution |
|---|---|---|---|---|
| Duration table replaces flat slots | +0.5 dog per groomer per day | 375 | $30,000 | $12,900 |
| Pooled buffers replace per-appointment padding | +0.25 dog per groomer per day | 188 | $15,000 | $6,450 |
| Gap fill rate from 20% to 60% (1.3 gaps a day) | +0.52 dogs a day | 130 | $10,400 | $4,470 |
| Matching by speed fit | +10 min per groomer per day → about 1 small bath per groomer per week at $50 | 150 | $7,500 | $3,225 |
| After-hours and Google booking (not in the total) | +4 new clients a month, 2.8 visits each in year one | 134 visits | $10,750 | $4,620 |
| **Total of the four capacity levers (if all achieved)** | | **about 840** | **about $62,900** | **about $27,000** |

Checks: 0.5 x 3 x 250 = 375. 0.25 x 3 x 250 = 187.5. Gaps: 1.3 x 250 = 325; 40 points more filled = 130. Matching: 3 groomers x 50 weeks = 150 baths; contribution $50 − $25 − $3.50 = $21.50 x 150 = $3,225. New clients: 1 first visit + 60% who return x 6 more visits x half a year on average = 2.8; 4 x 12 x 2.8 = 134.

The booking channel is left out of the total because this shop is full: new clients would sit in the slots the first four levers open, so counting both counts the same dog twice. The line applies on its own to a shop with open slots.

The four capacity levers overlap too: you cannot add a dog from better durations and another from buffers into the same recovered half hour. A planning figure for the first year (my assumption) is **half the total: about $31,000 in revenue and $13,500 in shop contribution**, plus groomers earning about $15,700 more in commission between them — which is a retention benefit in a tight labor market.

**Cost side:**
- AI assistant: $20/month = $240/year ([prices](https://www.notebookcheck.net/ChatGPT-vs-Gemini-What-AI-subscriptions-cost-now.1439605.0.html))
- Software tier with waitlist and Reserve with Google, if upgrading from MoeGo salon Basic ($79) to Growth ($149): +$70/month = $840/year ([MoeGo pricing](https://www.moego.pet/pricing?companyType=1))
- Owner time: about 8 hours setup + 2 hours a month = 32 hours in year one; at $50/hour, $1,600
- Team time for the three-week log: negligible
- **Total about $2,700**, of which $1,080 is cash. On $13,500 of contribution that is about two and a half months, counted from when the gains arrive, not from the day you start the log.

## Mobile van (owner-operator)

Assumptions: 4.2 stops a day average, $115 ticket, 230 days = $111,090 a year. Owner keeps the margin after fuel and supplies (about 12%), so an extra stop contributes about $101.

| Lever | Change | Extra revenue | Contribution |
|---|---|---|---|
| Honest durations + arrival windows: a 5th stop on 2 more days a week | +92 stops | $10,580 | $9,300 |
| In-zone standby fills 50% of 1 cancellation a week | +23 stops | $2,645 | $2,330 |
| Weight and behavior rules prevent 1 failed or marathon stop a month | +12 stops recovered | $1,380 | $1,210 |
| **Total** | | **about $14,600** | **about $12,800** |

The larger mobile lever, routing, is separate: see [drive-time economics](../mobile-route-optimization/drive-time-economics.md). Cost: MoeGo mobile Growth $99/month per van if not already on it ([MoeGo pricing](https://www.moego.pet/pricing)), plus the assistant.

## Home-based solo groomer

Assumptions: 3.5 dogs a day, $75 ticket, 4 days a week, 48 weeks = 192 days = $50,400.

Capacity is fixed by one pair of hands, so the money is in mix, price and time returned:

| Lever | Change | Annual effect |
|---|---|---|
| Revenue-per-minute pricing on long dogs (20% of dogs, +$15 each) | 134 dogs x $15 | +$2,010 |
| Acceptance rules avoid one 3-hour under-priced dog every two weeks, replaced by two baths | 24 x ($100 − $75) | +$600 |
| Standby list fills 60% of 1 cancellation every two weeks | 14 dogs x about $70 kept | +$980 |
| Booking rules remove about 30 min a day of phone and text back-and-forth | 96 hours a year | Time; or one extra nail/tidy a day at $20 = +$3,840 |
| **Total** | | **about $3,600 to $7,400** |

The first line assumes no client leaves over $15. On $50,400 the total is 7-15%, mostly margin since there is no commission to pay, but before paying yourself for the extra dogs. Cost: $240 for the assistant and possibly a paid scheduler tier.

## Multi-location (8 shops, 4 groomers each)

Using only the first lever at half strength: 32 groomers x 0.25 extra dogs a day x 250 days x $80 = **$160,000** in revenue; at $34.40 contribution, about $68,800. The larger prize is variance: if the weakest three locations reach the group's median revenue per groomer hour, the gain may exceed the average-improvement figure; measure your own spread in [metrics.md](metrics.md). Budget real management time: a scheduling owner at 4 hours a week is about $10,000 a year.

## Sensitivity: what moves the answer most

| If this changes | Effect on the salon base case |
|---|---|
| Ticket $65 instead of $80 | All revenue figures x 0.81 |
| Ticket $95 | x 1.19 |
| Commission 40% instead of 50% | Contribution per extra dog rises from $34.40 to $42.40 (+23%) |
| Hourly-paid groomers with slack in the day | Contribution per extra dog is nearly the whole ticket less supplies, about $74 |
| Not booked ahead (demand-limited) | Capacity levers are worth about zero until demand grows; only the booking-channel line applies |
| Gain achieved by running late instead of real accuracy | Shows up as overtime, turnover and reviews; not a gain |

## How to read vendor numbers

MoeGo's marketing states that 20-30% of appointments are lost to no-shows and cancellations, that two missed appointments a day at $80 cost $4,800 a month, and that filling one or two more slots a day adds 10-20% revenue, with no source given ([MoeGo](https://www.moego.pet/grooming-software-fill-slots)). Sanity check against the base case: two slots a day on 16.5 is 12%, so the 10-20% claim is arithmetically possible for a shop that is leaving two sellable slots empty daily and has the demand to fill them. Whether that is you is exactly what the gap log tells you. Treat every vendor percentage as a hypothesis to test against your own log; guidance on reading such claims is in [case studies](../../case-studies/vendor-claimed-results-and-how-to-read-them.md).

## Payback ranking of the levers

1. **Duration table** — nearly free, largest capacity gain.
2. **Google booking link / Book button** — free or already in plan; acquisition.
3. **Standby list and fill routine** — free; needs daily discipline.
4. **Pooled buffers** — free; needs a calibrated duration table first.
5. **Request-mode intake for new clients** — free; prevents costly days.
6. **Matching analysis** — small gain; larger safety and retention value.
7. **Software upgrade for "AI scheduling"** — only when your current system cannot hold the rules.

How this compares with other AI uses for a groomer (phone agents, rebooking, reviews) is in [payback ranking of use cases](../../cost-and-roi/payback-ranking-of-use-cases.md).

## Your own estimate in five lines

```
A. Recovered sellable slots per groomer per day (from your time log): ___
B. Groomers x working days per year:                                 ___
C. Average ticket for the dogs that would fill them:                $___
D. Your share after commission, supplies, fees (%):                  ___
E. Share you can actually sell (1.0 if booked out, less if not):     ___

Annual revenue gain      = A x B x C x E
Annual contribution gain = A x B x C x D x E
```

## How a groomer makes money with this

- **Confirm you are demand-rich first.** Booked a week ahead or more: work this folder. Not: sell first.
- **Start with the three free levers** (duration table, Google link, standby list). For a three-groomer salon the duration table and standby list account for most of the $31,000 first-year revenue gain, about $13,500 of it kept, at a cost under $3,000. The Google link matters when you have open slots.
- **Count the gain in contribution, not revenue**, and share the upside: on commission, your groomers earn more from every recovered slot — say so when you introduce the time log.
- **Fill in the five-line estimate with your own log** before paying for any upgrade, and hold vendors' percentages to the same arithmetic.
- **Re-check after 90 days** with [metrics.md](metrics.md): revenue per paid hour up, late-day rate not up.
