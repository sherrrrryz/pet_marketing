---
title: Churn Diagnosis — Finding and Fixing the Leaks
domain: pet-marketing
type: rebooking-and-retention
angle: churn-diagnosis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, metrics.md, mistakes.md, ../reminders-email-sms-winback/_overview.md, ../how-owners-choose-and-switch-groomers/_overview.md, ../client-experience-as-marketing/_overview.md, ../reviews-and-reputation/_overview.md, ../price-increases-and-communication/_overview.md, ../crisis-and-incident-communication/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Churn Diagnosis — Finding and Fixing the Leaks

Grooming clients almost never cancel. They just stop booking. Churn is silent, so you have to go looking for it. This file is the procedure: measure it, split it into avoidable and unavoidable, find the leak point, fix that point. Win-back messaging itself is in [../reminders-email-sms-winback/_overview.md](../reminders-email-sms-winback/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: Pull three lists (monthly, 30 minutes)

Using the definitions in [fundamentals.md](fundamentals.md):

| List | Rule | What to do with it |
|---|---|---|
| **Due, not booked** | Past recommended interval, under 1.5 times, no future appointment | Rebook nudge (automated) |
| **Lapsed** | 1.5 to 2 times usual interval, no future appointment | Personal text from the groomer if opted in to marketing texts; otherwise a call |
| **Lost** | Over 2 times usual interval or 26 weeks | One win-back offer (same opt-in rule), then an exit question, then archive |

If your software cannot compute per-pet intervals, use fixed cutoffs: due at 8 weeks, lapsed at 12, lost at 26. Most platforms have a "clients without upcoming appointments" or "last visit date" report.

## Step 2: Know the floor

Some loss is not yours to fix.

- **Moves.** About 11% of Americans changed residence in 2024, and renters account for 61% of moves ([HousingWire](https://www.housingwire.com/articles/american-mobility-decline/)). Many moves are local and the client stays, so the share who move out of reach is lower: perhaps 4 to 6% a year (unsourced estimate), more in apartment-heavy and military areas.
- **Pet death.** With dog lifespans of roughly 10 to 13 years, about 8 to 10% of an established book's dogs die each year (unsourced estimate); more if your book skews senior.
- **Household change.** Job loss, divorce, new baby, rehoming: 1 to 3% (unsourced estimate).

That gives an unavoidable floor of roughly 12 to 18% a year, so a realistic ceiling on annual retention is about 82 to 88%. If you retain 70%, around 12 to 18 points are avoidable. Those are the points this file is about.

## Step 3: Locate the leak by visit number

Count how many clients who started 12 or more months ago made it to each visit:

| Stage | Example cohort of 100 new dogs | Stage drop |
|---|---|---|
| Visit 1 | 100 | |
| Visit 2 | 58 | 42% |
| Visit 3 | 49 | 16% |
| Visit 6 | 41 | 16% |
| Still active at 12 months | 38 | 7% |

The example numbers are illustrative, not a benchmark. Published figures for the first drop are weak: MoeGo's marketing page says up to 30 to 50% of new clients do not return after the first visit, with no source ([MoeGo](https://www.moego.pet/crm-roi)); a business-plan site gives second-visit return rates of 30 to 40% on one page and 45% on another ([Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-salon-customer-retention), [Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-customer-retention); no methodology on either); a mobile-grooming KPI page claims 55 to 70% of new clients stay active after one year, but it is AI-written and unsourced, so it is neither evidence nor a target ([Pulse RevOps](https://pulserevops.com/industry-kpis/ik0271)). I could not find an audited grooming study. Your own cohort table is the only reliable number.

The pattern that matters: the biggest drop is nearly always between visit 1 and visit 2. Clients who reach visit 3 seem more settled, but a new owner, price or groomer can still send them looking. Check your own numbers.

## Step 4: Cut the data four more ways

| Cut | What a bad number means |
|---|---|
| **By groomer** | One groomer's clients lapse more: quality, handling or communication issue, or that groomer is not rebooking |
| **By acquisition source** | Deal-site and heavy-discount clients churn fastest (see [../lead-marketplaces-and-directories/_overview.md](../lead-marketplaces-and-directories/_overview.md)) |
| **By date** | A cluster after a price increase, a groomer's departure, an hours change or a bad review |
| **By segment** | Bath-only dogs lapse more than haircut dogs; long-interval clients lapse more than short |

## Step 5: Match the pattern to a cause

| Pattern | Likely cause | Fix |
|---|---|---|
| Large drop after visit 1 | No second appointment booked; first groom not what the owner pictured; discount-only clients | Book visit 2 at first pickup; consult with photos before the first cut; day-2 check-in; rethink deep new-client discounts ([../grooming-offers/_overview.md](../grooming-offers/_overview.md)) |
| Slow drift among regulars | Nobody asked; "we'll call you" | Checkout routine and standing slots ([rebooking-at-checkout-scripts.md](rebooking-at-checkout-scripts.md)) |
| Clients try to book and give up | You are booked out 5-plus weeks and they could not get in | Standing slots, a waitlist, interval pricing, or raise prices |
| Cluster after a groomer left | Clients were loyal to the person | Introduce a second groomer before any departure; shop-owned contact data; personal handoff message |
| Cluster after a price rise | Change was abrupt or unexplained | See [../price-increases-and-communication/_overview.md](../price-increases-and-communication/_overview.md); some loss of long-interval, price-driven clients is acceptable |
| One-off losses after an incident | Nick, clipper burn, shave-down surprise, a curt exchange | For any injury: care first, call before pickup, and call the insurer before promising money. Otherwise a same-day call and documented recovery ([../client-experience-as-marketing/_overview.md](../client-experience-as-marketing/_overview.md), [../crisis-and-incident-communication/_overview.md](../crisis-and-incident-communication/_overview.md)) |
| Seasonal dropouts | Winter "let it grow" habit | Winter coat-care messaging and between-groom visits ([visit-frequency-programs.md](visit-frequency-programs.md)) |

On the human side, Groomer to Groomer's Kathy Hosler argues clients often leave because of how they were treated, such as a curt phone greeting, and not because of the haircut ([Groomer to Groomer, 2021](https://www.groomertogroomer.com/?p=54935)). The demand side is also softer than it was: APPA reports owners became more selective about paid services in 2025, with salon and mobile grooming spend down and 51% grooming at home ([APPA, 2026](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)). Expect "doing it ourselves to save money" in exit answers and have a maintenance-visit reply ready. Why owners switch is covered in depth in [../how-owners-choose-and-switch-groomers/_overview.md](../how-owners-choose-and-switch-groomers/_overview.md).

## Step 6: Ask the ones who left

Ten answers will tell you more than any report.

**Lapsed-client text (from the groomer; marketing opt-in needed)**

> "Hi [Owner Name], it's [Groomer] from [Business]. I noticed [Pet Name] hasn't been in since [Month] and wanted to check he's doing okay. If he's ill or hurt, please see your vet first. If not, and there's been no bite since last time, I have [Day] at [Time] if you'd like it. And if we got something wrong last time, I'd really like to hear it. Reply STOP to opt out."

**Exit question for the lost list (no offer attached)**

> "Hi [Owner Name], [Groomer] at [Business]. We haven't seen [Pet Name] in a while. No pressure at all, but would you tell me why? Reply with a number: 1 moved away, 2 [Pet Name] has passed, 3 found another groomer, 4 price, 5 couldn't get an appointment, 6 unhappy with a visit, 7 grooming at home now. Reply STOP to opt out."

Rules: send to clients who consented to texts (see [../marketing-compliance-and-legal/_overview.md](../marketing-compliance-and-legal/_overview.md)); never send a promotion on top of the exit question; if any reply says the pet is ill or hurt, phone, say vet first and offer no slot (if it began after a visit to you, follow the [incident steps](../crisis-and-incident-communication/incident-response-playbook.md)); if it mentions a bite, the owner phones before any time is given; if the answer is 2, reply personally with condolences and mark the record so no reminder is ever sent again; if 6, phone the same day.

**Tally sheet**

| Reason | Count | Avoidable? |
|---|---|---|
| Moved / pet died / household change | | No |
| Could not get an appointment | | Yes: capacity and standing slots |
| Never asked to rebook / forgot | | Yes: checkout routine and reminders |
| Price | | Partly |
| Unhappy with result or handling | | Yes |
| Switched for convenience (mobile, closer, hours) | | Partly |
| Grooming at home | | Partly: maintenance visits |

## Early-warning signs on active clients

- Interval stretching two visits in a row (6 weeks, then 8, then 10).
- Declined to rebook at checkout twice.
- Stopped opening reminders or replying to texts.
- Requested a different groomer, or asked about price.
- Rescheduled twice in a row.
- A low score on a post-visit survey ([../client-experience-as-marketing/_overview.md](../client-experience-as-marketing/_overview.md)).

Tag any client with two signs and have the groomer make a personal comment at the next visit, or a call if none is booked.

## How a groomer makes money with this

- Build the cohort table once: of the new dogs from the same quarter last year, how many reached visit 2, visit 3 and are active now. Fix the largest drop first.
- Book the second visit at the first pickup for every new client. If the first-to-second rate rises from 58% to 70% on 150 new dogs a year, that is 18 more retained clients, worth about $1,700 each in lifetime revenue at 70% retention ([fundamentals.md](fundamentals.md)): roughly $30,600 of revenue from each year's intake, spread over three years or so. With commissioned groomers you keep about 45% of it, and only if you have the open slots.
- Run the three lists on the first Monday of each month. The lapsed list gets a personal text the same day if opted in to marketing texts, or a call if not.
- Send the exit question quarterly to those on the lost list who consented to texts, tally answers, and change one thing per quarter based on the top avoidable reason.
- Mark deceased pets immediately. One reminder sent to a grieving owner costs more goodwill than any campaign earns.
