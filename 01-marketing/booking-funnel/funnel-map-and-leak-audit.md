---
title: Funnel Map and Two-Hour Leak Audit
domain: marketing
type: booking-funnel
angle: funnel-map-and-leak-audit
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./fundamentals.md, ./metrics.md, ./revenue-impact.md, ./missed-calls-and-speed-to-lead.md, ./online-booking-ux.md, ../website-conversion-optimization/cro-audit-checklist.md, ../sales-phone-scripts/call-tracking-and-qa.md, ../competitive-analysis/mystery-shopping.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../local-seo-google-business-profile/gbp-setup-checklist.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Funnel Map and Two-Hour Leak Audit

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The map

Every inquiry enters through one of five doors and should end on one calendar.

```
DOORS                     CONTACT                BOOKING            COMMITMENT        PRE-VISIT           VISIT
Phone call ──────► answered live? ──┐
                   └ missed → text-back ─┤
Text / SMS ──────► replied < 5 min? ────┤
Social DM ───────► replied + link? ─────┼──► safety Qs, pet ─► card / deposit ──► confirm ──► arrive ──► rebook
Web form ────────► replied < 5 min? ────┤     + date/time        + policy OK       + remind     on time
Online booking ──► flow completed? ─────┘
```

Where each door typically leaks:

| Door | Typical leak | Evidence |
|---|---|---|
| Phone | Not answered; no voicemail left | 47% unanswered, 15% leave voicemail ([Quo, 38.9M calls, 2026](https://www.quo.com/blog/business-call-answer-rate/)) |
| Phone | Caller goes elsewhere | 78% of surveyed US consumers say they have abandoned a business after an unanswered call ([CallRail, n=1,000, 2025](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever)) |
| Text / DM | Reply comes hours later, after the owner booked elsewhere | Response-time research in [missed-calls-and-speed-to-lead.md](./missed-calls-and-speed-to-lead.md) |
| Online booking | Link hard to find, flow too long, "request" never approved | [online-booking-ux.md](./online-booking-ux.md) |
| Commitment | Surprise deposit or policy at the last step | [deposits-and-card-on-file.md](./deposits-and-card-on-file.md) |
| Pre-visit | Forgotten appointment | No measured grooming rate exists; 8-15% is a vendor's estimate, no data shown ([MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). Count your own in Part 2 |
| Visit | Empty slot not refilled | [waitlist-and-gap-filling.md](./waitlist-and-gap-filling.md) |

## The two-hour audit

Do this once, then quarterly. You need your phone bill or call log, your booking software, and a friend.

### Part 1 — Be the customer (40 minutes)

Use a phone that is not logged into any of your accounts.

1. **Google your category + town.** Is there a "Book" or "Book online" button on your Business Profile? Tap it. Does it land on a working booking page, not your homepage? (Setup: [Google's provider booking help](https://support.google.com/business/answer/7475773).)
2. **Time the online booking** from first tap to confirmation, as a new client with a doodle. Count taps, fields and screens. Target: under 2 minutes, under 12 fields (targets are unsourced working thresholds; e-commerce checkouts average about 11 form fields per [Baymard](https://baymard.com/blog/checkout-flow-average-form-fields)).
3. **Find the price.** Can a stranger learn a price or range for their dog without calling? If not, expect price calls to dominate your phone.
4. **Check every link**: Instagram bio, Facebook button, Yelp, Nextdoor, website header, website footer. Each should reach booking in one tap.
5. **Have a friend call at 11 am on a Tuesday and at 6:30 pm.** What happens? Rings out? Voicemail full? Greeting says how to book by text?
6. **Have the friend text the business number and DM your Instagram** with "Hi, how much for a mini goldendoodle and when is your next opening?" Start a stopwatch.
7. **Leave a voicemail.** Record when the call-back arrives.

### Part 2 — Pull last month's numbers (50 minutes)

| Number | Where to get it |
|---|---|
| Inbound calls, answered vs missed | Carrier log, VoIP dashboard, or call tracking ([call-tracking-and-qa](../sales-phone-scripts/call-tracking-and-qa.md)) |
| Missed calls returned, and within how long | Call log, compare inbound misses with outbound calls |
| Online booking page visits vs completed bookings | Booking software report or [GA4](../marketing-analytics-attribution/ga4-basics.md) |
| New-client appointments booked | Booking software |
| No-shows and late cancels, new vs existing | Booking software; if not tracked, count from the calendar |
| Cancelled slots refilled | Calendar history |
| Unanswered texts/DMs older than 1 hour | Scroll your inboxes |

### Part 3 — Score it (30 minutes)

| Stage | Your rate | Red | Yellow | Green |
|---|---|---|---|---|
| Calls answered live (open hours) | | < 60% | 60-85% | > 85% |
| Missed calls texted/called back within 5 min | | < 30% | 30-80% | > 80% |
| First reply to text/DM (median) | | > 1 hr | 5-60 min | < 5 min |
| Online booking completion (starts → booked) | | < 30% | 30-50% | > 50% |
| New inquiries → booked | | < 40% | 40-60% | > 60% |
| Kept rate, existing clients | | < 92% | 92-96% | > 96% |
| Kept rate, new clients | | < 85% | 85-93% | > 93% |
| Cancelled slots refilled | | < 20% | 20-50% | > 50% |

The bands are unsourced working thresholds built around the published benchmarks in [benchmarks.md](./benchmarks.md) (for example, 38.8% of automated waitlist offers filled at high-performing health systems, [JMIR 2026](https://www.jmir.org/2026/1/e90091)). Replace them with your own trailing average after three months.

### Part 4 — Price the leaks

For lost **new clients**: `lost bookings per month × about $322` of year-one revenue, which already includes the first visit and allows for no-shows ([standard assumptions](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/standard-assumptions.md)). For **empty slots**: `lost slots × average ticket`. Then multiply either by the share you keep after groomer pay, about 42% with commission groomers. Rank by those dollars, and set lost new clients to zero if you have no open slots. The arithmetic is worked through in [revenue-impact.md](./revenue-impact.md).

Hypothetical illustration: 33 missed new-client calls a month, 80% never recovered, 60% would have booked → about 16 lost bookings. At $322 each that is about $5,150 of year-one revenue, or about $2,160 to the owner after groomer pay, provided there were slots to put them in.

## Common audit findings

- The Google "Book" button points to a retired booking system.
- Voicemail greeting gives hours but not a way to book, or does not tell callers with a hurt or unwell pet to call a vet now.
- "Request appointment" forms sit unapproved over the weekend.
- Instagram DMs are answered within minutes, the business line's texts not at all (or the reverse).
- No-shows are not recorded, so nobody knows the rate.
- The cancellation policy exists on a sign at the desk and nowhere the client agreed to it.

## How a groomer makes money with this

- Block two hours this week and run the audit; the highest-dollar red row is your next 30 days ([playbook.md](./playbook.md)).
- Fix broken links found in Part 1 the same day — they cost nothing and every one is a closed door.
- Repeat Part 1 on your two nearest competitors ([mystery-shopping](../competitive-analysis/mystery-shopping.md)). If they take four hours to reply and you take four minutes, say so in your marketing.
- Re-run Part 2 monthly and keep the scorecard on the wall; staff answer phones differently when the answer rate is visible.
