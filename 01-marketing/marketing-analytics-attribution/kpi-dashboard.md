---
title: KPI Dashboard Spec — Weekly Pulse and Monthly Channel Review
domain: marketing
type: marketing-analytics-attribution
angle: kpi-dashboard
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [metrics.md, how-did-you-hear.md, call-and-booking-attribution.md, scripts-and-templates.md, playbook.md, ../booking-funnel/metrics.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../retention-loyalty-memberships/metrics.md, ../marketing-budgeting-planning/channel-allocation.md, ../../02-pet-grooming/unit-economics/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# KPI Dashboard Spec

A concrete build in Google Sheets or Excel: four tabs, two views. The weekly view catches breakage; the monthly view moves money. All example figures are hypothetical.

## Tab 1: `Leads` (one row per new-client inquiry)

| Col | Header | Values |
|---|---|---|
| A | Date | Date of first contact |
| B | Client | Name or client ID |
| C | Contact | `call`, `text`, `online`, `dm`, `walk-in` |
| D | Source | From the fixed list in [how-did-you-hear.md](how-did-you-hear.md) (data-validation dropdown) |
| E | Detail | Referrer name, vet name, campaign |
| F | Tracked | Last-step from tools: `gbp`, `google-ads`, `lsa`, `website`, tracking-number name; blank if none |
| G | Booked | `Y` / `N` |
| H | Showed | `Y` / `N` / blank if upcoming |
| I | First ticket | Dollars paid at first visit |
| J | Rebooked | `Y` / `N` (next appointment set at or within 7 days of first visit) |
| K | Location | Store code or groomer (multi-location, multi-van) |

Only people who were not clients before go here. Regulars never do.

## Tab 2: `Spend` (one row per channel per month)

| A: Month (first day, e.g. 2027-03-01) | B: Channel (same names as Source list) | C: Dollars |
|---|---|---|

Include media, printing, postage, referral rewards paid, directory fees and any tool used for one channel only. Record agency fees on their own row so you can view cost with and without them.

## Tab 3: `Weekly` pulse (10 minutes, Monday)

One row per week. Put the week's Monday in column A.

| Col | Metric | Formula or source | Why |
|---|---|---|---|
| B | New-client leads | `=COUNTIFS(Leads!$A:$A,">="&$A2,Leads!$A:$A,"<"&$A2+7)` | Demand |
| C | Leads booked | `=COUNTIFS(Leads!$A:$A,">="&$A2,Leads!$A:$A,"<"&$A2+7,Leads!$G:$G,"Y")` | |
| D | Lead-to-booking rate | `=IFERROR(C2/B2,"")` | Phone and booking-flow health |
| E | Source blank | `=COUNTIFS(Leads!$A:$A,">="&$A2,Leads!$A:$A,"<"&$A2+7,Leads!$D:$D,"")` | Data quality; chase today |
| F | Missed calls | Phone system, typed in | Leak and tracking gap |
| G | GBP calls + website clicks | GBP Performance, typed in | Early warning on visibility |
| H | Ad spend, week to date | Ad platforms, typed in | Catch a stopped or runaway account |
| I | New reviews | GBP, typed in | Feeds local ranking; see [reviews-reputation](../reviews-reputation/review-request-system.md) |
| J | Days until next open slot | Calendar, typed in | Capacity: if over about 3 weeks, acquisition is not the constraint (unsourced threshold) |

Add conditional formatting: red when E > 0, when B is under half its 8-week average (`=B2<0.5*AVERAGE(B$2:B$9)` adjusted to your rows), or when H is $0 on an active channel.

The weekly view is for spotting change, not for ranking channels. Do not move budget on one week.

## Tab 4: `Monthly` channel review (30 minutes, first Monday)

Put the month's first day in `$B$1`. Column A lists each channel, exactly as spelled in the Source list, starting at row 4.

| Col | Metric | Formula (row 4) |
|---|---|---|
| B | Leads | `=COUNTIFS(Leads!$D:$D,$A4,Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1))` |
| C | Booked | `=COUNTIFS(Leads!$D:$D,$A4,Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$G:$G,"Y")` |
| D | New clients (showed) | `=COUNTIFS(Leads!$D:$D,$A4,Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$H:$H,"Y")` |
| E | Spend | `=SUMIFS(Spend!$C:$C,Spend!$B:$B,$A4,Spend!$A:$A,$B$1)` |
| F | Cost per lead | `=IFERROR(E4/B4,"")` |
| G | Cost per new client | `=IFERROR(E4/D4,"")` |
| H | Lead-to-client rate | `=IFERROR(D4/B4,"")` |
| I | First-visit revenue | `=SUMIFS(Leads!$I:$I,Leads!$D:$D,$A4,Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1))` |
| J | First-visit revenue per $1 spent | `=IFERROR(I4/E4,"")` |
| K | Rebook rate | `=IFERROR(COUNTIFS(Leads!$D:$D,$A4,Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$J:$J,"Y")/D4,"")` |
| L | Share of new clients | `=IFERROR(D4/SUM(D$4:D$20),"")` |

Totals row: sum B to E and I; compute F, G, H, J from the totals, not by averaging the rows. Total G is your blended cost per new client.

Notes:

- Leads are counted in the month of first contact, even if the first groom falls in the next month. Re-open last month's table at each review to pick up late "Showed" and "Rebooked" values.
- For a rolling quarter, copy the tab and replace `EDATE($B$1,1)` with `EDATE($B$1,3)` in the Leads formulas, and change the spend formula to `=SUMIFS(Spend!$C:$C,Spend!$B:$B,$A4,Spend!$A:$A,">="&$B$1,Spend!$A:$A,"<"&EDATE($B$1,3))`. Judge channels on this view.
- Zero-spend channels (referral without rewards, drive-by) show blank cost; they still matter in column L.

### Example output (hypothetical salon, one month)

| Channel | Leads | New clients | Spend | Cost / new client | First-visit rev | Rebook |
|---|---|---|---|---|---|---|
| Referral | 12 | 10 | $100 | $10 | $870 | 80% |
| Google (search/maps) | 14 | 9 | $0 | | $760 | 67% |
| Google Ads | 16 | 8 | $600 | $75 | $650 | 50% |
| Local Services Ads | 12 | 7 | $300 | $43 | $590 | 57% |
| Postcard | 4 | 2 | $400 | $200 | $150 | 50% |
| Drove by | 5 | 4 | $0 | | $330 | 75% |
| Facebook / Instagram | 6 | 3 | $200 | $67 | $240 | 33% |
| Unknown | 3 | 2 | | | $170 | 50% |
| **Total** | **72** | **45** | **$1,600** | **$36** | **$3,760** | **62%** |

## Header block: six numbers at the top of the monthly tab

| KPI | Formula | Compare to |
|---|---|---|
| New clients | Total D | Same month last year; capacity |
| Blended cost per new client | Total E / Total D | Your allowable figure from [allowable-acquisition-cost.md](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md) |
| Lead-to-client rate | Total D / Total B | Prior 3 months |
| Marketing spend as % of revenue | Total E / month revenue | Your budget rule in [budget-sizing](../marketing-budgeting-planning/budget-sizing.md) |
| New-client rebook rate | Rebooked Y / Total D | Prior 3 months; see [rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md) |
| Unknown + Other share | (Unknown + Other new clients) / Total D | Under 10% to 15% (unsourced target) |

## Decision rules to write under the table

Set your own thresholds; these are a starting structure, with the dollar limits coming from the CLV files, not from this one.

- **Cut or pause**: cost per new client above your allowable figure for three straight months, with enough data to tell. Two tests: spend has reached three times your allowable cost with no client at all, or the gap passes the count check in [monthly-marketing-review-template.md](monthly-marketing-review-template.md).
- **Grow by 20% to 30%**: cost per new client under half the allowable figure, rebook rate at or above shop average, and open capacity.
- **Fix before judging**: lead-to-client rate under half the shop average. The channel sends leads; the phone or booking step is losing them ([booking-funnel](../booking-funnel/funnel-map-and-leak-audit.md)).
- **Hold**: everything else, and anything with too little data.
- **Stop buying leads**: next open slot more than about 3 weeks out. Shift effort to price, retention and capacity ([growth-strategy-frameworks](../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md)).

Log each decision with date, reason and the number that triggered it.

## Quarterly add-on: quality by source

For new clients first seen 4 to 6 months ago, by source: share with a second visit, visits to date, revenue to date. Formula pattern: export visit history from booking software, then `=SUMIFS(Visits!Revenue, Visits!ClientID, ...)` joined to the Leads tab by client ID. Method and interpretation: [cohort-analysis.md](../customer-lifetime-value-unit-economics/cohort-analysis.md).

## Multi-location and multi-van

Add `Leads!$K:$K,<store code>` as an extra criterion pair in every COUNTIFS/SUMIFS, and a location column in Spend. One monthly tab per location plus a roll-up. Compare locations on lead-to-client rate and cost per new client, not raw lead counts.

## When to move off a spreadsheet

Stay in Sheets until either the lead log passes a few hundred rows a month or three or more people need live views. Then connect the same sheet to Data Studio (formerly Looker Studio) rather than rebuilding. Options: [tools-and-vendors.md](tools-and-vendors.md).

## How a groomer makes money with this

- Build the four tabs this week; the formulas above are copy-ready and the whole thing costs nothing.
- Use the Monday pulse to catch a stalled ad account or a spike in missed calls within seven days, protecting both spend and leads.
- At each monthly review, apply the decision rules and write down one decision, even if it is Hold. Move money only with enough data and open slots.
- Use the "days until next open slot" figure to decide when to stop paying for leads and raise prices instead.
