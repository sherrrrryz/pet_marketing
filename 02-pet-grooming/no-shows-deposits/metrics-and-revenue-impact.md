---
title: Metrics, tracking and the revenue impact estimate
domain: pet-grooming
type: no-shows-deposits
angle: metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./cost-of-no-shows-math.md, ./benchmarks.md, ./mistakes-and-failure-modes.md, ./three-strike-and-firing-clients.md, ../unit-economics/kpi-dashboard.md, ../unit-economics/levers-ranked-by-profit-impact.md, ../capacity-scheduling/metrics.md, ../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics, tracking and the revenue impact estimate

What to measure, how to calculate it, what target to set, and a 90-day plan with an estimate of what the whole system is worth. Formulas here are standard arithmetic; targets are informed by the sources in `./benchmarks.md` and marked where they are estimates.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The scorecard (nine metrics)

| # | Metric | Formula | Target | Frequency |
|---|---|---|---|---|
| 1 | No-show rate | No-shows / appointments booked | under 2% | Monthly |
| 2 | Late-cancel rate | Cancellations inside the window / appointments booked | under 4% | Monthly |
| 3 | Refill rate | Cancelled or no-show slots resold / slots vacated | over 50% of late cancels | Monthly |
| 4 | **Net unfilled rate** | (No-shows + late cancels - refilled) / appointments booked | **under 5%; under 3% is excellent** | Monthly |
| 5 | Confirmation rate | Appointments confirmed by reply at 24 h / appointments booked | over 85% | Weekly |
| 6 | Secured-booking share | Appointments with card on file or deposit / appointments booked | over 90% | Monthly |
| 7 | Fee capture rate | Fees collected / fee events (excluding written-rule waivers) | over 80% | Monthly |
| 8 | Waiver rate | Fees waived / all fee events | under 40% | Monthly |
| 9 | Dispute rate on fees | Chargebacks on fees / fees charged | near zero; investigate any | Quarterly |

All targets are unsourced working goals. One vendor puts no-shows below 5% with reminders and policies and at 8-15% without, but that is a vendor's estimate, no data shown ([MoeGo, 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)).

**Dollar metrics to add:**
- **Revenue lost** = net unfilled appointments x average ticket.
- **Revenue recovered** = fees collected + forfeited deposits.
- **Policy cost** = dispute fees + refunds of contested fees + processing on deposits.

## Definitions — agree on them once

- **No-show:** no arrival and no contact before the start time (or arrival after the grace period).
- **Late cancel:** any cancellation or reschedule request inside the notice window, whoever initiates the message.
- **Refilled:** a different paying pet was groomed in that slot. Moving another client earlier does not count unless their original slot was also sold.
- **Salon-initiated cancellations** (groomer sick, van down) are tracked separately; they are your reliability metric, not the client's.

## Cut the data four ways

