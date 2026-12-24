---
title: Testing Playbook — Seven Steps and a 90-Day Starter Calendar
domain: marketing
type: experimentation-testing
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [small-sample-testing.md, frameworks.md, benchmarks.md, test-ideas-backlog.md, test-log-template.md, mistakes.md, ../marketing-analytics-attribution/playbook.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-budgeting-planning/ninety-day-plan.md, ../retention-loyalty-memberships/rebooking-systems.md, ../upsell-cross-sell-average-ticket/point-of-sale-scripts.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Testing Playbook

Prerequisite: you can count new clients by source, checkouts, rebooks and add-ons each week. If not, do the [analytics playbook](../marketing-analytics-attribution/playbook.md) first. All dollar figures and volumes below are hypothetical illustrations.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: collect volumes and baselines (30 minutes, once a quarter)

From the booking software, pull 8-week totals and divide by 8:

| Number | Example | Use |
|---|---|---|
| Checkouts per week | 80 | Volume for script and add-on tests |
| Rebooked before leaving | 48 (60%) | Baseline |
| Add-ons sold | 12 (15%) | Baseline |
| New inquiries per week | 15 | Volume for phone and text tests |
| New clients per week | 6 | Volume for offer tests |
| Clients overdue 8+ weeks | 400 total | Volume for win-back tests |
| Website visitors per week | 150 | Usually too low to test |

## Step 2: pick one idea

Take the highest ICE score in [test-ideas-backlog.md](test-ideas-backlog.md) that sits on a touchpoint with enough volume. One test per touchpoint at a time; two tests on different touchpoints can overlap if they do not affect the same metric.

## Step 3: check feasibility

Look up the baseline in [benchmarks.md](benchmarks.md), Table 1. Divide "needed per group x 2" by weekly volume. For a 20% holdout, add about 56% to that total.

- 8 weeks or less: run it.
- 9 to 12 weeks: run it only if nothing seasonal falls inside the window.
- More than 12 weeks: enlarge the change, move it to a busier touchpoint, or adopt it on judgment and log it as "untested change."

## Step 4: choose the design

| If the change is... | Use |
|---|---|
| Something staff say or hand over | Alternating weeks, 4+ pairs |
| An optional marketing message | 20% holdout, drawn at random by household. Never hold out reminders ([how](small-sample-testing.md#3-holdout-groups)) |
| A public offer | A (4 weeks), B (4 weeks), A (4 weeks) |
| One-way (site, sign, policy) | Before/after with last year's weeks and an untouched series as controls |

Full descriptions: [small-sample-testing.md](small-sample-testing.md).

## Step 5: write the test card

Fill in the card from [test-log-template.md](test-log-template.md) before the first day. It must contain:

1. Hypothesis in one sentence with both numbers ("from 60% to 70%").
2. The single decision metric and one guardrail.
3. Start date, end date, and the volume you expect by then.
4. The decision rule, including the tie-break ("if unclear, keep the shorter script").
5. Who records what, where.

## Step 6: run it clean

- **Brief staff in two minutes** using the script in [test-log-template.md](test-log-template.md). Staff who do not know which week it is will blend the versions.
- **Tally daily.** A sheet of paper at the desk with two columns beats a report nobody pulls. Transfer to the spreadsheet weekly.
- **Change nothing else** on that touchpoint: no new promotion, no new price, no new hire trained mid-test if avoidable. Note anything unusual (snow day, groomer out sick) on the card.
- **Do not stop early**, even if B is far ahead at week 3. The only reason to stop early is the guardrail: complaints, or a clear drop in ticket or bookings.

## Step 7: decide, roll out, log

At the planned end date:

1. Compute the metric for each arm with counts, not only percentages.
2. Apply the rule you wrote. For alternating weeks, count pair wins and pool totals; for a holdout, compare everyone assigned, not only those who opened.
3. Translate to dollars per month, including the cost of the arm (discount given, add-on cost, staff minutes).
4. Decide: adopt, drop, or re-run bigger. "Keep watching" is not a decision.
5. Roll out the winner: update the script sheet, the automation, the website.
6. Add the row to the log, including losers.
7. Re-check a win 8 to 12 weeks later against the baseline. Effects that came from novelty or staff enthusiasm fade.

## The 90-day starter calendar

Three tests, each on a different touchpoint, chosen because nearly every shop has the volume. Details and alternates are in the backlog.

| Weeks | Test | Design | Decision metric | Guardrail |
|---|---|---|---|---|
| 1-8 | Checkout rebooking ask: open question versus assumed next date ([rebooking systems](../retention-loyalty-memberships/rebooking-systems.md)) | Alternating weeks | % leaving with next appointment | Kept-appointment rate of those bookings |
| 1-12 | Rebook-prompt text to clients with written marketing consent and no future appointment ([core flows](../email-sms-marketing/core-automated-flows.md)) | 20% household holdout | % booked within 14 days of their due date | Opt-outs |
| 5-12 | Add-on prompt: menu card at drop-off versus verbal recommendation by the groomer at check-in ([point-of-sale scripts](../upsell-cross-sell-average-ticket/point-of-sale-scripts.md)) | Alternating weeks | Add-on attach rate and add-on dollars per groom | Tip size, complaints |
| 13 | Review all three, roll out winners, re-score the backlog | | | |

The first and third tests both happen around the visit, but one measures the exit conversation and the other the entry conversation, with different metrics. Do not switch both on the same schedule, or you cannot tell them apart. Run the rebook script A-B-A-B and the add-on prompt A-A-B-B, so that every combination occurs equally in the weeks they overlap.

## Standing rules

- No test spans Thanksgiving to New Year, or the two weeks before Easter and July 4, unless both arms are spread evenly across it.
- Money-related tests need the owner's sign-off on the stop rule before launch.
- Anything touching price follows [price-testing.md](price-testing.md); anything touching text messages follows consent rules in [TCPA guidance](../legal-compliance/tcpa-sms-and-calls.md). House rule: marketing texts go out 10am to 7pm, Monday to Saturday, never on a legal holiday, and STOP ends all marketing texts and calls, test or no test.
- A solo groomer is both the tester and the subject. Use alternating weeks with a calendar reminder each Monday that says which version is live.

## How a groomer makes money with this

- Block 30 minutes this week for Step 1. The table of volumes is the whole basis for choosing tests.
- Launch the rebooking-ask test on the next Monday. If the assumed-date script lifts pre-booking from 60% to 68% on 320 monthly checkouts, that is about 26 more appointments on the books each month. If a third are truly additional and you have open slots, that is about 9 visits: $765 in revenue, or about $305 in contribution after groomer pay (hypothetical).
- Put the 13-week review in the calendar now, attached to the monthly numbers meeting ([KPI dashboard](../marketing-analytics-attribution/kpi-dashboard.md)).
- After the first cycle, keep a rhythm of one checkout test and one message test per quarter. That is six to eight tests a year without adding work beyond a tally sheet.
