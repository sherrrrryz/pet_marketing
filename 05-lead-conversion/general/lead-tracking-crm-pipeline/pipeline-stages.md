---
title: Pipeline stages — definitions, exit criteria and lost-reason codes
domain: lead-conversion
layer: general
type: lead-tracking-crm-pipeline
angle: pipeline-stages
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, minimum-viable-tracker.md, ../funnel-metrics-and-benchmarks/metric-definitions.md, ../lead-qualification-and-bad-fit/fundamentals.md, ../follow-up-cadences/cadence-playbook.md, ../booked-to-show-conversion/fundamentals.md, ../funnel-leak-diagnosis/diagnostic-framework.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Pipeline stages

A pipeline is only useful if two people looking at the same lead would put it in the same stage. That needs written entry and exit criteria. The stage set below is this knowledge graph's standard for appointment businesses; the metric formulas in [../funnel-metrics-and-benchmarks/metric-definitions.md](../funnel-metrics-and-benchmarks/metric-definitions.md) use these exact names. The design is model knowledge drawn from common CRM practice, adapted to a short, single-visit sale.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The stages at a glance

```
1 New -> 2 Contacted -> 3 Qualified -> 4 Offered -> 5 Booked -> 6 Confirmed -> 7 Kept -> 8 Rebooked
              |              |             |            |             |
              v              v             v            v             v
          X1 Lost      X2 Not a fit   X1 Lost /    X1 Lost      X1 Lost (no-show,
       (no response)   X4 Not a lead  X3 Nurture  (cancelled)    not recovered)
```

Eight forward stages, four exits. Every lead is in exactly one at any time.

## Forward stages

| # | Stage | Entry criterion (the lead is here when…) | Exit criterion (it moves on when…) | Time limit | Owner action |
|---|---|---|---|---|---|
| 1 | **New** | An inquiry arrived and no human or approved auto-reply conversation has happened yet | A two-way exchange occurs (they answered, or replied to your message) | Respond within 5 minutes in opening hours; by 9 a.m. next day otherwise (targets: [../speed-to-lead/by-channel-targets.md](../speed-to-lead/by-channel-targets.md)) | Call or text back |
| 2 | **Contacted** | You and the lead have exchanged at least one message or spoken | You know enough to label fit (the three core questions in [../lead-qualification-and-bad-fit/screening-questions.md](../lead-qualification-and-bad-fit/screening-questions.md) are answered) | Same conversation; 1 day at most | Ask screening questions |
| 3 | **Qualified** | Fit = `Fit` or `Fit with conditions` | Bite, health, age and vaccine answers are clear, a specific price or range **and** at least one specific time have been offered | Same conversation | Ask any safety question still open, quote, then offer two times |
| 4 | **Offered** | They have a price and a time on the table and have not said yes | They accept a time (→ Booked), decline (→ Lost), or the follow-up cadence ends (→ Nurture) | About a week of follow-up, plus one message at day 35–45 ([../follow-up-cadences/cadence-playbook.md](../follow-up-cadences/cadence-playbook.md)) | Follow up on the next-action date |
| 5 | **Booked** | An appointment with a date and time exists in the calendar | They confirm (reply to confirmation, pay deposit, complete pre-visit form) | 24 hours to get a confirmation | Send confirmation, take deposit if used |
| 6 | **Confirmed** | The lead has actively acknowledged the appointment | They arrive (→ Kept), cancel or do not arrive | Until appointment day | Reminder sequence ([../booked-to-show-conversion/confirmation-and-reminder-sequence.md](../booked-to-show-conversion/confirmation-and-reminder-sequence.md)) |
| 7 | **Kept** | They arrived and the service was delivered and paid for | They book a second appointment (→ Rebooked) or 60 days pass without one | 60 days (set this to about 1.5× your normal repeat cycle) | Ask for the rebook at checkout; post-visit follow-up |
| 8 | **Rebooked** | A second appointment is on the calendar | Closed as won. The person is now a client and leaves the lead pipeline | — | Hand over to retention |

Notes:

- **Stages 1–3 often happen in one phone call.** That is fine. Record the final stage reached; the tracker does not need a row of history, only the current stage plus timestamps for first response and booking.
- **Self-serve online bookings enter at stage 5.** Log them anyway, with source, so they are counted. Read the bite, health, age and vaccine answers before you confirm; if the form did not ask, ask now.
- **"Offered" is the stage most businesses do not have**, and the one with the most recoverable money in it. A lead who has heard the price and a time and said "let me check" is one text away from booking.
- **"Kept" is not the end.** A first visit that never repeats rarely pays back its acquisition cost; see [../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md](../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md). In grooming the checkout rebook is covered in Layer 2: [../../pet-industry-specifics/first-visit-to-standing-appointment/_overview.md](../../pet-industry-specifics/first-visit-to-standing-appointment/_overview.md).

## Exit stages

