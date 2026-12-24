---
title: No-show prevention by business type — salon, mobile, home-based, multi-location
domain: ai
type: no-show-prediction-and-prevention
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./no-show-economics.md, ./risk-scoring-methods.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./backfill-workflow.md, ./tools-and-vendors.md, ./playbook.md, ../mobile-route-optimization/, ../ai-multi-location-and-franchise-ops/, ../ai-receptionist-and-phone/, ../../adoption-roadmap/, ../../../02-pet-grooming/no-shows-deposits/]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show prevention by business type

The same four tools (reminders, commitment, scoring, backfill) apply everywhere, but the weak point is different in each model. Dollar figures use this folder's standard assumptions: $80 salon ticket, $115 mobile ticket; adjust to yours. Estimates not tied to a link are unsourced.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## At a glance

| | Independent salon | Mobile / house-call | Home-based solo | Multi-location |
|---|---|---|---|---|
| What a miss costs | The ticket; on commission, half falls on the groomer | The ticket plus the drive and wait | The ticket, and often an hour of a short day | The ticket, multiplied by inconsistency across sites |
| Biggest lever | Reply-to-confirm plus a short-notice list | Card on file or pre-auth for everyone, "on my way" text | A clear written policy and a deposit for new clients | One policy and one dashboard across locations |
| Hardest part | Front desk actually running the routine | Backfill near the route | Enforcing a fee with neighbors and friends | Getting managers to apply the policy the same way |
| Scoring method | Spreadsheet weekly | Three-question check, or spreadsheet | Three-question check | Scored export per location, reviewed centrally |
| Target failed-slot rate | Under 5% | Under 3% | Under 4% | Under 5% at every site, gap between best and worst under 3 points |

Targets are planning suggestions built on a vendor's estimate, no data shown, of "under 5% with systems" ([MoeGo, Apr 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)), not published standards.

## Independent salon (2-6 groomers)

**Where the money leaks.** Volume. At 396 appointments a month, a 10% rate is about 40 empty slots and $3,168. Commission groomers feel it in their pay, which shows up as turnover.

**Setup that fits.**
- Reminders: full five-step sequence from [reminder-sequences.md](./reminder-sequences.md). Someone at the front desk owns the daily "unconfirmed" check; put it on the opening checklist.
- Commitment: card on file for every online booking; deposit for new clients and holiday weeks.
- Scoring: Friday spreadsheet sort of next week ([risk-scoring-methods.md](./risk-scoring-methods.md)). Expect 5-10 High rows a week in a three-groomer shop.
- Backfill: a salon is the easiest place to refill, because any client who can drive over qualifies. Keep 20-40 short-notice names per groomer, and text openings only to those who agreed to marketing texts and have not opted out, 10 am-7 pm Monday to Saturday. Target 30-40% fill.
- Staff: share collected fees with the groomer whose time was lost (for example the same commission percentage). Tell staff how the policy works so they do not waive fees at the counter.

**Worked numbers.** From [no-show-economics.md](./no-show-economics.md): 10% to 4%, 35% backfill, half of fees collected = about $2,550 a month in revenue for three chairs, of which a 50% commission shop keeps about $1,100.

## Mobile / house-call

**Where the money leaks.** Each miss costs the stop *and* the dead miles, and a five-stop day has no slack: one miss is 20% of the day's revenue. Backfill is constrained to people near the route.

