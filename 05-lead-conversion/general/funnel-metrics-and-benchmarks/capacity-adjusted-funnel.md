---
title: The capacity-adjusted funnel — targets when the book is full versus half empty
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: capacity-adjusted-funnel
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [revenue-impact.md, scorecard-template.md, metric-definitions.md, standard-assumptions.md, seasonality-and-baselines.md, ../waitlists-and-full-book/capacity-signals-to-raise-price.md, ../waitlists-and-full-book/waitlist-playbook.md, ../lead-qualification-and-bad-fit/qualification-criteria.md, ../lead-tracking-crm-pipeline/reason-codes-and-dispositions.md, ../first-time-offers-and-risk-reversal/when-not-to-discount.md, ../../pet-industry-specifics/groomer-dollar-math/fundamentals.md, ../../../02-pet-grooming/capacity-scheduling/_overview.md]
builds_on: []
sourcing: model-knowledge
last_updated: 2026-12-24
---

# The capacity-adjusted funnel

Every benchmark in this type assumes that a converted lead can be served. When that is true, a higher booking rate is more money. When the calendar is full, the same booking rate produces a longer wait, not more revenue, and several metrics start to mean something different. [revenue-impact.md](revenue-impact.md) has a short capacity check; the Layer 2 [dollar-math fundamentals](../../pet-industry-specifics/groomer-dollar-math/fundamentals.md) has the capacity caveat for lead value. This file owns the full version: how to tell which state you are in, what each metric means in each state, and what the targets become.

There is no published research on this for appointment businesses. The states, thresholds and targets below are reasoning from arithmetic and are `(unsourced estimate)` throughout.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Step 1: find your state

Two numbers, both read off the calendar on Monday morning.

- **Fill**: booked service slots ÷ available service slots for the next 14 days.
- **New-client lead time**: days until the first slot you could offer a new client who is flexible on time of day.

| State | Fill, next 14 days | New-client lead time | What limits revenue |
|---|---|---|---|
| A. Half empty | Under 70% | 0–3 days | Demand: not enough leads or not enough of them booking |
| B. Filling | 70–90% | 4–10 days | Both; awkward slots are what is left |
| C. Full with turnover | Over 90% | 11–21 days | Capacity; new clients only replace those who leave |
| D. Waitlist | About 100% | Over 3 weeks, or closed to new clients | Capacity and price |

Measure per groomer and per location as well as overall. A salon can be state D on Saturdays and state A on Tuesday afternoons, and a three-groomer shop often has one full book and one empty one. Capacity arithmetic for grooming is in [02 capacity and scheduling](../../../02-pet-grooming/capacity-scheduling/_overview.md).

## Step 2: what a converted lead is worth in each state

Using the canonical salon figures from [standard-assumptions.md](standard-assumptions.md): ticket $85, year-one revenue per new client $366, contribution margin 42%.

| State | Value of one more kept new client | Why |
|---|---|---|
| A | Full: $366 year-one revenue, about $154 margin | The slot would otherwise be empty, and an empty slot is gone for good |
| B | Full, if they take an off-peak slot; less if they take a slot a regular would have used | Steer new clients to the slots you cannot fill |
| C | Full up to the replacement rate; beyond it, only the gain from swapping a weaker client or slot for a better one | See replacement math below |
| D | Close to zero at the current price. The value is in what the queue lets you do: raise price, tighten fit, add capacity | [capacity-signals-to-raise-price](../waitlists-and-full-book/capacity-signals-to-raise-price.md) |

### Replacement math

A solo groomer at 4 dogs a day, 5 days a week has about 86 slots a month. Regulars on a 7-visit year use 0.58 slots a month each, so the book is full at about 148 regulars (figures from the Layer 2 fundamentals file).

- At 80% annual retention, 148 × 0.20 = about 30 regulars leave a year, 2.5 a month.
- If 55% of first-timers become regulars, replacing 2.5 takes 2.5 ÷ 0.55 = 4.5 kept first visits a month.
- At a 41% lead-to-kept rate, that is 4.5 ÷ 0.41 = about **11 leads a month**.

That is the number this groomer needs. If 20 arrive, nine are surplus at the current price. Converting them harder adds nothing; they support a price rise. **When to raise:** new clients have waited more than three weeks for two months running, not counting the holiday and spring rushes. A $5 increase across 148 regulars × 7 visits is $5,180 a year, and the surplus leads can replace anyone who leaves over it.

## Step 3: read each metric by state

| Metric | Half empty (A) | Full (C, D) |
|---|---|---|
| **Lead volume** | The first number to raise. Every lead has a slot waiting | More leads are a cost (time to answer, people to turn away) unless you use them to raise price or choose better-fit clients |
| **Answer rate, response time** | Each missed lead costs the full value. Target 90% answered, replies within 5 minutes | Still answer: an ignored caller becomes a bad review. But a text-back and a same-day reply are enough, and the dollar cost of a miss is small |
| **Booking rate on qualified leads** | The main target. Below 50% is a handling problem | Falls as lead time grows, because "no suitable time" losses rise. A falling rate is not evidence of worse phone handling |
| **Lost-reason mix** | L1 (no response) and L2 (quiet after quote) dominate: fix reach and follow-up | L4 (no suitable time) and N2 (waitlist) dominate: that is the capacity signal itself. Codes: [reason-codes-and-dispositions](../lead-tracking-crm-pipeline/reason-codes-and-dispositions.md) |
| **Show rate** | A no-show slot is lost contribution, about $36 on an $85 ticket | A no-show also cost you the person you turned away for that slot. Deposits and a backfill list are justified earlier |
| **Cost per kept appointment** | Stay well under year-one margin per new client (about $154 only breaks even), and set a spending limit first | Any spend on new-client ads is hard to justify. Cut it and watch whether lead time shortens |
| **First-visit offers** | Acceptable for named empty slots | Never. See [when-not-to-discount](../first-time-offers-and-risk-reversal/when-not-to-discount.md) |
| **Qualification** | Accept "fit with conditions" | Tighten: decline poor-fit work you would have taken in state A ([qualification-criteria](../lead-qualification-and-bad-fit/qualification-criteria.md)) |
| **Rebook rate at first visit** | Push for everyone | Push for the clients you want; it decides who fills the book next year |

