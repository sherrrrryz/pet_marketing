---
title: Package and tier design for grooming add-ons
domain: pet-grooming
type: add-ons-upsells
angle: package-and-tier-design
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [add-on-catalog-with-margins.md, attach-rate-benchmarks-and-targets.md, check-in-upsell-scripts.md, ../service-menu/menu-architecture.md, ../pricing/fundamentals-pricing-models.md, ../recurring-revenue-programs/, ../../01-marketing/]
sourcing: mixed
last_updated: 2026-12-24
---

# Package and tier design

A list of twelve add-ons makes the client do the work. A package makes one decision out of several, and a three-tier menu is meant to make the middle option look normal. This file covers bundles built from the items in [`add-on-catalog-with-margins.md`](add-on-catalog-with-margins.md). Whole-groom tier names, prices and step size are set in [`../service-menu/menu-architecture.md`](../service-menu/menu-architecture.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What the chains do

- **Petco** sells themed packages at $25 to $40 on top of any bath or groom (list in [`add-on-catalog-with-margins.md`](add-on-catalog-with-margins.md)). Most are named for the problem they solve (shedding, fleas, irritated skin), not for their ingredients.
- **PetSmart** keeps prices behind a sign-in. A search excerpt of an old promotion showed a nail ladder: trim and grind $17, with teeth $21, touch-up package $25 ([PetSmart](https://services.petsmart.com/grooming/303)) (search excerpt, page not opened). The idea is useful even if the prices are stale: a $4 step makes teeth an easy yes.
- **Pet Supplies Plus** lists upgrade packages at $15 to $30 beside single add-ons at $5 to $19.50 ([PangoVet, January 2026](https://info.pangovet.com/pet-health-wellness/dogs/pet-supplies-plus-grooming-prices)).
- **Scenthound** builds the step into membership: $39 a month, or $49 with nail grind and virtual vet access ([Community Impact, sponsored, 2024](https://communityimpact.com/sponsored/scenthound-provides-affordable-routine-hygiene-and-wellness-care-for-happy-healthy-dogs-in-round-rock/)).

## Two structures that work

### Structure A: three tiers of the whole groom

Dr. Cliff Faver recommends three package levels, quoting a range such as $65 to $105 when a client asks for a price, and building the tiers on economy, routine and luxury product lines. He reports that most clients choose the middle and a minority always take the top, and says he has seen salons convert "as much as" 25 to 30% to higher packages, in the context of the trial upgrade below. He sells grooming products, so treat these as an interested expert's observations. His rule: every tier must still be healthy for the skin, so the bottom tier never skips conditioner ([Groomer to Groomer, December 2023](https://digital.groomertogroomer.com/?p=217361)).

What each step contains, using the small-dog full groom in [`../service-menu/menu-architecture.md`](../service-menu/menu-architecture.md) (prices, product costs and minutes are unsourced estimates):

| | Essential | Signature | Spa |
|---|---|---|---|
| Price | $75 | $90 | $105 |
| Bath, conditioner, haircut, nail clip, ears | Yes | Yes | Yes |
| Nail grind, teeth brushing, coat-matched shampoo | | Yes | Yes |
| Blueberry facial, deep conditioning, paw balm | | | Yes |
| Added product cost | $0 | $1.65 | $3.25 |
| Added minutes | 0 | 8 | 17 |
| Added margin per minute | | $1.67 | $1.57 |

Both steps beat the $0.83 per minute of a 90-minute $75 groom used in the catalog. They also undercut the a la carte prices ($28 and $53), which is the bundle discount.

### Structure B: base price plus two or three problem-named packages

Keep one groom price and offer bundles added on top. This suits salons whose base price is already competitive and who want to keep quoting simple.

| Package | Contents | A la carte total | Package price | Minutes (est.) |
|---|---|---|---|---|
| Fresh Start | Teeth brushing + nail grind | $20 | $16 | 8 |
| Skin and Coat | Upgraded shampoo + conditioning treatment + paw balm | $25 | $20 | 6 |
| Shed Less | De-shed shampoo and conditioner, extended blow-out and brush | by size | $20 / $30 / $40 | 15 to 30 |
| The Works | Fresh Start + Skin and Coat + facial | $53 | $40 | 17 |

Prices are unsourced examples; compare them with Petco's $25 to $40 packages.

## Design rules

1. **Three options, not five.** More choices slow the check-in and push clients back to "just the usual" (unsourced; standard pricing practice, see [`../../01-marketing/`](../../01-marketing/)).
2. **Name the benefit.** "Shed Less" tells the client more than "Package 2". The client should be able to see, feel or smell the result, which is Faver's test for whether an add-on has value.
3. **Bundle discount of 15 to 25% off a la carte for Structure B** (unsourced estimate). Use it for one-off bundles of extras, never on the groom itself. If the groomer earns commission on them, work out what the shop keeps first. A client on a plan gets 5% off in total at most where groomers earn commission, 10% if you groom yourself and have empty slots, and nothing when you are full. Always show the a la carte total next to the package price.
4. **Put one high-margin fast item in every package.** Paw balm, teeth brushing or upgraded shampoo lifts the package's margin per minute and offsets the slow item.
5. **Never bundle de-shed at a flat price.** Tier it by size or quote it by time. A flat $25 de-shed that takes an hour on a Newfoundland earns about $0.38 a minute, under half the base groom.
6. **Step size:** 15 to 25% of the base price, as set in menu-architecture. Faver's example upgrade was $20 on an $85 groom, about 24%.
7. **Do not strip the base to create add-ons.** Advertising a $35 groom and adding nail trim, brush-out, bow and cologne to reach $85 at the door is the pattern Faver warns produces angry clients. If nails and ears were included yesterday, they stay included.
8. **Price packages in the booking system as packages,** so reports show package attach rate and clients can select them online. Gingr and MoeGo both support add-ons that clients choose while booking, and MoeGo can limit which add-ons appear for which base service ([Gingr](https://www.gingrapp.com/blog/a-guide-to-managing-add-ons-at-your-dog-grooming-business), [MoeGo](https://www.moego.pet/blog/upsell-with-add-ons)).

## The trial upgrade

Faver's method for moving clients up: offer the next package once at the client's usual price for a special occasion, in return for feedback. The product cost to the salon is $1 to $2. His view is that clients who feel and smell the difference tend to keep the higher tier; count your own. Script in [`check-in-upsell-scripts.md`](check-in-upsell-scripts.md).

## Tiers inside memberships and prepaid plans

A membership tier is a package the client buys every month. Use the same contents: the base plan includes nail clip, the higher plan includes grind, teeth and an upgraded shampoo for $10 to $15 more per visit. Plan design is covered in [`../recurring-revenue-programs/`](../recurring-revenue-programs/).

## All-inclusive pricing as the end state

Mary Oquendo argues that a salon that sells upgrades well may eventually fold them into one all-inclusive price, which simplifies operations ([Groomer to Groomer, October 2024](https://digital.groomertogroomer.com/issue/october-2024/overcoming-your-upselling-fears-for-increased-profits/)). A practical trigger: when over 60% of clients take the middle tier (unsourced threshold), make the middle tier the base, raise the base price by most of the step, and design a new top tier. **Before you do:** give existing clients 30 to 60 days' notice. Count only the extra money from clients on the lowest tier, because the rest already pay for the upgrade, and subtract the added minutes and any clients who leave. See [`../pricing/price-increase-playbook.md`](../pricing/price-increase-playbook.md).

## How a groomer makes money with this

1. Choose Structure A if clients often ask "how much for a groom?" by phone; choose Structure B if your base price is well known locally.
2. Build the tiers from five catalog items, compute added minutes and added margin per minute, and adjust until every step earns clearly more per added minute than your base groom.
3. Print one card with the three options and the a la carte totals. Train staff to quote the range, then recommend the middle.
4. Run a four-week trial-upgrade offer to your 30 best clients and count how many stay on the higher tier.
5. Review the mix quarterly. If the middle tier passes 60%, consider folding it into the base price, with 30 to 60 days' notice.
