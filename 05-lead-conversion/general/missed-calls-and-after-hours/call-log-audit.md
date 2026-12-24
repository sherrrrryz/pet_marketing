---
title: The one-month call log audit
domain: lead-conversion
layer: general
type: missed-calls-and-after-hours
angle: call-log-audit
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, revenue-impact.md, missed-call-data.md, voicemail-and-callback-scripts.md, ../speed-to-lead/measuring-response-time.md, ../phone-call-handling/call-tracking-tools.md, ../funnel-leak-diagnosis/diagnostic-framework.md, ../funnel-metrics-and-benchmarks/standard-assumptions.md, ../../pet-industry-specifics/grooming-funnel-benchmarks/new-vs-existing-call-mix.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# The one-month call log audit

The 20-minute check in [fundamentals](fundamentals.md) looks at one week. This is the full version: one month, one row per caller, one dollar figure at the end. Allow two to three hours the first time and about one hour after that `(unsourced estimate)`.

The key idea is to **count people, not calls**. One person who rings four times and finally gets through is one lead reached, not three missed leads.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Step 1: get a log that shows missed calls

| Source | What to know |
|---|---|
| Business phone app or VoIP | Best. In Quo, for example, only the workspace owner can export; the CSV arrives by email within 24 hours, the link lasts 72 hours, and it carries timestamps, duration and participants but no recordings ([Quo help](https://support.quo.com/core-concepts/administration/export)) |
| Call-tracking platform | Good, but covers only calls to tracking numbers |
| Mobile carrier account | Use with care. C Spire, one regional carrier, shows incoming and outgoing calls for the current and four previous billing cycles, and its help page does not mention missed calls ([C Spire](https://www.cspire.com/web/help/wireless/how-to-view-your-usage-logs-for-calls-text-messages-and-data-sessions)). Test yours: ring your line, do not answer, and see whether it is listed |
| The handset's recent-calls list | Shows missed calls but holds limited history. Screenshot it weekly |

If nothing shows missed calls, start a paper tally or a business line now and run the audit in a month.

Pick a full calendar month without a holiday closure. Export inbound **and** outbound calls, plus the text log, because call-backs and text replies are half the answer.

## Step 2: clean it

1. Sort by phone number, then by time.
2. Mark known clients by matching numbers to your booking software. Set them aside but keep the count.
3. Mark spam: silent calls, repeat robocall numbers, sales calls.
4. For unknown numbers you cannot place, check voicemail and texts, then search the number in your client list again.
5. What is left is **possible new leads**. Give each number one row, however many times it rang.

## Step 3: fill one row per number

| Column | What goes in |
|---|---|
| A | Phone number (last four digits are enough) |
| B | Date and time of first call |
| C | Weekday |
| D | Hour block |
| E | Open or closed at that time |
| F | First call answered? Y/N |
| G | Voicemail? Y/N |
| H | Minutes until your first call or text back (blank if never; do not count automatic texts) |
| I | Outcome code |
| J | Booked? Y/N/unknown |

**Outcome codes (choose one):**

| Code | Meaning |
|---|---|
| A | Answered on the first call |
| R | Missed, then the caller rang again and got through |
| B | Missed, then you called or texted and had a real exchange |
| T | Missed, you tried, and never reached them |
| N | Missed, and nobody tried |

T and N are both lost leads, but they need different fixes. N is a habit problem. T is usually a speed problem.

## Step 4: tally

```
CALL LOG AUDIT    Month: ________     Open hours: ________

Inbound calls, total                     ____
 – existing clients                      ____
 – spam, vendors, wrong numbers          ____
 = calls from possible new leads         ____
Unique numbers (LEADS)                   ____

                    Open hours   Closed   Total   % of leads
A  Answered first     ____        ____     ____     ____%
R  Rang again         ____        ____     ____     ____%
B  We got them back   ____        ____     ____     ____%
T  Tried, no contact  ____        ____     ____     ____%
N  Nobody tried       ____        ____     ____     ____%

First-call answer rate  = A ÷ leads                   ____%
Recovery rate           = (R + B) ÷ (R + B + T + N)   ____%
Never reached           = (T + N) ÷ leads             ____%
Left a voicemail        = G ÷ all missed              ____%
Median minutes to call back                           ____
```

**Missed first calls by hour** (tally marks):

```
            Mon  Tue  Wed  Thu  Fri  Sat
Before open ___  ___  ___  ___  ___  ___
8–10        ___  ___  ___  ___  ___  ___
10–12       ___  ___  ___  ___  ___  ___
12–2        ___  ___  ___  ___  ___  ___
2–4         ___  ___  ___  ___  ___  ___
4–close     ___  ___  ___  ___  ___  ___
After close ___  ___  ___  ___  ___  ___
```

## Step 5: compare with care

Phone vendor Quo reports these figures for small businesses on its platform:

- 53% of inbound calls that rang through to a person were answered live, across 38.9 million calls. After a miss, 18% of first-time callers rang again and 15% of callers left a voicemail ([Quo, 2026](https://www.quo.com/blog/business-call-answer-rate/)).
- 31% of missed calls got a call back within 48 hours, and one not returned the same day was unlikely to be returned at all ([Quo](https://www.quo.com/blog/small-business-callback-statistics/)).

Those count calls and include existing clients. Yours counts new people. Use them as a rough yardstick; your own next audit is the better comparison.

## Step 6: put a dollar figure on it

Lost first-year revenue = (T + N) × share who would have booked × $322 per booked client

The $322 is the canonical figure from [standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md). It already allows for no-shows.

## Worked example (illustrative)

A two-groomer salon logs 210 inbound calls in a month. It removes 96 from existing clients and 24 spam or vendor calls. The 90 left came from **72 unique numbers**.

| Code | Leads | Share |
|---|---|---|
| A Answered first | 41 | 57% |
| R Rang again | 5 | 7% |
| B Got them back | 9 | 13% |
| T Tried, no contact | 4 | 6% |
| N Nobody tried | 13 | 18% |

- First-call answer rate: 41 ÷ 72 = 57%.
- Recovery rate: 14 ÷ 31 = 45%.
- Never reached: 17 ÷ 72 = 24%.
- Dollar figure, assuming 60% would have booked `(unsourced estimate)`: 17 × 0.60 = 10.2 bookings × $322 = **$3,284 for the month**, about $1,377 in margin at $135 a booking.

Thirteen of the 17 lost leads were never tried. The first fix is a call-back rule, which is free. An answering service would treat a problem this shop has not yet attempted to solve.

A year at that rate is about $39,400 in revenue, but only if the shop has room for ten more new clients a month. If not, cap the figure at your open slots.

## Step 7: choose one fix

| What the tally shows | First fix |
|---|---|
| N is the largest lost group | Same-day call-back rule with a named owner ([scripts](voicemail-and-callback-scripts.md)) |
| T is large, slow call-backs | Automatic text within a minute ([text-back](missed-call-text-back.md)) |
| Misses bunch in one or two hour blocks | A phone backup for those hours |
| Most misses are after closing | [After-hours playbook](after-hours-playbook.md) |
| Misses spread all day and recovery is already good | Price an [answering service or AI](answering-services-and-ai.md) |
| Answer rate is good, few book | The problem is on the call: [recorded call audit](../funnel-leak-diagnosis/recorded-call-and-thread-audit.md) |

Write down the fix, the start date and the date of the next audit. Repeat after one full month, then every quarter.

## Mistakes that spoil the count

- Counting an automatic text as a call-back.
- Counting calls instead of people, which inflates the miss rate.
- Leaving in existing clients, who will ring again and flatter recovery.
- Changing the outcome codes between audits.
- Auditing the month after you fixed something and calling it the baseline.

## How a groomer makes money with this

- Export last month's log today and code it with A, R, B, T and N.
- Before closing the file, call every N from the past two weeks. A hurt or unwell pet: vet now, no slot. Otherwise ask about bites, health, age and vaccines, then offer two times.
- Fix the largest lost group first. In the example, trying the 13 untouched leads costs nothing.
- Re-run the audit in a month and compare never-reached leads. Each one saved from T or N is worth about $193 in expected first-year revenue (0.60 × $322).
