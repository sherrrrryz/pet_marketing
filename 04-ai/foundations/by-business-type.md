---
title: AI foundations by business type - salon, mobile, home-based, multi-location
domain: ai
type: foundations
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, playbook.md, model-families-and-assistants.md, revenue-impact.md, context-and-memory.md, ../adoption-roadmap/_overview.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md, ../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../ai-x-pet-grooming/ai-staff-training-and-sops/_overview.md, ../../02-pet-grooming/capacity-scheduling/_overview.md, ../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../02-pet-grooming/no-shows-deposits/by-business-type.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# AI foundations by business type

The basics are the same for everyone. What differs is the bottleneck. AI pays when it is pointed at the thing actually limiting revenue, and that is different for a van, a garage salon, a storefront and a five-location group. This file gives each type its bottleneck, a minimum stack, the first three uses, what to skip, and a dollar example.

Dollar figures are worked examples under stated assumptions (unsourced estimates). Tool price ranges are as of Dec 2026 and sourced in [model-families-and-assistants.md](model-families-and-assistants.md) and [ai-in-plain-english.md](ai-in-plain-english.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Summary

| | Home-based solo | Mobile / house-call | Independent salon (2-5 groomers) | Multi-location / franchise |
|---|---|---|---|---|
| Real bottleneck | Owner's hands and hours | Drive time and missed calls while grooming | Front desk load, no-shows, uneven groomer books | Consistency across sites; visibility of numbers |
| Where AI helps most | Admin and client messages; price-increase communication | Call/text capture, pickup notes, route and rebooking | Phone overflow, rebooking, reviews, staff training | Shared knowledge base, reporting, templated marketing, QA of client communication |
| Minimum stack | One assistant (free or $20) | One assistant + missed-call capture | Team seats + phone overflow + booking software AI features | Business/team plan + connectors + per-site phone handling |
| Monthly AI spend, rough | $0-$20 | $20-$220 | $150-$400 | $100-$300 per location plus central seats |
| Skip for now | Phone agents, automations, ads AI | Website chatbots, image generation | Custom-built agents | Fully autonomous anything in client communication |

## Home-based solo

**Profile assumed:** 5 dogs a day, 4.5 days a week, $70 average ticket, about $6,800 a month. Usually booked 2-4 weeks out. No staff.

**Bottleneck:** hours. There is no more capacity to sell, so lead generation is not the prize. The prizes are (1) admin time, (2) price, (3) not losing the regulars.

**First three uses**

1. **Price-increase communication.** A full book is the signal to raise prices. Use prompt 3 in [prompting-basics.md](prompting-basics.md). A $5 increase on about 98 grooms a month is $490 a month, about $5,700 a year after card fees if nobody leaves, from a letter that takes 20 minutes, sent 30 to 60 days ahead.
2. **Pickup notes and rebooking by voice** ([playbook.md](playbook.md), day 4). Keeps the six-week cycle tight with no desk time.
3. **Polite declines and waitlist replies.** A saved prompt that turns "I'm full" into a waitlist entry and a referral, instead of an unanswered message.

```text
Draft a reply to a new enquiry. I am fully booked for [n] weeks. Offer the
waitlist (I text when a slot opens), say which sizes/breeds I take, give my
starting price for their dog type from the fact sheet, ask about age, vaccines,
bites and health problems, and keep it under 90 words. If their message mentions
a hurt or ill pet, or a mat circling a leg, tail, ear or neck, or sores, swelling,
a bad smell or maggots, write only "please call your vet now". Friendly, no apology.
```

**Skip:** AI receptionist (your phone volume rarely justifies $50-$200 a month; a voicemail greeting plus text-back is enough, if both say "If your pet is hurt or ill, go to a vet now"), ad tools, anything billed per seat.

**Stay careful about:** home-occupation zoning and licensing questions. Ask the assistant to explain the concepts, then confirm with your city or county.

## Mobile / house-call

**Profile assumed:** one van, 6 dogs a day, 5 days a week, $110 average ticket, about $14,300 a month.

**Bottleneck:** you cannot answer the phone while grooming or driving, and every empty slot costs about $94 (the $110 ticket less fuel, supplies and card fee). See [../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md](../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md).

**First three uses**

1. **Capture the missed enquiry.** Start with missed-call text-back ([../no-code-workflows/missed-call-text-back.md](../no-code-workflows/missed-call-text-back.md)); move to an AI receptionist if call volume supports it ([../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md](../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md)). The assistant's job: send a hurt or ill pet, or one with a tight mat round a leg, tail, ear or neck, to a vet now with no day offered; otherwise confirm service area by ZIP, take dog size, breed, coat condition, age, vaccines, bites and health, and offer the next route day for that area if nothing is flagged. You check the answers.
2. **Voice everything.** Pickup notes, the day's summary, tomorrow's confirmation texts, all dictated between stops.
3. **Route-aware rebooking.** Ask the assistant to group lapsed clients by ZIP so that fill-in texts go to people near stops you already have:

```text
Attached: clients 7+ weeks out who agreed to marketing texts (client ID, first
name, pet name, ZIP; no addresses or phone numbers), and my booked stops for
next week by ZIP. For each day, list the clients in the same ZIP. Ask me which
ZIPs border which; do not guess. Draft one text per client offering that day,
with my business name [name], asking "Any health change or bite since last time?"
and ending "Reply STOP to opt out."
```

Read each text, drop anyone who has opted out, lost the pet or has an open complaint, then send between 10am and 7pm Monday to Saturday, never on a legal holiday. Before you confirm a yes, ask "any change in health, or any bite, since last time?"

A general assistant can cluster by ZIP; it does not replace routing software for drive-time optimization: [../ai-x-pet-grooming/mobile-route-optimization/_overview.md](../ai-x-pet-grooming/mobile-route-optimization/_overview.md).

**Dollar example:** two extra grooms a week from captured calls and ZIP-matched fill-ins = 2 x $94 kept x 50 weeks = $9,400 a year ($11,000 in sales), against roughly $240-$2,600 a year of tools. It needs two open stops a week; a full van gets none of it.

**Skip:** website chat widgets (your leads call or text), AI image tools.

**Stay careful about:** home addresses and gate codes stay in the booking system, not in chat ([privacy-basics.md](privacy-basics.md)).

## Independent salon, 2-5 groomers

**Profile assumed:** 3 groomers, 1 bather, part-time front desk, about $35,000 a month, about 480 grooms a month at a $73 average ticket.

**Bottleneck:** the front desk. Calls go unanswered at drop-off and pickup rush, rebooking is asked inconsistently, review replies lag, and one groomer's book is full while another's has gaps.

**First three uses**

1. **Phone overflow and after-hours.** Count missed calls for a week first. If 15 a week are new-client calls and an AI receptionist or text-back converts 3 at a $75 first visit, that is $225 a week in sales. After groomer pay, supplies and card fees the salon keeps about 43%, roughly $5,000 a year before repeat visits, if the slots are open and those 3 would not have called back.
2. **A shared front-desk workspace** ([context-and-memory.md](context-and-memory.md)) so every staff member drafts messages from the same prices and policies. This is where a team plan earns its cost.
3. **Weekly numbers by groomer** ([playbook.md](playbook.md), day 5): average ticket, add-on rate, rebooking rate per groomer. The spread between your best and worst rebooker is usually the cheapest improvement available. Moving a groomer from 50% to 65% rebooked on 150 grooms a month is about 22 more pre-booked visits, roughly $1,600 a month of more predictable revenue. If one in four of those visits would otherwise have been lost, about $400 of it is new, of which the salon keeps about $175.

**Then:** training workspace for new bathers ([../ai-x-pet-grooming/ai-staff-training-and-sops/_overview.md](../ai-x-pet-grooming/ai-staff-training-and-sops/_overview.md)), no-show reminders and deposits wording ([../../02-pet-grooming/no-shows-deposits/by-business-type.md](../../02-pet-grooming/no-shows-deposits/by-business-type.md)).

**Skip:** building custom agents or paying an agency for a bespoke chatbot before you have used your booking software's built-in AI features. Check those first: [../ai-x-pet-grooming/grooming-software-ai-features/_overview.md](../ai-x-pet-grooming/grooming-software-ai-features/_overview.md).

**Stay careful about:** staff using personal accounts; commission and pay data in chats; an AI phone agent quoting exact prices for doodles.

**Staff rule of thumb:** the receptionist uses AI to draft, never to decide. Fee waivers, complaints and injury conversations go to the owner.

## Multi-location and franchise

**Profile assumed:** 4 locations, about $30,000 a month each, a general manager, a shared booking platform.

**Bottleneck:** the same question gets four different answers. Prices, policies and tone drift between sites; the owner sees numbers monthly instead of weekly; marketing is done four times or not at all.

**First three uses**

1. **One knowledge base, per-site overrides.** A master fact sheet (brand voice, policies, service definitions) plus a one-page sheet per location (hours, prices, staff, parking). Every AI tool, from phone agent to review replies, is configured from these.
2. **Automated weekly scorecard.** Exports from each site into one analysis: revenue, average ticket, rebooking rate, no-show rate, review count and rating, by location and by groomer. The assistant writes the three-line summary for each manager.
3. **Templated local marketing.** One approved campaign, localized per site (neighborhood names, staff names, local openings) in minutes.

**Quality control use:** sample 20 AI-drafted or AI-sent client messages per site per month and score them against the fact sheet. At this scale the question changes from "does AI work?" to "who audits it?".

**Franchise specifics:** franchisees should check the franchise agreement and brand standards before using outside AI tools for client communication or advertising; franchisors should publish an approved-tools list and the master fact sheet. See [../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md](../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).

**Dollar example:** lifting the two weakest sites' rebooking rate by 5 points on 400 grooms a month each = 40 more pre-booked visits a month x $75 = $3,000 a month of firmer bookings. If one in four would otherwise have been lost, that is $750 a month of new revenue, about $320 a month or $3,900 a year kept after groomer pay and supplies, from a report that already exists in the data.

**Skip:** a different AI tool at every location; per-site experiments nobody measures.

**Stay careful about:** state-by-state rules on texting, call recording and AI disclosure if locations span states ([../risks-and-compliance/compliance-checklist.md](../risks-and-compliance/compliance-checklist.md)); admin controls and offboarding on business plans.

## Which stage are you at?

| Stage | Sign | AI priority |
|---|---|---|
| Launching | Under 40% booked | Google profile, review replies, social posts, fast replies to every enquiry |
| Filling the book | 40-85% booked | Missed-call capture, rebooking, lapsed-client texts (opted-in clients only) |
| Full | 85%+ booked, waitlist | Price-increase communication, add-on prompts, waitlist handling, admin time |
| Scaling | Hiring or opening a second site | Training workspace, SOPs, per-groomer numbers, shared knowledge base |

Capacity definitions: [../../02-pet-grooming/capacity-scheduling/_overview.md](../../02-pet-grooming/capacity-scheduling/_overview.md).

## How a groomer makes money with this

1. **Name your bottleneck in one sentence before buying anything.** "I miss calls while grooming" and "I'm full but underpriced" lead to completely different first uses.
2. **Home-based solo:** raise the price, with 30 to 60 days' notice, and use AI to write the notice. About $5,700 a year in the example above for 20 minutes of work.
3. **Mobile:** capture missed enquiries and fill route gaps by ZIP. Two extra grooms a week is about $9,400 a year before paying yourself, if you have the open stops.
4. **Salon:** put AI on phone overflow and measure rebooking by groomer. The two together bring roughly $1,000 to $1,400 a month in new revenue in the example, of which the salon keeps about $450 to $600.
5. **Multi-location:** one fact sheet, one weekly scorecard, one audit routine. The gain is consistency, which shows up as rebooking rate and review rating at the weakest site.
