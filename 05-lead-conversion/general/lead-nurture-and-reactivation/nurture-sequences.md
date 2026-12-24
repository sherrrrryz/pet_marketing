---
title: Nurture sequences — the 12-month schedule for un-booked leads
domain: lead-conversion
layer: general
type: lead-nurture-and-reactivation
angle: nurture-sequences
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [templates.md, segmentation.md, fundamentals.md, ../follow-up-cadences/cadence-playbook.md, ../follow-up-cadences/stopping-rules.md, ../waitlists-and-full-book/cancellation-backfill.md, ../conversion-automation-and-ai/automation-map.md, ../../../01-marketing/email-sms-marketing/_overview.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Nurture sequences

What to send a lead after the [follow-up cadence](../follow-up-cadences/cadence-playbook.md) ends without a booking. **N1 is the last step of the grooming track** (its day 35–45 message), so an unbooked salon lead can get it once: by email, or by text only if they agreed. In Pennsylvania and Canada, only with a logged consent. N2 to N8 go only to leads who said yes to hearing about openings or offers. Everyone else is left alone. Message IDs (N1 to N8, T1 to T6) refer to the wording in [templates](templates.md). No published study tests nurture timing for local appointment businesses; the schedule below is my recommendation and the reasoning is stated so you can adjust it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Design reasoning

| Choice | Why |
|---|---|
| First touch at day 35–45, not sooner | The coat is due again, and a gap after the first week's nudges signals the pressure is off |
| About 8 scheduled touches in 12 months | Roughly one every 6 weeks, close to a typical grooming cycle of 4–8 weeks, so one message lands near each time the need returns (unsourced reasoning) |
| Email as the default channel | Lowest consent risk and near-zero cost; average marketing email is opened by about a third of recipients and clicked by 2.6% ([Mailchimp benchmarks](https://mailchimp.com/resources/email-marketing-benchmarks/), all industries, December 2023), so it works as a reminder that you exist more than as a booking tool |
| Text only for leads with recorded marketing consent, and only for time-sensitive messages | Texts are seen within minutes by most people ([EZ Texting 2026 survey](https://www.eztexting.com/report/2026-consumer-texting-behavior-report): 87% say they check a text within 15 minutes; vendor survey), which suits "a spot just opened"; frequency is the top opt-out reason in the same survey |
| Every message can be answered with one word | Replies, not clicks, are what book appointments |
| Ends at 12 months | Leads that old with zero engagement rarely convert and drag down deliverability (unsourced estimate) |

## The scheduled sequence

Day counts are from the original inquiry.

| # | Day | Channel | ID | Content | Ask |
|---|---|---|---|---|---|
| 1 | 35–45 | Email (text if consented) | N1 | "[Pet] is probably due", the safety questions, then two or three openings once the answers are clear. Send this or G1 from the [follow-up templates](../follow-up-cadences/templates.md), not both | Reply with a time |
| 2 | 60 | Email | N2 | One useful tip tied to the season or the service they asked about, plus one line on openings | Reply or book link |
| 3 | 90 | Email (text if consented) | N3 | Proof: one before-and-after or a short client story | "Want [pet] to be next?" |
| 4 | 135 | Email | N4 | News: new hours, a new team member, a new service, or a look inside the shop | Book link |
| 5 | 180 | Email (text if consented) | N5 | Six-month check-in: "Still looking for a groomer?" with a yes/no reply | One-word reply |
| 6 | 240 | Email | N6 | Seasonal booking reminder ahead of your busiest period | Book before the rush |
| 7 | 300 | Email | N7 | Proof or tip, different from N2 and N3 | Book link |
| 8 | 365 | Email (text if consented) | N8 | Sunset: "Should I keep you on my list?" | Reply KEEP or do nothing |

After N8 with no engagement in 12 months, archive the lead: no more scheduled messages. Keep the record (and any opt-out) so they are not treated as new if they inquire again.

A simpler version for a solo operator: send only N3, N5 and N8 (days 90, 180, 365), to leads who agreed. A solo's follow-up already ended at three attempts. 

## Triggered messages

Triggered messages go out when something happens, not on a date. I expect them to do better than scheduled ones because they carry real news (unsourced estimate). Each lead should get at most one triggered message in any 14-day period, and a triggered message replaces the next scheduled one if they fall within two weeks of each other.

| Trigger | Who gets it | ID | Channel |
|---|---|---|---|
| A cancellation opens a slot in the next 72 hours | Leads tagged `timing` or `no-response` from the last 90 days, a few at a time | T1 | Text (consented) |
| You add hours or days (Saturdays, evenings) | Leads tagged `timing` whose stated availability matches | T2 | Text (consented) or email |
| You launch a smaller or lower-priced service | Leads tagged `price` | T3 | Email |
| The date a lead named arrives ("maybe in spring") | That lead | T4 | Their preferred channel |
| A price increase is scheduled | All nurture leads, 3–4 weeks before | T5 | Email |
| You expand your service area (mobile) or open a location | Leads previously outside it | T6 | Email, or text (consented) |

T1 overlaps with the cancellation list for existing clients. Offer the slot to clients and waitlisted leads first, then to nurture leads; the order and timing are in [cancellation-backfill](../waitlists-and-full-book/cancellation-backfill.md).

## Variation by reason code

The schedule is the same for everyone; the content shifts. Full segment rules are in [segmentation](segmentation.md).

| Reason code | Emphasize | Avoid |
|---|---|---|
| `timing` | Openings, new hours, cancellation alerts | Generic newsletters |
| `price` | Smaller service, what is included, value over time | Repeated discounts |
| `trust` | Reviews, photos, the fix-it guarantee, an invitation to visit | Urgency |
| `not-now` | The dated check-in (T4), then the standard schedule | Anything before their date |
| `no-response` | Short, direct questions (N5 style) | Long emails |
| `elsewhere` | Two touches a year only (N5 and N8) with a friendly "if it's not working out" line | Criticizing the other provider |

## Rules for running it

1. **One sender, one voice.** Messages come from a named person, written the way you talk.
2. **Short.** Emails of three to six lines; texts under 300 characters.
3. **One link at most**, and always the option to just reply.
4. **Unsubscribe in every email; opt-out honored on every channel.** See [stopping-rules](../follow-up-cadences/stopping-rules.md).
5. **Daytime sends.** 10 a.m. to 7 p.m. in the lead's time zone, Monday to Saturday, never on a legal holiday ([state laws](../calling-texting-compliance/state-laws.md)). Tuesday to Thursday late morning is a reasonable starting point (unsourced estimate); test your own.
6. **Reply fast.** On send days, have someone who is not grooming answer within 15 minutes, or send just before a free hour; a nurture reply is a hot lead. On other days check it at open, midday and close.
7. **Stop on booking.** The moment a lead books, remove them from nurture and start the confirmation sequence in [booked-to-show-conversion](../booked-to-show-conversion/_overview.md).
8. **Do not stack.** A lead in nurture who inquires again restarts the follow-up cadence and pauses nurture.

## Setting it up

- **With software.** Most booking systems, email tools and texting tools can run a date-based sequence from a tag. Create a tag "nurture" with the inquiry date, and add it only to leads who agreed; the sequence does the rest. See [automation-map](../conversion-automation-and-ai/automation-map.md) and, for grooming software, the Layer 2 file [grooming-software-lead-capture](../../pet-industry-specifics/grooming-software-lead-capture/_overview.md).
- **Without software.** Batch by month. On the first Tuesday of each month, send that month's message to the leads in the right window (N2 onward only to those who agreed): N1 to last month's leads, N2 to leads from two months ago, and so on. Use BCC or a free email tool with an unsubscribe link. One 30-minute session a month.

General email and SMS programme design (list hygiene, deliverability, tool choice) is in [email and SMS marketing](../../../01-marketing/email-sms-marketing/_overview.md).

## What to expect

There is no sourced benchmark for nurture of never-booked leads. A planning range, to be replaced by your own count: 3–8% of nurtured leads book within 12 months (unsourced estimate), most of them from N1, N5 and triggered messages. Evidence from neighboring situations is collected in [benchmarks](benchmarks.md).

Worked example: 28 leads enter nurture each month, 336 a year. At 5%, that is 17 bookings; at $322 of first-year revenue each, **$5,474**. Cost: an email tool at $0–$30 a month and about 30 minutes a month of batching and replying (unsourced estimates).

## Measuring

| Metric | Formula | Use |
|---|---|---|
| Nurture booking rate | Bookings attributed to nurture ÷ leads that entered nurture | The payoff |
| Reply rate per message | Replies ÷ delivered | Rewrite the bottom two messages each half-year |
| Unsubscribe / opt-out rate per message | Opt-outs ÷ delivered | A spike on one message means it is too frequent or off-target |
| Time to reply | Minutes from lead's reply to your response | Should be under 15 during business hours |

Attribute a booking to nurture when the lead books within 14 days of a nurture message or replies directly to one.

## How a groomer makes money with this

- Start with the short version this month (day 35–45 once, by text only with consent; days 90, 180 and 365 only for those who agreed); add the rest when it runs without effort.
- Set up T1 first among the triggers: a text to a few `timing` leads who agreed to texts whenever a slot opens fills empty hours with new clients.
- Before each price increase, send T5; it gives fence-sitters an honest deadline.
- Review once a quarter: which message got replies, which got unsubscribes, how many bookings.
- Seventeen bookings a year from leads you had already stopped chasing is about $5,500 of first-year revenue for half an hour a month.
