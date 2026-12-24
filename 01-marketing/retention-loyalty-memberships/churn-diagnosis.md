---
title: Churn Diagnosis
domain: marketing
type: retention-loyalty-memberships
angle: churn-diagnosis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [metrics.md, fundamentals.md, scripts-and-templates.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../lapsed-customer-reactivation/lapsed-segmentation.md, ../customer-experience-service-recovery/nps-csat-feedback.md, ../customer-experience-service-recovery/service-recovery.md, ../customer-experience-service-recovery/complaint-handling.md, ../market-research-segmentation/customer-surveys-and-interviews.md, ../offers-pricing-psychology/price-increase-playbook.md, ../marketing-analytics-attribution/how-did-you-hear.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Churn Diagnosis

Grooming clients almost never announce they are leaving. Diagnosis means finding out **who** left, **when in their lifecycle**, and **why**, from data you already have plus a handful of conversations. Winning them back is a separate job ([`../lapsed-customer-reactivation/`](../lapsed-customer-reactivation/)); this file is about learning enough to stop the next ones.

Published grooming churn data is thin (see [benchmarks.md](benchmarks.md)); percentages in this file are planning assumptions unless marked otherwise.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: Define churned

A client is **churned** when time since last visit exceeds **2x their pet's recommended interval, with no future appointment**, with a floor of 16 weeks (unsourced working rule). A 6-week doodle is churned at 16 weeks; a 12-week lab at 24. Without per-pet intervals you will mislabel quarterly bath dogs as lost and miss doodles who have gone elsewhere.

Remove **unavoidable churn** before judging yourself: pet died, client moved away. Record these separately; they need a sympathy card, not a win-back offer.

## Step 2: Find where in the lifecycle they leave

Build a simple survival table from your appointment export. For clients whose first visit was 12-18 months ago:

| Reached visit | Clients | % of starters | Drop from previous |
|---|---|---|---|
| 1 | 200 | 100% | — |
| 2 | 104 | 52% | -48% |
| 3 | 86 | 43% | -17% |
| 4 | 78 | 39% | -9% |
| 6+ | 70 | 35% | -10% |

(Hypothetical numbers showing the usual shape: a cliff after visit 1, then a gentle slope.) Cohort method: [`../customer-lifetime-value-unit-economics/cohort-analysis.md`](../customer-lifetime-value-unit-economics/cohort-analysis.md).

Read it like this:

- **Cliff after visit 1** → first-visit experience, wrong-fit acquisition (deal seekers), or no rebook ask.
- **Steady loss at visits 2-4** → the habit never formed: no standing slot, reminders not working, interval never agreed.
- **Loss among long-tenure clients** → something changed: price increase, groomer departure, a bad groom, an injury, a schedule change, a new competitor.

## Step 3: Slice by the variables you control

Run the churn rate for each slice; look for any slice with churn 1.5x the average.

| Slice | What a spike means |
|---|---|
| **Groomer / staff member** | Quality, handling or communication issue with one person; or a departed groomer took clients |
| **Acquisition source** | Discount and marketplace clients often churn more; adjust spend ([`../marketing-analytics-attribution/how-did-you-hear.md`](../marketing-analytics-attribution/how-did-you-hear.md)) |
| **First-visit offer** | Deep first-visit discounts attract one-timers ([`../offers-pricing-psychology/first-visit-offers.md`](../offers-pricing-psychology/first-visit-offers.md)) |
| **Rebooked at checkout vs not** | Often a large gap, but loyal clients rebook anyway, so it overstates what the ask is worth |
| **Breed / coat / size** | Short-coat owners may see grooming as optional; large dogs may be price-shocked |
| **Day and time of first visit** | Saturday-only clients may leave if they cannot get Saturdays |
| **Distance / zip code** | Far-away clients leave for convenience; tighten your ad radius |
| **Before vs after a price increase** | Separates price churn from background churn |
| **Any complaint, injury or matting-fee incident on file** | Service-recovery failure ([`../customer-experience-service-recovery/service-recovery.md`](../customer-experience-service-recovery/service-recovery.md)) |

## Step 4: Ask them

Data shows where; only people tell you why. Check the notes first and skip any pet that is ill or has died. Call 10-15 recently churned clients per quarter. Text only those with written marketing consent, 10am-7pm Monday to Saturday, not on legal holidays, and add "Reply STOP to opt out". A personal text from the owner gets more replies than a survey link (unsourced estimate).

> "Hi Sam, it's Jo, the owner at [shop]. I noticed we haven't seen Bella in a while and wanted to check in. No sales pitch. If we fell short on something I'd honestly like to know. If Bella isn't well, please call your vet first, and let me know. Reply STOP to opt out."

If they say the pet was hurt or ill, stop the survey: ask how it is now, send them to a vet if it is not well, and call your insurer before promising money. Otherwise, ask one follow-up: "What made you decide to try somewhere else?" then stop and thank them. Log the answer in a fixed category:

| Code | Reason | Typical fix |
|---|---|---|
| A | Could not get an appointment when wanted | Standing slots, waitlist, capacity |
| B | Price | Check value communication before discounting; were they the right client? |
| C | Unhappy with the haircut | Consult at check-in, photo notes, redo policy |
| D | Dog stressed, injured, or came home unwell | Handling, incident protocol, follow-up call |
| E | Communication (late, no updates, rude, pickup wait) | Process and training |
| F | Convenience (moved closer to another shop, mobile groomer) | Not much; note the competitor |
| G | Groomer left | Staff retention; introduce a second groomer to each client |
| H | Doing it themselves / stopped grooming | Education, maintenance option |
| I | Pet died / moved | Unavoidable; send a card |
| J | Simply forgot / drifted | Rebooking system failure — the cheapest to fix |

Interview technique: [`../market-research-segmentation/customer-surveys-and-interviews.md`](../market-research-segmentation/customer-surveys-and-interviews.md).

## Step 5: Watch leading indicators

Churn is a lagging number. The signs below show up weeks earlier. **If the pet may be hurt or ill, do not wait 48 hours or offer a slot: vet first, then your insurer.** Ask about any change in health before offering a slot. Text offers only to clients with written marketing consent.

| Signal | Action within 48 hours |
|---|---|
| Declined to rebook after previously always rebooking | Personal text next day asking how the groom went |
| Interval stretched 30%+ vs their norm | Due reminder + a specific slot offer that asks "Any change in health, or any bite, since last time?" |
| Cancelled and did not reschedule | Call and ask if the pet is well. If ill: vet, and no slot. If well, ask about any bite, then offer two slots |
| Recurring series cancelled | Owner call; ask why |
| Day-2 check-in unanswered or lukewarm ("fine") | Ask if the pet is sore or unwell (if so, vet now). If not, ask what to change next time; offer a free tidy-up if warranted |
| Complaint, matting disagreement, or price pushback at pickup | Log it; owner follow-up |
| Membership paused, card failed, or benefits unused for a cycle | Personal outreach before the next bill |
| Their usual groomer is leaving | Introduce the replacement personally before the last appointment |

A monthly "at-risk list" built from these rows is more valuable than any churn percentage.

## Step 6: Size and prioritize

Turn reasons into dollars. Hypothetical: 400 clients, 30% annual churn = 120 lost. Exit calls reach 30; reasons split J forgot/drifted 9, A no availability 6, C haircut 5, B price 4, I unavoidable 3, other 3. Applied to all 120: about 36 drifted and 24 could not get in. At $467 annual value each (5.5 visits x $85), those two fixable causes are 60 clients who were worth about $28,000 a year. You will not save them all: keeping half is about **$14,000 of sales in a full year** (about $5,600 after groomer pay and other visit costs, if you have open slots), and roughly half that in the first year. Both are solved by rebooking and standing appointments, not by better grooming or lower prices. This is the same money as the churn lever in [revenue-impact.md](revenue-impact.md); do not add the two.

Rule: fix the largest *fixable* category first. Price may not be the top reason. In our small forum sample a few owners name it and more name care or booking. Ask your own clients. When it is price, check whether those clients arrived on a discount.

## Membership churn: an extra split

For memberships, separate **voluntary** (they cancelled) from **involuntary** (card failed). Across subscription businesses, involuntary churn runs at roughly a third of the total ([Recurly](https://www.recurly.com/research/churn-rate-benchmarks)). The fixes differ: card-update texts and retries for involuntary; usage and value for voluntary. Ask a cancel reason every time and record it.

## Multi-location note

Compare churn by location and by groomer monthly. A location-level gap of more than a few points with similar clientele is a management issue, not a market one. Standardize the definition of "churned" across locations first, or the comparison is meaningless.

## How a groomer makes money with this

- This week: build the survival table for last year's new clients. If fewer than half reach visit 2, put all your effort into the first-visit sequence in [playbook.md](playbook.md).
- This month: make 10 exit calls using the script above (text only clients with written marketing consent) and code the answers A-J. Ten conversations usually reveal one fix you did not expect.
- Set up the at-risk list and work it weekly; every save is worth roughly a year of that client's spend ($467 in the hypothetical) for the cost of one call, or one text if they gave written marketing consent.
- Compare churn for clients who rebooked at checkout versus those who did not. Show that number to your staff; it sells the rebook ask better than any training.
