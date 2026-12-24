---
title: Measuring a marketing agent - the weekly scorecard, the log and the kill rules
domain: ai
type: agentic-marketing-workflows
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, revenue-impact.md, human-in-the-loop-design.md, failure-modes-and-guardrails.md, playbook.md, ../../cost-and-roi/measurement-plan.md, ../ai-marketing-analytics-and-reporting/_overview.md, ../../no-code-workflows/weekly-report.md, ../../../03-pet-marketing/rebooking-and-retention/metrics.md, ../../../01-marketing/lapsed-customer-reactivation/metrics.md, ../../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../../06-skills/analytics-and-reporting/anthropic-marketing--performance-report.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Measuring a marketing agent

An agent produces a lot of visible output, which makes it easy to believe it is working. The only numbers that count are bookings that would not otherwise have happened, errors that reached a client, and minutes of your attention. This file gives one log, one ten-minute weekly scorecard, and rules for when to promote, fix or cancel. Targets are my own planning thresholds (unsourced estimate); calibrate them on your first four weeks. Domain-wide AI measurement is in [cost-and-roi/measurement-plan](../../cost-and-roi/measurement-plan.md).

## The log (one sheet tab, `agent_log`)

One row per item the agent produced that you looked at.

| Column | Example | Why |
|---|---|---|
| date | 2027-01-04 | |
| recipe | 2-rebook | Compare recipes |
| client / pet | Dana W / Biscuit | Trace errors |
| weeks_overdue | 5 | Incrementality |
| decision | approved / edited / skipped / never-contact | Draft quality |
| edit_reason | tone / wrong slot / wrong fact / too long | Tells you what to fix in the instructions |
| sent_at | 10:12 | Cool-down checks |
| reply | booked / declined / no reply / STOP | Outcome |
| booked_value | 110 | Revenue |
| error | none / wrong recipient / wrong fact / duplicate / consent | Safety |
| second_visit_by_90d | yes / no (filled in later) | Whether the client was really recovered |

Tell the agent to pre-fill the first five columns for every item it drafts. You add the decision with one tap and the outcome when the reply arrives. If logging takes more than two minutes a day it will be abandoned, so keep it this small.

## The weekly scorecard (10 minutes, Friday)

| # | Metric | Formula | Target | If off target |
|---|---|---|---|---|
| 1 | Approval rate | approved without edit / items reviewed | 80%+ | Read edit reasons; fix the most common one in the instructions |
| 2 | Edit rate by reason | count per edit_reason | No single reason above 10% of items | Add an example or a rule for that reason |
| 3 | Send-through | items sent / items approved | 95%+ | You approve but do not send; set an alarm to send the same day, 10 am-7 pm Monday to Saturday, never on a legal holiday |
| 4 | Booking rate | booked / sent | 12%+ for overdue clients; 5%+ for long-lapsed | Check list quality, slot choice and send time before rewriting copy |
| 5 | Agent-attributed revenue | sum of booked_value where weeks_overdue is 2 or more | Covers tool cost at least 5 times | See kill rules |
| 6 | Client-visible errors | count of error not "none" among sent items | 0 | Run the incident runbook in [failure-modes-and-guardrails.md](failure-modes-and-guardrails.md) |
| 7 | Opt-outs | STOP replies / sent | Under 2% | Slow the cadence; check you are not texting the same people monthly |
| 8 | Your minutes | approval + logging time for the week | Under 60 | Cap batch size; drop the lowest-yield recipe |
| 9 | Holes filled (recipe 4) | cancellations filled / cancellations inside 72h | 50%+ | Grow the waitlist; widen who gets offered |
| 10 | Tool spend | subscription + usage | At or under budget | Check activity or credit use; a spike means a loop |

Three of these fit on a sticky note if ten is too many: booking rate, client-visible errors, your minutes.

### Copy-paste prompt for the scorecard

```
Read the `agent_log` tab for the last 7 days and the last 28 days. Produce the
10-line scorecard below with both periods side by side, using these formulas: [paste
table]. Show the counts behind every percentage. Then list: (a) the three most common
edit reasons with one example each, (b) any client texted more than once in 30 days,
(c) any row where error is not "none". Finish with one suggested change to your own
instructions, quoted exactly, for me to accept or reject. Do not change anything yourself.
```

Having the agent grade itself is convenient and slightly conflicted. Recount metrics 4 and 6 by hand once a month.

## Counting revenue honestly

