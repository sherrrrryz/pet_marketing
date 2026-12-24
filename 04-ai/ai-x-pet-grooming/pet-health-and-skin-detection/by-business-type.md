---
title: Health observation and AI by business type — salon, mobile, home-based, multi-location
domain: ai
type: pet-health-and-skin-detection
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, wellness-check-upsell.md, vet-referral-workflow.md, revenue-impact-and-metrics.md, ../ai-multi-location-and-franchise-ops/_overview.md, ../ai-staff-training-and-sops/_overview.md, ../../../02-pet-grooming/mobile-grooming-operations/_overview.md, ../../../02-pet-grooming/home-based-grooming/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md, ../../../03-pet-marketing/mobile-route-density-marketing/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Health observation and AI by business type

The rule is the same everywhere: observe, describe, document, refer ([groomer-scope-of-practice.md](groomer-scope-of-practice.md)). What changes is who does the check, how the record is made, how the owner is told, and where the money shows up. Dollar figures are illustrative; assumptions are stated in each section and are unsourced estimates unless linked elsewhere in this folder.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Summary

| | Independent salon (3 groomers) | Mobile van (solo) | Home-based solo | Multi-location / franchise |
|---|---|---|---|---|
| Who checks | Bather starts, groomer confirms | The groomer | The groomer | Per SOP; lead groomer signs off orange/red |
| Record method | Voice note at the station; front desk sends | Voice note in the van; send before driving off | Voice note; send at pickup | Structured fields in the software; AI summary |
| Best charging model | Included + optional paid documentation upgrade | Included; supports premium price | Included | Included; membership perk |
| Biggest payoff | Vet partner referrals, add-on attach | Retention on a route, price justification | Word of mouth | Consistency, risk control, brand |
| Biggest risk | Inconsistent wording across staff | Being alone with a red-tier dog | Over-friendly advice to neighbours | One location's bad note becomes the brand's problem |
| AI spend | One assistant seat, about $20/month (unverified — check vendor site) | Same | Free tier may be enough | Software-level; see [ai-multi-location-and-franchise-ops](../ai-multi-location-and-franchise-ops/_overview.md) |

## Independent salon

Assumptions: 3 groomers, about $35,000 a month, about 440 grooms, average ticket $80.

**Workflow**

1. Front desk asks the intake question at check-in: "Anything your vet, an app or a collar has flagged since last time?" and does the 30-second look with the owner present.
2. Bather does points 1-9 of the check during the bath and dry (see [wellness-check-upsell.md](wellness-check-upsell.md)) and marks the body map.
3. Groomer confirms, measures, photographs and records a voice note.
4. Front desk runs the report prompt, reads it, texts it 15 minutes before pickup.
5. Orange and red findings: the groomer, not the desk, calls the owner. For a life-threatening red sign, phone the vet first.

**Division of labour matters.** The bather sees the skin wet; the groomer sees it clipped; the desk has the time to write. The failure mode is three people using three vocabularies. Fix it with the checker prompt and a monthly audit of ten reports ([prompts-and-templates.md](prompts-and-templates.md)).

**Money.** A salon is the only format where the paid documentation upgrade (model B, $12) is practical, because someone is there to offer it. At a 20% attach that is about $1,056 a month of revenue, about $450 kept after groomer pay; see the full sum in [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md). A salon also has the address and volume that make a vet partnership worthwhile for the clinic.

**Do not** tie groomer commission to "findings". Pay add-on commission as you normally do ([staff-incentives-for-add-ons.md](../../../02-pet-grooming/add-ons-upsells/staff-incentives-for-add-ons.md)); a bonus per finding invents findings.

## Mobile van

Assumptions: solo operator, $110 per groom, 6 dogs a day, 22 working days, so 132 grooms and about $14,500 a month.

**What is different**

- **No scale.** Use a soft tape for chest girth and waist, recorded in inches, or a luggage scale and sling for small dogs. A girth trend is a legitimate measurement; do not convert it into a weight guess.
- **The owner is ten metres away.** Orange findings can be shown in person before you continue; the area still waits for the vet. Walk to the door with the dog or a photo; it takes two minutes and removes any later dispute.
- **You are alone.** For a red-tier dog there is no colleague. Keep the nearest emergency clinic for each route day saved in your phone, and the owner's written permission to transport and treat on file before the first groom.
- **Hands are busy.** Voice is the only practical input. Dictate as you work; generate the report while the dryer cools; send before you pull away. See [solo-groomer-hands-busy-problem](../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md).

