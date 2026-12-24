---
title: SMS Strategy
domain: marketing
type: email-sms-marketing
angle: sms-strategy
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [core-automated-flows.md, deliverability-and-10dlc.md, list-building-and-consent.md, scripts-and-templates.md, ../booking-funnel/waitlist-and-gap-filling.md, ../booking-funnel/reminders-and-confirmations.md, ../sales-phone-scripts/text-and-dm-sales.md, ../copywriting-persuasion/ad-and-sms-microcopy.md, ../legal-compliance/tcpa-sms-and-calls.md]
sourcing: mixed
last_updated: 2026-12-24
---

# SMS Strategy

SMS is the most direct line to a client and the easiest to abuse. The strategy: **use it for messages that are time-sensitive, personal, and answerable in one tap**, and almost nothing else.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What SMS is for in a grooming business

Ranked by revenue per message sent (ranking is an unsourced estimate):

1. **Last-minute openings** to an opted-in list: recovers cancelled slots the same day.
2. **Rebook prompts** at the client's cycle date ([core-automated-flows.md](core-automated-flows.md)).
3. **Two-way conversation**: answering "do you have anything Thursday?" faster than competitors answer the phone ([../sales-phone-scripts/text-and-dm-sales.md](../sales-phone-scripts/text-and-dm-sales.md)).
4. **Reminders, confirmations, pickup-ready**: protects revenue by cutting no-shows ([../booking-funnel/reminders-and-confirmations.md](../booking-funnel/reminders-and-confirmations.md)).
5. **Deadline announcements**: holiday books opening, price change effective date (with a link to the full email or page).
6. **Review requests** ([../reviews-reputation/review-request-system.md](../reviews-reputation/review-request-system.md)).

Google's RCS and WhatsApp follow different rules: [RCS and WhatsApp](rcs-and-whatsapp.md).

What SMS is **not** for: newsletters, general "we miss you" blasts to the whole list every week, long policy explanations, anything to people without marketing consent.

