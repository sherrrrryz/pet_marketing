---
title: Lapsed Customer Reactivation — Frameworks and Mental Models
domain: marketing
type: lapsed-customer-reactivation
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [lapsed-segmentation.md, win-back-offers.md, win-back-sequences.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../market-research-segmentation/customer-segmentation.md, ../offers-pricing-psychology/discounting-rules.md, ../customer-experience-service-recovery/service-recovery.md, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Frameworks and Mental Models

Six models. Each answers one decision: who to contact, in what order, with what message, with what offer, through which channel, and when to stop.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. The interval clock (who is lapsed)

Measure lateness as a **ratio**, not in days:

`lateness ratio = days since last visit ÷ expected interval in days`

A ratio of 1.0 means due today. The bands used across this folder (a working convention, not an industry standard):

| Ratio | Segment | Read as |
|---|---|---|
| under 1.0, or has a future appointment | Active | Leave alone |
| 1.0-1.25 | Due | Rebooking reminder (retention, not win-back) |
| 1.25-2.0 | Overdue | Forgot; remind |
| 2.0-4.0 | At-risk | Habit broken; ask and add value |
| over 4.0 (or 12+ months) | Lost | Assume a competitor; one considered attempt |

Full rules and edge cases: [`lapsed-segmentation.md`](lapsed-segmentation.md).

## 2. Value × recoverability (who first)

When capacity or time is short, rank lapsed clients on two axes.

| | **Easy to recover** (overdue, long history, no complaint) | **Hard to recover** (lost, one visit, left unhappy) |
|---|---|---|
| **High value** (frequent, high ticket, easy dog, multiple pets) | 1st: personal text or call from the groomer | 2nd: owner call, real apology or offer if warranted |
| **Low value** (price shopper, chronic no-show, difficult dog) | 3rd: automated sequence only | Do not pursue |

A simple value score is the classic recency-frequency-monetary (RFM) idea reduced to two numbers you already have: **visits in the 12 months before lapsing** × **average ticket**. A 6-visit, $95 client was worth $570 a year; a single $60 nail-and-bath was worth $60. They should not get the same effort. Segmentation theory in general lives in [`../market-research-segmentation/customer-segmentation.md`](../market-research-segmentation/customer-segmentation.md).

## 3. Reason-for-leaving matrix (what to say)

The best-known academic study of win-back (Kumar, Bhagwat and Zhang, *Journal of Marketing*, 2015) found that the reason a customer left predicts both whether they come back and how long they stay. Per the university and AMA summaries: people who left over **price** were the most likely to accept a win-back offer; those who left over **service** less so; those who left for **both** were least likely; and an offer combining a discount with a service upgrade recovered the most customers, although those who took it left again soonest ([ASU Center for Services Leadership](https://csl.wpcarey.asu.edu/what-you-need-know-about-customer-win-back), [AMA release via EurekAlert](https://www.eurekalert.org/news-releases/744825)). The firm was a US phone company, so apply the pattern, not the numbers.

| Reason | Signal in your records | Lead with | Offer |
|---|---|---|---|
| Drift / forgot | Long steady history, no complaint | A reminder and two specific slots | None |
| Access | Asked for Saturdays, cancelled twice, moved | The fix: new hours, a standing slot, mobile day in their area | None; convenience is the offer |
| Price | Stopped right after an increase or a surcharge | A cheaper *way to buy*, not a cheaper price: maintenance bath between full grooms, a longer interval plan | Value-add or a small one-time credit |
| Service | Last visit had a note, a redo, a short tip, a low review | A personal apology from the owner and what has changed | A make-good (see [`../customer-experience-service-recovery/service-recovery.md`](../customer-experience-service-recovery/service-recovery.md)) |
| Groomer left | Lapsed within one cycle of a staff departure | Introduce the new groomer by name, with photos of similar dogs | A meet-and-greet or free add-on |
| Life event | Pet marked deceased, returned mail | Condolence, no marketing | None; suppress |
| Unknown | No clue | Ask one question: "Did we do something wrong?" | Hold until they answer |

## 4. The escalation ladder (which channel, in what order)

Move from cheap and impersonal to expensive and personal, and from no offer to a stronger one, only as a client fails to respond:

1. Automated text or email, no offer (cents)
2. Personal text from the groomer who knows the dog (minutes)
3. Value-add offer (a few dollars of product and time)
4. Phone call (3-5 minutes each)
5. Postcard or handwritten note (under a dollar to a few dollars)
6. Money-off offer, with an expiry
7. Goodbye message, then suppression

Two rules: **never skip to step 6**, because an offer at the start is paid mostly to people who would have returned at full price; and **high-value clients may jump straight to step 2 or 4**, because a few minutes on the phone is cheap for a $600-a-year client. Check [who may be called](phone-win-back-call-guide.md) first.

## 5. Break-even offer math (how much to give)

The most you should spend to win back one client:

`max spend = contribution margin from the recovered client over the next 12 months × the probability the offer changes the outcome`

Example, using the [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md): a returning client averages 2.86 visits over the next 12 months ([how](revenue-impact.md)). At $33.89 of contribution each, that is **$97**. All return rates below are assumptions.

| Per 100 clients contacted | At-risk | Overdue |
|---|---|---|
| Return without a credit | 8 | 20 |
| Return with a $15 credit | 14 | 23 |
| Extra clients | 6 | 3 |
| Contribution gained | 6 × $97 = $582 | 3 × $97 = $291 |
| Credits paid, including to those who were coming anyway | 14 × $15 = $210 | 23 × $15 = $345 |
| **Result** | **+$372** | **−$54** |

The same credit earns money on one list and loses it on the other, and it teaches overdue regulars to wait for a coupon. This is why offers belong to at-risk and lost only. See [`win-back-offers.md`](win-back-offers.md) and [`../offers-pricing-psychology/discounting-rules.md`](../offers-pricing-psychology/discounting-rules.md).

## 6. The stop rule (when to quit)

Every sequence needs a defined end. Reasons: unanswered marketing messages generate spam complaints that hurt deliverability for everyone else on the list; repeated texts to someone who has moved on invite legal complaints; and attention spent on the unrecoverable is not spent on the recoverable.

- Overdue: 3 touches, then fall through to at-risk.
- At-risk: 3-4 touches including one human one.
- Lost: 2 touches plus an optional postcard.
- Then a goodbye message and **no promotional contact for 6-12 months**, after which one annual "still here" note is reasonable.
- Immediate permanent stop on: opt-out, deceased pet, hostile reply, client you fired. A STOP to a marketing text also ends win-back calls.

## How the models chain together

Clock → tells you the segment. Value × recoverability → tells you the order and how much human effort. Reason matrix → tells you the message. Escalation ladder → tells you the channel and when an offer enters. Break-even math → caps the offer. Stop rule → ends it.

## How a groomer makes money with this

- Sort your lapsed list by `visits in prior 12 months × average ticket`, descending. Take out any pet that has died, is 12 or older or was ill, and any open complaint. Then text the ones with written marketing consent (with a STOP line) and phone the others [you may call](phone-win-back-call-guide.md), 10 a.m. to 7 p.m., Monday to Saturday. That is where most of the recoverable revenue sits.
- Before sending any discount, run the break-even math for the segment. In the example, a $15 credit that adds 3 points loses money once the no-offer return rate passes about 16%.
- Add a "reason" column and fill it for every lapsed client you can. Lead each message with the fix for that reason; a client who left because they could not get Saturdays does not want $10 off, they want a Saturday.
- Write the stop rule on the wall. A sequence without an end becomes nagging, and nagging costs you the review and referral that client might still have given.
