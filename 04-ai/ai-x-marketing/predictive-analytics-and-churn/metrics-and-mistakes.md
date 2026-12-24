---
title: Metrics and mistakes — measuring whether prediction pays, and how it goes wrong
domain: ai
type: predictive-analytics-and-churn
angle: metrics-and-mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, churn-and-lapse-scoring.md, ltv-prediction.md, demand-forecasting.md, when-data-is-too-small.md, playbook.md, ../ai-marketing-analytics-and-reporting/_overview.md, ../../cost-and-roi/measurement-plan.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../03-pet-marketing/rebooking-and-retention/metrics.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/kpi-definitions.md, ../../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../../01-marketing/customer-lifetime-value-unit-economics/mistakes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics and mistakes

This file merges two standard angles: the scorecard that tells you whether prediction is earning its 30 minutes a week, and the failure modes that waste it. KPI definitions for retention in general are in [rebooking-and-retention/metrics](../../../03-pet-marketing/rebooking-and-retention/metrics.md); this file covers only what is specific to prediction.

## The scorecard (one tab, updated monthly)

| # | Metric | Formula or source | Healthy sign | Why it matters |
|---|---|---|---|---|
| 1 | Share of active clients with a future booking | `=COUNTIFS(Clients!R:R,"Booked")/COUNTIFS(Clients!M:M,"<2.5")` | Rising month over month | The best leading indicator; every client booked ahead is one you do not need to predict |
| 2 | Annual retention r | [ltv-prediction.md](ltv-prediction.md) | Stable or rising | The outcome |
| 3 | Second-visit rate p2 | [ltv-prediction.md](ltv-prediction.md) | Rising | Largest single LTV lever |
| 4 | Clients at risk, count and annual dollars | `=COUNTIF(Clients!R:R,"At risk")` and `=SUMIF(Clients!R:R,"At risk",Clients!T:T)` | Falling | Size of the problem in money |
| 5 | Backtest separation | Return rate of the under-1.0 bucket minus the 1.5-2.5 bucket | Over 40 points | Whether the score predicts at all |
| 6 | Outreach booking rate, contacted vs held out | `Outreach` tab, [prompts-and-templates.md](prompts-and-templates.md) | Contacted clearly above held out after 6 months | Whether your action changes anything |
| 7 | Recovered revenue per hour of outreach | Recovered revenue × (contacted rate − held-out rate) ÷ contacted rate ÷ hours | Above your grooming revenue per hour | Whether to keep doing it |
| 8 | Forecast error (12-week MAPE) | [demand-forecasting.md](demand-forecasting.md) | Under about 12% for a salon; about 20% for a solo | Whether to schedule staff from it |
| 9 | Utilization in forecast-flagged weak weeks | Completed ÷ capacity, for weeks you flagged and acted on | Higher than the same weeks last year | Whether the forecast changed an outcome |
| 10 | Discount cost on retention offers | Sum of discounts given to win-back and at-risk clients | Small against metric 7 | Guards against buying visits you would have had |

Metric 7 deserves a worked example. Over six months the salon contacted 300 clients and held out 75. Contacted clients booked at 44%, held-out at 30%. Recovered revenue from contacted clients who booked: 132 × $82 = $10,824. The incremental share is (44 − 30) ÷ 44 = 32%, so about $3,440 came from the outreach rather than from clients who were returning anyway. At 13 hours of outreach that is about $265 an hour of first-visit revenue, or $120 kept at a 45% margin, before counting the saved clients' later visits. The margin on that 14-point difference is about ±12 points, so the true figure could be anywhere from close to zero to nearly double. That is a reason to keep holding out and pooling, not a proven result.

The naive version of the same report, "we texted 300 lapsed clients and 132 came back, $10,824 recovered", overstates the effect threefold. Assume a vendor dashboard shows the naive version unless it shows a held-out group.

### What not to track

- Churn "probability" to a decimal place. Bucket and rank only.
- Message open and click rates as a success measure. A booked appointment is the only outcome.
- Model accuracy percentages quoted by a tool. When 85% of clients return anyway, a rule that says "everyone returns" is 85% accurate and useless.

### Benchmarks, with warnings

There is little grooming-specific data. Reference points found in search:

