---
title: Prompt starter packs by business type - salon, mobile, home-based solo, multi-location
domain: ai
type: prompt-library
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, setup-prompts.md, revenue-impact.md, fundamentals.md, ../adoption-roadmap/_overview.md, ../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md, ../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/, ../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/, ../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/, ../../02-pet-grooming/pricing/pricing-by-business-type.md, ../../02-pet-grooming/capacity-scheduling/capacity-by-business-type.md, ../../02-pet-grooming/home-based-grooming/pricing-and-positioning.md, ../../02-pet-grooming/mobile-grooming-operations/territory-and-route-density.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompt starter packs by business type

The library holds about 110 prompts. Nobody should start with 110. This file picks the first ten for each kind of grooming business, in the order to run them, and adds a few variants that only make sense for that type. Prompt IDs refer to: SET ([setup-prompts.md](setup-prompts.md)), MKT ([marketing-prompts.md](marketing-prompts.md)), COM ([client-communication-prompts.md](client-communication-prompts.md)), OPS ([operations-prompts.md](operations-prompts.md)), FIN ([finance-and-pricing-prompts.md](finance-and-pricing-prompts.md)), HIR ([hiring-and-training-prompts.md](hiring-and-training-prompts.md)), IMG ([image-and-video-prompts.md](image-and-video-prompts.md)).

**Before any marketing text in these packs** (COM-12, MKT-09, MKT-10, MKT-12): send only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. Check opt-outs, pets that have died and open complaints right before each send.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Which constraint do you have?

Pick the pack by your bottleneck as much as by your business type.

| If this is true | Your constraint | Lead with |
|---|---|---|
| Open slots most weeks | Demand | MKT-09, MKT-10, MKT-05, MKT-01 |
| Booked out 3+ weeks, turning people away | Price and capacity | FIN-01, FIN-04, OPS-07, HIR-01 |
| Inquiries come in but do not book | Conversion | COM-01, COM-02, COM-03, SET-08 |
| Clients come once or drift | Retention | COM-12, COM-10, MKT-09, OPS-12 |
| Too many no-shows | Policy | SET-04, COM-08, COM-07, FIN-13 |

## Home-based solo groomer

Assumed example: 5 dogs a day, 5 days a week, $72 average, about $7,800 a month. No staff. Hands are wet when the phone buzzes; evenings go to admin. Related: [solo-groomer-hands-busy-problem](../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/).

| Order | Prompt | Why first |
|---|---|---|
| 1 | SET-01 by voice | 15 minutes; everything else depends on it |
| 2 | COM-01 with safety answers set to NO (no times offered), saved as a canned reply | Answer inquiries in a minute between dogs |
| 3 | COM-06 reminders | Usually already in your software; fix the wording |
| 4 | FIN-01 price per hour | Most solo groomers underprice large and curly coats |
| 5 | FIN-04 price increase model | A full book is the signal to raise |
| 6 | COM-12 rebook nudge, opted-in clients | Keeps the 6-week cycle without a front desk |
| 7 | SET-04 + COM-08 | Deposit policy you will actually enforce |
| 8 | MKT-05 review request | Reviews are your only marketing budget |
| 9 | COM-04 decline a bad fit | Protects your body and your day |
| 10 | IMG-01 shot list | Two minutes per dog, enough content |

Skip for now: paid-ad prompts (MKT-16, MKT-17), most of HIR, OPS-08 unless booked out.

Solo-only variant, an auto-reply for when your hands are busy:

```
Write an auto-reply text for when I cannot answer because I am grooming. It should say I am a one-person business with a dog on the table, when I check messages ([TIMES]), that they can see prices at [LINK], and ask for the dog's breed, weight, age, last groom date, any bites or health problems, and whether vaccines are current, so I can quote and offer a time when I reply. Include this line: "If your pet is hurt or unwell, call your vet or an emergency vet now, then call me." Warm, under 500 characters, in my VOICE. This is a reply to their message, so no promotional content.
```

