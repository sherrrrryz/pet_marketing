---
title: AI market research by grooming business type
domain: ai
type: ai-market-research
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, playbook.md, competitor-and-price-scan.md, location-and-demand-analysis.md, revenue-impact-and-metrics.md, ../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/location-benchmarking.md, ../../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../../02-pet-grooming/pricing/pricing-by-business-type.md, ../../../02-pet-grooming/mobile-grooming-operations/territory-and-route-density.md, ../../../02-pet-grooming/home-based-grooming/pricing-and-positioning.md, ../../../02-pet-grooming/unit-economics/franchise-item-19-benchmarks.md, ../../../03-pet-marketing/mobile-route-density-marketing/zone-days.md, ../../../01-marketing/market-research-segmentation/site-and-territory-selection.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# AI market research by business type

The methods are the same for everyone. What differs is which question is worth the owner's time, who counts as a competitor, and how often to look. Time budgets and dollar figures here are my own estimates (unsourced) built on the standard scenarios used across this folder.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Summary

| | Home-based solo | Mobile / house-call | Independent salon | Multi-location / franchise |
|---|---|---|---|---|
| Question that pays most | Am I under-priced? | Which ZIPs, and am I charging enough of a convenience premium? | Which dog classes are under-priced, and why do clients lapse? | Which locations under-perform their market, and where next? |
| Real competitors | Other home groomers, small salons within 10 minutes | Other mobile operators across the whole route; salons only at the margin | Salons and corporate stores in the drive-time ring; mobile for convenience-seekers | Regional chains, corporate salons, strong independents in each market |
| Hours a year | 3-4 | 6-8 | 9-12 | 4-6 per location plus central analysis |
| Tooling | One assistant, a spreadsheet | Same, plus appointment export by ZIP | Same, plus survey form | Assistant with data analysis, review and places data feeds, a shared brief template |
| Skip | Surveys, demand sizing (unless moving) | Synthetic anything | Automated scraping | Hand collection across all markets |

## Home-based solo (5 dogs a day)

Assumptions: 5 dogs a day, 4 days a week, 48 weeks: 960 grooms a year. At a $70 average ticket, $67,200.

**What to research**

- **Price, once a year.** Home groomers under-price more than any other type, usually anchoring on what they charged when they started or on a sense that "home" must mean cheap (unsourced observation). Scan five or six competitors, including two salons. If you have a waitlist and you are under the salon median, the scan will show it in an hour. Positioning background: [home-based pricing and positioning](../../../02-pet-grooming/home-based-grooming/pricing-and-positioning.md).
- **Why clients chose you.** Ask at check-in for a month and have AI summarize the 20 answers. For a solo groomer this is the entire positioning study.

**What to skip**

- Formal surveys. You talk to every client; with 120-150 regulars, conversation is the survey.
- Demand sizing. You need about 120 dogs on an 8-visit cycle. Most towns and suburbs have that many. The exception is before moving house or converting a garage: then run zoning research ([zoning, HOA and permits](../../../02-pet-grooming/home-based-grooming/zoning-hoa-and-permits.md)) through a deep-research brief and confirm with the city.

**Math.** A $5 increase found by the scan: 960 x $5 = $4,800 a year if nobody leaves. With 3% loss and no replacement: 931 x $75 = $69,825, up $2,625, for 29 fewer grooms. With a waitlist the lost slots refill and the gain is the full $4,800. Research cost: three hours.

**Where AI is not worth it:** a full book, a waitlist and prices at or above local salons. Do the annual scan and stop.

## Mobile and house-call (6 dogs a day at $110)

Assumptions: $110 x 6 dogs x 5 days x 48 weeks = $158,400 a year, 1,440 grooms.

**What to research**

- **Route geography from your own data, twice a year.** Appointment export by ZIP, with the prompt in [location-and-demand-analysis.md](location-and-demand-analysis.md). The output is a decision on zone days, a drop list and a target list. See [zone-days.md](../../../03-pet-marketing/mobile-route-density-marketing/zone-days.md) and [territory and route density](../../../02-pet-grooming/mobile-grooming-operations/territory-and-route-density.md).
- **The mobile premium.** Scan other mobile operators across your whole territory, plus the three best salons, for the same reference dogs. What you want to know is the gap between mobile and salon in your market. If salons charge $85 for dog B and mobile operators $125-$140, your $110 is under-claiming the convenience.
- **Why people went mobile, and why they left.** New mobile clients switched from somewhere; ask what pushed them. That sentence is your ad.
- **Local rules** before expanding into a new town: parking, water discharge, business licence per municipality. Deep research finds the ordinances; a phone call confirms. See [mobile-specific rules](../../../02-pet-grooming/licensing-regulation/mobile-specific-rules.md).

**What to skip:** client surveys beyond a single question by text; competitor review scraping; anything synthetic.

**Math.** An $8 increase: 1,440 x $8 = $11,520 a year if lost slots refill from the waitlist; $6,400 if 3% leave and are not replaced (1,397 x $118 = $164,846). One extra dog two days a week from tighter routing: 2 x $110 x 48 = $10,560 of revenue, about $9,000 after fuel and supplies. Research cost: about seven hours a year.

