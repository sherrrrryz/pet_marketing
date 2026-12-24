---
title: Marketing Automation and CRM — By Business Type
domain: marketing
type: marketing-automation-crm
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./automation-map.md, ./data-hygiene-and-fields.md, ./booking-software-as-crm.md, ./lead-pipeline.md, ./tools-and-vendors.md, ../email-sms-marketing/by-business-type.md, ../booking-funnel/by-business-type.md, ../retention-loyalty-memberships/by-business-type.md, ../lapsed-customer-reactivation/by-business-type.md, ../franchise-multi-location-marketing/marketing-ops-and-governance.md, ../../02-pet-grooming/capacity-scheduling/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# By Business Type

The same database and the same map of automations, weighted differently. For each type: what is distinctive, which fields matter most, which map rows to prioritize, the usual stack and the usual failure. Row IDs refer to the [automation map](./automation-map.md); figures are unsourced estimates unless linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Independent salon (2-6 groomers, front desk or shared phone)

**Distinctive:** several people touch the data; the phone rings while everyone is grooming; clients are attached to a specific groomer.

| Item | Detail |
|---|---|
| Critical fields | `preferred_groomer`, `target_interval_weeks`, `acquisition_source`, `no_show_count` |
| Priority rows | B5/B6 (reminders, unconfirmed), R1 (rebook), L1/L3/L4 (missed calls and follow-up), P1/P3 (reviews with complaint pause) |
| Type-specific automation | Groomer-leaving protocol: the day a groomer gives notice, filter clients by `preferred_groomer`, and call the A-tier ones personally before any announcement. This is a task list, not a blast |
| Stack | Platform tier with rebook and review automation; shared lead sheet; web form recipe |
| Usual failure | Three people entering data three ways. Fix with pick lists and one laminated entry-rules card ([data hygiene](./data-hygiene-and-fields.md)) |
| Permissions | Export restricted to owner; groomers see pet notes and their own book |

## Mobile / house-call

**Distinctive:** capacity is 5-7 dogs a day per van (unsourced estimate) and geography decides profitability; the groomer is driving or grooming, so nobody answers anything; a cancellation costs drive time as well as the slot.

| Item | Detail |
|---|---|
| Critical fields | `address`, `route_zone`, parking/access notes, `preferred_days`, `flexible_short_notice` |
| Priority rows | V1 (on-my-way / ETA), B5 with a firm confirmation rule, B4 (card on file), L1 (text-back is the only receptionist), C1 (zone-matched openings) |
| Type-specific automation | **Zone-based rebooking:** R1 offers the client the days you are already in their zone, not any day. **Zone-filtered gap fill:** when a stop cancels, text only flexible clients in the same zone who ticked marketing texts, inside texting hours |
| Lead pipeline twist | Add a first question, "What's your ZIP?", and the lost reason "outside zone". Keep an out-of-zone list; when it reaches roughly a day's worth of dogs in one area, that is a new route day |
| Stack | Mobile-oriented platform with routing; everything from the phone |
| Usual failure | Booking anyone anywhere. The CRM should make zone visible at the moment of quoting |

Routing and day-building themselves are operations: [../../02-pet-grooming/capacity-scheduling/](../../02-pet-grooming/capacity-scheduling/).

## Home-based solo

**Distinctive:** 100-250 active clients, no staff, limited hours, often zoning or HOA limits on traffic; the owner *is* the CRM and knows every dog. The risk is not complexity but that everything lives in one person's head and phone.

| Item | Detail |
|---|---|
| Critical fields | Mobile, consent, interval. That is nearly enough |
| Priority rows | B1/B5 (so you stop texting reminders by hand at night), R1, P1, L1 |
| What to skip | Value tiers, lead CRM, Zapier. A paper inquiry log and a Monday list do the job |
| Type-specific concern | The business phone is the personal phone. Use a separate business number so client texts, opt-outs and the registered sender identity are not tied to a personal line ([10DLC](../email-sms-marketing/deliverability-and-10dlc.md)) |
| Stack | Entry-tier grooming platform or Square Free; $0-$79/mo |
| Usual failure | No export, ever. If the phone is lost or the app account is locked, the business is gone. Monthly export, two places |
| When full | Turn acquisition rows off; keep a waitlist; use the list to raise prices ([price-increase-playbook](../offers-pricing-psychology/price-increase-playbook.md)) |

## Multi-location and franchise

**Distinctive:** the database is shared, the brand voice must be consistent, and nobody at head office knows the dogs. Governance matters more than features.

| Item | Detail |
|---|---|
| Critical fields | `home_location`, one global client ID, consent stored centrally, `acquisition_source` with the same pick list everywhere |
| Priority rows | All core rows, templated centrally with location merge fields; H1 across every tool; H5 digest per location |
| Type-specific rules | One client record across locations, never one per shop. Messages come from the client's home location's name and number. Opt-out at one location applies to all. So does the [pet-has-died stop](./automation-map.md#hard-stop-when-a-pet-has-died). Send times follow the client's time zone, not head office's. Local managers may trigger C1 (openings) but not edit flows |
| Roles | A named owner of the automation inventory; change log for templates; quarterly audit of each location's Tier 1 completeness |
| Stack | Enterprise or multi-location tier; email platform; paid automation tier; API access where reporting needs it (MoeGo lists API on Enterprise; Gingr and PetLinx publish per-location or enterprise pricing; see [vendor file](./booking-software-as-crm.md)) |
| Reporting | Rebook rate, due-not-booked and inquiry-to-booked by location on one page; ranking the locations is the cheapest management tool there is |
| Privacy | More likely than a single shop to approach state privacy-law thresholds; check [privacy-laws-by-state](../legal-compliance/privacy-laws-by-state.md) |
| Usual failure | Each location "fixing" templates locally; within a year nobody knows what is being sent. See [marketing-ops-and-governance](../franchise-multi-location-marketing/marketing-ops-and-governance.md) |

## Side-by-side

| | Home-based | Mobile | Salon | Multi-location |
|---|---|---|---|---|
| Active clients (typical, unsourced) | 100-250 | 150-350 per van | 400-1,200 | 1,000+ per location |
| CRM | Booking tool | Booking tool with routing | Booking tool, higher tier | Booking tool + email platform |
| Lead tracker | Paper | Sheet | Sheet or built-in | Built-in or general CRM |
| Automations live | 4 | 6-8 | 10-15 | 20+, centrally owned |
| Biggest data risk | No backup | Bad addresses / zones | Inconsistent entry | Duplicate clients across locations |
| Biggest automation win | Reminders off the owner's evenings | Zone-matched rebook and gap fill | R1 + lead follow-up | Consistent R1 and review ask everywhere |

## How a groomer makes money with this

- **Salon:** enforce the checkout interval and the lead follow-up; the rebook gain is modeled in [retention](../retention-loyalty-memberships/revenue-impact.md), the follow-up gain in [revenue-impact.md](./revenue-impact.md).
- **Mobile:** add `route_zone` to every client and offer rebooks by zone day. One avoided cross-town drive a day is roughly one extra groom a week (unsourced estimate).
- **Home-based:** automate reminders, the rebook prompt, the review ask and the missed-call reply, export monthly, and stop there. Prompts and review texts go only to clients who agreed to marketing texts. Your leverage is price, not volume.
- **Multi-location:** publish the per-location scorecard. The gap between the best and worst location on rebook rate is the size of the prize.
