---
title: Marketing Automation and CRM — Examples and Case Material
domain: marketing
type: marketing-automation-crm
angle: examples
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./automation-map.md, ./data-hygiene-and-fields.md, ./lead-pipeline.md, ./booking-software-as-crm.md, ./revenue-impact.md, ./playbook.md, ../email-sms-marketing/examples.md, ../booking-funnel/examples.md, ../lapsed-customer-reactivation/examples.md, ../retention-loyalty-memberships/examples.md, ../../03-pet-marketing/rebooking-and-retention/, ../../04-ai/case-studies/]
sourcing: mixed
last_updated: 2026-12-24
---

# Examples and Case Material

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What published evidence exists

I found **no independent, named case study** of a grooming business quantifying results from CRM cleanup or automation setup. What exists:

- **Vendor customer stories** (for example Gingr's Soo Dog Gone Cute story, referenced in [../email-sms-marketing/tools-and-vendors.md](../email-sms-marketing/tools-and-vendors.md)) are marketing material, not audited results.
- **A vendor-sponsored survey**: 42% of small-business CRM users said it saves them 5-10 hours a week; 56% of small businesses surveyed used no CRM ([Bigin / SMB Group, 2023](https://www.bigin.com/lp/state-of-customer-operations-2023.html)).
- **Vendor plan structures** show what the industry treats as premium: MoeGo's pricing page puts rebook reminders, birthday reminders and the review booster in its Ultimate tier ([MoeGo](https://www.moego.pet/pricing)), which is itself evidence of where vendors believe the value sits.
- Published results for the *messages* these automations send (reminders, win-back, reviews) are collected in the sibling examples files listed above.

Everything below is a **hypothetical walk-through** built from the schema and map in this folder, with invented names and round numbers. They show the mechanics; they are not results anyone achieved.

## Example 1 (hypothetical): the audit that found the money already paid for

*Two-groomer salon, 520 active clients, $82 average ticket, on a mid-tier grooming platform at $149 a month.*

The owner prints the [automation map](./automation-map.md) and spends 45 minutes with the software open.

| Row | Finding |
|---|---|
| B1, B5 | On. Reminder template still lists the old Saturday hours |
| B6 | Off. Unconfirmed appointments are never chased |
| R1 | Not available on the current tier; available one tier up (+$90/mo) |
| P1 | Available on the higher tier; currently asking in person "when we remember" |
| L1 | Phone system has text-back; never switched on |
| H1 | STOP works for texts; email unsubscribes are not copied anywhere |

Data audit of the export: 11% of active clients have no mobile or a landline; 38% of pets have no interval; "source" has 27 distinct values.

Decision: at an $82 ticket on 50% commission she keeps about $32.58 a groom, so the higher tier needs $90 ÷ $32.58 = 2.8 extra grooms a month. She upgrades, backfills intervals for the top 150 pets in one evening, turns on L1 for free, and fixes the hours.

Sixty days later (hypothetical): due-not-booked list drops from 94 pets to 51; Google review count rises by 14; 9 missed-call text-backs turned into bookings. About 20 rebooks came in earlier than they would have, but most of those clients were coming anyway. She counts a quarter of them, 5, as extra. Fourteen extra visits x $32.58 is about **$456 kept, against $180 of extra software**. Her booking screen would have shown $2,380 of sales.

**Lesson:** the audit, not the software, found the gap. Three of the six fixes cost nothing.

## Example 2 (hypothetical): one household, one message

*The Okafor household has Biscuit (Goldendoodle, 6-week interval) and Pepper (Lab mix, 12-week bath).*

**Before:** interval stored as a note on the client ("6 wks"). The platform's flat reminder fires at 8 weeks after any visit. Result: Biscuit's prompt is two weeks late, Pepper's is four weeks early, and in March both fire two days apart while Biscuit already has a booking.

**After:** interval per pet, on software that allows it ([MoeGo documents one frequency per client](./booking-software-as-crm.md#stop-rules-what-the-help-pages-say)); R1 condition includes "no future appointment for *this pet*"; household throttle of one marketing message per day. In March the household receives one text: "Hi Ada, it's [Shop]. Pepper's due for her bath around the 18th. Biscuit's already in on the 20th at 9; want me to add Pepper to the same visit? Any change in health, or any bite, for either since last time? We'll confirm once you reply. Reply STOP to opt out."

**Lesson:** the two-record model and one suppression turn two wrong messages into one upsell (a second dog on the same visit).

## Example 3 (hypothetical): a mobile groomer's zone field

*One van, 210 clients, 6 dogs a day, service area about 25 minutes across.*

She adds `route_zone` (North / Central / South / East) to every client in two evenings using ZIP codes, and assigns zone days (North Mon/Thu, and so on). Rebook prompts now offer only zone days. When a Thursday North stop cancels, the gap-fill text goes to the 14 North clients flagged `flexible_short_notice`, not all 210.

Lead tracker addition: first question is ZIP. In two months she logs 11 "outside zone" leads, 7 of them in one suburb just east of her area. That is enough to trial a fortnightly East-plus day.

Hypothetical effect: average drive time between stops falls from 18 to 11 minutes; over 5 gaps a day that is about 35 minutes, or nearly 3 hours in a five-day week. At 1.5 hours a stop that is room for about two extra stops. At the standard $107 mobile ticket that is $214 a week in sales, about $182 before paying herself, if there are clients to fill them.

**Lesson:** one field changed the economics; the "lost: outside zone" reason became a market-expansion signal.

## Example 4 (hypothetical): the lead sheet that changed the ad budget

*Salon spending $600 a month on Google Ads and $300 on Meta lead forms.*

After six weeks of logging every inquiry with source and outcome:

| Source | Leads | Booked | Showed | Booked rate |
|---|---|---|---|---|
| Google Ads (calls + forms) | 38 | 21 | 19 | 55% |
| Meta lead form | 41 | 7 | 5 | 17% |
| Google Business Profile (organic) | 33 | 22 | 21 | 67% |
| Referral | 12 | 11 | 11 | 92% |

Meta leads had sat in Leads Center for a day or more before anyone saw them. She builds [integration recipe 2](./integrations-and-zapier.md) (instant alert + auto-reply). Booked rate on Meta leads rises to 29% the following six weeks: better, still the weakest. She moves $200 of the Meta budget to the referral reward, and starts asking every client for a review.

**Lesson:** without the pipeline, both channels "generated about 40 leads" and looked equal. Attribution method: [../marketing-analytics-attribution/call-and-booking-attribution.md](../marketing-analytics-attribution/call-and-booking-attribution.md).

## Example 5 (hypothetical): what a bad automation costs

*A salon turns on a birthday flow without a `pet_status` field.* In the first month, 31 birthday emails go out with a free nail-trim add-on; 6 clients redeem and 4 add a paid service. One email goes to a client whose dog died in the autumn. She replies, the owner apologizes by phone and sends a card; the client had been referring neighbors and stops.

The arithmetic: four add-on sales at $15 is $60 of sales, about $22 kept on commission. The lost referrer had sent two clients a year. At [$146 of first-year contribution each](../customer-lifetime-value-unit-economics/standard-assumptions.md), that is $292 a year, plus her own visits.

**Lesson:** suppressions are worth more than flows. Add the field and the [hard stop](./automation-map.md#hard-stop-when-a-pet-has-died), then the flow.

## Example 6 (hypothetical): a software switch that kept the list

*A three-location group moves platforms.* Before telling the old vendor, the operations lead exports clients, pets, appointment history and the opt-in list with dates; prints package balances; records which texting numbers are owned by whom. Mapping takes a day because all three locations used the same pick lists. After import she applies the opt-out suppression list, rebuilds the six core automations from the inventory page, and self-tests each.

Compare the common alternative: no inventory, three sets of free-text fields, consent unrecorded, so marketing texts must restart from zero opt-ins. Vendor-by-vendor export notes are in [../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md](../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md).

**Lesson:** the schema, the inventory and the monthly export are what make the business portable.

## How a groomer makes money with this

- Run Example 1 on your own shop this week: 45 minutes, a printed map, and the payback test.
- Check your own database for Example 2's problem (interval on the client, not the pet) and Example 5's (no deceased flag).
- If you are mobile, add the zone field before anything else.
- If you buy leads from more than one source, six weeks of the lead sheet will tell you where the next dollar should go.
- Keep your own before/after numbers. In a field with no independent case studies, your 60-day comparison is the best evidence you will get.
