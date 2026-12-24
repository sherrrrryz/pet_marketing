---
title: Prioritizing leak fixes — what to do first
domain: lead-conversion
layer: general
type: funnel-leak-diagnosis
angle: prioritizing-fixes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [diagnostic-framework.md, worked-examples.md, leak-symptoms-and-fixes.md, ../ab-testing-booking-funnel/test-backlog.md, ../ab-testing-booking-funnel/what-to-test-first.md, ../front-desk-training-and-accountability/training-program.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prioritizing leak fixes — what to do first

A diagnosis usually ends with three or four gaps and a dozen possible fixes. A small shop can change one or two things a month and still tell what worked. This file gives a scoring method and four ordering rules. It is a judgment aid, not a published standard.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The score

For each candidate fix, estimate three things:

| Factor | Question | Scale |
|---|---|---|
| **Gap dollars** | What is the stage's gap worth per month? (From step 4 of the [framework](diagnostic-framework.md)) | Dollars |
| **Capture** | What share of that gap will this fix realistically close? | 0.2 (a guess), 0.5 (cause confirmed by listening or shopping), 0.7 (confirmed and the fix is mechanical, such as an automation) |
| **Effort** | How hard is it to do and keep doing? | 1 = a sentence or setting, done this week. 2 = a tool or routine, under $100 a month and under 2 hours a week. 3 = a new hire's time or a process change. 5 = a rebuild (new website, new software, new role) |

**Priority score = gap dollars × capture ÷ effort.**

Capture is capped at 0.7 because no fix closes a whole gap, and held at 0.2 whenever the cause is only assumed. That cap is what stops a confident owner from ranking a pet theory first.

## Worked ranking: the model salon

Gap figures are from Example 1 in [worked-examples.md](worked-examples.md).

| Fix | Stage | Gap $/mo | Capture | Effort | Score | Rank |
|---|---|---|---|---|---|---|
| Teach the two-slot offer sentence, said after the bite, health, age and vaccine questions; check 5 calls a week | Offer | 2,060 | 0.6 | 1 | 1,236 | 1 |
| Spoken rebook date at every first-visit pickup | Rebook | 2,090 | 0.5 | 1 | 1,045 | 2 |
| Missed-call text-back plus a named phone owner 8–10 a.m. | Reach | 2,280 | 0.5 | 2 | 570 | 3 |
| Follow-up on days 1, 3 and 7, then once at day 35–45, for unbooked leads who agreed to it | Close | 1,010 | 0.5 | 2 | 253 | 4 |
| Confirmation and two reminders for first-timers | Show | 630 | 0.5 | 2 | 158 | 5 |
| Rebuild the website | Unknown | not measured | 0.2 | 5 | — | Not now |

The website rebuild cannot be scored because no stage count points to it. That is the usual fate of the fix owners most want to do.

## Four ordering rules that override the score

1. **Measurement first.** If you could not fill a row of the stage count, the first "fix" is the tracking that fills it. You cannot rank what you cannot count. See [minimum-viable-tracker.md](../lead-tracking-crm-pipeline/minimum-viable-tracker.md).
2. **When scores are close, fix downstream before upstream.** Sending more reached leads into a stage that converts badly wastes them. In the table, offer and rebook rank ahead of reach partly for this reason: once they are fixed, every lead recovered by the text-back is worth more. Recalculating the salon's reach gap after offer hits 85% and rebook 65%: value per shown client becomes $85 + 0.65 × $510 = $417, and the reach gap becomes 15 × 0.85 × 0.71 × 0.85 = 7.7 shows × $417 = $3,210 a month, up from $2,280.
3. **One stage at a time, one month each.** Two changes to the same stage in the same month cannot be told apart. Changes to different stages can overlap if each has its own metric.
4. **Stop-the-bleeding exceptions go first regardless of score:** a form that delivers nowhere, a voicemail box that is full, a booking link that errors, a phone number wrong on the Google profile, online booking that gives a new pet a time before asking about bites, health, age and vaccines, or a greeting or automatic text with no line sending hurt pets to a vet. These take minutes and invalidate every other number until fixed.

## Capacity check

Before ranking, compare extra shows per month with open new-client capacity. If the top-ranked fix would create eight new clients a month and you can seat three, cap its gap dollars at three clients' worth and read the rest as a pricing signal (Example 2 in [worked-examples.md](worked-examples.md)).

## People fix or system fix?

| If the cause is… | It is a… | Go to |
|---|---|---|
| Nobody available at the moment the lead arrives | System fix (automation, coverage, routing) | [missed-calls-and-after-hours](../missed-calls-and-after-hours/_overview.md), [conversion-automation-and-ai](../conversion-automation-and-ai/automation-map.md) |
| Someone was available but did not say or do the right thing | People fix (script, training, coaching) | [training-program.md](../front-desk-training-and-accountability/training-program.md), [call-review-and-coaching.md](../front-desk-training-and-accountability/call-review-and-coaching.md) |
| They did the right thing and the lead still left | Offer, price, proof or fit issue | [first-time-offers-and-risk-reversal](../first-time-offers-and-risk-reversal/_overview.md), [trust-signals-at-decision-point](../trust-signals-at-decision-point/_overview.md), [pricing-disclosure-and-quotes](../pricing-disclosure-and-quotes/_overview.md) |

System fixes hold without supervision, so when a system fix and a people fix score the same, take the system fix. People fixes decay without the weekly review described in the coaching file.

## A 90-day plan from one diagnosis

| Weeks | Do | Re-count |
|---|---|---|
| 0 | Diagnosis, mystery shop, stop-the-bleeding items | — |
| 1–4 | Rank 1 fix (and rank 2 if it is a different stage) | Week 4: the one rate each fix targets |
| 5–8 | Rank 3 fix | Week 8 |
| 9–12 | Rank 4 fix; re-run the full stage count | Week 12: full count, new ranking |

Log each as an entry in the [test log](../ab-testing-booking-funnel/test-log-template.md). Fixes that did not move their rate after 30 or more people get removed, not left running out of habit. Never remove a safety, consent or legal step because the rate did not move.

## How a groomer makes money with this

- Score your top five candidate fixes on one sheet of paper. The exercise takes fifteen minutes and usually demotes the expensive idea.
- Do every effort-1 fix whose cause you have confirmed before spending money on anything. In the model salon the two effort-1 fixes carry about half the total gap value.
- Recalculate gap dollars after each fix lands. Upstream gaps grow in value as downstream stages improve, which tells you when buying more leads finally makes sense: when every stage is at or near target and capacity is still open.