## Mobile and house-call groomer

Assumed example: one van, 6 dogs a day, $110 average, 5 days, about $14,300 a month. Drive time and no-shows at the door are the profit leaks; one door no-show costs the $110 ticket with the fuel already spent. Related: [mobile-groomer-lead-conversion](../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/).

| Order | Prompt | Why first |
|---|---|---|
| 1 | SET-01, with service-area ZIPs and zone days | The profile must know where you do not go |
| 2 | OPS-09 mobile day planner | Zone days cut drive time; verify legs in a maps app |
| 3 | COM-01 with the mobile variant below | Quote and qualify the address in one message |
| 4 | COM-05 confirmation | Arrival window, parking, water and power needs |
| 5 | FIN-13 + COM-08 | Deposits matter most when you drive to the no-show |
| 6 | FIN-02 target hourly rate | Include fuel, generator, van payment, maintenance |
| 7 | COM-12 rebook nudge, opted-in clients | Standing route clients are the business |
| 8 | MKT-15 neighbourhood post | Density: more stops on the same street |
| 9 | MKT-12 referral copy | Neighbour referrals build route density |
| 10 | FIN-16 | Before a second van |

Mobile-only variants:

```
Add to my inquiry reply: confirm their address is inside my service area ([ZIP LIST]) and which day I am in their zone ([ZONE DAYS]). If they are outside the area, say so kindly and offer [NEAREST ALTERNATIVE OR WAITLIST]. Mention what I need at the home: a place to park within [X] feet of the door, and [POWER/WATER NEEDS OR "nothing, the van is self-contained"]. Do not give a time: keep the questions about bites, health, age and vaccines, and the line telling owners of a hurt or unwell pet to call their vet now.
```

```
Write a "neighbour" text for clients on [STREET/NEIGHBOURHOOD] who agreed in writing to marketing texts. Start with [BUSINESS NAME]. I am on their street every [DAY]; if a neighbour books on the same day, [REWARD FOR BOTH]. Under 250 characters, with "Reply STOP to opt out".
```

## Independent salon (2-5 groomers)

Assumed example: 3 groomers, 1 bather, a part-time receptionist, about $35,000 a month, $78 average ticket, roughly 450 grooms a month. Leaks: missed calls, uneven rebooking between groomers, empty weekday slots, staff turnover.

| Order | Prompt | Why first |
|---|---|---|
| 1 | SET-01 to SET-08 in full | Several people will use the outputs; consistency matters |
| 2 | OPS-12 + MKT-09 | Win-back to opted-in lapsed clients is the fastest money |
| 3 | MKT-05 automated, same public link to every client | Review volume helps map ranking. Test by rating yourself low: if the tool then hides the link, send the plain link yourself |
| 4 | OPS-07 capacity gaps + MKT-10 | Fill recurring weekday holes |
| 5 | HIR-11 rebook and add-on huddle | Moves two numbers across 450 grooms |
| 6 | COM-09, COM-14 saved as scripts | Same answer from every staff member |
| 7 | FIN-01, FIN-07 | Reprice under-earning services and add-ons |
| 8 | OPS-01 x 10 SOPs + HIR-09 | Training material for the next hire |
| 9 | OPS-14 weekly review | Ten minutes every Monday |
| 10 | OPS-13 knowledge sheet | Before buying an AI receptionist |

Salon-only variant, comparing groomers fairly:

```
Here are last month's numbers by groomer: dogs groomed, revenue, average ticket, rebook rate, add-on rate, redo or complaint count, and mix of dog sizes. Show where the differences are real and where they are explained by dog mix or hours worked. Tell me one thing each groomer does best that the others could learn, and suggest how to share it at a team meeting without making it a ranking.

DATA (first names only): [PASTE]
```

## Multi-location and franchise

