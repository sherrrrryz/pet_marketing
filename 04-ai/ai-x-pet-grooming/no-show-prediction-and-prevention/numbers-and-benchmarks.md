---
title: No-show benchmarks — rates, and what reminders, wording and deposits achieve
domain: ai
type: no-show-prediction-and-prevention
angle: numbers-and-benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./no-show-economics.md, ./risk-scoring-methods.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./metrics-and-mistakes.md, ../../case-studies/, ../../../02-pet-grooming/no-shows-deposits/]
sourcing: web-researched
last_updated: 2026-12-24
---

# No-show benchmarks

There is no independent, large-sample study of no-show rates in pet grooming that I could find as of December 2026. Grooming figures come from software vendors and one grooming school. The rigorous evidence on what reduces no-shows comes from healthcare, where missed appointments have been studied in randomized trials. This file lays out both, with a trust rating for each number, so you know which figures to lean on.

## 1. How often appointments fail

| Setting | Rate | Source and date | Trust |
|---|---|---|---|
| Grooming, no systems in place | 8-15% | [MoeGo blog, Apr 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming) | Vendor's estimate, no data shown |
| Grooming, reminders + policy in place | under 5% | Same | Vendor's estimate, no data shown |
| Grooming, "typical" (vendor's estimate, no data shown) | 5-15% | [MoeGo blog](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming) | Vendor claim |
| Grooming school salon, cancellations | about 10%, persistent despite effort | [Paragon School of Pet Grooming, 2017](https://paragonpetschool.com/2017/07/13/how-to-handle-tardy-and-no-show-clients/) | One business, old, but first-hand |
| Veterinary practices | 9-11% | Two vendor samples from 2014-2015 (about 250 and 133 clinics), summarized at [Ainora, 2026](https://ainora.lt/blog/veterinary-no-show-statistics-2026); the same page notes no national public dataset exists | Old vendor samples via a secondary source |
| Appointment businesses generally | 10-15% | [Booksy](https://biz.booksy.com/blog/how-to-deal-with-no-shows) | Vendor claim |
| Human salons and barbershops (one vendor's platform data) | about 1-4% | [Zenoti no-show calculator page](https://www.zenoti.com/en-uk/thecheckin/no-show-revenue-calculator) | Vendor data; likely counts pure no-shows only, among businesses already using deposits and reminders |
| Outpatient healthcare, all specialties | about 23% on average | [Dantas et al., Health Policy, 2018](https://pubmed.ncbi.nlm.nih.gov/29482948/), review of 105 studies | Peer-reviewed; a rough average across very different clinics |

**How to read the spread.** The gap between 1-4% and 10-15% is mostly definition. Some numbers count only pure no-shows; others include late cancels. Some come from shops with card-on-file already switched on. A working benchmark for a grooming business:

- Above 10% failed slots (no-shows plus unfilled late cancels): there is a process gap; fix reminders and policy first.
- 5-10%: typical for a shop with reminders but a soft policy.
- Under 5%: good. Further gains come from backfill, not prevention.

These three bands are my synthesis of the sources above, not a published standard.

## 2. What predicts a no-show

The 105-study review found two factors significant more often than any others: **long lead time** (the appointment was booked far in advance) and **a prior history of no-shows**. Younger adults, lower income and longer travel distance also raised the odds ([Dantas et al., 2018](https://pubmed.ncbi.nlm.nih.gov/29482948/)).

Translated to grooming, the first two map directly onto data you already have: the booking date, the appointment date and past statuses. That is why a point score built from a CSV export is realistic; see [risk-scoring-methods.md](./risk-scoring-methods.md). Whether a first-time client is riskier than a regular is not something I found measured for grooming; groomers widely report it, and you can confirm it in your own export in ten minutes.

## 3. What reminders achieve

| Finding | Number | Source |
|---|---|---|
| Any digital reminder vs none | No-shows fell from 21% to 15% (risk ratio 0.75, i.e. 25% fewer); attendance rose from 54% to 67% | [Robotham et al., BMJ Open, 2016](https://pubmed.ncbi.nlm.nih.gov/27798006/), systematic review and meta-analysis |
| More than one reminder vs one | Multiple notifications worked significantly better than a single one | Same |
| Text vs phone call | About equal (risk ratio 0.99) | [Cochrane review, 2013](https://pubmed.ncbi.nlm.nih.gov/24310741/) |
| Wording of the text | Best-performing wording cut no-shows from 21.1% to 14.2%; advance cancellations rose, which frees slots for refilling | [Berliner Senderey et al., PLOS ONE, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310733), 161,587 appointments across 14 hospitals in Israel |
| Reminders targeted by a prediction model | One randomized trial: risk ratio 0.91 (9% fewer no-shows) on top of usual practice | [Rapid review of predictive-model interventions, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9933067) |

**What this means for a groomer.**

- A reminder that only informs is worth about a quarter off your no-show rate. Most shops already have that; the baseline you measure today probably includes it.
- The next gains come from (a) a second reminder to those who did not respond, and (b) wording. The winning wording in the Israeli trial reminded the patient that not showing takes the place of someone else who needs it. The grooming equivalent is in [reminder-sequences.md](./reminder-sequences.md).
- A text does the job as well as a phone call. Save calls for the high-risk handful.
- Targeting by risk adds a modest extra gain. The 9% figure is from hospitals; expect the direction, not the exact size.

Vendor claims of 30-40% or even 90% reductions from "AI reminders" circulate widely. I could not trace any of them to a published method, and they should be read as marketing.

## 4. What deposits and card-on-file achieve

Evidence here is thinner and all from vendors:

| Finding | Number | Source | Trust |
|---|---|---|---|
| Salons requiring a 100% deposit vs none | About 29% fewer cancelled or no-show appointments | [Kitomba (salon software)](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/) | Vendor platform data, method not detailed |
| Appointments booked online vs by phone or in person | No-show rate about 49% lower | Phorest (salon software), as reported in search summaries; original page not retrieved | Vendor; selection effect likely (who books online differs) |
| Grooming with reminders plus policy (vendor's estimate, no data shown) | Under 5% vs 8-15% without | [MoeGo, Apr 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming) | Vendor claim |

No randomized evidence on deposits for grooming exists that I could find. The mechanism is not in doubt (a client with money at stake either shows or cancels early), but the size of the effect in your shop has to be measured by you: run the policy on new clients for 60 days and compare their rate with the previous 60.

## 5. Backfill

I found no published benchmark for the share of late-opened grooming slots that get refilled. A reasonable planning range is 25-40% for a salon with an active short-notice list and 10-25% for mobile, where the replacement has to sit near the route (unsourced estimates). Track your own; see [metrics-and-mistakes.md](./metrics-and-mistakes.md).

## 6. Small-numbers warning

A solo groomer with 110 appointments a month and a 6% rate sees about 7 failures a month. A swing from 5 to 9 in a single month is noise. Judge changes on a rolling 3-month window, and judge any sub-group (new clients, Saturdays) only once it has at least 30 failures in the data.

## How a groomer makes money with this

1. Compare your failed-slot rate with the three bands in section 1 to decide where to spend effort: prevention (above 5%) or backfill (under 5%).
2. If you send one reminder, add a second to non-responders; the meta-analysis supports multiple over single.
3. Rewrite the reminder to mention the other dog who could take the slot and to make cancelling easy; the wording trial shows this moves both no-shows and early cancellations.
4. Do not pay extra for a tool on the strength of a "90% fewer no-shows" claim. Ask the vendor for the baseline, the sample and the definition.
5. Test deposits on your riskiest segment first and measure for 60 days before extending them.