| Cut | What it reveals | Action |
|---|---|---|
| By client | The repeat offenders (misses are probably concentrated in a minority) | Three-strike list (`./three-strike-and-firing-clients.md`) |
| By new vs returning | Whether the new-client deposit is working | Adjust deposit size |
| By day and time | High-risk slots — vendors flag early mornings, late afternoons, Mondays and Fridays ([Gingr](https://www.gingrapp.com/blog/how-to-reduce-no-shows-cancellations-in-pet-grooming)) | Extra confirmation or deposit on those slots |
| By groomer / location | Enforcement gaps | Coaching; uniform policy |
| By booking channel | Whether phone bookings skip the card | Close the gap |

## A tracker you can run without software

One row per fee event:

| Date | Client / pet | Type (NS / LC / late arrival / late pickup) | Notice given (hours) | Ticket | Secured? (card / deposit / none) | Refilled? | Fee charged | Waived? Reason | Strike # |
|---|---|---|---|---|---|---|---|---|---|
| Mar 10 | Dana / Bella | NS | 0 | $93 | Card | No | $0 | Yes — first pass | 1 |
| Mar 12 | Lee / Max | LC | 14 | $110 | Card | Yes | $0 | Refunded — refilled | 1 |
| Mar 14 | Pat / Coco | NS | 0 | $85 | None | No | $0 | Uncollectable | 1 |

Month-end: total the columns to get metrics 1-4, 6-8. Fifteen minutes a month.

## Baseline before you change anything

Record 60 days of data on the current system. Vendor figures for the effect of deposits and fees are claims, not studies (`./benchmarks.md`); your own before-and-after is the only number you can bank on. One vendor's advice is the same: measure your own no-show rate over the last 30 days before setting a deposit policy ([DaySmart](https://www.daysmart.com/salon/?p=5573)).

## Revenue impact estimate

Nobody has published a measured starting rate for grooming, so the table shows two: 10% and 6%. Both end at 3.5%, which is a goal, not a prediction. Tickets are as in `./cost-of-no-shows-math.md`. **Every figure is sales, not profit:** a commission salon keeps far less, as shown under the table.

| Business | Appointments / yr | Ticket | Recovered from 10% | Recovered from 6% | Fees collected (est.) | **Total, from 10%** | **Total, from 6%** |
|---|---|---|---|---|---|---|---|
| Home-based solo | 1,440 | $85 | $7,956 | $3,060 | $700 | **about $8,700** | **about $3,800** |
| Mobile, one van | 1,200 | $125 | $9,750 | $3,750 | $900 | **about $10,600** | **about $4,600** |
| 3-groomer salon | 3,960 | $93 | $23,938 | $9,207 | $2,200 | **about $26,100** | **about $11,400** |
| 4-location group (12 groomers) | 15,840 | $93 | $95,753 | $36,828 | $8,600 | **about $104,400** | **about $45,400** |

Fees collected: about a third of remaining misses yield a 50% fee after passes, waivers and declines (unsourced estimate). In Quebec, set that column to zero.

**Costs of the programme (3-groomer salon, annual, estimates):**

| Cost | Estimate |
|---|---|
| Clients who leave over the policy: 8 x $800 a year, half replaced from the waitlist | $3,200 of revenue |
| Card-not-present processing on deposits: 360 new-client deposits x $45 x about 3.5% | $570 |
| Disputes: 4 a year x $15-$30 ([Stripe fees, 2025](https://support.stripe.com/questions/june-2025-pricing-updates-for-disputes)) | $60-$120 |
| Admin time: 2 hours a month at $20 | $480 |

**What the salon owner keeps.** The $26,100 is revenue. At a 50% commission with 12% payroll burden the owner keeps 44% of it, or about $11,500. Take off 44% of the lost clients' revenue ($1,400), the $1,140 of cash costs and about $1,300 of supplies on the recovered dogs. That leaves **about $7,600 a year from a 10% start, and about $2,000 from a 6% start**. For scale, the [salon P&L](../unit-economics/salon-pnl-model.md) shows $27,018 of true profit. Groomers earn their commission on the recovered tickets, which helps retention.

**Sensitivity:** below a starting rate of about 5%, a salon may barely cover the cost of the programme. Reminders and a waitlist may then be enough. A recovered slot counts only if that client would not simply have rebooked for another day.

## Where this lever ranks

Against other levers in `../unit-economics/levers-ranked-by-profit-impact.md`: cutting a 10% unfilled rate to 3.5% is equivalent in revenue to a 7% price increase, or to about two extra dogs a week per groomer. That holds only if you really start at 10%.

## 90-day plan

| Days | Do | Metric to watch |
|---|---|---|
| 1-7 | Count the last 60-90 days: no-shows, late cancels, refills. Compute net unfilled rate and dollar loss. | Baseline |
| 8-14 | Choose dials (`./policy-design.md`); configure software (`./software-implementation.md`); announce with 30 days' notice. | — |
| 15-45 | Collect cards at every checkout; launch the new reminder cadence immediately (needs no notice period), without the fee line for clients who have not yet agreed to it. | Secured-booking share; confirmation rate |
| 45 | Policy goes live. Enforce the first case where the client has signed or ticked the policy. | Fee capture rate |
| 45-75 | Build the short-notice list (written marketing consent and a STOP line for texts); move 2-strike clients to prepay. | Refill rate |
| 90 | Compare to baseline; adjust window, deposit size, or segments. Share results with staff. | Net unfilled rate; revenue recovered |

## Review rhythm

- **Weekly (5 minutes):** unconfirmed appointments for the coming week; yesterday's fee events charged or waived.
- **Monthly (15 minutes):** the nine metrics; the waiver log; the two-strike list.
- **Quarterly:** disputes; clients released; whether the fee level and window still fit; add the numbers to the KPI dashboard (`../unit-economics/kpi-dashboard.md`).

## How a groomer makes money with this

- Start the one-row-per-event tracker today, even before changing the policy; the baseline is what proves the gain.
- Manage to one number — net unfilled rate — and set a target of under 5% within 90 days.
- Use the four cuts to aim effort: offenders by client, deposits by new-versus-returning, confirmations by time slot, coaching by groomer.
- Put your own figures into the impact table; for a 3-groomer commission salon the owner keeps roughly $2,000 to $7,600 a year, depending on the starting rate.
- Report the monthly result to staff along with their share of collected fees, so the policy stays enforced after the first month.
