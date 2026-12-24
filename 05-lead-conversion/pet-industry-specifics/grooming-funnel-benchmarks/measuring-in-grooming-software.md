---
title: Measuring the grooming funnel with grooming software, a phone log and a tally sheet
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-benchmarks
angle: measuring-in-grooming-software
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [scorecard.md, fundamentals.md, ../grooming-software-lead-capture/gaps-and-workarounds.md, ../grooming-software-lead-capture/lead-and-inquiry-handling.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/metric-definitions.md, ../../general/lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../../general/speed-to-lead/measuring-response-time.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Measuring your own grooming funnel

Because published grooming benchmarks are thin ([overview](_overview.md)), your own numbers matter more than usual. The general tracker is in Layer 1 [minimum viable tracker](../../general/lead-tracking-crm-pipeline/minimum-viable-tracker.md), definitions in [metric definitions](../../general/funnel-metrics-and-benchmarks/metric-definitions.md) and response time in [measuring response time](../../general/speed-to-lead/measuring-response-time.md). This file shows where each grooming number actually comes from. Report names differ by product and change; the method does not depend on them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Where each number lives

| Number | Best source | Fallback |
|---|---|---|
| Inbound calls, answered and missed | Phone carrier or business-phone app call log | Tally marks by the phone |
| Share of calls that are new-client inquiries | One-week tally: N (new), E (existing), O (other) | Match missed numbers against the client list |
| Text and DM leads | Software message inbox, Meta Business Suite | Tally |
| Online booking started and abandoned | Abandoned-booking list where it exists (MoeGo Growth and above keeps 30 days and exports to Excel, [help article](https://help.moego.pet/en/articles/13764433-online-booking-abandoned-booking)) | Analytics on the booking page: first-step views versus confirmation views |
| Booking requests received and approved | Online-booking request list | Count confirmation texts sent |
| Leads who inquired and did not book | Leads list (MoeGo, [overview](https://help.moego.pet/en/articles/12086650-leads-management-overview); Gingr lead forms) | `LEAD` tag or paper log from [gaps and workarounds](../grooming-software-lead-capture/gaps-and-workarounds.md) |
| New clients booked and kept | Client export with "date created" and "first appointment", or a new-clients report | Appointment export filtered to each client's first visit |
| No-shows, new versus existing | Appointment export with status | Calendar count |
| First-visit rebook and second visit | Appointment export, sorted by client | Manual check of each new client |
| Source | "How did you find us?" field | Ask on the phone, write on the log |

## The one export that answers most questions

Every grooming product can export appointments to a spreadsheet. Ask for these columns for the last six months: client ID, client created date, pet, appointment date, service, status (completed, cancelled, no-show), price, booked-by (online or staff) and referral source if present.

Then, in a spreadsheet:

1. **Find each client's first appointment.** Sort by client ID then date. Add a column `first_date` = the earliest appointment date for that client (`=MINIFS(date_col, id_col, this_id)`).
2. **Mark new clients for the period.** `is_new` = first_date falls in the month you are measuring and the client was created within 30 days before it.
3. **Kept first visits** = new clients whose first appointment has status completed.
4. **New-client no-show rate** = new clients whose first appointment is no-show or late-cancel ÷ new clients booked.
5. **First-visit rebook rate.** For each kept new client, was any later appointment *created* by 14 days after the first visit? If the export lacks a created date, use: does any later appointment exist at all as of today.
6. **Second-visit rate.** For new clients whose first visit was at least 12 weeks ago, did a second completed appointment happen within 84 days? `=COUNTIFS(id_col, this_id, status_col, "completed", date_col, ">"&first_date, date_col, "<="&first_date+84) > 0`.
7. **Visits per year for regulars.** For clients with 2+ visits and a first visit over a year ago, completed appointments in the last 365 days.

Measure second-visit rate on the cohort from three to six months ago, not on last month's new clients, who have not had time to return.

## The four-week lead tally

Software only sees people who book. To see the top of the funnel you need a log of everyone who asked. Four weeks is enough.

**Paper version, taped by the phone:**

| Date | Name / number | Channel (call, text, DM, web, walk-in) | Answered live? | Source | Dog | Outcome (booked / quoted / waitlist / declined / no reply) | Appt date |
|---|---|---|---|---|---|---|---|

Rules: one line per household; write the line even if the call was missed (take the number from the call log at close); fill in "kept?" at the end of the month from the calendar.

**From that sheet you get:**

- Leads = lines.
- Live answer rate = "yes" ÷ call lines.
- Reach rate = lines with any outcome other than "no reply" ÷ lines.
- Book rate = booked ÷ reached.
- Show rate = kept ÷ booked.
- Lead-to-kept = kept ÷ lines, by source and by channel.

## Missed calls: the ten-minute audit

1. Download last month's call log from your carrier or phone app.
2. Filter to inbound calls in opening hours that were not answered or lasted under 10 seconds.
3. Look each number up in your client list. Numbers not found are likely new-client leads.
4. Check whether each got a call or text back, and when.

Result: missed new-client calls per month, share returned, median time to return. Put the first into the [cost of a missed call](../groomer-dollar-math/cost-of-a-missed-call.md) formula. For reference, in general small-business data businesses return 31% of missed calls ([Quo, 2026](https://www.quo.com/blog/business-call-answer-rate/)).

## Response time

For text and DM leads, sample 20 threads and note minutes from the owner's first message to your first human reply. Report the median and the worst. For booking requests, do the same from request to approval. Targets are in Layer 1 [by-channel targets](../../general/speed-to-lead/by-channel-targets.md).

## What built-in reports can and cannot tell you

- **Can:** appointments, revenue, average ticket, no-show count, online bookings, sometimes "new clients" and a rebook percentage across all clients. MoeGo lists "business insights" on its Ultimate tier and a Google Ads leads report in beta ([pricing](https://www.moego.pet/pricing), [leads overview](https://help.moego.pet/en/articles/12086650-leads-management-overview)); DaySmart Pet lists a reporting dashboard on every plan ([pricing](https://www.daysmart.com/pet/pricing/)); Gingr lists business analytics on every plan ([pricing](https://www.gingrapp.com/pricing)).
- **Cannot, in most products:** leads that never booked, live answer rate, lead-to-kept by source, first-visit rebook rate separated from the whole book. That is why the export and the tally are needed.
- **Check the definition** of any built-in "rebook rate". Ask support whether it means rebooked at checkout, has any future appointment, or returned within a period.

## Multi-location

Run the same export per location and put the results side by side. Use one shared definition sheet so that "new client" means the same thing everywhere (a client who moves between your locations is not new). See [scorecards by location](../multi-location-grooming-lead-handling/scorecards-by-location.md).

## How a groomer makes money with this

- Block one hour this week: export six months of appointments and compute new-client no-show rate, first-visit rebook rate and second-visit rate. Those three numbers cost nothing to get.
- Start the four-week tally on Monday. At the end, fill in the [scorecard](scorecard.md) and price the worst stage with the [sensitivity table](../groomer-dollar-math/sensitivity-table.md).
- Do the missed-call audit once a quarter. It is the fastest way to find out whether a text-back tool or a part-time receptionist would pay for itself.
