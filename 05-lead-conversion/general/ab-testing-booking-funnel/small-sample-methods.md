---
title: Small-sample test methods for 20–100 leads a month
domain: lead-conversion
layer: general
type: ab-testing-booking-funnel
angle: small-sample-methods
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, test-log-template.md, test-backlog.md, mistakes.md, ../funnel-leak-diagnosis/mystery-shop-your-own-business.md, ../lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../front-desk-training-and-accountability/call-review-and-coaching.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Small-sample test methods for 20–100 leads a month

[fundamentals.md](fundamentals.md) shows why a classic A/B test is out of reach. This file gives the designs and decision rules that work at small volume. The probability tables were calculated by the author (binomial and beta-binomial arithmetic); they are standard statistics, not a published benchmark, and the thresholds are judgment calls explained below.

## Step 1 — Pick the design

| Design | How it works | Use for | Main weakness |
|---|---|---|---|
| **Alternating weeks (A-B-A-B)** | Version A in weeks 1 and 3, version B in weeks 2 and 4; continue in pairs until the planned lead count | Scripts, reply templates, follow-up cadence, voicemail greeting, offers, anything you can switch on a Monday | A holiday or ad burst landing in one version's weeks |
| **Per-lead alternation** | Odd-numbered leads in the tracker get A, even get B; or A on odd calendar dates, B on even | Text and DM templates, first-reply wording, quote format | Staff must follow the assignment, not choose who gets which |
| **Before / after** | A fixed period on A, then the same length on B | One-way changes: new booking software, new phone system, removing a form step, a deposit policy | Anything else that changed between the periods |
| **Software split** | The tool sends half of visitors to each version | Booking pages and landing pages, when your builder supports it and volume is in the thousands | Rarely enough traffic; see the sample table in fundamentals |
| **Location split** | Some locations get B, matched locations keep A | Multi-location groups | Locations differ; needs four or more sites |

Prefer alternating weeks over before/after whenever the change can be switched back. Alternation spreads seasonality, weather, ad spend and staffing across both versions.

**Making before/after less misleading**

- Use whole weeks and the same number of each weekday in both periods.
- Avoid periods containing a holiday, a price change, a new ad campaign or a staff change. If unavoidable, write it in the log.
- Check the same two periods last year. If "after" was better than "before" last year too, part of your lift is the season.
- Do not start a test because last month was terrible. Terrible months are usually followed by more ordinary ones whatever you do (regression to the mean), and the change will take the credit.

## Step 2 — Pick the nearest measure

Choose the step the change acts on directly, and record final bookings as a secondary line.

| Change | Primary metric | Why not final bookings |
|---|---|---|
| Offer sentence on calls | Offered a slot ÷ reached | Every reached lead yields a data point |
| First-reply template | Leads who reply back ÷ leads sent the template | Reply happens within hours |
| Missed-call text-back | Missed callers reached ÷ missed callers | Isolates the group affected |
| Follow-up cadence | Unbooked leads who later book ÷ unbooked leads | Only unbooked leads are affected |
| Reminder sequence | Showed ÷ booked (first-timers) | Change acts after booking |
| Booking-page change | Completed ÷ started | Site traffic to final booking is too diluted |

