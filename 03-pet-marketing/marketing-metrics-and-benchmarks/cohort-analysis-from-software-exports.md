---
title: Cohort Analysis from a Grooming Software Export
domain: pet-marketing
type: marketing-metrics-and-benchmarks
angle: cohort-analysis-from-software-exports
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, tracking-sources.md, ltv-and-cac-worked-examples.md, kpi-definitions.md, monthly-scorecard.md, ../rebooking-and-retention/metrics.md, ../rebooking-and-retention/churn-diagnosis.md, ../grooming-marketing-software-stack/migration-and-data.md, ../marketing-compliance-and-legal/client-data-privacy.md, ../../05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment/first-visit-kpis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Cohort Analysis from a Software Export

A cohort is a group of pets that started in the same period. Following one group forward answers the questions an average hides: how many new pets came back, which source and which groomer they came back for, and what a new pet is really worth to you. It takes one export and about two hours the first time (unsourced estimate).

Use it to replace the assumed second-visit rate (s), visits per year (v) and retention (r) in [ltv-and-cac-worked-examples.md](ltv-and-cac-worked-examples.md) with your own.

## Why not just read the built-in report?

Because software reports define "returning" differently, and few say so on the screen.

| Report | How it counts | What goes wrong |
|---|---|---|
| MoeGo client reports | New means one appointment in the date range; returning means more than one; a client who visits twice in the range is counted twice in the client-type counts ([MoeGo help](https://help.moego.pet/en/articles/14191867-client-pet-summary-report)) | A six-year client with one visit in the range can look new, and the rows do not add up to your client count |
| MyTime retention report | Clients who return within 30, 45, 60 or 90 days, to **any** staff member unless you turn on the same-staff filter ([MyTime help](https://help.mytime.com/support/solutions/articles/31000174426-client-retention-report)) | At 30 days, every six-week client is "lost" |

Neither is wrong. They answer a different question from "did this new dog come back?"

## Step 1: export the right rows

Export **appointments**, not clients, for as far back as the software allows. One row per appointment:

| Column | Field | Notes |
|---|---|---|
| A | Pet ID | Not the name. If the export has only client ID, use client ID plus pet name |
| B | Appointment date | A real date, not text |
| C | Status | Completed, no-show, cancelled |
| D | Service | Haircut, bath, walk-in |
| E | Price | After discount, before tip and tax |
| F | Groomer | |
| G | Source | "How did you hear about us?" Often stored on the client record; join it by ID |

Delete names, phone numbers, emails and addresses before the file goes to anyone else or into an AI tool ([client-data-privacy](../marketing-compliance-and-legal/client-data-privacy.md)). Getting data out of each system is covered in [migration-and-data](../grooming-marketing-software-stack/migration-and-data.md).

**Three clean-ups that change the answer:**

1. **Add-ons on separate lines.** If one visit makes three rows, combine them by pet and date, or every new dog will appear to have visited three times.
2. **History that starts too late.** If the export begins in January 2024, a client since 2019 looks new in 2024. Ignore the first 12 months of the export when picking cohorts, or use the "client since" date.
3. **Walk-in nail trims.** Decide once whether they count. A separate cohort for nail-only pets is cleanest.

## Step 2: build one row per pet

On a second sheet named `Pets` (formulas work in Google Sheets and current Excel; the first sheet is named `Export`):

| Column | Meaning | Formula in row 2 |
|---|---|---|
| A | Pet ID | `=UNIQUE(FILTER(Export!A2:A9999,Export!C2:C9999="Completed"))` |
| B | First visit | `=MINIFS(Export!B:B,Export!A:A,A2,Export!C:C,"Completed")` |
| C | Second visit (0 if none) | `=MINIFS(Export!B:B,Export!A:A,A2,Export!C:C,"Completed",Export!B:B,">"&B2)` |
| D | Cohort month | `=TEXT(B2,"yyyy-mm")` |
| E | Back within 24 weeks? | `=IF(AND(C2>0,C2-B2<=168),1,0)` |
| F | Old enough to judge? | `=IF(TODAY()-B2>=168,1,0)` |
| G | Visits in first 12 months | `=COUNTIFS(Export!A:A,A2,Export!C:C,"Completed",Export!B:B,"<="&B2+365)` |
| H | Revenue in first 12 months | `=SUMIFS(Export!E:E,Export!A:A,A2,Export!C:C,"Completed",Export!B:B,"<="&B2+365)` |
| I | First groomer | `=INDEX(FILTER(Export!F$2:F$9999,(Export!A$2:A$9999=A2)*(Export!B$2:B$9999=B2)),1)` |
| J | Source | Same as I, with column G |

Enter A once; copy B to J down. Then the headline number is:

`Second-visit rate = SUMIFS(E:E,F:F,1) / SUM(F:F)`

**Why 24 weeks?** It is long enough to catch an eight-week dog that skipped one visit and a quarterly bath dog. It matches the 12-to-24-week window in [rebooking metrics](../rebooking-and-retention/metrics.md), taken at its mature end. A pet that is only ten weeks old cannot have failed yet, so column F keeps it out.

## Step 3: a worked cohort (illustrative numbers)

A two-groomer salon exports in December 2026 and takes every pet whose first visit fell between January and June 2025, so all have a full 12 months behind them.

| Measure | Result |
|---|---|
| New pets | 110 |
| Back within 24 weeks | 58 (**52.7%**) |
| Visits in first 12 months, all 110 | 372 (**3.38** per new pet) |
| Visits per year among those who came back | (372 - 52) / 58 = **5.5** |
| Revenue in first 12 months | $31,992 ($86 a visit) |
| 12-month contribution at 45% | $14,396, or **$131 per new pet** |

The shared model assumes 55%, 6 visits and $143. This salon is a little below it on both, so its safe acquisition cost is a little lower too.

**Cut by source:**

| Source | New pets | Returned | Rate | Likely true range (95%) |
|---|---|---|---|---|
| Referral | 35 | 24 | 69% | 52% to 81% |
| Walk-by | 20 | 10 | 50% | 30% to 70% |
| Google | 40 | 18 | 45% | 31% to 60% |
| Yelp | 15 | 6 | 40% | 20% to 64% |

**Cut by first groomer:**

| Groomer | New pets | Returned | Rate | Likely true range (95%) |
|---|---|---|---|---|
| A | 62 | 40 | 65% | 52% to 75% |
| B | 48 | 18 | 38% | 25% to 52% |

What this salon may conclude:

- **The groomer gap is real enough to act on.** A 27-point difference on groups this size is about 2.9 standard errors, unlikely to be luck.
- **Yelp against Google is not.** The ranges overlap almost entirely. Changing the ad budget on 45% against 40% would be guessing.
- **Check the mix first.** If groomer B gets the matted walk-ins and one-off shave-downs, the gap is about dogs, not skill. Compare the same service before talking to anyone.

**What the fix is worth.** Lifting B's rate from 38% to 50% keeps 6 more pets from this half-year. Each adds 4.5 further visits in the first year at $38.70 of contribution: 6 x 4.52 x $38.70 = **$1,049**, or about $2,100 for a full year of new pets, before any later years.

## Step 4: turn it into your own LTV

You also need r, the share of regulars who are still regulars a year later: pets with two or more visits in months 1 to 12 that have at least one visit in months 13 to 24, divided by all pets with two or more visits in months 1 to 12. Only cohorts at least 24 months old qualify.

Suppose this salon finds 72%. Using the formula in the shared file with s = 52.7%, v = 5.5 (unrounded 5.52), r = 72%:

- First-year visits: 3.38. Five-year visits: 8.85.
- Five-year contribution: 8.85 x $38.70 = **$343** per new pet, against $402 in the shared base case.

One third of $343 is $114, so the shared file's suggested $50 to $75 acquisition ceiling still holds.

## Step 5: watch interval drift

Clients rarely quit; they stretch. For each completed visit, compute weeks since that pet's previous visit, then take the **median** by quarter, haircut dogs only. Sort `Export` by pet, then date, and use `=IF(A3=A2,(B3-B2)/7,"")`.

If 300 haircut dogs move from a median of 7.1 weeks to 7.9, each makes 0.74 fewer visits a year. At $86 that is about **$19,100** of revenue, with no client marked as lost. The median matters because one dog returning after 14 months would drag an average.

## Rules for small numbers

| Group size | What you can do |
|---|---|
| Under 20 | Nothing. Pool it with another quarter |
| 20 to 50 | Act only on gaps of about 25 points or more |
| 50 to 100 | Act on gaps of about 20 points |
| Over 200 | Gaps of about 10 points mean something |

These thresholds are approximate (my arithmetic, at rates near 50%). A solo groomer taking 60 new dogs a year should run one cohort a year and skip the cuts by source.

## Decision rules

| If you see | Do this |
|---|---|
| Second-visit rate under 45% | Stop buying leads; fix the first visit and checkout ([first-visit-to-standing-appointment](../../05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment/checkout-rebook-playbook.md)) |
| One source 25+ points worse on 30+ pets | Cut its spend, or change the promise that attracts those clients |
| One groomer far below on similar dogs | Pair them for a week with the best rebooker; do not dock pay on one cohort |
| Good second visit, weak year two | Interval and price problem: see [churn-diagnosis](../rebooking-and-retention/churn-diagnosis.md) |
| Median interval up half a week or more | Pre-book at checkout and add a maintenance visit |

## Routine

- **Quarterly:** paste a fresh export, read the newest mature cohort, record second-visit rate and median interval on the [scorecard](monthly-scorecard.md).
- **Yearly:** recompute s, v, r and your LTV, then reset the acquisition ceiling.
- **Groups:** same sheet, plus a Location column. Compare locations on identical definitions or not at all.

## How a groomer makes money with this

1. This week, export appointments and find one number: the second-visit rate of new pets from 6 to 12 months ago. Under 45% means money is leaking before marketing starts.
2. Call the owners in the last mature cohort who never came back, if their visit was under 18 months ago ([US](../../05-lead-conversion/general/calling-texting-compliance/fundamentals.md) and [Canadian](../marketing-compliance-and-legal/canada-marketing-rules.md#calling-lapsed-clients) do-not-call limit). Email older ones; in Canada, only within two years or with consent. If 5 of the example's 52 dogs return as regulars at 5.5 visits and $86, that is about $2,370 of revenue a year, about $1,060 of it kept.
3. Fix the weakest first-visit groomer or service before buying more leads.
4. Replace the assumed $402 with your own LTV and cap acquisition cost from it.
5. Watch the median interval each quarter; a drift of under a week can cost more than losing a dozen clients.
