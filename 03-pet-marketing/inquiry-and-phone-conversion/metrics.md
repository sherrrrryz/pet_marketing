---
title: Inquiry Conversion Metrics
domain: pet-marketing
type: inquiry-and-phone-conversion
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, fundamentals.md, revenue-impact.md, mistakes.md, ../marketing-metrics-and-benchmarks/_overview.md, ../paid-ads-for-groomers/_overview.md, ../rebooking-and-retention/metrics.md, ../../01-marketing/booking-funnel/benchmarks.md, ../../01-marketing/booking-funnel/funnel-map-and-leak-audit.md, ../../04-ai/risks-and-compliance/call-recording-consent.md, ../../05-lead-conversion/general/funnel-metrics-and-benchmarks/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Inquiry Conversion Metrics

Most grooming owners can state their average ticket and cannot state how many inquiries they received last week. This file gives six numbers, a paper log that produces them, and a way to audit call quality. Domain-wide KPI definitions are in [../marketing-metrics-and-benchmarks/_overview.md](../marketing-metrics-and-benchmarks/_overview.md); general funnel benchmarks in [../../01-marketing/booking-funnel/benchmarks.md](../../01-marketing/booking-funnel/benchmarks.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The six numbers

| # | Metric | Formula | Cadence | Working target |
|---|---|---|---|---|
| 1 | New-client inquiries | Count of real first contacts, all channels (exclude spam and existing clients) | Weekly | Know it; trend matters |
| 2 | Live answer rate | Calls answered by a person ÷ inbound calls during open hours | Weekly | 70%+ with a front desk; 40-50% is normal for a solo groomer if text-back covers the rest |
| 3 | Reached rate | Inquiries with a two-way exchange within 1 business day ÷ inquiries | Weekly | 90%+ |
| 4 | Median first-response time | Minutes from inquiry to first human reply, open hours | Weekly | Under 60 minutes |
| 5 | Inquiry-to-booked rate | First appointments booked ÷ new-client inquiries | Weekly, by channel monthly | 50%; 60%+ is strong |
| 6 | New-client show rate | First appointments completed ÷ first appointments booked | Monthly | 90%+ |

The targets are working estimates (unsourced); no published grooming benchmark for these was found. Published figures from other trades, and their limits, are in [benchmarks](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/benchmarks.md); what exists for grooming is in the [grooming benchmark table](../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md). Exact definitions: [metric definitions](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/metric-definitions.md).

Two derived numbers connect this to money:

- **Cost per booked new client** = marketing spend ÷ new clients booked. If $600 of ads produce 30 inquiries, the cost is $20 per inquiry; at a 35% booking rate that is $57 per booked client ($600 ÷ 10.5), and at 55% it is $36 ($600 ÷ 16.5). Conversion is the cheapest way to lower acquisition cost. Ad benchmarks: [../paid-ads-for-groomers/_overview.md](../paid-ads-for-groomers/_overview.md).
- **Value per inquiry** = inquiry-to-booked rate × show rate × first-year client value. At 50% × 90% × $315 that is about $142 per inquiry; every unanswered inquiry is that much expected revenue left on the floor ([revenue-impact.md](revenue-impact.md)).

## The two-week inquiry log

Software rarely captures the whole picture because inquiries arrive on five channels. Run a manual log for 14 days, then quarterly.

| Date / time | Channel | New or existing | Pet / breed | Answered live? | First reply (min) | Outcome | If not booked, why | Source |
|---|---|---|---|---|---|---|---|---|
| 12/3 9:42 | Call | New | Mini doodle | No, text-back | 35 | Booked 12/10 | | Google |
| 12/3 11:15 | IG DM | New | Husky | n/a | 120 | Quoted, no reply | Price? | Instagram |
| 12/3 14:02 | Call | New | Shih tzu | Yes | 0 | Waitlist | No slot for 4 wks | Referral |

**Outcome codes:** Booked / Waitlist / Quoted-pending / Lost / Not a fit / Spam.

**Reason codes for not booked:** Price / No availability soon enough / Out of area / Service not offered / No reply after quote / Wanted to think / Could not reach back.

Paper by the phone works. Tally marks are acceptable; the point is the reason column.

### Where to pull the counts

| Channel | Where the count lives |
|---|---|
| Calls | Carrier or VoIP call log; grooming software call log if calls route through it. Note that Google Business Profile no longer provides call history (removed July 31, 2024, [Google](https://support.google.com/business/answer/14919056?hl=en)) |
| Texts | Business number message threads |
| Instagram / Facebook | Meta Business Suite inbox and its Insights messaging tab, which shows response rate and response time ([Social Media Examiner, 2023](https://www.socialmediaexaminer.com/how-to-improve-customer-acquisition-on-facebook-and-instagram/)) |
| Marketplaces | Each platform's lead dashboard |
| Web forms / booking requests | Form notifications; booking-request list in your software |
| Source | "How did you hear about us?" on the intake form ([new-client-intake.md](new-client-intake.md)) |

For shops spending on ads, a call-tracking number per source shows which campaigns make the phone ring. One veterinary hospital using this method found that only about 1 in 2 to 1 in 3 calls from its Google Ads were prospective clients, the rest being existing clients who clicked an ad ([Spinks, Vetsource](https://vetsource.com/blog/convert-more-veterinary-phone-shoppers-to-new-clients)). Expect the same in grooming and exclude existing clients before judging an ad.

## Reading the log: which leak is yours

| Pattern in the log | Diagnosis | Go to |
|---|---|---|
| Many calls, low live answer rate, few replies to text-back | Coverage problem | [missed-call-and-after-hours.md](missed-call-and-after-hours.md) |
| Reached rate fine, lots of "Quoted, no reply" | Price framing or no follow-up | [price-shopper-scripts.md](price-shopper-scripts.md), [dm-and-text-inquiries.md](dm-and-text-inquiries.md) |
| "No availability soon enough" dominates | Capacity or waitlist problem; also a pricing signal | [waitlist-management.md](waitlist-management.md) |
| Many "wanted to think" | Not asking for the appointment | [phone-scripts.md](phone-scripts.md) |
| Booked rate fine, show rate under 85% | Intake and deposit problem | [new-client-intake.md](new-client-intake.md) |
| Many "not a fit" | Marketing is attracting the wrong inquiries (area, breed, service) | [../google-business-profile-local-seo/_overview.md](../google-business-profile-local-seo/_overview.md) |

A full leak-audit method is in [../../01-marketing/booking-funnel/funnel-map-and-leak-audit.md](../../01-marketing/booking-funnel/funnel-map-and-leak-audit.md).

## Call-quality checklist

Score five calls a month per person who answers, by listening live, by a mystery call from a friend, or from recordings where lawful ([call recording laws](../../05-lead-conversion/general/calling-texting-compliance/call-recording-laws.md)). The full rubric and coaching method are in the [call-scoring rubric](../../05-lead-conversion/general/phone-call-handling/call-scoring-rubric.md). If you only check five things on a grooming call, check these:

1. Asked for and used the pet's name.
2. Asked breed, weight, last groom, and about bites, health, age and vaccines, before any time was offered.
3. Gave a range, said what is included, and said the price is confirmed before work starts.
4. Offered two specific times.
5. Took a mobile number and sent the confirmation within five minutes.

Items 1, 2 and 4 are the ones most often skipped (unsourced observation).

## Multi-location view

Report the six numbers per location, per week, side by side. The spread between the best and worst location on inquiry-to-booked rate is usually the largest and cheapest growth opportunity in the group (unsourced observation): copy the best site's script and coverage plan before buying more leads for the worst one. A central booking team should also report abandoned calls and average wait.

## How a groomer makes money with this

- Run the two-week log now. It is free and identifies which one of five leaks to fix first.
- Compute value per inquiry for your shop (booking rate × show rate × first-year value). Put the number on the wall; it changes how seriously everyone treats a ringing phone.
- Re-run cost per booked client after each fix. A move from 35% to 55% booked cuts the cost of a new client by more than a third with no change in ad spend ($57 to $36 in the example above).
- Score calls monthly and coach the skipped items. Then translate the lift into dollars with [revenue-impact.md](revenue-impact.md).