## Step 4: targets by state

| | A. Half empty | B. Filling | C. Full with turnover | D. Waitlist |
|---|---|---|---|---|
| Primary number | Kept new clients per week | Fill of off-peak slots | Revenue per service hour | Price, and length of queue |
| Lead-to-kept target | 40%+ | 40%+, with new clients steered off-peak | Whatever fills the replacement need | Not a target |
| Booking rate, read as | Raw rate | Raw rate | Rate excluding L4 and N2 | Waitlist join rate |
| Response time | 5 minutes | 5 minutes | Same day | Same day, with an honest wait time |
| New-client ad spend | Well under year-one margin per client, with a set limit | Only for off-peak offers | Pause | Zero |
| Price action | Hold | Hold; remove discounts | Hold; get the new price ready | Raise once the three-week wait has lasted two months, new clients first |
| Waitlist | Not needed | Cancellation list for peak slots | Yes | Yes, with a cap |

"Revenue per service hour" is the scorecard number that replaces conversion when you are full: total service revenue ÷ hours worked. It rises when price rises, when better-fit work replaces slow or under-priced work, and when no-shows fall.

## Three common misreadings

**1. "Our booking rate dropped, so retrain the front desk."** A salon's booking rate on qualified leads falls from 62% to 45% over the autumn. Lead time over the same months went from 5 days to 18. Of 60 leads, 27 booked and 12 were lost to L4. Excluding those: 27 ÷ 48 = 56%. Handling slipped a little; most of the drop is capacity. The fix is a waitlist and perhaps more hours, not a script.

**2. "Our rates are excellent, so the funnel is fine."** A half-empty shop books 70% of leads and 95% show. It gets 25 leads a month. With 146 empty slots a month, the constraint is volume. Too few leads is not a conversion problem. Reactivate lapsed clients and get more inquiries: [first clients and filling the book](../../../07-community-insights/first-clients-and-filling-the-book/_overview.md) (what groomers say worked), [local SEO and Google Business Profile](../../../01-marketing/local-seo-google-business-profile/_overview.md), [referrals](../../../01-marketing/referrals-word-of-mouth/_overview.md) and [the first 100 clients](../../../03-pet-marketing/launch-and-grand-opening/first-100-clients.md).

**3. "The ads pay back, so keep them on."** A full shop spends $600 a month for 12 new clients. The payback arithmetic in [cost-per-booked-appointment.md](cost-per-booked-appointment.md) looks fine, but those clients took slots that regulars or the waitlist would have filled. The true return is near zero. Pause for a month and compare fill.

## The state changes with the season

Many shops are state C or D before major holidays and state A a few weeks later. Use the fill and lead-time numbers each Monday rather than a fixed annual target, and compare any month with the same month a year earlier ([seasonality-and-baselines.md](seasonality-and-baselines.md)). Run conversion pushes, reactivation and offers in state A months; tighten qualification in state C and D months. A holiday or spring rush does not count toward the two months needed for a price rise.

## Worked dollar math: the same 10-point gain in two states

A three-groomer salon has about 325 slots a month (3 groomers × 5 dogs × 5 days × 4.33 weeks) and 60 leads a month. A 10-point gain in lead-to-kept is 6 more new clients a month.

- **State A, 55% fill.** 146 slots are empty each month; at $85 and 42% margin that is about $5,210 of contribution not earned monthly. Six more new clients a month are worth 6 × $366 = $2,196 of year-one revenue per month of leads, all of it additional.
- **State D, 100% fill with a wait of more than three weeks.** The same six clients displace six others or lengthen the wait. Added revenue: about nothing. A $5 price rise on roughly 3,900 grooms a year (325 × 12) is worth $19,500, and the surplus demand is what makes it safe.

Same improvement, same effort; one is worth about $26,000 a year in year-one revenue (about $11,000 at a 42% margin) and the other is worth less than a price change that takes an afternoon.

## How a groomer makes money with this

- Every Monday, write two numbers at the top of the scorecard ([scorecard-template.md](scorecard-template.md)): 14-day fill and new-client lead time, per groomer.
- Name your state and read the rest of the scorecard through it. Do not chase booking rate in state C or D.
- In state A or B: work the conversion files in this domain, starting with response time and follow-up, and steer new clients into the slots that are hardest to fill.
- In state C: work out your replacement need in leads per month, pause paid acquisition above it, and get the next price ready.
- In state D: raise prices when new clients have waited more than three weeks for two months running, not counting the holiday and spring rushes. Give regulars 30 to 60 days' notice. Cap the waitlist, tighten fit, and decide whether to add capacity. Report booking rate excluding L4 and N2 so staff are not blamed for a full calendar.
