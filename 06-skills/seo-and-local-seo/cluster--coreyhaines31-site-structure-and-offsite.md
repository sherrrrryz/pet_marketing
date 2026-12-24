---
title: site-architecture, programmatic-seo, link-building, directory-submissions (coreyhaines31/marketingskills)
domain: skills
type: seo-and-local-seo
angle: cluster--coreyhaines31-site-structure-and-offsite
skill_name: site-architecture; programmatic-seo; link-building; directory-submissions
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills
kind: skill-pack
runs_on: [claude-code, claude-ai, cursor, codex, any-agent-skills-client]
requires: [none; link-building optionally uses Ahrefs, Semrush, DataForSEO or Moz]
licence: MIT
cost: free
maintenance: "68,194 stars, last push 2026-12-22 (observed 2026-12-24); versions 2.1.3 / 2.1.3 / 1.1.0 / 2.2.3"
verification: read-skill-text-partial
unread: "13 reference files and parts of the main texts"
jobs: [get-found]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--seo-audit.md, garrettjsmith--local-landing-pages.md, garrettjsmith--local-citations.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Four supporting SEO skills from coreyhaines31/marketingskills

## What it is

Four separate skills from the same MIT pack, grouped here because each is built for software companies and only partly transfers to a groomer. I read the first third of each `SKILL.md` (assessment, principles, main framework); reference files were not opened. Fit scores: site-architecture 3, programmatic-seo 2, link-building 2, directory-submissions 1.

## What it does

- **site-architecture** — plans page hierarchy, navigation, URL patterns and internal links; covers platform choice and migrations.
- **programmatic-seo** — designs template-plus-data page sets (twelve "playbooks", one of which is `[service] in [location]`).
- **link-building** — decides whether links are the real bottleneck, then runs gap analysis, reclamation and outreach; states Google's paid-link rule and lets the user choose.
- **directory-submissions** — a launch programme for listing a software product in startup, SaaS, AI and MCP directories.

## Trigger conditions

Respectively: planning or restructuring a site; wanting pages at scale or asking whether a page set will look thin; wanting backlinks or asking whether a tactic is safe; listing a product in directories such as Product Hunt, G2 or Capterra.

## Inputs and outputs

All four read the shared product-context file first. Outputs: an ASCII page tree and URL map; a page-set design with data requirements; a page-level link-gap table and outreach plan; a tiered directory list with a tracker CSV and per-directory positioning copy.

## Tools and connectors required

None required. link-building asks which SEO tool is available and degrades to manual comparison.

## Method it encodes

- site-architecture: as flat as possible, important pages within three clicks, a "small business / local" site type of one to two levels (Home, Services, About, Contact, `/services/name`).
- programmatic-seo: every page needs value specific to that page; proprietary data beats public data; subfolders over subdomains; 100 good pages beat 10,000 thin ones; no doorway pages.
- link-building: first confirm the page is indexed and matches intent; compare referring domains **to the page**, not domain scores; point internal links at the target before chasing external ones; have something worth citing.
- directory-submissions: build destination pages before submitting; nine-question readiness check; eight directory tiers; never paste the same description everywhere.

## Quality and depth

Each is deep and opinionated within its world. The directory skill's catalog (a 34 KB list) is entirely software directories — it explicitly says its rules are not a local review or citation policy and sends local citation work to the `seo-audit` local branch. The programmatic skill's location playbook is one line in a table; the real local guidance on when a city page is justified sits in `seo-audit`.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

- **site-architecture (3):** the small-business template is the right shape for a salon site — one page per service, a pricing page, a booking page, an area page or two. Most of the rest (docs, feature pages, migrations) is irrelevant.
- **programmatic-seo (2):** only a multi-location chain or a mobile operator covering many suburbs has a legitimate page-set problem, and even then twenty hand-written pages beat a template. For that job [garrettjsmith--local-landing-pages.md](garrettjsmith--local-landing-pages.md) is the better skill.
- **link-building (2):** a groomer earns local links through vets, shelters, rescues, trainers, the chamber and sponsorships, not through data studies and outreach campaigns. The "is a link gap really the problem" test still transfers and usually answers no.
- **directory-submissions (1):** wrong directories entirely. Groomers need Google, Apple, Bing, Yelp, Nextdoor and pet directories; see [garrettjsmith--local-citations.md](garrettjsmith--local-citations.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Use site-architecture once to lay out the site so every bookable service has its own page reachable in one click from the homepage; a visitor who cannot find "cat grooming" or prices leaves.
- A mobile groomer can use the location-playbook rules as a brake: build a town page only where there is real demand and something town-specific to say (travel fee, days in that area, local photos).
- Use the link-building bottleneck test before paying anyone for "backlinks". For a local groomer the honest answer is almost always to fix the profile and get reviews first.
- Ignore directory-submissions.

Example prompt: "Using site-architecture, lay out a small-business site for a dog and cat grooming salon with these services: [list]. I want one page per service, a pricing page, a new-client page and a booking page. Show the page tree, the URLs and which pages link to which."