Consumer attitudes support this split: appointment and reservation reminders were the top reason people subscribe to business texts in SimpleTexting's survey of 1,000 US consumers (76%, [source](https://simpletexting.com/2025-texting-and-sms-marketing-statistics/)). EZ Texting's 2026 survey of 959 found 42% want them, behind discounts and order updates ([source](https://www.eztexting.com/report/2026-consumer-texting-behavior-report)). In both, too many texts was the main reason to opt out (53% and 40%). Both companies sell texting.

## The last-minute openings list

The highest-ROI SMS program for a capacity-bound shop.

**Setup**
- A separate opt-in: "Text OPENINGS to [number]" and a checkbox at intake ("Text me when a last-minute spot opens").
- Tag members with size class (small / medium / large / doodle-length), preferred groomer, and flexible days, so a 90-minute slot is not offered to a 3-hour dog.

**Operation**
1. Cancellation arrives.
2. Text the matching segment, not the whole list: dogs already on file with clear bite, health, age and vaccine answers. First to reply gets it, once you have asked "Any change in health, or any bite, since last time?"
3. Reply to the others within minutes: "That one's taken. You're still on the list for the next one."
4. If nobody replies in 30-45 minutes, widen the segment.

**Rules**
- Maximum one openings blast per person per day and about four per month.
- Full price. The value is the slot, not a discount. Offering discounts trains clients to wait for cancellations.
- Mobile groomers: segment by zone/route day so the slot fits the route.

Mechanics of waitlists are in [../booking-funnel/waitlist-and-gap-filling.md](../booking-funnel/waitlist-and-gap-filling.md).

## Frequency and timing

| Rule | Setting |
|---|---|
| Marketing texts per client | 2-4 per month maximum (unsourced estimate) |
| Send window | 10am-7pm recipient local time, Monday-Saturday, no legal holidays |
| Legal window | Federal rules restrict telemarketing to 8am-9pm local; some states are tighter, e.g., Texas 9am-9pm Mon-Sat and noon-9pm Sunday ([Kelley Drye](https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/texas-mini-tcpa-law-faqs-for-marketing-texts.md)). Pennsylvania is tightest: 9am-7pm, no Sundays or legal holidays, except for people who gave written consent or have done business with you in the past 12 months ([Pennsylvania Act 47](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&yr=2026&sessInd=0&act=47)). Check your state in [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md). |
| Opt-out | STOP to a marketing text ends all marketing texts **and** calls from you |
| Area codes | Use the client's service address, not just the area code, to infer time zone and state |

## Writing a text that works

- **Lead with the brand and the pet's name.** "Paws & Co: Bella is due..." An unidentified number reads as spam.
- **One ask, one link or one reply keyword.**
- **Short.** One SMS segment is 160 characters (70 if the message contains an emoji or other non-standard character, because the encoding changes; longer texts are billed in pieces of 153 or 67, [Twilio](https://www.twilio.com/docs/glossary/what-sms-character-limit)). Short texts also get more clicks in one vendor's data ([benchmarks.md](benchmarks.md)).
- **Use your own domain in links**, not a public shortener such as bit.ly; providers tell senders to avoid them ([carrier content rules](../../05-lead-conversion/general/calling-texting-compliance/ten-dlc-and-carrier-rules.md)).
- **Include "Reply STOP to opt out"** on every marketing text; many platforms append it automatically. It uses 22 characters with a leading space.
- **Sound like a person.** A text that could have been typed by the groomer outperforms a designed promotion (unsourced estimate).

Finished examples with counts: [copy-library.md](copy-library.md). More copy patterns: [../copywriting-persuasion/ad-and-sms-microcopy.md](../copywriting-persuasion/ad-and-sms-microcopy.md).

## SMS vs MMS

A photo of the freshly groomed dog is the best content a groomer has. MMS costs more: carrier surcharges alone run $0.007 to $0.010 per MMS versus $0.0035 to $0.0050 per SMS segment ([Bandwidth carrier fee table](https://www.bandwidth.com/support/en/articles/12823178)), and [SimpleTexting](https://simpletexting.com/pricing/) and [EZ Texting](https://www.eztexting.com/pricing) charge 3 credits per MMS. Use MMS for one-to-one "all done!" photos, which drive reviews and social shares, and plain SMS for blasts.

## What it costs

Three pricing models:

| Model | Example | Effective cost |
|---|---|---|
| Bundled in booking software | MoeGo includes 200 SMS on Basic ($49/mo, mobile pricing) and 900 on Growth ($99/mo per van); two-way texting and mass text included ([MoeGo pricing](https://www.moego.pet/pricing)) | Zero marginal until the allowance runs out |
| Credit plans | SimpleTexting $39/mo for 500 credits, extra 5.5¢; EZ Texting Launch $30/mo with fee for 500, extra 4¢ ([tools-and-vendors.md](tools-and-vendors.md)) | 4 to 8 cents per message |
| Usage-based API | Twilio $0.0083 per segment plus carrier fees of $0.0035 to $0.0050 ([Twilio](https://www.twilio.com/en-us/sms/pricing/us)) | 1.2 to 1.3 cents per segment, plus registration fees |

**Budget example (hypothetical):** 400 SMS-consented clients. Monthly volume: 600 reminders/confirmations, 270 rebook prompts, 200 openings texts, 400 for one campaign = about 1,470 segments. On a credit plan at about 6 cents that is about $90 a month. A salon paying 50% commission keeps about $34 of an $85 groom, so it takes three extra grooms a month to cover it; a solo owner needs two.

Because a 900-SMS allowance can be consumed by reminders alone, check the overage price in your booking software before adding campaigns.

## Two-way is the point

A marketing text that cannot be replied to wastes the channel's main advantage.

- Use a number that receives replies and, ideally, voice calls (text-enable the shop landline or use the booking software's number).
- Route replies to a shared inbox; target a reply within 15 minutes during open hours (unsourced estimate).
- Save 6-8 quick replies (hours, price ranges, "send me a photo of the coat", booking link). Each one that answers an inquiry says "If your pet is hurt or unwell, please call your vet now."
- After hours: one auto-reply stating when a person will respond, plus "If your pet is hurt or unwell, call a vet now" and the booking link.

## Compliance in one checklist

Written marketing consent on file; number registered ([deliverability-and-10dlc.md](deliverability-and-10dlc.md)); brand named in the message; STOP honored immediately; send window respected; no purchased numbers; consent record retained. Detail: [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md). Not legal advice.

## How a groomer makes money with this

- Launch the openings list this month. Two refilled slots a week at $85 is $8,500 a year at the till. About half are regulars coming early, so the net gain is nearer $4,250 of revenue, or $1,700 after groomer pay ([working](revenue-impact.md)).
- Move rebook prompts to SMS with "Any change in health, or any bite, since last time?" and a booking link, for clients with written marketing consent; email everyone else.
- Cut any weekly whole-list blast. Replace with segment sends tied to real calendar gaps.
- Cap marketing texts at four per client per month and review opt-outs after every send; an opt-out permanently removes that client from your best channel.
