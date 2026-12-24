---
title: Lead Pipeline for Inquiries
domain: marketing
type: marketing-automation-crm
angle: lead-pipeline
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./automation-map.md, ./integrations-and-zapier.md, ./scripts-and-templates.md, ./metrics.md, ../booking-funnel/missed-calls-and-speed-to-lead.md, ../booking-funnel/funnel-map-and-leak-audit.md, ../booking-funnel/waitlist-and-gap-filling.md, ../sales-phone-scripts/inbound-call-framework.md, ../sales-phone-scripts/price-shopper-handling.md, ../sales-phone-scripts/text-and-dm-sales.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/pipeline-stages.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/minimum-viable-tracker.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Lead Pipeline for Inquiries

A lead is anyone who asked about grooming and has not booked: the caller who wanted a price for a Goldendoodle, the Instagram DM, the web form, the person who started online booking and quit. Booking software records appointments, so these people exist nowhere unless you write them down. The pipeline is the list, the stages and the rules that make sure each one gets an answer and two follow-ups.

Scope: this file covers the **record-keeping and workflow**. What to say is in [../sales-phone-scripts/](../sales-phone-scripts/inbound-call-framework.md); response-time evidence and the text-back are in [../booking-funnel/missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md). A deeper eight-stage version with lost-reason and fit codes lives in [../../05-lead-conversion/general/lead-tracking-crm-pipeline/pipeline-stages.md](../../05-lead-conversion/general/lead-tracking-crm-pipeline/pipeline-stages.md); the version here is the minimum a small shop will actually keep up.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Why bother

- The inquiry has already been paid for, in ad spend, SEO effort or a client's referral.
- Missed and unreturned contacts are common: 47% of 38.9 million small-business calls in one phone vendor's data were not answered live ([Quo, 2026](https://www.quo.com/blog/business-call-answer-rate/)).
- Without a list you cannot compute the one number that tells you whether to buy more leads or fix the handling: inquiry-to-booked rate.

## Five stages, two exits

| Stage | Definition | Enter when | Standard |
|---|---|---|---|
| **1. New** | Inquiry received, no human or automatic reply yet | Call, text, form, DM, abandon | Auto-reply in about a minute; human reply within 5 minutes in hours, by 9 am next day after hours |
| **2. Contacted** | You replied; waiting on them or on details (photo, breed, size) | First reply sent | Ask what you need to quote, plus bites, health, age and vaccines (a worrying answer goes to a named person, no opening), and "OK if I check back by text this week?" Log the answer |
| **3. Quoted** | They have a price or range and at least one specific opening | Quote given | Follow-up at +4 hours and day 2 ([cadence](../booking-funnel/missed-calls-and-speed-to-lead.md)) |
| **4. Booked** | Appointment is on the calendar | Booking created | Lead becomes a client record; intake flow starts |
| **5. Showed** | First visit completed | Checkout | Record `acquisition_source`; second-visit flow starts |
| **Exit: Nurture** | No decision after day 2, or wanted a date you did not have; **marketing consent on file** | Day 3 | One check-in at about 3 weeks, one at the next seasonal moment, then close. No consent: close now |
| **Exit: Lost / Not a fit** | Said no, went elsewhere, outside service area, service you do not offer | Any time | Record the reason |

**Lost reasons (pick list):** price · no availability soon enough · no reply after 3 touches · outside area / zone · service not offered (cats, giant breeds, de-matting policy) · behaviour or vaccine requirement · chose competitor · duplicate / spam.

**Rules**

1. Every lead is in exactly one stage and has a `next_action_date`. A lead with no next action is closed. **A hurt or unwell pet is not a lead.** Tell the owner to go to a vet now. No quote, no opening, no follow-up. The auto-reply should say so too.
2. Three touches maximum in the active phase (first reply, +4 h, day 2). Then nurture or lost. **No yes to a follow-up, no second or third touch.** Pennsylvania requires that yes for a new inquiry; asking everywhere is simpler. Send follow-ups 10am-7pm in their time zone, Monday to Saturday, never on a legal holiday. A direct answer to someone who just wrote or called can go at any hour.
   - Stop at once if they book, say no, or ask you to stop in any words. If they tell you the pet has died, close the lead, say you are sorry, and send nothing else.
3. "No availability" is not lost; it is the waitlist. Move it to [../booking-funnel/waitlist-and-gap-filling.md](../booking-funnel/waitlist-and-gap-filling.md) and keep the lead open.
4. The person who took the inquiry owns it until it is booked or closed.
5. Marketing consent is separate. Replying to someone's question is not permission to add them to the promotional list; see [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md) (US; not legal advice).

