---
title: page-builder (kostja94/pagina, successor to kostja94/marketing-skills page generators)
domain: skills
type: cro-and-landing-pages
angle: kostja94--pagina-page-builder
skill_name: page-builder (with page-content-adapter; companion repo kostja94/bricks component-builder)
publisher: kostja94
source_url: https://github.com/kostja94/pagina/tree/main/skills/page-builder
kind: skill-pack
runs_on: [claude-code, codex, cursor]
requires: [an existing website codebase]
licence: MIT
cost: free
maintenance: "pagina: 1 star, last push 2026-12-12; bricks: 190 stars, last push 2026-12-10; parent kostja94/marketing-skills: 1.2k stars, last push 2026-12-12 (observed 2026-12-24); page-builder version 0.2.0"
verification: read-skill-text-partial
unread: "all reference files except three"
jobs: [convert-leads]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: acquisition
related: [comparison.md, anthropic--frontend-design.md, cluster--alirezarezvani-landing-page-generators.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# page-builder (kostja94/pagina)

## What it is

`kostja94/marketing-skills` used to carry one generator skill per page type and per component (landing page, services, contact, pricing, home, hero, CTA, popup, testimonials, trust badges and more). On 2026-12-24 every one of those opened is a short "moved" stub marked deprecated and unmaintained: page skills point to a new repository, [`kostja94/pagina`](https://github.com/kostja94/pagina), and component skills to [`kostja94/bricks`](https://github.com/kostja94/bricks). Pagina's `page-builder` skill was read, together with its service-page, contact-page and quality-gate references. Bricks was seen at listing level only.

## What it does

Builds one new page inside an existing product or site codebase from a "page contract": a reference file per page type that states the page's responsibility, its boundaries with neighbouring pages, core/common/conditional sections, adaptation rules by product type, accessibility states, and structured-data and indexing rules. About fifty page types are catalogued, including homepage, landing, campaign, pricing, service/solution, contact, FAQ, testimonials and case study. A second skill, `page-content-adapter`, handles copy-only changes to existing shared sections.

## Trigger conditions

Use when the task is to build a single new page of a named type and the work covers purpose, structure, content, components, implementation and verification. Not for whole-site architecture, navigation planning or isolated components. Marketing copy and CRO briefs are explicitly routed elsewhere.

## Inputs and outputs

Input: the target repository. The skill starts by inspecting the route, neighbouring pages, design system, reusable components, framework, metadata and tests, and by establishing which claims, data and assets are real. It asks one concise question only when a missing fact would change the page's job or primary action. Output: implemented page code in the project's own stack, verified against quality gates.

## Tools and connectors required

A coding agent with file access to a real site codebase. No accounts. It ships OpenAI/Codex agent manifests alongside the Claude skill format and installs with `npx skills add kostja94/pagina --skill page-builder`.

## Method it encodes

- Product first: reuse what the project already has; do not produce a generic template.
- Load only the one page reference that matches.
- **Do not fill gaps with generic copy and do not delete the affected section**: ask, or leave it visibly unresolved. This is the strictest anti-invention rule of any page builder in this folder.
- Quality gates: one clear job and a recognizable primary path per page; claims, prices and dates from reliable project sources; WCAG 2.2 basics (visible focus, 24px minimum targets, reduced motion, live-region announcements); a truthfulness gate that bans fabricated urgency, fake countdowns and unverified badges, citing US FTC rules.
- Service pages must state audience, scope, deliverables, process, exclusions, proof and a qualified call to action; multiple near-identical location or segment pages are blocked as scaled-content abuse unless they materially differ.
- Contact pages route by intent and must state realistic response times and hours; `ContactPage` and `Organization` structured data must match what is visible.

## Quality and depth

Structured like a specification rather than advice: schemas, a catalog JSON, validation scripts. Dense and careful. Very new (version 0.2.0, one star) and written for software and B2B service sites; "service page" means an agency engagement, not a bath-and-brush.

## Maintenance, licence and cost

MIT, free. Actively pushed but effectively unproven: Pagina had a single star on the observation date, so treat it as an early project by a prolific author rather than a community standard.

## Fit for a grooming business

Low for an owner, moderate for whoever builds a multi-location chain's custom site. It presumes a code repository and a developer agent; a groomer on a hosted site builder cannot use it. Its ideas are nonetheless the right ones for local pages: every location page must differ in substance (staff, hours, photos, reviews), claims must be real, and a contact page must promise only the response time the salon actually keeps. For the SEO side of location pages see the local-landing-page skill catalogued under `../seo-and-local-seo/`.

## How a groomer makes money with this

- Before installing, have the developer read the instructions and scripts, and keep to that version.
- A chain with a custom site: have the agency's coding agent use `page-builder` for each new location and service page so that no page ships with placeholder claims.
- Everyone else: borrow the service-page checklist (who it is for, what is included, what is not, how long it takes, price or price range, proof, one action) when writing service pages in any builder.

Example prompt: "Use page-builder to add a 'Cat grooming' service-detail page to this repo. Reuse the existing ServiceLayout and BookingButton components. Real facts are in content/services.yaml; if a fact is missing, ask me, do not write filler."
