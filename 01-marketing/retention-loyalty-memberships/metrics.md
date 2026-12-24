---
title: Retention Metrics and How to Measure Them
domain: marketing
type: retention-loyalty-memberships
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [benchmarks.md, churn-diagnosis.md, revenue-impact.md, fundamentals.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../experimentation-testing/small-sample-testing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Retention Metrics and How to Measure Them

Eight core metrics, each with a formula you can compute from a booking-software export, plus add-ons for memberships and prepaid products. Targets are in [benchmarks.md](benchmarks.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Data you need

One row per appointment: client ID, pet ID, date, service, price, status (completed / cancelled / late-cancel / no-show), date the appointment was created, staff member. One row per pet: recommended interval (weeks), first visit date. Field hygiene: [`../marketing-automation-crm/data-hygiene-and-fields.md`](../marketing-automation-crm/data-hygiene-and-fields.md).

Count **pets**, not households, for interval and frequency metrics; count **clients (households)** for churn and revenue metrics. Say which in every report.

## The eight core metrics

### 1. Prebook rate (leading)

**Completed appointments where a future appointment existed by end of day / completed appointments.**

- Weekly, per staff member.
- Also track the "24-hour" version to credit same-day follow-up texts.
- Exclude one-time services (e.g. a visiting dog) if you can flag them.

Pair it with the **kept rate**: prebooked visits completed / prebooked visits due. A prebook that is later cancelled is not a result.

### 2. Booked-ahead ratio (leading)

**Active clients with at least one future appointment / active clients.**

- A snapshot taken every Monday. The single best health number for the system.
- Split: standing series vs single future booking.

### 3. New-client 90-day return rate

**New clients in month M who completed a second visit within 90 days / new clients in month M.**

- Reported with a 90-day lag (March's cohort is final at the end of June).
- Use 120 days if most of your new clients are on 10-12 week cycles.
- Slice by acquisition source and first-visit offer.

### 4. 12-month client retention

**Clients active in the 12 months ending a year ago who also visited in the last 12 months / clients active in the earlier period.**

- Quarterly. Exclude known unavoidable losses (pet died, moved) in a second "adjusted" version.
- Churn = 1 - retention.

### 5. Average interval and interval adherence

- **Average interval** = mean weeks between consecutive completed visits, per pet, over the last 12 months.
- **Adherence** = pets whose actual average interval is within 1.25x their recommended interval / pets with a recommended interval.
- **Stretch list** = pets whose last gap exceeded their own average by 30%+. Work this list weekly.

### 6. No-show and late-cancel rate

- **No-show rate** = no-shows / (completed + no-shows + late cancels).
- **Late-cancel rate** = cancellations inside your notice window / same denominator.
- **Refill rate** = cancelled or no-show slots rebooked with another client / cancelled or no-show slots.
- **Lost-slot cost** = unfilled lost slots x average ticket.
- Split new vs returning clients, and by weekday.

### 7. Revenue per active client per year

**Trailing-12-month service revenue / average active clients.**

- Combines frequency and ticket. If this rises while client count is flat, retention and upsell are working.

### 8. Overdue count and overdue value

- **Overdue** = pets past due date (last visit + recommended interval) with no future booking, not yet churned.
- **Overdue value** = overdue pets x average ticket. A dollar figure on the weekly scorecard gets attention in a way a percentage does not.
- Clients beyond the churn threshold move to [`../lapsed-customer-reactivation/lapsed-segmentation.md`](../lapsed-customer-reactivation/lapsed-segmentation.md).

## Membership metrics (if applicable)

| Metric | Formula |
|---|---|
| Members / penetration | Active members; members / active clients |
| MRR | Sum of monthly fees of active members |
| Monthly churn | Members who cancelled or lapsed in month / members at start of month |
| Voluntary vs involuntary churn | Cancelled by choice vs lost to failed payment |
| Failed-payment recovery | Failed charges recovered within 14 days / failed charges |
| Utilization | Included services used / included services available. Under about 60% predicts cancellations; near 100% with capacity strain means the plan is underpriced (unsourced estimate) |
| Frequency lift | Members' visits per year vs their own prior 12 months |
| Discount cost | À la carte value of services delivered to members - member revenue |
| Pause rate and return-from-pause | Paused / active; resumed / paused |

**Frequency lift against the member's own history** is the metric that tells you whether the membership is a retention tool or a discount.

## Prepaid and loyalty metrics

| Metric | Formula |
|---|---|
| Package attach rate | Packages sold / eligible checkouts offered |
| Package renewal rate | Buyers who purchase another package or join a membership within 30 days of the last visit / buyers who finished a package |
| Outstanding prepaid liability | Package visits + gift card balances sold but not redeemed (dollars) |
| Gift card new-client share | Cards redeemed by first-time clients / cards redeemed |
| Gift-card recipient 90-day return | Same as metric 3, for that source |
| Loyalty reward cost | Cost of rewards redeemed / revenue from enrolled clients |
| Loyalty interval effect | Enrolled clients' average interval, before vs after joining |

## The weekly scorecard (20 minutes, every Monday)

| Metric | Last week | 4-week avg | Target |
|---|---|---|---|
| Completed appointments | | | |
| Prebook rate (by person) | | | |
| Booked-ahead ratio | | | |
| No-shows / late cancels (count and $) | | | |
| Slots refilled from waitlist | | | |
| Overdue pets (count and $) | | | |
| New clients; new clients rebooked | | | |
| Member adds / cancels / failed cards | | | |

Then act on three lists: clients due in the next 14 days with no booking, the stretch list, and failed member payments. Text rebooking prompts only to clients with written marketing consent, with "Reply STOP to opt out"; phone or email the rest ([rules](../legal-compliance/tcpa-sms-and-calls.md)).

## Monthly and quarterly

- **Monthly:** new-client 90-day return (lagged cohort), revenue per active client, membership churn and utilization, outstanding prepaid liability.
- **Quarterly:** 12-month retention, survival table by visit number and churn reasons from exit calls ([churn-diagnosis.md](churn-diagnosis.md)), per-groomer and per-location comparison, re-run [revenue-impact.md](revenue-impact.md) with actuals.

## Measurement traps

1. **Small numbers.** A solo groomer with 25 checkouts a week will see prebook rate swing 15 points by chance. Use 4-week rolling averages and treat only very large moves as real: 100 checkouts still swing about 10 points either way, and proving a 10-point change takes about 384 checkouts before and 384 after ([`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md)).
2. **Selection effects.** "Members visit twice as often" is meaningless if your most frequent clients were the ones who joined. Compare each client to their own past.
3. **Mixed intervals.** A shop that adds many short-coat bath dogs will see average interval lengthen with no change in loyalty. Use adherence to each pet's own interval.
4. **Seasonality.** Compare to the same month last year; December and early summer distort month-to-month views ([`../seasonal-promotional-calendar/demand-seasonality.md`](../seasonal-promotional-calendar/demand-seasonality.md)).
5. **Survivorship in "retention."** A 90% retention rate among clients with 6+ visits says nothing about the cliff after visit 1. Always show the new-client number next to the overall one.
6. **Counting cancellations as churn signals only after the fact.** A cancel without a reschedule should enter the at-risk list the same day, unless the pet is ill, hurt or has died. Then a person phones, vet first, and no date is offered.
7. **Software definitions.** Vendor dashboards define "retention" differently (some use any return within a fixed number of days). Read the definition before comparing to anything.

## Multi-location

Publish the same scorecard per location with identical definitions, and share groomer-level numbers privately, for coaching. Rank locations by prebook rate and new-client return rate, not revenue, so smaller locations can win. Investigate any unit more than 10 points from the group median.

## How a groomer makes money with this

- Start with three numbers this week: prebook rate, no-show count in dollars, and overdue value. All three are available from any booking export and each points at sales you could win back.
- Put the Monday scorecard on your calendar and the three action lists in front of whoever contacts clients (texts only with written marketing consent).
- Show staff prebook rate by person. Visibility alone usually raises it.
- Before crediting a membership or loyalty program with anything, compare enrolled clients to their own prior year. Keep the program only if frequency or retention actually moved.
