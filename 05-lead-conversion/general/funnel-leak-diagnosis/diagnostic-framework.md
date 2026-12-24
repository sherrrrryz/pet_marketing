---
title: The leak-diagnosis procedure, step by step
domain: lead-conversion
layer: general
type: funnel-leak-diagnosis
angle: diagnostic-framework
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, worked-examples.md, prioritizing-fixes.md, leak-symptoms-and-fixes.md, mystery-shop-your-own-business.md, ../funnel-metrics-and-benchmarks/scorecard-template.md, ../lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../speed-to-lead/measuring-response-time.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# The leak-diagnosis procedure, step by step

Seven steps. The first pass takes about two hours with a phone bill, your message inboxes and your booking calendar. After that it is a 30-minute quarterly routine. A full example with numbers is in [worked-examples.md](worked-examples.md); this file is the method.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Step 1 — Fix the window and gather the raw material

Pick the last full calendar month, or the last 60 leads, whichever is more. Collect:

- **Phone:** the carrier or VoIP call log (inbound calls, answered or missed, duration, time of day). Any business phone app exports this.
- **Messages:** SMS thread list, Instagram and Facebook inboxes, website form emails, chat transcripts.
- **Online booking:** started versus completed bookings if your software reports it; otherwise completed only.
- **Calendar:** new-client appointments booked, kept, no-showed, cancelled; and whether each new client has a second appointment.

If you have no lead log at all, start one today with [minimum-viable-tracker.md](../lead-tracking-crm-pipeline/minimum-viable-tracker.md) and reconstruct last month from the sources above as well as you can.

## Step 2 — Build one row per person

Merge contacts into people. For each new person record: date, first channel, reached (Y/N), minutes to first reply, offered a slot (Y/N), booked (Y/N), showed (Y/N), rebooked (Y/N), OK to follow up (yes and date), and a disposition code if lost.

Use the codes L1–L10 from [reason codes](../lead-tracking-crm-pipeline/reason-codes-and-dispositions.md). They record what the lead did. What the business did (answered late, never offered a time) gets a separate cause code, C0–C9, in the [recorded call and thread audit](recorded-call-and-thread-audit.md).

Remove bad fits (F codes), non-leads (Z codes) and existing clients before going on. Take out pets you sent to a vet too: no offer was the right answer. "Offered" counts only after a new pet's bite, health, age and vaccine questions.

## Step 3 — Fill the stage count

| Stage | Count | Rate | Your target | Gap (people) |
|---|---|---|---|---|
| Leads | L | — | — | — |
| Reached | R | R ÷ L | | |
| Offered | O | O ÷ R | | |
| Booked | B | B ÷ O | | |
| Showed | S | S ÷ B (only appointments already due) | | |
| Rebooked | K | K ÷ S | | |

Split the first two rows by channel (calls, texts/DMs, forms, online booking). A blended reach rate hides a phone that is fine and a web form nobody reads.

Targets: use your own best month first. If you have no history, starting targets for a staffed appointment business are reach 85%, offer 90%, close 75–80%, show 90%+, rebook 60–70%. These size a first gap; the green lines on the [weekly scorecard](../funnel-metrics-and-benchmarks/scorecard-template.md), such as 95% reach, are where to end up (all unsourced estimates; see [funnel-metrics-and-benchmarks/benchmarks.md](../funnel-metrics-and-benchmarks/benchmarks.md) for sourced ranges and [grooming-funnel-benchmarks](../../pet-industry-specifics/grooming-funnel-benchmarks/_overview.md) for grooming).

## Step 4 — Size each gap in dollars

For each stage, ask: if this stage hit target and every later stage stayed as it is now, how many more new clients would have shown?

**Extra shows from fixing a stage = (target rate − actual rate) × people entering that stage × product of all later stage rates down to "showed".**

Then multiply by the value of a shown new client:

**Value per shown new client = first-visit ticket + (rebook rate × value of the remaining first year).**

