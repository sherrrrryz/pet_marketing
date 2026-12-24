---
title: build-with-wordpress (Automattic / WordPress.com Claude Code plugin)
domain: skills
type: cro-and-landing-pages
angle: automattic--build-with-wordpress
skill_name: build-with-wordpress (commands quick-build, preview-designs, design-site; skill site-specification)
publisher: Automattic
source_url: https://github.com/Automattic/claude-code-wordpress.com
kind: claude-plugin
runs_on: [claude-code]
requires: [WordPress Studio with CLI enabled, Node.js 18+, "WordPress.com or Pressable hosting to go live"]
licence: GPL-2.0
cost: free plugin; hosting priced by WordPress.com / Pressable (not checked)
maintenance: "57 stars, last push 2026-12-13 (observed 2026-12-24); plugin version 0.0.2"
verification: read-skill-text-partial
unread: "reference documents on block theming and the design system"
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, wix--wix-plugin.md, hostinger--hostinger-plugin.md, anthropic--frontend-design.md, ../../01-marketing/website-conversion-optimization/website-platforms.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# build-with-wordpress (Automattic)

## What it is

Automattic's Claude Code plugin for generating a complete WordPress block theme from a plain-English description ([source](https://github.com/Automattic/claude-code-wordpress.com)). It is listed in the official marketplace as `build-with-wordpress`; its own README invokes the commands under a `wordpress.com:` prefix. Read: plugin manifest, README, the opening of `quick-build` and `design-site`, and the first half of the `site-specification` skill. The reference documents on block theming and the design system were not opened.

## What it does

- `/quick-build <description>`: one session from description to a deployed theme on a local WordPress Studio site.
- `/preview-designs`: three header-plus-hero design directions as HTML previews.
- `/design-site`: a multi-phase pipeline (brief, three style tiles, three page layouts, full-page mockups for every page, then the theme build) with a live gallery page on the local site. It can also start from an existing URL and scrape its content for a redesign.

## Trigger conditions

Running one of the commands, or asking to create, build or design a WordPress site or theme. `design-site` is user-invoked only.

## Inputs and outputs

Input: a one-line description (the README's example is a landing page for a pottery studio) and, optionally, a folder of logos, photos or brand guidelines. The `site-specification` skill turns that into a JSON spec: site name, type, primary goal, audience, tone, brand keywords, layout notes and typography. The owner confirms the spec, then picks one of three designs, optionally mixing ("2, but darker"). Output: a block theme (theme.json, templates, template parts, styles) validated and activated on a local Studio site, with a local URL; from there it can be pushed to WordPress.com or Pressable.

## Tools and connectors required

Claude Code, the WordPress Studio desktop app with its CLI, and Node 18+ for the block-markup validator. Claude must be started from the Studio sites folder; the plugin checks this and stops with instructions if Studio is missing. It sends anonymous count-only usage statistics unless an opt-out environment variable is set.

## Method it encodes

- Specification before design: infer what can be inferred from the description by site type, show it, let the owner correct it.
- Inference patterns exist for SaaS, e-commerce, professional services, restaurant/food, creative/portfolio, blog/media and non-profit. The restaurant pattern (goal: drive reservations or visits; hero imagery, menu, story, location and hours, reservation call to action, gallery) is the nearest template to a grooming salon.
- Always offer three distinct aesthetic directions rather than one.
- User text is data: the commands tell the agent not to follow instructions embedded in site descriptions and to validate theme slugs and escape shell input.
- In the long pipeline, heavy creative work is delegated to subagents that read the design references at run time.

## Quality and depth

Deep on design process and WordPress mechanics (commands of 18k and 30k characters). Early: version 0.0.2. It produces the look and page templates of a site; it contains no conversion guidance, no booking integration, no forms logic and no local-business pattern. Installation is a developer path (clone a repository, start Claude with a plugin flag) even though the audience described is non-technical.

## Maintenance, licence and cost

GPL-2.0, free, maintained by Automattic and pushed in December 2026.

## Fit for a grooming business

Moderate. WordPress is common among small businesses, and the "describe it, pick one of three, get a real theme" flow suits an owner who knows what they like when they see it. Barriers: it needs Claude Code plus a local Studio install, and the result is a theme, not a finished booking site. The owner must still add the booking link or embed from their grooming software, a tap-to-call header, hours, map and reviews, and should tell the plugin so in the description, since there is no salon pattern to infer them. The redesign-from-URL option is the most practical entry for a salon with an old WordPress site. Not relevant to chains with an agency-managed site.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before replacing a live site, take a full backup and list its page addresses, booking link and forms, so you can restore them.
- Rebuild a dated WordPress site in an afternoon: pass the current URL to `design-site`, choose a direction, and state the page's job in the brief.
- Then run `coreyhaines31--cro.md` and `anthropic-design--design-critique.md` on the result before pushing it live.
- Compare bookings and calls for the 30 days before and after.

Example prompt: "/quick-build A site for Muddy Paws Grooming, a two-groomer dog salon in Boise. Primary goal: book an appointment (button links to my booking page) or call. Must have: sticky Book and Call buttons on phones, services with prices by dog size, hours, address with map, a reviews section, and a before/after gallery. Warm, clean, not cartoonish. My logo and photos (all with the owners' written permission) are in ~/Desktop/muddypaws."
