---
title: Loyalty and membership analytics with AI — tiers, candidates, churn, breakage
domain: ai
type: ai-loyalty-referral-and-community
angle: loyalty-and-membership-analytics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, metrics-and-revenue-impact.md, prompts-and-templates.md, ../../../03-pet-marketing/memberships-and-subscriptions/pricing-math.md, ../../../03-pet-marketing/memberships-and-subscriptions/legal-and-cancellation.md, ../../../03-pet-marketing/rebooking-and-retention/loyalty-programs.md, ../../../02-pet-grooming/recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../../../01-marketing/retention-loyalty-memberships/churn-diagnosis.md, ../../ai-x-marketing/predictive-analytics-and-churn/_overview.md, ../ai-rebooking-and-winback/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Loyalty and membership analytics with AI

Plan design and pricing live in [memberships-and-subscriptions](../../../03-pet-marketing/memberships-and-subscriptions/_overview.md) and [loyalty-programs.md](../../../03-pet-marketing/rebooking-and-retention/loyalty-programs.md). This file is about the analysis: using an AI assistant on your own client data to answer five questions each month.

1. Who are my most valuable clients, and do they know I know?
2. Who should be offered a membership or prepaid package?
3. Which members are about to cancel?
4. Is the plan making or losing money per member?
5. What is my loyalty program really costing?

A general assistant with file upload can do all five from a spreadsheet. Predictive "AI churn scores" inside grooming software exist in some products but vary a lot; see [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md) before paying for one.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 0: the export (30 minutes, once)

From your grooming software, export two files:

| File | Columns you need |
|---|---|
| Clients and pets | client ID, pet name, breed, coat type or size, first visit date, how they heard of you, membership or package status |
| Appointments, last 24 months | client ID, pet, date, services, add-ons, price paid, discount, groomer, status (completed, cancelled, no-show, future booking) |

Before uploading, **remove phone numbers, emails, street addresses and card details**. The analysis needs IDs, not contact data. Use a business or team plan where the vendor says your data is not used for training, or switch that setting off. Details: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

Always ask the assistant to run code on the file rather than "read" it, and to show row counts. Language models miscount long tables when they do not compute.

## Question 1: tiers from RFM

RFM = recency, frequency, monetary. It is the standard, boring, reliable way to tier clients.

```
Using the attached appointments file, run Python. For each client compute: days since
last completed visit, completed visits in the last 12 months, revenue in the last 12
months, average interval between visits, number of no-shows. Print the row count first.
Then assign tiers:
- Champion: 8+ visits/12 mo AND last visit within 1.3x their own average interval
- Regular: 4+ visits AND within 1.5x interval, not Champion
- Occasional: everyone else
- Drifting: any tier, last visit beyond 1.5x their own interval
- Lost: no visit in 240+ days
Test in this order: Lost, Drifting, Champion, Regular, Occasional. For a client with
only one visit, use 8 weeks as the interval. Every client gets exactly one tier.
Add a separate column future_booking (yes/no). Anyone with yes is never Lost or
Drifting: give them the tier their visit count fits instead.
Give me a count, total revenue and revenue share per tier, then a CSV I can download
with client ID, tier and future_booking. Flag anything in the data that looks wrong.
```

What you typically find in a 600-client salon (unsourced estimate, check against your own output): 10-15% of clients are Champions and produce 30-40% of revenue. That is 60-90 people. Actions by tier (texts here are marketing: only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and "Reply STOP to opt out"; first check for a complaint or a pet that has died):

| Tier | Action | Cost |
|---|---|---|
| Champion | Guaranteed standing slot, priority holiday booking opened a week early, one free add-on on the pet's birthday. Tell them they are on the list | ~$8 product cost per birthday add-on |
| Regular | Membership or prepaid pitch that adds visits (Question 2); referral ask | No discount for a client already on schedule: fixed slot or priority instead |
| Occasional | Rebooking cadence education by coat type, see [ai-rebooking-and-winback](../ai-rebooking-and-winback/_overview.md) | None |
| Drifting | Personal check-in within the week: text if opted in, otherwise call | None |
| Lost | Win-back sequence to opted-in clients, then stop | Offer cost |

