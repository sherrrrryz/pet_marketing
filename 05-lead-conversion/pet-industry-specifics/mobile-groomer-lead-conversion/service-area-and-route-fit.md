---
title: Service area and route fit — zones, zone days and the accept/decline rule
domain: lead-conversion
layer: pet-industry-specifics
type: mobile-groomer-lead-conversion
angle: service-area-and-route-fit
applies_to: [mobile]
revenue_lever: capacity
related: [benchmarks-and-math.md, waitlist-by-zone.md, scripts-and-templates.md, mistakes.md, ../../../04-ai/ai-x-pet-grooming/ai-booking-and-scheduling/fundamentals.md, ../../../02-pet-grooming/_taxonomy.md]
builds_on: [../../general/lead-qualification-and-bad-fit/qualification-criteria.md, ../../general/lead-qualification-and-bad-fit/screening-questions.md, ../../general/lead-qualification-and-bad-fit/declining-scripts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Service area and route fit

Layer 1 says to write qualification criteria down so the decision is not made fresh, and emotionally, on every call ([qualification-criteria](../../general/lead-qualification-and-bad-fit/qualification-criteria.md)). For a mobile groomer the most important written criterion is geographic. This file gives a zone-day table to copy and a decision rule that turns any address into accept, accept with a fee, waitlist or refer. The arithmetic behind the thresholds is in [benchmarks-and-math](benchmarks-and-math.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Why a radius is the wrong tool

"We serve a 20-mile radius" describes where you are willing to drive. It says nothing about whether a lead fits *a day*. Two clients 15 miles from your base in opposite directions are 30 miles apart. What keeps a van profitable is the distance between consecutive stops, and that is controlled by zones and days, not by a circle.

Franchise sites show the pattern: Woofie's Rochester Hills lists five named towns as its service area rather than a mileage figure ([Woofie's](https://www.woofies.com/rochester-hills/services/mobile-pet-grooming/)). Route-software vendors give the same advice — MoeGo claims clustering appointments geographically raises revenue per van by 15–20% ([MoeGo](https://www.moego.pet/blog/mobile-pet-grooming-growth); a vendor claim with no independent source), and its waitlist tool ranks mobile requests by driving distance and time ([MoeGo help](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist)).

## Step 1: draw zones

1. Plot every current client on a map (Google My Maps or your grooming software). Keep the map private.
2. Draw three to five zones around the clusters you already have. Use boundaries a client would recognize: zip codes, towns, a highway, a river.
3. Size each zone so that any two addresses inside it are no more than about 10–12 minutes apart at the time of day you work. In suburbs that is roughly a 3–5 mile span; in dense cities less; in rural areas you may need a town per day.
4. Mark a **fringe** band just outside each zone (another 10 minutes or so), and everything beyond as **out of area**.
5. Write the zip codes for each zone on one page.

## Step 2: assign each zone a weekday

Zone = weekday is the rule that makes everything else simple. Because grooming cycles are whole weeks (4, 5, 6, 8), a client booked on the zone's weekday stays on it forever.

### Zone-day table (template)

| Day | Zone | Zip codes / towns | Slots | Notes |
|---|---|---|---|---|
| Monday | A — North | 78613, 78641 (Cedar Park, Leander) | 6 | Full — waitlist |
| Tuesday | B — Northwest | 78726, 78750 | 6 | 1 open slot, weeks 2 and 4 |
| Wednesday | C — Central | 78731, 78757, 78756 | 6 | Cat morning: first two slots |
| Thursday | D — South | 78745, 78748, 78749 | 5 | Long drive from base; 5 slots only |
| Friday (wk 1, 3) | E — East (new) | 78660, 78664 | 5 | Opened from waitlist; needs 4 booked to run |
| Friday (wk 2, 4) | Flex | Any zone | 4–5 | New-client firsts, reschedules, large or multi-pet jobs |

Features worth copying:

- **A flex day or half-day.** Without one, every reschedule and every new client breaks a route. New clients take longer on the first visit; put them where an overrun does not push four other stops.
- **A new zone on alternating weeks.** A zone that cannot yet fill a weekly day gets every other week until the waitlist fills it ([waitlist-by-zone](waitlist-by-zone.md)).
- **Slot counts that admit the commute.** A zone 40 minutes from base holds five slots, not six.

### How many clients a zone-day holds

Clients per weekly zone-day = slots per day × average cycle in weeks. Six slots on a 6-week average cycle = 36 single-pet households. A five-day van at that density is about 180 households. When a zone-day reaches about 90% of that number it is full, and new leads there go to the waitlist or a second day.

## Step 3: the decision rule

Ask the zip code first ([screening-questions](../../general/lead-qualification-and-bad-fit/screening-questions.md)), then apply this in order. In every row, ask about bites, health, age and vaccines before you offer a slot.

| # | Test | Result |
|---|---|---|
| 1 | Address is inside a zone, lead accepts the zone day, and the zone day has a slot within your normal lead time | Ask about bites, health, age and vaccines. If the answers are fine, **book** on the zone day |
| 2 | Inside a zone, accepts the zone day, but no slot | **Zone waitlist** with date estimate; offer flex day if one is open |
| 3 | Inside a zone but "can only do Saturdays" (not the zone day) | Offer the zone day twice, plainly. If still no: flex day only if open; otherwise **waitlist or refer**. Do not break the zone |
| 4 | Fringe: adds 10–25 extra drive minutes round trip to the nearest zone day | **Accept with conditions** — any one of: (a) travel fee = extra minutes × your per-minute van value, rounded to $5; (b) two or more pets at the address; (c) first or last stop of the day, on your way from or to base |
| 5 | Fringe, adds more than 25 minutes, or out of area but in a direction you plan to expand | **Expansion waitlist** tagged with the zip; tell them the trigger ("when I have four households out your way") |
| 6 | Out of area with no expansion plan, or cannot host the van | **Refer** to a named groomer ([declining-scripts](../../general/lead-qualification-and-bad-fit/declining-scripts.md)) |

**The per-minute van value** is your daily revenue target divided by your usable route minutes. In the model in [benchmarks-and-math](benchmarks-and-math.md): $750 ÷ 510 minutes ≈ $1.50 a minute. So a fringe address that adds 20 minutes costs about $30; a fair travel fee is $30. If the lead has two dogs at $125 each, the second dog more than covers it and the fee can be waived.

**Exceptions** should be rare and written down: a high-value household (three large dogs every four weeks), a referral from your best client, a vet's request. Even then, place them at the start or end of the day.

## Step 4: say it as a service, not a restriction

"We're in your neighborhood on Tuesdays" sounds like a route — organized, local, reliable. "I can only do Tuesdays" sounds like a limitation. Same fact. Wording is in [scripts-and-templates](scripts-and-templates.md).

Publish the zones: a simple map or list of towns with their days on your website and Google Business Profile lets leads qualify themselves and cuts calls from people 40 miles away.

## Step 5: maintain the map

- **Monthly:** check average minutes between stops per day (your routing app or phone timeline will show it). Target 10–12 or less.
- **Quarterly:** list the five clients who add the most drive time. For each: move to the right zone day, add a travel fee (30 to 60 days' notice and their written OK), or replace from the waitlist and refer them on with notice.
- **When a zone-day waitlist passes about six households:** split the zone or add an alternating-week day.
- **When you raise prices:** start with fringe clients and the fullest zone.

## Worked example

A lead in zip 78634 — 14 minutes beyond Zone E's edge, so 28 extra minutes round trip — with one 40 lb doodle at $135.

- Rule 5 applies (more than 25 minutes). Cost of the detour: 28 × $1.50 = $42 a visit, about 31% of the ticket.
- Options offered: (a) join the expansion waitlist for 78634; or (b) book on Zone E's alternating Friday as the last stop with a $40 travel fee, total $175.
- If three more 78634 households join within two months, 78634 becomes part of Zone E, the fee is dropped, and four stops there are a tight cluster instead of four detours.

## How a groomer makes money with this

1. Draw zones and write the zone-day table this weekend. It takes about two hours with a client export and a map.
2. Calculate your per-minute van value and set a fringe travel fee from it for new clients. Existing clients need 30 to 60 days' notice and must agree in writing.
3. Print the six-row decision rule and keep it in the van and by the phone. Put the "Safety first" rule from the top of this page at the top of the sheet.
4. Publish towns and days on your website and voicemail.
5. Review drive minutes monthly; one fewer long leg a day is worth roughly one more groom a week.
