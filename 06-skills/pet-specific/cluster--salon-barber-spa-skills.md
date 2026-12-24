---
title: Cluster - hair salon, barber and spa skills (the nearest-substitute vertical)
domain: skills
type: pet-specific
angle: cluster--salon-barber-spa-skills
skill_name: salon-owner; beauty-salon-marketing; barber; salon-spa-beauty-leads; pp-vagaro; pp-booksy
publisher: aiunlocked1412; kursku (Cafe Code AI); wonsukchoi; manypicom; mvanhorn printing-press-library
source_url: https://github.com/aiunlocked1412/claude-skill-unlock/blob/main/skills/08-hospitality/salon-owner/SKILL.md
kind: skill-pack
runs_on: [claude-code, openclaw, any-skills-compatible-agent]
requires: [none for the advisory skills; Go-built CLI binaries for pp-vagaro and pp-booksy]
licence: "MIT (kursku skill metadata, wonsukchoi, manypicom); Apache-2.0 (printing-press-library); claude-skill-unlock not clearly stated"
cost: free
maintenance: "claude-skill-unlock 24 stars, pushed 2026-04-16; kursku/skills 171 stars, pushed 2026-03-27; domain-experts 38 stars, pushed 2026-12-24; printing-press-library 2,210 stars, pushed 2026-12-23 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its four reference files"
jobs: [raise-prices-and-upsell, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, home-based, multi-location]
revenue_lever: pricing
related: [comparison.md, kursku--pet-business-marketing.md, vagaro--api-and-vera.md, cluster--general-booking-tools.md, cluster--other-local-service-vertical-skills.md, ../../02-pet-grooming/pricing/_overview.md, ../../02-pet-grooming/add-ons-upsells/_overview.md, ../../02-pet-grooming/staffing-compensation/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - hair salon, barber and spa skills

## What it is

A human hair salon is the closest business model to a grooming salon: chair time is the constraint, labour is the main cost, clients return on a cycle, add-ons and retail lift the ticket. So salon skills show what a grooming owner skill would look like. The field is also thin and mostly not in English. Skill texts read: `salon-owner` (first 60 of 174 lines), `pp-vagaro` (first 45 of 362), headers of `beauty-salon-marketing`, `barber`, `salon-spa-beauty-leads`, `pp-booksy`.

## What it does

- **salon-owner** (aiunlocked1412, Thai, 174 lines). An owner adviser with a seven-item menu: service menu design, pricing tiers (basic, premium, VIP), booking system, retention plan (reminder, birthday, win-back), upsell script (treatment add-on, retail), stylist commission structure, or a full playbook.
- **beauty-salon-marketing** (kursku, Portuguese, 213 lines). Sibling of [kursku--pet-business-marketing.md](kursku--pet-business-marketing.md) in the same niche kit.
- **barber** (wonsukchoi/domain-experts, 90 lines). A craft-judgment role skill that also covers sequencing chair time and rebooking, and reading a complaint to find its real cause. Marked draft.
- **salon-spa-beauty-leads** (manypicom). For vendors selling *to* salons: qualify by chair count, booking volume and treatment mix. Notes that salons' booking system, service menu, staff list and prices are public, which is equally true of groomers.
- **pp-vagaro** and **pp-booksy** (printing-press-library). Consumer-side command-line tools with skills on top. `pp-vagaro` syncs Vagaro marketplace businesses, services, providers, reviews and availability into a local database to find open slots, compare businesses, check whether a price is fair and rebook a usual appointment. `pp-booksy` books haircuts in Poland with a dry-run-by-default guard. The same library has `pp-square`.

## Trigger conditions

Advisory skills trigger on owner questions about menu, pricing, retention, upsell or commission. The CLI skills trigger on consumer phrases such as finding or rebooking an appointment.

## Inputs and outputs

`salon-owner` starts by collecting salon type, location and tier, size (chairs and staff), monthly revenue and bookings per day, price range against competitors within a kilometre, and the main pain (few new clients, low repeat, staff leaving, prices too low). It outputs menu tables, tier tables and scripts.

## Tools and connectors required

None for advisory skills. The CLI skills need their binaries installed and scrape or call consumer marketplaces.

## Method it encodes

`salon-owner` is the template to copy. It reasons from service-business arithmetic (labour around 40 to 50 percent of revenue, retention as the main driver), classifies services into core and higher-margin tiers with margin and time per service, insists that an upsell must benefit the client, and treats the local messaging app as the retention channel (LINE in Thailand; SMS in the US). The price-check idea in `pp-vagaro` (is this price fair against the local market) is a feature a grooming agent should have from the owner's side.

## Quality and depth

`salon-owner` is the most complete owner-operator skill in any adjacent vertical found, and it is in Thai. The English options are a draft craft role and consumer CLIs. No English salon-owner growth skill of comparable depth turned up in skills.sh searches for "salon", "barber" or "spa".

## Maintenance, licence and cost

All free. The Thai pack has not been pushed since April 2026; the printing-press library is very active.

## Fit for a grooming business

The structure of `salon-owner` maps one to one: service menu by coat and size, good-better-best packages, booking rules, cadence reminders and win-back, add-on scripts at drop-off, groomer commission. A groomer cannot use it as-is (language, human-hair services, local platforms). The consumer CLIs are irrelevant except as a reminder that listed prices are machine-readable by anyone.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Build your own seven-part owner playbook from the same menu: service menu, three price tiers, booking rules, retention plan, upsell script, commission plan. Each is a pricing or retention lever; see `../../02-pet-grooming/pricing/_overview.md` and `../../02-pet-grooming/add-ons-upsells/_overview.md`.
- Run a local price check twice a year: list ten competitors' public prices for a small-dog full groom and a large double-coat deshed, and place yourself deliberately.

Example prompt: "Act as a grooming salon owner adviser. Ask me for salon type, staff count, monthly revenue, grooms per day, my price range versus competitors within 3 miles, and my biggest problem. Then design a good-better-best package for small, medium and large dogs with time and margin per package."