Early holiday booking for Champions is the cheapest loyalty reward there is: it costs nothing and they value it more than $10 off (unsourced, from common operator practice).

## Question 2: who is membership-ready

Pitching a membership to every client annoys the occasional ones and discounts the ones who would have come anyway. The target is the client whose behaviour is *almost* a membership already, or whose coat needs more frequent care than they are buying.

```
From the same file, list clients who are NOT on a membership or package and who meet
either rule:
A) 4+ completed visits in the last 6 months (already behaving like a member), or
B) breed/coat is doodle, poodle, bichon, shih tzu, or other continuously growing coat,
   AND average interval is over 8 weeks, AND at least one visit includes a dematting or
   shave-down charge.
For each show: visits/12 mo, average ticket, average interval, usual day of week, and
which rule matched. For rule A clients, calculate what they would pay on my plan
($X/month for Y) versus what they paid in the last 12 months. Sort by annual spend.
```

Why the two rules differ: Rule A clients get a discount for behaviour they already show, so only offer them a plan that adds something they do not buy now (a mid-cycle bath, face-feet-fanny tidy, nail trims) rather than a cheaper version of the same thing. Rule B clients are the real upside: moving a doodle from 10 weeks to 5 doubles visits and removes the dematting conflict.

**Worked math, rule B.** Doodle at $95 every 10 weeks = 5.2 visits = $494 a year, plus one $25 dematting fee. Move to a $79-a-month plan that includes a full groom every 8 weeks and a bath-and-tidy in between: $948 a year. Even after the extra labour (6.5 bath-and-tidy visits at roughly 45 minutes), revenue per client rises about 80%. If your analysis finds 40 rule-B dogs and 10 convert, that is 10 x ($948 - $519) = $4,290 a year in sales. If groomers and bathers are paid a share of what the member pays, about $1,800 of it is kept; if they are paid per visit at the normal rate, the extra visits can eat most of it, so cost the plan first. Check the labour capacity first in [02-pet-grooming/capacity-scheduling](../../../02-pet-grooming/capacity-scheduling/).

Ask the assistant to draft the pitch for each rule separately. Scripts are in [memberships-and-subscriptions/sales-scripts.md](../../../03-pet-marketing/memberships-and-subscriptions/sales-scripts.md); a prompt that personalises them is in [prompts-and-templates.md](prompts-and-templates.md).

## Question 3: which members are about to cancel

You do not need a machine-learning model for under about 300 members. A rule-based watchlist catches most of it (unsourced estimate).

| Signal | Threshold | Action |
|---|---|---|
| Unused visits | Member paid 2 cycles without booking | Personal text offering three specific slots and asking "Any change in health, or any bite, since last time?" before you confirm |
| Failed payment | First decline | Same-day friendly notice with update link; do not suspend on the first failure |
| Booking drift | Interval now 1.5x their norm | Ask if the schedule still fits; offer a different day |
| Downgrade in services | Dropped the add-on they always bought | Groomer asks at next visit |
| Life event in notes | Moving, new baby, dog ageing or ill | Offer pause instead of cancel |
| Complaint | Any in the last 60 days | Owner calls |
| Dog has died | Any note or message saying so | Stop billing and all messages about that dog the same day; send one personal note. See [deceased-pet-and-suppression-list.md](../../risks-and-compliance/deceased-pet-and-suppression-list.md) |

Involuntary churn (expired cards) and voluntary churn have different fixes, and tenure cohorts tell you more than one blended rate; set the assistant to report them separately:

```
Using the membership billing export, compute monthly churn for the last 12 months,
split into involuntary (ended after failed payment) and voluntary. Show a cohort table:
of members who joined in each month, what % remained after 3, 6 and 12 months. Then list
current members matching any of these risk signals: [paste table above]. One line each
with the signal and a suggested first sentence for a personal text. If the dog has
died, is ill, or there is an open complaint, write no text: mark it "PERSON TO CALL".
```

