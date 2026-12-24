---
title: "Playbook: set an AI budget, run a 30-day paid pilot, keep or cancel"
domain: ai
type: cost-and-roi
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, roi-formulas.md, measurement-plan.md, hidden-costs.md, prompts-and-templates.md, payback-ranking-of-use-cases.md, ../adoption-roadmap/roadmap-by-business-type.md, ../adoption-roadmap/first-week-quick-wins.md, ../build-vs-buy/_overview.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../02-pet-grooming/pricing/price-increase-playbook.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/minimum-viable-tracker.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook: AI budget, 30-day pilot, keep or cancel

A step-by-step financial process for buying AI tools in a grooming business. It answers four questions in order: how much to spend, on what first, how to test, and when to stop. What to adopt in which month is the subject of [adoption-roadmap](../adoption-roadmap/roadmap-by-business-type.md); this playbook is the money discipline that sits under it.

The thresholds are my rules of thumb (unsourced), chosen to be conservative for a business with a 7% to 20% margin. Formulas are in [roi-formulas.md](roi-formulas.md) and templates in [prompts-and-templates.md](prompts-and-templates.md).

## Step 1: set the budget (20 minutes)

| Business | Monthly revenue | Starting cap (0.5%) | Ceiling (1%) | Typical first purchases |
|---|---|---|---|---|
| Home-based solo | $7,190 | $36 | $72 | Chat assistant |
| Mobile van | $12,500 | $63 | $125 | Chat assistant, auto-text stack |
| 3-groomer salon | $30,000 | $150 | $300 | Chat assistant, auto-text, then receptionist |
| 4 locations | $120,000 | $600 | $1,560 (1.3%) | Receptionist at two pilot sites |

Rules:

1. Start at the 0.5% cap. Move toward the ceiling only with tools that passed a pilot.
2. The budget is true cost, including your monitoring time ([hidden-costs.md](hidden-costs.md)).
3. Money above the ceiling needs a measured payback under three months, in writing.

## Step 2: record a baseline (4 weeks, 15 minutes a week)

Do this before buying. Calls, missed calls, new clients by source, dogs groomed, open slots, no-show rate, rebook rate, add-on dollars per dog, admin hours. The table and sources are in [measurement-plan.md](measurement-plan.md).

While the baseline runs, do the three things that need no pilot because they cost $20 in total:

- Buy one chat assistant subscription and write your business profile ([setup-prompts.md](../prompt-library/setup-prompts.md)).
- Draft a price-rise notice and an add-on script with it ([price-increase-playbook.md](../../02-pet-grooming/pricing/price-increase-playbook.md)).
- Run the spend audit (Prompt 3) and cancel duplicates.

## Step 3: pick one problem (10 minutes)

Use the baseline to choose. One problem, one tool, one pilot at a time.

| What the baseline shows | Problem | First tool to pilot | Do not buy |
|---|---|---|---|
| Open slots 10+ a week and missed calls above 20% | Leaking enquiries | Missed-call auto-text ($50 to $72) | A platform |
| Open slots 10+ a week, calls answered fine | Not enough demand | Review requests (same public link to every client); winback texts to clients who opted in to marketing and have not opted out (business name, STOP line, 10am-7pm Mon-Sat, no legal holidays); possibly ads with a monthly cap | A receptionist |
| Full book, admin hours 8+ a week | Owner time | Chat assistant workflows; online booking | Lead capture |
| Full book, no-shows above 5% | Wasted slots | Deposit policy and reminders in existing software | Prediction tools |
| Full book, no price rise in 12 months | Under-pricing | Nothing new: raise prices, with 30 to 60 days' notice | Everything else |
| Rebook rate under 60% | Retention | Checkout rebooking habit, then rebooking texts to opted-in clients | Acquisition tools |

## Step 4: pre-purchase check (30 minutes)

1. Run Prompt 2 ("should I buy this tool?") with your numbers.
2. Calculate break-even dogs and compare with open slots.
3. Send the ten vendor questions by email ([hidden-costs.md](hidden-costs.md)).
4. Insist on monthly billing for 90 days.
5. Check the legal gate if the tool sends texts, makes calls or records: [compliance-checklist.md](../risks-and-compliance/compliance-checklist.md).

