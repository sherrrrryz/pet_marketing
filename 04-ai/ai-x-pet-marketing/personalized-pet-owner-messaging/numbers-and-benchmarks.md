---
title: Numbers, benchmarks and metrics for personalized pet-owner messaging
domain: ai
type: personalized-pet-owner-messaging
angle: numbers-and-benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, revenue-impact.md, playbook.md, mistakes-and-failure-modes.md, ../ai-pet-owner-behavior-data/_overview.md, ../../ai-x-marketing/ai-personalization-and-segmentation/_overview.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../../cost-and-roi/_overview.md, ../../../01-marketing/email-sms-marketing/benchmarks.md, ../../../03-pet-marketing/reminders-email-sms-winback/benchmarks.md, ../../../03-pet-marketing/rebooking-and-retention/metrics.md, ../../../01-marketing/customer-lifetime-value-unit-economics/]
sourcing: mixed
last_updated: 2026-12-24
---

# Numbers, benchmarks and metrics

There is no published benchmark for "pet-personalized grooming texts". What exists is e-commerce email and SMS data, a few pet-owner surveys, and old birthday-email studies. This file lays out what those say, what a grooming list should expect instead, and how to measure your own results on a list too small for clean statistics.

## What published data says

### Triggered versus blast

| Metric | Campaigns (blasts) | Flows (triggered) | Source |
|---|---|---|---|
| SMS click rate | 5.6% | 9.65% | [Klaviyo 2026 SMS benchmarks](https://klaviyo.com/products/sms-marketing/benchmarks) |
| SMS click rate, top 10% of senders | 10.44% | 16.6% | same |
| Email open rate | 31% | 32.2% | [Klaviyo 2026 email benchmarks](https://klaviyo.com/products/email-marketing/benchmarks) |
| Email click rate | 1.69% | 5.58% | same |
| SMS revenue per message | $0.15 | $0.75 | [Omnisend](https://www.omnisend.com/blog/sms-marketing-benchmarks/) (2025 data) |

Read these with care. They are vendor benchmarks from online stores, where a "click" goes to a product page. Email open rates are inflated by Apple's mail privacy feature. The usable finding is the ratio: a message triggered by something about the recipient does better than a blast: about 1.7 times the clicks by text, 3.3 times by email, and 5 times the revenue per text in these figures.

### Segmented versus unsegmented

No sourced figure was found for segmented against unsegmented texts. The nearest is Klaviyo's e-commerce data, $2.54 in revenue per recipient for triggered flows against $0.32 for campaigns, as reported by [Digital Applied](https://digitalapplied.com/blog/sms-marketing-statistics-2026-open-ctr-data). That compares triggered with blast, not segmented with unsegmented.

### Birthday messages

| Finding | Source | Caveat |
|---|---|---|
| Birthday emails opened at 56.2% vs 16.8% for bulk; $0.51 vs $0.20 revenue per email | [MarketingProfs on Experian CheetahMail](https://www.marketingprofs.com/charts/2010/3751/birthday-anniversary-emails-generate-more-revenue) | 2010, retail |
| "481% higher transaction rate than promotional email" | Repeated in secondary posts such as [Remarkety](https://www.remarkety.com/blog/happy-birthday-coupons-guide-for-ecommerce-2020/) | Original report not located |
| Birthday automation shows much higher average order value than other automations | [Stripo, citing Omnisend](https://research.stripo.email/email-automation-benchmarks-2026) (not verified: seen in a search result only) | E-commerce; an order-value figure, not a response rate |

### Personalization fields

Klaviyo's own guidance is that a first-name token alone does little for open rates and that richer, relevant variables matter more ([Klaviyo](https://www.klaviyo.com/blog/subject-line-tests-with-emojis-and-personalization)). For a groomer, the pet's name and a true coat detail are the richer variables. No study was found that isolates the lift from using a pet's name.

### Message length

A SlickText analysis reported by MarketingProfs found a median SMS campaign click rate of 5.5%, and 18.2% for messages under 70 characters ([MarketingProfs](https://www.marketingprofs.com/charts/2026/56538/sms-click-rate-benchmarks-for-marketers)). Short wins, though a grooming text needs enough room for the pet, the reason and two slots; aim for under 300 characters.

### Opt-outs

| Source | Figure |
|---|---|
| [Omnisend](https://www.omnisend.com/blog/sms-marketing-benchmarks/) | Aim under 0.3% opt-outs per send; above 0.5% signals a relevance or frequency problem |
| [EZ Texting 2026 report](https://www.eztexting.com/report/2026-consumer-texting-behavior-report) | Frequency is the top stated reason for opting out, cited by 40% |

### The audience

| Fact | Source |
|---|---|
| 83.6% of US dog and cat owners call the pet family; 55.8% say like a child (2026, n=1,250) | [Stacker](https://stacker.com/stories/pets/survey-more-80-pet-parents-consider-their-pets-be-family) |
| 50% of US pet owners buy the pet a birthday gift (2023) | [Circana](https://www.circana.com/post/tis-the-season-for-pet-gifts) |
| 54% of Americans say personalized ads creep them out | [YouGov](https://yougov.com/en-us/reports/51696-us-personalized-advertising-report-2025) |
| More than 2 in 5 consumers say they have stopped buying from a brand over personalization that felt repetitive, too personal or off-base (n=800) | [Stacker on Site Impact](https://stacker.com/stories/shopping/shoppers-are-quitting-brands-over-sloppy-personalization) |
| 46% would be more likely to unsubscribe from a clearly AI-written brand email (n=1,007) | [Adobe Express](https://www.adobe.com/express/learn/blog/ai-marketing-emails) |

The "creepy" numbers come from ad tracking and retail. A groomer using facts the client gave in person about their own dog is in a different position, but the lesson holds: use what the client would expect you to know, and be accurate.

## What a grooming list should expect

A grooming client list is unlike an e-commerce list: it is small, every recipient is an existing customer who has met you, and the "conversion" is a reply or a booking, not a click. Working ranges, all unsourced estimates from trade experience to be replaced with your own data:

| Message type | Reply rate | Bookings within 14 days per 100 sent | Notes |
|---|---|---|---|
| Generic blast ("Spring special, 10% off") | 3% to 6% | 2 to 5 | The baseline to beat |
| Coat-group seasonal text with two slots | 12% to 25% | 8 to 18 | Many would have booked anyway; see incrementality below |
| Birthday or gotcha-day text | 20% to 40% (mostly "aww, thank you") | 3 to 8 | Value is goodwill plus add-on |
| Puppy coat-change text | 30% to 50% | 25 to 50 agree to a shorter cycle | Small numbers, high value |
| Holiday pre-book with computed dates | 25% to 45% | 20 to 40 | Mostly moves bookings earlier, which secures them |
| Email newsletter with coat-group block | n/a | 1 to 3 | Low response, zero marginal cost |

## Incrementality: the number that matters

Most clients who book after a personalized nudge would have booked eventually. The gain is the part that would not have happened: an extra visit in the year, a shorter interval, an add-on, or a client who did not drift away. A reasonable planning assumption is that 30% to 50% of bookings following a nudge are incremental (unsourced estimate). The models in [revenue-impact.md](revenue-impact.md) use the low end.

## Measuring on a small list

With 230 messages in a segment, a 10% versus 13% difference is noise. Do not A/B test wording. Use these instead:

| Method | How | Good for |
|---|---|---|
| **Holdout** | Randomly skip 10% to 15% of an eligible segment; compare bookings in 14 or 30 days | Segments over about 150; shows incrementality |
| **Year-over-year window** | Same segment, same weeks, last year vs this year: visits and add-on revenue | Seasonal sends |
| **Interval tracking** | Average weeks between visits by coat group, rolling 6 months | The long-run effect of breed content |
| **Cohort retention** | Of pets active 12 months ago, the share with a visit in the last 4 months | Whether the program reduces drift |
| **Redemption codes** | One code per trigger ("BDAY", "DESHED-S") at checkout | Direct attribution of gifts and packages |

Pool results over a year before drawing conclusions about any one template. Statistical limits on small lists are covered in [ai-personalization-and-segmentation](../../ai-x-marketing/ai-personalization-and-segmentation/_overview.md) and [predictive-analytics-and-churn](../../ai-x-marketing/predictive-analytics-and-churn/_overview.md).

## The scorecard

Track monthly. Ten numbers, five minutes if the log from the [playbook](playbook.md) is kept.

| # | Metric | Formula | Target (unsourced estimates) |
|---|---|---|---|
| 1 | Profile completeness | active pets with coat group, interval, date and consent / active pets | 90%+ |
| 2 | Marketing-text opt-in rate | opted-in households / active households | 60%+ |
| 3 | Messages per household per month | marketing sends / opted-in households | 0.5 to 1.5; never above 2 |
| 4 | Reply rate | replies / delivered | above 12% on seasonal sends |
| 5 | Bookings per 100 messages (14-day) | bookings from recipients in 14 days / sends x 100 | 8+ on seasonal |
| 6 | Incremental bookings | (recipient booking rate minus holdout rate) x sends | positive |
| 7 | Opt-out rate per send | STOPs / delivered | under 0.5%; investigate above 0.3% |
| 8 | Average visit interval by coat group | mean weeks between visits | falling toward target |
| 9 | Add-on attach rate | visits with an add-on / visits | up 3 to 5 points in a year |
| 10 | Error count | wrong-pet, wrong-fact, deceased-pet or complaint incidents | zero; each one reviewed |

Revenue per message is the summary figure: (incremental bookings x average ticket + add-on revenue from codes) / messages sent. For a salon running this well, $2 to $6 per marketing message is realistic (unsourced estimate), far above e-commerce figures because one booking is worth $70 to $110.

## A monthly review prompt

Paste the log (no client names) into an assistant:

```
This is my messaging log for the month: date, template, segment, sends, replies,
bookings in 14 days, add-on codes redeemed, opt-outs, holdout size and holdout bookings.
1. Compute reply rate, bookings per 100, opt-out rate and incremental bookings per send.
2. Flag any send with opt-outs above 0.5% or fewer than 3 bookings per 100.
3. Tell me which results are too small to conclude anything from (under 100 sends).
4. Suggest one template to retire and one segment to try next month. Do not overstate certainty.
```

Check the arithmetic yourself on at least one row.

## How a groomer makes money with this

- Keep the send log from day one: template, segment size, bookings in 14 days, add-on codes, opt-outs.
- Hold back 10% of any segment over 150 pets so you know what the message actually added.
- Watch opt-outs per send before anything else. Above 0.5% twice, stop that template and cut frequency.
- Judge the program on visit interval by coat group and on add-on attach rate over six months, not on one send.
- Compare everything to your own generic blast, not to e-commerce benchmarks.
- Record every error in the log. One deceased-pet message costs more than a month of gains.