Agents get credit for bookings that would have happened anyway. Three rules keep the number honest:

1. **Overdue threshold.** Count a booking as agent-attributed only if the client was 2 or more weeks past their usual cycle and had no future appointment.
2. **Holdout.** Each week, tell the agent to set aside every fifth eligible client and not draft for them. After 8 weeks compare the booking rate of contacted clients with the holdout. With a small list this is noisy (a solo groomer may have 10 holdouts in 8 weeks, far too few to prove anything), so treat it as a sanity check, not a statistic. Small-sample limits are discussed in [when-data-is-too-small](../predictive-analytics-and-churn/_overview.md).
3. **Contribution, not revenue.** Multiply by your margin on an extra groom (about 43% for a commission salon, 87% for a van, 94% for a home studio; unsourced estimate) before comparing with cost.

Worked example, salon, 4 weeks: 62 texts sent, 9 booked, 7 of them 2+ weeks overdue. Holdout group of 15: 1 booked on their own (6.7%). Contacted rate 9/62 = 14.5%. Estimated lift about 7.8 points, so roughly 62 x 0.078 = 4.8 incremental bookings, $360 revenue, about $155 contribution at 43%, against $70 of tools and 3 hours of front-desk time (about $90), or $160 in all. That is break-even, not a win. The retained-client value (metric below) is what decides it.

## The 90-day metric that matters most

**Recovered-client retention:** of clients who booked from an agent draft, the share who complete a second visit within 90 days.

- Above 60%: the recipe is restoring regular clients; each is worth roughly 8 grooms a year on a 6-week cycle.
- 30-60%: partial; pair the first visit back with a rebook-at-checkout ask ([rebooking-at-checkout-scripts](../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md)).
- Under 30%: you are buying one-off visits. Stop discounting if you are, and focus on recently overdue clients.

Retention definitions shared with the rest of the graph: [rebooking-and-retention metrics](../../../03-pet-marketing/rebooking-and-retention/metrics.md).

## Quality metrics for non-revenue recipes

| Recipe | Metric | Target |
|---|---|---|
| 1 Monday brief | Figures that match a manual check (2 spot-checks a week) | 100%; one mismatch means stop and fix the export |
| 3 Review replies | Share of new reviews answered within 48 hours; share of drafts used unedited | 90%+; 80%+ |
| 5 Content batch | Posts actually published / posts drafted | 75%+; lower means the batch is too big |
| 6 Competitor watch | Figures with a working source URL | 100%; unverifiable figures are deleted, not kept |
| 7 Lead sweep | Leads older than 24 hours with no reply, at the 5:30 pm run | 0 |

## Decision rules

| Situation | Rule |
|---|---|
| Promote an action from approve-each to act-alone | 20 consecutive unedited approvals, zero errors in 40, hard cap in place, daily digest on. Details in [human-in-the-loop-design.md](human-in-the-loop-design.md) |
| Demote | Any client-visible error, or any change of model, tool, template or price list |
| Fix | Approval rate under 80% or booking rate under 12% for two weeks running |
| Cancel a recipe | Under 6% booking rate after one fix attempt; or more than 15 minutes of your time per booking |
| Cancel the tool | Contribution under 3 times tool cost at day 60; or your minutes above 90 a week with no trend down |
| Pause everything | Any consent error; export older than 10 days; you will be away and nobody else approves |

## Multi-location roll-up

Add `location` to the log and report metrics 1, 4, 6 and 8 per location, ranked. The two central alarms: a location whose queue has had no decisions for 48 hours, and a location whose approval rate is 100% with under 10 seconds per item (rubber-stamping). Multi-location reporting more broadly: [ai-multi-location-and-franchise-ops](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).

## What not to measure

- Number of drafts, posts or "tasks completed". Volume is not value.
- "Hours saved" that you did not turn into a groomed dog, a day off you actually took, or a wage you did not pay.
- Vendor dashboards' "revenue influenced". They usually count every booking by anyone the tool touched.

## How a groomer makes money with this

1. Create the `agent_log` tab today with the eleven columns above; have the agent pre-fill it.
2. Run the Friday scorecard for four weeks; act on the single worst line each week.
3. Hold out every fifth eligible client for eight weeks so you know what the agent really adds.
4. Check the 90-day second-visit rate before deciding the recipe is a success.
5. Apply the cancel rules without sentiment. A tool that returns less than three times its cost after your time is a hobby.
