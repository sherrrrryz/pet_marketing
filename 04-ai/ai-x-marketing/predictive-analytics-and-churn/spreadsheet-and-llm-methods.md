---
title: The client-prediction workbook — spreadsheet formulas and LLM methods
domain: ai
type: predictive-analytics-and-churn
angle: spreadsheet-and-llm-methods
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, churn-and-lapse-scoring.md, ltv-prediction.md, demand-forecasting.md, when-data-is-too-small.md, prompts-and-templates.md, ../ai-personalization-and-segmentation/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../foundations/limits-and-hallucination.md, ../../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md, ../../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md, ../../../02-pet-grooming/capacity-scheduling/rebooking-cadence-and-standing-appointments.md, ../../../06-skills/analytics-and-reporting/anthropic--xlsx.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The client-prediction workbook: spreadsheet formulas and LLM methods

Every prediction in this folder runs off one workbook with three tabs. This file is the build. The scoring logic lives in [churn-and-lapse-scoring.md](churn-and-lapse-scoring.md), value columns in [ltv-prediction.md](ltv-prediction.md), weekly demand in [demand-forecasting.md](demand-forecasting.md).

All formulas below use functions that exist in both Google Sheets and Excel 365 (`MINIFS`, `MAXIFS`, `COUNTIFS`, `SUMIFS`, `XLOOKUP`, `IFS`). They were written from model knowledge and not executed in a live sheet during research, so test each one on five clients you know well before trusting a column.

Build time: about 2 hours the first time, 10 minutes for each later refresh (paste a new export into `Visits`).

## Step 1: export the appointment history

Export every appointment for the last 24 months from your grooming software, plus future booked appointments. Export steps per vendor are in [switching-and-data-export.md](../../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md). You need these columns, in this order, on a tab called `Visits`:

| Col | Field | Notes |
|---|---|---|
| A | client_id | Any stable ID. If the export has none, number the clients yourself (1, 2, 3...) in a private tab that lists name and phone, and use that number. Never upload the phone number as an ID |
| B | client_name | Delete before giving the file to an LLM (see privacy below) |
| C | pet | Score the household, so keep client_id the same for all its pets. If two pets came the same day, keep one row and add the amounts together; two rows would count as two visits with a gap of 0 days |
| D | visit_date | Real dates, not text. Test with `=ISNUMBER(D2)` |
| E | service | Full groom, bath, nails |
| F | amount | Pre-tip, pre-tax |
| G | status | Normalize to exactly: `completed`, `booked`, `no-show`, `cancelled` |
| H | groomer | Needed for per-groomer retention |
| I | gap_days | Formula, below |

Sort `Visits` by client_id, then visit_date ascending. Then in I2, filled down:

```
=IF(OR(G2<>"completed",COUNTIFS($A:$A,A2,$D:$D,"<"&D2,$G:$G,"completed")=0),"",
 D2-MAXIFS($D:$D,$A:$A,A2,$D:$D,"<"&D2,$G:$G,"completed"))
```

That is the number of days since the same client's previous completed visit. It looks past cancelled and missed appointments in between, which a simple "this row minus the row above" would not. Nail-only visits distort gaps; either remove them or filter them out with an extra condition on column E.

## Step 2: the Settings tab

| Cell | Content | Example |
|---|---|---|
| B1 | As-of date. Type it, do not use `TODAY()`, so results stay reproducible | 2026-12-24 |
| B2 | Backtest snapshot date (about 6 months before B1) | 2026-06-24 |
| B3 | Contribution margin on an extra groom | 0.45 |
| B4 | Annual retention of active clients (measured in [ltv-prediction.md](ltv-prediction.md)) | 0.80 |
| D2:E6 | Default rebooking cycle by coat group, in days | see below |

