---
title: Playbook — a 30-day rollout for smarter booking and a fuller calendar
domain: ai
type: ai-booking-and-scheduling
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, appointment-duration-estimation.md, smart-online-booking.md, waitlist-and-gap-filling.md, groomer-dog-matching.md, overbooking-and-buffers.md, capacity-math.md, booking-from-google-and-ai-assistants.md, metrics.md, by-business-type.md, ../../adoption-roadmap/first-week-quick-wins.md, ../../data-and-integrations/export-and-cleanup.md, ../../../02-pet-grooming/capacity-scheduling/scheduling-models.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook: 30 days to a calendar that books itself correctly

This sequence assumes you already use some booking software and have a $20/month AI assistant. It needs about 6-8 owner hours in total, spread over a month, plus the team logging times. Each step links to the file with the detail. The order matters: measure, then fix durations, then rules, then refill, then distribution.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: baseline (60 minutes, day 1)

Write these down for the last four full weeks. You will compare against them on day 30. Definitions are in [metrics.md](metrics.md).

| Metric | Your number |
|---|---|
| Dogs per groomer per day | |
| Utilization (booked minutes / bookable minutes) | |
| Revenue per groomer paid hour | |
| Days ending more than 20 minutes late (share) | |
| Cancellation gaps and share refilled | |
| Share of bookings made online; share outside opening hours | |
| New-client bookings re-sized or re-quoted at drop-off | |

If you cannot get a number, write "unknown" — that is a finding.

## Week 1 — Measure real time

1. **Start the time log** (day 1). One sheet per station or a shared spreadsheet on a tablet: pet, groomer, bath start/end, groom start/end, notes. Explain to the team that it is for booking accuracy, not speed ranking. ([appointment-duration-estimation.md](appointment-duration-estimation.md), step 1)
2. **Export 6-12 months of appointments** as CSV: date, pet ID, breed, weight, service, staff, start, booked duration, price, status. Remove names, phones, emails and addresses before any upload. ([export and cleanup](../../data-and-integrations/export-and-cleanup.md))
3. **Write the skills matrix** with your lead groomer. ([groomer-dog-matching.md](groomer-dog-matching.md))
4. **Start the standby list**: add the tag, add the checkout question, and record a written yes to marketing texts. An offer of an open slot is marketing: text it only to clients who said yes and have not opted out, 10 am to 7 pm Monday to Saturday, never on a legal holiday, with your business name and "Reply STOP to opt out". Ask for any change in health, or any bite, since last time, and confirm only after a person reads the answer. ([waitlist-and-gap-filling.md](waitlist-and-gap-filling.md))

## Week 2 — First fixes that need no data

5. **Google.** Enable the Book button through your software or add your booking link to your Business Profile; review the automated-calls setting; post the phone script. ([booking-from-google-and-ai-assistants.md](booking-from-google-and-ai-assistants.md)) Do this only once the booking form asks about bites, health, age and vaccines (regulars: any change in health, or any bite, since last time) and a person confirms worrying answers.
6. **Hard limits.** Set the online weight cap, restrict XL and specialty services to qualified staff, require vaccine expiry and upload, add the eight intake questions. ([smart-online-booking.md](smart-online-booking.md))
7. **New clients to request mode** (or a longer "new client" service) so unknown dogs stop auto-confirming into short slots.
8. **Turn on the waitlist** in your software for opted-in clients only. Test it before any client is on the list: add yourself, then cancel a dummy appointment. Note whether staff or clients get notified, and whether it can text outside your allowed hours. If it can, set it to alert staff only.
9. **Switch pickup promises to windows** with a "ready" text.

## Week 3 — Build and load the duration table

