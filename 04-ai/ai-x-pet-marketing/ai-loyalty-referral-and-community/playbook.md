---
title: 30-day playbook — setting up the AI layer for referrals, loyalty, partners and community
domain: ai
type: ai-loyalty-referral-and-community
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [_overview.md, referral-program-automation.md, loyalty-and-membership-analytics.md, partner-outreach-with-ai.md, community-and-event-content.md, by-business-type.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/setup-and-tools.md, ../../../03-pet-marketing/referral-programs/offer-structures.md, ../../../03-pet-marketing/memberships-and-subscriptions/launch-playbook.md, ../../risks-and-compliance/compliance-checklist.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-day playbook

A step-by-step plan to stand up all four programmes with about 12 hours of owner time in the first month and about 1.5 to 2 hours a week after that. Hours and results are unsourced estimates for a 3-groomer salon; a solo groomer should do weeks 1 and 2 only and stop (see [by-business-type.md](by-business-type.md)).

This playbook does not design your offers. Before starting, decide two things using the 03 domain: your referral reward ([offer-structures.md](../../../03-pet-marketing/referral-programs/offer-structures.md)) and whether you will offer a membership at all ([memberships-and-subscriptions](../../../03-pet-marketing/memberships-and-subscriptions/_overview.md)).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before day 1: a readiness check

| Question | If no |
|---|---|
| Do you have open capacity in the next 3 weeks? | Do not run acquisition programmes. Do only the tier analysis and Champion perks |
| Can you export clients and appointments to a spreadsheet? | Ask your software vendor; see [switching-and-data-export.md](../../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md) |
| Do you record how each new client heard of you? | Start today; nothing here can be measured without it |
| Do you have marketing-text consent, separate from appointment consent? | Fix the intake form first; see [compliance-checklist.md](../../risks-and-compliance/compliance-checklist.md) |
| Is there a named person who will pay rewards every Friday? | Name them, or do not launch |
| Do you have a paid AI assistant on a plan that does not train on your data? | About $20-$30 a user a month (unverified, as of Dec 2026); see [tools-and-vendors.md](tools-and-vendors.md) |

## Week 1: data and voice (3 hours)

| Day | Task | Output |
|---|---|---|
| 1 | Add "Who can we thank for sending you?" to the intake form and the phone script | Attribution starts |
| 1 | Create an assistant project called "Loyalty and referrals". Paste in: your offer, reward rules, service menu and prices, 5 real texts you have sent clients (names and numbers removed), 3 real social posts, things you never say | A reusable context so every prompt sounds like you. Method: [foundations/context-and-memory](../../foundations/_overview.md) |
| 2 | Export clients and 24 months of appointments. Strip phone, email and address columns. Save as "export-YYYY-MM" | Clean data file |
| 3 | Run the tier prompt from [loyalty-and-membership-analytics.md](loyalty-and-membership-analytics.md). Spot-check 5 clients by hand | Tier list with counts and revenue share |
| 4 | Text the Champions who agreed to marketing texts: thanks, and that holiday or peak booking opens to them a week early. Leave out opt-outs and open complaints. Tell the others at pickup | First loyalty action, zero cost |
| 5 | Create a tracker spreadsheet with four tabs: Referrals, Members, Partners, Events | One place for all the numbers |

**Checkpoint:** you can name your top 60 clients, and the intake form asks the question.

## Week 2: referrals live (3 hours)

| Day | Task | Output |
|---|---|---|
| 8 | Pull clients whose third visit fell in the last 30 days. Run the ask-list prompt from [referral-program-automation.md](referral-program-automation.md) | 15-30 drafted asks |
| 8 | Read every draft aloud. Delete anything you would not say. Send only to clients who agreed to marketing texts, with no opt-out or open complaint as of today, between 10am and 7pm, Monday to Saturday, no legal holidays, with your business name and "Reply STOP to opt out" | Asks out |
| 9 | Save the forwardable message as a text template | One-tap share |
| 10 | Brief the team in 10 minutes: what the reward is, who to write on the intake form, that rewards are paid Fridays | Everyone gives the same answer |
| 12 | First Friday routine: match new clients to referrers with the match-and-pay prompt, apply credits, send thank-yous | Rewards paid within the week |
| 14 | Note the yes-rate: asks sent, forwardable texts requested | First benchmark |

**Checkpoint:** at least one referral reward paid, or a clear reason why none (usually: asks were too long, or sent to too few people).

## Week 3: membership candidates and the churn watchlist (3 hours)

Skip this week if you have decided against memberships; do the adopted-dog programme from [community-and-event-content.md](community-and-event-content.md) instead.

| Day | Task | Output |
|---|---|---|
| 15 | Run the membership-ready prompt (rule A and rule B) | Two candidate lists |
| 16 | Have the assistant personalise the pitch for the top 10 in each list. Groomers deliver it at the next visit; text only those with no visit booked who agreed to marketing texts | 20 pitches |
| 17 | If you already have members: run the churn watchlist. Contact every "paid twice, booked zero" member today (call, or text if opted in), after checking for a complaint or a pet that has died | Members saved |
| 18 | Run the per-member margin prompt. Note anyone with negative margin for a renewal conversation | Plan health check |
| 19 | Review any punch-card or points cost with the Question 5 prompt | Keep, cap or replace decision |

**Checkpoint:** 20 targeted pitches delivered; you know your median margin per member.

## Week 4: partners and one community commitment (3 hours)

| Day | Task | Output |
|---|---|---|
| 22 | Partner sprint, stages 1-4 in [partner-outreach-with-ai.md](partner-outreach-with-ai.md) | 20 checked, drafted emails |
| 23-24 | Send 10 a day from your own inbox | Outreach out |
| 25 | Order or print 300 referral cards with a blank line for a partner code | Cards ready |
| 26 | Email one rescue with the adopted-dog first-groom certificate offer, with a monthly limit you can afford | One community programme started |
| 27 | Day-4 follow-ups; book in-person visits with anyone who replied | Visits scheduled |
| 30 | Month-end review (below) | Decisions for month 2 |

## Month-end review prompt

```
Attached: my tracker (Referrals, Members, Partners, Events tabs) and this month's
new-client list with source answers. Client IDs only; I deleted names, phones and emails. Produce a one-page review:
1. New clients by source: client referral, partner (by code), event code, other.
2. Referral funnel: asks sent → forwardable texts requested → friends booked → paid.
3. Reward cost and referred revenue; reward cost as % of referred revenue.
4. Members: start, added, cancelled (voluntary/involuntary), end; MRR.
5. Partners: contacted, replied, visited, active (1+ referral).
6. Three things to stop, three to continue, one to try. Be blunt. Use only the numbers
   in the files; write "no data" where there is none.
```

## Ongoing rhythm after day 30

| Cadence | Task | Time |
|---|---|---|
| Weekly, Monday | Build the referral ask list from last week's appointments; send to opted-in clients | 20 min |
| Weekly, Friday | Match referrals, pay rewards, thank referrers; churn watchlist glance | 25 min |
| Weekly | One community or partner spotlight post | 10 min |
| Monthly | Full export, tiers, membership candidates, partner tracker, month-end review | 90 min |
| Quarterly | One event; one partner sprint to replace dead partners; review reward amounts | 4-5 hours |
| Yearly | Re-read the legal files for referral, texting and auto-renewal changes in your state | 1 hour |

That is about 1 hour a week plus 90 minutes a month for the core, or 1.5 to 2 hours a week once the quarterly event and partner sprint are averaged in.

## When to automate instead of doing it by hand

Run every loop manually for four weeks first. Then automate a step only when all three are true:

1. You have done it by hand at least four times and the rules did not change.
2. Your software can send the trigger out (new client created, invoice paid, membership payment failed) to Zapier, Make or a webhook. Check [grooming-software-integration-access.md](../../no-code-workflows/grooming-software-integration-access.md).
3. A wrong automated action would be cheap. Sending a duplicate thank-you is cheap. Auto-crediting $15 to the wrong account is cheap. Auto-texting a non-consenting person is not.

Good first automations: the failed-payment notice, the reward thank-you, the day-3 event follow-up to people who ticked the texting box. Keep the referral ask itself human-approved; it is the one message where tone matters most.

## Decision points at day 30

| What you see | What to do |
|---|---|
| Yes-rate to the referral ask under 20% | Shorten the ask; make it sound like a favour, not a promotion. Test a two-sided reward |
| Friends booking but not returning | A first-visit problem, not a referral problem. See [05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment](../../../05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment/) |
| Membership pitches declined with "I'll think about it" | The plan saves too little or adds nothing. Revisit [plan-design.md](../../../03-pet-marketing/memberships-and-subscriptions/plan-design.md) |
| Partners replied but sent nobody | You did not visit, or their staff do not know the offer. Visit and explain it to the front desk (lunch is fine, except at a vet clinic) |
| No time to do any of it | Cut to two loops: Friday reward payment and monthly Champion text (opted-in clients). Start there: one keeps promises, the other looks after your best clients |

## How a groomer makes money with this

- Do week 1 even if you do nothing else: the intake question and the Champion list pay off on their own.
- Protect the Friday routine. A referral programme that pays late is worse than none.
- Add one loop at a time. Launching all four in a week is the commonest way this fails.
- Use the month-end review prompt to decide what to stop. Dropping a programme that is not working frees the hour for one that is.
