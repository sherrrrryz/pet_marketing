---
title: Stopping rules — when to end follow-up
domain: lead-conversion
layer: general
type: follow-up-cadences
angle: stopping-rules
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [cadence-playbook.md, follow-up-data.md, templates.md, ../lead-nurture-and-reactivation/nurture-sequences.md, ../calling-texting-compliance/_overview.md, ../lead-qualification-and-bad-fit/_overview.md, ../lead-tracking-crm-pipeline/pipeline-stages.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Stopping rules

A cadence needs an end for four reasons: past a point more attempts lower your results, people who feel chased may say so in a review, carriers filter numbers that generate complaints, and the law requires you to stop when asked. This file sets the limits. It is not legal advice; the legal detail is in [calling-texting-compliance](../calling-texting-compliance/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What the evidence says about over-contact

Older sales studies found that returns on calls fell off after about six attempts, and that more than five emails before contact went with lower conversion. The figures and their limits are in [follow-up-data](follow-up-data.md).

Asked why they opt out of business texts, 40% of surveyed US consumers said messages were too frequent, and 41% preferred fewer than one business text per day ([EZ Texting 2026 survey, n=959](https://www.eztexting.com/report/2026-consumer-texting-behavior-report); texting vendor).

None of this is from local appointment businesses. The limits below are my recommendation. The grooming limits are much tighter than the sales-industry data because a groom is a small purchase and the lead is a neighbor who can review you; they match the [grooming house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Hard stops: end all contact immediately

| Trigger | What to do |
|---|---|
| The lead says stop in any wording ("stop", "unsubscribe", "please don't text me", "not interested", "take me off your list") | Confirm once if your platform does so automatically, mark **opted out**, and end all marketing and follow-up calls, texts and emails, not just the channel they used. US rules require honoring revocation of consent made in any reasonable way, within a short deadline; check the current requirement in [tcpa-and-consent](../calling-texting-compliance/tcpa-and-consent.md) |
| Wrong number ("who is this?", "you have the wrong person") | Apologize once, mark **bad number**, never contact again |
| The pet is hurt, ill or has died | Hurt or ill: tell them to call a vet now, and pause all follow-up. Died: one short, kind message, then cancel everything scheduled |
| The lead books | Move to the confirmation sequence in [booked-to-show-conversion](../booked-to-show-conversion/_overview.md) |
| The lead says they booked elsewhere | One friendly line, mark **booked elsewhere**, then stop unless they agreed to hear about openings |
| Hostile or abusive reply | Do not answer. Mark **do not contact** |
| You decide they are not a fit | Decline once, clearly (see [declining-scripts](../lead-qualification-and-bad-fit/declining-scripts.md)); no follow-up |

Opt-outs must survive staff changes and software changes. Keep one do-not-contact list and check it before any campaign, including the reactivation campaigns in [old-lead-reactivation-campaign](../lead-nurture-and-reactivation/old-lead-reactivation-campaign.md).

## Soft stops: end the cadence, move to nurture

| Trigger | What to do |
|---|---|
| Close (A9 or B7) sent, no reply | Mark **no response**. Salon: one "coat is due" message at day 35–45 (G1), then stop. Solo: stop now. Only leads who agreed to hear about openings go on to nurture |
| "Not right now" / "maybe in the spring" | Ask permission for one dated check-in, log the date, stop everything else |
| Lead read or replied once, then went silent for the remaining touches | Finish the cadence, then nurture only if they agreed. Do not restart |
| Three consecutive touches on one channel with no response | Switch channel for the remaining touches; do not add extra |

## Caps

Per lead. **Groomers use the first column.** The second is for higher-priced services on the 14-day Track A or B.

| Limit | Grooming | Higher-priced services | Reason |
|---|---|---|---|
| Total touches | First reply + 3 nudges + 1 message at day 35–45. Solo: 3 attempts in all | 9 | A small purchase supports fewer |
| Attempts in a day | 2; a call plus its text is one attempt, and never more than 3 calls and texts combined in 24 hours | Same | Some states cap contacts per day ([state laws](../calling-texting-compliance/state-laws.md)) |
| Phone calls | 2 | 3, with no more than 2 on one day | Returns fall after the first few; repeated missed calls from one number look like spam |
| Voicemails | 2 | 2 | One per call day at most |
| Texts | 1 unanswered per day at most, within the total above | 5, at most 1 unanswered per day | Frequency is the top opt-out reason |
| Emails | Only in place of a text | 2 | Email rarely books on its own |
| Unanswered messages in a row on one channel in one day | 1 | 1 | Two unanswered texts in an hour reads as pressure |
| Days | About 7, plus day 35–45 | 14 | Then stop, or nurture for leads who agreed |

Do not exceed a cap because a lead "seemed really interested". An interested lead has had several chances to answer.

## Hours

- After the first reply, contact leads only between 10 a.m. and 7 p.m. in their local time, Monday to Saturday, and never on legal holidays. Federal telemarketing rules set calling-hour limits and some states set narrower windows or apply them to texts; confirm the rule for your state in [state-laws](../calling-texting-compliance/state-laws.md).
- Schedule automated texts; a sequence that fires at 11 p.m. because the form was submitted at 11 p.m. is a common cause of complaints. The instant reply to an inquiry the person just sent is the exception most businesses rely on; check the compliance files before automating it at night.

## Dispositions

Every lead leaves the cadence with exactly one outcome. This is what makes later nurture and reactivation possible. "Nurture" below always means only leads who agreed to hear about openings or offers.

| Code | Meaning | Next (nurture = only leads who agreed) |
|---|---|---|
| `booked` | Appointment made | Confirmation and reminders |
| `no-response` | Cadence finished, never replied | Day 35–45 message, then nothing unless they agreed to hear from you |
| `not-now` | Replied, timing wrong | Dated check-in, then nurture |
| `price` / `timing` / `trust` | Replied, unresolved objection | Nurture, segmented by reason (see [segmentation](../lead-nurture-and-reactivation/segmentation.md)) |
| `elsewhere` | Chose another provider | Low-frequency nurture |
| `not-a-fit` | You declined | None |
| `opted-out` | Asked for no contact | None, permanently |
| `bad-number` | Wrong or dead contact details | None |

## The closing message

The last touch (A9 or B7 in [templates](templates.md)) says you are stopping and leaves the door open. It takes the pressure off and gives a reason to answer if the need still exists. Do not use fake finality ("this is your last chance") and do not send a closing message and then keep following up.

## Signs you are over-contacting

- Opt-out rate above about 3% of leads messaged (unsourced threshold; set your own baseline and watch for rises).
- Any reply containing "stop calling" or "how did you get my number".
- A review or community post that mentions being chased.
- Your calls start showing as "Spam Likely" on recipients' phones, or text delivery rates drop.

If any appear: cut a touch, check that opt-outs are being honored, and review message wording for pressure.

## Signs you are stopping too early

- Fewer than half of un-booked leads receive a second attempt. (The dental average of 38% of walk-aways getting any follow-up shows how common this is: [Patient Prism, 2025](https://www.patientprism.com/report/dental-patient-access-report/).)
- Staff mark leads "dead" after one unanswered call.

## How a groomer makes money with this

- Write the caps on the same card as the cadence: first reply, three nudges in a week, two calls at most, one message at day 35–45 (solo: three attempts in all), 10 a.m. to 7 p.m. Monday to Saturday, no legal holidays.
- Create one do-not-contact list today and add every past opt-out to it.
- Give every lead a disposition code when the cadence ends; it takes five seconds and it is the raw material for [reactivation](../lead-nurture-and-reactivation/old-lead-reactivation-campaign.md) months later.
- Check two numbers monthly: share of un-booked leads that got the full cadence (target above 80%) and opt-out rate (target low and flat). The first protects revenue, the second protects your number and your reviews.
