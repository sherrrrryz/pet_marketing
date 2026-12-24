---
title: Paid-call waste — what unanswered calls cost on Google Ads, Local Services Ads and Google Business Profile, and how an agent changes ad ROI
domain: ai
type: ai-receptionist-and-phone
angle: paid-call-waste
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, missed-call-economics.md, measuring-recovered-revenue.md, voice-vs-text-back.md, vendor-comparison.md, integration-recipes.md, ../../ai-x-marketing/ai-paid-ads/local-services-ads-and-ai.md, ../../ai-x-marketing/ai-paid-ads/conversion-tracking-for-ai-bidding.md, ../../ai-x-marketing/ai-paid-ads/budget-and-bidding-guardrails.md, ../../../01-marketing/paid-search/local-services-ads.md, ../../../01-marketing/paid-search/conversion-tracking.md, ../../../01-marketing/local-seo-google-business-profile/citations-and-nap.md, ../../../01-marketing/local-seo-google-business-profile/metrics.md, ../../../03-pet-marketing/paid-ads-for-groomers/google-local-services-ads.md, ../../../03-pet-marketing/paid-ads-for-groomers/tracking-and-attribution.md, ../../../03-pet-marketing/inquiry-and-phone-conversion/missed-call-and-after-hours.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Paid-call waste

A missed call from a regular is an inconvenience. A missed call from an ad is a purchase you threw away: you paid Google to make the phone ring and then did not pick it up. This file works out what that costs, how a voice agent or a text-back changes the return on ad spend, and how to measure it. [missed-call-economics.md](missed-call-economics.md) covers missed calls in general; this file covers only the calls you paid for or earned through your listing.

## How each source bills you when nobody answers