Default cycles (your own rule; these are starting points consistent with common guidance such as Rover's 4-6 week bath cycle for long coats and 8-12 weeks for short coats: [Rover](https://www.rover.com/blog/how-often-should-i-groom-my-dog)):

| D (coat_group) | E (default_cycle days) |
|---|---|
| curly-doodle | 42 |
| long-drop | 42 |
| double | 70 |
| short | 84 |
| unknown | 56 |

Coat-specific cadence detail lives in [rebooking-cadence-by-coat-type](../../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md).

## Step 3: the Clients tab (one row per client)

Paste the unique client IDs into column A (`=UNIQUE(Visits!A2:A)` in Sheets, or Remove Duplicates in Excel). Row 2 formulas, filled down:

| Col | Name | Formula (row 2) |
|---|---|---|
| A | client_id | — |
| B | client_name | `=XLOOKUP(A2,Visits!$A:$A,Visits!$B:$B,"")` |
| C | coat_group | Typed, or looked up from a breed table |
| D | first_visit | `=MINIFS(Visits!$D:$D,Visits!$A:$A,A2,Visits!$G:$G,"completed")` |
| E | last_visit | `=MAXIFS(Visits!$D:$D,Visits!$A:$A,A2,Visits!$G:$G,"completed")` |
| F | visits | `=COUNTIFS(Visits!$A:$A,A2,Visits!$G:$G,"completed")` |
| G | total_spend | `=SUMIFS(Visits!$F:$F,Visits!$A:$A,A2,Visits!$G:$G,"completed")` |
| H | avg_ticket | `=IF(F2=0,0,G2/F2)` |
| I | default_cycle | `=XLOOKUP(C2,Settings!$D$2:$D$6,Settings!$E$2:$E$6,56)` |
| J | own_interval | `=IF(F2>=3,(E2-D2)/(F2-1),"")` |
| K | expected_interval | `=IF(F2>=3,ROUND((J2*(F2-1)+I2*2)/(F2+1),0),I2)` |
| L | days_since | `=Settings!$B$1-E2` |
| M | lateness | `=L2/K2` |
| N | has_future_booking | `=COUNTIFS(Visits!$A:$A,A2,Visits!$D:$D,">"&Settings!$B$1,Visits!$G:$G,"booked")>0` |
| O | last_gap | `=IF(F2<2,"",SUMIFS(Visits!$I:$I,Visits!$A:$A,A2,Visits!$D:$D,E2,Visits!$G:$G,"completed"))` |
| P | trouble_flag | `Y` if the last visit involved a complaint, injury, no-show, or late cancel. Type it for complaints and injuries, because the formula sees only no-shows: `=IF(COUNTIFS(Visits!$A:$A,A2,Visits!$D:$D,">"&E2,Visits!$G:$G,"no-show")>0,"Y","")` |
| Q | standing | `Y` for standing-appointment or membership clients |

Columns R onward (status, risk score, annual value, priority dollars) are defined in [churn-and-lapse-scoring.md](churn-and-lapse-scoring.md).

Three of these need explaining.

**K, expected_interval, is the core of everything.** A fixed rule like "lapsed = 90 days" treats a 4-week shih tzu and a 12-week lab the same. K gives each client their own clock. For a client with 3 or more visits it blends their own average gap with the coat default, counting the default as two extra "pseudo-gaps". A client with 3 visits (2 real gaps) is weighted 50/50; a client with 12 visits (11 gaps) is 85% their own history. This is shrinkage: the cheap, robust way to avoid trusting an average built from two data points.

**J uses the mean gap.** One six-month break (surgery, a winter away) inflates it. If you want the median instead, which resists that, use:

```
=IF(F2>=4,MEDIAN(FILTER(Visits!$I:$I,Visits!$A:$A=A2,Visits!$I:$I<>"")),"")
```

`FILTER` works in Sheets and Excel 365, not in older Excel.

**O, last_gap,** picks the gap on the client's last completed visit, whatever booked, cancelled or missed rows follow it. It needs one completed row per client per day (see column C in step 1); two rows would add the gap twice.

### Worked rows (as-of 2026-12-24)

| Client | Coat | First | Last | Visits | Avg ticket | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|
| Bella (doodle) | curly-doodle | 2026-01-06 | 2026-09-22 | 6 | $95 | 42 | 51.8 | 49 | 93 | 1.90 |
| Max (lab) | short | 2026-07-09 | 2026-10-01 | 2 | $62 | 84 | — | 84 | 84 | 1.00 |
| Coco (shih tzu) | long-drop | 2025-02-11 | 2026-12-03 | 24 | $72 | 42 | 28.7 | 30 | 21 | 0.70 |

Check Bella by hand: 259 days between first and last visit over 5 gaps is 51.8. K = (51.8 × 5 + 42 × 2) / 7 = 49. She is 93 days out on a 49-day clock, so 1.9 cycles late. A flat 90-day rule would have flagged her three days ago; her own clock flagged her at day 49.

## Step 4: where an LLM actually helps

| Job | Use an LLM? | How |
|---|---|---|
| Cleaning the export (status values, duplicate clients, text dates) | Yes | Delete names, phones, emails and addresses first (notes too). Upload the CSV to an assistant that runs code and ask for a cleaned file plus a list of what it changed |
| Writing or debugging a formula | Yes | Paste the header row and three sample rows, describe the column you want |
| Building the whole Clients tab | Yes, with code execution | Ask for an .xlsx with live formulas, not pasted values, so you can audit it |
| Classifying free-text notes into a `trouble_flag` or a coat group | Yes | Row-by-row. In Sheets the `=AI()` function does this in a cell on eligible Workspace and Google AI plans ([Google help](https://support.google.com/docs/answer/15877199?hl=en)); it cannot see the whole spreadsheet, only the range you pass it |
| Doing the arithmetic "in its head" on 900 pasted rows | No | It will produce confident wrong totals. Spreadsheet benchmarks keep finding that models do worse on large, complex tables than on small ones (see e.g. the [FLARE spreadsheet benchmark](https://arxiv.org/pdf/2506.17330)) |
| Deciding the risk thresholds | Partly | It can run the backtest; you decide the cut-offs |
| Fitting a real statistical model | Rarely worth it | See [when-data-is-too-small.md](when-data-is-too-small.md) |

Two ways to work, as of Dec 2026:

1. **Chat assistant with file upload and code execution** (ChatGPT, Claude, Gemini). You upload the CSV, it writes and runs Python, and returns a workbook. ChatGPT's help center lists a spreadsheet cap of roughly 50 MB ([OpenAI help](https://help.openai.com/en/articles/8555545-file-uploads-faq)); 24 months of a three-groomer salon is about 11,000 rows and well under 2 MB (unsourced estimate).
2. **Assistant inside the spreadsheet.** Claude for Excel is generally available on Pro, Max, Team and Enterprise plans ([Anthropic help](https://support.claude.com/en/articles/12650343-use-claude-in-excel)). Gemini in Sheets is the Google equivalent. These can read your tabs and write formulas into cells directly, so use them only on a copy with the name columns and personal notes deleted.

The rule that keeps you safe: **the LLM writes formulas and code; the spreadsheet does the math.** Ask for every number to come from a cell you can click on. Prompts are in [prompts-and-templates.md](prompts-and-templates.md).

### Privacy before upload

Delete or mask names, phone numbers, emails and street addresses before uploading; the analysis needs only client_id. Keep a private two-column key (client_id, name) to join back afterwards with `XLOOKUP`. Check whether your assistant plan trains on your chats and switch that off. Details and state rules: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## Sanity checks before you believe anything

- Row count on `Clients` equals your software's client count for the same window, within 2%.
- `=SUM(Clients!G:G)` equals completed revenue in `Visits` (`=SUMIFS(Visits!F:F,Visits!G:G,"completed")`).
- No negative `days_since`. If there are, a future visit is marked completed.
- Median of column K sits between 35 and 70 days for a typical full-groom book (unsourced estimate). A median of 120 means bath-only or one-time clients dominate, or duplicates split one client into several.
- Pick five clients you know. Does the sheet agree with your memory?

## How a groomer makes money with this

1. This week: export 24 months of appointments and build the three tabs. Two hours, no subscription needed.
2. Give each client their own clock (column K) instead of one lapse rule. That alone surfaces short-cycle clients who are already two cycles late but would not hit a 90-day report for weeks.
3. Use an LLM to clean data and write formulas, never to total columns in chat. Keep names out of the upload.
4. Refresh every Monday by pasting a fresh export; the same tab then feeds the lapse list ([churn-and-lapse-scoring.md](churn-and-lapse-scoring.md)), the value ranking ([ltv-prediction.md](ltv-prediction.md)) and the staffing forecast ([demand-forecasting.md](demand-forecasting.md)).
5. If your software already shows an overdue list (see [tools-and-vendors.md](tools-and-vendors.md)), use it for the daily work and keep this workbook for what it cannot do: ranking by dollars, backtesting, and forecasting.
