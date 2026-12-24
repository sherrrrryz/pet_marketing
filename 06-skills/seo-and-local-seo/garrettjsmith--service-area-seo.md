---
title: service-area-seo (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: garrettjsmith--service-area-seo
skill_name: service-area-seo
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/service-area-seo
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [none; geogrid scans need Local SEO Data or Local Falcon (paid)]
licence: MIT
cost: free skill; a 7x7 geogrid scan is 98 Local SEO Data credits (about $0.49 at the vendor's stated rate)
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); skill version 1.0.1"
verification: read-skill-text
jobs: [get-found]
grooming_fit: 5
applies_to: [mobile, home-based]
revenue_lever: acquisition
related: [garrettjsmith--gbp-optimization.md, garrettjsmith--local-landing-pages.md, coreyhaines31--seo-audit.md, comparison.md, ../../03-pet-marketing/google-business-profile-local-seo/service-area-businesses.md, ../../01-marketing/local-seo-google-business-profile/service-area-business-rules.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# service-area-seo (garrettjsmith/localseoskills)

## What it is

A 7 KB skill from the Local SEO Skills pack for businesses with no public storefront — the only dedicated service-area-business (SAB) skill found in any pack reviewed for this category. Read in full.

## What it does

Explains how an SAB differs from a storefront in Google, how to configure the profile (hidden address, service areas), why SABs rank worse and how to compensate, how to structure the website, and how hybrid businesses should be set up.

## Trigger conditions

"Service area business", "SAB", "no storefront", "hide my address", "mobile business", "home-based business SEO", "I go to the customer".

## Inputs and outputs

Asks which areas are covered, where the hidden base address is, the main services, whether any storefront component exists, and the current service-area settings. Output is configuration advice, a page plan, and a next-step table pointing to sibling skills.

## Tools and connectors required

None for the advice. Measuring coverage needs a geogrid scan from a paid data source; the skill says SABs need a wider scan radius than storefronts.

## Method it encodes

- **Profile set-up:** verify with the real address, then hide it and define service areas by city, county, ZIP or radius (maximum 20); be specific and realistic.
- **Mistakes:** virtual offices and mailbox addresses (suspension risk), showing a home address, setting no areas, setting areas too wide.
- **The hidden-address penalty:** it cites a December 2025 study of 8,186 businesses in 200 cities that found hiding the address correlates with worse local-pack ranking. Its conclusion is not to cheat but to compensate on every other signal.
- **Service areas may matter:** it reports 2025 practitioner evidence that tightening the service-area list to the three to five most important cities can widen ranking radius, and tells the user to test it with a before-and-after scan two to four weeks apart.
- **Compensation tactics:** a unique page per major town (called the single most impactful SAB tactic), localized content, citations per area, reviews that mention the customer's town, posts with town names, `areaServed` schema, longer opening hours.
- **Website:** city in homepage title, service plus area in H1, phone and service-area list instead of an address, a page per significant town, a page per core service.
- **Hybrid:** show the address and set service areas only if customers are really served at the premises.

## Quality and depth

Medium length, high value, and candid about uncertainty. Its claim that service-area settings may affect ranking conflicts directly with the Agrici `seo-local` reference file, which states (citing Sterling Sky, March 2025) that service areas do not affect rankings and that ranking follows the verification address; and with the coreyhaines31 reference, which says a larger declared area does not move you closer to searchers. The skill states flatly in one place that service areas matter and in another that they may; it does tell the user to test, which is the right handling. All examples are plumbers.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

Usable as-is, and the most relevant single skill in this folder for mobile groomers and home-based groomers. Two grooming specifics the owner must add:

- A **home-based groomer whose customers come to the house** is not a pure SAB in Google's terms; customers are served at the address. Whether to show or hide it is a privacy and guideline question the skill barely touches, although it triggers on "home-based business SEO" (its only relevant line is the hybrid rule above) — the coreyhaines31 local reference handles the model question better, and local rules should be checked.
- A **mobile van** has a base (home or depot) that sets the ranking centre. If the base is far from the best neighborhoods, expect weak visibility there and lean on town pages, reviews and ads.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Hide the home or depot address, then set service areas to the towns you actually want, not every town you could drive to. Fewer, denser areas mean shorter routes and more grooms per day as well as better relevance.
- Skip the skill's tip about reviews that name the town. Ask every customer for an honest review, with no reward and no hint about what to write.
- Build a page for each priority town (see [garrettjsmith--local-landing-pages.md](garrettjsmith--local-landing-pages.md)).
- If you can run a Saturday or evening route, list those hours; open-when-searched is one of the few advantages a van has over a closed salon.
- Run one geogrid scan before and one a month after the changes; about fifty cents each tells you whether the map coverage moved.

Example prompt: "I'm a mobile dog groomer based at my home in Round Rock, TX. My Google profile lists 18 service areas from Georgetown to south Austin, but 80% of my bookings are in Round Rock, Pflugerville and Cedar Park. Tell me how to reconfigure my service areas, what to change on my website, and how to test whether it worked."
