---
title: local-seo-manager (alirezarezvani/claude-skills)
domain: skills
type: seo-and-local-seo
angle: alirezarezvani--local-seo-manager
skill_name: local-seo-manager
publisher: alirezarezvani (skill author credited as Stan Varashilov, Steffonet)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/local-seo-manager
kind: skill-pack
runs_on: [claude-code, codex, gemini-cli, cursor]
requires: [none; Python 3 to run the three bundled scripts]
licence: MIT
cost: free
maintenance: "31,597 stars, last push 2026-12-05 (observed 2026-12-24); skill version 1.0.0, updated 2026-06-03"
verification: read-skill-text-partial
unread: "two scripts and possibly some of the three reference files"
jobs: [get-found, reviews-and-referrals]
grooming_fit: 3
applies_to: [mobile, home-based, salon]
revenue_lever: acquisition
related: [garrettjsmith--service-area-seo.md, garrettjsmith--local-landing-pages.md, cluster--single-file-local-seo-skills.md, comparison.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-seo-manager (alirezarezvani/claude-skills)

## What it is

The local SEO skill in a multi-agent pack whose README counts 435 skills. A 13 KB `SKILL.md`, three reference files (schema types, a checklist, review-response templates) and three Python scripts (`nap_checker.py`, `schema_generator.py`, `service_area_generator.py`). I read the skill, the checklist and the review templates in full, the headings of the schema reference, and the opening of the NAP script. The other two scripts were not opened. The pack also has `seo-audit` and `programmatic-seo` skills, not reviewed here.

## What it does

Works in four modes: (1) GBP audit, (2) service-area page generation, (3) NAP consistency check, (4) schema and technical fixes, with review-response frameworks attached to the first.

## Trigger conditions

Any local business's Google profile, Maps ranking, service-area pages, citations or review replies — its description says to load it before writing.

## Inputs and outputs

Reads `local-seo-context.md` if present; otherwise asks for business basics, services, service areas, current presence and Map Pack competitors. Outputs: a checked audit list, 1,000–1,500-word area pages from a template, a NAP mismatch report, JSON-LD.

## Tools and connectors required

None. The NAP script is a **comparison utility, not a crawler**: it normalizes and compares a canonical record against listing data supplied in JSON files, and runs on embedded sample data if none is given. Someone still has to collect what each directory shows, although the skill text says it scans directories.

## Method it encodes

- **Audience:** explicitly service-area trades — appliance repair, HVAC, plumbing, cleaning, electrical.
- **GBP checklist with hard numbers:** most specific primary category; secondary categories for each service line; legal name only; local area code; UTM on the URL; every service with a 150–300 word description and prices; description with the main keyword first and three to five services named; 10+ photos, geotagged before upload; one post a week; seed 5–10 Q&A; rating at least 4.5; at least 50 reviews (100+ in competitive markets); reply to every review within 48 hours.
- **Review replies:** thank and reference the specific service for positives; for negatives acknowledge, apologize for the shortfall, move offline, never argue.
- **Area pages:** a fixed heading template — brands serviced, the neighborhood's boundaries and landmarks, common problems in local homes, why us, FAQ, booking CTA; mention the neighborhood 8–12 times; a uniqueness checklist (unique intro, three local details, internal links).
- **Proactive flags:** name variants, reply rate below 100%, pages under 500 words, no schema, photos older than 30 days, fewer than 50 reviews.
- **NAP tiers:** Google, Apple, Bing; then Yelp, BBB, Angi, HomeAdvisor; then Facebook, Yellow Pages, Nextdoor, Thumbtack.

## Quality and depth

Medium depth, very concrete, with a good deal of dated or risky advice: seeding Q&A (Google has withdrawn user Q&A according to three other skills here), geotagging photos, FAQ schema for rich results, self-hosted review markup for star snippets (which two other skills here say Google does not allow), a keyword-count target per page, and a page generator that makes thin pages easy to mass-produce. It asks for the "legal name" where Google wants the real-world name, and its schema template is typed for home and construction trades. The review templates are written for appliance repair and promise a 90-day warranty; the negative ones are sensible but must be rewritten. Its numeric targets (50 reviews, 4.5 stars, weekly post) are unsourced but give an owner something to aim at, which the more careful skills refuse to do. The scripts make it look more automated than it is.

## Maintenance, licence and cost

MIT, free. The parent repo is large and active; this skill has not changed version since June 2026.

## Fit for a grooming business

Moderate. The business model matches a mobile groomer, because the whole skill assumes a business that drives to customers, but fit was lowered from 4 to 3 after a full read: too much must be corrected or re-written, and `service-area-seo` and `gbp-optimization` do the same jobs better. Replace "brands we service" with breeds and coat types, "common problems in local homes" with local specifics (summer heat and coat care, burrs and foxtails, apartment complexes without hose access), and Angi / HomeAdvisor with Nextdoor and pet directories. Salons can use modes 1, 3 and 4 and skip the area-page generator. It gives no guidance for hiding a home address.

## How a groomer makes money with this

- Before installing, have someone read the instructions and all three scripts (two were not opened for this review), and keep to that version.
- Use the mode-1 checklist as a one-hour profile tune-up, but skip Q&A seeding, photo geotagging and "legal name" (use your real-world name). If clients do not come to your home, hide the address. In the checklist, the prices-on-services item alone filters price shoppers before they call.
- Set the review target: ask every client, with no reward, and text only those who opted in. Reach 50 Google reviews, then keep a steady trickle (the checklist's floor is two to five a month), and answer each within 48 hours. If a review mentions an injury or illness, do not use the "apologize for the shortfall" template: call your insurer before you reply.
- Generate one area page per priority town, then rewrite the intro and local section by hand; do not publish the script output unedited.
- Put the canonical name, address or service area, and phone in a `local-seo-context.md` file so every later session uses the same facts.

Example prompt: "Mode 1: audit my Google Business Profile against your checklist. I'm a mobile cat and dog groomer covering Scottsdale and Paradise Valley. Here is what's on my profile: [paste]. For anything about Q&A, check whether Google still supports it before recommending it."