Assumed example: 4 locations, 14 groomers, about $160,000 a month. The problem shifts from "write it" to "everyone says the same true thing, with local detail". Related: [ai-multi-location-and-franchise-ops](../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).

| Order | Prompt | Why first |
|---|---|---|
| 1 | One brand PROFILE + a short LOCAL sheet per site (SET-10) | Prevents four versions of the policy |
| 2 | SET-07 guardrails, shared | Managers will prompt; the rules must travel with them |
| 3 | MKT-01 per location | Unique description and services per profile, not copies |
| 4 | MKT-06, MKT-07 with an escalation rule | Review replies at volume, negative ones to the owner |
| 5 | OPS-14 per location + the roll-up below | Same eight numbers everywhere |
| 6 | HIR-01, HIR-02, HIR-04 | One scorecard and working test across sites |
| 7 | HIR-08, HIR-09 | Standard onboarding |
| 8 | FIN-03 with a location price tier | Matrix by market |
| 9 | MKT-09 by location, opted-in clients | Win-back with the right address and groomer |
| 10 | OPS-16 | Vendor decisions are bigger at this size |

Multi-location variants:

```
Here are the weekly numbers for each of my locations: grooms, revenue, average ticket, new clients, rebook rate, no-shows, add-on rate, open slots, staff hours. Rank locations on each measure, identify the one metric per location furthest from the group median, and suggest what the weakest could copy from the strongest. Show the working. Flag differences that are probably explained by location size or opening hours.

DATA: [PASTE]
```

```
Adapt this brand-level post for each location. Keep the offer and facts identical. Change only: neighbourhood name, a local landmark or event from each LOCAL sheet, the booking link, and the manager's first name. Tell me if any location's LOCAL sheet lacks what you need.

POST: [PASTE]   LOCAL SHEETS: [PASTE]
```

At this size, shared prompts belong in a team workspace with the standing instructions locked, and staff need a written rule on what client data may be pasted; see [privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md).

## First 30 days, any type

| Week | Do | Time |
|---|---|---|
| 1 | Setup (SET-01 to SET-04, SET-06). Save five client templates from your pack | 2 hours |
| 2 | Run the money prompt for your constraint (win-back to opted-in clients, price-per-hour, or deposit policy) and act on it. Give 30 to 60 days' notice of a new price or fee; a new kind of fee also needs written agreement | 2 hours |
| 3 | Review request live for every client; photo routine started | 1 hour |
| 4 | OPS-14 weekly review; decide what to automate next ([adoption-roadmap](../adoption-roadmap/_overview.md)) | 30 minutes |

Trade background worth pasting into your profile: [home-based pricing and positioning](../../02-pet-grooming/home-based-grooming/pricing-and-positioning.md) and, for vans, [territory and route density](../../02-pet-grooming/mobile-grooming-operations/territory-and-route-density.md).

## How a groomer makes money with this

| Business | First three prompts to act on | First-year value (unsourced estimates; assumptions in [revenue-impact.md](revenue-impact.md)) |
|---|---|---|
| Home-based solo | FIN-01, SET-04 with COM-08; add COM-12 only if you have open slots | $4,100-$6,900 kept, mostly from pricing |
| Mobile | OPS-09, FIN-13 with COM-08, COM-12 | $8,800-$14,600 kept, before paying yourself, from drive time and no-shows |
| Salon, 3 groomers | OPS-12 with MKT-09, HIR-11, OPS-07 | $7,700-$12,800 kept after commission and supplies, with open slots; $4,050 of it is the add-on offer (COM-11) |
| Multi-location | The salon list times locations, plus HIR prompts | Scales with sites; consistency is the gain |

- Choose by constraint. A booked-out groomer running win-back prompts is working on the wrong problem; a half-empty one running pricing models is too.
- Ten prompts used weekly beat a hundred saved.
- Most packs end with a prompt that prepares the next step (OPS-13, FIN-16, OPS-16) so that when you buy software or hire, you do it with your facts written down.
