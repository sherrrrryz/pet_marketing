---
title: Cluster - other appointment-based local-service vertical skills (dental, med-spa, home services, restaurants, generic local packs)
domain: skills
type: pet-specific
angle: cluster--other-local-service-vertical-skills
skill_name: niche-seo-content (30 vertical SEO skills); dental-social-media-skills; dental-ai-skills; dental-reputation-benchmark; local-marketing (GTMify); boring-marketing-skills local pack; n8n salon booking templates
publisher: keupera; sergebulaev; tuminha; unifapi-agent; GTMify; boringmarketer; n8n community
source_url: https://github.com/keupera/niche-seo-content
kind: skill-pack
runs_on: [claude-code, codex, any-skills-compatible-agent, n8n]
requires: [none for most]
licence: MIT (keupera, sergebulaev, tuminha, unifapi-agent, GTMify, boringmarketer)
cost: free
maintenance: "boring-marketing-skills 1,145 stars, pushed 2026-11-17; unifapi-agent/agents 640 stars, pushed 2026-09-05; GTMify/aigtm 28 stars, pushed 2026-10-04; tuminha/dental-ai-skills 11 stars, pushed 2026-12-22; sergebulaev/dental-social-media-skills 1 star, pushed 2026-12-23; keupera/niche-seo-content 0 stars, pushed 2026-09-08 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of whether every skill and reference file in the package was read"
jobs: [get-found, convert-leads, reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--salon-barber-spa-skills.md, cluster--veterinary-skills.md, seldonframe--ai-front-office.md, ../seo-and-local-seo/, ../reviews-referrals-and-reputation/, ../lead-handling-and-sales/, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - other appointment-based local-service vertical skills

## What it is

A map of vertical skills for other local service businesses, to show the forms a grooming version could take. The generic local-business packs named here are owned by other categories (`../seo-and-local-seo/`, `../reviews-referrals-and-reputation/`, `../lead-handling-and-sales/`) and are only pointed to. Skill texts read in this session: GTMify `local-marketing` (first 60 of 123 lines), keupera `veterinary-clinic-seo` (in the vet cluster) and the header of `medspa-aesthetics-seo`, the frontmatter of boringmarketer `speed-to-lead`. The rest are recorded from repository trees, repo descriptions and skills.sh listings.

## What it does

**Vertical SEO pack - keupera/niche-seo-content.** Thirty skills, one per vertical, including `hvac-plumbing-seo`, `cleaning-services-seo`, `medspa-aesthetics-seo`, `childcare-nursery-seo` and `veterinary-clinic-seo`. There is **no pet-grooming skill in the pack**. Each is roughly 100 lines of vertical-specific opinion: the medspa one centres on honest results and regulated before-and-after claims, the vet one on emergency versus considered search intent. This "one short opinionated file per vertical" format is the cheapest credible model for a grooming SEO skill.

**Dental.** The best-served non-pet vertical after veterinary.
- `sergebulaev/dental-social-media-skills`: a content planner, post writer and a "benefits countdown" skill for year-end insurance-benefit posts; its repo description also lists health-awareness months and privacy-safe review replies. The seasonal-hook idea maps to grooming (holiday booking rush, shedding season, summer shave-down myths).
- `tuminha/dental-ai-skills`: research critique, evidence retrieval and content creation for dentists; clinical leaning.
- `unifapi-agent/agents` `dental-reputation-benchmark` (43 installs on skills.sh): benchmarks a practice's reviews against local competitors. A grooming reputation benchmark would be a direct port.

**Generic local-business skills that a groomer can use today.**
- `GTMify/aigtm` `local-marketing` (123 lines). Names dog walkers among its audiences. Method: collect basics (hours, top services, photos, rating and review count, two or three competitors), audit the Google Business Profile component by component with a done / weak / missing status, check name-address-phone consistency and citations, then neighbourhood tactics (local press, cross-promotion with non-competing neighbours, school and nonprofit sponsorship, tight-radius ads only after the profile is fixed). Its stated view is that the profile, recent reviews and a few neighbourhood tactics drive most new local customers.
- `boringmarketer/boring-marketing-skills` (1,145 stars). Its tree includes a local pack: `google-business-profile`, `local-seo-plan`, `service-area-pages`, `reviews`, `speed-to-lead`, `find-local-clients`, `pitch-the-fix`. `speed-to-lead` works from a call-log export to find missed and slow-answered calls and set up missed-call text-back, after-hours handling and quote follow-up. This is the strongest generic local pack seen and the closest existing substitute for a grooming growth pack.

**Home services, restaurants, salons as templates.** No HVAC, plumbing or cleaning *owner-growth* skill beyond the SEO pack turned up on skills.sh (HVAC results are engineering calculators). Restaurant skills found are consumer booking and delivery tools. n8n's gallery has several salon booking workflows, the most viewed being a beauty-salon social content generator (about 13,000 views), a WhatsApp plus Google Calendar appointment manager (about 4,800 views) and a GPT plus Google Calendar booking flow (about 4,100 views); SeldonFrame ([seldonframe--ai-front-office.md](seldonframe--ai-front-office.md)) covers HVAC and med-spa front offices.

## Trigger conditions

Each loads when the user names the vertical or the local task (profile audit, missed calls, review replies).

## Inputs and outputs

Business facts, a profile link, a call log or a review export in; audits, plans and message drafts out.

## Tools and connectors required

Mostly none. `speed-to-lead` optionally automates through the phone system, Zapier or Composio.

## Method it encodes

Three reusable patterns: a short opinionated vertical file (keupera), a seasonal content calendar tied to the vertical's money moments (dental countdown), and an evidence-first audit from the business's own exports (speed-to-lead, reputation benchmark).

## Quality and depth

The generic local packs are deeper and better maintained than anything pet-specific. Vertical packs for dental and vet exist; grooming has none.

## Maintenance, licence and cost

All free and MIT; most pushed within the last four months.

## Fit for a grooming business

A groomer gets more from boringmarketer's local pack or GTMify's local-marketing today than from any pet-named skill. What is missing is grooming context: categories, services by coat type, pet intake, rebooking intervals.

## How a groomer makes money with this

- Before installing any pack named here, have someone read its instructions and any scripts, and install that exact version. Then run a profile audit with a generic local skill; fix the primary category, services and photos first.
- Export a month of call logs, remove names, and measure missed calls before buying any AI receptionist.
- Build a 12-month content calendar around grooming's money moments: pre-holiday booking, spring deshed, summer, back-to-school, puppy season.

Example prompt: "Audit my Google Business Profile like the local-marketing skill does: status and fix for name, category, hours, services, photos, posts, Q&A, reviews and attributes. I am a dog groomer; suggest the right primary and secondary categories and a services list by coat type."
