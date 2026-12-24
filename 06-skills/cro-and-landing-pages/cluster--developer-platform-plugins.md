---
title: Developer-facing site platform plugins (Shopify AI Toolkit, Base44, Netlify skills, Vercel plugin)
domain: skills
type: cro-and-landing-pages
angle: cluster--developer-platform-plugins
skill_name: shopify-ai-toolkit / base44 / netlify-skills / vercel
publisher: Shopify; Base44; Netlify; Vercel
source_url: https://github.com/Shopify/Shopify-AI-Toolkit
kind: claude-plugin
runs_on: [claude-code, codex, cursor]
requires: [an account on the respective platform, Node.js, a code project]
licence: MIT (Shopify-AI-Toolkit, base44/skills, netlify/context-and-tools); not stated as a standard licence (vercel/vercel-plugin)
cost: free plugins; platform plans not checked
maintenance: "Shopify-AI-Toolkit 677 stars, last push 2026-12-17; base44/skills 101 stars, 2026-12-22; netlify/context-and-tools 64 stars, 2026-12-22; vercel/vercel-plugin 376 stars, 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "most of each plugin; one opening per plugin was read"
jobs: []
grooming_fit: 1
applies_to: [multi-location]
revenue_lever: other
related: [comparison.md, wix--wix-plugin.md, hostinger--hostinger-plugin.md, lovable--lovable-plugin.md, automattic--build-with-wordpress.md, ../../01-marketing/website-conversion-optimization/website-platforms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Developer-facing site platform plugins

## What it is

Four plugins from the official Claude Code marketplace that were on this category's candidate list as "website builders" and turn out to be tools for developers, not for a non-technical local business. They are recorded together so the root matrix can show they were assessed. For each, the marketplace entry and repository file list were read, plus the frontmatter or opening of one representative skill (the `shopify` skill, `base44-cli`, `netlify-forms`) and the Vercel plugin README opening.

- **Shopify AI Toolkit** ([repo](https://github.com/Shopify/Shopify-AI-Toolkit)): the marketplace describes 18 development skills; the repository now consolidates them into one `shopify` skill (the older per-topic skills sit in a `deprecated/` folder) plus a `ucp` skill.
- **Base44** ([repo](https://github.com/base44/skills)): CLI and SDK skills for building full-stack apps on Base44 (entities, backend functions, real-time actors, agents).
- **Netlify skills** ([repo](https://github.com/netlify/context-and-tools)): about sixteen skills for functions, edge functions, blobs, database, image CDN, forms, caching and deployment.
- **Vercel plugin** ([repo](https://github.com/vercel/vercel-plugin)): dozens of skills covering the Vercel ecosystem (deployments, domains, AI SDK, flags, caching and more), with commands for bootstrap, deploy, env and status.

## What it does

Teaches a coding agent the platform's APIs, CLI and conventions so it can write and deploy code correctly: Shopify apps, themes and storefronts; Base44 apps; Netlify and Vercel projects.

## Trigger conditions

Any task that touches the platform. The Shopify skill's description is broad enough to fire when someone asks to "make me a store that sells pet supplies" without naming Shopify. `base44-cli` activates on any mention of Base44 or when a `base44/` folder exists. `netlify-forms` loads when a developer wants a form on a Netlify site without a backend or asks why submissions are missing.

## Inputs and outputs

Input: a code project and platform credentials. Output: code, configuration and deployments.

## Tools and connectors required

Node.js, each platform's CLI, an account, and in practice a developer who can review what the agent writes. The Vercel plugin also needs Bun.

## Method it encodes

Platform correctness rather than marketing: look up the real schema or documentation before writing, validate generated code, deploy through the supported path. The one piece with a direct conversion angle is `netlify-forms`: it shows the exact markup for a backend-free form, warns that JSON-encoded submissions are silently lost, and covers spam protection (honeypot or reCAPTCHA) and email, Slack or webhook notifications on each submission. A contact form that drops leads, or delivers them nowhere, is a real and common failure for small sites.

## Quality and depth

Each is deep and vendor-maintained within its domain. None contains landing-page, booking or local-business guidance.

## Maintenance, licence and cost

All four were pushed in December 2026. Three are MIT; GitHub reports no standard licence identifier for the Vercel plugin. Plugins are free; the platforms have their own plans.

## Fit for a grooming business

Near zero for a salon owner.

- **Shopify** is a retail commerce platform. It matters to a groomer only if retail products are sold online at meaningful volume, which belongs to `../../02-pet-grooming/retail-and-product-sales/` rather than to the booking site. Services and appointments are not its core.
- **Base44** builds custom apps. The same warning as for Lovable applies (`lovable--lovable-plugin.md`): a self-built booking app is a liability next to proven grooming software.
- **Netlify and Vercel** host sites built as code. They are excellent and cheap for a static landing page, but only if someone can run a deploy and wire a form. Among the hosts reviewed, `hostinger--hostinger-plugin.md` and `wix--wix-plugin.md` offer a gentler path for non-developers.

Who could use them: a developer or small agency building a custom site for a multi-location chain, or a technically inclined owner publishing an agent-built static page.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Most groomers: nothing to do here; stay on a hosted builder or the booking software's site and spend the effort on page content.
- If a developer hosts your static site on Netlify: have them use the forms skill so every enquiry triggers an email or text to the salon within seconds, then test it monthly. Fast response to form leads is where the money is; see `../../05-lead-conversion/_taxonomy.md`.
- If you sell retail products seriously, evaluate Shopify separately from your booking site.

Example prompt (developer): "Using the netlify-forms skill, add a 'Request an appointment' form to this static site with name, mobile (tel input), dog breed and preferred day. Add a honeypot field, a thank-you page that shows our phone number, and an email notification to the salon inbox on every submission."
