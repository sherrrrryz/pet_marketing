---
title: Lead inboxes, abandoned bookings, missed-call texts and waitlists in grooming software
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-software-lead-capture
angle: lead-and-inquiry-handling
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [feature-comparison.md, gaps-and-workarounds.md, ../grooming-scripts-and-templates/_overview.md, ../lead-times-and-next-opening-problem/_overview.md, ../solo-groomer-hands-busy-problem/_overview.md]
builds_on: [../../general/lead-tracking-crm-pipeline/pipeline-stages.md, ../../general/lead-tracking-crm-pipeline/daily-and-weekly-routine.md, ../../general/missed-calls-and-after-hours/missed-call-text-back.md, ../../general/follow-up-cadences/cadence-playbook.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Working leads inside grooming software

Layer 1 explains pipeline stages and routines for any business: [pipeline stages](../../general/lead-tracking-crm-pipeline/pipeline-stages.md), [daily and weekly routine](../../general/lead-tracking-crm-pipeline/daily-and-weekly-routine.md), [missed-call text-back](../../general/missed-calls-and-after-hours/missed-call-text-back.md) and the [follow-up cadence playbook](../../general/follow-up-cadences/cadence-playbook.md). This file shows where those ideas exist inside grooming software, what the features actually do, and a routine sized for a grooming day.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The four places a grooming lead can sit

### 1. The abandoned-booking list

MoeGo is the only product in [the comparison](feature-comparison.md) that documents this, so it is the reference ([help article](https://help.moego.pet/en/articles/13764433-online-booking-abandoned-booking)):

- Available on Growth and above.
- A record appears about one hour after someone leaves the booking flow, and the list keeps 30 days.
- Each record has the date, the step where they left, client name, pet if entered, phone number, care type and a status: Abandoned, Contacted or Recovered.
- **Scheduled recovery messages** can send one automatic text between 10 minutes and 24 hours after the drop, to new visitors, existing clients or both, filtered by the step abandoned. They count against SMS credits, and for new visitors work only in the US.

Vendor evidence that this list is worth working: MoeGo reports 134,447 abandoned bookings recovered across its customers in 2024, worth $29.75 million ([year in review](https://www.moego.pet/blog/pawsome-2024)), which works out to about $221 per recovered booking (my division). In one MoeGo case study a 13-van mobile business, Ruff Life, found 332 abandoned bookings in 30 days and recovered 121 of them, worth $22,935 ([MoeGo case study](https://www.moego.pet/blog/ruff-life-abandoned-booking-list)). Both are the vendor's own numbers.

**First,** put a line beside the phone field: "We may text you about this booking." Without it, do not switch on automatic texts. Hold any that would go out between 7 pm and 10 am, or on a Sunday or holiday, until the next open morning.

**Settings to use:** recovery text at 15 minutes for people who dropped at the time, personal-info or payment step (they were nearly done); a manual text next morning for people who dropped at the service step (they were probably unsure what to pick).

> Auto text, 15 minutes: "Hi, this is [Name] at [Salon]. It looks like you started booking for [Pet] and got interrupted. Want me to finish it for you? Tell me a day that suits, [Pet]'s age, any health problems or bites, and if vaccines are up to date, and I will send you times. Pet hurt or unwell? Call your vet now. Reply STOP to opt out."

> Manual text, service-step drop: "Hi, [Name] at [Salon] here. Not sure which service [Pet] needs? Tell me the breed and when the last groom was, or send a photo, and I will tell you what I would book and a price range. If [Pet] is hurt or unwell, please call your vet now. Reply STOP to opt out."

### 2. The leads list

MoeGo's Leads Management holds people who inquired but are not yet clients, created automatically from online-booking abandonment, intake forms, calls and voicemails, texts, and manual entry for walk-ins. It has list and Kanban views, assignment to staff, an activity timeline, and one-click or automatic conversion to a client on first booking; the help centre puts it on all plans, with Kanban, custom fields and a Google Ads leads report on Ultimate ([leads overview](https://help.moego.pet/en/articles/12086650-leads-management-overview)), while the [pricing page](https://www.moego.pet/pricing) lists "Leads & Abandon tracking" from Growth, so confirm before relying on it on Basic. When it is switched on, new visitors who abandon go to Leads instead of the abandoned list.

Gingr has lead forms that can be embedded on a website and feed a Leads Report, with staff notifications for a new lead; a new customer who submits the form gets an owner profile automatically ([Gingr support](https://support.gingrapp.com/hc/en-us/articles/30029656939405-Leads-Report-Reference)).

For every other product, the "leads list" does not exist. Use the [minimum viable tracker](../../general/lead-tracking-crm-pipeline/minimum-viable-tracker.md) or the tag workaround in [gaps and workarounds](gaps-and-workarounds.md).

**Grooming stages to use** (map them onto whatever the software offers): New → Replied → Waiting on owner (photo, vaccine, decision) → Offered slot → Booked → Kept → Rebooked. Add two exits: Waitlist and Not a fit.

### 3. The message inbox and the missed call

Two-way texting is where most grooming leads are actually won, because the groomer can answer between dogs. Availability differs a lot: included on all MoeGo plans, in Pawfinity, in Groomer.io and in Groomsoft (which charges for sent and received texts); a paid add-on in Gingr; included from the $149 Deluxe Growth tier in DaySmart Pet and a quoted add-on on its Deluxe plan; a $49.99 add-on in Kennel Connection that also includes an after-hours auto-response (sources in [pricing and fees](pricing-and-fees.md)).

Missed-call text reply: MoeGo documents it. On a MoeGo number with call forwarding switched on, an optional reply message sends an instant text when a forwarded call is not answered; a separate auto-reply for incoming texts sends at most once per client per 24 hours ([MoeGo blog](https://www.moego.pet/blog/voicemail-auto-reply-pet-service-businesses)). I did not find an equivalent on the other vendors' pages.

Why it matters: in a 38.9-million-call study of small businesses, only 15% of unanswered callers left a voicemail and only 18% of first-time callers tried again ([Quo, Aug–Oct 2026 data](https://www.quo.com/blog/business-call-answer-rate/)). That study is not grooming-specific. The grooming wording for the reply text:

> "Sorry we missed you. This is [Salon]. If your pet is hurt or unwell, call your vet or [emergency clinic] now. To book, text us your dog's breed and what you need, or go to [link]. In opening hours we reply between grooms, usually within two hours."

More versions are in [grooming scripts and templates](../grooming-scripts-and-templates/_overview.md).

### 4. The waitlist

In MoeGo a booking request can be moved to the waitlist instead of declined ([booking request article](https://help.moego.pet/en/articles/13764431-online-booking-booking-request)), and Square offers a waitlist on its Plus plan ([Square pricing](https://squareup.com/us/en/appointments/pricing)). A lead who cannot get in for three weeks belongs here with a tag "new client", not in Declined. The scripts for that conversation are in [lead times and the next-opening problem](../lead-times-and-next-opening-problem/_overview.md).

## A routine that fits a grooming day

| When | Who | Task | Minutes |
|---|---|---|---|
| Before first dog | Owner or front desk | Check the bite, health, age and vaccine answers, then approve overnight booking requests; text overnight missed callers. Text abandoned bookings from 10 am, only if your form has the texting line | 10 |
| Between each dog | Groomer or bather | Glance at the inbox; send a one-line holding reply if a full answer needs time | 1 |
| Lunch | Owner or front desk | Work the leads list: anything in New or Replied that is still waiting on you | 10 |
| Before close | Owner or front desk | Second pass on abandoned list; offer tomorrow's gaps to waitlist clients who agreed to texts. Both before 7 pm, Monday to Saturday | 10 |
| Friday | Owner | Count the week: new leads, booked, kept, by source; mark dead leads after the last nudge | 15 |

Unless the owner replies, stop after your first reply, up to three nudges in about a week and one "coat is due" message at day 35–45 (solo: three attempts in all); the reasoning is in [stopping rules](../../general/follow-up-cadences/stopping-rules.md). Marketing texts to people who are not yet clients have consent rules; see [calling and texting compliance](../../general/calling-texting-compliance/fundamentals.md) (path per the taxonomy; that Layer 1 type may still be in progress).

## How a groomer makes money with this

- If you have MoeGo Growth or above, add the texting line to your form, then switch on scheduled recovery messages, and decide whether new visitors go to Leads or the abandoned list, so that one person owns one queue.
- Put the missed-call reply text on whichever number your Google profile shows.
- Run the 30-minute daily routine for two weeks and count recovered bookings. At about $221 per recovered booking on MoeGo's own totals, or $795 of three-year value per kept new client in the [salon model](../groomer-dollar-math/model-salon.md), three recoveries a week can bring in more than most ad budgets. That is revenue before costs, and only if you have open slots.
