---
title: Speed-to-lead evidence, benchmarks and the metrics to track
domain: ai
type: ai-lead-capture-chat-and-dm
angle: metrics-and-benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - revenue-impact.md
  - handoff-and-lead-qualification.md
  - mistakes-and-failure-modes.md
  - ../ai-marketing-analytics-and-reporting/weekly-ai-report.md
  - ../../cost-and-roi/measurement-plan.md
  - ../../ai-x-pet-grooming/ai-receptionist-and-phone/measuring-recovered-revenue.md
  - ../../../01-marketing/booking-funnel/frameworks.md
  - ../../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md
  - ../../../01-marketing/booking-funnel/metrics.md
  - ../../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md
sourcing: mixed
last_updated: 2026-12-24
---

# Evidence, benchmarks and metrics

## Part 1: what the speed-to-lead research actually says

The claim "reply within five minutes or lose the lead" is repeated everywhere. Here is what stands behind it, and how far it applies to a grooming shop.

| Source | What it measured | Finding | Caveat for groomers |
|---|---|---|---|
| Oldroyd, McElheran and Elkington, "The Short Life of Online Sales Leads," Harvard Business Review, March 2011 ([HBR](https://hbr.org/2011/03/the-short-life-of-online-sales-leads); [BYU archive record](https://scholarsarchive.byu.edu/facpub/9711)) | Audit of 2,241 US companies' response to a web lead, plus analysis of lead outcomes | Firms that tried to contact a lead within an hour were about seven times as likely to qualify it as those that tried an hour later, and more than 60 times as likely as those that waited a day or more. Many companies took over a day; roughly a quarter never responded. | B2B and consumer sales by phone, 2011. The article is paywalled; figures here are as widely reported from it. |
| Lead Response Management Study, InsideSales.com with Dr. James Oldroyd, 2007 ([archived summary PDF](https://www.mortech.com/hs-fs/hub/25649/file-13535879-pdf/docs/mit_study.pdf)) | About 15,000 leads and 100,000 call attempts at six companies | Odds of contacting a lead fell about 100-fold, and odds of qualifying about 21-fold, between a 5-minute and a 30-minute first call | Vendor data analyzed by an academic, often mislabeled "the MIT study"; not peer reviewed; phone call-backs to web forms |
| Drift lead response survey ([as reported by Salesloft](https://salesloft.com/resources/blog/lead-response-survey)) | Test inquiries to 433 companies | Only about 7% replied within five minutes; 55% had not replied after five business days | B2B software companies |
| NP Digital, February 2026 ([Neil Patel](https://neilpatel.com/marketing-stats/response-time-new-leads/)) | Survey of 500 marketers | 3% said they respond within 5 minutes; 31% take 24 hours or more | Self-reported; not local services |
| EZ Texting 2026 Consumer Texting Behavior Report ([EZ Texting](https://www.eztexting.com/report/2026-consumer-texting-behavior-report)) | 959 US consumers | 87% check a new text within 15 minutes; nearly 70% expect a business to reply within an hour | Published by a texting vendor |

**What it is fair to conclude.** No study we found measures response time against booking rate for grooming, or for any pet service. The research consistently shows three things that transfer: interest decays within minutes to hours, most businesses respond far slower than customers expect, and customers who text expect an answer within the hour. For a purchase where the customer is messaging two or three nearby groomers at once, being first with a clear answer is a reasonable working assumption, not a proven multiplier. Do not put "21x" or "391%" in your own planning; measure your own before-and-after instead. The general-marketing treatment of the same evidence, including phone calls, is in [missed-calls-and-speed-to-lead](../../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md).

**Vendor claims.** Chat vendors publish resolution rates and conversion lifts (Tidio's pages cite Lyro resolution rates between 67% and 75% depending on the page, per third-party readings; Podium cites sub-minute response times). These are marketing figures from the vendor's whole customer base, not grooming results. See [`vendor-claimed-results-and-how-to-read-them`](../../case-studies/vendor-claimed-results-and-how-to-read-them.md).

## Part 2: the numbers to track

Eight metrics, in order of importance. The first three decide whether the agent stays.

| Metric | Definition | How to get it | Working target |
|---|---|---|---|
| **1. Inquiry-to-booking rate (new clients)** | New-client inquiries that become a completed first groom ÷ all new-client inquiries | Count inquiries from the tool's conversation log; count first grooms tagged with source in your grooming software | Your own baseline plus 5 to 15 points (unsourced; no public grooming benchmark exists) |
| **2. First response time** | Median minutes from the customer's first message to the first useful reply | Tool dashboard; or sample 20 threads | Under 1 minute with an agent, all hours |
| **3. Cost per booked new client** | (Tool fees + your time at an hourly value) ÷ new clients booked via the channel | Monthly | Well under first-ticket value; see [revenue-impact.md](revenue-impact.md) |
| **4. Handoff rate** | Conversations passed to a human ÷ all conversations | Tool tags | 20% to 40% is healthy for grooming (unsourced); under 10% suggests the bot is answering things it should not |
| **5. Handoff response time** | Median time from handoff to the human's reply | Sample weekly | Under 60 minutes in open hours; by 9 am next day after hours. A hurt or ill pet: at once, any hour, and the bot has already said to go to a vet |
| **6. After-hours share** | Inquiries arriving outside open hours ÷ all inquiries | Timestamp export | Descriptive; tells you how much you were missing |
| **7. Wrong-answer rate** | Audited conversations with a factual or policy error ÷ conversations audited | Read 20 a week | Under 2%; zero on price, vaccines and health |
| **8. Drop-off point** | Where conversations go silent: after greeting, after range, after link | Tag or sample | Diagnostic |

Also watch: opt-outs and complaints about the bot, show-up rate of agent-booked first grooms (if bot-booked clients no-show more, add a deposit; see [`no-show-prediction-and-prevention`](../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md)), and second-visit rate of clients who came through chat.

### Why "resolution rate" is not on the list

A vendor's containment or resolution rate counts conversations the bot ended without a human. A conversation where the customer got a price range and silently went elsewhere counts as "resolved." Booking rate is the number that pays.

## Part 3: measuring your baseline before you start

Do this for two to four weeks before turning the agent on. It takes five minutes a day.

1. Make a tally sheet with one row per new-client written inquiry: date, time received, channel, time of your first real reply, booked (Y/N), showed (Y/N).
2. Scroll back through Instagram, Messenger, your text threads and web-form emails for the last 30 days and fill it in. Timestamps are all there.
3. Calculate: number of inquiries, share after hours, median response time, booking rate, and booking rate for inquiries answered within an hour versus later. That last split is your own speed-to-lead study, and it is more useful to you than any published one.

Illustration of what the split can look like (invented numbers to show the arithmetic, not data): 90 inquiries; 54 answered within an hour, 22 of them booked (41%); 36 answered later, 5 booked (14%); overall 27 of 90 (30%).

## Part 4: a weekly scorecard

```
WEEK OF [DATE]
New-client inquiries: web chat __  IG/FB DM __  text __  total __
Arrived after hours: __ ( __ %)
Median first response: __ min
Handed off: __ ( __ %)   Median handoff reply: __ min
Booked first groom: __ ( __ % of inquiries)
Showed: __
Transcripts audited: 20   Errors found: __   Fact-sheet lines added: __
Tool cost this week: $__   Cost per booked new client: $__
One thing to change next week: ______
```

You can have a general AI assistant fill this in from an exported conversation log; a prompt for that belongs to [`weekly-ai-report`](../ai-marketing-analytics-and-reporting/weekly-ai-report.md). Remove phone numbers and names before pasting logs into a consumer AI tool; see [`privacy-and-client-data`](../../risks-and-compliance/privacy-and-client-data.md).

## Part 5: reading the numbers

- **Fast response, booking rate unchanged.** The bottleneck is after the answer: price presentation, booking page friction, or no open slots. Check the drop-off point.
- **Booking rate up, show rate down.** Low-commitment bookings. Add a deposit for new clients.
- **Handoff rate above 50%.** The fact sheet is thin, or your services need judgment more than facts. Add facts first.
- **Handoff response time slow.** The agent is hiding the problem it was meant to solve. Fix notifications and ownership before anything else.
- **Wrong answers on price.** Remove conflicting sources (old web pages) from the knowledge base.
- **Lots of chats, few new clients.** Existing clients are using the channel to reschedule. That is useful, but count it as time saved, not acquisition.

## How a groomer makes money with this

- Build the 30-day baseline tally before buying anything. It often shows that the cheapest fix is simply replying faster to the leads you already get.
- Track inquiry-to-booking rate for new clients as the single headline number, split by channel.
- Audit 20 transcripts a week for the first two months; each error found is cheaper than a bad review.
- Ask every new client how they first contacted you and record it, so the agent's bookings can be counted.
- Review the scorecard monthly against the tool's invoice. After 60 days compare the money kept from new clients with the fee: at 3x or more keep it, at 1-3x make one 30-day fix, below 1x cancel.
