---
title: "Diagnosis: why are bookings down?"
domain: pet-marketing
type: slump-and-new-competitor-recovery
angle: diagnosis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [first-72-hours.md, thirty-day-refill-plan.md, ../rebooking-and-retention/churn-diagnosis.md, ../marketing-metrics-and-benchmarks/cohort-analysis-from-software-exports.md, ../../02-pet-grooming/seasonality/demand-calendar.md, ../../05-lead-conversion/general/funnel-leak-diagnosis/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Diagnosis: why are bookings down?

"We're slow" has at least six causes, and each needs a different fix. This page finds yours in about an hour from reports you already have.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Is it a slump at all?

Compare **completed visits per working day** with the same weeks last year. Do not compare with last month, and do not use revenue: a price rise can hide falling visits.

Small businesses also swing by chance. The table shows how large a drop between two equal periods could be just luck, using simple random-arrival math (two standard deviations, my calculation). Regulars on fixed cycles vary less than this, so treat it as a cautious ceiling.

| Normal volume | Over 4 weeks | Over 12 weeks |
|---|---|---|
| Salon, 60 visits a week | 18% | 11% |
| Mobile, 25 visits a week | 28% | 16% |
| Home-based, 16 visits a week | 35% | 20% |
| New clients only, 6 a week | 58% | 33% |

A solo groomer cannot learn much from one bad fortnight. Working rule (unsourced estimate): **look** at a 10% drop over four weeks, **act** on a 10% drop over twelve weeks or a 20% drop over four. Contacting unbooked regulars costs so little that you can do it without waiting for proof.

**No records from last year?** Use the [seasonal planning index](../../02-pet-grooming/seasonality/demand-calendar.md), itself an estimate. A salon doing 60 visits a week in October (index 100) should expect about 51 in January (index 85). If it does 46, the true shortfall is about 10%, not 23%.

## Pull five reports

| Report | What you want from it |
|---|---|
| Completed appointments, last 12 weeks and the same 12 weeks last year | Visits, and the pet ID on each |
| New clients by first-visit date | First visits in each period |
| Clients with no future appointment | The list you will work on first |
| Appointments by groomer | Whether one column explains the drop |
| Google Business Profile performance, same dates | Calls, direction requests, website clicks |

Names differ by software. On paper, tally pets from the diary.

Google shows calls, bookings, directions, website clicks and searches for verified profiles. Metrics that do not apply to you may be missing, and the numbers mix ads with free results ([Google](https://support.google.com/business/answer/9918094?hl=en)). If you ran ads last year and not this year, allow for it.

## The three-number split

Every completed visit is one of two things: a new pet's first visit, or a visit by a pet you already know. So three numbers rebuild the total:

**Visits = new pets + (returning pets seen × visits per returning pet)**

Worked example, a salon over 12 weeks (invented figures):

| | Last year | This year | Visits lost | Share of the drop |
|---|---|---|---|---|
| New pets | 72 | 48 | 24 | 22% |
| Returning pets seen | 360 | 340 | 20 × 1.80 = 36 | 32% |
| Visits per returning pet | 1.80 | 1.65 | 340 × 0.15 = 51 | 46% |
| **Total visits** | **720** | **609** | **111 (15.4%)** | **100%** |

At $85 a visit that is $9,435 of revenue, or $4,246 of contribution at the [$38.25 salon figure](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md).

The owner would probably say "we need more new clients". The table says otherwise. Visits per pet fell from 1.80 to 1.65, which means the average gap went from 6.7 to 7.3 weeks. **Four extra days between visits did more damage than the shortage of new clients.**

One limit: a pet on a 14-week cycle can be missed in a 12-week window. Check the "returning pets" line by looking up 20 of the missing names. Past twice their usual gap, count them as lost. Otherwise count them as stretched.

## Decision tree

Work down in order and stop at the first clear yes. Then check whether a second cause is also present. Thresholds are (unsourced estimate).

1. **Is the drop there against the same weeks last year, per working day?**
   No: it is season. Use [slow-season fillers](../seasonal-and-holiday-campaigns/slow-season-fillers.md) and stop here.
2. **Did you lose supply?** Fewer groomer-days, a holiday, an injury, van repairs, shorter hours.
   Yes: a capacity problem. Marketing will not fix it.
3. **Does one groomer's column, or one groomer who left, explain more than half?**
   Yes: **lost groomer**. Use the [departure and handover plan](../how-owners-choose-and-switch-groomers/groomer-departure-and-client-handover.md).
4. **Are calls, clicks and direction requests down 25% or more?**
   Yes: **lost visibility**. Check for a suspended profile, wrong hours, a broken link, ads that stopped, or a run of bad reviews ([rating below 4](../reviews-and-reputation/negative-review-playbook.md#if-your-rating-has-dropped-below-4-after-an-incident)).
5. **Are enquiries steady but first visits down 25% or more?**
   Yes: a **conversion leak**. Look at missed calls, slow replies and next available date. Use [funnel-leak diagnosis](../../05-lead-conversion/general/funnel-leak-diagnosis/_overview.md).
6. **Are visits per returning pet down 5% or more?**
   Yes: **longer gaps**. Fix checkout rebooking and offer between-groom visits.
7. **Are returning pets down 5% or more?**
   Yes: **lost clients**. Ask 20 of them why before you change anything.
8. **None of these?** Check cancellations, no-shows and average ticket. The diary may be full of smaller jobs.

## Is it the new competitor?

Blame needs evidence. Three signs together make a fair case:

- The drop **started after** they began taking bookings, not before.
- Losses **cluster**: near their address, in the service they push, or among one groomer's clients.
- **Leavers say so.** At least 5 of 20 name them without being prompted.

If losses are spread evenly over areas and services, the rival is probably not the main cause.

Ask leavers with an open question and no offer attached: "We haven't seen Bella since June. Is there anything we could have done better?" The numbered exit question and tally sheet are in [churn diagnosis](../rebooking-and-retention/churn-diagnosis.md).

## From cause to first action

| Cause | First action | Do not |
|---|---|---|
| Season | Between-groom baths, prebooking | Cut the list price |
| Longer gaps | Two dates offered at every checkout | Buy ads |
| Lost clients | 20 calls, then fix the top reason | Send everyone a coupon |
| Lost groomer | Personal calls with a named successor | Speak badly of the leaver |
| Lost visibility | Repair the profile, link or phone | Open a second Google profile |
| Conversion leak | Answer rate and reply speed | Pay for more leads |

## By business type

- **Mobile:** split by ZIP or postal code as well. A thinner route shows up as more driving before it shows up as fewer dogs.
- **Home-based:** use 12 weeks, never four, and simply list the names. You know them all.
- **Multi-location:** run the split per site. A group average hides one bad branch.

## How a groomer makes money with this

- Do the split this week. In the example it points 78% of the loss at existing clients, who cost almost nothing to contact.
- Save the three numbers every quarter. The next slump will then take ten minutes to read.
- Spend on ads only if step 4 says enquiries are down and the profile, phone and link all work.
