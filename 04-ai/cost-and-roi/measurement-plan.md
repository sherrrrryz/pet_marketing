---
title: Measurement plan and metrics for proving AI pays in a grooming business
domain: ai
type: cost-and-roi
angle: measurement-plan
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, roi-formulas.md, playbook.md, numbers-and-benchmarks.md, prompts-and-templates.md, ../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../no-code-workflows/_overview.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../../05-lead-conversion/general/funnel-metrics-and-benchmarks/, ../../02-pet-grooming/no-shows-deposits/metrics-and-revenue-impact.md, ../../02-pet-grooming/capacity-scheduling/metrics.md, ../../03-pet-marketing/rebooking-and-retention/metrics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Measurement plan: proving an AI tool pays

In Bluevine's April 2026 survey, 52% of small businesses using AI said they saw a return and 24% said they had not yet ([Bluevine](https://www.bluevine.com/blog/small-business-ai-trends-report-2026)). Both groups were mostly guessing: these are self-reports. This file is how a groomer replaces the guess with a number, using a phone log, the booking software's exports and one spreadsheet. It covers the metrics angle for this type as well.

## The principle

A tool pays if a number you care about moved **because of the tool**, by more than the tool costs. That takes three things:

1. A baseline: the number before.
2. A comparison: something that tells you what would have happened anyway.
3. A decision rule written down before you start.

## Step 1: baseline (four weeks, before buying anything)

Record these once a week. Sources: your phone app or carrier call log, grooming-software reports, and a tally sheet at the desk.

| Metric | Where to get it | Model salon baseline (illustrative) |
|---|---|---|
| Inbound calls | Phone log | 100 a week |
| Missed calls and answer rate | Phone log | 28 missed, 72% answered |
| New-client enquiries by channel (call, text, DM, web form) | Tally sheet or a lead tracker ([minimum-viable-tracker.md](../../05-lead-conversion/general/lead-tracking-crm-pipeline/minimum-viable-tracker.md)) | 12 |
| New clients who completed a first groom | Booking software, "first visit" filter | 6 |
| Dogs groomed | Booking software | 90 |
| Open slots (capacity minus dogs groomed) | Calendar | 15 |
| No-shows and late cancels | Booking software | 5 (5.6%) |
| Rebooked at checkout | Booking software | 55% |
| Average ticket and add-on revenue per dog | Sales report | $80, $4 |
| Reviews received | Google Business Profile | 2 |
| Owner admin hours | A note on your phone, honest | 9 |
| Paid front-desk hours | Payroll | 25 |

If you skip the baseline you cannot calculate ROI later. You may not have to wait: phone logs and booking software usually hold past weeks, so pull the last four tonight and tally only the rows they miss. Four weeks is the minimum because weekly new-client counts in a small shop bounce between 3 and 9 by chance alone.

## Step 2: one metric per tool

Each tool gets one primary metric that it should move, one guardrail that it must not damage, and a data source.

| Tool or use case | Primary metric | Guardrail | Target that justifies the cost (model salon) |
|---|---|---|---|
| Missed-call auto-text | New clients booked from text-back threads | Complaints or STOP replies | 1 a month at $72 all-in |
| AI receptionist | Booked first grooms from calls it handled; answer rate | Hang-ups in the first 10 seconds; mis-quotes | 2 a month at $202 all-in |
| Winback campaign | Lapsed clients who booked within 21 days | Opt-outs above 3% (unsourced threshold) | 1 booking per send covers the cost |
| Rebooking reminders | Rebook rate; days between visits | Opt-outs | 5 extra visits a month |
| Add-on prompts | Add-on revenue per dog | Checkout time; refunds | +$1 a dog covers any cost; +$3 is the goal |
| Review automation | Reviews a month; average rating | Any review that mentions feeling pestered | From 8 to 15 a month |
| Chat assistant | Owner admin hours a week | Client-facing errors | 1 hour a month covers $20 |
| Ads with AI bidding | Cost per new client who completed a groom | Open slots (stop when full) | Under about $50 to $75 for a salon |
| Route optimisation (mobile) | Miles and drive minutes per stop | Late arrivals | 10% fewer miles |

Vendor dashboards report activity: calls handled, messages sent, "revenue influenced". Activity is not the primary metric. A booked first groom that showed up is.

## Step 3: tag the source

You cannot credit a tool for a client you cannot trace.

- Add a "source" field to every new-client record with fixed options: Called and answered by staff / Called and answered by AI / Text-back / Online booking / DM / Walk-in / Referral / Winback.
- For AI receptionists and auto-texts, export the tool's log monthly and match phone numbers against new-client records. Twenty minutes.
- If you run ads, a tracking number separates ad calls from other calls. CallRail's call tracking is listed at $50 a month ([CallRail pricing](https://www.callrail.com/pricing)); it is worth it only if ad spend is above a few hundred dollars a month (my judgment).

## Step 4: get a comparison

In order of strength:

| Method | How | Use for | Weakness |
|---|---|---|---|
| Split list | Start from lapsed clients who agreed to marketing texts and have not opted out. Sort by phone number; send to the half ending in even digits; compare bookings in both halves after 21 days | Winback, rebooking reminders, add-on offers by text | Needs 100+ per half to see anything |
| Split locations | Tool on at half the sites for 8 weeks | Multi-location | Sites differ; pair similar ones |
| On-off weeks | Alternate weeks with the tool on and off for 8 weeks | Auto-text, AI receptionist, add-on prompts | Clients see inconsistent service |
| Before and after with seasonal correction | Compare to baseline and to the same weeks last year | Everything else | Weakest: price changes, weather and holidays intrude |