## Where to keep it

| Option | Good for | Cost | Notes |
|---|---|---|---|
| Paper log by the phone | Solo, under ~10 inquiries a week | $0 | Copy to a sheet weekly or it never gets counted |
| Shared Google Sheet | Most shops | $0 | Columns below; fed automatically by [integrations recipe 1](./integrations-and-zapier.md) |
| Booking software's lead feature | Shops already on a tier that has it | Tier price | MoeGo's pricing page lists "leads and abandon tracking" on Growth ([MoeGo](https://www.moego.pet/pricing)); ask any vendor whether a contact can exist without a booking |
| Free tier of a general CRM | Higher volume, several people answering | $0 to start | HubSpot's free tools allow 1,000 contacts and 2 users ([HubSpot](https://www.hubspot.com/pricing/crm)); board view of stages |
| All-in-one inbox + pipeline | Multi-channel, paid ads, a front desk | $100s/mo | See [../../04-ai/ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md](../../04-ai/ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md) |

## Tracker columns

`Date/time in` · `Name` · `Mobile` · `Channel in` (call / text / form / DM / walk-in / booking abandon) · `Source` (same pick list as the client record) · `Dog` (breed, size, last groom) · `Wants` (service, timing) · `Quote` · `Stage` · `Next action date` · `Follow-up OK? (yes/no, date)` · `Owner` · `Touches (0-3)` · `Outcome date` · `Lost reason` · `First visit $`.

Ten of these can be filled in thirty seconds while on the call. A ready-to-paste header row is in [scripts-and-templates.md](./scripts-and-templates.md).

## The daily and weekly routine

- **Twice daily (opening, mid-afternoon), 5 minutes:** sort by `Next action date`; do every row dated today or earlier.
- **Friday, 10 minutes:** count the week's leads, booked, lost by reason. Move stale rows to nurture or lost.
- **Monthly:** compute the pipeline metrics in [metrics.md](./metrics.md) by source.

## Reading the pipeline

| Pattern | Likely cause | Fix |
|---|---|---|
| Many stuck in New | Nobody answers during grooming | Text-back and a set call-back window ([missed calls](../booking-funnel/missed-calls-and-speed-to-lead.md)) |
| Contacted → Quoted is slow | Waiting for photos or details | Ask for breed, weight and a photo in the first reply |
| Quoted → Booked is low, lost reason = price | Quote arrives without value or an opening | [price-shopper-handling](../sales-phone-scripts/price-shopper-handling.md) |
| Lost reason = no availability | Demand exceeds capacity | Waitlist; then consider a price increase ([price-increase-playbook](../offers-pricing-psychology/price-increase-playbook.md)) |
| Booked → Showed is low | New-client no-shows | Deposit or card on file for first visits ([deposits](../booking-funnel/deposits-and-card-on-file.md)) |
| One source books far below the others | Low-intent channel | Reallocate budget ([cac-and-payback](../customer-lifetime-value-unit-economics/cac-and-payback.md)) |

## Worked example (hypothetical)

A two-groomer salon logs 52 inquiries in a month: 30 calls, 12 texts/DMs, 10 forms. Before tracking, the owner believed "almost everyone books." The sheet shows 52 → 44 contacted (8 never got a reply) → 36 quoted → 23 booked → 20 showed. Inquiry-to-booked is 44%.

Changes: text-back on missed calls, and the +4 hour and day-2 follow-ups. Next month, with 50 inquiries: 49 contacted → 41 quoted → 29 booked → 26 showed (58% booked). Six more first visits. On the [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md) those six bring 6 x $365.50 = $2,193 over their first 12 months, first visit included. A commission salon keeps about 6 x $146 = **$876** of it. This is an unusually good month, and it needs open slots. The text-back share of the gain belongs to the [booking-funnel model](../booking-funnel/revenue-impact.md); a cautious yearly figure for follow-up alone is in [revenue-impact.md](./revenue-impact.md).

## How a groomer makes money with this

- Start the tracker today, on paper if necessary. Within two weeks you will know your true inquiry-to-booked rate; most owners overestimate it.
- Do the two follow-ups with everyone who said yes to them. They take under a minute each and cost nothing.
- Record the lost reason. Ten "no availability" entries in a month is a pricing signal; ten "price" entries on the same breed is a quoting-script problem.
- Tag the source on every lead and carry it onto the client record, so ad and SEO spend can be judged by kept first visits rather than clicks.
- Treat a full book as a reason to keep the pipeline, not drop it: the waitlist is what lets you raise prices without fear.