Example of the value: $85 first groom + 52% rebook × $510 for six more visits = $350 (ticket and visits are unsourced estimates; replace with yours from [groomer-dollar-math](../../pet-industry-specifics/groomer-dollar-math/_overview.md)).

The rebook stage is sized separately: (target − actual) × shows × remaining first-year value.

The gaps are not additive. Fixing reach sends more people into a weak offer stage. Treat each number as "what this stage alone is worth".

## Step 5 — Check that the biggest gap is real

Before acting on the largest dollar gap, run three checks:

1. **Sample check.** Is the stage's denominator at least 30 people? If not, pool another month.
2. **Definition check.** Re-read ten rows. Were "offered" and "reached" marked consistently? Most first-pass diagnoses change after this.
3. **Mix check.** Did one unusual source (a Groupon, a viral post, a competitor closing) flood the month with low-intent leads? If so, compute the rates without it.

## Step 6 — Find the cause inside the stage

A rate tells you where. Three tools tell you why:

- **Reason codes.** Tally the codes for people lost at that stage. One code usually holds more than half.
- **Time and day cut.** For reach problems, sort missed calls and slow replies by hour and weekday. Leaks cluster: lunch, the 8–9 a.m. drop-off rush, Saturdays, after 5 p.m.
- **Direct observation.** Listen to ten recorded calls (check [call-recording-laws.md](../calling-texting-compliance/call-recording-laws.md) first), read ten message threads end to end, and run the [mystery shop](mystery-shop-your-own-business.md). For booking-page leaks, do the booking yourself on a phone on cellular data, following [friction-audit.md](../online-booking-flow/friction-audit.md).

Write the cause as one sentence with a number in it: "19 of 50 calls were missed; 13 of the 19 came between 8 and 10 a.m. when both staff are checking dogs in."

Then match it against [leak-symptoms-and-fixes.md](leak-symptoms-and-fixes.md).

## Step 7 — Choose one fix, set the re-count date

Rank candidate fixes with [prioritizing-fixes.md](prioritizing-fixes.md). Pick one stage. Write down:

- the fix and the date it starts,
- the one rate it should move and by how much,
- the re-count date (after at least 30 people have passed through that stage),
- what else you will not change in the meantime.

Log it in the [test log](../ab-testing-booking-funnel/test-log-template.md). A fix without a re-count is a hope.

## One-page worksheet

```
LEAK DIAGNOSIS — window: ________ to ________     Leads (people, bad fits removed): ____

                 Calls   Text/DM   Forms   Online bkg   TOTAL   Rate   Target   Gap
Leads            ____    ____      ____    ____         ____
Reached          ____    ____      ____    ____         ____    ___%   ___%     ___
Offered a slot                                          ____    ___%   ___%     ___
Booked                                                  ____    ___%   ___%     ___
Showed                                                  ____    ___%   ___%     ___
Rebooked                                                ____    ___%   ___%     ___

Value per shown new client: $____ first visit + (___% × $____) = $____
Biggest gap: stage ________  = ____ extra shows/month × $____ = $______/month
Checks passed?  sample ≥30 [ ]   definitions re-read [ ]   lead mix normal [ ]
Top reason code at that stage: __________ (____ of ____)
Cause in one sentence: ____________________________________________
Fix chosen: ______________________  Start: ______  Re-count on: ______
```

## How a groomer makes money with this

- Run steps 1–4 once and you will know which single stage is worth the most money. In the model salon in [worked-examples.md](worked-examples.md) that stage is worth about $2,300 a month in first-year client value (sales, not profit).
- Do step 6 before spending anything. Ten calls listened to will usually name the cause more precisely than any software report.
- Keep the worksheet. Next quarter's count against the same sheet is your proof that the fix paid, and a fair starting point for any front-desk bonus on behaviors you can score, paid through payroll after an overtime check ([incentives-and-scorecards.md](../front-desk-training-and-accountability/incentives-and-scorecards.md)).
