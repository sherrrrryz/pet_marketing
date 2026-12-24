---
title: Playbook - the 90-minute quarterly behavior data review
domain: ai
type: ai-pet-owner-behavior-data
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, first-party-data-you-already-have.md, prompts-and-templates.md, revenue-impact.md, mistakes-and-failure-modes.md, ../ai-rebooking-and-winback/_overview.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../../no-code-workflows/_overview.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/monthly-scorecard.md, ../../../01-marketing/marketing-analytics-attribution/kpi-dashboard.md, ../../../05-lead-conversion/general/funnel-leak-diagnosis/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook: the 90-minute quarterly behavior data review

A fixed routine that turns the data in [first-party-data-you-already-have.md](first-party-data-you-already-have.md) into three decisions a quarter. It needs a booking-software export, a spreadsheet, and one AI assistant with file analysis (any of the mainstream paid chat tools as of Dec 2026; see [tools-landscape](../../tools-landscape/_overview.md)). No statistics training. Time and dollar figures in this file are unsourced estimates from a realistic shop unless linked.

The first run takes about three hours because of setup. After that, 90 minutes.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## One-time setup (week 0, about 90 minutes)

| Step | Detail | Time |
|---|---|---|
| 1. Intake question | Add a required "How did you first hear about us?" dropdown with an AI option to online booking and the phone script (wording in [prompts-and-templates.md](prompts-and-templates.md)) | 15 min |
| 2. Consent field | Marketing-text consent checkbox with date, separate from appointment reminders ([TCPA rules](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)) | 10 min |
| 3. Backfill | For the 50 most recent new clients, fill in how-heard from memory or a quick text ("Hi, it's [NAME] at [BUSINESS]. Quick question: how did you first find us?") | 30 min |
| 4. Monthly log | A sheet with one row per month: new clients, total visits, revenue, missed calls, Google profile calls, direction requests, website clicks, review count and rating | 15 min |
| 5. Folder and privacy | One folder for exports; decide which AI tool, confirm its data-training setting, write down the de-identification rule (no names, phones, emails, addresses) | 20 min |

## The quarterly review (90 minutes)

### Minutes 0-15: Export and de-identify

1. Export clients, pets, appointments (last 24 months) and sales (last 12 months) to CSV.
2. Delete name, phone, email, street address and note columns. Keep client ID, ZIP, tags, dates, services, amounts.
3. Write down two control totals from the software's own report: revenue last 12 months and number of clients with a visit in the last 12 months.

### Minutes 15-35: Build the sheet with AI

Upload the files and run the "build the client sheet" prompt from [prompts-and-templates.md](prompts-and-templates.md). Before going further, check:

- Row count read equals rows exported.
- Revenue total matches control total within 1%.
- Active client count matches.

If any check fails, ask the tool what it dropped and why. Common causes: cancelled appointments counted as visits, refunds, duplicate clients, a multi-pet household counted once or three times. Fix and rerun. Do not interpret unreconciled numbers.

### Minutes 35-60: Five questions

Ask in this order. Each produces one table.

| # | Question | Output | Decision it feeds |
|---|---|---|---|
| 1 | Who is overdue with nothing booked? | List of client IDs, days overdue, usual ticket | Win-back this week (texts to opted-in clients only) |
| 2 | Source quality: for each how-heard value, number of new clients in the last 12 months, share with 3+ visits, average 12-month spend | Table of 6-9 rows | Where next quarter's marketing hour and dollars go |
| 3 | Revenue and client count by ZIP, plus new clients by ZIP last quarter | Table | Which areas to target; for mobile, route days |
| 4 | Median days between visits by breed group, and share of visits that had the next one pre-booked | Table | Rebooking script and reminder timing |
| 5 | Empty capacity: booked vs available slots by weekday and groomer over the last 13 weeks | Grid | Which days need a filler offer; whether marketing or hiring is the constraint |

Then one outside comparison: put your source mix next to the benchmark table in [how-owners-find-groomers.md](how-owners-find-groomers.md). Large gaps are leads to investigate, not verdicts. Zero from vets when the benchmark says 5-8% means nobody has asked the vets.

### Minutes 60-75: The outside view (optional every second quarter)

- Search your three main terms in Google Trends for your metro, 5 years.
- Ask ChatGPT, Gemini and Google's AI Mode: "Who are the best dog groomers in [town] for [your main breed or niche]?" and "What does dog grooming cost in [town]?" Screenshot the answers into the folder. Note whether you are named, what is said, and any wrong facts.
- Skim one trade source for new pet-owner AI figures; update nothing unless a number has moved by a lot ([pet-owner-ai-adoption-stats.md](pet-owner-ai-adoption-stats.md)).

### Minutes 75-90: Three decisions, written down

Use this exact form. One line each.

```
Quarter: ____
1. STOP:   ____________________ (source or activity with worst
           keeper rate or cost per kept client)
2. START or DOUBLE: ____________ (best keeper rate with room to grow)
3. FIX:    ____________________ (one leak: overdue list, interval,
           empty day, missed calls)
Owner of each: ____  Check date: ____
Expected dollars per quarter: ____ (show the arithmetic)
```

More than three decisions means none get done.