Grooming is seasonal: the weeks before Thanksgiving and Christmas and the spring shed season run fuller than January and February (unsourced, widely observed in the trade). A tool switched on in March will look brilliant against a February baseline. Always check last year's same weeks.

**Incrementality from a split list, worked.** 200 lapsed clients, split 100 and 100. The half that got the AI-drafted text produced 9 bookings; the half that got nothing produced 2. Incremental bookings: 7. Incrementality factor: 7 ÷ 9 = 78%. Value at $156 a returning client (the first-year value used for a new client): about $1,090. Then send to the other half, after removing anyone who has since booked or opted out, or whose pet has died.

## Step 5: the weekly scorecard (15 minutes, same day each week)

| Week | Calls | Answer rate | New clients | Of which AI-sourced | Open slots | No-show % | Rebook % | Add-on $ per dog | Admin hours | AI spend this week | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline average | 100 | 72% | 6 | 0 | 15 | 5.6% | 55% | $4.00 | 9 | $0 | |
| Week 1 | | | | | | | | | | | |

Put the tool's start date in the notes column, along with anything else that changed: a price rise, a groomer on holiday, a storm.

## Step 6: monthly ROI line

```
Incremental new clients × first-year value        ($156 salon, $501 mobile, $322 home)
+ incremental repeat visits × contribution per dog ($34 / $109 / $70)
+ paid hours actually removed × hourly cost
− subscription − usage − monitoring hours × $20 − setup ÷ 12 − errors paid for
= net gain
```

Use MIN(incremental bookings, open slots) as in [roi-formulas.md](roi-formulas.md). Record owner hours saved on a separate line; do not convert them to dollars unless a paid hour was removed or an extra dog was groomed.

## Step 7: decision rules, written before the pilot

| Day | Rule |
|---|---|
| 14 | Tool is live and has handled real clients. If setup is still unfinished, cancel: the setup cost is exceeding plan |
| 30 | Primary metric has moved in the right direction and no guardrail is breached. If flat, fix one thing and give it 30 more days |
| 60 | Net gain is at least 2 × true monthly cost. Positive but lower: one fix and one 30-day retry, unless you already used it at day 30. Zero or below: cancel |
| 90 | Net gain has held for two consecutive months. Only now consider an annual plan for the discount |
| Every 6 months | Re-run the month's ROI line; cancel anything under 1 × cost |

The 2 × threshold is deliberate (my rule of thumb). Small-sample luck, the novelty effect and your own optimism together easily account for a factor of two.

## Small numbers: how sure can you be?

A salon gaining 3 or 4 clients a month from a tool is working with tiny samples. Practical guidance (unsourced, basic statistics):

- Under 10 events, treat any result as "probably positive" or "probably nothing". Do not quote percentages.
- A change from 6 to 8 new clients a week is inside normal bounce. A change from 6 to 8 sustained across 8 weeks is probably real.
- Prefer counts you can audit by name ("these 7 clients came through the text-back") to rates.
- Longer pilots beat cleverer analysis. Eight weeks is the practical minimum for anything measured in new clients.

## Metrics glossary for AI tools

| Metric | Formula | Good sign |
|---|---|---|
| Answer rate | Calls answered by a person or AI ÷ inbound calls | 90%+ with AI coverage |
| AI booking rate | Bookings completed by AI ÷ booking-intent conversations | Measure your own; no reliable public benchmark exists (see [numbers-and-benchmarks.md](numbers-and-benchmarks.md)) |
| Handoff rate | Conversations passed to a human ÷ all AI conversations | 30% to 40% planned transfers is described as healthy in vendor guides |
| Show rate of AI bookings | AI-booked grooms that showed ÷ AI-booked grooms | Equal to your normal show rate |
| Cost per incremental client | True monthly cost ÷ incremental new clients | Below first-year value: $156 / $501 / $322 |
| Hours returned | Baseline admin hours − current admin hours | 2 to 4 a week |
| True cost ratio | True monthly cost ÷ sticker price | Under 1.5 |

## How a groomer makes money with this

1. Pull the last four weeks from your phone log and booking software today, and start tallying the rest, before choosing any tool.
2. Add the "source" field to new-client records this week.
3. For the next winback text, take only clients who agreed to marketing texts and have not opted out (business name, "Reply STOP to opt out", 10am to 7pm Monday to Saturday, no legal holidays). Take out pets that have died and anyone with an open complaint, and ask about any change in health, or any bite, before confirming a time. Split that list in half and hold one half back for 21 days. You will learn your real incrementality for the price of a short delay.
4. Write the day-60 rule (net gain at least 2 × true cost) on the same page as the vendor's login. If it is not met, allow one 30-day retry when the net gain is positive; otherwise cancel that day.
5. Review the scorecard every week for 15 minutes; the same sheet catches a falling rebook rate or rising no-shows, which are worth more than most tools.
6. Ask an AI assistant to read the scorecard and tell you what changed; the prompt is in [prompts-and-templates.md](prompts-and-templates.md).
