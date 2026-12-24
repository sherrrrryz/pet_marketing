---
title: Segmentation
domain: marketing
type: email-sms-marketing
angle: segmentation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [frameworks.md, core-automated-flows.md, sms-strategy.md, ../market-research-segmentation/customer-segmentation.md, ../lapsed-customer-reactivation/lapsed-segmentation.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../upsell-cross-sell-average-ticket/add-on-menu-design.md, ../../02-pet-grooming/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Segmentation

Segmentation means sending different messages to different slices of the list. For a list of a few hundred clients it is tempting to skip it. Do not: the most valuable segments (due, overdue, flexible-schedule, high-value) are small, and blasting everyone to reach them burns the list.

This file covers **messaging segments**. Market-level segmentation (who to target in your area) is in [../market-research-segmentation/customer-segmentation.md](../market-research-segmentation/customer-segmentation.md). All numeric thresholds here are starting points (unsourced estimates) to be calibrated with your data.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The fields that power everything

| Field | Source | Used for |
|---|---|---|
| Last completed visit date | Booking software | Recency, cycle ratio |
| Next appointment date (or none) | Booking software | Suppressing rebook prompts |
| Target interval per pet (weeks) | Groomer sets at checkout | Trigger dates |
| Visits in last 12 months | Booking software | Frequency tier |
| Average ticket | POS | Value tier |
| Breed / coat type / size | Intake | Content and slot matching |
| Services and add-ons bought | POS | Cross-sell targeting |
| Preferred groomer, location, route zone | Booking software | Openings matching |
| Flexible days / short-notice OK | Intake checkbox | Openings list |
| Member / package holder | POS | Suppression and VIP access |
| Consent flags | Intake | Who may receive what |
| Acquisition source | Intake | Evaluating channels |

Field hygiene: [../marketing-automation-crm/data-hygiene-and-fields.md](../marketing-automation-crm/data-hygiene-and-fields.md).

## The core metric: cycle ratio

`cycle ratio = days since last visit / target interval in days`

| Cycle ratio | Lifecycle segment | Message |
|---|---|---|
| Under 0.75 | Active, not due | Newsletter only; add-on education |
| 0.75-1.0 | Coming due | Rebook prompt |
| 1.0-1.25 | Due now | Second rebook prompt that asks "Any change in health, or any bite, since last time?"; a person sends times after the answer |
| 1.25-2.0 | At risk | Overdue nudge |
| Over 2.0 | Lapsed | Win-back ([../lapsed-customer-reactivation/lapsed-segmentation.md](../lapsed-customer-reactivation/lapsed-segmentation.md)) |

Using a ratio instead of fixed days means a 4-week poodle and a 10-week lab are each treated correctly.

If your software cannot compute it, export clients monthly to a spreadsheet: `=(TODAY()-last_visit)/(interval_weeks*7)`, sort, and upload the resulting lists as tags.

## Value tiers (simple RFM)

Score each client on 12-month visits and average ticket:

| Tier | Rule (example) | Share of clients (typical) | Treatment |
|---|---|---|---|
| **A: Regulars** | 8+ visits/year | 20-30% | Early holiday booking access, no discounts ever, referral asks, membership invitation |
| **B: Steady** | 4-7 visits/year | 30-40% | Frequency upsell: move from 8-week to 6-week cycle ([../upsell-cross-sell-average-ticket/frequency-upsell.md](../upsell-cross-sell-average-ticket/frequency-upsell.md)) |
| **C: Occasional** | 1-3 visits/year | 30-40% | Seasonal prompts, package offers; do not over-message |
| **New** | First visit in last 60 days | — | Welcome flow only; suppress from promos |

Why it matters: moving a B client from 6 to 8 visits a year at $85 adds $170 a year. Fifty such moves is $8,500 of revenue, about $3,400 after groomer pay, supplies and card fee at 50% commission (hypothetical math).

## Attribute segments

**By coat / breed group**
- Doodles and other high-maintenance coats: matting education, shorter intervals, brush-out add-on.
- Double coats: de-shed packages in spring and fall.
- Short coats: bath-and-nails membership, nail-only walk-ins (ask about bites, health, age and vaccines at the door).
- Seniors and puppies: gentle/express service messaging, puppy introduction package (vaccines the pet's vet advises, and the vet's go-ahead, first).

**By service history**
- Never bought an add-on: introduce the top one for their coat.
- Bought teeth brushing twice: offer to make it standing.
- Bath-only clients: full-groom seasonal prompt.
- Nail-trim-only clients: introduce bath package.

**By scheduling behavior**
- Flexible / short-notice: openings list; ask about any change in health or any bite before giving a time.
- Saturday-only: early access to Saturday slots; invite to pre-book three ahead.
- Weekday daytime: offer the slow-day incentive if you use one.
- No-show history: require confirmation reply; deposit policy ([../booking-funnel/deposits-and-card-on-file.md](../booking-funnel/deposits-and-card-on-file.md)).

**By geography**
- Mobile: route zone / day of week.
- Multi-location: home location; never promote another location's openings unless within a short drive.

**By engagement**
- Clicked or replied in last 90 days: full sends.
- No engagement in 6-12 months but still visiting: keep flows, reduce campaigns.
- No engagement and no visit in 12 months: sunset from campaigns.

## Suppression segments (who must NOT get a message)

Often worth more than targeting:

- Has a future appointment: no rebook prompts.
- Members with standing appointments: no rebook or discount messages.
- Complaint open or recent refund: no promotions until resolved.
- Deceased pet flag: remove that pet from all pet-named messaging immediately; send a personal card instead. A "Happy birthday, Max!" email after Max has died is the worst message a groomer can send.
- Pet flagged for a bite or a serious health problem: no automatic slot offers; a person follows up.
- "Do not contact" / fired clients.
- No marketing consent: transactional only.

## Starter set: six segments to build first

1. Coming due, no appointment (ratio 0.75-1.25).
2. At risk (1.25-2.0).
3. New clients (first visit under 60 days).
4. Openings list by size class and groomer.
5. A-tier regulars.
6. High-maintenance coats.

Everything else can wait until these run.

## Worked example (hypothetical)

A salon with 600 active clients wants to fill a slow February.

- Blast approach: text all 420 SMS-consented clients "15% off in February". Suppose 8% book (34 grooms), but 25 of them would have come anyway: real gain 9 grooms. At $33.89 each after groomer pay, supplies and card fee that is $305, minus $434 of discount on all 34 (commission paid on the full price) = **a loss of about $129**, plus about 4 opt-outs.
- Segmented approach: text only the 70 at-risk clients who gave written marketing consent, with a no-discount "Any change in health, or any bite, since last time? If not, want me to look for a spot?" nudge and the 60 B-tier clients due in March with "February has more choice of times". Suppose 12% book: 8 at-risk clients and 7 B-tier clients. Count only the 8 as new visits, worth about $271 after groomer pay, supplies and card fee. The other 7 move from March to February, which fills idle hours and frees March slots. It takes 130 texts instead of 420.

The numbers are illustrative; the pattern (smaller send, no discount, more profit) is the reason to segment.

## How a groomer makes money with this

- Record a target interval for every pet at the next visit; without it, nothing can be triggered properly.
- Build the six starter segments in your booking software or as spreadsheet tags.
- Add suppression rules before adding campaigns; add a "deceased pet" flag today.
- Pick 50 B-tier clients and run a frequency-upsell email on coat health and matting fees; two extra visits each is about $8,500 a year in revenue, or $3,400 after groomer pay, supplies and card fee. These are the same visits the rebook flow chases, so count them once.