**Setup that fits.**
- Commitment is not optional. Card on file or pre-authorization for every client, regulars included. MoeGo lists no-show protection in its $49 Basic mobile plan ([MoeGo pricing](https://www.moego.pet/pricing), Dec 2026). A 48-hour window suits mobile because the route is built ahead.
- Define "no-show" for a van: not home, or no answer, 10 minutes after arrival. Put it in the policy and in the "on my way" text.
- Reminders: 72-hour confirm request, evening-before arrival window, and an "on my way" text with ETA. The "on my way" text prevents the most common mobile failure, the client who forgot and went out.
- Access instructions on file: gate code, where to park, whether a key or garage code is available so the groom can go ahead if the owner is out. An agreed "groom without me home" arrangement removes the no-show entirely for those clients. Get it in writing, with an emergency phone number, the vet's name and permission to seek vet care. Keep codes only in the booking record, never in a spreadsheet you share or an AI tool.
- Scoring: with 110 appointments a month, data is thin. Use the three-question check (first visit? prior miss? no card?). Call every two-yes stop the day before.
- Backfill: keep short-notice names by zone and day. When a mid-route stop cancels, first try neighbors of the adjacent stops, then pull later stops forward and add an end-of-day stop near home. MoeGo's waitlist ranks mobile candidates by drive time ([MoeGo help](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist)). Target 10-25% fill.
- Multi-pet households are both the best stops and the costliest misses. Take a deposit for any stop over about $200.

**Worked numbers.** One van, 110 stops, $115. From 6% to 2.5%: 3.85 stops x $115 = $443 a month, plus about $15 of fuel and wear at $4 a miss. Roughly $5,500 a year of revenue per van, about $5,200 kept before paying yourself.

## Home-based solo groomer

**Where the money leaks.** Small days. With four dogs a day, one miss is a quarter of the day, and there is no front desk to chase confirmations. The social side is harder too: clients are often neighbors and friends, and charging a fee feels personal.

**Setup that fits.**
- Let the software be the bad guy. A policy accepted in the online booking flow and a card captured there means you never have the awkward conversation; the system "requires" it. Low-cost options that include card capture or deposits: DaySmart Pet Basic at $29 a month lists online deposits; Square needs the $49 Plus plan for no-show fees; Vagaro reportedly needs the $30 plan plus the $10 Online Shopping Cart (US prices not verified, its page opened in Canadian dollars; [tools-and-vendors.md](./tools-and-vendors.md), prices Dec 2026).
- Reminders: two texts are enough: a 72-hour confirm request and a morning-of note. Send the second ask yourself, from your own number, to anyone unconfirmed; from a solo groomer a personal text is natural and effective.
- Deposit for new clients, always. A solo groomer cannot absorb a stranger's no-show, and first visits are the longest appointments.
- Scoring: the three-question check on Sunday evening takes five minutes.
- Backfill: a group of 10-15 nearby regulars who like short-notice slots and agreed to marketing texts. A text to three of them usually does it.
- Zoning: confirm your home-occupation rules allow the client traffic you have; unrelated to no-shows but often discovered at the same time as formalizing policies. Check locally.

**Worked numbers.** 80 appointments a month at $75. From 8% to 3%: 4 appointments x $75 = $300 a month, $3,600 a year of revenue (about $3,400 kept before paying yourself), for a one-time afternoon of setup.

## Multi-location (3+ sites) and franchises

**Where the money leaks.** Variation. One location runs at 3%, another at 11%, and nobody knows because each manager counts differently. Policies drift: one site waives every fee, another charges regulars and loses them.

**Setup that fits.**
- One definition of no-show, late cancel and failed slot across all sites, and one policy document. Publish it centrally.
- One dashboard: failed-slot rate, confirmation rate, backfill rate and fees waived, by location and by groomer, monthly. MoeGo's enterprise tier lists BI and multi-location reporting ([MoeGo pricing](https://www.moego.pet/pricing)); otherwise export each location, remove client names and contact details, and combine in a spreadsheet or have an LLM do it (prompt 8 in [prompts-and-templates.md](./prompts-and-templates.md)).
- Scoring at scale is where data finally becomes adequate. With several thousand appointments a month you can tune weights per location and test them properly. This is also the one segment where asking your vendor for an API or data feed to automate the weekly score is worth it ([`../../data-and-integrations/`](../../data-and-integrations/)).
- Central confirmation calls: a shared front desk, or an AI voice agent (only for clients who agreed to automated calls, it says first that it is an AI and, if so, that the call is recorded, and it sends a hurt or ill pet to a vet with no new date), calling unconfirmed medium- and high-risk appointments across all sites ([`../ai-receptionist-and-phone/`](../ai-receptionist-and-phone/), [`../ai-multi-location-and-franchise-ops/`](../ai-multi-location-and-franchise-ops/)).
- Cross-location backfill: offer an opening at a nearby sister location to waitlisted clients who agreed to marketing texts.
- Compliance: locations in different states face different texting-hour and fee rules; set central defaults to the strictest (reminders 9 am-7 pm local, marketing texts 10 am-7 pm Monday to Saturday and off legal holidays, fee 50% of the service and never the full price, no fee or kept deposit in Quebec) and have counsel review once.
- A/B test wording. With volume, you can split reminder versions by location for a month and read a real difference, which a single shop cannot.

**Worked numbers.** Six locations, 2,400 appointments a month, $85 ticket. Bringing the three worst sites from 10% to the group's best-site 5% on their 1,200 appointments recovers 60 appointments, about $5,100 a month or $61,000 a year of revenue, before backfill. With commission groomers the group keeps about $26,000 of it.

## By stage

- **Launching / filling the book.** Go light: card on file, no deposit, friendly reminders. You need bookings more than protection, and empty slots are not yet scarce. Start recording statuses correctly from day one so you have data later.
- **Book is full.** Every miss displaces a paying client. Add deposits for new clients and peaks, run the backfill routine, start scoring.
- **Scaling.** Standardize, dashboard, automate.

## How a groomer makes money with this

1. Find your column in the table at the top and implement the "biggest lever" first.
2. Salon: assign the daily unconfirmed check to a named person and start the short-notice list.
3. Mobile: ask every client for a card on file and a signed policy this month (no fee until they have accepted it), add the "on my way" text, and collect access instructions.
4. Home-based: move booking online with the policy and card step so the software enforces it; take deposits from all new clients.
5. Multi-location: agree one definition and one policy, build the by-location table, and close the gap between your best and worst site.