## Independent salon (3 groomers, about $35k a month)

Assumptions: 450 grooms a month, $78 average ticket, 400 active clients.

This is the type the folder's main playbook is written for. Run the full sprint in [playbook.md](playbook.md).

**Emphasis**

- **Price by dog class**, not across the board. Salons carry the widest mix, so some classes drift under market while others sit at it. The worked scan in [competitor-and-price-scan.md](competitor-and-price-scan.md) adds about $1,760 a month of revenue after client loss, about $830 of it kept after commission.
- **Lapsed-client calls.** With 400 clients and three groomers, nobody notices who stopped coming. Ten calls a year find the pattern. Leave out anyone who asked for no contact, open complaints and pets that have died.
- **Groomer-level review mining.** Ask the assistant which staff names appear in praise and in complaints. It informs scheduling, training and who gets the nervous dogs. Handle with care: reviews are small samples, and one bad review is not a performance record.
- **Capacity signals.** If research shows demand you cannot serve (three-week waits, Saturday complaints), the answer may be hours or hiring, not marketing. See [02-pet-grooming capacity-scheduling](../../../02-pet-grooming/capacity-scheduling/).

**What to skip:** automated price monitoring; deep research unless a lease, expansion or major equipment decision is pending.

## Multi-location and franchise

Here research becomes a system, and automation starts to pay.

**What changes**

- **Same template, every location.** One price-scan sheet format, the same five reference dogs, one brief per location ([prompts-and-templates.md](prompts-and-templates.md), template 7). Without a common format you cannot compare.
- **Price position index per location:** your price divided by local median, per dog class. A chain with one price list across markets will be 15% under in one suburb and over in another. The fix is zone pricing, not a chain-wide increase. Pricing models: [pricing-by-business-type.md](../../../02-pet-grooming/pricing/pricing-by-business-type.md).
- **Penetration per location:** active dogs divided by estimated groomed dogs in the catchment (formula in [location-and-demand-analysis.md](location-and-demand-analysis.md)). This separates "weak location in a strong market" from "fine location in a thin market", which need opposite responses.
- **Review themes by location**, monthly, from an automated feed. At 10 locations and 30+ competitors, hand collection stops being sensible. Data tools and their terms-of-service cautions are covered in [competitor-and-price-scan.md](competitor-and-price-scan.md); packaged options in [06-skills](../../../06-skills/research-and-competitive-intelligence/comparison.md); benchmarking across your own units in [location-benchmarking.md](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/location-benchmarking.md).
- **Site selection.** For each candidate site: catchment demand (low and high), competitor count and wait times, cannibalization from existing units, break-even share. An assistant with data analysis can run the formula across 20 candidate ZIPs from one Census download in minutes. A person still has to visit the top three.

**Prospective franchisees.** Use deep research to compare Item 19 disclosures across brands, and verify every figure in the FDD itself. Benchmarks: [franchise-item-19-benchmarks.md](../../../02-pet-grooming/unit-economics/franchise-item-19-benchmarks.md). Remember the franchisor's territory analysis is a sales document; run your own demand numbers.

**Franchisees inside a system.** Check what the franchise agreement allows before changing prices or collecting client data outside approved tools. Local price scans are still yours to run and are strong evidence when asking the franchisor for a regional price exception.

**Math, illustrative.** Eight locations averaging $40,000 a month. Scans find three locations 10% under local median on two classes that make up 35% of volume. Bringing those to median: 3 x $40,000 x 35% x 10% = $4,200 a month, about $50,000 a year of revenue before any client loss. With commission groomers, about half of that is kept. Research cost: perhaps 40 hours of a manager's time and under $100 a month in data tools.

## By stage

| Stage | Research priority |
|---|---|
| Before launch | Demand sizing, zoning and licensing research, price scan to set opening prices, mystery-shop competitors' booking experience |
| Filling the book | Why new clients chose you (intake question), which ZIPs respond, review comparison for positioning |
| Full book | Price scan, then raise. Little else is needed |
| Scaling (second groomer, van or site) | Lapsed-client reasons, capacity signals, demand sizing for the new catchment |

## How a groomer makes money with this

- Home-based: one 90-minute price scan a year (about three hours with the decision and the client notice). If you have a waitlist and sit under the salon median, raise $5 and expect $2,600-$4,800 a year.
- Mobile: rank ZIPs from your own appointment data twice a year and scan the mobile-versus-salon price gap. An $8 raise and one extra dog two days a week together approach $17,000-$22,000 a year of revenue in the example ($16,000-$20,000 after per-dog costs).
- Salon: run the full sprint; price by dog class and call ten lapsed clients.
- Multi-location: standardize the scan and compute price position and penetration per location. Fix the locations that are under their local market before touching the ones that are not.
- Everyone: match research hours to the size of the decision. Three hours for a solo groomer, not thirty.