Stop here if the tool breaks even only in the optimistic scenario.

## Step 5: the 30-day pilot

| When | Do | Time |
|---|---|---|
| Day 0 | Fill in the pilot one-pager (Template B). Put the cancel-by date in your calendar | 15 min |
| Days 1-5 | Set up. Write prices as ranges. List topics that always go to a human: complaints, injuries, bereavement, aggressive dogs, anything medical. For a pet in trouble (hard breathing, collapse, seizure, cannot stand, bleeding, eye injury) the tool says "call your vet now" and alerts you at once | 2-10 hours depending on tool |
| Day 5 | Test it yourself: three calls or messages as a new client, one as an awkward one | 30 min |
| Day 7 | Go live. Tell staff what it does and what they must do differently | 30 min |
| Weekly | Read 10 transcripts or threads. Fix wrong answers the same day. Update the scorecard | 30 min |
| Day 14 | Checkpoint: is it live and handling real clients? If setup is still dragging, cancel | 10 min |
| Day 30 | Checkpoint: has the primary metric moved, with no guardrail breached? Match the tool's log to new-client records by phone number | 45 min |

For anything measured in new clients, 30 days gives an early read, not a verdict. Extend to day 60 before deciding.

## Step 6: decide at day 60

```
Net gain = MIN(incremental new clients, open slots) × first-year client value
         + paid hours actually removed × hourly cost
         − true monthly cost
```

| Result | Decision |
|---|---|
| Net gain at least 2 × true cost | Keep. Consider annual billing only after day 90 |
| Net gain between 0 and 2 × cost | Fix one thing (script, hours covered, handoff rule) and re-test for 30 days. One retry only |
| Net gain below zero, or guardrail breached | Cancel. Export your data. Note what you learned |
| Cannot tell | Treat as below zero. A tool whose effect is invisible after 60 days is not paying |

Worked decision, model salon piloting an AI receptionist: 6 AI-sourced new clients in 60 days matched by phone number, incrementality 0.5, so 1.5 a month × $156 = $234, plus 3 paid callback hours removed × $20 = $60: gross $294 against a true cost of $202. Net $92, well under 2 × cost. Decision: fix and re-test once, or step down to the $50 auto-text.

## Step 7: quarterly audit (30 minutes)

- Update the spend register (Template A). Total it against the ceiling.
- Re-run the monthly ROI line for every tool. Cancel anything under 1 × cost.
- Check bank and card statements for subscriptions not on the register.
- Check renewal dates in the next 90 days and whether your grooming software now includes the feature.
- Re-check open slots. When the book fills, lead-capture tools stop paying; downgrade them.

## By stage

| Stage | Budget stance | Spend on | Avoid |
|---|---|---|---|
| Launch, empty book | Up to the 1% ceiling, because every new client is worth $156 to $501 | Auto-text, review requests, content | Annual contracts; anything needing data you do not have yet |
| Filling the book | 0.5% to 1% | Whatever the baseline shows is leaking | A second lead tool before the first is measured |
| Full book | Back to 0.5% or less | Time savers; price-rise support; no-show control | Lead capture |
| Adding staff or locations | Up to 1.3% | Phone coverage, front-desk hours, per-site reporting, holdout tests | Custom builds before bought tools are proved |

## One-page version

1. Cap AI at 0.5% of revenue; ceiling 1%.
2. Four-week baseline first.
3. One problem, one tool, one pilot.
4. Monthly billing for 90 days.
5. Read transcripts weekly.
6. Day 60: keep only at 2 × true cost.
7. Audit every quarter.

## How a groomer makes money with this

1. Write your 0.5% and 1% figures on a sticky note today. For most single shops that is $36 to $300 a month, which rules out most of what you will be pitched.
2. Start the baseline this week and spend the first $20 on a chat assistant used for a price notice and add-on script, the two highest-payback uses in [payback-ranking-of-use-cases.md](payback-ranking-of-use-cases.md).
3. Pick the single problem your baseline exposes and pilot the cheapest tool that addresses it.
4. Hold the day-60 line. Cancelling a tool that returns less than twice its cost frees budget and attention for the next test.
5. Run the quarterly audit. Shops that do typically find $20 to $100 a month of forgotten or duplicate subscriptions (unsourced estimate).
