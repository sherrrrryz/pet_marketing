---
title: Playbook — 30-day setup, the Monday 30 minutes, and best next action per client
domain: ai
type: predictive-analytics-and-churn
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, spreadsheet-and-llm-methods.md, churn-and-lapse-scoring.md, ltv-prediction.md, demand-forecasting.md, prompts-and-templates.md, metrics-and-mistakes.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/playbook.md, ../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md, ../../no-code-workflows/rebooking-reminder.md, ../../no-code-workflows/weekly-report.md, ../../adoption-roadmap/, ../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../../05-lead-conversion/general/lead-nurture-and-reactivation/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook: setup, weekly routine, best next action

This file turns the three predictions (who is slipping, who is valuable, which weeks are weak) into a routine of about 30 minutes a week. Formulas referenced by column letter are defined in [spreadsheet-and-llm-methods.md](spreadsheet-and-llm-methods.md), [churn-and-lapse-scoring.md](churn-and-lapse-scoring.md) and [ltv-prediction.md](ltv-prediction.md). Time estimates are my own (unsourced estimate).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: is this worth doing?

| Check | If no |
|---|---|
| 12+ months of appointment history exportable with client ID and date | Collect data; do checkout rebooking meanwhile |
| At least 150 active clients | Read your overdue list by eye monthly; skip the workbook |
| Empty slots in a typical month, or clients you would like to replace with better ones | Work on pricing and mix, not churn |
| Someone will make the calls and send the texts every week | Do not build it |

## Days 1-30

| Day | Task | Time | Done when |
|---|---|---|---|
| 1 | Export 24 months of appointments plus future bookings. Normalize status values | 45 min | `Visits` tab passes the sanity checks |
| 2 | Build `Settings` and `Clients` columns A-Q. Type coat group for clients with 3+ visits (an assistant can map breed to coat group) | 90 min | Five known clients look right |
| 3 | Add status, score, annual value, priority dollars (R-U) | 20 min | Sorted list makes sense to you |
| 4 | Run the backtest. Adjust cut-offs. Write the five bucket rates into `Settings` | 30 min | Rates fall from bucket to bucket |
| 5 | Add LTV columns; compute r and p2; tag the top 20% as VIP in your grooming software | 40 min | VIP tag visible to front desk |
| 8 | First Monday routine (below) | 30 min | 15 clients contacted, 3 held out |
| 9 | Build the `Weekly` tab; forecast 12 weeks; mark weak and over-capacity weeks | 45 min | Calendar annotated |
| 10 | Turn on your software's automated rebook reminder for on-cycle clients who agreed to marketing texts, timed at about 80% of each pet's cycle. First check that it skips opt-outs and deceased pets, sends 10am-7pm Mon-Sat (no legal holidays) and carries your business name and STOP line; if it cannot, leave it off | 20 min | Test message received |
| 15, 22, 29 | Monday routine | 30 min each | Outreach log has 4 weeks of rows |
| 30 | Review: contacts made, bookings recovered, time spent | 20 min | Decide keep, simplify, or stop |

Total: about 7 hours in month one, then about 3 hours a month, plus an hour each quarter.

## The Monday 30 minutes

1. **Refresh (5 min).** Export, paste over `Visits`, change `Settings!B1` to today's date. Check row counts.
2. **Pull the list (3 min).** Filter `Clients` to status Slipping or At risk, sort by priority dollars (U), take the top 18.
3. **Hold out (1 min).** Mark every sixth row "held out" and do not contact it. This is your only evidence later that the work pays ([when-data-is-too-small.md](when-data-is-too-small.md)).
4. **Contact (15 min).** Check opt-outs, deceased pets and open complaints first, and again before any follow-up. Text only clients who opted in to marketing; call the rest. Use the best-next-action column below. Personal texts name the dog and offer two specific slots; drafts come from [prompts-and-templates.md](prompts-and-templates.md), templates from [message-templates](../../ai-x-pet-marketing/ai-rebooking-and-winback/message-templates.md).
5. **Look ahead (4 min).** Open `Weekly`. For any week in the next four that is forecast under 85% of capacity, pull the due pool and add those clients to this week's contacts, under the same rule.
6. **Log (2 min).** One row per contact in an `Outreach` tab: date, client_id, bucket, action, held_out (Y/N), booked within 45 days (the formula below fills it in).

Outreach result formula, per row (client_id in B, contact date in A):

```
=COUNTIFS(Visits!$A:$A,B2,Visits!$D:$D,">="&A2,Visits!$D:$D,"<="&A2+45,Visits!$G:$G,"<>cancelled",Visits!$G:$G,"<>no-show")>0
```

True if the client has a booked or completed visit within 45 days of contact.

## Best next action: one column

"Best next action" in enterprise software is a model that picks an offer per customer. For a groomer it is a lookup: status, value and one or two flags decide the action. Put the owner-call dollar threshold in `Settings!B6` (start at the median priority dollars among at-risk clients).

Column AH:

```
=IFS(
 N2,"None (booked)",
 R2="No visit yet","None (check by hand)",
 R2="New","Day-2 check-in + rebook ask",
 R2="On cycle",IF(M2>=0.8,"Auto rebook reminder","None"),
 R2="Slipping","Personal text, two slots",
 AND(R2="At risk",U2>=Settings!$B$6),"Owner or groomer call",
 R2="At risk","Text sequence, small add-on offer",
 R2="One-and-done","One feedback ask, then stop",
 AND(R2="Lapsed",M2<4),"Win-back offer, once",
 TRUE,"Archive; one message a year")
```

| Action | Who does it | Channel | Offer | Stop rule |
|---|---|---|---|---|
| Auto rebook reminder | Software | SMS | None | After booking or 2 sends |
| Day-2 check-in + rebook ask | Groomer | Text with photo | None; suggest the date | 1 follow-up; none after an injury or complaint (a person calls) |
| Personal text, two slots | Groomer or front desk | SMS | None | 1 follow-up after 5 days |
| Owner or groomer call | Owner | Phone, then text if no answer | Fix the cause first; price hold with an end date, or an add-on, if needed | 1 call, 1 voicemail, 1 text |
| Text sequence, small add-on offer | Software, reviewed | SMS / email | Free nail grind or teeth brush (cost about $2-5 in labour and supplies, unsourced estimate) | 3 touches over 3 weeks |
| One feedback ask | Owner | Text | None | 1 message |
| Win-back offer, once | Software, reviewed | SMS / email | $10-15 off or free add-on | 2 touches, then archive |
| Archive | — | — | — | 1 message per year |

For booked clients the next best action is not retention but ticket: an add-on suggestion matched to coat and season. That logic lives in [ai-upsell-and-add-on-recommendations](../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md).

Rules that override the column:

- A client with a `trouble_flag` (complaint, injury, no-show) gets a person, not an automation, whatever their value.
- A VIP (top 20% by 3-year margin) who slips at all gets a call on day one of being late.
- No discount to anyone who was not asked "is everything okay?" first. Half the time the answer is "I've just been busy" and the discount was unnecessary (unsourced estimate).
- Every text on this list invites a booking, so treat it as marketing: opted-in clients only, business name, "Any health change or bite since?" whenever a time is offered, "Reply STOP to opt out", 10 am to 7 pm Monday to Saturday, no legal holidays. Call the rest. See [tcpa-and-ai-calls-texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## Monthly (45 minutes)

- Recompute r and p2 on a rolling 12 months. Write them in a `Scorecard` tab with the date.
- Pivot at-risk and lapsed clients by groomer and by first-visit month. Look for one cause to fix ([churn-diagnosis](../../../03-pet-marketing/rebooking-and-retention/churn-diagnosis.md)).
- Compare last month's forecast to actual; note the error.
- Review the `Outreach` tab: contacted versus held-out booking rate, cumulative.
- Ask an assistant for a one-page summary (prompt 6 in [prompts-and-templates.md](prompts-and-templates.md)).

## Quarterly (1 hour)

- Re-run the backtest with a new snapshot date. Update bucket rates and cut-offs.
- Refresh VIP tags. Remove clients who dropped out; add new ones.
- Check acquisition spend per new client against the ceiling from [ltv-prediction.md](ltv-prediction.md).
- Decide on the next 13 weeks: which weeks to protect, which to fill, any staffing change.

## Automating the routine

Once the manual version has run for two months and you trust the list:

| Step | Automation | Where |
|---|---|---|
| Weekly export | Scheduled report emailed from the grooming software, or API pull if offered | [grooming-software-integration-access](../../no-code-workflows/grooming-software-integration-access.md) |
| Refresh and list | Sheet formulas recalculate on paste; an automation can paste | [rebooking-reminder](../../no-code-workflows/rebooking-reminder.md) |
| Draft messages | LLM step that writes one draft per client into a column for review | [prompts-and-templates.md](prompts-and-templates.md) |
| Weekly note to owner | LLM summary of list and forecast | [weekly-report](../../no-code-workflows/weekly-report.md) |
| Sending | Keep a human approve step for anything outside the standard rebook reminder | [human-in-the-loop design](../agentic-marketing-workflows/_overview.md) |

Do not automate before the manual version works. An automated bad list reaches clients faster.

## Roles in a salon

| Role | Job |
|---|---|
| Owner | Monday list, calls to top at-risk clients, monthly review |
| Front desk | Personal texts for slipping clients, logging outcomes, VIP handling |
| Groomers | Day-2 check-ins for their new clients; rebooking at checkout, which prevents most of this work ([scripts](../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md)) |

A solo groomer does all three in the same 30 minutes, with a shorter list (top 6-8).

## How a groomer makes money with this

1. Block 30 minutes every Monday before the first dog. Without the slot, the spreadsheet does nothing.
2. Contact the top 15 by priority dollars each week and hold out three. In the three-groomer example that is about 780 contacts a year aimed at the clients worth $600-1,100 each.
3. Add the best-next-action column so whoever is at the desk knows what to do without asking.
4. Use the forecast to move the same contacts into weak weeks: a due client booked into an empty January slot is worth the full ticket.
5. At day 30 and each quarter, read the outreach log. Keep what beat the held-out group; drop what did not.
