---
title: Lapsed Customer Reactivation — Metrics and How to Measure
domain: marketing
type: lapsed-customer-reactivation
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [benchmarks.md, revenue-impact.md, lapsed-segmentation.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../experimentation-testing/small-sample-testing.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../../03-pet-marketing/, ../../04-ai/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics and How to Measure

A small shop needs six numbers a month, plus one yearly check: **how many late clients come back without being contacted.** Everything else is diagnostic.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The six core metrics

| # | Metric | Formula | Why |
|---|---|---|---|
| 1 | **Lapsed share** | (at-risk + lost clients) ÷ clients seen in last 24 months | Size of the problem; should trend down |
| 2 | **Lapse inflow** | Clients who crossed from due into overdue this month | Earliest churn alarm; feeds [`../retention-loyalty-memberships/churn-diagnosis.md`](../retention-loyalty-memberships/churn-diagnosis.md) |
| 3 | **Reactivation rate by segment** | Clients in segment who completed a visit within 30 days of first contact ÷ clients contacted in segment | Raw rate. Subtract the return-anyway rate before you credit the sequence |
| 4 | **Second-visit rate** | Reactivated clients who completed another visit within 1.5 × their interval ÷ reactivated clients | Did you restore a habit or sell one haircut |
| 5 | **Reactivated revenue** | Sum of tickets from reactivated clients: first visit, and trailing 90 days | Revenue, not profit. Multiply extra visits by your contribution per visit for the real gain |
| 6 | **Cost per reactivated client** | (messages + postage + offer cost + labor) ÷ **extra** clients, meaning reactivated minus those who would have come anyway | Compare with new-client CAC in [`../customer-lifetime-value-unit-economics/cac-and-payback.md`](../customer-lifetime-value-unit-economics/cac-and-payback.md) |

## Definitions you must fix in writing

Results are only comparable month to month if these do not move.

- **Reactivated** = a client who was in overdue, at-risk or lost on the day of first contact and then **completed** (not merely booked) a paid visit.
- **Attribution window** = 30 days from first contact for SMS and phone; 60 days for email-only and postcard contacts (win-back email has a slow tail — see [`benchmarks.md`](benchmarks.md)).
- **Segment** = the segment on the day of first contact, never recalculated afterward.
- **Contacted** = message delivered or call attempted; exclude bounces and wrong numbers from the denominator but count them as a data-quality metric.

## Diagnostic metrics

| Metric | Formula | Healthy sign | If bad |
|---|---|---|---|
| Reply rate | Replies ÷ delivered | Compare with your last campaign; no grooming figure exists | Rewrite the first line; send from the groomer's name |
| Reply-to-booking rate | Bookings ÷ positive replies | 50%+ (unsourced target) | Slow replies or no slots; check response time |
| Response time | Median minutes from reply to your answer | Under 60 in hours | Assign an owner; use saved replies |
| Opt-out rate | Opt-outs ÷ delivered, per message | Under 3% (unsourced) | Message too pushy, too frequent, or sent to stale records |
| Email spam-complaint rate | Complaints ÷ delivered | Under 0.1%; never 0.3% ([AWS summary of Gmail/Yahoo rules](https://aws.amazon.com/blogs/messaging-and-targeting/an-overview-of-bulk-sender-changes-at-yahoo-gmail/)) | Stop emailing the archive segment |
| Offer redemption rate | Offers used ÷ offers sent | — | Low: offer unappealing or expiry too short |
| Offer cost ratio | Offer cost ÷ reactivated first-visit revenue | Under 15% (unsourced) | Too generous or given to the wrong segment |
| Undeliverable rate | Bounces + wrong numbers ÷ attempted | Under 10% (unsourced) | Capture contact updates at every check-in |
| Reason mix | Count by reason tag | "Drift" dominant | A rising service/price/person share is an operations problem |
| Time to return | Days from first contact to completed visit | Median under 14 | Slots too far out |
| First-visit-back ticket | Average ticket of reactivation visits | At or above shop average | You are under-charging for overgrown coats |

## Tagging so you can measure at all

1. **Before sending**, save the contact list with segment and date (the tracker in [`database-reactivation-campaign.md`](database-reactivation-campaign.md)).
2. **In the booking system**, add a tag, client group or referral-source value `Reactivated [YYYY-MM]` when a contacted client books. If your "how did you hear about us" field is used for attribution ([`../marketing-analytics-attribution/how-did-you-hear.md`](../marketing-analytics-attribution/how-did-you-hear.md)), add "Win-back message" as an option for returning clients.
3. **Offers** get a unique internal code per tier (WB-ADDON, WB-15) applied at checkout, so redemptions and cost can be totaled.
4. **Reasons** go in a single-select field, not free text: Drift / Access / Price / Service / Groomer left / Life event / Competitor / Unknown. Collect them by [call](phone-win-back-call-guide.md) or [survey](why-they-left-survey.md). Leave clients whose pet has died out of every rate.

## Incrementality: would they have come back anyway?

Some overdue clients return without any message. To know what the sequence adds, hold a few back.

- **Method:** randomly withhold every fifth overdue client from the sequence for 30 days (give each household one random number in the spreadsheet with `=RAND()`, paste it as a value, sort, and hold out the first fifth; two dogs in one home stay together). Never hold out appointment reminders or service messages. Compare completed-visit rates.
- **Reading it:** with 80 contacted and 20 held out, 20% vs 10% proves nothing; that is 2 people in the small group. To tell 20% from 10% reliably you need about 200 in each group. Add up results for a year, and treat them as a guide.
- **Looking back is free.** Your history from before any win-back system shows how many late clients returned alone. The [spreadsheet method](lapsed-list-spreadsheet-method.md) has the formulas. Methods for small samples are in [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md).
- **When not to bother:** if your list is under about 150 lapsed clients, skip the holdout, contact everyone, and compare with your look-back rate.
- **Never hold out** at-risk top-value clients; the cost of not contacting them exceeds the value of the measurement.

Use the incremental rate (contacted minus holdout), not the raw rate, when deciding whether an **offer** pays.

## One-tab tracker layout

Rows = months. Columns:

`Active clients | New overdue (inflow) | Overdue contacted | Overdue reactivated | At-risk contacted | At-risk reactivated | Lost contacted | Lost reactivated | Total reactivated | First-visit revenue | 90-day revenue | Second-visit count | Offers redeemed | Offer cost | Message + postage cost | Opt-outs | Top reason`

Derived cells: rates per segment, second-visit rate, cost per reactivated client, lapsed share. Add the top three to the shop-wide dashboard in [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md).

## Worked example (hypothetical month)

A salon contacts 40 overdue, 25 at-risk and 15 lost clients in March.

- Reactivated: 8 overdue (20%), 2 at-risk (8%), 1 lost (7%) = 11.
- Would have come anyway, using this shop's look-back rates of 10%, 2% and 1%: about 5. **Extra clients: about 6.**
- First-visit revenue from all 11: 11 × $85 = $935. From the extra 6: $510, or $203 of contribution at $33.89 each.
- Costs: 210 text segments × $0.015 = $3; 20 postcards × $0.90 = $18; 2 add-ons × $5 = $10; 1 credit and add-on = $20; 2.5 hours of staff time at $20 = $50. Total $101.
- Cost per extra client: $101 ÷ 6 = **about $17**. Dividing by all 11 would show $9 and flatter the campaign.
- By mid-May, 4 of the 11 have completed a second visit: second-visit rate **36%**.
- Reasons: 6 drift, 2 access (Saturdays), 1 price, 1 service, 1 unknown. Action: test a second Saturday a month.

## Multi-location and per-groomer cuts

- Report metric 1-4 **per location and per groomer**. A groomer whose clients lapse at twice the shop rate has a quality, rebooking-habit or fit issue worth a conversation long before it shows in revenue.
- After any groomer departure, track that book as its own cohort for 90 days ([`../customer-lifetime-value-unit-economics/cohort-analysis.md`](../customer-lifetime-value-unit-economics/cohort-analysis.md)).

## How a groomer makes money with this

- Measure second-visit rate, not just reactivations. A campaign that brings back 40 clients of whom 8 return again is worth less than one that brings back 25 of whom 15 stay.
- Watch lapse inflow weekly. Catching a jump in new-overdue clients within a month of its cause (a price change, a groomer leaving, a schedule change) is worth more than any win-back message.
- Compute cost per extra client once and put it beside your cost per new client from ads. The gap tells you where the next marketing hour should go.
- Use the reason mix to choose one operational fix per month; each fix lowers every future month's lapsed count.
