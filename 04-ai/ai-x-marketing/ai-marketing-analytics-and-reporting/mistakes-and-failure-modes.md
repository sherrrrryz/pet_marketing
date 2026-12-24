---
title: Mistakes and failure modes in AI analytics and reporting for groomers
domain: ai
type: ai-marketing-analytics-and-reporting
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, fundamentals.md, weekly-ai-report.md, attribution-for-a-local-business.md, kpi-prompts.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../cost-and-roi/mistakes-and-failure-modes.md, ../ai-paid-ads/mistakes-and-failure-modes.md, ../../../01-marketing/marketing-analytics-attribution/attribution-models-and-limits.md, ../../../02-pet-grooming/unit-economics/unit-economics-mistakes.md, ../../../05-lead-conversion/general/lead-tracking-crm-pipeline/mistakes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

AI makes analysis cheap, which makes bad analysis cheap too. The errors below are the ones most likely to cost a grooming business money. They fall into four groups: the model gets it wrong, the data is wrong, the reading is wrong, and the process dies. Examples are illustrative (unsourced) unless linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Group 1: the model gets it wrong

### 1. Arithmetic done in the chat text

**What happens.** You paste 200 rows and ask for totals by groomer. The assistant returns a clean table. One groomer's total is off by $900 because rows were skipped. Nothing in the answer signals it.

**Fix.** Upload the file and require the calculation in code, with row counts and a grand total you can check against your software. Or compute in the sheet and give the model only results. Check one number by hand every time.

### 2. Confident causes with no evidence

**What happens.** "New clients fell because of seasonal demand and increased competitor activity." The model has no data on either.

