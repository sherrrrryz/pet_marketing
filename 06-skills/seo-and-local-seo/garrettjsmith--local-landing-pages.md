---
title: local-landing-pages (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: garrettjsmith--local-landing-pages
skill_name: local-landing-pages
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/local-landing-pages
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [none; keyword data tool optional]
licence: MIT
cost: free
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); skill version 1.1.0"
verification: read-skill-text
jobs: [get-found, convert-leads]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--service-area-seo.md, garrettjsmith--multi-location-seo.md, alirezarezvani--local-seo-manager.md, cluster--coreyhaines31-site-structure-and-offsite.md, comparison.md, ../../03-pet-marketing/google-business-profile-local-seo/local-landing-pages.md, ../../01-marketing/local-seo-google-business-profile/local-landing-pages.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-landing-pages (garrettjsmith/localseoskills)

## What it is

A 7.8 KB skill from the Local SEO Skills pack for building location pages, service-area pages and local content. Read nearly in full (the closing next-step table was cut off).

## What it does

Defines three page types, gives a title / meta / H1 pattern and an eight-block page structure, lists ways to make each page genuinely different, lays out internal linking, sets rules by page count, and supplies schema snippets.

## Trigger conditions

"Location pages", "city pages", "service area pages", "[service] in [city] pages", "local blog", "neighborhood content", "pages for each location".

## Inputs and outputs

Asks: physical locations, service areas or both; how many pages; which service-by-location combinations matter; what unique local material exists; current site structure. Output: page outlines and copy, URL plan, internal link map, JSON-LD.

## Tools and connectors required

None. Keyword volume by town comes from the pack's data tool or a keyword tool if connected.

## Method it encodes

- **Core rule:** every page must earn its existence; swapping the city name in identical copy is a doorway page.
- **Three types:** physical location page (full NAP, map, hours, parking, staff, own schema identifier); service-area page (no storefront there; service and area in title and H1; click-to-call; `Service` schema with `areaServed`); service-by-location page (highest intent; local pricing, rules, cases, FAQ).
- **Page skeleton:** hero with CTA, service overview, why us, service details, local context, reviews from that area, local FAQ, CTA.
- **Uniqueness sources:** neighborhoods and local conditions, area-specific reviews and photos, local data such as pricing ranges and response times, local partnerships.
- **Linking:** hub and spoke — service hub to town spokes, "also serving" links between neighbors, everything within three clicks, breadcrumbs.
- **Scale:** 5–20 pages hand-written; 20–100 template plus at least 300 unique words; 100+ only with a real per-page data source and proven demand.
- **Self-test:** would it help a real person there, and would you show it to Google's webspam team?
- **Content cadence:** two to four pieces a month, 800–1,500 words.

## Quality and depth

Medium-deep and balanced. It is firmer on quality than the alirezarezvani skill (which ships a generator script and asks for the neighborhood name 8–12 times per page) and more tactical than the coreyhaines31 reference (which mainly says when *not* to build a page). The content cadence is agency-scale and unrealistic for a solo groomer. Examples are all plumbing.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

Strong with adaptation.

- **Salon:** one location page done properly (parking, entrance photo, which door, hours, staff) plus a page per service is enough. Town pages are rarely justified for a single storefront.
- **Mobile:** the service-area page type is the main organic tool. Unique material is easy to find: days in each town, travel fee or minimum, where the van can park, HOA or apartment rules, water and power hookup needs, photos of dogs groomed there.
- **Multi-location:** physical location pages with their own schema, staff and reviews.
- **Home-based:** one honest area page; do not publish the home address.

A groomer should ignore the two-to-four-articles-a-month advice.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Mobile groomers: build pages only for the three to six towns with the best route density and highest prices. Each page states the days you are there and the minimum charge, which pre-qualifies leads and cuts wasted calls.
- Add a page for each high-margin specialty in your main town — cat grooming, doodle grooming, senior or anxious dogs — these searches have fewer competitors than "dog groomer".
- Put real reviews from customers in that town, with their written permission, on its page and a Book button above the fold.
- Link the Google profile to the matching location page, tagged with UTM parameters, so bookings can be traced.

Example prompt: "I run a mobile grooming van based in Gilbert, AZ and work Chandler on Mondays, Queen Creek on Tuesdays and Gilbert Wednesday to Friday. Minimum $95, $15 travel fee outside Gilbert. Write a service-area page for Queen Creek that is not a city-name swap: use these three customer reviews [paste], explain the Tuesday schedule and what I need at the house, and give me title, meta description, H1 and schema."
