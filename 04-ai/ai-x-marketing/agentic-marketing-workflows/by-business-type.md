---
title: Marketing agents by business type - salon, mobile, home-based, multi-location
domain: ai
type: agentic-marketing-workflows
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, example-agent-recipes.md, agent-platforms.md, human-in-the-loop-design.md, revenue-impact.md, ../../adoption-roadmap/roadmap-by-business-type.md, ../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../../02-pet-grooming/mobile-grooming-operations/, ../../../02-pet-grooming/home-based-grooming/, ../../../03-pet-marketing/mobile-route-density-marketing/, ../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/, ../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/]
sourcing: mixed
last_updated: 2026-12-24
---

# Marketing agents by business type

The same seven recipes ([example-agent-recipes.md](example-agent-recipes.md)) pay very differently depending on who has the time to approve, how much open capacity exists and what software holds the data. Prices are as of Dec 2026 and carry the caveats in [agent-platforms.md](agent-platforms.md); dollar figures come from the model in [revenue-impact.md](revenue-impact.md) and are estimates.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## At a glance

| | Home-based solo | Mobile / house-call | Independent salon | Multi-location / franchise |
|---|---|---|---|---|
| Worth doing? | Marginal | Yes | Yes | Yes, with governance |
| First recipe | 2 (rebooking drafter), run by hand weekly | 4 (gap-filler) and 2 | 1 + 2, then 3 | 1 across locations, then 2 per location |
| Skip | 5, 6 unless raising prices | Browser agents | Level 3 texting | Location-level freedom to change instructions |
| Approver | Owner | Owner, before first stop | Front desk lead; owner for red items | Location manager; marketing lead for brand |
| Monthly tool cost | About $20 | About $20 | $70-$194 | $110-$250+ (unsourced estimate) |
| Modelled net gain | About $120/month | About $360/month | About $225/month | Per location, similar to a salon, plus central time saved |
| Main risk | Paying for a tool you do not need | Approving while distracted | Three systems all texting the same client | Nobody owns the queue; brand drift |

## Home-based solo (about 5 dogs a day, about $7,600/month)

**Reality.** About 150 active clients. You know most of them and can see who is overdue by scrolling. Open capacity is perhaps two slots a week, so the ceiling on agent-driven revenue is about $600 a month (about $560 after supplies) even if every slot fills.

**Do**
- Use a general assistant by hand, not on a schedule: paste the weekly export on Sunday night (no surnames, full phone numbers, emails, addresses or gate codes), run recipe 2, and send the texts on Monday from 10 am, only to clients who agreed to marketing texts and have not opted out. Ten minutes, six texts.
- Run recipe 7 (lead sweep) if you often find Facebook messages three days old. Your hands are busy all day; this is the solo groomer's most common leak. See [solo-groomer-hands-busy-problem](../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/).
- Run recipe 6 once, before a price increase.

**Skip**
- Workflow builders, CRM "AI employees" and browser agents. A $194/month platform is 2.5% of your revenue for a problem a list and a phone solve.
- Recipe 5 unless you enjoy social media; referrals and a full book matter more at this size.

**Zoning and privacy note.** Home-based groomers often keep client records on a personal Google account shared with family devices. Put the business data in a separate account before connecting any agent. Home-occupation rules vary by city; check locally: [home-based-grooming](../../../02-pet-grooming/home-based-grooming/).

**Worked month.** 26 approved texts, 4 bookings at $70 = $280; 2 filled cancellations = $140: $420 of revenue. Credit the agent with half the rebookings and take off supplies, and about $260 is really extra, against $20 plus about 3 hours of your time. If your book is already full for the next three weeks, stop here and raise prices instead.

## Mobile / house-call (about 6 dogs a day at $110, about $14,300/month)

**Reality.** Every empty slot costs about $94 (the $110 ticket less fuel and supplies) and leaves the van idle between stops. A hole is only fillable by someone near that day's route. You approve on a phone, alone, with no front desk.

**Do**
- Recipe 4 first, with route awareness: add a `zone` column (zip or neighbourhood) and a `route_day` column to the export, and tell the agent to offer openings only to clients in that day's zone. Route logic itself is in [mobile-route-optimization](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md).
- Recipe 2 with a density rule: "prefer overdue clients in zones where I already have a stop that day". Filling by zone protects drive time; see [mobile-route-density-marketing](../../../03-pet-marketing/mobile-route-density-marketing/).
- Recipe 1 on Sunday evening, so Monday's route is known before the first stop.
- Approval slot: in the driveway before the first appointment, with the texts scheduled for 10 am or later, from a tool that blocks anyone who has replied STOP by then. Never while driving.

**Instruction to add**

```
I am mobile. Each day I work one zone: Mon [zip list], Tue [zip list], ...
Only offer a client a slot on the day I am in their zone. If a client's zone has no
opening in the next 14 days, put them in a "next cycle" list instead of drafting.
Never include the client's address or gate code in any draft or log.
```

**Skip**
- Unattended sending. With no second person to catch errors, stay at level 2 longer; promote only the gap-filler, capped at 5 recipients.
- Storing gate codes, alarm codes or "key under mat" notes anywhere an agent reads. Strip them from the export.