| Source | What you pay for | What happens on a missed call | Source (read 24 Dec 2026 unless noted) |
|---|---|---|---|
| Google Search ads with a call asset | The click on the call button, at the same cost as a headline click | You pay the full click whether or not anyone answers. Call length does not change the price | [Google Ads help](https://support.google.com/google-ads/answer/2453991), per search results |
| Google call-only ads | Same, per click to call | Same. Note these are being retired: creation of new call-only ads was removed in February 2026 and existing ones stop serving in February 2027. Move to responsive search ads with call assets | [Google Ads help](https://support.google.com/google-ads/answer/16598240) |
| Google Local Services Ads | Per lead | **A missed call during your business hours is charged if the caller stays on the line more than 20 seconds.** Voicemail or an automated greeting counts as a connected call and is charged after 20 seconds, whether or not a message is left. Calls outside your business hours or ad schedule are not charged when unanswered. A short missed call that you return and speak on is charged once | [Google Local Services help](https://support.google.com/localservices/answer/7195435?hl=en) |
| Google Business Profile call button | Nothing to Google | No fee, but the call exists because of the reviews, photos and ranking work you paid for in time. A missed GBP call usually goes to the next listing in the map pack | Model knowledge |

The Local Services rule is the newer and harsher one. Trade press reported that Google notified advertisers in August 2026 of missed-call charges starting October 1, 2026 ([PPC Land](https://ppc.land/google-lsa-advertisers-face-missed-call-charges-from-october-1/), per search results); the help page now states the 20-second rule without an effective date. Google says a follow-up contact from the same number within 15 days is not charged again, and that leads judged invalid or low quality are credited automatically within a 30-day review. A missed call from a real customer is not invalid, so do not expect a credit for it. Wider Local Services setup is in [../../ai-x-marketing/ai-paid-ads/local-services-ads-and-ai.md](../../ai-x-marketing/ai-paid-ads/local-services-ads-and-ai.md).

One consequence worth pausing on: under this rule your **voicemail greeting costs money**. A caller who listens to "You've reached Pawfect Grooming, we're with a dog right now..." for 21 seconds and hangs up is a charged lead.

## Dollar math

Assumptions, all replaceable with your own numbers:

- Search click price $4. One 2026 guide puts grooming keywords at $3-$7 in competitive metros and Local Services leads at $15-$40, without citing data ([Graphed](https://www.graphed.com/blog/google-ads-for-pet-grooming), Sept 2026). A contractor benchmark lists mobile grooming Local Services leads at $17.12 ([99 Calls](https://blog.99calls.com/2026/05/07/lsa-cost-per-lead-by-industry-for-service-contractors/), per search results). Treat all three as rough.
- Local Services lead price $25.
- Missed-call rate 28%, the cross-industry average CallRail reports for its platform ([CallRail](https://www.callrail.com/blog/missed-calls-costing-your-business)). A groomer working alone may be far higher. Use your own log.
- Expected first-year value of a new-client booking: $293 (salon, $78 ticket), from [missed-call-economics.md](missed-call-economics.md).
- 60% of ad callers are new clients ready to book, and you book half of those you speak to (unsourced estimates).

### Example 1: salon spending $900 a month on Search

| Line | Calculation | Result |
|---|---|---|
| Clicks | $900 / $4 | 225 |
| Clicks that are calls | 30% of clicks (unsourced estimate) | 68 calls |
| Missed | 68 x 28% | 19 calls |
| Click spend on missed calls | 19 x $4 | **$76 a month** |
| New clients lost | 19 x 60% x 50% | 5.7 |
| First-year contribution lost | 5.7 x $126 ($293 of revenue, 43% kept) | **about $720 a month**, if you had slots for them |

The wasted click spend is small. The lost bookings are about nine times larger, even after groomer pay and supplies. This is why "we only waste $76" is the wrong way to read the report.

### Example 2: mobile groomer on Local Services Ads

Mobile ticket $115, expected first-year value $646.

| Line | Calculation | Result |
|---|---|---|
| Leads charged | 32 a month at $25 | $800 |
| Of which missed calls over 20 seconds | 40% miss rate while driving and grooming (unsourced estimate) | 13 leads, **$325 paid for nothing** |
| Called back and reached | 4 of 13 | 4 conversations |
| Never reached | 9 | 9 x 60% x 50% x $562 kept = **about $1,520 of first-year contribution**, if the van has room |

Here the direct waste is real money: 40% of the ad budget buys rings.

### What that does to cost per new client

| | Leads paid | New clients booked | Ad cost per new client |
|---|---|---|---|
| Mobile groomer, 40% missed | 32 ($800) | 19 answered x 60% x 50% = 5.7, plus 1.2 from callbacks = 6.9 | $116 |
| Same, calls answered by an agent that books or texts a link, converting at half the human rate on the 13 overflow calls | 32 ($800) | 5.7 + 13 x 60% x 25% = 7.7 | $104, or $112 with a $60 agent |
| Same, agent converting at the human rate | 32 ($800) | 9.6 | $83, or $90 with the agent |

The agent pays for itself here if it books one extra new client every nine months ($562 / $60). The honest range is wide because nobody has published how well AI agents convert grooming ad calls; measure your own.

## Four fixes, cheapest first

1. **Match the ad schedule to the hours you can answer.** In Local Services Ads, unanswered calls are charged only inside both your business hours and your ad schedule. If Tuesday is a solo day with back-to-back doodles, pause ads on Tuesday. Free.
2. **Shorten or remove the voicemail greeting on the ad line.** Under the 20-second rule a long greeting turns hang-ups into charges. Free.
3. **Missed-call text-back.** Sends "[BUSINESS NAME]: sorry we missed you. Pet hurt or ill? Call a vet now. To book, reply with your dog's breed and age, vaccines, and any bites or health problems. Reply STOP to opt out" within seconds. Cheap, and it rescues some Search and GBP callers. Two cautions: calls from ads arrive through Google forwarding numbers, so confirm on a test call that your phone system sees the caller's real mobile number before relying on it; and a text-back does nothing to stop the Local Services charge, because the caller has already waited or hung up. Setup in [../../no-code-workflows/missed-call-text-back.md](../../no-code-workflows/missed-call-text-back.md).
4. **Voice agent on no-answer.** The call is answered in the same attempt, the lead you are charged for becomes a conversation, and the caller gets the booking link, after the health, bite, age and vaccine questions, while still interested. Set the forward delay to 15 seconds or less on ad lines so the agent picks up before the 20-second mark matters. Carrier steps in [integration-recipes.md](integration-recipes.md).

A point to check before fix 4: Local Services Ads rank partly on responsiveness, and Google reviews lead quality from the call. Google's help page treats an automated greeting as a connected call, so an agent answering is billed like any answered call. Whether heavy AI answering affects ranking or lead credits is not documented; not verified. Tell the agent to identify the business by its exact Local Services name.

## How to measure it

You need three numbers per source each month: calls, answered calls, and new clients booked.

**Step 1. Turn on what Google already gives you.**

- Google Ads: enable call reporting so call-asset calls run through Google forwarding numbers. A call counts as a conversion after 60 seconds by default, and you can change the length ([Google Ads help](https://support.google.com/google-ads/answer/6095882), per search results). Shorter calls are still billed as clicks but never show as conversions, which hides exactly the waste you are looking for. Add the "phone calls" and "missed calls" columns where available.
- Local Services Ads: the lead inbox lists each charged lead and whether it was answered. Export it monthly.
- Google Business Profile: the Performance report counts taps on the call button, not answered calls ([Google help](https://support.google.com/business/answer/9918094), per search results). Google removed call history from Business Profile on July 31, 2024, so there is no native answered or missed split.

**Step 2. Add call tracking if you spend more than about $500 a month on ads.** A tracking tool gives each source its own number that forwards to your line and logs answered, missed and duration. Leave call recording off unless callers hear a notice first ([rules](../../risks-and-compliance/call-recording-consent.md)). CallRail's entry plan is $50 a month for 5 local numbers and 250 minutes, and its Voice Assist agent starts at $95 a month ([CallRail pricing](https://www.callrail.com/pricing), read 24 Dec 2026). Use one number for Search ads and one for the website. For Google Business Profile, the usual practice is to set the tracking number as the primary phone and keep your real number as an additional phone so directory listings stay consistent (model knowledge; see [citations-and-nap.md](../../../01-marketing/local-seo-google-business-profile/citations-and-nap.md)). Leave the Local Services number alone; Google supplies its own.

**Step 3. Log it.** Add a "Source" column to the lead log from [integration-recipes.md](integration-recipes.md), then fill this table monthly:

```
Source | Spend $ | Calls | Answered by staff | Answered by AI | Missed |
New clients booked | Cost per call | Cost per answered call |
Cost per new client | Spend on missed calls $
```

**Step 4. Ask a general AI assistant to read it.**

```
Here is one month of call data by source for my grooming business:
[PASTE TABLE]. My expected first-year value of a new client is $[VALUE].
For each source, calculate missed-call rate, spend on missed calls, cost per
new client, and first-year return per ad dollar. Tell me which hours and days
have the most missed paid calls: [PASTE CALL LOG: TIMES AND OUTCOMES ONLY, NO PHONE NUMBERS OR NAMES].
Recommend an ad schedule and say whether the numbers justify a voice agent
at $[FEE] a month. Show the arithmetic. Flag any figure based on fewer than
20 calls as too small to trust.
```

**Step 5. Feed answered-and-booked calls back to Google.** Smart bidding optimises toward whatever you count as a conversion. If a 61-second call with your voicemail counts, Google buys more of them. Import booked appointments or use longer call thresholds; see [conversion-tracking-for-ai-bidding.md](../../ai-x-marketing/ai-paid-ads/conversion-tracking-for-ai-bidding.md).

## Benchmarks to aim for

| Measure | Starting point seen in general data | Target |
|---|---|---|
| Paid calls answered live (staff or AI) | 72% answered on average per CallRail's platform figure | 95% or more during the ad schedule |
| Local Services spend on unanswered leads | Unknown for grooming | Under 5% of spend |
| Time to first response on a missed paid call | Often never: Quo found 69% of missed calls were not returned ([Quo](https://www.quo.com/blog/small-business-callback-statistics/)) | Under 1 minute by text or agent |

Targets are working goals (unsourced estimates), not published standards.

## How a groomer makes money with this

1. Pull last month's Local Services lead list and count charged leads marked missed. Multiply by your lead price. That figure is cash already spent on nothing.
2. Today, at no cost: align the ad schedule with hours you answer, and cut the voicemail greeting on that line to one sentence.
3. If missed paid calls exceed five a month, put a voice agent on no-answer with a 15-second delay. At $126 (commission salon) to $562 (van) of first-year contribution per new client, one recovered booking covers roughly one to eleven months of a $50-$110 plan.
4. Add a source column to the lead log and review cost per new client by source monthly. Move budget toward the source with the lowest cost per booked client, not the lowest cost per call.
5. Before raising ad budget, fix answer rate. Doubling spend at a 40% miss rate doubles the waste; answering 95% of calls instead of 60% brings as many conversations as a 58% bigger budget, for the price of the agent.
