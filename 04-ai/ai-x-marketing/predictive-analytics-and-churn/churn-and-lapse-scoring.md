---
title: Churn and lapse scoring — who is slipping, in dollars, before a lapsed report shows it
domain: ai
type: predictive-analytics-and-churn
angle: churn-and-lapse-scoring
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, spreadsheet-and-llm-methods.md, ltv-prediction.md, when-data-is-too-small.md, playbook.md, metrics-and-mistakes.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md, ../ai-personalization-and-segmentation/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../03-pet-marketing/rebooking-and-retention/churn-diagnosis.md, ../../../01-marketing/lapsed-customer-reactivation/lapsed-segmentation.md, ../../../02-pet-grooming/recurring-revenue-programs/standing-appointments.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Churn and lapse scoring

A grooming client never cancels. They just stop booking. "Churn" therefore has to be inferred: a client is slipping when they are late against their own rebooking cycle and have nothing on the books. This file turns that idea into four spreadsheet columns, a backtest that tells you what the score is worth in your own shop, and a dollar-ranked call list.

Prerequisite: the `Clients` tab from [spreadsheet-and-llm-methods.md](spreadsheet-and-llm-methods.md), columns A-Q. The messages you send to each bucket are in [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md); this file only decides who and in what order.

Predicting whether a booked client will show up is a different problem with different signals: see [no-show-prediction-and-prevention](../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The one signal that does most of the work

`lateness` (column M) = days since last visit ÷ the client's expected interval. Klaviyo, which runs churn models across a very large number of stores, describes its inputs as number of orders, time between orders and recency of the last order ([Klaviyo help](https://help.klaviyo.com/hc/en-us/articles/360020919731)). That is the same recency-against-own-rhythm idea, and it is the reason a spreadsheet gets you most of the way: the heavy machinery mostly re-learns this one ratio.

## Column R: status

```
=IF(N2,"Booked",IF(F2=0,"No visit yet",
 IF(F2=1,IF(M2>1.5,"One-and-done","New"),
 IFS(M2<1,"On cycle",M2<1.5,"Slipping",M2<2.5,"At risk",TRUE,"Lapsed"))))
```

| Status | Meaning | For a 42-day client |
|---|---|---|
| Booked | Future appointment exists | — |
| On cycle | Not yet due, nothing booked | Day 0-41 |
| Slipping | Past due, under 1.5 cycles | Day 42-62 |
| At risk | 1.5 to 2.5 cycles | Day 63-104 |
| Lapsed | Over 2.5 cycles | Day 105+ |
| New | One visit, not yet 1.5 cycles | — |
| No visit yet | Booked once and never completed a groom, nothing on the calendar | — |
| One-and-done | One visit, over 1.5 cycles, never came back | — |

The 1.0 / 1.5 / 2.5 cut-offs are starting points (unsourced estimate). The backtest below replaces them with your own.

## Column S: risk score (0-100)

```
=IF(N2,0,MIN(100,MAX(0,
  IFS(M2<1,0,M2<1.25,20,M2<1.5,35,M2<2.5,55,TRUE,70)
  +IF(AND(O2<>"",O2>1.3*K2),10,0)
  +IF(F2<=2,10,0)
  +IF(P2="Y",10,0)
  -IF(Q2="Y",20,0))))
```

| Component | Points | Why |
|---|---|---|
| Lateness band | 0 / 20 / 35 / 55 / 70 | Main driver |
| Last gap was 30%+ longer than their expected interval | +10 | The cycle was already stretching before this miss |
| Two or fewer lifetime visits | +10 | No habit yet. Phorest's salon data puts new-client retention near 30% against 68% for existing clients ([Phorest](https://www.phorest.com/?p=10215)); that is hair, not grooming, but the direction holds |
| Trouble on last visit (complaint, no-show, late cancel) | +10 | |
| Standing appointment or membership | -20 | They have a commitment device; a miss is more likely a scheduling glitch |

The weights are judgment, not fitted coefficients. With a few hundred clients that is the right call: see [when-data-is-too-small.md](when-data-is-too-small.md) for why a fitted model would not beat it.

Signals worth adding by hand if you have them: the client's regular groomer left; a price increase landed since their last visit; a pet aged past 12; the household moved (address change). Signals not worth chasing: email opens, social follows, weather.

## Columns T and U: rank by dollars

```
T (annual_value):     =IF(F2=0,0,H2*365/K2)
U (priority_dollars): =T2*S2/100
```

Sort by U, descending. This is the call list.

| Client | Status | Score | Avg ticket | K | Annual value (T) | Priority $ (U) |
|---|---|---|---|---|---|---|
| Bella (doodle), 93 days on a 49-day clock, last gap 70 days | At risk | 55 + 10 = 65 | $95 | 49 | $708 | $460 |
| Max (lab), 84 days on an 84-day clock, 2 visits | Slipping | 20 + 10 = 30 | $62 | 84 | $269 | $81 |
| Coco (shih tzu), standing 4-weekly, booked | Booked | 0 | $72 | 30 | $876 | $0 |

Bella first. A plain "last visit over 90 days" report would list Bella and Max next to each other with no order, and at 80 at-risk names nobody calls them all.

## The backtest: what is the score worth in your shop?

Before acting on any score, check that it predicts. This takes 20 minutes and four helper columns.

Put a snapshot date about six months back in `Settings!B2`. Then per client:

```
V (last_visit_at_snapshot):
=MAXIFS(Visits!$D:$D,Visits!$A:$A,A2,Visits!$D:$D,"<="&Settings!$B$2,Visits!$G:$G,"completed")

W (lateness_at_snapshot):
=IF(V2=0,"",(Settings!$B$2-V2)/K2)

X (returned_within_90d):
=IF(V2=0,"",COUNTIFS(Visits!$A:$A,A2,Visits!$D:$D,">"&Settings!$B$2,Visits!$D:$D,"<="&Settings!$B$2+90,Visits!$G:$G,"completed")>0)

Y (bucket):
=IF(W2="","",IFS(W2<1,"1 <1.0",W2<1.5,"2 1.0-1.5",W2<2.5,"3 1.5-2.5",W2<4,"4 2.5-4",TRUE,"5 >4"))
```

Then a five-row summary (bucket label in AA2):

```
n:        =COUNTIF($Y:$Y,AA2)
returned: =COUNTIFS($Y:$Y,AA2,$X:$X,TRUE)
rate:     =AC2/AB2
plus/minus (95%): =1.96*SQRT(AD2*(1-AD2)/AB2)
```

Illustrative result for a three-groomer salon with 840 clients on file at the snapshot (made-up numbers to show the shape; yours replace them):

| Lateness at snapshot | n | Returned within 90 days | Rate | 95% margin |
|---|---|---|---|---|
| Under 1.0 | 430 | 387 | 90% | ±3 |
| 1.0-1.5 | 120 | 78 | 65% | ±9 |
| 1.5-2.5 | 85 | 26 | 31% | ±10 |
| 2.5-4 | 75 | 8 | 11% | ±7 |
| Over 4 | 130 | 5 | 4% | ±3 |

How to read it:

- **The score works if the rate falls steeply from bucket to bucket.** If your table is flat (say 70 / 65 / 60 / 55%), lateness is not predicting return in your book and you should look for a data problem first (wrong intervals, duplicates).
- **The middle is where money is.** Above 85% they come back on their own. Below 10% most are gone (moved, dog died, switched). Between 20% and 70% a nudge can change the outcome.
- **Set cut-offs where the rate crosses your action thresholds**, not at round numbers. If your "1.0-1.25" slice is still at 85%, do not spend calls there.
- **Honest caveat:** K was computed from all history, including visits after the snapshot, so the backtest flatters the score slightly. For a stricter test have an LLM recompute intervals using only pre-snapshot visits (prompt in [prompts-and-templates.md](prompts-and-templates.md)).

The return rates also feed the lifetime-value math in [ltv-prediction.md](ltv-prediction.md).

## What each bucket gets

Every text below invites a booking, so it is marketing: only to clients who agreed to marketing texts, 10am-7pm Mon-Sat, no legal holidays, with your business name, "Any health change or bite since?" and "Reply STOP to opt out". Check opt-outs, deceased pets and open complaints right before each send. Call clients who have not opted in, unless they asked you not to. A client with an open complaint or injury hears from a person, never a sequence.

| Bucket | Baseline return | Action | Offer? |
|---|---|---|---|
| On cycle, not booked | ~90% | Automated rebook reminder at 0.8 × interval | No |
| Slipping | ~65% | Personal text from the groomer with two specific slots | No |
| At risk, top half by priority $ | ~31% | Phone call or personal text from the owner; ask what happened | Only if they raise price |
| At risk, bottom half | ~31% | Text sequence | Small, e.g. free nail grind |
| Lapsed 2.5-4 | ~11% | One win-back sequence, then stop | Yes |
| Lapsed over 4 | ~4% | One "we miss you" message per year at most; otherwise archive | Optional |
| Booked or standing | — | Nothing. Never send a discount | Never |

The last row matters. Research on targeted retention divides customers into persuadables, sure things, lost causes and "sleeping dogs" who react badly to contact; a churn score alone cannot tell persuadables from sure things, and campaigns aimed purely at high-risk customers can backfire ([California Management Review](https://cmr.berkeley.edu/2025/11/to-treat-or-not-to-treat-five-lessons-learned-from-using-uplift-modeling-to-optimize-marketing-campaigns/)). For a groomer the translation is simple: discounts go to nobody who was coming anyway, and the "over 4 cycles" group gets one message, not five.

Consent rules in detail: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## Finding the cause, not just the client

Once a month, pivot the at-risk and lapsed rows by groomer, by first-visit month, by coat group, and by whether a price change fell inside their last gap. Patterns that pay:

- One groomer's clients lapse at twice the rate of another's: a quality or rebooking-at-checkout problem, not a marketing one.
- Lapses cluster after a price increase among bath-only clients: see [price-increases-and-communication](../../../03-pet-marketing/price-increases-and-communication/).
- One-and-done share is over 40%: the first visit, not the win-back, is the leak. See [first-visit-to-standing-appointment](../../../05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment/).

Diagnosis framework: [churn-diagnosis.md](../../../03-pet-marketing/rebooking-and-retention/churn-diagnosis.md).

## How a groomer makes money with this

1. Add columns R-U to the workbook and sort by priority dollars. Work the top 15 every Monday, under the contact rules above the bucket table; that is 30 minutes.
2. Run the backtest once. Move your cut-offs to where your own return rate drops below about 70% (start nudging) and below about 10% (stop spending).
3. Spend personal effort (a call from the owner or the dog's groomer) only on the top half of "At risk" by dollars. In the illustrative salon that is about 38 clients worth roughly $700 a year each.
4. Send no offers to booked, standing or on-cycle clients. Every discount there is margin given away for a visit you already had.
5. Review causes monthly by groomer and cohort; fix the leak that the list keeps pointing at. Dollar estimates by business type: [revenue-impact.md](revenue-impact.md).
