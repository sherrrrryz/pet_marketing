---
title: Tracking and Attribution by Business Type
domain: marketing
type: marketing-analytics-attribution
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [tracking-stack-setup.md, kpi-dashboard.md, call-and-booking-attribution.md, utm-conventions.md, how-did-you-hear.md, ../local-seo-google-business-profile/service-area-business-rules.md, ../direct-mail-offline/vehicle-wraps.md, ../direct-mail-offline/signage-and-storefront.md, ../franchise-multi-location-marketing/marketing-ops-and-governance.md, ../customer-lifetime-value-unit-economics/by-business-type.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# By Business Type

The method is the same everywhere: ask the source, log the spend, review monthly. What changes is which channels need special handling, how many people touch the data, and how much tooling is justified. Figures here are unsourced working estimates.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## At a glance

| | Home-based solo | Mobile / house-call | Independent salon | Multi-location / franchise |
|---|---|---|---|---|
| New clients a month (typical range, unsourced) | 3 to 10 | 8 to 25 per van | 15 to 60 | 30 to 80 per location |
| Who records the source | Owner | Owner or dispatcher | Front desk, groomers | Front desk at each site |
| Main tracking risk | Not bothering; tiny numbers | Van and territory invisible to software | Staff skipping the question | Inconsistent names across sites |
| Right stack | Starter ($0) | Starter + one van number | Standard | Multi-location |
| Review rhythm | Monthly 15 min; judge quarterly | Weekly pulse; monthly by zone | Weekly pulse; monthly | Weekly per site; monthly roll-up |
| Offline source to watch | Neighbors, local groups | The van itself | Storefront and signage | Each storefront |

## Home-based solo groomer

- **Keep it to one sheet.** Lead log and a six-line spend log; set it up in an hour with [one-page-tracking-setup.md](one-page-tracking-setup.md). Skip GA4 if your "website" is a booking page or a social profile.
- **Volume is the problem.** At five new clients a month, monthly channel numbers are meaningless. Review monthly for breakage, decide quarterly or half-yearly.
- **Your sources are mostly people.** Capture the referrer's name every time; the detail field is more valuable than the category. A handful of households may produce most of your book.
- **You are usually full.** The useful question shifts from "which channel brings more" to "which source brings the clients I want" (dogs you enjoy, standing appointments, no-drama owners). Add a 1-to-3 "fit" score column to the lead log.
- **Zoning and privacy.** If you avoid publishing your address, your listing is set up as a service-area business ([service-area-business-rules.md](../local-seo-google-business-profile/service-area-business-rules.md)); there will be few "direction" signals to watch.

## Mobile groomer

- **Add ZIP code or neighborhood to the lead log.** Route density drives profit, so the report that matters is new clients by source **and** zone. A channel that brings clients 40 minutes away is worth less than one that fills an existing route day. See [capacity-and-utilization-economics.md](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md).
- **Measure the van.** Put a dedicated tracking number and a tagged QR or vanity URL on the wrap, and keep "Saw the van" as a source option with "where" in the detail. The wrap is a one-time cost; a tracking number is how you learn what it returns ([vehicle-wraps.md](../direct-mail-offline/vehicle-wraps.md)).
- **Geo-targeted spend.** Log ad spend by zone when you target specific ZIPs, so cost per new client can be compared per zone.
- **Calls dominate.** Many mobile clients call or text from the driveway next door. Missed calls while grooming are both a revenue leak and a hole in the data; log callbacks ([missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md)).
- **Per-van view** once you run more than one: add van to the Location column.

## Independent salon

- **The front desk is the tracking system.** Capture rate depends on training and on a required field. Post the source list at the phone; review source mix by staff member monthly ([metrics.md](metrics.md)).
- **Storefront counts.** "Drove or walked by" is a real channel with a real cost (rent premium, signage). Report it; it justifies or challenges the location and sign spend ([signage-and-storefront.md](../direct-mail-offline/signage-and-storefront.md)).
- **Walk-ins get logged too.** Staff note anyone asking about price, on a sheet or tablet other visitors cannot read, even if they do not book.
- **By-groomer view.** Add the groomer to the lead log to see rebook rate of new clients by groomer and by source together; a low rebook rate may be a service issue, not a channel issue.
- **Standard stack** fits: GA4 with booking completion, tagged links, call tracking on paid channels.

## Multi-location and franchise

- **Governance first.** One source list, one UTM sheet, one channel-name spelling, enforced by locked dropdowns. One person owns the standard ([marketing-ops-and-governance.md](../franchise-multi-location-marketing/marketing-ops-and-governance.md)).
- **Store codes everywhere**: UTMs (`utm_content=store-02`), tracking-number names, lead log, spend log, GBP link tags.
- **Split brand and local spend.** Allocate brand-level spend (website, brand ads) across locations by a fixed rule, such as share of new clients, and show cost per new client both with and without the allocation.
- **Compare like with like.** Rank locations on lead-to-client rate, cost per new client, new-client rebook rate and capture rate. A site with a low capture rate cannot be compared at all, so make capture rate a manager KPI.
- **Volume finally permits more.** Pooled across sites, there may be enough conversions for offline conversion import and for cleaner tests (one location as a holdout). See [experimentation-testing](../experimentation-testing/small-sample-testing.md).
- **Franchisees**: confirm what the franchisor's reporting covers and what it omits; keep your own lead log regardless, and confirm who owns local listings and phone numbers in the agreement.

## Adapting the dashboard

| Business type | Add to lead log | Extra report |
|---|---|---|
| Home-based | Fit score (1 to 3), referrer name | Top referrers, last 12 months |
| Mobile | ZIP / zone, van | New clients by source and zone |
| Salon | Groomer, taken-by | Source mix by staff; rebook by groomer |
| Multi-location | Store code | Location league table; capture rate by site |

## How a groomer makes money with this

- Home-based: track referrer names and thank the top three households each quarter; they are your marketing department.
- Mobile: put a tracking number on the van and report new clients by zone, then aim spend at zones that tighten routes, raising grooms per day without more miles.
- Salon: make capture rate a front-desk responsibility and log "drove by" honestly, so rent and signage decisions rest on counts.
- Multi-location: enforce one naming standard and compare locations on rates; move budget and coaching to the sites where the same dollar yields the most rebooking new clients.