**Fix.** The rule in the weekly prompt: causes are labelled hypotheses, each with the check that would confirm it. Reject any cause that cites something not in the data. Background: [hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

### 3. Invented benchmarks

**What happens.** "The industry average rebooking rate for grooming salons is 72%." There is no such authoritative figure; the model produced a plausible number.

**Fix.** Tell the model to compare only against your own history and the thresholds you supply. Sourced benchmarks are in [03-pet-marketing benchmarks](../../../03-pet-marketing/marketing-metrics-and-benchmarks/benchmarks.md) and [grooming-funnel-benchmarks](../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md); paste from there if you want an outside reference.

### 4. Built-in assistants trusted without checking

**What happens.** A question to GA4's Analytics Advisor returns a number that does not match the report, because the question was ambiguous about dates or the definition of a user.

**Fix.** A practitioner review of the feature warns that answers can be incomplete or inaccurate and should be confirmed in the reports ([Loves Data](https://www.lovesdata.com/blog/analytics-advisor/)). Use these assistants to find the right report, then read it.

### 5. Transcript tags taken as fact

**What happens.** The AI tags 9 calls "price objection". On listening, four were callers asking the price and booking elsewhere because nobody offered a date.

**Fix.** Listen to five calls per category per month before changing a script or a price.

## Group 2: the data is wrong

### 6. Platform conversions counted as new clients

**What happens.** Google Ads reports 19 conversions; the owner divides $600 by 19 and concludes $32 per client. Six were new clients. The rest were existing clients tapping the ad to call, repeat callers and short calls.

**Fix.** The ask-track-compare method in [attribution-for-a-local-business.md](attribution-for-a-local-business.md); conversion settings in [conversion-tracking-for-ai-bidding.md](../ai-paid-ads/conversion-tracking-for-ai-bidding.md). This is the single most expensive mistake in the list, because it leads directly to raising a budget.

### 7. No source question, or a dropdown nobody uses properly

**What happens.** 60% of new clients are recorded as "Google" or the first option in the list.

**Fix.** Free-text field, one follow-up question ("the map, an ad, or did someone give you our name?"), AI categorization monthly.

### 8. GBP history lost

**What happens.** In December you want to know whether calls are down on last year. The performance page goes back about six months ([Google Business Profile Help](https://support.google.com/business/answer/10018786)).

**Fix.** Monthly log, ten minutes. See [ga4-and-gbp-insights-with-ai.md](ga4-and-gbp-insights-with-ai.md).

### 9. Definitions drift

**What happens.** "New client" means first-ever visit in one report and first visit this year in another. "Rebooked" counts standing appointments one week and not the next. Multi-location groups hit this at once.

**Fix.** One written definition per line of the scorecard, pasted into the context block so the model uses it too.

### 10. Tracking numbers in the wrong places

**What happens.** A tracking number ends up as the only number on the Google profile, on Yelp and on the storefront vinyl. The owner cancels the service; the number goes dead; Google sees inconsistent details across listings.

**Fix.** Tracking number as primary on GBP with the real number kept as additional; real number everywhere else; never print a tracking number on anything permanent (model knowledge; confirm with your vendor's guide).

### 11. GA4 without key events

**What happens.** The AI summary talks about sessions and engagement. None of it connects to bookings.

**Fix.** Three key events: booking-link click, phone-link click, form submit. Until they exist, do not spend time on GA4.

## Group 3: the reading is wrong

### 12. Reacting to noise

**What happens.** New clients go from 12 to 9 in a week; the owner pauses a channel or adds a discount. The following week it is 13.

**Fix.** Four-week average as baseline; no interpretation on fewer than 30 events; act on three-week streaks. Put the rules in the prompt ([fundamentals.md](fundamentals.md)).

### 13. Measuring marketing when the leak is the phone

**What happens.** Months of effort on ad reports while 20% to 25% of calls ring out.

**Fix.** Fill in the missed-call and inquiries-booked lines first. If you cannot, that is the project ([missed-call-economics.md](../../ai-x-pet-grooming/ai-receptionist-and-phone/missed-call-economics.md)).

### 14. Optimizing demand when capacity is full

**What happens.** The report celebrates more inquiries; the next opening is three weeks out; callers book elsewhere.

**Fix.** Always give the model capacity and lead time. When the book is full, the right questions are price, client mix and hiring ([capacity-scheduling](../../../02-pet-grooming/capacity-scheduling/)).

### 15. Revenue instead of contribution

**What happens.** A channel looks profitable at $100 per new client against $650 of first-year revenue. After groomer pay, products and card fees, a commission salon keeps about 43%, or $280 (unsourced estimate), and only around 60% of new clients become regulars.

**Fix.** Use contribution margin for payback: [break-even-and-contribution-margin.md](../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md).

### 16. Per-groomer numbers used as a weapon

**What happens.** A ranked table goes in the staff chat. The groomer who takes the matted doodles and anxious dogs is at the bottom. She leaves.

**Fix.** Adjust for dog mix, discuss one-to-one, and coach one behavior. Losing a groomer costs far more than any reporting gain ([hiring-training-retention](../../../02-pet-grooming/hiring-training-retention/)).

## Group 4: the process dies

### 17. A report with no decision

**What happens.** The Monday email arrives; it is read for three weeks, skimmed for three, then filtered.

**Fix.** One action with an owner and a date in every report, logged, and reviewed two weeks later. If a line has been flagged four weeks running, fix the process or stop reporting it.

### 18. Automating before the habit exists

**What happens.** A weekend goes into Zapier and a dashboard. The inputs still need a human; nobody fills the form; the automation emails a report full of blanks.

**Fix.** Four manual weeks first. Automate the parts that proved tedious.

### 19. Tool sprawl

**What happens.** Call tracking, a dashboard, a reporting add-on and two AI subscriptions: $300 a month, one of them opened.

**Fix.** Quarterly: list every analytics subscription and the last decision it changed. Cancel the rest ([cost-and-roi](../../cost-and-roi/_overview.md)).

### 20. Client data pasted into a personal chat account

**What happens.** A full client export with names, phones and addresses is uploaded to a free consumer assistant.

**Fix.** Strip identifiers; use a plan that does not train on your data; rules in [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md). For recordings, announce recording on every call ([call-recording-consent.md](../../risks-and-compliance/call-recording-consent.md)).

## A five-minute self-audit

Score one point for each "yes".

1. Every new client last month has a recorded source.
2. I know last week's missed-call percentage.
3. I know how many new-client inquiries booked last week.
4. My ad decisions use new clients named, not platform conversions.
5. My weekly comparison uses a four-week average.
6. The last report produced an action that someone did.
7. I have GBP numbers saved from more than six months ago.
8. Calculations happen in a sheet or in code, not in chat text.
9. No client names or phone numbers go into a consumer AI account.
10. I cancelled or confirmed every analytics tool in the last quarter.

Seven or more: the system is sound; work on acting faster. Four to six: fix data collection before adding tools. Three or fewer: start with [fundamentals.md](fundamentals.md) and the 12 numbers.

## How a groomer makes money with this

1. Fix mistake 6 first if you buy ads. In the worked example it is the difference between believing a new client costs $32 and knowing it costs $100, which changes whether you double the budget.
2. Fix mistakes 13 and 14 before any marketing analysis: confirm the phone is answered and there is somewhere to put a new client.
3. Put the anti-noise rules and your definitions in the saved prompt once; this prevents errors 2, 3, 9 and 12 every week at no cost.
4. Run the self-audit quarterly and cancel unused tools; saving $100 to $200 a month in subscriptions is a guaranteed return.
5. Keep per-groomer analysis private and constructive. One groomer produces $10,000 to $12,000 a month in sales (a third of a $35,000 salon), so losing one costs more than most reports will ever find.
