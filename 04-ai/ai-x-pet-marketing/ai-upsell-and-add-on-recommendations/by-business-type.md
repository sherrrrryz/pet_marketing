---
title: AI add-on recommendations by business type
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, playbook.md, checkout-and-booking-upsells.md, membership-and-package-design.md, retail-recommendations.md, ../../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../../../02-pet-grooming/add-ons-upsells/add-ons-by-business-type.md, ../../../03-pet-marketing/add-ons-and-upsells/by-business-type.md, ../../../02-pet-grooming/recurring-revenue-programs/programs-by-business-type.md, ../../../01-marketing/upsell-cross-sell-average-ticket/by-business-type.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# AI add-on recommendations by business type

The rules are the same for everyone ([recommendation-rules-by-breed-and-coat.md](recommendation-rules-by-breed-and-coat.md)). What changes is which touchpoints exist, what the binding constraint is, and how much setup is justified. All dollar figures here are worked examples from stated assumptions (unsourced estimates), not benchmarks. The non-AI view of add-ons by business type is in [02-pet-grooming/add-ons-upsells/add-ons-by-business-type.md](../../../02-pet-grooming/add-ons-upsells/add-ons-by-business-type.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## At a glance

| | Home-based solo | Mobile / house-call | Independent salon | Multi-location / franchise |
|---|---|---|---|---|
| Binding constraint | Hours in the day | Minutes per stop and route | Staff consistency | Consistency across sites and brand risk |
| Best touchpoint | Pre-visit text; in-person at drop-off | Pre-visit text (owner often not present at the groom) | Pre-visit text + daily offer card | Booking flow + offer card + central reporting |
| Offer mix | Time-neutral add-ons; maintenance plan | Time-neutral add-ons; premium packages; standing schedule | Full menu; maintenance plan; retail | Tiered packages; membership; retail |
| Retail | 3-5 SKUs, order on request | 3-4 SKUs on board | 10-15 SKUs | Planogram, private label |
| Sensible tooling | AI subscription + spreadsheet | Same, plus software texting | Same, maybe automation | Platform features or a custom build |
| Setup time | A weekend | A weekend | Two weeks | 6-10 weeks with a pilot site |
| Realistic first-year gain, kept after pay, product and card fees | $2,300-$4,600 | $3,000-$6,700 | $7,000-$15,000 | $5,000-$10,000 per location |

## Home-based solo groomer

Assumptions: 5 dogs a day, 5 days, about 108 appointments a month, $75 average ticket, about $8,100 a month.

**What is different.** You are the groomer, the front desk and the recommendation engine. You already know every dog. AI saves you from having to remember and from having to write. The risk is over-building.

**Do:**
- Tag coats and write the rules once (2-3 hours).
- Each Sunday, paste next week's list into the model with the rules; schedule the pre-visit texts for clients who agreed to marketing texts and have not opted out (15 minutes). Send 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line.
- Sell only time-neutral add-ons by text: nail grind, teeth, facial, paw balm. Your day has no slack for a surprise 20-minute de-shed; sell de-shed at booking and block the time.
- Offer the four-week maintenance cycle to curly-coat clients in person. Full book? Then the offer is a waitlist for the cycle, at a higher price.

**Skip:** automation tools, memberships with auto-billing, a retail shelf. Zoning and home-occupation rules in some towns restrict retail sales from a residence; check locally.

**Math.** Attach from 10% to 30% at $12: 22 more add-ons, $264 a month, $3,170 a year. Six dogs moved to a four-week cycle at about +$320 each: $1,920 a year if you have the slots. Total about $5,000 in sales on roughly $97,000 of revenue, or 5%; about $4,600 after supplies and card fees.

**If the book is full,** the better lever is price, not add-ons. A $5 increase on 108 appointments is $540 a month with no extra work. See [02-pet-grooming/pricing](../../../02-pet-grooming/pricing/).

## Mobile and house-call

Assumptions: one van, 6 dogs a day, 5 days, about 130 grooms a month at $110, about $14,300 a month.

**What is different.** Every added minute pushes the next stop. Water and power are finite. The owner is often on a work call inside the house, so the driveway conversation is short. And the base price already carries a convenience premium, so small add-ons can feel like nickel-and-diming.

**Do:**
- Fold common add-ons into two or three packages (Essential / Signature / Spa) and let the recommendation be which package, not which extra. The model's job: "Based on Koda's coat and the season, we suggest Signature this visit (includes de-shed)."
- Send opted-in clients the pre-visit text 48 hours ahead so time-adding choices are known before the route is fixed. Feed accepted durations into the route plan; see [mobile-route-optimization](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md).
- Use the mid-groom photo text for time-neutral finds (nails), for owners who agreed at intake to be texted about extras. Sore, smelly or red ears are a vet referral, not an add-on. Owners inside the house reply fast.
- Make the standing appointment the main upsell: same day and time every four or six weeks. For a van, a client who is always on the Tuesday north route is worth more than any add-on.

**Skip:** water-heavy add-ons late in the day; retail beyond a brush, a comb, a spray and a paw balm.

**Math.** Package upgrade from Essential ($110) to Signature ($128) accepted on 20% of grooms: 26 x $18 = $468 a month. Time-neutral add-ons on another 10%: 13 x $12 = $156. Total $624 a month, about $7,500 a year in sales and $6,700 kept, with roughly 26 x 15 minutes = 6.5 hours a month of added time that the route has to absorb.

## Independent salon

Assumptions: 3 groomers plus a bather and front desk, about 450 appointments a month, about $35,000 a month.

**What is different.** The gap is between staff. In most salons one groomer sells three times the add-ons of another (unsourced observation). The offer card and pre-visit text narrow that gap because the ask no longer depends on personality.

**Do:**
- Run the full [14-day playbook](playbook.md).
- Print the daily offer card; make the front desk responsible for it.
- Report attach rate by groomer monthly. Pair the lowest with the highest for a morning.
- Use the bather for bath-and-tidy maintenance visits so groomer capacity is not the limit on the plan.
- Add retail home-care cards once add-ons are running.
- If you pay commission on add-ons, make sure blocked offers never count against anyone. Wage rules for commission and spiffs vary by state; see [02-pet-grooming/staffing-compensation](../../../02-pet-grooming/staffing-compensation/).

**Math.** From [checkout-and-booking-upsells.md](checkout-and-booking-upsells.md): about $1,288 a month from add-ons. Maintenance plan with 20 dogs: $6,790 a year. Retail: about $300 to $400 a month gross profit. Kept after groomer pay, product and card fees: about $7,700 from add-ons, $2,780 from the plan and $4,200 from retail, together roughly $14,700 a year at the high end, 3.5% of revenue; half that is a sober plan.

## Multi-location and franchise

Assumptions: 4 locations, each about the size of the salon above.

**What is different.** The value is in doing it identically everywhere and seeing the numbers side by side. The risks are also multiplied: one badly worded automated text goes to four client lists, and franchise agreements may restrict what a franchisee can change in menu, pricing or messaging.

**Do:**
- Keep one central rule table and one add-on catalog with location price overrides. Version it. Change it once a quarter.
- Pilot at one location for four weeks against a matched control location before rollout.
- Standardize the coat-group field in the pet profile so it is entered at intake, not inferred later.
- Build a weekly dashboard: attach rate, add-on dollars per appointment, plan members, retail per 100 appointments, opt-outs, by location and by groomer. See [ai-multi-location-and-franchise-ops](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).
- Put a named person in charge of approving any change to automated message templates.
- Ask your platform vendor for per-pet recommendation logic and API access; at this size an integration or a small custom build can pay. See [build-vs-buy](../../build-vs-buy/_overview.md).
- Auto-billed memberships make sense here because front-desk staff and software can manage billing, pauses and cancellations. Get the terms reviewed for each state you operate in.

**Math.** If the system brings the two weakest locations from a 12% attach rate to the 25% of the best location, at 450 appointments and $14 each: 58 more add-ons a month per location, $812 a month, $9,750 a year per location in sales, about $4,900 kept, before plans and retail.

## Stage matters as much as type

| Stage | Priority |
|---|---|
| New, book not full | Do not push add-ons at first visits. One small offer, then rebook. Acquisition and retention come first |
| Book filling | Pre-visit offers and the offer card |
| Book full | Raise prices with 30-60 days' notice, then sell frequency to the best clients, then add-ons that are time-neutral |
| Scaling | Standardize, measure by groomer and by site |

## How a groomer makes money with this

- Find your column in the first table and do only what is in it.
- Solo and mobile: time-neutral add-ons by text to opted-in clients, packages or standing schedules for the bigger money, a weekend of setup, $20 a month.
- Salon: the offer card and by-groomer reporting are worth more than any automation.
- Multi-location: one rule table, one pilot site, one dashboard, one owner of message templates.
- Whatever the type, if the book is full, check whether a price increase would earn more than the whole system. It often does.