## Worked example: 3-groomer salon, about $35k a month

Assumptions: 620 active clients, $76 average ticket, 28 new clients a month.

| Question | Finding | Decision |
|---|---|---|
| 1 Overdue | 131 clients (21%) more than 1.5x their interval, nothing booked | FIX: three-touch win-back, groomer's name on it; texts only to clients with marketing consent, email or a call for the rest |
| 2 Source quality | Google Maps: 96 new, 52% with 3+ visits. Friend: 88 new, 71%. Discount-site voucher: 41 new, 17%. AI assistant: 7 new, 5 of 7 with 3+ visits (too few to judge) | STOP the voucher. START a referral credit |
| 3 ZIP | Two ZIPs give 58% of revenue; a neighbouring higher-income ZIP gives 4% | Next quarter: postcards to that ZIP (out of scope this quarter) |
| 4 Interval | Median 55 days; only 38% of visits pre-booked | Folded into FIX: checkout script |
| 5 Capacity | Tuesdays 64% full; Saturdays 100% with a waitlist | Win-back offers Tuesday slots only |

Dollar arithmetic:

- The salon keeps about 43% of sales after groomer pay, supplies and card fees, so each figure below is shown both ways.
- Win-back: 131 x 18% rebook = 24 visits x $76 = $1,824 in sales this quarter, **about $780 kept**, and about half become regulars again (12 x 5 more visits in the year x $76 = $4,560 in sales over 12 months, **about $1,960 kept**).
- Voucher stopped: 41 clients a year at a $35 voucher price where the salon nets about $20 after the platform's cut, on a service that costs about $45 in groomer pay and supplies. Loss of about $25 x 41 = $1,025 a year avoided, plus 41 Saturday-eligible slots freed, worth 41 x $76 = $3,116 in sales, **about $1,340 kept**, if refilled at full price.
- Referral credit: $10 to referrer. If it adds 2 friend-sourced clients a month at 71% keep rate and about $500 first-year value for keepers: 24 x 0.71 x $500 = $8,520 a year in sales, **about $3,660 kept**, for $240 in credits.

Total identified: roughly $7,200 a year kept, against 6 hours a year of review time. The freed Saturday slots are left out of that total because the recovered and referred clients are what would fill them. Even at a third of that, about $2,400, six hours is well spent.

## Worked example: solo mobile van

Assumptions: $110 a groom, 6 dogs a day, 5 days, 210 active clients, book 95% full.

For a full book the review answers a different question: not "how do I get more clients" but "which clients and which ZIPs should I keep".

| Finding | Decision |
|---|---|
| 5 ZIPs served; 2 of them are 71% of stops; the other 3 add an average of 38 minutes of driving on the days they appear | Stop taking new clients in the 3 outer ZIPs; waitlist only in the core 2 |
| 14 clients are on 10-12 week intervals with matted dogs each time | Offer a 6-week standing appointment, or a matting surcharge the client is told about and agrees to before the next booking |
| No one has been asked how they heard; van signage suspected | Start the intake question |

Arithmetic: recovering 38 minutes on two days a week allows one extra groom on each of those days. 2 x $94 x 48 weeks = **about $9,000** a year kept after van costs, before paying yourself ($10,560 in sales), if there is a client for each slot. See [mobile-route-optimization](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md).

## Monthly 10-minute mini-check

Between reviews, fill one row of the monthly log and look at four numbers against last month and the same month last year:

| Number | Alarm level |
|---|---|
| New clients | Down 25%+ two months running |
| Share of visits pre-booked at checkout | Under 50% |
| Missed calls in open hours | Over 15% of inbound |
| Google profile calls + direction requests | Down 25%+ (check for a listing problem first) |

Alarm levels are unsourced working thresholds; tune them to your history.

## Automating parts of it

- A scheduled export emailed monthly, if your software supports it (unverified per vendor).
- A no-code flow that appends Google profile and call-log numbers to the monthly sheet: see [no-code-workflows](../../no-code-workflows/_overview.md).
- An AI weekly summary: see [ai-marketing-analytics-and-reporting](../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md).

Do not automate the fifteen minutes where you choose the three decisions. That is the part that earns the money.

## When this playbook is not worth doing

- Fewer than about 80 active clients or under six months trading: there is not enough data. Keep the intake question and the monthly log, and do the full review once you pass 150 clients.
- A solo groomer with a closed book and a waitlist: do the capacity and ZIP questions once a year to prune and price; skip the rest.

## How a groomer makes money with this

1. Do the one-time setup this week. The intake question starts the clock on data you cannot get retroactively.
2. Book the first review in the calendar as a recurring 90-minute appointment, in a slow slot (the capacity grid will tell you which).
3. Always leave with a win-back list and send it within 48 hours, by text only to clients who agreed to marketing texts (10am-7pm, Monday to Saturday, no legal holidays, with your business name and "Reply STOP to opt out"). Just before sending, take out anyone who opted out, has an open complaint, or whose pet has died. Any message that offers a time asks "Any change in health, or any bite, since last time?" and confirms after the answer.
4. Write the three decisions on the form and review them first thing next quarter. The compounding comes from stopping the worst source and feeding the best one four times a year.
