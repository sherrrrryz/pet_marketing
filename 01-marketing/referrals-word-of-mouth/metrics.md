---
title: Referral Metrics and How to Measure Them
domain: marketing
type: referrals-word-of-mouth
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [tracking-referrals.md, benchmarks.md, referral-incentive-economics.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../customer-experience-service-recovery/nps-csat-feedback.md, ../experimentation-testing/small-sample-testing.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Referral Metrics and How to Measure Them

Eleven numbers, grouped by what they tell you. A single shop needs the five marked with a star on a monthly basis; the rest are quarterly.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Activity (are we doing the work?)

| Metric | Formula | Where from |
|---|---|---|
| **Ask rate** * | Pickups where the ask was made / total pickups | Tally sheet at checkout |
| Cards handed out | Count | Card stock count |
| **Thank-you speed** * | Referrals thanked and credited within 48 hours / all qualified referrals | Referral sheet |

Ask rate is the leading indicator. If it drops, everything else follows about a month later.

## Volume (is it producing?)

| Metric | Formula | Notes |
|---|---|---|
| **Referred new clients** * | New clients whose source is a client referral, per month | The headline count |
| **Referred share of new clients** * | Referred new clients / all new clients | Compare with 49% of pet owners who found a provider through personal recommendations ([PETS International / Yummypets](https://globalpetindustry.com/article/pet-services-survey-looks-pet-owners-preferences-and-spending-habits)) |
| Referrer participation rate | Clients who made at least 1 qualified referral in 12 months / active clients | The "advocacy rate" |
| Referrals per referrer | Qualified referrals / clients who referred | Expect concentration: about 20% of advocates give about 80% of referrals in one vendor's data ([Extole](https://extole.com/blog/referral-stats-to-know-in-2026)) |
| Referral rate per 100 clients | Referred new clients per year / active clients x 100 | Best single number for comparing years or locations |

## Conversion (where does it leak?)

| Metric | Formula |
|---|---|
| Friend booking rate | Referred friends who booked / referred friends who contacted you (or cards/codes that came back / given out) |
| Show rate | Referred first appointments completed / booked |

## Quality and money (is it worth it?)

| Metric | Formula | Notes |
|---|---|---|
| **Referred-client second-visit rate** * | Referred new clients with a 2nd completed visit within 10 weeks / referred new clients | Compare with other sources |
| 12-month revenue per referred client vs other sources | Cohort revenue / cohort size | See [`../customer-lifetime-value-unit-economics/cohort-analysis.md`](../customer-lifetime-value-unit-economics/cohort-analysis.md) |
| Reward cost per referred client | (Friend discounts + referrer credits redeemed + materials) / referred new clients | Should sit near the face value |
| Cost per incremental referred client | Reward cost per referred client / incrementality share | See below |
| Referral ROI (first year) | (Incremental referred clients x first-year contribution - rewards on all referred clients) / the same rewards | Use contribution after groomer pay, never revenue |
| Credit liability | Credits issued and unredeemed ($) | Watch it grow; nudge redemption |
| Second-generation referrals | Referred clients who themselves referred | Referred customers refer 31%-57% more in one large study ([AMA](https://www.ama.org/2026/03/02/referral-contagion-capturing-the-full-roi-of-referral-programs/)) |

## Estimating incrementality

You cannot run a clean experiment at this scale; estimate it.

1. **Baseline:** average referred new clients per month for the 3-6 months before the program (after backfilling sources, see [`playbook.md`](playbook.md) Day 1).
2. **Adjust for season and size:** compare the same months year over year if you can; scale the baseline by active client count.
3. **Incremental = current - adjusted baseline.** Incrementality share = incremental / current.

Example (hypothetical): baseline 4 a month with 400 clients; now 7.5 a month with 450 clients. Adjusted baseline 4 x 450/400 = 4.5. Incremental 3.0, share 40%. Reward cost per referred client $40, so cost per extra client $100. That is over the $90 ceiling for the example salon ([math](referral-incentive-economics.md)), so cut the reward to $15 each ($75).

Caveat: better tracking alone makes referral numbers jump in the first month because you are now recording what was always there. Backfill before launch so the baseline is honest.

## Reading small numbers

A shop with 6 referrals a month will see 3 one month and 10 the next from chance alone. Rules:

- Judge on rolling 3-month totals, not single months.
- Do not conclude a script or reward change "worked" on fewer than about 30 referrals per version (unsourced rule of thumb; see [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md)).
- Activity metrics (ask rate) respond immediately and are not noisy; manage to those week to week.

## Intention metrics: useful, with limits

Net Promoter Score ("how likely are you to recommend us?", 0-10) tells you who to ask and whether the experience is referable. It overstates behavior: 91% comfortable referring versus 29% who did in one study ([Advisor Impact](https://www.wealthmanagement.com/client-relations/clients-aren-t-pulling-trigger-on-referrals-survey-says)). Track actual referrals as the outcome; use NPS as a diagnostic. Mechanics in [`../customer-experience-service-recovery/nps-csat-feedback.md`](../customer-experience-service-recovery/nps-csat-feedback.md).

## Monthly dashboard (copy this)

| | This month | 3-mo avg | Same 3 mo last year |
|---|---|---|---|
| Pickups | | | |
| Ask rate | | | |
| New clients (all) | | | |
| Referred new clients | | | |
| Referred share | | | |
| Clients who referred | | | |
| Rewards cost ($) | | | |
| Cost per referred client | | | |
| Referred 2nd-visit rate | | | |
| Thanked within 48h | | | |

Fold the referral row into your main marketing dashboard: [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md).

## Diagnosis table

| Symptom | Likely cause | Go to |
|---|---|---|
| Low ask rate | Staff habit | [`asking-for-referrals.md`](asking-for-referrals.md) |
| High ask rate, few referrals | Nothing to talk about, or weak friend offer | [`word-of-mouth-triggers.md`](word-of-mouth-triggers.md), [`referral-program-design.md`](referral-program-design.md) |
| Friends inquire but do not book | Booking friction or price shock | [`../booking-funnel/funnel-map-and-leak-audit.md`](../booking-funnel/funnel-map-and-leak-audit.md) |
| Referred clients do not return | First-visit experience, no rebook | [`../retention-loyalty-memberships/rebooking-systems.md`](../retention-loyalty-memberships/rebooking-systems.md) |
| One-time referrers only | Slow or missing thank-you | [`tracking-referrals.md`](tracking-referrals.md) |
| Referral share high, total new clients low | Good loyalty, small base; add other channels | [`../marketing-budgeting-planning/channel-allocation.md`](../marketing-budgeting-planning/channel-allocation.md) |

## How a groomer makes money with this

- Track the five starred metrics monthly; it takes 15 minutes from the sheet and the tally.
- Manage ask rate weekly; it is the only number fully under your control.
- Once a quarter, compute cost per incremental referred client and set it beside every other channel's cost per new client. Shift budget toward the cheapest source of clients who come back.
- After 12 months, compare referred clients' revenue and retention with other cohorts; if referred clients turn out to be worth more in your book, put more effort into asking before you raise the reward.
