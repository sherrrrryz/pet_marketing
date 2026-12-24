---
title: KPI dashboard in a spreadsheet - a four-tab build with copy-paste formulas and a weekly AI analyst note
domain: ai
type: ai-business-planning-and-finance
angle: kpi-dashboard-in-a-spreadsheet
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, pnl-analysis-prompts.md, break-even-and-capacity-models.md, ../grooming-software-ai-features/_overview.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../../data-and-integrations/_overview.md, ../../no-code-workflows/_overview.md, ../../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../../02-pet-grooming/capacity-scheduling/metrics.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/_overview.md, ../../../06-skills/analytics-and-reporting/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# KPI dashboard in a spreadsheet

Which numbers to watch, and their targets, are set out in [02-pet-grooming/unit-economics/kpi-dashboard](../../../02-pet-grooming/unit-economics/kpi-dashboard.md): twelve KPIs, five of them weekly. This file builds those into a Google Sheet (the formulas also work in Excel) and adds a weekly AI "analyst note". Build time is two to three hours once, then about ten minutes a week (unsourced estimate).

Why a spreadsheet and not the reports inside your booking software: the software shows revenue and appointments, but none of the grooming platforms I know of calculates contribution per dog, break-even dogs per day or margin of safety, because those need your pay plan and fixed costs (model knowledge; check your own platform's reports first, see [grooming-software-ai-features](../grooming-software-ai-features/_overview.md)).

## The four tabs

| Tab | What it holds | Who fills it |
|---|---|---|
| `Appts` | One row per appointment, pasted from the weekly export | Export from booking software |
| `Days` | One row per groomer per day worked | You, 1 minute a day, or the schedule export |
| `Inputs` | Pay plan, costs, targets | You, once; update quarterly |
| `Weekly` | One row per week, all formulas | Nobody. It calculates |

### Tab `Appts` (columns)

| A | B | C | D | E | F | G | H | I |
|---|---|---|---|---|---|---|---|---|
| Date | Groomer | Status | Grooming $ | Add-on $ | Rebooked (Y/N) | New client (Y/N) | Minutes on dog | Zip |

`Status` must be one of: `Completed`, `No-show`, `Late cancel`, `Cancelled`. Leave out client and pet names, phones, emails, addresses and notes; the dashboard does not need them. If your export uses different status words, ask the assistant for a formula column that maps them.

### Tab `Days`

| A | B | C | D | E | F |
|---|---|---|---|---|---|
| Date | Groomer | Day worked (1 or 0.5) | Slots available | Miles (mobile) | Fuel $ (mobile) |

### Tab `Inputs`

| Cell | Label | Salon model value |
|---|---|---|
| B1 | Commission rate | 45% |
| B2 | Payroll burden | 12% |
| B3 | Supplies per dog | $3.20 |
| B4 | Card rate | 2.6% |
| B5 | Card fixed fee | $0.15 |
| B6 | Share of sales paid by card | 90% |
| B7 | Fixed costs per year, net of retail gross profit | $121,568 |
| B8 | Working days per year | 240 |
| B9 | Mobile: fuel and wear per stop | $0 |
| B11 | Target: revenue per groomer-day | $480 |
| B12 | Target: dogs per groomer-day | 6 |
| B13 | Target: average ticket | $80 |
| B14 | Target: utilisation | 90% |
| B15 | Target: no-show and late-cancel rate (maximum) | 3% |
| B16 | Target: rebook rate | 70% |
| B17 | Target: add-on attach rate | 30% |

Values are the base case from the [salon model](../../../02-pet-grooming/unit-economics/salon-pnl-model.md); owner-operators set B1 to 0 and use their own fixed costs ($33,178 for the van model, $9,893 for the home model). Van owners also fill in B9 with fuel and wear per stop (about $10 in our model); home groomers set B8 to 230 days.

### Tab `Weekly` (formulas for row 2; fill down)

Column A holds the week-ending date (a Sunday). Every formula counts the seven days ending on that date.

| Col | KPI | Formula |
|---|---|---|
| B | Grooming revenue incl. add-ons | `=SUMIFS(Appts!D:D,Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed")+SUMIFS(Appts!E:E,Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed")` |
| C | Dogs groomed | `=COUNTIFS(Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed")` |
| D | Groomer-days | `=SUMIFS(Days!C:C,Days!A:A,">"&A2-7,Days!A:A,"<="&A2)` |
| E | Revenue per groomer-day | `=IFERROR(B2/D2,"")` |
| F | Dogs per groomer-day | `=IFERROR(C2/D2,"")` |
| G | Average ticket | `=IFERROR(B2/C2,"")` |
| H | Utilisation | `=IFERROR(C2/SUMIFS(Days!D:D,Days!A:A,">"&A2-7,Days!A:A,"<="&A2),"")` |
| I | No-shows and late cancels | `=COUNTIFS(Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"No-show")+COUNTIFS(Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Late cancel")` |
| J | No-show rate | `=IFERROR(I2/(C2+I2),"")` |
| K | Rebook rate | `=IFERROR(COUNTIFS(Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed",Appts!F:F,"Y")/C2,"")` |
| L | Add-on attach rate | `=IFERROR(COUNTIFS(Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed",Appts!E:E,">0")/C2,"")` |
| M | Add-on $ per dog | `=IFERROR(SUMIFS(Appts!E:E,Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed")/C2,"")` |
| N | Contribution per dog | `=IFERROR(G2-G2*Inputs!$B$1*(1+Inputs!$B$2)-Inputs!$B$3-(G2*Inputs!$B$4+Inputs!$B$5)*Inputs!$B$6-Inputs!$B$9,"")` |
| O | Break-even dogs per day | `=IFERROR(Inputs!$B$7/N2/Inputs!$B$8,"")` |
| P | Dogs per day this week | `=IFERROR(C2/COUNTUNIQUE(FILTER(Days!A:A,Days!A:A>A2-7,Days!A:A<=A2)),"")` |
| Q | Margin of safety | `=IFERROR((P2-O2)/P2,"")` |
| R | Revenue per hands-on hour | `=IFERROR(B2/(SUMIFS(Appts!H:H,Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed")/60),"")` |
| S | New clients | `=COUNTIFS(Appts!A:A,">"&A2-7,Appts!A:A,"<="&A2,Appts!C:C,"Completed",Appts!G:G,"Y")` |
| T | Lost revenue from no-shows | `=I2*G2` |
| U | 4-week average revenue per groomer-day | `=IFERROR(AVERAGE(E2:E5),"")` with newest week in row 2, or adjust the range to your sort order |
| V | Status | `=IF(AND(E2>=Inputs!$B$11,F2>=Inputs!$B$12,J2<=Inputs!$B$15),"OK","LOOK")` |

Notes: `COUNTUNIQUE` and `FILTER` in column P are Google Sheets functions; in Excel 365 use `=COUNTA(UNIQUE(FILTER(...)))`. Mobile owners add two columns: miles per dog `=SUMIFS(Days!E:E,...)/C2` and fuel per dog `=SUMIFS(Days!F:F,...)/C2`, targets under 12 miles and under $7 in the unit-economics folder.

**Check it against a known week.** With the salon model's inputs and a model week (15 groomer-days, 90 dogs, $7,200), the sheet must show: E = $480, F = 6.0, G = $80.00, N = $34.47, O = 14.7, P = 18, Q = 18%. If it does not, a formula or an input is wrong. Do this test before trusting any real week.

## Prompt: have the AI build and adapt it

```
I want a 4-tab Google Sheet KPI dashboard for my grooming business. Here is the layout and the
formulas I want to start from: [PASTE THE TABLES ABOVE].
Attached is a sample export from my booking software (only the columns below;
no names, phones, emails, addresses or notes).
1. Map my export's columns to the Appts tab. Tell me which columns are missing and the easiest
   way to get each (a different report, a manual column, or a formula).
2. Rewrite any formula that will not work with my column order or my status labels.
3. Add a Dashboard tab showing this week, last week, 4-week average and target for the top
   eight KPIs, with conditional formatting: red when worse than target by more than 10%.
4. Give me a test: the exact values the Weekly tab should show for the sample week, calculated
   independently with code from the same export, so I can confirm the formulas match.
Explain each formula in one plain sentence.
```

Step 4 is the check that matters: two independent calculations of the same week (the sheet's formulas and the assistant's code) that agree to the dollar.

## The weekly analyst note

Ten minutes every Monday. Paste the last eight rows of `Weekly` into the assistant with this prompt:

```
Here are my last 8 weeks of KPIs and my targets [PASTE]. Write a note of at most 150 words:
1. The one number that most needs attention and how many dollars a week it is costing
   (show the arithmetic using contribution per dog).
2. Whether it is a one-week blip or a trend (compare with the 4-week and 8-week average).
3. The most likely cause and the one report or question that would confirm it.
4. One action for this week.
If nothing is outside target by more than 5%, say "no action" in one line. Do not pad.
```

Example output for a salon week with 82 dogs on 15 groomer-days at an $81 ticket and 5 no-shows:

> Dogs per groomer-day is 5.5 against a target of 6.0, the third week below target (4-week average 5.6). Eight dogs short at $34.47 contribution is about $276 this week, roughly $14,000 a year if it persists. Five no-shows explain most of the gap: no-show rate 5.7% against a 3% ceiling. Confirm by pulling no-shows by booking source and whether a deposit was on file. Action: turn on deposits for new clients this week. For existing clients, give 30 to 60 days' notice and get written agreement first.

(Invented illustration. The arithmetic: 8 x $34.47 = $276; 5 ÷ 87 booked = 5.7%.) The fix itself lives in [no-show-prediction-and-prevention](../no-show-prediction-and-prevention/_overview.md).

## Automating the paste (optional)

- If your booking platform can email a scheduled CSV, a no-code automation can append it to `Appts` each week; recipes are in [no-code-workflows](../../no-code-workflows/_overview.md) and connector limits in [data-and-integrations](../../data-and-integrations/_overview.md).
- Without that, the manual export and paste takes about five minutes. For one shop this is fine. Do not spend a weekend automating a five-minute job (my judgement).
- Multi-location: add a `Location` column to `Appts` and `Days`, and one `Weekly` tab per location plus a roll-up. Then the weekly note prompt becomes "rank locations and explain the gap between best and worst".

## Common build errors

| Symptom | Cause | Fix |
|---|---|---|
| Revenue is zero | Dates imported as text | Select column A, Format > Number > Date; or wrap with `DATEVALUE` |
| Dogs count too high | Cancelled appointments counted | Check status labels match exactly, including capital letters and trailing spaces |
| Ticket looks high | Tips or retail in the grooming column | Export tips and retail separately |
| Contribution per dog wrong for the owner's own dogs | One blended commission rate | Acceptable if the owner's wage is counted at the same rate; otherwise add a groomer-level rate table |
| Utilisation over 100% | Slots available not updated for a short day | Fill `Days!D` honestly, including squeezed-in dogs |

## How a groomer makes money with this

1. Build the four tabs this week and run the known-week test.
2. Every Monday: paste the export, read row 2, run the analyst-note prompt, do the one action. A slip of half a dog per groomer per day costs the model salon about $12,400 a year; a weekly sheet catches it in week 2 instead of at tax time.
3. Watch contribution per dog, not just revenue. A busy week of discounted or low-ticket dogs can raise revenue and lower margin of safety.
4. Add the "lost revenue from no-shows" column to staff conversations. A dollar figure is easier to act on than a percentage. T is revenue; multiply no-shows by column N for what you actually lost, and count only slots you could not refill.
5. Review targets each quarter. When you beat one for eight straight weeks, raise it, except dogs per groomer-day: pushing that up rewards rushing.