| Code | Stage | Use when | Required field |
|---|---|---|---|
| X1 | **Lost** | A real, qualified lead did not become a kept appointment and active follow-up has ended | Lost reason (below) |
| X2 | **Not a fit** | A hard test failed, or the lead refused your conditions ([../lead-qualification-and-bad-fit/qualification-criteria.md](../lead-qualification-and-bad-fit/qualification-criteria.md)) | Fit reason (below) |
| X3 | **Nurture / waitlist** | Good fit, not booking now: no capacity, wrong season, "maybe in spring" | N1 or N2, and a revisit date |
| X4 | **Not a lead** | Spam, vendor, wrong number, existing client logged by mistake | Z1–Z3 (excluded from all rates) |

### Lost-reason codes (X1)

Use a fixed list; free-text reasons cannot be counted. When to use each code, plus N1–N2 for nurture and Z1–Z3 for non-leads, is in [reason-codes-and-dispositions.md](reason-codes-and-dispositions.md). What each lost code usually points to:

| Code | Usually points to |
|---|---|
| L1 No response | Speed to lead; missed calls |
| L2 Quiet after quote | Follow-up cadence; price presentation |
| L3 Price | Quote delivery; positioning; or simply the wrong market |
| L4 No suitable time | Capacity; waitlist handling |
| L5 Booked elsewhere | Speed; availability |
| L6 Cancelled before first visit | Confirmation and onboarding |
| L7 No-show | Reminders; deposits |
| L8 No longer needs it | Nothing, usually |
| L9 Unknown | Staff are not asking, if it passes 15% of lost leads |
| L10 Trust or risk concern | Proof, photos and safety answers at the decision point |

### Fit-reason codes (X2)

| Code | Reason | Usually points to |
|---|---|---|
| F1 | Service not offered | Listing or ad wording; or a service to add |
| F2 | Outside service area | Ad geography; listing service area |
| F3 | Safety | Normal; keep the referral list current |
| F4 | Economics (would not accept the real price for the job) | Price page; expectations set by ads |
| F5 | Policy refused (deposit, cancellation terms) | Policy wording and where it is disclosed |

## Rules for moving leads

1. **A stage changes only on evidence**, not hope. "She sounded keen" is still `Offered`.
2. **No skipping backwards silently.** A Booked lead who cancels and reschedules stays Booked with a new date; one who cancels without rescheduling goes to Lost L6, or back to Offered if follow-up is still active.
3. **A no-show gets one recovery attempt cycle** (same-day call and text, then one more message) before it becomes Lost L7.
4. **Time limits are enforced weekly.** Any lead sitting in New for more than a day, or in Offered beyond the cadence, is moved or acted on in the weekly review ([daily-and-weekly-routine.md](daily-and-weekly-routine.md)).
5. **Closed leads stay in the tracker.** Lost and Nurture leads who agreed to marketing texts are the reactivation list; message nobody else ([../lead-nurture-and-reactivation/old-lead-reactivation-campaign.md](../lead-nurture-and-reactivation/old-lead-reactivation-campaign.md)).

## Worked example (grooming salon, one week)

| Lead | What happened | Final stage this week |
|---|---|---|
| Ana | Called Monday, answered, quoted, booked Thursday, replied "C" to confirmation, came, rebooked for 6 weeks | Rebooked |
| Ben | Web form Sunday night; salon replied Monday 9:05; no answer to two texts | New, next action set (becomes Lost L1 if the cadence ends with no reply) |
| Cara | DM asked price; got a range and two times; "I'll check with my husband" | Offered, next action Wednesday |
| Dev | Called from 40 minutes away | Not a fit F2, referred out |
| Eve | Booked online Tuesday for Saturday; did not confirm; did not arrive; did not answer the call | Booked → Lost L7 after recovery attempts |
| "Solar panels" | Sales call | Not a lead |

Counting this week: 5 leads (the sales call is excluded), 4 qualified (every lead not marked Not a fit, so Ben counts), 2 booked, 1 kept, 1 rebooked, 1 still open in Offered. Booking rate on qualified leads so far: 2 ÷ 4 = 50%.

## Fewer stages for very small operations

A solo operator can collapse to five: **New, Offered, Booked, Kept, Closed (lost / not a fit / nurture)**, keeping the reason codes. Do not collapse Offered into New: the difference between "never reached" and "heard the price and did not book" is the most useful diagnostic you have.

## How a groomer makes money with this

- Copy the eight stages and four exits into your tracker's dropdown exactly as named.
- Add the L, N, F and Z codes as dropdowns and make them required on closing a lead.
- Each week, sort open leads by stage and act on everything past its time limit, texting only people who said yes to follow-up; the `Offered` pile is the first money to collect.
- Each month, count lost reasons. The biggest code tells you what to fix: L1 means respond faster, L2 means follow up, L4 means capacity or waitlist, L7 means reminders and deposits.
- Use the diagnostic method in [../funnel-leak-diagnosis/diagnostic-framework.md](../funnel-leak-diagnosis/diagnostic-framework.md) once you have a month of stage data.
