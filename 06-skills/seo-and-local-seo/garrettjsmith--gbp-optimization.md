---
title: gbp-optimization (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: garrettjsmith--gbp-optimization
skill_name: gbp-optimization
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/gbp-optimization
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [none for advice; Local SEO Data MCP (paid credits) for live profile and local-pack data]
licence: MIT
cost: free skill; live data from about $0.01 per local-pack check (Local SEO Data, 400 free credits at signup)
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); skill version 1.2.1"
verification: read-skill-text
jobs: [get-found, convert-leads]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--gbp-posts.md, garrettjsmith--service-area-seo.md, garrettjsmith--local-seo-audit.md, local-falcon--mcp.md, comparison.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# gbp-optimization (garrettjsmith/localseoskills)

## What it is

The Google Business Profile skill from Local SEO Skills, a 40-skill MIT pack by local-SEO practitioner Garrett Smith (source linked above). A single 13.6 KB `SKILL.md` with no reference files, read in full. The pack installs as a Claude Code plugin, through `npx skills add`, or by upload to Claude.ai, and by default connects the author's own paid data service, Local SEO Data.

## What it does

Sets up, optimizes and troubleshoots a Google Business Profile for map-pack visibility: business information, categories, description, services and products, photos, attributes, moves and rebrands, plus a week-by-week playbook and a diagnosis tree for "why am I not in the map pack".

## Trigger conditions

Any mention of GBP, Google My Business, a Maps listing, the map pack or 3-pack, "optimize my profile", and life events: moving, new address, rebrand, name change, new owner. Reviews, posts and suspensions route to sibling skills.

## Inputs and outputs

Asks three things first: business type (storefront, service-area or hybrid; single or multi-location), current state (verified? suspended? current position?), and goals (keywords, calls or visits, coverage). Output is prose guidance and checklists; with the data tool connected, it reads the live profile and the current pack.

## Tools and connectors required

None to get the method. The pack's dispatcher pairs it with `localseodata-tool` (`business_profile`, `profile_health`, `local_pack`). That server is read-only for Google profiles: the README says it cannot publish to a profile or reply to reviews, so every change is still made by a person in Google's interface (or through a different connector such as [local-falcon--mcp.md](local-falcon--mcp.md)).

## Method it encodes

- **Ranking model:** proximity, relevance, prominence, then nine signal groups ranked by weight, led by profile signals, website signals and reviews. It calls being open at search time a top-five factor (though its own list places it seventh) and says rankings sag in the last hour before closing.
- **Priority order:** information accuracy → categories → description and services → photos → reviews → posts → Q&A → products.
- **Categories:** primary category is called the most important factor after proximity; it must say what the business *is*; pick the most specific; copy what top-ranking competitors use (it names GMB Spy and Pleper for research); add up to nine genuinely applicable extras.
- **Name:** real-world name only; keyword stuffing is the top spam tactic and competitors doing it should be reported.
- **Phone and URL:** local number, same everywhere; UTM-tag the website link.
- **Photos:** 10–15 minimum, two or three new a month, no stock.
- **Q&A:** notes Google no longer lets users ask questions on profiles, yet still ranks Q&A seventh in its priority order and schedules weekly Q&A work.
- **Moves and rebrands:** a decision table grounded in Google's own policy pages — minor name tweak edits in place; a new name, new category or a move to new premises means mark permanently closed and create a new profile, then ask support to move reviews; it records that Google's review help page says the opposite for a plain address change (keep the profile, reviews follow) and chooses the stricter policy page; new owner with the same name keeps the profile.
- **Playbook:** week 1–2 quick wins (fix primary category, complete fields, photos, answer reviews, fix NAP, add schema), month 1, months 2–3, then weekly, monthly and quarterly routines.

## Quality and depth

Deep and practitioner-written. The moves-and-rebrands section is the most careful treatment of that problem in any skill reviewed here, including a note on where Google's own help pages conflict. Weak spots: some advice is contested or dated — geo-tagging photo EXIF data, and the Q&A steps, which contradict the skill's own statement that asking is gone. It has no vertical knowledge: no category lists per industry.

## Maintenance, licence and cost

MIT, 168 stars, pushed three days before review, versioned per skill. The repo's evals are nine country-market cases; none tests this skill's advice. The author also runs the paid data service the pack defaults to, and the README discloses that.

## Fit for a grooming business

The best profile-optimization skill found for a groomer, usable as-is. Everything it covers is exactly what decides whether a salon shows in "dog groomer near me". A groomer must bring the vertical facts the skill lacks: which primary category (see [categories-services-attributes](../../03-pet-marketing/google-business-profile-local-seo/categories-services-attributes.md)), which services and attributes. The relocation table matters for groomers, who often move from home to a storefront or from van to salon.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Fix the primary category and fill every service with a description and price; this is the single cheapest change that puts a profile in front of more searches.
- Set real hours and holiday hours; extend one evening or Saturday block if you can staff it, since open-now visibility is when rivals are closed.
- With written permission from each pet's owner, add ten real before-and-after photos, then two or three every month.
- UTM-tag the website and booking links so bookings from the profile can be counted.
- Before moving premises, ask Google support which route applies to you. The skill's close-and-create route can cost you ranking and, if the transfer is refused, reviews; Google's own pages disagree.

Example prompt: "Optimize my Google Business Profile. I'm a storefront dog and cat groomer in Mesa, AZ, verified, currently not in the top three for 'dog groomer near me'. Here is everything on my profile now: [paste]. Tell me what to change in priority order, which categories the top three competitors use, and write my 750-character description."
