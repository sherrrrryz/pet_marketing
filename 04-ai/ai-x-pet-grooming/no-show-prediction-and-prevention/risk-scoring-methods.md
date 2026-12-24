---
title: No-show risk scoring — a point score a small shop can run from a CSV
domain: ai
type: no-show-prediction-and-prevention
angle: risk-scoring-methods
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./numbers-and-benchmarks.md, ./prompts-and-templates.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./tools-and-vendors.md, ../../ai-x-marketing/predictive-analytics-and-churn/, ../../data-and-integrations/, ../../risks-and-compliance/, ../grooming-software-ai-features/, ../../../02-pet-grooming/no-shows-deposits/three-strike-and-firing-clients.md]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show risk scoring

The aim is modest: every Friday, sort next week's appointments from most to least likely to fail, and spend your ten minutes of calls, your deposit requirement and your double-check on the top handful. You do not need machine learning for this. A point score built from five facts you already hold gets most of the benefit, because the two predictors found significant most often across 105 studies are a prior no-show and a long gap between booking and appointment ([Dantas et al., 2018](https://pubmed.ncbi.nlm.nih.gov/29482948/)).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What commercial tools predict today

Checked December 2026, from public product and pricing pages:

- **MoeGo, Gingr, DaySmart Pet, Square Appointments, Vagaro**: no no-show-specific risk score or prediction feature found on any of their public pages. They provide the *responses* (reminders, card capture, deposits, waitlist) but not the *ranking*. Not verified beyond public pages; ask in a demo.
- **Vagaro** surfaces no-show history on the client profile, which is a flag, not a prediction (per [Vagaro's no-show guide](https://www.vagaro.com/learn/how-to-reduce-no-shows-in-a-nail-salon)). Most grooming systems similarly let you see or filter past no-show appointments in a client's history.
- **Zenoti** (human salons and spas, enterprise-priced) markets an AI score for *churn* risk per guest, not for no-shows ([Zenoti, 2026](https://www.zenoti.com/blog/ai-retention-manager-win-back-lapsed-salon-clients)).
- **Healthcare** is where real no-show models run. A 2022 rapid review found one randomized trial where model-targeted text reminders cut no-shows by 9% relative to usual practice ([PMC9933067](https://pmc.ncbi.nlm.nih.gov/articles/PMC9933067)). That is a useful ceiling on expectations: targeting helps, modestly.

So for a grooming business in late 2026, prediction is do-it-yourself. The rest of this file is how.

## The starter point score

The weights below are a starting design of mine, informed by the research above, not a validated model. Section "Check it against your own history" shows how to tune them.

| Signal (per upcoming appointment) | Points |
|---|---|
| Client has 1 no-show in the past 12 months | +3 |
| Client has 2 or more no-shows in the past 12 months | +5 |
| Each late cancel in the past 12 months (max 2) | +1 each |
| Brand-new client (no completed visits) | +3 |
| Only 1-2 completed visits | +1 |
| Booked 28-55 days ahead | +1 |
| Booked 56+ days ahead | +2 |
| No card on file and no deposit paid | +2 |
| Slot falls in a day/time block where your own rate is 1.5x the shop average or worse | +1 |
| Still unconfirmed 24 hours after the first reminder | +3 |
| 6+ completed visits and zero no-shows in the past 12 months | -2 |

**Bands and what to do**

| Score | Band | Action |
|---|---|---|
| 2 or less | Low | Standard reminders only |
| 3-5 | Medium | Standard reminders, plus the second reminder is a personal-sounding text asking for a reply; make sure a card is on file |
| 6+ | High | Deposit if your published rule covers this client (you cannot add one after the booking is accepted); otherwise a phone call now; second call if unconfirmed at 24 hours; line up a waitlist candidate in advance |

**A note on lead time in grooming.** A regular who rebooks at checkout six weeks out is your best client, not a risk. The lead-time points still apply (people forget far-off dates), but the "-2 for loyal history" offsets them. If you find in your data that pre-booked regulars fail less than short-notice bookers, drop the lead-time points for anyone with 3+ completed visits.

## Method A: spreadsheet (30-45 minutes the first time)

**Step 1. Export.** Pull 12 months of appointments from your software as CSV. Most systems offer this from the reports or appointment list screen (menu names vary; in MoeGo look under Reports, in Square under Reports or the Appointments list export, in Vagaro under Reports — exact paths not verified for every product). You need one row per appointment with at least:

`client_id, appt_date, booked_date, status, service, price, staff, day_time`

If `booked_date` (when the appointment was created) is missing, you lose the lead-time signal but the rest still works.

**Step 2. Clean.** Standardize `status` to four values: Completed, No-show, Late-cancel, Cancelled. If your software does not distinguish late from early cancels, compute it: late if cancelled less than 24 (or 48) hours before `appt_date`.

**Step 3. Add history columns.** In Google Sheets or Excel, with client_id in column A, appt_date in B, booked_date in C, status in D:

```
G (prior no-shows, 12 mo):
=COUNTIFS($A:$A,A2,$D:$D,"No-show",$B:$B,"<"&B2,$B:$B,">="&B2-365)

H (prior late cancels, 12 mo):
=COUNTIFS($A:$A,A2,$D:$D,"Late-cancel",$B:$B,"<"&B2,$B:$B,">="&B2-365)

I (prior completed visits, all time):
=COUNTIFS($A:$A,A2,$D:$D,"Completed",$B:$B,"<"&B2)

J (lead time in days):
=B2-C2

K (card on file or deposit? type Y or N)
```

**Step 4. Score.**

```
L (risk score):
=IF(G2>=2,5,IF(G2=1,3,0))
 + MIN(2,H2)
 + IF(I2=0,3,IF(I2<=2,1,0))
 + IF(J2>=56,2,IF(J2>=28,1,0))
 + IF(K2="N",2,0)
 + IF(AND(I2>=6,G2=0),-2,0)

M (band):
=IF(L2>=6,"High",IF(L2>=3,"Medium","Low"))
```

Add the day/time point and the unconfirmed point by hand each Friday; they change week to week.

**Step 5. Use it.** Paste next week's appointments under the history, fill the formulas down, sort by column L descending. The top rows are your call list.

## Check it against your own history

Before trusting the score, test whether it would have ranked past appointments correctly.

1. Because the history columns only look *backwards* from each appointment's date, you can score every past appointment fairly.
2. Build a pivot table: rows = band (Low / Medium / High), values = count of appointments and count where status is No-show or Late-cancel. Divide for the failure rate per band.
3. A useful score shows a clear staircase, for example Low 3%, Medium 9%, High 25% (illustrative numbers, not a benchmark). If High is not at least three times Low, the score is not separating well; adjust.
4. To tune, pivot failure rate by each signal on its own (new vs returning; lead-time bucket; prior no-show count; day of week). Give more points to signals with a big gap and remove any that show none.

**Data-size limits.** With fewer than about 30 failed appointments in the whole export, you cannot tune weights; use the starter score as is. A solo groomer at 110 appointments a month and 6% needs roughly five months of data to reach 30. Do not add signals such as breed, zip code or the client's name; with small data they produce noise, and scoring by neighborhood or anything that tracks a protected class is unfair and a legal risk. Stick to behavior: history, lead time, card, confirmation.

## Method B: let an LLM do the analysis

A chat assistant with file upload and a code/data-analysis tool (ChatGPT, Claude, Gemini) can do steps 3-5 and the backtest from a single prompt. The ready-made prompts are in [prompts-and-templates.md](./prompts-and-templates.md). Ground rules:

- **Strip personal data first.** Keep a client ID; delete names, phone numbers, emails and street addresses before uploading. Check your AI tool's data settings; see [`../../risks-and-compliance/`](../../risks-and-compliance/).
- **Ask for the arithmetic, not an opinion.** Make it run the numbers on the file and show the table of rates per band. An LLM that "eyeballs" a CSV without running code will invent patterns.
- **Ask for a formula back.** Have it output the final score as a spreadsheet formula so you can run it weekly without the AI.
- **Re-fit quarterly**, not weekly. Your policy changes the behavior the score was trained on (once new clients pay deposits, "new client" stops predicting much).

## Method C: no data at all

If you cannot export, use three yes/no questions when reviewing next week: Is this a first visit? Has this client ever no-showed or late-cancelled? Is there no card on file? Two yeses = treat as high risk. This captures most of the value of the full score (unsourced judgment).

## What not to do with a score

- Do not refuse service on a score. Use it to choose between "standard reminder" and "deposit plus a call".
- Do not overbook grooming slots against predicted no-shows the way airlines do. A dog cannot be bumped once it is on the table, and double-booking a groomer's time means a rushed groom or a waiting client. Overbooking logic is covered in [`../ai-booking-and-scheduling/`](../ai-booking-and-scheduling/).
- Do not tell a client they were "flagged". The policy they see should be a published rule ("new clients, and anyone who misses an appointment, for their next two bookings, pay a deposit"), which the score merely applies.

What to do with the highest scores is covered in [three strikes and firing clients](../../../02-pet-grooming/no-shows-deposits/three-strike-and-firing-clients.md).

## How a groomer makes money with this

1. This week, run Method C on next week's calendar; call the two-yes appointments.
2. This month, build the spreadsheet (Method A) or have an LLM build it (Method B) and backtest it on 12 months.
3. Turn the High band into a published rule: deposit required for new clients and for the next two bookings after a missed appointment ([deposit-and-policy-automation.md](./deposit-and-policy-automation.md)).
4. Every Friday, sort next week by score. For each High row: check the deposit is paid if the rule required one, call or send a personal text, and note a waitlist candidate who could take the slot ([backfill-workflow.md](./backfill-workflow.md)).
5. Each quarter, re-run the band pivot. If the High band's failure rate has fallen close to the Medium band's, the policy is working and you can relax it for clients who have since built a clean record.