- General hair and beauty salons: about 68% retention of existing clients and about 30% of new clients, per Phorest's own research ([Phorest](https://www.phorest.com/?p=10215)).
- Top-earning salons rebook about 30% of clients within 24 hours against an industry average near 10%, per Zenoti's 2025 report ([Zenoti](https://www.zenoti.com/thecheckin/beauty-wellness-industry-statistics-2025)). Different industry, and rebooking rate is not retention rate; the distinction is explained by [Boulevard](https://www.joinblvd.com/blog/client-retention-formula).
- E-commerce win-back email flows convert roughly 2-5% of lapsed recipients, 5-10% for strong programs, per one agency analysis ([Eightx](https://eightx.co/blog/average-win-back-reactivation-rate-benchmarks)). Not a service business; expect personal texts to regular grooming clients to do better (unsourced estimate).

Your own trend is a better benchmark than any of these.

## Mistakes, ranked by cost

### 1. Predicting instead of preventing
A scored lapse list treats the symptom. Rebooking at checkout removes the client from the at-risk pool before they enter it. If under half of your clients leave with a next appointment, fix that first ([rebooking-at-checkout-scripts](../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md)); the workbook comes second.

### 2. One lapse threshold for every dog
"Over 90 days" flags the 4-week shih tzu about nine weeks after it was due and the 12-week lab one week after due. Use each client's own interval.

### 3. Counting every returner as a save
See metric 7. Without a held-out group you will credit outreach for clients who were coming back anyway and keep paying for discounts that do nothing.

### 4. Discounting sure things
Sending "$15 off, we miss you" to clients who are a week late trains them to wait for the offer. Offers are for the 1.5-cycle-plus group, after a no-offer attempt. Targeting purely on risk score without asking who is persuadable is a known way for retention campaigns to lose money ([California Management Review](https://cmr.berkeley.edu/2025/11/to-treat-or-not-to-treat-five-lessons-learned-from-using-uplift-modeling-to-optimize-marketing-campaigns/)).

### 5. Chasing the deep-lapsed
In the illustrative backtest, clients more than four cycles out return at about 4%. Five messages to 130 of them produces unsubscribes and perhaps five bookings. One message, then archive.

### 6. Dirty data treated as signal
Duplicate client records make one loyal client look like two lapsed ones. Deceased pets stay in the list. Nail-only visits shrink intervals. A household's second dog resets the "last visit". Clean before scoring; mark deceased pets so nobody texts about them, which is the most damaging message a groomer can send.

### 7. Leakage in the backtest
If intervals or flags are computed with information from after the snapshot date, the score looks better than it is. Recompute from pre-snapshot data for a strict test (prompt 2).

### 8. Over-reading small groups
"Tuesday clients churn more" from 22 clients is noise. Put n and the margin beside every rate ([when-data-is-too-small.md](when-data-is-too-small.md)).

### 9. Letting the LLM do arithmetic or invent reasons
Assistants total columns wrongly when reading rows in chat and will explain why a client left with no evidence. Require formulas or code, and reasons limited to facts in the row. Background: [hallucination-and-brand-risk](../../risks-and-compliance/hallucination-and-brand-risk.md).

### 10. Uploading identifiable client data without checking settings
Names and phone numbers are not needed for any calculation here. Strip them ([privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md)).

### 11. Forecasting by row offset across moving holidays
Thanksgiving week is not always row minus 52. Align holiday weeks by hand or the forecast for late November is wrong by 20% or more in both directions (unsourced estimate).

### 12. Treating the forecast as a promise
A weekly count of 30 swings ±5 by chance. Staff to a range, keep a waitlist for the upside and a due pool for the downside.

### 13. Revenue-ranked VIPs
The highest-revenue client may be a matted giant breed that takes three hours. Rank by margin per hour where you have times; otherwise sanity-check the top 20 by hand.

### 14. Quoting the famous retention statistic
"A 5% increase in retention raises profit 25-95%" traces to 1990s Bain and Harvard Business Review work on banks, insurers and similar firms; a Bain piece puts it at more than 25% in financial services ([Bain](https://media.bain.com/Images/MM_Loyalty_prescription_cutting_costs.pdf)). It was never measured on grooming. Use your own numbers from [revenue-impact.md](revenue-impact.md).

### 15. Buying a tool to avoid making the calls
The score does not retain anyone. A list that is not worked has a return of zero, at any subscription price.

## A five-minute monthly audit

- [ ] Did the Monday routine run at least three of four weeks?
- [ ] Is every sixth client still being held out?
- [ ] Did every text go only to clients who opted in to marketing, with STOPs checked at the moment of sending?
- [ ] Are any booked or standing clients receiving offers? (Filter the send list by status.)
- [ ] Any deceased pets or duplicates found this month? Fixed in the source system, not just the sheet?
- [ ] Does the at-risk dollar total (metric 4) move the right way?
- [ ] Did last month's forecast land within the expected error?

## How a groomer makes money with this

1. Track ten numbers monthly, not fifty. If you track only three: share booked ahead, at-risk dollars, and contacted-versus-held-out booking rate.
2. Report incremental recovered revenue, not total. In the example above it cuts the headline by about two thirds, and it tells you the truth about where to spend time.
3. Fix checkout rebooking before refining the score; prevention is cheaper than prediction.
4. Stop discounts to on-cycle and slipping clients. If 40 such clients a year took a $15 offer they did not need, that is $600 back.
5. Clean duplicates and deceased-pet records in the source system; it improves every list the software sends from, not just this one.
