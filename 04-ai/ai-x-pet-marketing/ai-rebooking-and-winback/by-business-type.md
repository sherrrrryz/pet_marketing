---
title: Rebooking and win-back by business type — salon, mobile, home-based, multi-location
domain: ai
type: ai-rebooking-and-winback
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [playbook.md, tools-and-vendors.md, revenue-model.md, winback-sequences.md, ../../adoption-roadmap/roadmap-by-business-type.md, ../../ai-x-pet-grooming/mobile-route-optimization/zone-day-scheduling.md, ../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/location-benchmarking.md, ../../ai-x-pet-grooming/grooming-software-ai-features/selection-guide-by-business-type.md, ../../cost-and-roi/worked-examples-by-business-type.md]
sourcing: mixed
last_updated: 2026-12-24
---

# By business type

The three layers are the same everywhere: prebook, due reminder, win-back. Every due-reminder, win-back and slot-offer text below is marketing: send it only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. What changes is who asks, what limits capacity, and which tool does the sending. Dollar figures refer to the worked examples in [revenue-model.md](revenue-model.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Quick comparison

| | Independent salon | Mobile / house-call | Home-based solo | Multi-location |
|---|---|---|---|---|
| Typical active pets | 300-800 | 120-250 per van | 80-200 | 500+ per site |
| Who asks for the rebook | Groomer at handoff, front desk books | Groomer at the door | Groomer | Front desk, scripted |
| Main constraint | Staff consistency | Route density, drive time | Owner's hours | Consistency across sites |
| Best layer-2 tool | Software rebook reminder or weekly list | Software reminder tied to zone days | Spreadsheet + personal texts | Software automation + central reporting |
| Win-back style | Batches by groomer | Batches by neighborhood | One at a time, personal | Central campaign, local sender name |
| Biggest risk | Nobody owns the list | Rebooking breaks the route | It never gets done | Tone-deaf mass sends |

(Active-pet ranges are unsourced estimates.)

## Independent salon

**Checkout.** The groomer who did the dog should state the interval at handoff; the front desk books it. When the groomer says "five weeks" and the desk says "would you like to rebook?", the recommendation is lost. Use one script ([playbook.md](playbook.md)).

**Per-groomer numbers.** Prebook rate by groomer is the most useful number in the shop. A spread from 35% to 75% between groomers is common (unsourced estimate) and is a coaching conversation, not a software problem. If groomers are on commission, show each one the arithmetic: 20 more clients on cycle at 2 extra visits a year and an $80 ticket is $3,200 in revenue, $1,600 of it to the groomer at 50%.

**Win-back by groomer.** Split the opted-in lapsed list by last groomer and send from that groomer's name. If an employee has left, say so (a renter's or contractor's clients are generally theirs, so leave them out): "Sam has moved on; Jess has taken over Sam's regulars and would love to meet [PET]." Departed-groomer clients are the largest recoverable group in most salons (unsourced estimate), and many left only because nobody told them who would do their dog.

**Bather-led midpoint visits.** Bath and tidy visits between grooms add revenue without groomer hours.

**Tools.** MoeGo's rebook reminder if you are on a plan that includes it; otherwise a weekly export and a text to the opted-in clients from your existing system ([tools-and-vendors.md](tools-and-vendors.md)).

**Year-one opportunity in the model:** about $15,400 kept after groomer pay and supplies ($36,100 in sales) on 400 pets, before about $1,290 of costs.

## Mobile and house-call

**Rebooking is routing.** A mobile groomer does not just need the client back in 6 weeks; they need them back on the day the van is in that neighborhood. Build zone days (for example, north side Tuesday and Thursday) and offer standing appointments on the zone day: "I'm in your area every other Tuesday. I'll put Milo on the 14th, then every six weeks. Tell me first about any change in his health, or any bite." See [../../ai-x-pet-grooming/mobile-route-optimization/zone-day-scheduling.md](../../ai-x-pet-grooming/mobile-route-optimization/zone-day-scheduling.md).

**Prebook at the door.** There is no front desk. The ask happens while handing the dog back, and the booking goes into the phone before the van leaves. Mobile clients pay a premium for convenience and usually accept a standing slot readily.

**Aim for near-total prebooking.** With 5-7 stops a day, an empty slot costs a larger share of the day than in a salon, and a lapsed client leaves a hole in a route. Many established mobile groomers run a closed book of standing clients with a waitlist (unsourced estimate). If that is you, win-back is mostly irrelevant; use the at-risk prompt in [ai-timed-triggers.md](ai-timed-triggers.md) to protect the regulars you have.

**Win-back by geography.** When you do have gaps, send win-back messages to opted-in lapsed clients near that day's route: "It's [BUSINESS]. I'm on Maple Street Thursday and have a 1pm opening. Want it? Any health change or bite since last time? Reply STOP to opt out." Ask an LLM to group lapsed clients by ZIP code or neighborhood against your zone days, using client IDs only, no names or street addresses. A routed win-back visit costs almost no extra drive time.

**Tools.** MoeGo lists rebook reminders under its mobile Ultimate plan at $159 a month per van ([MoeGo pricing](https://www.moego.pet/pricing), Dec 2026; verify).

**Year-one opportunity in the model:** about $19,000 per van before paying yourself ($22,100 in sales) on 180 pets, with open stops, before drive-time savings.

## Home-based solo

**Your advantage is the relationship.** Every message comes from the person who holds the clippers. Do not automate the voice out of it. At 120 clients, the weekly list is 5-10 names; text the opted-in ones yourself.

**The minimum system.**
1. A spreadsheet with one row per pet: name, owner, coat group, interval, last visit, due date ([ai-timed-triggers.md](ai-timed-triggers.md), Method A). Or use your booking app's client list if it shows last visit.
2. Sunday evening, ten minutes: sort by due date and draft a text for everyone due in the next 10 days who has no appointment, agreed to marketing texts and has not opted out. Send them Monday from 10 am, not on Sunday: a rebooking text is marketing, and Pennsylvania bars sales texts on Sundays and holidays.
3. First Monday of the month: one personal text to anyone 8+ weeks overdue who has agreed to marketing texts and has not opted out.
4. Prebook at every pickup. With limited hours, your regulars should fill the book months ahead.

**Capacity is the limit, not demand.** A solo groomer doing 4-6 dogs a day is often full. Then the right move is not win-back but selection: keep the clients who stay on cycle, raise prices annually, and let chronic lapsers find someone else. A lapsed client who returns matted twice a year earns less per hour than a 6-week regular.

**Tools.** Square Appointments is common here; its lapsed-booker automation runs at a fixed 3 months ([Square Community](https://community.squareup.com/t5/Square-Marketing/Lapsed-booker-automation-timing/m-p/780880)), so keep your own due list for short-cycle dogs. A general LLM assistant at about $20 a month is optional; the free tiers will draft messages.

**Local rules.** Home-based businesses face zoning, licensing and sometimes client-traffic limits that vary by city and county; check locally before adding appointment volume.

**Year-one opportunity in the model:** about $8,100 kept on 120 pets ($8,770 in sales), if you have the open slots.

## Multi-location and franchise

**Standardize the inputs.** One interval table, one coat-group list, one checkout script, one offer ladder, the same field definitions in every location. Without this, cross-location numbers cannot be compared.

**Benchmark locations against each other.** Published grooming benchmarks do not exist ([metrics-and-benchmarks.md](metrics-and-benchmarks.md)), but your own sites are a ready-made comparison. Rank locations monthly on prebook rate, interval gap for hair-coat dogs, on-cycle share and reactivation rate. The gap between your best and worst site is your most reliable estimate of what is achievable. Prompt:

```
Here is a table of monthly metrics by location: [PASTE: location,
active pets, prebook rate, prebook kept rate, average interval for
hair-coat dogs, on-cycle share, reminders sent, bookings from
reminders, win-back sends, reactivations, opt-outs].

Rank the locations on each metric. For each location name the one
metric furthest below the group median and estimate the annual
revenue effect of reaching the median, using visits per year =
52 / interval in weeks and an average ticket of $[T]. Show the
arithmetic. Flag any number that looks like a data-entry problem.
```

**Central automation, local voice.** Run due reminders and the win-back sequence centrally to opted-in clients so they happen every week regardless of local staffing, but send from the local store's name and number with the local groomer's first name. A message from "Corporate Pet Brands" is ignored.

**Guardrails at scale.** Mistakes multiply: a wrong default interval or a stale template hits thousands of clients. Require a test send, a human read of a sample from each location, and a central suppression list for deceased pets, complaints and opt-outs that applies across all locations and tools. Consent and texting rules must be met for every state you operate in; see [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Not legal advice.

**Holdouts are practical here.** With thousands of lapsed clients, a 10% holdout gives a real measurement of incremental reactivation. Test one variable at a time: offer versus no offer at 12 weeks, groomer name versus store name.

**Cross-location recovery.** A client lapsed at one site may have moved nearer another. Include the nearest-location option in the 26-week message if your system can match addresses.

**Staff turnover.** When a groomer leaves a location, send that groomer's regulars a handover message within the week, before they lapse (clients with no booking: opted-in only). This is the highest-value trigger a chain can add.

**Scale of the opportunity.** The salon model scales roughly linearly: about $90 of year-one sales per active pet, $38 of it kept, under the stated assumptions, so a 6-site group with 3,000 active pets is looking at an opportunity on the order of $115,000 a year after groomer pay ($270,000 in sales), subject to capacity at each site.

## How a groomer makes money with this

1. **Salon:** post prebook rate by groomer every week and coach the bottom half with the script. Send opted-in lapsed clients a win-back message from their last groomer, and tell a departed employee's clients who has taken over.
2. **Mobile:** put every regular on a standing appointment on their zone day. Fill route gaps with win-back texts to opted-in clients nearby.
3. **Home-based:** ten minutes every Sunday to draft the list; text the opted-in clients on Monday from 10am. When full, use the list to choose which clients to keep, and raise prices with 30-60 days' notice.
4. **Multi-location:** standardize intervals and scripts, rank sites monthly, and bring the weakest site to the median before buying any new tool.
5. **Everyone:** check capacity first. The system creates demand; make sure there is a table or a route slot to put it in.