10. **Run the duration prompt** on two to three weeks of time-log data plus the export. Spot-check three cells by hand. ([appointment-duration-estimation.md](appointment-duration-estimation.md), steps 3-4)
11. **Rebuild the service menu**: 6-12 variants by size and coat with real minutes, add-ons that carry minutes (dematting per 15 min, first-visit consult), per-staff durations where speed differs by more than 15%.
12. **Restrict each variant** to its breeds and weight range so the booking page shows only the right one.
13. **Replace per-appointment padding with two shared Flex blocks** and seat risky dogs beside them. ([overbooking-and-buffers.md](overbooking-and-buffers.md))
14. **Run the capacity prompt** and produce the revenue-per-minute table. Note the three weakest services for a pricing review. ([capacity-math.md](capacity-math.md))

## Week 4 — Refill, match and lock in habits

15. **Adopt the 15-minute fill routine** for every cancellation, offers in waves of three. ([waitlist-and-gap-filling.md](waitlist-and-gap-filling.md))
16. **Daily assignment check** with the matching prompt for two weeks; keep the swaps that worked as standing rules. ([groomer-dog-matching.md](groomer-dog-matching.md))
17. **Thursday soft-day review** for the following week; pull overdue regulars forward (text opted-in clients, phone the rest).
18. **Set display rules** that prevent holes: next-available display or wider slot interval; long dogs only at anchor times.
19. **Re-measure** the baseline table on day 30.

## What "done" looks like

- Every service on the booking page has a duration that came from your own log.
- No dog over your weight or skill limits can book online.
- New clients cannot auto-confirm without breed, weight, last-groom date, coat state, behavior answer and vaccine record.
- A cancellation triggers a defined routine, and you know your fill rate.
- You can state utilization and revenue per groomer hour for last week.
- Google shows a working booking path.

## Standing rhythm after day 30

| When | Task | Time |
|---|---|---|
| Daily, mid-afternoon | Check tomorrow's assignments and risky-dog placement | 5 min |
| Each cancellation | Fill routine | 10 min |
| Thursday | Soft-day review for next week | 15 min |
| Monthly | Metrics review; revenue per minute by groomer | 30 min |
| Every 6 months, and after each hire | Re-run duration and capacity analysis; re-check vendor features and prices | 2 hours |

## If you have less time

Do only these three, in this order: (1) split the service menu by size and coat using your best guess of minutes and correct it as you go; (2) start the standby list; (3) enable the Google booking link. They cover most of the gain. Do the third only once the booking form asks about bites, health, age and vaccines (regulars: any change in health, or any bite, since last time) and a person confirms worrying answers.

## Common blockers

- **"My software cannot do durations by breed."** Create separate services per bucket and write the breeds into the description; restrict by staff. If it cannot hold more than one duration per service at all, that is a reason to switch ([tools-and-vendors.md](tools-and-vendors.md)).
- **"The team will not log times."** Shorten it: log only groom start and end for two weeks, and only for full grooms.
- **"The export is a mess."** Delete names, phones, emails and addresses, then give the file to the assistant and ask it to describe the columns and problems first; cleaning messy breed text is what it is best at.
- **"We are not full, so why bother?"** Then scheduling is not your constraint; durations still stop lateness, but your money is in rebooking and marketing first ([ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md)).

## How a groomer makes money with this

- **Follow the order.** Durations before rules, rules before refill, refill before new channels. Shops that start with a chatbot and skip the duration table automate their existing errors.
- **Protect the baseline numbers** so you can prove the change: half a dog more per groomer per day and a 50%+ gap-fill rate are reasonable first-quarter targets (unsourced estimate). In the three-groomer model, durations and gap filling together bring about $13,500 a year in revenue per groomer at an $80 ticket, of which the shop keeps about $5,800 ([revenue impact](revenue-impact.md)).
- **Hold the five-minute daily check and the Thursday review**; they are what keep the gain after the first month.
- **Use the day-30 revenue-per-minute table** to start your next project: pricing ([ai-dynamic-pricing-and-quoting](../ai-dynamic-pricing-and-quoting/_overview.md)).
