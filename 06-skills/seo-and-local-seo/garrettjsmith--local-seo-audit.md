---
title: local-seo-audit (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: garrettjsmith--local-seo-audit
skill_name: local-seo-audit
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/local-seo-audit
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [Local SEO Data MCP for the one-call audit (paid credits); works as a manual checklist without it]
licence: MIT
cost: free skill; one-call local_audit is 50 credits, about $0.25 at the vendor's stated rate
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); skill version 1.1.1"
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--gbp-optimization.md, coreyhaines31--seo-audit.md, agricidaniel--seo-local-and-seo-maps.md, cluster--garrettjsmith-localseoskills-rest.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/playbook.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-seo-audit (garrettjsmith/localseoskills)

## What it is

The 21 KB audit skill at the centre of the Local SEO Skills pack. A single file with no references, read in full.

## What it does

Audits a business's whole local presence in seven areas and returns prioritized fixes, with a hand-off table to the sibling skill that executes each fix.

## Trigger conditions

"Local SEO audit", "why am I not showing up on Google Maps", "local ranking problems", "GBP audit", "local presence check". Grid-based rank analysis routes to `geogrid-analysis`.

## Inputs and outputs

Asks for name, address, phone, site, business type (storefront, service-area, hybrid), single or multi-location, services and target keywords, verification status, recent changes, and scope. Output is a report with an executive summary (health score out of 10, top three issues, quick wins), findings that each state impact, evidence, fix and priority, and an action plan split into critical, high-impact, quick wins and ongoing. It asks for a baseline geogrid before work starts and 90-day targets, and shows how to put findings in plain language. In the pack, the first mention of a new business also triggers the `brief` skill, which creates a persistent per-location file so later sessions and scheduled tasks build on the audit.

## Tools and connectors required

Designed around Local SEO Data: `local_audit` in one call, or `business_profile`, `citation_audit`, `review_velocity`, `profile_health`, `page_audit` individually. The README says a first audit with no data source connected fails with a message naming the missing server; the checklists can still be worked by hand. It carries the same warning as the coreyhaines31 skill that fetched HTML cannot prove schema is absent.

## Method it encodes

Audit order by impact: (1) Google Business Profile, (2) website local signals, (3) citations and NAP, (4) reviews, (5) local links, (6) content and local relevance, (7) technical.

- **Profile checklists:** completeness (name without stuffing, local phone matching the site, UTM-tagged URL, special hours, 750-character description, attributes); categories (most specific, covering services, matching what top competitors use, nothing aspirational); visuals (10+ photos, one in the last 30 days); engagement (a post in the last 7 days, reviews answered, services catalog filled).
- **Duplicate and related listings workflow:** search Maps by name variants, owner names, raw phone number, address and old addresses; record each listing; then decide merge, keep separate, or consolidate, with steps for unclaimed, owned and third-party-claimed duplicates; monitor monthly for three months because aggregators re-seed old data.
- **Website signals:** NAP in footer matching the profile, click-to-call, schema matching the profile, a page per core service, city in key titles.
- **Citations, reviews, links, content, technical:** core directories and the main data aggregators with the name identical everywhere; review count, rating, pace, recency and reply rate, with bunched reviews flagged as suspicious; local links; mobile, speed, indexing and HTTPS.
- **Vertical edge cases:** healthcare, legal, home services, restaurants, multi-domain. For **managed platforms**, identify the vendor early, limit fixes to what the owner can change, and list what must be requested from the vendor.

## Quality and depth

Deep. The duplicate-listing workflow is the best in this folder and is a real source of lost reviews and split rankings. There is an internal inconsistency in the pack: this skill states Google has no review-transfer process between listings, while `gbp-optimization` tells the user to ask support to move reviews after a relocation (citing a Google help page). An owner should treat review transfer as possible in a genuine move but not guaranteed. It also still checks for geotagged photos and a populated Q&A section, which `gbp-optimization` says users can no longer add to. The vertical section has no pet-services entry.

## Maintenance, licence and cost

MIT, free; the automated path costs cents per audit. Actively maintained; the pack's evals cover country markets, not this audit.

## Fit for a grooming business

Usable as-is and the best first skill to run. Groomers generate exactly the mess the duplicate workflow targets: a profile from the home-based years, one created by a former business partner, a listing auto-generated from a booking-software page, an old van-only profile. The managed-platform section fits a salon whose website is the booking software's hosted page: it stops the audit from listing fixes the owner cannot make.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run it once at the start and act on the first ten items only; most of the gain is in category, services, hours, photos, unanswered reviews and one duplicate.
- Search Google Maps for your phone number and old addresses; ask Google to merge duplicates that are yours, so reviews stop splitting. Do not mark one closed before checking whose it is and what happens to its reviews.
- Re-run quarterly and keep the report; rising calls and booking clicks against a fixed checklist is the proof the work paid.
- A consultant or software vendor serving groomers can use the prospect-audit pattern to open sales conversations.

Example prompt: "Audit my local presence: Fluff & Tumble Grooming, storefront at [address], [phone], example.com, Boise ID. I started from home in 2021 and there may be an old listing. I want to rank for 'dog groomer Boise' and 'cat groomer Boise'. Give me the top ten fixes in order with who does each and how long it takes."