**Money.** Mobile clients pay a premium for one-to-one attention; a written check with photos is visible proof of it. Do not add a line-item fee; a $110 groom should include it. The gain is retention on a dense route: losing one fortnightly or monthly client leaves a hole that costs driving time to refill. Keeping two extra clients a year who would otherwise lapse is worth roughly 2 x 9 visits x $110 = $1,980 a year of revenue (about $1,700 kept before paying yourself), and the next price increase of $5 a groom across 132 grooms is $660 a month with a concrete reason attached.

**Vet partner.** Pick the clinic nearest the centre of your densest route day. Mobile vets, where they exist locally, are natural partners because you share the same kind of client.

## Home-based solo

Assumptions: 5 dogs a day, 20 working days, $70 a groom, so 100 grooms and $7,000 a month.

**What is different**

- **Your clients are neighbours and friends.** The pull toward casual advice ("oh, that's just allergies, mine gets it too") is strongest here. The rule protects the friendship as much as the business.
- **Lowest tolerance for a dispute.** One refunded groom plus a vet bill can be a week's profit, and a home business often has thinner insurance. Check that your policy actually covers a home-based grooming operation ([limits-by-business-type.md](../../../02-pet-grooming/insurance-liability/limits-by-business-type.md)).
- **Zero budget needed.** A phone, a bathroom scale you step on with a dog under 30 lb (weigh yourself, then both; never lift a heavier dog alone), and a free assistant tier for report formatting.

**Workflow.** Check during brush-out, photo, voice note, text the report at pickup. Skip the paid upgrade. Skip formal vet partnership meetings if that feels like too much; instead, send every observation note in a form the owner can forward, with your name and number on it. Local clinics will learn who you are from the notes.

**Money.** At 100 grooms a month the gain is modest: two retained clients a year (2 x 8 x $70 = $1,120 of revenue a year, about $1,050 kept) and referrals from owners who tell the "my groomer found it" story. That story is the best marketing a home-based groomer gets, and it is only safe to encourage if what you said was an observation.

## Multi-location and franchise

**What is different**

- **Consistency is the product.** Health language must be identical across locations. Put the say/do-not-say table and tier table into the operations manual and the onboarding quiz ([ai-staff-training-and-sops](../ai-staff-training-and-sops/_overview.md)).
- **Structured data, not free text.** Use fixed fields (area, side, size, new/known, tier, owner notified time) so findings can be counted per location. AI then summarizes, it does not author.
- **Central audit.** Run the checker prompt across a weekly sample of sent reports from every location; score locations on "clean report rate". This is a cheap use of an LLM with a clear compliance payoff.
- **State-by-state legal review.** A menu that is fine in one state may not be in another. Dental wording needs particular care in California ([CVMB dental page](https://www.vmb.ca.gov/laws_regs/dental.shtml)). Have counsel review the health-observation clause per state.
- **Vendor temptation.** A chain is the likeliest buyer of a white-labelled "AI pet health scan" pitched as a differentiator. Decline unless counsel and a veterinary advisor sign off; the holding-out and assumed-duty risks in [liability.md](liability.md) scale with every location.
- **Vet relationships at scale.** Some chains sit beside or inside veterinary clinics. Where that exists, a formal handoff (the observation note delivered into the clinic's intake, with the owner's written permission) is the strongest version of this whole system. Where it does not, each location manager owns one partner clinic.

**Money.** Per location the math is the salon math. At the group level, add the avoided cost of incidents: one disputed-condition claim avoided per location per year at $500 each across 10 locations is $5,000, before counting brand damage. Reporting and benchmarking across sites belong in [ai-multi-location-and-franchise-ops](../ai-multi-location-and-franchise-ops/_overview.md).

## Stage notes

| Stage | What to do |
|---|---|
| Launch | Build the habit from dog one; it costs nothing and creates your baseline records |
| Filling the book | Use the photo report as a first-visit differentiator; send every client the same review link, not only the ones whose dog you helped, and never describe a condition in public |
| Raising prices | Bundle the check into the increase with one sentence of explanation |
| Scaling | Move from free-text notes to structured fields and a monthly audit before hiring groomer number three |

## How a groomer makes money with this

- Salon: assign the three roles (bather checks, groomer confirms, desk sends) and trial the $12 documentation upgrade for a month.
- Mobile: buy a soft tape, dictate in the van, show orange findings at the door, and attach the check to your next $5 increase (30 to 60 days' notice).
- Home-based: use a free assistant tier and forwardable notes; protect yourself from casual advice to friends.
- Multi-location: put the fields in the software, audit a weekly sample with the checker prompt, and get per-state review of menu and waiver wording.
- All types: one vet partner per location or route day.