Optimizely gives the same advice for low-traffic websites: track the action on the changed step instead of a conversion several steps later ([Optimizely documentation](https://docs.optimizely.com/experimentation-strategy/docs/test-tips-for-low-traffic-sites)).

Always add one guardrail. A deposit may raise the show rate and cut bookings; a harder close may raise bookings and cut the show rate. Record booked × show rate, or kept appointments per 100 leads, alongside the primary metric.

## Step 3 — Fix the size before starting

Plan for **30 to 40 leads per version** on the primary metric, with a hard maximum of 60 per version. Below 20 per version do not calculate anything; describe what you saw and move on. Write the planned number in the log before the first lead.

## Step 4 — Read the result

### Lookup: how big a difference must be

If A and B are truly identical at a 40% rate, how often does B come out ahead by at least this much, purely by chance?

| Leads per version | B ahead by | That is | Happens by chance |
|---|---|---|---|
| 20 | 4 or more bookings | 20 points | 13% of the time |
| 30 | 5 or more | 17 points | 12% |
| 30 | 6 or more | 20 points | 7% |
| 40 | 4 or more | 10 points | 21% |
| 40 | 6 or more | 15 points | 11% |
| 40 | 8 or more | 20 points | 4% |
| 60 | 6 or more | 10 points | 15% |
| 60 | 9 or more | 15 points | 6% |

A 10-point lead on 40 leads per version is something chance produces one time in five. Fifteen to twenty points is where a result starts to mean something.

### The chance-of-better number

A more direct summary is the probability that B's true rate is higher than A's, given the counts. In a spreadsheet, with bookings and leads for each version:

```
pA = bookingsA / leadsA
pB = bookingsB / leadsB
z  = (pB - pA) / SQRT( pA*(1-pA)/leadsA + pB*(1-pB)/leadsB )
chance B is better = NORM.S.DIST(z, TRUE)
```

This normal approximation is within a point or two of the exact Bayesian calculation for 30 or more leads per version. Examples (exact values):

| A | B | Chance B is better |
|---|---|---|
| 16 of 40 (40%) | 20 of 40 (50%) | 81% |
| 16 of 40 (40%) | 22 of 40 (55%) | 91% |
| 16 of 40 (40%) | 24 of 40 (60%) | 96% |
| 12 of 30 (40%) | 16 of 30 (53%) | 85% |
| 12 of 30 (40%) | 19 of 30 (63%) | 96% |
| 8 of 20 (40%) | 13 of 20 (65%) | 94% |
| 24 of 60 (40%) | 32 of 60 (53%) | 93% |

"Chance B is better" says nothing about how much better. 96% sure B beats A is compatible with a true lift of 3 points or 35. Expect the true lift to be smaller than the one you observed; winners picked from noisy data flatter themselves.

### Decision thresholds

Match the bar to the cost of a wrong decision.

| Situation | Adopt B when chance of better is at least | Reasoning |
|---|---|---|
| B is free and reversible (wording, a template, order of questions) | 80% | A wrong adoption costs nothing; a missed improvement costs bookings |
| B costs money or staff time every month (a tool, extra follow-up labor) | 90% | You are paying for it |
| B is hard to undo or risks goodwill (deposit, price display, removing phone booking) | 95%, plus the guardrail not worse, plus a repeat | Mistakes are expensive |
| B is worse or equal on the primary metric at the end | Keep A | No further analysis needed |

What these rules do, with 40 leads per version and a true baseline of 40% (author's calculation):

| Rule | Adopts a useless B | Adopts a B that is truly +10 points | Truly +15 | Truly +20 |
|---|---|---|---|---|
| 80% | 21% of the time | 55% | 72% | 85% |
| 90% | 10% | 37% | 55% | 72% |
| 95% | 5% | 22% | 37% | 55% |

Two lessons. At the strict 95% rule, a small shop misses a genuine 20-point improvement almost half the time, which is why strictness is not automatically a virtue here. And at the relaxed 80% rule, one adopted change in five does nothing, which is acceptable only for free, reversible changes.

## Step 5 — A simple sequential plan

Peeking weekly and stopping at the first good reading is how false wins are manufactured ([Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)). A disciplined version allows exactly one early look:

1. Plan 40 per version. Schedule one look at 20 per version.
2. At the halfway look, stop early only if the chance B is better is **98% or higher** (adopt) or **10% or lower** (abandon, B is clearly worse). Anything between, continue without discussing it.
3. At 40 per version, apply the threshold from the table above.
4. If the result is between 70% and the threshold, you may extend once to 60 per version. Decide at 60 with the same threshold and stop regardless.

The stricter halfway bar follows the logic of Miller's table, in which each additional look requires a tighter threshold to keep the overall false-positive rate where you set it (two looks need roughly 2.2% instead of 5% in his example). The 98% and 10% figures are a conservative simplification by the author, not an exact group-sequential boundary.

## Step 6 — When numbers cannot settle it

Under about 20 leads per version, or when the result is inconclusive after 60, use evidence that does not need a sample:

- **Listen and read.** Five calls or threads under each version. Do leads respond differently at the changed moment? ([call-review-and-coaching.md](../front-desk-training-and-accountability/call-review-and-coaching.md))
- **Mystery shop both versions.** ([mystery-shop-your-own-business.md](../funnel-leak-diagnosis/mystery-shop-your-own-business.md))
- **Ask.** "What nearly stopped you booking?" to ten new clients at pickup.
- **Tie-break on cost.** If you cannot tell the versions apart, keep whichever is cheaper, simpler or kinder to staff, and stop testing it.

An inconclusive result is still a finding: the effect, if any, is too small to matter at your volume.

## Worked example

A salon with 80 leads a month tests a two-slot offer sentence (said only after the bite, health, age and vaccine questions, in both versions) against its usual open-ended "when were you thinking?" using alternating weeks. Primary metric: booked ÷ reached. Planned: 40 reached leads per version. The full log entry for this test is the filled example in [test-log-template.md](test-log-template.md).

- Planned early look (after two weeks of each version): A 11 of 27, B 15 of 26. Chance B is better is about 89%. Between 10% and 98%, so continue.
- End (40 each): A 16 of 40 (40%), B 24 of 40 (60%). z = 0.20 ÷ √(0.24/40 + 0.24/40) = 0.20 ÷ 0.110 = 1.83; chance B is better is 96%.
- Guardrail: show rate A 14 of 16, B 21 of 24 (both 88%). No worse.
- Decision: free and reversible, threshold 80%, adopt.
- Expected value: planning on half the observed lift (10 points instead of 20), 53 reached leads a month × 0.10 × 0.85 show = 4.5 more kept first appointments a month, about $380 in first visits at $85 and about $1,580 in first-year revenue at $350 each, of which you keep about 42% (unsourced estimates; derivation in [worked-examples.md](../funnel-leak-diagnosis/worked-examples.md)).

## How a groomer makes money with this

- Use alternating weeks for every wording or cadence change. It needs no software, only a note on the calendar saying which version this week is.
- Put the four spreadsheet lines above into your tracker so the chance-of-better number updates itself; read it only at the planned look and the planned end.
- Adopt free, reversible changes at 80% and move on. Spend your caution on deposits, pricing display and anything that costs money monthly.
