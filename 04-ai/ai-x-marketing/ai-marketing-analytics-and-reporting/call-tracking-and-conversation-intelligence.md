---
title: Call tracking and conversation intelligence for groomers - what callers asked and why they did not book
domain: ai
type: ai-marketing-analytics-and-reporting
angle: call-tracking-and-conversation-intelligence
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [_overview.md, attribution-for-a-local-business.md, tools-and-vendors.md, kpi-prompts.md, ../../ai-x-pet-grooming/ai-receptionist-and-phone/measuring-recovered-revenue.md, ../../ai-x-pet-grooming/ai-receptionist-and-phone/missed-call-economics.md, ../../risks-and-compliance/call-recording-consent.md, ../../../01-marketing/marketing-analytics-attribution/call-and-booking-attribution.md, ../../../05-lead-conversion/general/phone-call-handling/, ../../../05-lead-conversion/general/missed-calls-and-after-hours/, ../../../06-skills/analytics-and-reporting/callrail--mcp.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Call tracking and conversation intelligence

Most grooming bookings from new clients still involve a phone call or a text (unsourced observation; see [inquiry-and-phone-conversion](../../../03-pet-marketing/inquiry-and-phone-conversion/) for the sourced picture). Website analytics cannot see any of it. Call tracking closes that gap in two steps:

1. **Call tracking** gives each marketing channel its own phone number that forwards to your real line, so every call is logged with its source, time, duration and whether it was answered.
2. **Conversation intelligence** records and transcribes the call, then uses AI to summarize it and tag it: new or existing client, service asked about, booked or not, and the reason if not.

The second step is where the money is. Knowing that Google Ads produced 31 calls is mildly useful. Knowing that 14 new callers last month did not book because the next opening was three weeks out is a decision.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Do you need it?

| Situation | Recommendation |
|---|---|
| Home-based solo, fully booked, no ads | No. A tally sheet is enough |
| Solo mobile, hands busy, most inquiries by text | Probably not. Fix response speed first ([solo-groomer-hands-busy-problem](../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/)); your text thread is already a transcript |
| Salon with a front desk, 150+ inbound calls a month, any ad spend | Yes, for at least a 60 to 90 day diagnostic |
| Salon already running an AI receptionist | You already have transcripts and call outcomes. Use those before buying a second tool ([measuring-recovered-revenue.md](../../ai-x-pet-grooming/ai-receptionist-and-phone/measuring-recovered-revenue.md)) |
| Multi-location | Yes, permanently. It is the only way to compare phone handling across sites |

The 150-call line is an unsourced rule of thumb: below it, an owner can listen to a sample personally.

## What it costs (as of Dec 2026)

Prices from third-party listings disagree; treat all as unverified and check the vendor page.

| Vendor | Entry price reported | AI layer | Source |
|---|---|---|---|
| CallRail | Entry plan $50 a month plus usage (see [vendor comparison](../../ai-x-pet-grooming/ai-receptionist-and-phone/vendor-comparison.md)); older listings show $45-55 | Conversation Intelligence add-on: $50 a month standard, $95 a month premium after a 14-day trial, per CallRail's own landing page | [Capterra](https://www.capterra.com/p/141829/CallRail/pricing/) (site refused our check); [CallRail](https://www.callrail.com/lp/conversation-intelligence-plans); [CloudTalk review, Feb 2025](https://www.cloudtalk.io/blog/callrail-pricing/) |
| CallRail bundles | $165 and $215 a month tiers listed on Software Advice | Included | [Software Advice](https://www.softwareadvice.com/call-center/callrail-profile/) |
| WhatConverts | Single-account plans at $40, $60, $100 and $160 a month billed annually, each with a $30 monthly usage credit; monthly billing costs more | The $40 plan tracks calls only; forms and chats start at $60 | [WhatConverts pricing](https://www.whatconverts.com/pricing/), read Dec 2026 |

Usage (extra numbers and minutes) is billed on top with both vendors; confirm current rates on [CallRail's pricing page](https://www.callrail.com/pricing?src=feed) and [WhatConverts' pricing help page](https://www.whatconverts.com/help/docs/whatconverts-admin/pricing-and-plans/understand-whatconverts-pricing/). A realistic all-in figure for one salon with four or five tracking numbers and transcription is $100 to $170 a month (unsourced estimate built from the listed prices).

CallRail also announced a connector that brings its call data and transcripts into Claude and ChatGPT, plus an in-product chat assistant called Ask Ringo ([CMSWire](https://www.cmswire.com/the-wire/callrail-makes-call-and-lead-insights-more-accessible-with-mcp-connector-and-ask-ringo/)). That means the question "which calls last month were new doodle owners who didn't book, and why?" can be asked in plain English. The transcripts hold names and phone numbers, so connect it only to an assistant you have approved for client data, with training turned off. Notes on the connector are in [06-skills callrail--mcp.md](../../../06-skills/analytics-and-reporting/callrail--mcp.md).

## Setup in an afternoon

1. **List your channels.** Typical set: Google Business Profile, website (organic), Google Ads, Local Services Ads (Google supplies its own number there), Facebook/Instagram, printed material, van wrap.
2. **Buy one local-area-code number per channel.** Four or five is enough. More numbers mean thinner data per number.
3. **Website:** install the vendor's script so the number shown on the site swaps according to how the visitor arrived (dynamic number insertion).
4. **Google Business Profile:** the common practice is to put the tracking number as the primary phone and keep your real number as an additional phone so Google still sees the number that matches your other listings (model knowledge; confirm in your vendor's GBP guide). Leave every other directory listing on your real number.
5. **Offline:** static numbers on the flyer, van and vet-office cards.
6. **Turn on recording and transcription** with the consent announcement (next section). Some tools record by default, so check that setting, and hear the announcement on a test call, before any number goes public.
7. **Define the tags** the AI should apply. Start with the eight below.
8. **Port nothing.** Your real number stays yours. If you cancel, you lose only the tracking numbers; do not print one on anything permanent such as a storefront sign.

Google's own Business Profile call history feature was withdrawn in 2024 ([Google Business Profile Help](https://support.google.com/business/answer/14919056?hl=en)); the performance page still reports a count of call-button taps, but a tap is not a connected call, and there is no recording or outcome. That is why a tracking number on GBP is the only way to see what those calls were.

## Recording consent, in two lines

Federal law and most states allow recording with one party's consent, but a group of states including California, Florida, Illinois, Pennsylvania and Washington require all parties to consent (model knowledge; state list and details in [call-recording-consent.md](../../risks-and-compliance/call-recording-consent.md)). Play "this call is recorded and transcribed by our service provider" at the start of every inbound call regardless of state, and tell staff in writing that calls are recorded and reviewed.

## The eight tags that matter for a groomer

| Tag | Values | Why |
|---|---|---|
| Caller type | New client / existing client / vendor or spam | New-client calls are the ones marketing paid for |
| Purpose | Book / reschedule or cancel / price question / pickup status / complaint / other | Pickup-status calls are a process problem, not marketing |
| Outcome | Booked / waitlisted / not booked / message taken | The conversion rate |
| Reason not booked | No opening soon enough / price / size, breed or temperament not accepted / vaccination requirement / service not offered / caller said they would think about it / call ended abruptly | The actionable field |
| Pet | Breed or size as stated | Demand mix |
| Service | Full groom / bath / nails only / de-shed / puppy first groom / cat | Demand mix |
| Price quoted | Yes with number / range / refused to quote | Tests whether staff follow the quoting policy ([pricing-disclosure-and-quotes](../../../05-lead-conversion/general/pricing-disclosure-and-quotes/)) |
| Next step offered | Deposit link sent / callback promised / none | Tests follow-up |

Built-in conversation intelligence will auto-tag some of these. For the rest, or if you have transcripts from another source (an AI receptionist, a VoIP system), run the transcript-tagging prompt in [kpi-prompts.md](kpi-prompts.md) over an export. Remove caller names and phone numbers first.

## Worked example: one month in a three-groomer salon

Assumptions (invented for illustration): 300 inbound calls; first-year value of a recurring new client $650; tool cost $150 a month.

| | Count |
|---|---|
| Inbound calls | 300 |
| Missed in business hours | 54 (18%) |
| Answered, existing clients (rebook, reschedule, "is Bella ready?") | 162 |
| Answered, new-client inquiries | 84 |
| - Booked | 46 (55%) |
| - Not booked | 38 |

Reasons for the 38, from AI tags checked against a 15-call sample:

| Reason | Calls | Fix |
|---|---|---|
| No opening within two weeks | 14 | Ask the same safety questions, then offer the waitlist and a specific date; hold two new-client slots a week ([waitlists-and-full-book](../../../05-lead-conversion/general/waitlists-and-full-book/)) |
| Price | 9 | Review the quote script, not the price ([objection-handling](../../../05-lead-conversion/general/objection-handling/)) |
| Said they would think about it, no follow-up | 7 | Ask about bites, health, age, vaccines and mats on the call. If all is clear, ask, "Can I text you the booking link?", and send it the same day |
| Size or breed not accepted | 5 | Nothing; correct decline |
| Vaccination paperwork | 3 | Ask for a photo of the certificate; offer a time once a named person has seen it |

If the waitlist script and the same-day text recover 6 of the 21 calls in rows one and three, and you can free slots for them, that is 6 new clients a month, about $2,340 of expected first-year revenue (60% become regulars, $390 each), or roughly $1,000 after groomer pay and other per-dog costs, against $150 of tooling and perhaps two hours of the owner's time. Separately, the 54 missed calls probably include around 18 new-client inquiries at the same mix (84 of 246 answered calls were new-client inquiries, about a third), which is the case for a text-back or AI receptionist ([missed-call-economics.md](../../ai-x-pet-grooming/ai-receptionist-and-phone/missed-call-economics.md)).

The 162 existing-client calls are a finding too. If 40 of them are "is my dog ready?", an automatic ready-for-pickup text removes those calls and frees the phone for new clients.

## Reading it weekly and monthly

- **Weekly (5 minutes):** calls, missed %, new-client inquiries, booked %. These feed lines 8 to 11 of the [weekly AI report](weekly-ai-report.md).
- **Monthly (30 minutes):** reasons-not-booked table; calls and booked new clients per channel for the [source ROI table](attribution-for-a-local-business.md); listen to five calls the AI tagged "not booked" yourself. The listening is not optional: AI summaries flatten tone, and tone is often the problem.

## Limits and honest caveats

- Transcription stumbles on pet names, breed names ("Coton", "Xolo"), barking and speakerphone. Expect tags to be wrong on some calls; verify a sample before acting on a category (unsourced caution, no error rate measured).
- A tracking number shows which listing the caller dialed from, not why they chose you. A referred client who looked you up on Google Maps is logged as "GBP". Keep asking the question.
- Staff behave differently when they know calls are reviewed. Use it for coaching, with the script in [front-desk-training-and-accountability](../../../05-lead-conversion/general/front-desk-training-and-accountability/), not for ambushes.
- You can run it for a quarter as a diagnostic, fix the top two reasons, and cancel. Not every shop needs it forever.

## How a groomer makes money with this

1. If you have a front desk and 150 or more calls a month, run call tracking with transcription for 60 to 90 days, with the recording notice playing on every call from day one. Budget about $100 to $170 a month.
2. Tag every new-client call with outcome and reason not booked. Rank the reasons. Fix the top one with a script change. In the example, availability and follow-up lost more callers than price did.
3. Count new-client calls that booked per channel, and feed that, not platform "conversions", into ad decisions and into Google Ads as the conversion signal.
4. Use the existing-client call mix to remove avoidable calls (pickup status, directions, hours) with automatic texts, so the line is free for new callers, who bring about $650 a year each in sales (about $280 kept in a commission salon) if they become regulars.
5. Listen to five "not booked" calls a month yourself, then coach one behavior.