**Worked month.** 5 unfilled cancellations become 2.5 filled = $275; 35 rebooking texts at 15% = 5 grooms = $550; total $825 revenue, about $700 after fuel and supplies. Assume half the rebooked clients would have come back anyway and about $470 is really extra, before your review time. You have only 8-9 open slots a month, so this is near the ceiling.

## Independent salon (3 groomers, about $35,000/month)

**Reality.** About 650 active clients and about 40 open slots a month. There is a front desk, or at least someone who answers the phone. There may already be a booking system, a texting tool and possibly a CRM, each able to message clients.

**Do**
- Decide the "one sender per message type" map before anything else:

| Message | Sender |
|---|---|
| Appointment reminders, confirmations | Booking software |
| Review requests | Booking software or review tool, only if every client gets the same public link whatever they rate |
| Overdue rebooking and win-back | Agent drafts, front desk sends from the business line |
| Same-day openings | Agent drafts, front desk sends |
| Promotions to the list | Owner only, to opted-in clients, through the email/SMS tool |

- Recipes 1 and 2 weekly; recipe 3 daily; recipe 4 if you see three or more late cancellations a week; recipe 6 quarterly.
- Front desk approves yellow items; the owner approves anything with a price, complaint or health mention. Write this into the staff policy: [ai-policy-template](../../adoption-roadmap/ai-policy-template.md).
- Rank the overdue list by groomer, so each groomer's regulars are offered slots with that groomer. Add `preferred_groomer` to the export.

**Margin caution.** With groomers on 45% commission, a recovered $75 groom contributes about $32 after commission, payroll tax, supplies and the card fee ([break-even model](../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md)). The salon's gain comes from volume and from retained clients, so track 90-day repeat visits ([metrics.md](metrics.md)).

**If you already run GoHighLevel or similar.** Its AI Employee add-on ($50 or $97 per month per sub-account on top of the platform, per [HighLevel help](https://help.gohighlevel.com/support/solutions/articles/155000006652-ai-product-pricing)) covers conversation replies and review replies inside the CRM. Use it for those and keep the general assistant for the brief and research. Do not pay for both to do the same job.

**Worked month.** 65 approved texts, 10 bookings ($750), 6 filled cancellations ($450), one saved lead ($75): $1,275 revenue, about $550 contribution. Crediting the agent with half the rebookings leaves about $390, less $70 of tools and about $90 of front-desk time: about $225 net.

## Multi-location / franchise (3+ locations)

**Reality.** The gains per location look like the salon's. The new value is central: one person can see every location's overdue list, review response time and open capacity each Monday without logging into several systems. The new risk is inconsistency: several people editing agent instructions, or a franchisee sending offers the brand has not approved.

**Do**
- One shared instruction set and one Business Facts template, owned by the marketing lead, with a per-location section (address, hours, prices, staff names). Locations may not edit the shared rules.
- Recipe 1 as a roll-up: one row per location with open-slot percentage, overdue count, rebooked-at-checkout rate, new reviews, unanswered leads older than 24 hours. Rank locations. This is where the central team earns its time back.
- Recipe 2 per location, approved by the location manager in a shared channel (one channel per location).
- Recipe 3 centrally for 4-5 star reviews; negative reviews routed to the location manager with a 24-hour deadline.
- A named queue owner and backup per location; if a queue goes unapproved for 48 hours the central brief flags it.
- Seats and access by role. Location managers see only their own location's data.

**Franchise specifics.** Check the franchise agreement before connecting any tool to brand-provided systems; many franchisors restrict third-party software and local advertising. Franchisor-level AI programs are discussed in [ai-multi-location-and-franchise-ops](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md) and [big-players-ai](../../ai-x-pet-marketing/big-players-ai/_overview.md).

**State-by-state caution.** Locations in different states can fall under different texting, call-recording and AI-disclosure rules. Keep a per-state line in each location's Business Facts and see [ai-disclosure-laws-by-state](../../risks-and-compliance/ai-disclosure-laws-by-state.md).

**Worked example, 4 locations.** If each location nets about $225 a month as modelled for a single salon (after $70 of tools and the review time), that is about $900 a month for the group. The roll-up brief also replaces about 6 hours a month of regional-manager reporting (unsourced estimate). At $40/hour that is $240, but only if you pay for 6 fewer hours; otherwise it is time, not cash. Worth doing; not transformational.

## Stage matters as much as type

| Stage | Agent advice |
|---|---|
| Launching, few clients | No agent. There is no list to work. Use AI for copy and local SEO: [generative-copywriting](../generative-copywriting/_overview.md), [ai-for-local-seo](../ai-for-local-seo/_overview.md) |
| Filling the book | Recipes 2, 4 and 7 pay best here |
| Full, raising prices | Recipe 6 for evidence; drop recipe 2 or point it only at your best clients |
| Scaling to a second location | Standardize instructions and the export format before opening |

## How a groomer makes money with this

1. Home-based: spend $20, run recipe 2 by hand on Sundays, send to opted-in clients on Mondays from 10 am (not on a legal holiday), and stop when the book is full.
2. Mobile: add zone and route-day columns, start with the gap-filler, approve before the first stop.
3. Salon: write the one-sender-per-message map, give the front desk the yellow queue, track contribution, not revenue.
4. Multi-location: lock one instruction set, build the roll-up brief, name a queue owner per location.
5. Whatever the type, let open capacity decide how much effort this deserves.