I found no published churn benchmark specific to grooming memberships; vendor blogs assert that members churn less but give no figures ([Gingr blog](https://www.gingrapp.com/blog/the-power-of-pet-care-memberships-why-loyalty-pays-off), vendor claim). General grooming retention figures on business-plan blogs run from 45% to 70% and name no source. Build your own baseline; it is the only one that matters.

Cancellation mechanics are a legal matter. The FTC's federal "click-to-cancel" rule was vacated by the Eighth Circuit in July 2025, but more than half the states have their own automatic-renewal laws, some as strict ([WilmerHale](https://www.wilmerhale.com/insights/client-alerts/20250801-eighth-circuit-vacates-the-ftcs-click-to-cancel-rule-but-federal-and-state-regulators-likely-to-remain-active)). Never let a save flow block or delay a cancel request. See [legal-and-cancellation.md](../../../03-pet-marketing/memberships-and-subscriptions/legal-and-cancellation.md).

## Question 4: is the plan profitable per member

```
For each member, last 6 months: fees collected, visits used, services used at menu
price, groomer labour at [commission %] of menu price, product cost at $[X] per visit.
Output per member: fees minus (labour + product), and effective discount vs menu price.
Summarise: median margin per member per month, % of members with negative margin, and
the 10 heaviest users. Then the same for prepaid packages including unused (breakage)
visits.
```

Read the output for three things: members using more than the plan was priced for (cap or re-price at renewal), members never using it (they will cancel; contact them), and effective discount above about 5% if you pay commission, or 10% if you groom yourself and have empty slots, which means the plan is too generous ([the sum](../../../03-pet-marketing/memberships-and-subscriptions/pricing-math.md)).

Breakage, meaning prepaid visits never redeemed, is not free money. Prepaid visits do not expire: they are owed until used, so keep that money aside. State gift-card and unclaimed-property rules may apply, and a client who paid for nothing leaves angry. See [02-pet-grooming/recurring-revenue-programs/billing-and-breakage.md](../../../02-pet-grooming/recurring-revenue-programs/billing-and-breakage.md).

## Question 5: what points or punch cards really cost

A "10th groom free" card is a 10% discount to exactly the clients least likely to leave. Ask the assistant: "Of rewards redeemed in the last 12 months, what share went to clients in the Champion tier, and did visit frequency change for anyone after joining?" If frequency did not move, replace the discount with non-cash perks (priority booking, a free add-on) and keep the margin. Give notice first, and honor every card already started. For the 3-groomer salon, 80 free grooms a year at $75 is $6,000 of revenue given away.

## A monthly 45-minute routine

| Minute | Task |
|---|---|
| 0-10 | Export, strip contact data, upload |
| 10-20 | Run tier prompt; compare tier counts with last month |
| 20-30 | Run membership-ready prompt; pick 10 to pitch |
| 30-40 | Run churn watchlist; act on each flag as the table says: stop billing and messages for a pet that has died, the owner phones complaints, and only then text the opted-in rest |
| 40-45 | Record four numbers in your tracker ([metrics-and-revenue-impact.md](metrics-and-revenue-impact.md)) |

## How a groomer makes money with this

- This month: run the tier prompt once. Text every Champion who agreed to marketing texts to say holiday booking opens to them a week early; tell the others at pickup. It costs nothing and gives your best clients a reason to book ahead.
- Pitch a membership only to the rule A and rule B lists. Ten well-chosen pitches beat a blast to 600.
- Add "paid twice, booked zero" to a weekly check. Saving two members a month at $79 is about $1,900 a year in fees, roughly $800 after groomer pay, supplies and card fees.
- Stop or cap any reward where the analysis shows no change in visit frequency. Give notice, and honor every reward already earned.
- Spot-check five clients by hand against the software every time. If the assistant's numbers are wrong for one, they are wrong for many.
